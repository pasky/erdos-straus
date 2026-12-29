"""Finite checks for notes/z126/CORE.md; standard Python, no tables as input."""

from math import gcd, isqrt

P = 2521


def divisors(n):
    return {d for i in range(1, isqrt(n) + 1) if n % i == 0 for d in (i, n // i)}


def payments():
    """All unordered ES triples and every label of one of their three pivots."""
    sol, labels, traces = set(), set(), set()
    for x in range(P // 4 + 1, 3 * P // 4 + 1):
        n, k = P * x, 4 * x - P
        D = divisors(x)
        for d in {a * b * h for a in D for b in D for h in (1, P, P * P)}:
            if d > n or (n + d) % k:
                continue
            y, z = (n + d) // k, (n + n * n // d) // k
            if y < x:
                continue
            assert 4 * x * y * z == P * (x * y + x * z + y * z)
            sol.add((x, y, z))
            for w in (x, y, z):
                if w % P:
                    labels.add(4 * w - P)
                else:
                    j = 4 * (w // P) - 1
                    labels.add(j // P if j % P == 0 else j)
            if y % P == z % P == 0:
                traces.add((y + z) // P)
            else:
                b, c = sorted((y, z), key=lambda w: w % P == 0)
                assert b % P and c % P == 0
                t, r = divmod((c // P) * (x + b) ** 2, x * b)
                assert r == 0
                traces.add(t)
    return sol, labels, traces


def K(F):
    x, y = 0, 1
    for a in F:
        x, y = y, 2 * a * y - x
    return y


def E(F, G):
    return K(F) * K(G) - (P * K(F[1:]) * K(G[1:]) if F and G else 0)


def matrix(F):
    a, b, c, d = 1, 0, 0, 1
    for i, t in enumerate(F):
        if i % 2:
            b -= 2 * t * a
            d -= 2 * t * c
        else:
            a += 2 * t * b
            c += 2 * t * d
    return a, b, c, d


def arms():
    """TILT (2), bounding only one shuffle per word. Return normalized tuples."""
    left, right = set(), set()

    def walk(F, G, d, x, y, z):
        n = len(F) + len(G)
        if n == 5:
            if not len(F) % 2:
                F, G, x, y = G, F, y, x
            assert d == E(F, G) and x == E(F[:-1], G)
            assert G and y == E(F, G[:-1]) and z == E(F[:-1], G[:-1])
            arm = (F, G, d, x, y, z // 2)
            assert z % 2 == 0
            if d == 2:
                assert x % 4 == y % 4 == 1 and gcd(*F[::2], *G[1::2]) == 1
                left.add(arm)
            elif x % 8 == 5:
                assert y % 8 == 5 and gcd(*F[::2], *G[1::2]) == 1
                right.add(arm)
            return
        for _ in range(2):
            if n == 4:
                targets = [a for a in (2, 4) if (a + x) % (2 * d) == 0]
            else:
                targets = range((-x - 1) % (2 * d) + 1,
                                2 + (n + 1) * isqrt(P), 2 * d)
            for a in targets:
                j = (a + x) // (2 * d)
                walk(F + (j,), G, a, d, 2 * j * y - z, y)
            F, G, x, y = G, F, y, x

    walk((), (), 1, 0, 0, -P)
    return left, right


def joins(L, R):
    """Both straight choices and both crossed factorizations; up to global swaps."""
    F, G, a, x, y, _ = L
    U, V, c, X, Y, _ = R
    for _ in range(2):
        q = 3
        b = (x + q) // (2 * a)
        h = (a + c) // (2 * q)
        j = (X + q) // (2 * c)
        k = ((P + c * ((P + q * y) // a)) // q + Y) // (2 * c)
        yield F + (b, h, j) + U[::-1], G + (k,) + V[::-1]
        F, G, x, y = G, F, y, x
        U, V, X, Y = V, U, Y, X
    for q in divisors(P + a * c):
        if q % 8 == 3:
            t = (P + a * c) // q
            yield (F + ((x + q) // (2 * a), (t + Y) // (2 * c)) + V[::-1],
                   G + ((y + t) // (2 * a), (q + X) // (2 * c)) + U[::-1])


def cuts(F, G, n):
    return {E(F[:i], G[:n-i]) for i in range(len(F)) if 0 <= n-i < len(G)}


def run():
    assert divisors(P) == {1, P}
    assert all(q % 4 == 1 for q in divisors(P + 4))
    assert {q for q in divisors(P + 8) if q % 4 == 3} == {3, 843}
    sol, paid, traces = payments()
    print('ES triples:', len(sol), 'pivots:', sorted(paid), 'traces:', sorted(traces))
    for n in range(2, 7):
        qset = {q for a in range(1, n) for q in divisors(n) | divisors(P + 4 * a * (n - a))
                if q % 4 == 3}
        print('half-sum', n, 'pivots:', sorted(qset), 'paid:', sorted(qset & paid))
    L, R = arms()
    print('arms:', len(L), len(R), 'least common b:', min({l[-1] for l in L} & {r[-1] for r in R}))
    mid = set()
    locked = set()
    total = misses = shared = 0
    for l in L:
        for r in R:
            for F, G in joins(l, r):
                assert len(F) + len(G) == 14 and len(F) % 2 and min(F + G) > 0
                a, b, c, d = matrix(F)
                assert c % P == 0 and matrix(G) == (d, c // P, P * b, a)
                assert not {(abs(a + d) + sign * 2) // 4 for sign in (-1, 1)} & traces
                qs = cuts(F, G, 6)
                assert 3 in qs and all(3 * q > P for q in qs - {3})
                mid.update(qs)
                allq = qs | cuts(F, G, 2) | cuts(F, G, 10)
                total += 1
                if not allq & paid:
                    misses += 1
                if l[-1] == r[-1] == 3:
                    assert not allq & paid
                    shared += 1
                    locked.add((F, G))
    assert not mid & paid
    print('join records:', total, 'different middle labels:', len(mid),
          'first three:', sorted(mid)[:3], 'all-cut misses:', misses)
    print('common b=3:', shared, 'distinct outputs in these orientations:', len(locked))
    l0 = ((1, 1, 44), (842, 4), 2, 77, 33, 5)
    l1 = ((13, 2, 3), (49, 9), 2, 77, 33, 5)
    r0 = ((1, 1, 43), (842, 10), 4, 197, 13, 5)
    assert l0 in L and l1 in L and r0 in R
    for l in (l0, l1):
        F, G = next(joins(l, r0))
        print('example:', F, G, 'paid:', sorted(paid & set.union(*(cuts(F, G, n) for n in (2, 6, 10)))))


if __name__ == '__main__':
    run()
