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


def adjacent_checks(p, sources):
    labels = set()
    for A, t, v, B in sources:
        d = (A + 1) // (4 * t) * ((B + 1) // (4 * v)) * 4 - p
        labels.update((d, 5 * d, A, B))
    print('adjacent labels', len(labels))
    for k in sorted(labels):
        assert k % 4 == 3 and k % p != 0
        for name, n in [('ordinary', p * ((p + k) // 4)),
                        ('static', p * ((1 + k) // 4)),
                        ('dual', (1 + p * k) // 4)]:
            residues = set()
            for i in range(1, isqrt(n) + 1):
                if n % i == 0:
                    residues.update((i % k, (n // i) % k))
            if any((-x) % k in residues for x in residues):
                print('split', k, name)


def shift_three_checks():
    # The dual launch at the ordinary pivot trap.
    p = 2521
    assert 4 * 1891 == 3 * p + 1 and 4 * 29 * 326 == 15 * p + 1
    assert (29 + 1891) % 3 == (326 + 1) % 3 == (29 + 1) % 15 == 0
    assert pow(29, (p - 1) // 2, p) == p - 1
    # The two-sheet failure at five and an ES solution elsewhere.
    p = 14281
    for n in (p, 3571, 10711, 1787, 26777):
        assert all(n % i for i in range(2, isqrt(n) + 1))
    assert [4 * 3571, 4 * 10711, 8 * 1787, 8 * 26777] == [
        p + 3, 3 * p + 1, p + 15, 15 * p + 1]
    assert 3571 % 3 == 10711 % 3 == 1 and 1787 % 15 == 26777 % 15 == 2
    a, b, c = 3572, 8054484, 76517598
    assert 4 * a * b * c == p * (a * b + a * c + b * c)


def main():
    shift_three_checks()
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
            adjacent_checks(p, sources)
        if p == 33601:
            m = (11, 1, 1, 4 * 3055 - 1)
            assert m in sources
            print('UNWIND example', m, 'partners', list(partners(p, m, terminals)))


if __name__ == '__main__':
    main()
