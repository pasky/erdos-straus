"""CHORD: unseeded batches, late sign change and routed payments.

    (ulimit -v 680000; timeout 90 uv run --offline --no-project python -B scripts/z127_chord.py)

Storage: no list of all p switches or rows. In each of the three replays fewer than
1500 labels are retained. The scan is independent of the height bound.
"""

from fractions import Fraction
from math import isqrt


def centered(x, p):
    return (x + p // 2) % p - p // 2


def switches(p, x):
    """All internal switches of G_x; yield (index, relative matrix)."""
    a, b, c, d = p, 0, -x, 1  # [a,2b;-2c,d]
    while True:
        # Subtract a nearest even multiple of the second row, then the first.
        t = (a - 2 * c) // (-4 * c)
        a, b = a + 4 * t * c, b - t * d
        yield centered(-b * pow(d, -1, p), p), (a, b, c, d)
        t = (2 * c + a) // (2 * a)
        c, d = c - t * a, d + 4 * t * b
        if not c:
            assert a == 1 and d == p
            return
        yield centered(-b * pow(d, -1, p), p), (a, b, c, d)


def scan(p, last):
    assert p % 4 == 1 and all(p % i for i in range(2, isqrt(p) + 1))
    # Reflection halves the scan. Count occurrences, not distinct indices.
    old = set()
    layers = []
    for i in range(last + 1):
        now = {}
        for x in range(1, p // 2 + 1):
            if x in old:
                continue
            new = 0
            for y, _ in switches(p, x):
                if abs(y) not in old:
                    if new:
                        break
                    new = y
            else:
                assert new
                now[x], now[-x] = new, -new
        assert all(now[y] == x for x, y in now.items())
        negatives = sum(pow(x, p // 2, p) != 1 for x in now)
        print(p, i, len(now), negatives, flush=True)
        layers.append(now)
        old.update(map(abs, now))
    return layers


def route(p, a, layers):
    d, rem = divmod(p + 32, a)
    assert not rem and p % 48 == 25 and a % 8 == d % 8 == 5
    x = centered(4 * pow(d, -1, p), p)
    y = centered(-2 * pow(d, -1, p), p)
    for u, v, b, c in ((x, y, 2, -4), (y, x, -4, 2)):
        assert layers[3][u] == v and pow(u, p // 2, p) == p - 1
        w = list(switches(p, u))
        assert len(w) == 7 and w[3] == (v, (a, b, c, d))
    f, g = (a, d) if a % 3 == 0 else (d, a)
    assert f % 3 == 0
    r = 3 * g if a % 16 == 5 else f // 3
    e = (p + 32) // r
    assert r * e == p + 32 and r % 16 == 15
    n = (p + e) // 4
    k = (r + 1) // 16
    assert n == 4 * (e * k - 2)
    dens = n, p * n * k // 2, 4 * p * k
    assert sum(Fraction(1, z) for z in dens) == Fraction(4, p)
    print('route', p, (x, y), (a, d), (r, e), dens)


if __name__ == '__main__':
    for prime, diag in ((2521, 37), (20521, 13), (5829961, 13)):
        route(prime, diag, scan(prime, 3))
