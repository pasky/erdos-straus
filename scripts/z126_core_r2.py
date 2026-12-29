"""Finite instances of notes/z126/CORE.md §§7–10, no data inputs."""

from math import gcd

import z126_core as c


def arm(F, G):
    E = c.E
    return F, G, E(F, G), E(F[:-1], G), E(F, G[:-1]), E(F[:-1], G[:-1]) // 2


def transfer(F, G):
    u, v, w = F
    s, t = G
    p = c.P
    _, _, d, x, y, b = A = arm(F, G)
    assert d == 2 and x * y == p + 4 * b and min(x, y, b) > 0
    e, K = 4 * u * s - p, 4 * v * w - 1
    assert K * e == 4 * w * s + y and t * y == u * K - w + 1
    assert y == 4 * w * b - e and s % y == 0 and K % y == 0
    H, n = s // y, K // y
    assert (u * u * H) % w == 0 and (w - 1) % y == 0
    X, m = u * s, w * H
    g = gcd(X, m)
    a, r = X // g, m // g
    D, rem = divmod(g, r)
    z = a * n - r
    assert not rem and (X, m) == (D * a * r, D * r * r)
    assert 4 * D * r * z == p * n + 1 and a + p * r == e * z
    Y, Z = D * a * z, p * D * r * z
    assert 4 * X * Y * Z == p * (X * Y + Y * Z + Z * X)
    print('p', p, 'A', A, 'e n', e, n, 'D a r z', D, a, r, z, 'triple', X, Y, Z)
    return A, (e, n, 4 * Y - p)


def join(A, D):
    F, G = next(c.joins(A, D))
    a, b, j, d = c.matrix(F)
    assert j % c.P == 0 and c.matrix(G) == (d, j // c.P, c.P * b, a)
    assert len(F) + len(G) == 14 and len(F) % 2 == 1 and min(F + G) > 0
    assert 3 in c.cuts(F, G, 6)
    return F, G


def run():
    c.P = 2521
    D = arm((4, 23, 1), (158, 73))
    assert D[-1] == 3 and D[2] == 4 and D[3] % 8 == 5
    for F, G in (((4, 7, 3), (159, 330)), ((2, 4, 1), (326, 30))):
        A, _ = transfer(F, G)
        join(A, D)
    c.P = 4545
    A, _ = transfer((28, 1, 2), (41, 195))
    assert gcd(c.P, c.E(A[0][:2], ())) > 1 and c.divisors(c.P + 16) == {1, 4561}

    c.P = p = 3835969
    assert p % 840 == 529
    assert all(c.divisors(v) == {1, v} for v in (p, p + 4, (p + 8) // 3))
    assert (p + 8) // 3 % 8 == 3
    A, labels = transfer((54, 14, 11), (17765, 6640))
    D = arm((1534388,), (1, 1, 1, 1))
    assert D[2:] == (4, 5, 767197, 2)
    F, G = join(A, D)
    print('joined', F, G)
    assert all(gcd(p, c.E(F[:i], G[:j])) == 1 for i in range(len(F)) for j in range(len(G)))
    assert c.K((909, 96, 3, 1)) == p
    for j in labels:
        if j >= p:
            continue
        for N in ((p + j) // 4, (p * j + 1) // 4):
            hits = [(d, t) for d in c.divisors(N) for t in c.divisors((j + 1) // 4)
                    if (d + t) % j == 0]
            print('K4 label check', j, N, hits)
            assert not hits


if __name__ == '__main__':
    run()
