"""Exact formal 4545 control for notes/z126/MIN.md. Standard library only."""

from collections import Counter, defaultdict
from itertools import product
from math import gcd, isqrt

N = 4545


def k(word):
    a, b = 1, 0
    for w in word:
        a, b = 2 * w * a - b, a
    return a


def matrix(word):
    a, b, c, d = 1, 0, 0, 1
    for i, t in enumerate(word):
        if i % 2:
            b, d = b - 2 * t * a, d - 2 * t * c
        else:
            a, c = a + 2 * t * b, c + 2 * t * d
    return a, b, c, d


def profile(f, g, units=True):
    assert len(f) % 2 == len(g) % 2 == 1 and len(f) + len(g) == 14
    a, b, c, d = matrix(f)
    A, B, C, D = matrix(g)
    assert (a, N * b, c, d) == (D, C, N * B, A)
    levels = [[] for _ in range(13)]
    for i, j in product(range(len(f)), range(len(g))):
        v = k(f[:i]) * k(g[:j])
        if i and j:
            v -= N * k(f[1:i]) * k(g[1:j])
        assert v > 0 and (not units or gcd(v, N) == 1)
        levels[i + j].append((v, i, j))
    h = tuple(min(row)[0] for row in levels)
    # Check every choice of successive minimizers, also at ties.
    opts = [[(i, j) for v, i, j in row if v == m] for m, row in zip(h, levels)]
    for left, right in zip(opts, opts[1:]):
        assert all(i <= I and j <= J for (i, j), (I, J) in product(left, right))
    sums = tuple(h[s] + h[s + 2] for s in range(1, 10, 2))
    return h, sums, opts


def halves():
    # One step changes a label by at most floor(sqrt(N-1)) on a
    # minimum shuffle, also for the reversed lists. No floating point.
    delta = isqrt(N - 1)
    rows = defaultdict(set)

    def visit(d, x, y, z, f, g):
        if len(f) + len(g) == 6:
            rows[d, x % (2 * d), y % (2 * d), len(f) % 2].add((x, y, f, g))
            return
        for i in range(x // (2 * d) + 1, (d + delta + x) // (2 * d) + 1):
            t = 2 * i * d - x
            if t >= d - delta and gcd(t, N) == 1:
                visit(t, d, 2 * i * y - z, y, f + (i,), g)
        for j in range(y // (2 * d) + 1, (d + delta + y) // (2 * d) + 1):
            t = 2 * j * d - y
            if t >= d - delta and gcd(t, N) == 1:
                visit(t, 2 * j * x - z, d, x, f, g + (j,))

    visit(1, 0, 0, -N, (), ())
    return rows


def pairs():
    rows = halves()
    print('half states and runs:', len(rows), sum(map(len, rows.values())))
    out = set()
    for (d, x, y, parity), left in rows.items():
        right = rows.get((d, -x % (2 * d), -y % (2 * d), parity), ())
        for (u, v, f, g), (w, z, F, G) in product(left, right):
            out.add((f + ((u + w) // (2 * d),) + F[::-1],
                     g + ((v + z) // (2 * d),) + G[::-1]))
    return out


def one():
    # The formal 4 D ab = N + (a+b)/c test does not require unit labels.
    for a in range(1, isqrt((N + 1) // 3) + 1):
        for b in range(a, (N + 1) // (3 * a) + 1):
            for D in range(N // (4 * a * b) + 1, (N + a + b) // (4 * a * b) + 1):
                e = 4 * D * a * b - N
                if (a + b) % e == 0:
                    yield a, b, D, (a + b) // e


def main():
    print('formal ones:', list(one()))
    all_pairs = {fg: profile(*fg) for fg in sorted(pairs())}
    minima = tuple(map(min, zip(*(v[1] for v in all_pairs.values()))))
    print('unit threes and split minima:', len(all_pairs), minima)
    counts = Counter()
    contents = Counter()
    for (f, g), (h, sums, opts) in all_pairs.items():
        splits = tuple(s for s, w, m in zip(range(1, 10, 2), sums, minima) if w == m)
        counts[splits] += 1
        if 5 not in splits:
            continue
        for F, G in ((f, g), (f[::-1], g[::-1])):
            for i, j in profile(F, G)[2][5]:
                x, y = F[:i], G[:j]
                if j % 2:
                    x, y = y, x
                contents[gcd(*(x[::2] + y[1::2])), gcd(*(y[::2] + x[1::2]))] += 1
    print('joint attaining sets:', sorted(counts.items()))
    print('all middle prefix contents:', sorted(contents.items()))
    for f, g in (
        ((1, 3, 7, 1, 1, 10, 1241), (1241, 10, 1, 1, 7, 3, 1)),
        ((1, 2, 11, 2, 3, 9, 1147), (1301, 1, 4, 10, 1, 27, 1)),
        ((2, 1, 3, 5, 27, 24, 658), (658, 24, 27, 5, 3, 1, 2)),
    ):
        print(f, g, all_pairs[f, g][:2])
    print('nonunit witness:', profile((1, 1, 1, 4, 40, 1, 1, 1, 1, 163, 1),
                                      (1724, 819, 1138), units=False)[:2])


if __name__ == '__main__':
    main()
