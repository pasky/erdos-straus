"""Finite illustrations for notes/z127/TWO.md. Exact positive matrices and payment budgets."""
from itertools import product
from math import isqrt, lcm


def divisors(n):
    return sorted({x for d in range(1, isqrt(n) + 1) if n % d == 0 for x in (d, n // d)})


def continuant(digits):
    x, y = 0, 1
    for a in digits:
        x, y = y, 2 * a * y - x
    return y


def matrix(digits):
    a, b, c, d = 1, 0, 0, 1
    for i, t in enumerate(digits):
        if i % 2:
            b -= 2 * t * a
            d -= 2 * t * c
        else:
            a += 2 * t * b
            c += 2 * t * d
    return a, b, c, d


def check(p, b, c, g, old):
    assert p % 24 == 1 and divisors(p) == [1, p]
    starts = divisors((p + 3) // 4)
    assert all(t % 3 == 1 for t in starts)
    assert (b % 3, c % 3, g % 12) == (1, 1, 7)
    h = (g + 1) // 4
    n = p + 36 * b * c
    q = n // g
    assert n == g * q and h % lcm(b, c) == 0
    y = (p + q) // 4
    assert y % lcm(b, c) == 0
    pairs = set()
    for u, w in product(starts, repeat=2):
        s, z = (p + 3) // (4 * u), (p + 3) // (4 * w)
        f = (u, (s+c+1)//3, 1, 1, (h//c+1)//3, (w+y//b)//3, z)
        t = (s, (u+y//c)//3, (h//b+1)//3, 1, 1, (z+b+1)//3, w)
        assert min(f + t) > 0
        A, B, C, D = matrix(f)
        assert C % p == 0 and matrix(t) == (D, C//p, p*B, A)
        pairs.add((f, t))
        for i, j in product(range(7), repeat=2):
            value = continuant(f[:i]) * continuant(t[:j])
            if i and j:
                value -= p * continuant(f[1:i]) * continuant(t[1:j])
            assert value > 0 and value % p
            if i+j in (5, 7):
                assert value >= 6
            if i+j in (3, 9):
                assert value >= 4
            if (i, j) == (4, 2):
                assert value == q
            if (i, j) == (5, 1):
                assert value == g
    assert len(pairs) == len(starts)**2
    root = max(a for a in divisors(b*c) if (b*c) % (a*a) == 0)
    m = 4 * (b*c // root)
    swaps = [(a, d) for a in divisors(g) for d in divisors(q)
             if (a-d) % m == 0 and (a-d) % 3 != 0]
    def budget(L, j, k):
        return [(t, s) for t in divisors(L*L // (b*c)) for s in divisors(b*c)
                if (k*t - 9*s) % j == 0]
    assert any((u+v) % old == 0 for u in divisors((p+old)//4)
               for v in divisors((p+old)//4)) and old % 4 == 3
    print(p, q, len(pairs), m, swaps, budget(h, g, 1), budget(y, q, 1), budget(y, q, p))


for row in [(218761, 4, 16, 895, 15), (489001, 10, 55, 439, 7),
            (90841, 7, 28, 223, 7), (37321, 7, 28, 223, 11), (14281, 4, 10, 79, 7)]:
    check(*row)
