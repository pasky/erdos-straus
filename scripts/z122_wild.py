"""Tiny exact controls for notes/z122/WILD.md; no census or asymptotic test."""

from fractions import Fraction
from math import gcd, isqrt


def divisors(n):
    for i in range(1, isqrt(n) + 1):
        if n % i == 0:
            yield i
            if i * i != n:
                yield n // i


def prime(p):
    return p > 1 and all(p % i for i in range(2, isqrt(p) + 1))


def negative(a, p):
    return pow(a, (p - 1) // 2, p) == p - 1


def check_path(p, x, u, v, t, k, z):
    # Path with labels r=ut-1 and s, intermediate vertex z, endpoint k.
    start = t * (u * x + v)
    r = u * t - 1
    product = t * v * x
    s, rem = divmod(product, r)
    assert not rem and r >= 2 and s >= 2
    assert prime(p) and p % 24 == 1 and x % 4 == k % 4 == 3
    assert gcd(u, v) == 1 and negative((1 + r) * product, p)
    assert len({start, z, k}) == 3 and 0 < min(start, z, k) <= max(start, z, k) < p
    assert p + start == r * z and p + z == s * k
    print('open', p, (start, z, k), (r, s))
    return start


def misses(p, level):
    assert 0 < level < p and level % 4 == 3
    for n in (p * ((p + level) // 4), p * ((level + 1) // 4), (p * level + 1) // 4):
        ds = list(divisors(n))
        # Every pair uv|n occurs; large n here still has very few divisors.
        assert len(ds) < 200
        assert all((u + v) % level for u in ds for v in ds if n % (u * v) == 0)
    print('all slots shut', level)


# Cost three and the two-edge lift. No general solver is used.
check_path(409, 11, 3, 5, 2, 23, 97)
assert 409 + 11 == 84 * 5 and 409 + 5 == 2 * 207 and 409 + 207 == 56 * 11
assert negative(84, 409)
assert sum(Fraction(1, d) for d in (3920, 105, 409 * 2352)) == Fraction(4, 409)

# No marked return with H<=3 at this prime. Every potential start satisfies
# x=3 mod 4; y must divide (p+x)/4. Test both returns even without simplicity.
p = 1201
assert prime(p)
for x in range(3, p, 4):
    for y in divisors((p + x) // 4):
        if y % 4 == 1 and negative((p + x) // y, p):
            assert (p + y) % x and (p + (p + y) // 2) % x
print('no marked H<=3', p)

p = 104161
start = check_path(p, 379, 6, 5, 1, 331, 21288)
assert (379 * 331 - 1) % (4 * 6**2)
for level in (379, 331, start):
    misses(p, level)
