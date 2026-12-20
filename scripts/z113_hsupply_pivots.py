"""Compare the p-centered price with z82's real normal form (HSUPPLY §10).

Vectors are primitive numerator triples of the three shares, not denominators.
"""

from collections import Counter
from itertools import combinations_with_replacement
from math import gcd, prod

from z113_hsupply_slots import coprime_pairs, factor, square_divisors


def pivot(u, i):
    z = [v * u[i] for v in u]
    z[i] = (sum(u) - u[i])**2
    g = gcd(*z)
    return tuple(v // g for v in z)


def vp(u, p):
    e = 0
    while u % p == 0:
        u //= p
        e += 1
    return e


def classify(u, p):
    """Return the unique integral payment (sorted denominators), or None."""
    assert min(u) > 0 and gcd(*u) == 1 and p % 4 == 1
    d = 16 * prod(u)
    if sum(u)**2 % (d // p**vp(d, p)):
        return None
    guard = sum(u)**4
    while True:
        # Stop real growth that cannot lead to a positive-price center.
        if sum(u)**2 * max(u) > guard * prod(u):
            return None
        h = vp(sum(u), p)
        (i, a), (j, b), (k, c) = sorted((vp(x, p) - h, x) for x in u)
        if (i, j, k) == (0, 0, 1):
            break
        if i or j <= 0 or gcd(j, k) != 1:
            return None
        u = pivot(u, u.index(a))
    L = sum(u) // 4
    x, y, z = a, b, c // p
    q, r, t = (v // gcd(v, L) for v in (x, y, z))
    a, c, F = x // q**2, y // r**2, z // t**2
    J, rem = divmod(L, a * c * F * q * r * t)
    assert not rem and J > 0
    H = a * c * J
    d = 4 * H - p * t
    if d <= 0 or min(t, d) != 1:
        return None
    if t == 1:
        return tuple(sorted((H, p * a * F * J, p * c * F * J)))
    return tuple(sorted((p * H, a * F * J, c * F * J)))


def normal(u):
    """z82, CAP_TO_ES §1: pivot the unique majority until none remains."""
    while 2 * max(u) > sum(u):
        u = pivot(u, u.index(max(u)))
    return tuple(sorted(u))


def paid(p):
    points = {}
    for x in range(p // 4 + 1, 3 * p // 4 + 1):
        k, n = 4 * x - p, p * x
        for d in square_divisors(factor(n)):
            if d > n or (n + d) % k or (n + n**2 // d) % k:
                continue
            y, z = (n + d) // k, (n + n**2 // d) // k
            if x <= y:
                w = (y*z, z*x, x*y)
                u = tuple(v // gcd(*w) for v in w)
                key = normal(u)
                assert key not in points
                points[key] = (x, y, z)
    return points


def launches(p):
    for x in range(1, p + 1):
        if x % p == 0:
            continue
        for u, v in coprime_pairs(x):
            if 4*x > p:
                if u <= v and (u + v) % (4*x - p) == 0:
                    yield u, v, p * ((u + v) // (4*x - p))
                if (u + p*v) % (4*x - p) == 0:
                    yield u, p*v, p * ((u + p*v) // (4*x - p))
            if (u + p*v) % (4*x - 1) == 0:
                yield u, p*v, (u + p*v) // (4*x - 1)


def check(p, small):
    points = paid(p)
    counts = Counter()

    def compare(u, expected):
        assert classify(u, p) == expected, (p, u, expected)
        counts[bool(expected)] += 1

    if small:
        for u in combinations_with_replacement(range(1, 75), 3):
            if gcd(*u) == 1:
                compare(u, points.get(normal(u)))
    for u in launches(p):
        expect = points.get(normal(u))
        compare(u, expect)
        for i in range(3):
            v = pivot(u, i)
            compare(v, expect)
            compare(pivot(v, (i+1) % 3), expect)
    print(p, 'payments:', len(points), 'checks:', counts.total(), 'positive:', counts[True])


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('run without -O')
    for p in (5, 13, 17, 29, 37, 97, 193, 241, 2521, 3361):
        check(p, p <= 37)
