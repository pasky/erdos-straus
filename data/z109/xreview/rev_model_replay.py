"""Independent reviewer replay for notes/z109/MODEL.md at 26b31ec59 (EVIDENCE only).

A. Brute force in Z of the rank-three and rank-five statements of MODEL §1 (as stated,
   with g=(n,d) not removed, modulus-1 vacuity included).
B. Algebra of the §3/§4 gluings on *sign-relaxed* instances (d<0 allowed, so that the
   impossible congruence z^2 = -t mod |nd| can actually occur in Z): integrality,
   unimodularity, characteristic vector, and that van der Blij is satisfied (no
   contradiction) exactly because the signature changes with the sign.  This tests the
   pairing formulas and the mod-8 bookkeeping, not the nonstandard §2 lemma.
"""
from fractions import Fraction as Fr
from math import gcd
import itertools, sys

def sq(m):
    return {(x * x) % m for x in range(m)} if m > 1 else {0}

def det(M):
    M = [[Fr(x) for x in r] for r in M]; n = len(M); d = Fr(1)
    for i in range(n):
        p = next((r for r in range(i, n) if M[r][i] != 0), None)
        if p is None: return Fr(0)
        if p != i: M[i], M[p] = M[p], M[i]; d = -d
        d *= M[i][i]
        for r in range(i + 1, n):
            f = M[r][i] / M[i][i]
            for c in range(i, n): M[r][c] -= f * M[i][c]
    return d

def sig(M):
    # exact signature by Descartes' rule on the (real-rooted) characteristic polynomial
    import sympy
    lam = sympy.Symbol('lam')
    p = sympy.Poly(sympy.Matrix([[sympy.Rational(x.numerator, x.denominator) if isinstance(x, Fr) else x for x in r] for r in M]).charpoly(lam).as_expr(), lam)
    def changes(cs):
        cs = [c for c in cs if c != 0]
        return sum(1 for a, b in zip(cs, cs[1:]) if (a > 0) != (b > 0))
    pos = changes(p.all_coeffs())
    neg = changes(p.compose(sympy.Poly(-lam, lam)).all_coeffs())
    return pos - neg

def gram(Gold, basis):
    k = len(basis)
    return [[sum(basis[i][a] * Gold[a][b] * basis[j][b] for a in range(len(Gold)) for b in range(len(Gold))) for j in range(k)] for i in range(k)]

def coords(basis, x):
    # solve basis^T c = x
    import sympy
    Bm = sympy.Matrix([[sympy.Rational(b.numerator, b.denominator) if isinstance(b, Fr) else b for b in col] for col in basis]).T
    return list(Bm.LUsolve(sympy.Matrix(x)))

def egcd(a, b):
    if b == 0: return (a, 1, 0)
    g, x, y = egcd(b, a % b); return (g, y, x - (a // b) * y)

def is_sos2(x, m):
    if m == 1: return True
    S = sq(m); return any(((x - s) % m) in S for s in S)

# ---------- A ----------
LIM = int(sys.argv[1]) if len(sys.argv) > 1 else 300
bad3 = bad5 = tested3 = tested5 = 0
for n in range(1, LIM, 2):
    for d in range(1, LIM, 2):
        s4 = n + d
        if s4 % 4: continue
        x = s4 // 4
        for t in range(1, x + 1):
            if x % t or gcd(d, t) != 1: continue
            if (-t) % d not in sq(d): continue
            tested3 += 1
            if (-t) % n in sq(n): bad3 += 1; print("RANK3 counterexample", n, d, t)
            if n % 4 == 1:
                g = gcd(n, d); N, D = n // g, d // g
                norm = is_sos2(D % N if N > 1 else 0, N) or is_sos2((-D) % N if N > 1 else 0, N) \
                    or is_sos2(N % D if D > 1 else 0, D) or is_sos2((-N) % D if D > 1 else 0, D)
                if norm:
                    tested5 += 1
                    if t % n in sq(n): bad5 += 1; print("RANK5 counterexample", n, d, t)
print(f"A: rank3 hypotheses met {tested3}, violations {bad3}; rank5 hypotheses met {tested5}, violations {bad5}")
print("A: n=3,d=t=u=1 control: -1 sq mod 1:", True, " t=1 sq mod 3:", 1 in sq(3), " D=1 sos2 mod 3:", is_sos2(1, 3), " -t sq mod 3:", 2 in sq(3))

# ---------- B: rank three gluing, sign-relaxed ----------
def glue3(n, t, u):
    d = 4 * t * u - n
    if d == 0 or gcd(n, d) != 1 or gcd(n, 4 * t) != 1 or gcd(d, t) != 1: return None
    M = abs(n * d)
    zs = [z for z in range(M) if (z * z + t) % M == 0]
    if not zs: return None
    z = zs[0]
    Gold = [[4 * t, n, 0], [n, n * u, 0], [0, 0, n * d]]
    v = (-n, 4 * t)
    g_, a, b = egcd(n, 4 * t)  # a n + b 4t = g_ (=±1)
    f = (-b, -a)  # det[v f] = -n f2 - 4t f1 = a n + 4t b = g_ = +-1
    nd = n * d
    G = [Fr(v[0], nd), Fr(v[1], nd), Fr(2 * z, nd)]
    basis = [G, [Fr(f[0]), Fr(f[1]), Fr(0)], [Fr(0), Fr(0), Fr(1)]]
    Gm = gram(Gold, basis)
    integral = all(x.denominator == 1 for r in Gm for x in r)
    D = det(Gm)
    c = [u, 0, 1]
    cc = coords(basis, c)
    cint = all(x.is_integer for x in cc)
    char = all((sum(cc[i] * Gm[i][j] for i in range(3)) - Gm[j][j]) % 2 == 0 for j in range(3))
    csq = sum(c[i] * Gold[i][j] * c[j] for i in range(3) for j in range(3))
    s = sig(Gm)
    return dict(n=n, d=d, t=t, u=u, z=z, integral=integral, det=D, cint=cint, char=char, csq8=csq % 8, sig8=s % 8, sig=s)

cnt = ok = 0; samples = []
for n in range(1, 60, 2):
    for t in range(1, 12):
        for u in range(-6, 7):
            if u == 0: continue
            r = glue3(n, t, u)
            if r is None: continue
            cnt += 1
            good = r['integral'] and abs(r['det']) == 1 and r['cint'] and r['char'] and r['csq8'] == r['sig8']
            ok += good
            if not good and len(samples) < 5: samples.append(r)
            if r['d'] > 0: print("B3: POSITIVE d instance (would contradict theorem):", r)
print(f"B3 (rank three, d<0 relaxations): instances {cnt}, all checks pass {ok}; failures sample {samples}")

# ---------- B: rank five gluing, sign-relaxed ----------
def sqrt_mod(x, m):
    if m == 1: return 0
    for y in range(m):
        if (y * y - x) % m == 0: return y
    return None

def crt(r1, m1, r2, m2):
    g_, a, b = egcd(m1, m2); assert g_ in (1, -1)
    M = abs(m1 * m2); return (r1 * b * m2 * g_ + r2 * a * m1 * g_) % M

def glue5(n, t, u, eps, delta):
    d = 4 * t * u - n
    if d == 0 or gcd(n, d) != 1 or gcd(n, 4 * t) != 1 or gcd(d, t) != 1: return None
    m, l = (n, d) if eps == 1 else (d, n)
    am = abs(m); al = abs(l)
    # need a^2+b^2 = -eps*delta*l (mod m), r_m^2 = eps t (m), r_l^2 = -eps t (l)
    rm = sqrt_mod((eps * t) % am, am); rl = sqrt_mod((-eps * t) % al, al)
    if rm is None or rl is None: return None
    tgt = (-eps * delta * l) % am
    ab = next(((a, b) for a in range(am) for b in range(am) if (a * a + b * b - tgt) % am == 0), None) if am > 1 else (0, 0)
    if ab is None: return None
    a, b = ab
    al_ = crt(2 * rl, al, 0, am); be = crt(0, al, 2 * rm * a, am); ga = crt(0, al, 2 * rm * b, am)
    nd = n * d
    Gold = [[0] * 5 for _ in range(5)]
    Gold[0][0], Gold[0][1], Gold[1][0], Gold[1][1] = 4 * t, n, n, n * u
    Gold[2][2], Gold[3][3], Gold[4][4] = eps * nd, delta * m, delta * m
    v = (-n, 4 * t)
    g_, x, y = egcd(n, 4 * t)
    f = (-y, -x)
    Gv = [Fr(v[0], nd), Fr(v[1], nd), Fr(al_, nd), Fr(be, nd), Fr(ga, nd)]
    H = [Fr(0), Fr(0), Fr(1, m), Fr(-b, m), Fr(a, m)]
    basis = [Gv, [Fr(f[0]), Fr(f[1]), Fr(0), Fr(0), Fr(0)], H,
             [Fr(0)] * 3 + [Fr(1), Fr(0)], [Fr(0)] * 4 + [Fr(1)]]
    Gm = gram(Gold, basis)
    integral = all(q.denominator == 1 for r in Gm for q in r)
    D = det(Gm)
    c = [u, 0, 1, 1, 1]
    cc = coords(basis, c)
    cint = all(q.is_integer for q in cc)
    char = all((sum(cc[i] * Gm[i][j] for i in range(5)) - Gm[j][j]) % 2 == 0 for j in range(5)) if integral and cint else False
    csq = sum(c[i] * Gold[i][j] * c[j] for i in range(5) for j in range(5))
    s = sig(Gm)
    return dict(n=n, d=d, t=t, u=u, eps=eps, delta=delta, integral=integral, det=D, cint=cint, char=char,
                csq8=csq % 8, sig8=s % 8)

cnt = ok = 0; samples = []
for n in range(1, 40, 2):
    for t in range(1, 8):
        for u in range(-4, 5):
            if u == 0: continue
            for eps in (1, -1):
                for delta in (1, -1):
                    r = glue5(n, t, u, eps, delta)
                    if r is None: continue
                    cnt += 1
                    good = r['integral'] and abs(r['det']) == 1 and r['cint'] and r['char'] and r['csq8'] == r['sig8']
                    ok += good
                    if not good and len(samples) < 5: samples.append(r)
                    if r['d'] > 0 and n % 4 == 1: print("B5: positive instance n=1(4) (would contradict):", r)
print(f"B5 (rank five, sign-relaxed): instances {cnt}, all checks pass {ok}; failures sample {samples}")

# ---------- C: MODEL §5 decoder recipe on all ES triples at small primes p = 1 (4) ----------
def isprime(m):
    return m > 1 and all(m % q for q in range(2, int(m ** 0.5) + 1))
trip = okc = 0
for p in range(5, 700, 4):
    if not isprime(p): continue
    for x in range(p // 4 + 1, 3 * p // 4 + 1):
        # 4/p - 1/x = (4x-p)/(px)
        num, den = 4 * x - p, p * x
        for y in range(x, 2 * den // num + 1):
            zn, zd = den * y, num * y - den
            if zd <= 0 or zn % zd: continue
            z = zn // zd
            if z < y: continue
            trip += 1
            dens = sorted([x, y, z]); x0 = dens[0]
            assert x0 % p, "smallest denominator is a multiple"
            mults = [w for w in dens if w % p == 0]
            d = 4 * x0 - p
            if len(mults) == 2:
                Y, Z = mults[0] // p, mults[1] // p; g = gcd(Y, Z); a, b = Y // g, Z // g
                t, r = a * b, a
            else:
                assert len(mults) == 1
                Z = mults[0] // p; xs = [w for w in dens if w % p]; g = gcd(xs[0], xs[1])
                a, b = xs[0] // g, xs[1] // g
                assert Z % (a * b) == 0; c = Z // (a * b); assert g % c == 0; k = g // c
                assert (4 * g * a - p) * (4 * g * b - p) == p * p + 4 * c * k * k
                t = c; r = (p * pow(2 * k, -1, d)) % d
            u, rem = divmod(x0, t)
            good = (rem == 0 and p + d == 4 * t * u and gcd(d, t) == 1 and (r * r + t) % d == 0
                    and (-t) % p not in sq(p))
            okc += good
            if not good: print("C FAIL", p, dens, t, d)
print(f"C: ES triples at primes p=1(4)<700: {trip}; decoder gives (G) and -t nonsquare mod p in {okc}")
