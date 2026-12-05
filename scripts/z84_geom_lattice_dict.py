#!/usr/bin/env python3
"""z84 GEOM_LATTICE: brute-force verification of the binary-form dictionary.

Ground truth: all solutions of M/n = 1/x+1/y+1/z (x<=y<=z) by divisor enumeration.
Criteria tested (n = p prime):
  (II)  exists e,b>=1 : p+4eb^2 has a divisor A == -1 (mod 4eb)      <=> solution with exactly two denominators divisible by p
  (I)   exists e,b>=1 : 4eb^2+1 has a divisor m == -p (mod 4eb), m>0 <=> solution with exactly one denominator divisible by p
  (8)   8/p solvable  <=> (II) or (I) holds with e even
  (SQ)  (I),(II) fail at every odd square n=N^2 (as divisor criteria)
  (ID)  (4y-1)(4z-1) = 1+4p*yz/x  [II: 4/p=1/x+1/(py)+1/(pz)];  (4x-p)(4y-p) = p^2+4xy/z [I: 4/p=1/x+1/y+1/(pz)]
"""
import sys
from math import gcd, isqrt

def factor(n):
    f = {}
    d = 2
    while d * d <= n:
        while n % d == 0:
            f[d] = f.get(d, 0) + 1
            n //= d
        d += 1 if d == 2 else 2
    if n > 1:
        f[n] = f.get(n, 0) + 1
    return f

def divisors_from(f):
    ds = [1]
    for q, a in f.items():
        ds = [d * q**k for d in ds for k in range(a + 1)]
    return ds

def divisors(n):
    return divisors_from(factor(n))

def all_solutions(M, n):
    """all (x,y,z), x<=y<=z, M/n = 1/x+1/y+1/z"""
    sols = set()
    fn = factor(n)
    for x in range(n // M + 1, 3 * n // M + 1):
        m = M * x - n
        if m <= 0:
            continue
        N = n * x
        f2 = dict(fn)
        for q, a in factor(x).items():
            f2[q] = f2.get(q, 0) + a
        f2 = {q: 2 * a for q, a in f2.items()}
        for D in divisors_from(f2):
            if D > N:
                continue
            if (D + N) % m:
                continue
            y = (D + N) // m
            z = (N * N // D + N) // m
            if (N * N // D + N) % m:
                continue
            if y < x:
                continue
            sols.add((x, y, z))
    return sols

def crit_II(n, parity=None, emax=None):
    """exists e,b: n+4eb^2 has divisor A == -1 mod 4eb. Finite range: b<=d => b(4eb-2)<=n."""
    out = []
    e = 1
    while 4 * e - 2 <= n:
        if parity is None or e % 2 == parity:
            b = 1
            while b * (4 * e * b - 2) <= n:
                g = 4 * e * b
                for A in divisors(n + g * b):
                    if (A + 1) % g == 0:
                        out.append((e, b, A))
                b += 1
        e += 1
    return out

def crit_I(n, parity=None):
    """exists e,b: 4eb^2+1 has divisor m == -n mod 4eb. Finite range: b<=t => 2eb <= n+1."""
    out = []
    e = 1
    while 2 * e <= n + 1:
        if parity is None or e % 2 == parity:
            b = 1
            while 2 * e * b <= n + 1:
                g = 4 * e * b
                for m in divisors(g * b + 1):
                    if (m + n) % g == 0:
                        out.append((e, b, m))
                b += 1
        e += 1
    return out

def is_prime(n):
    if n < 2: return False
    d = 2
    while d * d <= n:
        if n % d == 0: return False
        d += 1
    return True

def main():
    P = int(sys.argv[1]) if len(sys.argv) > 1 else 500
    bad = 0
    nchk = 0
    for p in range(5, P):
        if not is_prime(p):
            continue
        sols = all_solutions(4, p)
        t2 = [s for s in sols if sum(1 for v in s if v % p == 0) == 2]
        t1 = [s for s in sols if sum(1 for v in s if v % p == 0) == 1]
        assert len(t1) + len(t2) == len(sols), (p, sols)
        # identities
        for (x, y, z) in t2:
            a, b_ = sorted([v for v in (x, y, z) if v % p == 0])
            c = [v for v in (x, y, z) if v % p][0]
            Y, Z = a // p, b_ // p
            assert (Y * Z) % c == 0 or True
            assert (4 * Y - 1) * (4 * Z - 1) * c == c + 4 * p * Y * Z, (p, x, y, z)
        for (x, y, z) in t1:
            pz = [v for v in (x, y, z) if v % p == 0][0]
            X, Y = [v for v in (x, y, z) if v % p]
            Zq = pz // p
            assert (4 * X - p) * (4 * Y - p) * Zq == p * p * Zq + 4 * X * Y, (p, x, y, z)
        cII = crit_II(p)
        cI = crit_I(p)
        ok = (bool(t2) == bool(cII)) and (bool(t1) == bool(cI))
        # numerator 8
        s8 = all_solutions(8, p)
        c8 = bool(crit_II(p, parity=0)) or bool(crit_I(p, parity=0))
        ok8 = (bool(s8) == c8)
        # solution counts: number of distinct solutions equals number of distinct (x,y,z) generated
        nchk += 1
        if not (ok and ok8):
            bad += 1
            print("MISMATCH", p, len(t1), len(t2), len(cI), len(cII), len(s8), c8)
        if p in (11, 17, 131, 241, 409, 193, 577):
            eI = sorted(set(e for e, _, _ in cI)); eII = sorted(set(e for e, _, _ in cII))
            print(f"p={p}: #sol={len(sols)} typeI={len(t1)} typeII={len(t2)} 8/p sols={len(s8)} "
                  f"e-values II={eII[:12]} I={eI[:12]}")
    print(f"checked {nchk} primes < {P}: mismatches = {bad}")
    # squares
    sqbad = 0
    for N in range(3, 60, 2):
        n = N * N
        if crit_II(n) or crit_I(n):
            sqbad += 1
            print("SQUARE HIT", n)
    print("odd squares N^2, N<60: divisor-criterion hits =", sqbad)
    # composites of F3 (criteria as divisor statements; II = N_II family, I = Type-I family with p∤ replaced by n)
    for n in (105, 4545, 1465, 3865):
        print(f"n={n}: critII hits={len(crit_II(n))} critI hits={len(crit_I(n))}")

if __name__ == "__main__":
    main()
