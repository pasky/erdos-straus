"""Exact control replays for notes/z124/PATCH.md. No census."""

from itertools import combinations
from math import gcd, isqrt

from z123_seam import mat, prime, private_i, turns
from z123_verify import allpairs, costs, graph, ii_control, runs, top


def divisors(n):
    for i in range(1, isqrt(n) + 1):
        if n % i == 0:
            yield i
            if i * i != n:
                yield n // i


def reduce_form(p, a, z, c):
    assert z % 2 == 0 and a * c - z * z == p
    while True:
        a, c = sorted((a, c))
        if abs(z) < a:
            return a, abs(z), c
        z = (z + a) % (2 * a) - a
        c = (p + z * z) // a


def row_support(p):
    # Reduced z>0: z² <= kD r z <= 2p. Try all smaller/larger first diagonals.
    support = {(1, 0, p)}
    for z in range(2, isqrt(2 * p) + 1, 2):
        n = p + z * z
        for a, b in combinations(sorted(divisors(n)), 2):
            x = gcd(a, b)
            r, s = a // x, b // x
            D = n // (r * s)
            for e in (-1, 1):
                k, rem = divmod(s - e * r, 2 * z)
                if rem or z > k * D * r:
                    continue
                for d in (a, b):
                    support.add(reduce_form(p, d, z, n // d))
    return support


def prefixes(word):
    yield ()
    for j, t in enumerate(word):
        for k in range(1, t + 1):
            yield word[:j] + (k,)


def fixed_control(p, X, Y, center):
    a, z, c = center
    assert prime(p) and mat(p, X, Y) == (-a, z, z, -c) and 0 < z < min(a, c)
    assert (len(X) + len(Y) - 1) // 2 == 3
    assert all(U != V[::-1] for U, V in ii_control(p))


def signed_changes(p, F):
    for i, j in combinations(range(len(F)), 2):
        def delta(x, y):
            W = list(F)
            W[i] += x
            W[j] += y
            _, b, c, _ = mat(p, W, ())
            return b - c
        assert delta(0, 0) == 0
        B, C = delta(1, 0), delta(0, 1)
        A = delta(1, 1) - B - C
        assert A * B * C != 0
        for d in divisors(abs(B * C)):
            for h in (d, -d):
                x, r = divmod(h - C, A)
                y, s = divmod(B * C // h - B, A)
                if not r and not s:
                    assert x == y == 0


def locked(p, X, Y):
    F = X[:-1] + (X[-1] + Y[-1],) + Y[-2::-1]
    assert F == (488, 2, 2, 1, 3, 4, 4)
    signed_changes(p, F)
    orbit = {(67, 52, 155), (59, 44, 163)}
    assert orbit.isdisjoint(row_support(p))
    for u, z, k in orbit:
        assert ((u + k) // 2 - z, (k - u) // 2, (u + k) // 2 + z) in orbit
        a = u - z
        assert not any(b % 4 == 2 and (p + a*a) // b % 4 == 3 and (b + 1) % (a*a) == 0
                       for b in divisors(p + a*a))
    folds = 0
    for P in prefixes(F):
        for Q in prefixes(F[::-1]):
            a, b, c, d = mat(p, P, Q)
            assert abs(a + d) != abs(c - b)
            if b * c <= 0:
                continue
            h, j = gcd(*P[::2], *Q[1::2]), gcd(*Q[::2], *P[1::2])
            g = gcd(b, c)
            if h*h % (abs(c) // g) or j*j % (abs(b) // g):
                continue
            assert b == c and gcd(h, j) == 1 and sum(P) + sum(Q) == sum(F)
            folds += 1
    assert folds == sum(F) + 1
    for u, v in turns(p, F):
        assert not private_i(p, u, v) and not private_i(p, v, u)
    assert list(turns(p, F))[-1] == (4, 480)
    assert mat(p, (4, 37, 26), (481, 2, 74)) == (p, 0, 0, 1)
    print('7681: no row on either mate; 21 signed pair tests; folds:', folds)
    # Replay the four prescribed cells of the mate calibration (Opus B F1/F3).
    cells, out, inc, _ = graph(p)
    d = costs(out)
    for a, z, c, size in ((155, 52, 67, 1), (67, 52, 155, 2),
                          (59, 44, 163, 10), (163, 44, 59, 10)):
        i = cells.index((-a, z, z, -c))
        n, states = top(i, d)
        pairs = {(runs(f), runs(g)) for group in allpairs(states, d, inc).values() for f, g in group}
        assert n == 3 and len(pairs) == size
        if a == 155:
            assert pairs == {(X, Y)}
        if a == 67:
            assert pairs == {((31, 42), (62, 6, 1, 1, 1)), ((484, 3, 1, 1), (4, 8, 2, 1))}
        if a == 59:
            assert ((17, 39, 2, 5), (113, 183, 1)) in pairs
        print('7681:', (a, z, c), 'shortest halves:', size)


def main():
    p = 193
    fixed_control(p, (25, 3, 1, 3), (2, 4, 10), (11, 4, 19))
    fixed_control(p, (25, 3, 1, 2), (2, 4, 11), (19, 4, 11))
    assert mat(p, (25, 1), (2,)) == (-7, 10, 50, -99)
    assert mat(p, (25, 1, 10), (2, 5, 5)) == (p, 0, 0, 1)
    p = 3361
    fixed_control(p, (872, 1, 1, 1), (1, 7, 5), (103, 48, 55))
    assert mat(p, (872,), (1, 7, 1)) == (-59, 52, -34, -27)
    fixed_control(p, (873, 1, 1, 1), (1, 7, 1, 3), (31, 24, 127))
    assert (55, 48, 103) not in row_support(p) and (31, 24, 127) in row_support(p)
    assert mat(p, (1, 290, 29), (841, 10, 29)) == (p, 0, 0, 1)
    p = 7681
    X, Y = (488, 2, 1), (4, 4, 3, 1, 1)
    fixed_control(p, X, Y, (155, 52, 67))
    fixed_control(p, (31, 42), (62, 6, 1, 1, 1), (67, 52, 155))
    assert mat(p, (31, 9), (62,)) == (-7, 2, 62, -1115)
    assert mat(p, (31, 9, 1922), (62, 279, 1)) == (p, 0, 0, 1)
    fixed_control(p, (484, 3, 1, 1), (4, 8, 2, 1), (67, 52, 155))
    fixed_control(p, (17, 39, 2, 5), (113, 183, 1), (59, 44, 163))
    assert mat(p, (17,), (113, 6)) == (-3, -226, -2, -2711)
    assert mat(p, (17, 678, 1), (113, 6, 1921)) == (p, 0, 0, 1)
    locked(p, X, Y)
    print('PATCH: OK')


if __name__ == '__main__':
    main()
