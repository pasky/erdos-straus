"""Exact small checks for notes/z120/TOWER.md §§2,5,8. No external input."""

from fractions import Fraction
from math import gcd, isqrt


def prime(n):
    return n >= 2 and all(n % t for t in range(2, isqrt(n) + 1))


def replay(p, q, m, b, step, u, v):
    """Reconstruct two integer triples, re-extract labels, and extrapolate."""
    assert prime(p) and p % 8 == 1 and q % 4 == 3 and gcd(q, p) == 1
    assert v % u == 0 and u * u % v == 0 and step in (0, 1)
    base = u * u // v
    values = []
    for i, t, d in ((1 + m, b, u), (1 + 2 * m, 2 * b - step, v), (1, step, base)):
        if i > 1:
            assert 0 < t < i
            assert -4 * d % q not in (p % q, p * p % q)
        n = p**i
        x = (n + q) // 4
        assert 4 * x == n + q and x * x % d == 0
        assert (n * p**t + 4 * d) % q == 0
        a = gcd(x, d)
        g, B, C = a * a // d, x // a, d // a
        A, remainder = divmod(p**t * B + C, q)
        assert remainder == 0
        X, Y, Z = row = x, p ** (i - t) * g * A * C, n * g * A * B
        assert min(row) == X and X < Y and X < Z
        assert gcd(*row) == g and gcd(p, A * B * C * g) == 1
        assert sum(Fraction(1, k) for k in row) == Fraction(4, n)
        recovered = gcd(X, Y) ** 2 // gcd(*row)
        assert recovered == d and gcd(X, Y) ** 2 == g * d
        values.append(g)
    if p == 193:
        assert values == [2, 26, 26] and ((p + q) // 4) ** 2 % v
    else:
        assert len(set(values)) == 3
    print('join', p, 'gcds', values, 'output', row)


def all_at(h, p):
    """Positive denominators in increasing order; no assumed valuation pattern."""
    assert prime(p) and p > h
    for x in range(p // h + 1, 3 * p // h + 1):
        n, a = p * x, h * x - p
        for y in range(max(x, n // a + 1), 2 * n // a + 1):
            z, r = divmod(n * y, a * y - n)
            if r == 0 and z >= y:
                yield x, y, z


def strict(p):
    """Exhaustive at 97 and 193 only. Counts by (q,d,r), not by triples."""
    assert p in (97, 193) and prime(p)
    possible = []
    for q in range(3, p, 4):
        x = (p + q) // 4
        hits = {p % q, p * p % q}
        powers = set()
        u = 1
        while u not in powers:
            powers.add(u)
            u = u * p % q
        for d in range(1, x * x + 1):
            if x * x % d or -4 * d % q not in hits:
                continue
            for r in range(2, x * x // d + 1):
                if x * x % (d * r) or r % q not in powers:
                    continue
                if -4 * d * r % q in hits or -4 * d * r * r % q in hits:
                    continue
                possible.append((q, d, r))
                assert x * x % (d * r * r)
    print('strict before last test', p, possible)


if __name__ == '__main__':
    replay(409, 7, 1, 1, 0, 2, 4)
    replay(2521, 55, 88, 9, 0, 2576, 414736)
    replay(3361, 599, 60, 9, 1, 990, 17820)
    replay(193, 15, 12, 2, 1, 1352, 17576)
    for p in (97, 193):
        strict(p)
    for p in (131, 241):
        assert not list(all_at(8, p))
    p = 2689
    assert min(k for k in range(2, p) if pow(k, (p - 1) // 2, p) == p - 1) == 13
    assert min(gcd(*row) for row in all_at(4, p)
               if sum(k % p == 0 for k in row) == 1) == 17
    # Liu II §6.6; now solve at a power of 17 rather than 17 times a new square.
    assert pow(-6, 8, 17) == 16
    assert not any(gcd(*row) == 6 and sum(k % 17 == 0 for k in row) == 1
                   for row in all_at(4, 17))
    for e in (3, 5, 7, 9, 11):
        n = 17**e
        found = False
        for q in range((-n) % 24, 20000, 24):
            if q >= n or not prime(q) or q == 17:
                continue
            for c in range(1, 501):
                b, r = divmod(n + q, 24 * c)
                if r or gcd(b, c) > 1:
                    continue
                a, r = divmod(n * b + c, q)
                if r:
                    continue
                row = 6 * b * c, 6 * a * c, n * 6 * a * b
                assert gcd(*row) == 6 and gcd(17, a * b * c) == 1
                assert sum(Fraction(1, k) for k in row) == Fraction(4, n)
                print('gcd 6 at 17^', e, 'q,A,B,C', (q, a, b, c))
                found = True
                break
            if found:
                break
        if found:
            break
    assert found
    print('controls OK')
