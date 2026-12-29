"""Finite certificates for notes/z126/STARS.md. No cutoff on word powers.

Run from the root with
  (ulimit -v 680000; timeout 90 uv run --offline --no-project python -B scripts/z126_stars.py)
"""
from collections import Counter, defaultdict
from fractions import Fraction
from math import gcd, isqrt

from z123_seam import mat, prime, turns
from z124_patch import prefixes, reduce_form
from z125_corners import divisors, matrix, paired


def arms(p, depth, mirror):
    """One orientation of a TILT minimum-sum shuffle, up to a given depth."""
    bound = isqrt(p)

    def generate(d, x, y, z, f, g, previous):
        n = len(f) + len(g)
        if n == depth:
            yield d, x, y, f, g
            return
        for side in range(2 if n else 1):  # f first by exchange
            a, b = (y, x) if side else (x, y)
            lo = max(1, d - bound, 2*d - a)
            hi = d + bound
            if n and previous != side:   # previous label is b
                lo = max(lo, (d*d - p + b - 1)//b)
            if mirror and n + 1 == depth:
                hi = min(hi, isqrt(p + d*d))
            for t in range((lo+a-1)//(2*d)+1, (hi+a)//(2*d)+1):
                e, c = 2*t*d-a, 2*t*b-z
                if side:
                    yield from generate(e, c, d, b, f, g+(t,), side)
                else:
                    yield from generate(e, d, c, b, f+(t,), g, side)

    yield from generate(1, 0, 0, -p, (), (), None)


def symmetric(p, cost):
    assert p % 4 == 1 and prime(p)
    words = set()
    count = 0
    for d, x, y, f, g in arms(p, 2*cost, True):
        count += 1
        t, rem = divmod(x+y, 2*d)
        if not rem:
            w = f + (t,) + g[::-1]
            assert t > 0 and paired(p, w, w[::-1])
            words.add(min(w, w[::-1]))
    print('p, symmetric cost, shuffle leaves, words up to reversal:', p, cost, count, len(words))
    return words


def two_at(p, u, s):
    """All (even asymmetric) cost-two returns retaining ordered starts up to exchange."""
    keep = defaultdict(list)
    for d, x, y, f, g in arms(p, 4, False):
        if f[0] in (u, s) and (not g or f[0]*g[0] == u*s):
            keep[d, x % (2*d), y % (2*d), len(f) % 2].append((x, y, f, g))
    for d, x, y, f, g in arms(p, 4, False):
        for _ in range(2):
            for X, Y, F, G in keep.get((d, -x % (2*d), -y % (2*d), len(f) % 2), ()):
                j = F + ((x+X)//(2*d),) + f[::-1]
                k = G + ((y+Y)//(2*d),) + g[::-1]
                if {j[0], k[0]} == {u, s}:
                    assert paired(p, j, k)
                    yield j, k
            f, g, x, y = g, f, y, x


def offset(p, f):
    return 4*f[0]*f[-1]-p


def round_row(p, u, v):
    D = u*v
    M = (p*D)//(4*D-1)+1
    return 4*M-p, gcd(D, M)


def pays(p, e, multiplier):
    assert (p+e) % 4 == 0
    mods = {x % e for x in divisors((p+e)//4)}
    return any(-multiplier*x % e in mods for x in mods)


def check_payment(p, e, u, w, multiplier):
    m = (p+e)//4
    assert multiplier in (1, p) and 4*m == p+e and m % u == m % w == 0
    t, rem = divmod(u+multiplier*w, e)
    y, z = p*(m//u)*t, (p//multiplier)*(m//w)*t
    assert not rem and (4*m-p)*y*z == p*m*(y+z)
    print('exit:', p, e, (m, y, z))


def rows(p, words):
    data = defaultdict(set)
    for f in words:
        data[offset(p, f)].add(f)
    return data


def lower_splits(p, u, v, e):
    q = 4*u*v-1
    for j in range(3, e, 4):
        if j*q <= p:
            continue
        for t in divisors(gcd((p+j)//4, u*v)):
            a = (q*j-p)//(4*t)
            hi = Fraction(2*a, q)
            lo = hi - Fraction(p, q*(q-2*t))
            if lo < 1:
                yield q, j, t, lo, hi


def panel():
    f = (1, 3, 7, 1, 1, 10, 1241)
    assert paired(4545, f, f[::-1])
    assert all(d > 0 and gcd(4545, d) == 1 for d in rectangle(f, 4545))
    assert symmetric(37, 3) == {(3, 1, 1, 1, 1, 1, 4)}
    assert paired(37, (1, 4, 5), (10, 2, 2))
    assert not symmetric(3361, 1)
    assert paired(3361, (1, 290, 29), (841, 10, 29))
    for p, e, b, c in ((225289, 31, 2, 215), (231961, 39, 1, 116), (285121, 3, 1, 17),
                       (704449, 7, 2, 173), (88729, 7, 1, 118)):
        check_payment(p, e, b, c, 1)
        assert not symmetric(p, 1)
        words = symmetric(p, 3)
        data = rows(p, words)
        if p == 225289:
            assert Counter(f[0] for f in data[19]) == {1: 8, 23: 10, 31: 6, 79: 6}
            assert not pays(p, 19, 1)
            check_payment(p, 19, 1, 79, p)
        if p == 231961:
            star_control(p, words, data)
        if p == 285121:
            locked(p, words)
        if p == 704449:
            f = (408, 1, 377, 1, 2, 3, 432)
            assert data[575] == {f}
            assert [round_row(p, *w[:2])[0] for w in (f, f[::-1])] == [435, 139]
            assert not data[435] and not data[139]
            assert not any(pays(p, e, c) for e in (575, 435, 139) for c in (1, p))
            assert 4*4*(p*1296//(4*5183)+1)-p == 143
            check_payment(p, 143, 1, 6291, 1)
        if p == 88729:
            assert data[383] == {(141, 1, 1, 1, 9, 1, 158)}
            assert not any(pays(p, 383, c) for c in (1, p))
            assert not list(two_at(p, 141, 158))
            for k, i in ((1, 2), (2, 1)):
                j = 383 - 4*(225*i + 242*k - 337*i*k)
                assert not any((z+337*k-225) % j == 0 for z in divisors((p+j)//4))


def star_control(p, words, data):
    f = (59, 65, 17, 39, 8, 5, 983)
    assert data[27] == {f, (59, 65, 55, 1, 8, 5, 983)}
    comp = set(data[27])
    while True:
        ends = {u for w in comp for u in (w[0], w[-1])}
        E = {offset(p, w) for w in comp}
        bigger = {w for w in words if offset(p, w) in E or w[0] in ends or w[-1] in ends}
        if bigger == comp:
            break
        comp = bigger
    assert E == {27, 263, 499} and [len(data[e]) for e in sorted(E)] == [2, 6, 2]
    assert ends == {59, 82, 118, 492, 708, 983, 984, 985}
    assert not any(pays(p, e, c) for e in E for c in (1, p))
    assert not any(pays(p, e, c) for e in (3, 7) for c in (1, p))
    assert not data[735]
    check_payment(p, 735, 1, 59, p)
    possible = [row for w in (f, f[::-1]) for row in lower_splits(p, *w[:2], 27)]
    assert [(q,j,t) for q,j,t,lo,hi in possible] == [(15339,19,5),(19659,19,5)]
    assert Fraction(1,3) < possible[0][3] < possible[0][4] < Fraction(1,2)
    assert Fraction(5,7) < possible[1][3] < possible[1][4] < Fraction(3,4)
    assert round_row(p, 59, 65) == (19, 5)
    assert (5, 612, 3, 4, 1, 112, 11599) in data[19]
    assert (35, 162, 3, 1, 34, 4, 1657) in data[19]
    assert round_row(p, 35, 162) == (11, 3)
    assert (3, 1762, 1, 8, 1, 110, 19331) in data[11]
    check_payment(p, 11, 3, 13, p)
    assert paired(p, (59, 37, 106, 19, 19331), (983, 137, 6, 1783, 3))


def triples(p):
    # The least denominator is <p. Use A<=p*x in (e*y-p*x)(e*z-p*x)=(p*x)^2.
    for x in range(p//4+1, 3*p//4+1):
        e = 4*x-p
        ds = list(divisors(x))
        for a in {u*v for u in ds for v in ds}:
            for A in (a, p*a):
                if A > p*x or (A+p*x) % e:
                    continue
                y = (A+p*x)//e
                z, rem = divmod((p*x)**2//A+p*x, e)
                if x <= y and not rem:
                    assert y <= z and (4*x-p)*y*z == p*x*(y+z)
                    yield x, y, z


def center(p, f):
    a, b, c, d = matrix(f)
    assert p*b == c
    return reduce_form(p, -p*a, c, -d)


def marks(p, f):
    return {t for w in (f, f[::-1]) for xy in turns(p, w) for t in xy}


def axis(f):
    return {w[0]*w[1] for w in (f, f[::-1])}


def rectangle(f, p):
    def k(w):
        prev, cur = 0, 1
        for a in w:
            prev, cur = cur, 2*a*cur-prev
        return cur
    g = f[::-1]
    for i in range(len(f)):
        for j in range(len(g)):
            d = k(f[:i])*k(g[:j])
            if i*j:
                d -= p*k(f[1:i])*k(g[1:j])
            yield d


def locked(p, words):
    f = (231, 4, 2, 4, 1, 1, 309)
    assert f in words and offset(p, f) == 395 and center(p, f) == (499, 236, 683)
    assert not any(pays(p, 395, c) for c in (1, p))
    T = marks(p, f)
    print('marks:', sorted(T))
    for other in (words-{f}) | symmetric(p, 2):
        assert offset(p, other) != 395 and axis(other).isdisjoint(axis(f))
        assert marks(p, other).isdisjoint(T)
        if len(other) == 7:
            assert center(p, other) != center(p, f)
    cases = set(triples(p))
    assert len(cases) == 99
    den = {x for triple in cases for x in triple}
    assert all(x % t for x in den for t in T)
    pivots = {j for j in rectangle(f, p) if j % 4 == 3}
    print('pivots:', sorted(pivots))
    for j in pivots:
        assert den.isdisjoint({(p+j)//4, p*((j+1)//4), p*((p*j+1)//4)})
    folds = 0
    for x in prefixes(f):
        for y in prefixes(f[::-1]):
            a,b,c,d = mat(p,x,y)
            assert abs(a+d) != abs(b-c)
            if b*c <= 0:
                continue
            h, k = gcd(*x[::2], *y[1::2]), gcd(*y[::2], *x[1::2])
            g = gcd(b,c)
            if h*h % (abs(c)//g) or k*k % (abs(b)//g):
                continue
            assert b == c and h == k == 1 and sum(x)+sum(y) == sum(f)
            folds += 1
    assert folds == sum(f)+1
    assert round_row(p, 231, 4) == (79, 4)
    assert (2, 453, 4, 2, 2, 7, 35650) in words
    assert round_row(p, 35650, 7) == (3, 7)
    assert any(w[0] == 7 and w[-1] == 10183 for w in words)
    assert paired(p, (231, 1, 3, 2427, 599), (309, 4, 16, 203, 119))
    assert paired(p, (119, 23960, 1), (599, 40, 71281))
    check_payment(p, 3, 119, 1, 1)


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('assertions required')
    panel()
