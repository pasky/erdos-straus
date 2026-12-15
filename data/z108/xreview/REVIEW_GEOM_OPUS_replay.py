"""Independent replay for REVIEW_GEOM_OPUS (z108 GEOM review). Not derived from scripts/z108_geom.py.

Checks, for primes 5<=p<LIM and h in {4,8}:
  * complete enumeration of h/p=1/x+1/y+1/z (x<=y<=z) via (ky-px)(kz-px)=(px)^2;
  * every solution has 1 or 2 denominators divisible by p, each exactly once;
  * Type II: p∤ab, D|a^2; Type I: p∤k (Vieta lemma), k|a+b;
  * lifts (2),(3) at ACTUAL prime powers P=p^j, j=1+ord and 1+2ord: identity, sector valuations,
    exact valuation j of the pole-share sum, height, distance*P bounded;
  * control: Vieta lemma (p∤k) for numerators h not divisible by 4.
"""
from fractions import Fraction as F
from math import gcd
import sys

ORDCAP = 40  # lift tests at actual p^j only when the period is small (bounded runtime)


def primes(n):
    s = bytearray([1]) * n
    s[0:2] = b"\0\0"
    for i in range(2, int(n ** .5) + 1):
        if s[i]:
            s[i * i::i] = bytearray(len(s[i * i::i]))
    return [i for i in range(n) if s[i]]


def factor(n):
    f, d = {}, 2
    while d * d <= n:
        while n % d == 0:
            f[d] = f.get(d, 0) + 1
            n //= d
        d += 1
    if n > 1:
        f[n] = f.get(n, 0) + 1
    return f


def divisors(fac):
    ds = [1]
    for q, e in fac.items():
        ds = [d * q ** i for d in ds for i in range(e + 1)]
    return ds


def sols(h, n):
    out = []
    for x in range(n // h + 1, 3 * n // h + 1):
        k = h * x - n
        if k <= 0:
            continue
        N = n * x
        fac = factor(N)
        fac2 = {q: 2 * e for q, e in fac.items()}
        for d in divisors(fac2):
            if d > N:
                continue
            if (d + N) % k or (N * N // d + N) % k:
                continue
            y, z = (d + N) // k, (N * N // d + N) // k
            if x <= y <= z:
                assert F(h, n) == F(1, x) + F(1, y) + F(1, z)
                out.append((x, y, z))
    return sorted(set(out))


def vp(n, p):
    v = 0
    while n % p == 0:
        n //= p
        v += 1
    return v


def order(p, m):
    if m == 1:
        return 1
    o, t = 1, p % m
    while t != 1:
        t = t * p % m
        o += 1
    return o


def check_lifts(h, p, s):
    vs = [vp(n, p) for n in s]
    assert sorted(vs) in ([0, 0, 1], [0, 1, 1]), (h, p, s)
    if sorted(vs) == [0, 1, 1]:  # Type II
        X = [n for n in s if n % p][0]
        ab = [n // p for n in s if n % p == 0]
        out = []
        for a, b in (ab, ab[::-1]):
            assert a % p and b % p
            M = h * a - 1
            D = M * X - a * p
            assert D > 0 and D * b == a * X and (a * a) % D == 0 and M % p
            o = order(p, M)
            for j in ((1 + o, 1 + 2 * o) if o <= ORDCAP else ()):
                P = p ** j
                XP, r1 = divmod(a * P + D, M)
                bP, r2 = divmod((a * a // D) * P + a, M)
                assert r1 == 0 and r2 == 0 and XP % p and bP % p
                t = (F(P, XP), F(1, a), F(1, bP))
                assert sum(t) == h
                assert vp(t[0].numerator, p) == j  # single pole share, valuation exactly j
                u = [XP / P, a, bP]
                assert max(u) <= (a + 1) * P  # O(P)
                q = (F(h) - F(1, a), F(1, a), F(0))
                dist = max(abs(t[i] - q[i]) for i in range(3))
                assert 0 < dist * P <= 2 * M  # Θ(1/P), constant depends on the fixed solution
            out.append('II')
        return 'II'
    # Type I
    z = [n for n in s if n % p == 0][0] // p
    X, Y = [n for n in s if n % p]
    assert z % p
    k, r = divmod(h * z - 1, p)
    assert r == 0
    if k % p == 0:
        return 'I-pk'  # would contradict Vieta lemma
    g = gcd(X, Y)
    a, b = Y // g, X // g
    assert z % (a * b) == 0 and (a + b) % k == 0
    m = h * a * b
    o = order(p, m)
    for j in ((1 + o, 1 + 2 * o) if o <= ORDCAP else ()):
        P = p ** j
        e, r = divmod(k * P + 1, m)
        assert r == 0
        d = (a + b) // k
        XP, YP, zP = e * d * b, e * d * a, e * a * b
        assert XP % p and YP % p and zP % p
        t = (F(P, XP), F(P, YP), F(1, zP))
        assert sum(t) == h
        s12 = t[0] + t[1]
        assert vp(s12.numerator, p) == j and s12.denominator % p
        assert max(XP / P, YP / P, zP) <= (k + 1) * P  # O(P), constant k fixed
        q = (F(h * a, a + b), F(h * b, a + b), F(0))
        dist = max(abs(t[i] - q[i]) for i in range(3))
        assert 0 < dist * P <= 2 * h
    return 'I'


def main(LIM):
    ps = [p for p in primes(LIM) if p >= 5]
    for h in (4, 8):
        miss, cnt = [], {'I': 0, 'II': 0, 'I-pk': 0}
        nsol = 0
        for p in ps:
            S = sols(h, p)
            if not S:
                miss.append(p)
            for s in S:
                nsol += 1
                cnt[check_lifts(h, p, s)] += 1
        print(f"h={h} primes 5..{LIM}: {len(ps)} primes, {nsol} solutions, types {cnt}, misses {miss}")
    # control: Vieta lemma p∤k needs 4|h?
    for h in (5, 6, 7, 9, 10, 12):
        bad = []
        for p in ps[:40]:
            if h % p == 0:
                continue
            for s in sols(h, p):
                if [vp(n, p) for n in s].count(1) == 1 and all(vp(n, p) <= 1 for n in s):
                    z = [n for n in s if n % p == 0][0] // p
                    if (h * z - 1) % (p * p) == 0:
                        bad.append((p, s))
        print(f"control h={h}: Type I solutions with p|k among first 40 primes: {len(bad)}; first {bad[:3]}")


if __name__ == '__main__':
    main(int(sys.argv[1]) if len(sys.argv) > 1 else 700)
