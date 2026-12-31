"""Finite checks for notes/z136/WEAVE.md, not the asymptotic prime construction.

Run with: ulimit -v 850000; timeout 60 uv run --offline --no-project python -B scripts/z136_weave.py
Enumerate at most 5^8 or 3^10 digit tuples, streamed. Use zero-based indices.
"""

from collections import Counter
from itertools import combinations, permutations, product


def det3(a, b, c):
    return sum(a[i] * (b[i - 2] * c[i - 1] - b[i - 1] * c[i - 2]) for i in range(3))


def check_minors():
    for row, last in [('X', (0, 2)), ('Y', (0, 3))]:
        # Prime supports among the roots: four g's then three tags.
        cols = [set(range(4)) - {i} for i in range(4)] + [(0, 1), (0, 2), last]
        mat = [tuple((i in s) - (3 in s) for i in range(3)) for s in cols]
        minors = Counter(abs(det3(*sub)) for sub in combinations(mat, 3))
        # The first three rows are -I, so these are all possible coefficients.
        reps = [x for x in product(range(-1, 2), repeat=3)
                if all(abs(sum(a * b for a, b in zip(r, x))) <= 1 for r in mat)]
        cosets = {tuple(b % 2 for b in x) for x in reps}
        missing = set(product(range(2), repeat=3)) - cosets
        assert missing == (set() if row == 'X' else {(1, 1, 1)})
        assert minors[1] and minors[2] == (row == 'Y') and max(minors) <= 2
        print(row, 'absolute minors', dict(minors), 'missing cosets', sorted(missing))


def tags(n, hit):
    # Sparse signed columns (position, weight); repeated tags stay distinct.
    sets = [s for k in (2, 4) for s in combinations(range(n), k)
            if sum((-1)**i for i in s) == 0]
    sets.append(tuple(i for i in range(n - n % 4) if i % 4 < 2))
    sets.extend((4, 5) + a for k in range(5) if k % 2 == hit
                for a in combinations(range(4), k))
    for s in sets:
        yield tuple((i, 1) for i in s)
    if n == 10:
        for i, k in permutations(range(0, n, 2), 2):
            for j, l in permutations(range(1, n, 2), 2):
                u = -1 if j == n - 1 else 1
                yield ((i, u), (k, -u), (j, -u), (l, u))


def check_incidence():
    # Integral version, all active primes; g_i occurs except at index i.
    def columns(hit):
        gs = [dict.fromkeys(set(range(8)) - {i}, 1) for i in range(8)]
        return gs + [dict(s) for s in tags(8, hit)]

    def table(cols, indices):
        return Counter(tuple(c.get(i, 0) for i in indices) for c in cols)

    yes, no = columns(True), columns(False)
    for k in range(1, 5):
        changed = [s for s in combinations(range(8), k) if table(yes, s) != table(no, s)]
        assert changed == ([(0, 1, 2, 3)] if k == 4 else [])
    print('n=8 incidence: only the four switch positions distinguish the rows through order four')


def check_words(n, hit):
    cols = list(tags(n, hit))
    classes = [(0,), (1,), (2, 4, 6), (3, 5, 7)] if n == 8 else [tuple(range(1, n, 2))]
    bound = 2 if n == 8 else 1  # all root words at 8, payments only at 10
    paid = set()
    families = Counter()
    for d in product(range(-bound, bound + 1), repeat=n):
        e, rem = divmod(-sum(d), 2 * (n - 1))
        if rem or abs(e) > bound or any((e + sum(d[i] for i in c)) % 2 == 0 for c in classes):
            continue
        f = []
        for s in cols:
            digit = -sum(w * (d[i] + 2 * e) for i, w in s)
            if abs(digit) > bound:
                break
            f.append(digit)
        else:
            word = (e,) + d + tuple(f)
            if max(map(abs, word)) <= 1:
                paid.add(d)
            if n == 8:
                # Squarefree, separate reserve: odd digits determine J; even digits use roots.
                families[tuple(-v if v % 2 else 0 for v in word)] += 1
    expected = {tuple(s * (-1)**i for i in range(n)) for s in (-1, 1)} if hit else set()
    assert paid == expected
    print('n=', n, 'hit=', hit, 'payments', len(paid))
    if n == 8:
        multi = {j: count for j, count in families.items() if count > 1}
        assert multi == {(s,) + (0,) * (n + len(cols)): n for s in (-1, 1)}
        print('  families by size', dict(Counter(families.values())))


if __name__ == '__main__':
    check_minors()
    check_incidence()
    for size in (8, 10):
        for outcome in (False, True):
            check_words(size, outcome)
