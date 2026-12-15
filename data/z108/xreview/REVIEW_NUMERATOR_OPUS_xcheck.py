"""Independent reviewer checks for notes/z108/NUMERATOR.md (4cec7763c). Opus xreview, z108.
Own implementation; no code shared with scripts/z108_numerator.py."""
from fractions import Fraction as F
from math import gcd
import sys


def factor(n):
    f, q = {}, 2
    while q * q <= n:
        while n % q == 0:
            f[q] = f.get(q, 0) + 1
            n //= q
        q += 1 if q == 2 else 2
    if n > 1:
        f[n] = f.get(n, 0) + 1
    return f


def eval_fac(f):
    v = 1
    for q, e in f.items():
        v *= q ** e
    return v


def isprime(n):
    return n > 1 and factor(n) == {n: 1}


def divisors_from(fac):
    ds = [1]
    for q, e in fac.items():
        ds = [d * q ** i for d in ds for i in range(e + 1)]
    return ds


def all_triples(m, n):
    """All sorted (x<=y<=z) with m/n = 1/x+1/y+1/z; any m,n>0. Reduced residual + full factorization."""
    out = []
    fn = factor(n)
    r = F(m, n)
    x = max(1, -(-n // m))
    while F(1, x) * 3 >= r:
        res = r - F(1, x)
        if res > 0:
            k, b = res.numerator, res.denominator
            fb = {}
            for q, e in list(factor(x).items()) + list(fn.items()):
                bb = b
                c = 0
                while bb % q == 0:
                    bb //= q; c += 1
                fb[q] = c
            fb = {q: e for q, e in fb.items() if e}
            assert eval_fac(fb) == b
            fb2 = {q: 2 * e for q, e in fb.items()}
            for f in divisors_from(fb2):
                if f > b:
                    continue
                if (b + f) % k == 0 and (b + b * b // f) % k == 0:
                    y, z = (b + f) // k, (b + b * b // f) // k
                    if y >= x:
                        assert F(1, x) + F(1, y) + F(1, z) == r
                        out.append((x, y, z))
        x += 1
    return sorted(set(out))


def ok(m, n):
    return len(all_triples(m, n)) > 0


def legendre(a, p):
    a %= p
    return 0 if a == 0 else (1 if pow(a, (p - 1) // 2, p) == 1 else -1)


# ---------- 1. zeros and controls (F2/F4, ct4), independent engine ----------
def part1():
    for m, p in [(8, 11), (8, 17), (8, 131), (8, 241), (12, 1873), (12, 2593)]:
        assert not ok(m, p) and ok(4, p) and ok(5, p), (m, p)
    for p in (127, 137, 239, 251):
        assert ok(8, p)
    for p in (120121, 196081, 349801, 1672609):
        nrs = [q for q in range(2, 400) if isprime(q) and legendre(q, p) == -1][:2]
        a, b = ok(4 * nrs[0], p), ok(4 * nrs[1], p)
        print('ct4', p, nrs, a, b)
        assert (not a) and b
    assert isprime(4201) and isprime(26041) and 4201 % 840 == 1 and 26041 % 840 == 1
    assert (4201 + 1) % 11 == 0 and (26041 + 1) % 29 == 0
    print('part1 ok')


# ---------- 2. Lemma C sufficiency formulas ----------
def C(m, l):
    s, x = set(), l % m
    for _ in range(m + 1):
        s.add(x)
        x = x * l % m
    return (m - 1) in s or (m - 2) % m in s


def alpha_mod(l, D):
    """CRT class of alpha (=-1 at l, +1 elsewhere) mod D."""
    Ll = 1
    while D % (Ll * l) == 0:
        Ll *= l
    rest = D // Ll
    for t in range(D):
        if t % Ll == (-1) % Ll and t % rest == 1 % rest:
            return t


def part2():
    n = 0
    for m in range(4, 40):
        for l in [q for q in range(3, 80) if isprime(q) and m % q]:
            if not C(m, l):
                continue
            # find first j with L = -1 or -2 mod m
            L = l
            while L % m not in ((m - 1), (m - 2) % m):
                L *= l
            if L % m == m - 1:
                a, D = 2 * L, 2 * m * L
                dd = (L + 1) // m
                base = lambda T: ((T + 1) // L * dd, T * (T + 1) // L * dd, T * dd)
            else:
                a, D = L, m * L
                base = lambda T: (L * ((T + L + 1) // (m * L)), T * ((T + L + 1) // (m * L)),
                                  T * L * ((T + L + 1) // (m * L)))
            e = a + 1
            r = alpha_mod(l, D)
            for T in range(r + D, r + 6 * D, D):
                for trip in [base(T),
                             (T * a * ((T * e + 1) // (m * a)), a * ((T * e + 1) // (m * a)), (T * e + 1) // (m * a)),
                             (a * ((T + e) // (m * a)), T * a * ((T + e) // (m * a)), T * ((T + e) // (m * a)))]:
                    assert (T * e + 1) % (m * a) == 0 and (T + e) % (m * a) == 0
                    assert sum(F(1, w) for w in trip) == F(m, T), (m, l, T, trip)
                n += 1
    print('part2 ok', n)


# ---------- 3. rows 1-5 brute force vs (C) ----------
def div_alpha(X, Y, l):
    """X | alpha + Y  (alpha=-1 at l, +1 elsewhere)."""
    Ll = 1
    while X % (Ll * l) == 0:
        Ll *= l
    return (Y - 1) % Ll == 0 and (Y + 1) % (X // Ll) == 0


def div_lin(X, s_at_l, A, s_off, B, l):
    """X | (alpha-coeff combos): at l-part need A*(-1)+B ... generic helper: X | alpha*A + B."""
    Ll = 1
    while X % (Ll * l) == 0:
        Ll *= l
    return (-A + B) % Ll == 0 and (A + B) % (X // Ll) == 0


def rows(m, l, N):
    hits = []
    rng = range(1, N + 1)
    for a in rng:
        for b in rng:
            for e in rng:  # row 1
                if (a + b) % e == 0 and div_alpha(m * a * b, e, l):
                    hits.append(('R1', a, b, e))
    for a in rng:
        for d in rng:
            for f in rng:  # row 2
                if div_alpha(m * a * d, f, l) and (m * a * a * d + 1) % f == 0:
                    hits.append(('R2', a, d, f))
                # row 5 with (a,d,e=f): mad | alpha+e, e | m a^2 d + alpha
                if div_alpha(m * a * d, f, l) and div_lin(f, None, 1, None, m * a * a * d, l):
                    hits.append(('R5', a, d, f))
    for a in rng:
        for c in rng:
            for f in rng:  # row 3: mac | alpha+f, f | alpha a + c
                if div_alpha(m * a * c, f, l) and div_lin(f, None, a, None, c, l):
                    hits.append(('R3', a, c, f))
            for d in rng:  # row 4: macd-1 | alpha c + a
                if div_lin(m * a * c * d - 1, None, c, None, a, l):
                    hits.append(('R4', a, c, d))
    return hits


def part3(N):
    bad, good = [], 0
    for m in range(4, 25):
        for l in [q for q in range(3, 60) if isprime(q) and m % q]:
            h = rows(m, l, N)
            c = C(m, l)
            if h and not c:
                bad.append((m, l, h[:3]))
            if c and h:
                good += 1
            if c and not h:
                print('C true but no row hit within box', m, l)
    print('part3: violations', bad[:5], 'C-true pairs with hits', good)
    assert not bad


# ---------- 4. Theorem D identity (1) ----------
def part4():
    for p in (193, 409, 577, 1201, 2521, 3361, 4201):
        assert p % 4 == 1 and isprime(p)
        W = all_triples(4, p)
        WI = [w for w in W if sum(t % p == 0 for t in w) == 1]
        rhs2 = sum(len(divisors_from(factor(gcd(*w)))) for w in WI)
        dmax = max(gcd(*w) for w in W)
        plus = minus = 0
        for s in range(1, dmax + 1):
            if s % p == 0:
                continue
            fI = sum(1 for w in all_triples(4 * s, p) if sum(t % p == 0 for t in w) == 1)
            if legendre(s, p) == 1:
                plus += fI
            else:
                minus += fI
        print('D', p, plus, minus, rhs2 / 2, 'TypeII present', len(W) - len(WI))
        assert plus == minus == rhs2 / 2


# ---------- 5. Prop E construction ----------
def part5():
    for m in (4, 5, 6, 7, 8, 12, 13, 20, 45):
        for p in (2, 3, 5, 7, 11, 13):
            v, b = 0, m
            while b % p == 0:
                b //= p
                v += 1
            if b <= 3:
                assert ok(m, p ** (v + 1))
                continue
            r = 3
            while not (isprime(r) and (r + 1) % b == 0 and legendre(p, r) == -1):
                r += 2
            phi = sum(1 for i in range(1, b + 1) if gcd(i, b) == 1)
            t = phi * (-(-((r - 1) // 2) // phi))
            N = p ** t
            x = (N + r) // b
            B = N * x
            Dd = p ** ((r - 1) // 2)
            assert (N + r) % b == 0 and B % Dd == 0 and (1 + Dd) % r == 0
            trip = (x, B * (1 + Dd) // r, B * (1 + Dd) // (Dd * r))
            assert sum(F(1, w) for w in trip) == F(b, N) == F(m, p ** (v + t))
    print('part5 ok')


# ---------- 6. Linnik-type example: smallest instances ----------
def part6():
    rs = [r for r in range(3, 200) if isprime(r) and (840 * 88 * 23) % r and legendre(-23 % r, r) == -1]
    for j in (1, 2, 3):
        R = 1
        for r in rs[:j]:
            R *= r
        M = 88 * R
        inv = pow(23, -1, M)
        cls = (-inv) % M
        p = next(p for p in range(cls, 10 ** 12, M) if p % 840 == 1 and isprime(p))
        d = (23 * p + 1) // 88
        assert d % R == 0
        trip = (22 * p * d, d, 22 * d)
        assert sum(F(1, w) for w in trip) == F(4, p)
        negs = [s for s in divisors_from(factor(R)) if legendre(s, p) == -1]
        for s in negs:
            assert ok(4 * s, p) if p < 10 ** 7 else True
        print('Linnik', j, rs[:j], p, len(negs))


if __name__ == '__main__':
    which = sys.argv[1:] or ['1', '2', '3', '4', '5', '6']
    if '1' in which: part1()
    if '2' in which: part2()
    if '3' in which: part3(10)
    if '4' in which: part4()
    if '5' in which: part5()
    if '6' in which: part6()
