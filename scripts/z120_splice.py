"""Finite checks for notes/z120/SPLICE.md. Python ≥3.10; no imports from other lanes."""

from itertools import combinations
from math import gcd, isqrt
from pathlib import Path


I = 1, 0, 0, 1


def mul(M, N):
    a, b, c, d = M
    e, f, g, h = N
    return a * e + b * g, a * f + b * h, c * e + d * g, c * f + d * h


def inv(M):
    a, b, c, d = M
    assert a * d - b * c == 1
    return d, -b, -c, a


def H(p):
    return 0, 1, p, 0


def mat(digs):
    M = I
    for j, k in enumerate(digs):
        M = mul(M, (1, -2 * k, 0, 1) if j % 2 else (1, 0, 2 * k, 1))
    return M


def state(p, X, Y):
    return mul(inv(Y), mul(H(p), X))


def pay(p, s, t, v, w):
    q = 4 * s * t - 1
    assert s * t == v * w and (p + 4 * s * w) % q == 0
    a = gcd(s, w)
    m, k = s // a, w // a
    assert t % k == 0 and v % m == 0 and t // k == v // m
    d = t // k
    b, rem = divmod(p * d + a, q)
    assert rem == 0 and b > 0
    x, y, z = m * k * a * b, p * d * m * k * a, p * d * m * k * b
    assert 4 * x * y * z == p * (x * y + x * z + y * z)
    f, g = (k * b, v, w), (s, t, m * b)
    assert state(p, mat(f), mat(g)) == H(p)
    assert state(p, mat((k * b,)), mat((s, t))) == (-2 * w, -q, -((a + b) // d), -2 * s)
    return f, g


def divisors(n):
    for i in range(1, isqrt(n) + 1):
        if n % i == 0:
            yield i
            if i * i != n:
                yield n // i


def screen(p):
    # First contact only; a positive hit is checked as an integer identity.
    for n in range(1, 1001):
        for s in divisors(n):
            for w in divisors(n):
                if (p + 4 * s * w) % (4 * n - 1) == 0:
                    f, g = pay(p, s, n // s, n // w, w)
                    return n, f, g
    raise ValueError(f'No contact in n≤1000 at {p}')


def all_ii(p):
    # 4Dab-p=e>=1, e<=a+b; assume a<=b then add reversals.
    for D in range(1, (p + 2) // 4 + 1):
        a = 1
        while (4 * D * a - 1) * a <= p + a:
            for b in range(max(a, 1 + p // (4 * D * a)), (p + a) // (4 * D * a - 1) + 1):
                d, r = divmod(a + b, 4 * D * a * b - p)
                if r == 0:
                    for m in divisors(D):
                        k = D // m
                        if gcd(m, k) == 1:
                            f, g = pay(p, m * a, d * k, d * m, k * a)
                            yield f, g
                            if a != b:
                                yield f[::-1], g[::-1]
            a += 1


def word(digs):
    return ''.join('AB'[i % 2] * k for i, k in enumerate(digs))


def words(pair):
    return tuple(map(word, pair))


def prefixes(w):
    M = I
    yield M
    for letter in w:
        M = mul(M, (1, 0, 2, 1) if letter == 'A' else (1, -2, 0, 1))
        yield M


def cut(p, pair, at):
    return state(p, *(list(prefixes(w))[i] for w, i in zip(pair, at)))


def wind(p, pair):
    assert cut(p, pair, tuple(map(len, pair))) == H(p)
    assert all(w[0] == w[-1] == 'A' and 'B' in w for w in pair)
    n, r = divmod(sum(a != b for w in pair for a, b in zip(w, w[1:])), 4)
    assert r == 0
    return n


def seam(p, left, lcut, right, rcut, y20):
    M = cut(p, left, lcut)
    assert M == cut(p, right, rcut)
    a, b, c, d = mul((0, 1, 1, 0), M)  # Original g chart
    # iy maps into the open g quadrangle iff |Re| < min(1, squared modulus).
    assert abs(a * c * y20**2 + 400 * b * d) < min(
        a * a * y20**2 + 400 * b * b, c * c * y20**2 + 400 * d * d)
    return (a, b, c, d), tuple(x[:i] + y[j:] for x, i, y, j in zip(left, lcut, right, rcut))


def one_pass_edges(p, pair):
    # All asynchronous cuts on the four words, even at nonoverlapping charts.
    # Each edge is (tail state, tape, letter), with a deterministic head.
    edges = set()
    for f, g in (pair, pair[::-1]):
        for u, v in ((f, g), (f[::-1], g[::-1])):
            right = list(prefixes(v))
            for i, X in enumerate(prefixes(u)):
                for j, Y in enumerate(right):
                    M = state(p, X, Y)
                    if i < len(u):
                        edges.add((M, 0, u[i]))
                    if j < len(v):
                        edges.add((M, 1, v[j]))
    return edges


def reachable(p, edges, target):
    f, g = target
    reach = {(0, 0)}
    right = list(prefixes(g))
    for i, X in enumerate(prefixes(f)):
        for j, Y in enumerate(right):
            if (i, j) not in reach:
                continue
            M = state(p, X, Y)
            if i < len(f) and (M, 0, f[i]) in edges:
                reach.add((i + 1, j))
            if j < len(g) and (M, 1, g[j]) in edges:
                reach.add((i, j + 1))
    return (len(f), len(g)) in reach


def projected(p, P, Q, R):
    # Scope: (10), not a test of the asymptotic construction or general ES.
    u = P[0]
    a, b, c, d = mat(R)
    q = abs(d)
    assert u >= Q[0] and 4 * q * q < p and (2 * u * d + c) % p == 0
    n = (2 * u * d + c) // p * (1 if d > 0 else -1)
    assert n % 2 == 0 and 0 < n < q and gcd(n, q) == 1
    assert (p * n * (b if d > 0 else -b) + 1) % q == 0
    for end in range(2, len(Q), 2):
        _, h, k, D = mat(Q[:end])
        if h * q == n * D:
            assert D == d and (p * b - k) % (2 * d) == 0
            z = (p * b - k) // (2 * d)
            assert z > 0
            out = (u,) + R[::-1], Q[:end] + (z,)
            assert wind(p, words(out)) * 4 == end + len(R)
            return out
    raise AssertionError('missing forced convergent')


def positive_runs(a, b, c, d):
    # Strip nearest even multiples. Merely a source of examples, capped at 63 runs.
    out = []
    for i in range(63):
        if c == 0:
            return tuple(out) if (a, b, d) == (1, 0, 1) else ()
        if i % 2:
            m = (-a + c) // (2 * c)
            a, b = a + 2 * m * c, b + 2 * m * d
        else:
            m = (c + a) // (2 * a)
            c, d = c - 2 * m * a, d - 2 * m * b
        if m <= 0:
            break
        out.append(m)
    return ()


def challenge():
    # Distinct from testing known winding-one targets: P may have only three
    # runs while the partner is long. Test (10) in either orientation, without
    # assuming the compelled convergent has length two.
    controls = hits = deep = 0
    for p in (17, 41, 73, 97, 193, 241, 409, 577):
        for u in range(1, (p + 1) // 2):
            for v in range(1, p):
                if (4 * u * v - 1) % p == 0:
                    continue
                w = -u * pow(1 - 4 * u * v, -1, p) % p
                a, b, c, d = mat((u, v, w))
                assert c % p == 0
                partner = positive_runs(d, c // p, p * b, a)
                if not partner:
                    continue
                controls += 1
                assert mat(partner) == (d, c // p, p * b, a)
                for P, Q in (((u, v, w), partner), (partner, (u, v, w))):
                    if P[0] < Q[0]:
                        continue
                    for D in range(3, 1 + isqrt(p) // 2, 2):
                        C = 2 * P[0] * D % p
                        if C % 2 or C >= D or gcd(D, C) > 1:
                            continue
                        x, y = D, C
                        ds = []
                        while y:
                            t = -(-x // y)
                            if t % 2:
                                break
                            ds.append(t // 2)
                            x, y = y, y * t - x
                        if not y:
                            out = projected(p, P, Q, tuple(ds[::-1]))
                            hits += 1
                            deep += int(len(out[0]) + len(out[1]) > 6)
    print('positive controls', controls, 'lift hits', hits, 'higher degree', deep)


def check409():
    p = 409
    # Simple §2 hit, with spare first A in the first input.
    f, g = (118, 192, 4), (1, 2, 2, 9, 1, 1, 1, 1, 1, 1, 26)
    h, k = (26, 1, 1, 1, 1, 1, 1, 2, 15, 2, 1), (4, 283, 117)
    assert wind(p, words((f, g))) == wind(p, words((h, k))) == 3
    out = pay(p, *g[:2], *h[-2:])
    assert f[0] >= out[0][0] and k[-1] >= out[1][-1]
    assert projected(p, k[::-1], h[::-1], g[:2]) == out
    print('single', out)

    left = words(((2, 15, 110), (52, 1, 1, 1, 1, 1, 1, 1, 1, 4, 1)))
    middle = words(((1, 5, 1, 2, 1, 1, 1, 1, 1, 10, 1), (108, 26, 105)))
    right = words(((36, 13, 28), (3, 2, 1, 1, 1, 1, 1, 3, 1, 1, 4)))
    triples = [left, middle, right]
    assert [wind(p, w) for w in triples] == [3, 3, 3]
    i, j, k = (9, 52), (10, 123), (12, 127)
    l = len(right[0]) - 25, len(right[1]) - 4
    M, lm = seam(p, left, i, middle, j, 40)
    N, mr = seam(p, middle, k, right, l, 1)
    assert wind(p, lm) == wind(p, mr) == 2
    _, out = seam(p, left, i, mr, j, 40)
    assert out == words(pay(p, 52, 4, 8, 26)) and wind(p, out) == 1
    print('double', M, N, 'jumps -1 -1')
    targets = set(map(words, all_ii(p)))
    graphs = [one_pass_edges(p, w) for w in triples]
    assert reachable(p, set.union(*graphs), out)
    for g0, g1 in combinations(graphs, 2):
        available = g0 | g1
        assert not any(reachable(p, available, w) for w in targets)
    print('edge sets', *(len(g) for g in graphs), 'targets', len(targets), 'two-source hits 0')


if __name__ == '__main__':
    check409()
    challenge()
    for p in (9, 25, 49, 121, 625, 4545):
        assert not list(all_ii(p))
    for p in (131, 241):
        hits = list(all_ii(p))
        assert hits and all((g[0] // gcd(f[-1], g[0]) * (f[-1] // gcd(f[-1], g[0]))) % 2
                            for f, g in hits)
    zeros = Path('data/z58/screens/star_prime_zeros.txt').read_text().splitlines()
    for p in [193, 241, 2521, 3361, 66529] + [int(t) for t in zeros if t.isdigit()]:
        print(p, *screen(p))
