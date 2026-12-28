"""Finite signed-pivot checks for notes/z121/PIVOT.md; integer arithmetic only."""

from math import isqrt


def states(p, r):
    """All ordered positive row atoms at a given r=1+4G >= 1."""
    G = (r - 1) // 4
    assert G >= 0 and 4 * G + 1 == r
    for s in range(1, (p + G + 1) // 3 + 1):
        for u in range(p // (4 * s) + 1, (p + G + s) // (4 * s - 1) + 1):
            d = 4 * s * u - p
            n = s * u + G * d
            for z in range(1, isqrt(n) + 1):
                if n % z:
                    continue
                for X in {z, n // z}:
                    Y = n // X
                    if (X + u) % d or (Y + s) % d:
                        continue
                    t, v = (X + u) // d, (Y + s) // d
                    A, B = 4 * s * t - 1, 4 * u * v - 1
                    assert A * B - 4 * p * t * v == r
                    yield A, t, v, B


def prod(p, m, w):
    A, t, v, B = m
    a, T, V, b = w
    return A * a + 4 * p * t * V, A * T + t * b, v * a + B * V, B * b + 4 * p * v * T


def signed(n):
    C, x, y, D = n

    def tied(c, z):
        return c == -1 if z == 0 else (c + 1) % (4 * z) == 0

    return (tied(C, x) and tied(D, y)) or (tied(C, y) and tied(D, x))


def partners(p, m, terminals):
    for w in terminals:
        a, T, V, b = w
        for factor in ((-b, T, V, -a), (-a, -T, -V, -b)):
            for n in prod(p, factor, m), prod(p, m, factor):
                if signed(n):
                    yield n, w


def main():
    p = 272329
    assert all(p % i for i in range(2, isqrt(p) + 1))
    m = (30971, 29, 121, 123419)
    n = (-1069, -1, 1, 1019)
    w = (6143, 6, 24, 25535)
    assert pow(m[0], (p - 1) // 2, p) == p - 1
    assert signed(n) and prod(p, w, n) == tuple(-x for x in m)
    assert m in states(p, 5) and w in states(p, 1)
    for p in (409, 577, 2521, 3361, 5569, 33601):
        terminals = tuple(states(p, 1))
        sources = tuple(states(p, 5))
        hits = [m for m in sources if any(partners(p, m, terminals))]
        print(p, 'terminals', len(terminals), 'sources', len(sources), 'pivotable', len(hits))
        if p == 2521:
            print('square signs', [sum(pow(m[0], (p - 1) // 2, p) == s for m in sources)
                                    for s in (1, p - 1)])
            print('example terminal', terminals[0])
        if p == 33601:
            m = (11, 1, 1, 4 * 3055 - 1)
            assert m in sources
            print('UNWIND example', m, 'partners', list(partners(p, m, terminals)))


if __name__ == '__main__':
    main()
