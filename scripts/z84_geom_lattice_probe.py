#!/usr/bin/env python3
"""z84 GEOM_LATTICE probes.
  cf     : verify the Euclid/continued-fraction shape theorem for Type II at modulus A (exhaustive, small p)
  hard   : first solutions on the canonical lines II_1 (forms of disc -4p) and I_q (disc -4q) at the F4 primes
  lone   : correlation of II_1 zeros with L(1, chi_{-4p}) (truncated Euler product)
"""
import sys, random
from math import gcd, log

def is_prime(n):
    if n < 2: return False
    for q in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % q == 0: return n == q
    d, s = n - 1, 0
    while d % 2 == 0: d //= 2; s += 1
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        x = pow(a, d, n)
        if x in (1, n - 1): continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1: break
        else:
            return False
    return True

def rho(n):
    if n % 2 == 0: return 2
    while True:
        c = random.randrange(1, n); y = x = random.randrange(n); d = 1
        while d == 1:
            x = (x * x + c) % n
            y = (y * y + c) % n; y = (y * y + c) % n
            d = gcd(abs(x - y), n)
        if d != n: return d

def factor(n, f=None):
    if f is None: f = {}
    if n == 1: return f
    for q in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47):
        while n % q == 0:
            f[q] = f.get(q, 0) + 1; n //= q
    if n == 1: return f
    if is_prime(n):
        f[n] = f.get(n, 0) + 1; return f
    d = rho(n)
    factor(d, f); factor(n // d, f)
    return f

def divisors(n):
    ds = [1]
    for q, a in factor(n).items():
        ds = [d * q**k for d in ds for k in range(a + 1)]
    return ds

def jacobi(a, n):
    a %= n; r = 1
    while a:
        while a % 2 == 0:
            a //= 2
            if n % 8 in (3, 5): r = -r
        a, n = n, a
        if a % 4 == 3 and n % 4 == 3: r = -r
        a %= n
    return r if n == 1 else 0

def least_qnr(p):
    q = 2
    while jacobi(q, p) != -1:
        q += 1
        while not is_prime(q): q += 1
    return q

# ---------------------------------------------------------------- cf
def euclid_steps(A, rho_):
    """r_{-1}=A, r_0=rho; f_{-1}=0,f_0=1. yields (i, a_{i+1}, f_i, r_i, f_{i-1}, r_{i+1})"""
    rm, r = A, rho_
    fm, f = 0, 1
    i = 0
    out = []
    while r:
        a = rm // r
        rn = rm - a * r
        out.append((i, a, f, r, fm, rn))
        fm, f = f, a * f + fm
        rm, r = r, rn
        i += 1
    return out

def cf_check(P):
    tot = 0; bad = 0; nsol = 0
    for p in range(5, P):
        if not is_prime(p): continue
        for A in range(3, 4 * p, 4):
            if A % p == 0: continue
            L = (A + 1) // 4
            direct = set()
            for f in range(1, L + 1):
                if L % f: continue
                for b in range(1, L // f + 1):
                    if (L // f) % b: continue
                    if gcd(f, b) == 1 and (p * f + b) % A == 0:
                        direct.add((L // (f * b), f, b))
            viaE = set()
            for (i, a, f, r, fm, rn) in euclid_steps(A, (-p) % A):
                if i % 2 == 0 and a % 4 == 3 and f * r - f * rn - fm * r == 1:
                    viaE.add(((a + 1) // 4, f, r))
            tot += 1; nsol += len(direct)
            if direct != viaE:
                bad += 1
                if bad < 5: print("CF MISMATCH", p, A, direct, viaE)
    print(f"cf: primes<{P}, moduli tested={tot}, coprime Type-II triples (e,f,b)={nsol}, mismatches={bad}")
    if bad: sys.exit(1)

# ---------------------------------------------------------------- hard
def cf_list(num, den):
    out = []
    while den:
        a = num // den; out.append(a); num, den = den, num - a * den
    return out

def first_II(p, e, bmax):
    """first (b, A, f) with A | p+4eb^2, A = 4ebf-1"""
    for b in range(1, bmax + 1):
        g = 4 * e * b
        for A in sorted(divisors(p + g * b)):
            if (A + 1) % g == 0:
                return b, A, (A + 1) // g
    return None

def first_I(p, e, bmax):
    """first (b, m, d) with m | 4eb^2+1, m = 4ebd - p"""
    for b in range(1, bmax + 1):
        g = 4 * e * b
        for m in sorted(divisors(g * b + 1)):
            if (m + p) % g == 0:
                return b, m, (m + p) // g
    return None

def check_solution(p, x, y, z):
    from fractions import Fraction
    return Fraction(1, x) + Fraction(1, y) + Fraction(1, z) == Fraction(4, p)

HARD = [409, 577, 5569, 9601, 23929, 83449, 102001, 329617, 712321, 1134241, 1724209, 1726201, 5212561, 8813281,
        2521, 3361, 21841, 76441, 183783601, 2238327841, 4367159449, 113035442521, 3153419441929,
        3189177846574333650961]

def hard(bmax2, bmax1):
    print("p | q | II_1: (b,f,A) -> x | I_q: (b,m,d) -> x | smallest e with II_e (b<=bmax) | CF of (-p mod A)/A at the II solution")
    for p in HARD:
        assert is_prime(p)
        q = least_qnr(p)
        s2 = first_II(p, 1, bmax2)
        s1 = first_I(p, q, bmax1)
        emin = None
        for e in range(1, 40):
            r = first_II(p, e, min(bmax2, 300))
            if r: emin = (e, r); break
        line = f"{p} | q={q} | "
        if s2:
            b, A, f = s2; s = (p + 4 * b * b) // A; d = f * s - b
            assert check_solution(p, b * d, p * b * f, p * d * f)
            line += f"b={b},f={f},A={A} x={b*d} | "
        else:
            line += f"none(b<={bmax2}) | "
        if s1:
            b, m, d = s1; k = (4 * q * b * b + 1) // m; t = k * d - b
            assert check_solution(p, q * b * d, q * d * t, p * q * b * t)
            line += f"b={b},m={m},d={d} x={q*b*d} | "
        else:
            line += f"none(b<={bmax1}) | "
        if emin:
            e, (b, A, f) = emin
            line += f"e={e},b={b},f={f} | CF={cf_list((-p) % A, A)[:14]}"
        print(line, flush=True)

# ---------------------------------------------------------------- lone
def small_primes(n):
    s = bytearray([1]) * (n + 1); s[0] = s[1] = 0
    for i in range(2, int(n**.5) + 1):
        if s[i]: s[i*i::i] = bytearray(len(s[i*i::i]))
    return [i for i in range(n + 1) if s[i]]

def L1(p, primes):
    """truncated Euler product of L(1, chi_{-4p}); chi(l) = (-p/l) for odd l, chi(2)=0"""
    v = 1.0
    for l in primes:
        if l == 2 or l == p: continue
        c = jacobi(-p % l, l)
        v *= 1.0 / (1.0 - c / l)
    return v

def lone(zfile):
    zs = [int(l.split()[1]) for l in open(zfile) if l.startswith("Z1 ")]
    pr = small_primes(20000)
    zl = sorted(L1(p, pr) for p in zs if p > 10**5)
    random.seed(1)
    ctrl = []
    while len(ctrl) < 2000:
        n = random.randrange(10**5, 10**7) | 1
        if n % 4 == 1 and is_prime(n): ctrl.append(L1(n, pr))
    ctrl.sort()
    med = lambda v: v[len(v) // 2]
    print(f"lone: II_1 zeros in (1e5,1e7]: n={len(zl)} median L1={med(zl):.3f} max={zl[-1]:.3f} min={zl[0]:.3f}")
    print(f"lone: 2000 random primes p==1(4) in (1e5,1e7]: median L1={med(ctrl):.3f} 10%={ctrl[200]:.3f} 1%={ctrl[20]:.3f} min={ctrl[0]:.3f}")
    below = sum(1 for v in zl if v < ctrl[200])
    print(f"lone: fraction of zeros below the control 10% quantile: {below}/{len(zl)}")

if __name__ == "__main__":
    mode = sys.argv[1]
    if mode == "cf": cf_check(int(sys.argv[2]))
    elif mode == "hard": hard(int(sys.argv[2]), int(sys.argv[3]))
    elif mode == "lone": lone(sys.argv[2])

# ---------------------------------------------------------------- genus (appended mode)
def genus(P):
    """Check Thm 3 on all criterion hits for primes p==1(4) < P:
       II hits (e,b,A): Jacobi (A/p) = -1 and A == 3 (4);  I hits (e,b,m): Jacobi (e/p) = -1.
       Also: every complete-quotient denominator Q_i of the continued fraction of sqrt(p) has Legendre symbol (Q_i/p) = +1."""
    sys.path.insert(0, "scripts")
    from z84_geom_lattice_dict import crit_II, crit_I
    from math import isqrt
    n2 = n1 = nq = 0
    for p in range(5, P, 4):
        if not is_prime(p): continue
        for (e, b, A) in crit_II(p):
            assert jacobi(A, p) == -1 and A % 4 == 3, (p, e, b, A); n2 += 1
        for (e, b, m) in crit_I(p):
            assert jacobi(e, p) == -1, (p, e, b, m); n1 += 1
        a0 = isqrt(p); Pi, Qi = 0, 1
        for _ in range(400):
            ai = (a0 + Pi) // Qi
            Pi = ai * Qi - Pi
            Qi = (p - Pi * Pi) // Qi
            assert jacobi(Qi % p, p) == 1, (p, Qi)     # Legendre symbol; Q_i = +-(h^2 - p k^2), even Q_i included
            nq += 1
            if Qi == 1: break
    print(f"genus: primes p==1(4) < {P}: II hits checked={n2} (all (A/p)=-1, A==3 mod 4); I hits checked={n1} (all (e/p)=-1); CF(sqrt p) Q_i checked={nq} (all (Q_i/p)=+1)")

if __name__ == "__main__" and sys.argv[1] == "genus":
    genus(int(sys.argv[2]))
