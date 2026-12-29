"""SKEW §§5–7: one-round upper certificates and exact switch peeling.

One row graph for both tapes (including color exchange).  No path histories
or Cartesian products of the two graph vertex sets need be stored. See the
note for the two-tree argument taking formal skew matches to feasible cells.

    (ulimit -v 680000; timeout 60 uv run --offline --no-project python -B scripts/z126_skew.py)
"""

from collections import Counter, deque
from math import isqrt


def starts(p):
    """U: all possible turn labels of elementary donors on either chart."""
    h = (p - 1) // 4
    labels = {a for a in range(1, h + 1) if h % a == 0}
    for n in range((p + 3) // 5, (p + 1) // 3 + 1):
        e = 4 * n - p
        divs = [a for a in range(1, n + 1) if n % a == 0]
        for a in divs:
            for b in divs:
                for c in (b, -b):
                    if a == c or (a - c) % e or (e > 0 and c < 0):
                        continue
                    assert (n // a - n // c) % e == 0
                    labels.add(a)
    labels.update({pow(4 * a, -1, p) for a in labels})
    labels.update({p - a for a in labels})
    return labels


def tilted_positive(p, D):
    """All ordered triples at split k=1, m=D (TWIST §3, scaled back)."""
    answers = set()
    for n in range(p // (4 * D) + 1, (p + 1) // (4 * D - 1) + 1):
        e = 4 * D * n - p
        divs = [a for a in range(1, n + 1) if n % a == 0]
        for a in divs:
            for b in divs:
                if (a + b) % e == 0:
                    assert (n // a + n // b) % e == 0
                    answers.add(((a, D * ((n // a + n // b) // e), b),
                                 (D * (n // a), (a + b) // e, D * (n // b))))
    return answers


def fans(p, U):
    """±1 = A±, ±2 = B±.  Vertices u or p+u at a split point; p is ∞."""
    graph = {u: {1: (u + 1) % p, -1: (u - 1) % p} for u in range(p)}
    graph[0].update({2: 0, -2: 0})
    graph[p] = {1: p, -1: p}

    def b(i):
        if i == 0:
            return p
        u = pow(4 * i, -1, p)
        return u if u in U else p + u

    for i in range(p):
        graph.setdefault(b(i), {}).update({2: b((i - 1) % p), -2: b((i + 1) % p)})
    return graph


def step(M, f, g):
    """Matrix (J G J)^(-1) Δ F after the two signed letters (possibly 0)."""
    a, b, c, d = M
    if abs(f) == 1:
        a, c = a + 2 * f * b, c + 2 * f * d
    elif abs(f) == 2:
        b, d = b - f * a, d - f * c
    if abs(g) == 1:
        a, b = a - 2 * g * c, b - 2 * g * d
    elif abs(g) == 2:
        c, d = c + g * a, d + g * b
    return a, b, c, d


def possible(M):
    """Reject if all four ideal images are beyond one side of the open tile."""
    a, b, c, d = M
    corners = ((a, c), (b, d), (a + b, c + d), (a - b, c - d))
    v = [(x, y) if y >= 0 else (-x, -y) for x, y in corners]
    return not (all(y == 0 or x >= y for x, y in v)
                or all(y == 0 or x <= -y for x, y in v)
                or all(0 <= x <= y for x, y in v)
                or all(0 <= -x <= y for x, y in v))


def collisions(p, U):
    graph = fans(p, U)
    start = ((p, 0, 0, 1), 0, 0)
    todo = deque([start])
    seen = {start}
    which = {}
    extra = set()
    choices = {x: [(0, x), *row.items()] for x, row in graph.items()}
    while todo:
        M, x, y = todo.popleft()
        other = which.setdefault(M, x)
        if x != other:
            assert abs(x - other) == p and min(x, other) not in U
            extra.add(min(x, other))
        for f, X in choices[x]:
            for g, Y in choices[y]:
                if not f and not g:
                    continue
                T = step(M, f, g)
                state = (T, X, Y)
                if state not in seen and possible(T):
                    assert T[0] * T[3] - T[1] * T[2] == p
                    seen.add(state)
                    todo.append(state)
    return extra, len(seen), len(which)


def check(p, D, pair):
    assert p % 4 == 1 and all(p % q for q in range(2, isqrt(p) + 1))
    assert (p - 1) % (4 * D) != 0
    assert tilted_positive(p, D) == {pair, tuple(t[::-1] for t in pair)}
    assert [d for d in range(3, (p + 2) // 4 + 1) if tilted_positive(p, d)] == [D]
    U = starts(p)
    extra, states, matrices = collisions(p, U)
    # For split (1,D) test the last f exponent; for (D,1), first g.
    kept = {x % p for a in (pair[0][-1], pair[1][0]) for x in (a, -a)}
    assert not (kept & (U | extra))
    print(p, D, len(U), states, matrices, len(extra), sorted(kept))


def centered(x, p):
    return (x + p // 2) % p - p // 2


def opposite(u, p):
    """Signed shear division, then read the switches of G(Q_u)."""
    v = centered(pow(4 * u, -1, p), p)
    a, b, c, d = (1 - 4 * u * v) // p, 2 * u, -2 * v, p
    exps = []
    while c:
        if abs(a) < abs(c):
            assert len(exps) % 2 == 0
            n = (c + a) // (2 * a)
            c, d = c - 2 * n * a, d - 2 * n * b
        else:
            assert len(exps) % 2
            n = (c - a) // (2 * c)
            a, b = a + 2 * n * c, b + 2 * n * d
        exps.append(n)
    assert a == d == 1 and len(exps) % 2 and b and b % 2 == 0
    exps.append(-b // 2)
    state = (1, 0, 0, 1)
    indices = []
    for i, n in enumerate(exps):
        letter = (1 + i % 2) * (1 if n > 0 else -1)
        for _ in range(abs(n)):
            state = step(state, letter, 0)
        if i < len(exps) - 1:
            x = centered(state[2] * pow(2 * state[3], -1, p), p)
            assert x and (not indices or x != indices[-1])
            indices.append(x)
    assert state == ((1 - 4 * u * v) // p, 2 * u, -2 * v, p)
    return tuple(indices)


def peel(p):
    words = {u: opposite(u, p) for u in range(-(p // 2), p // 2 + 1) if u}
    negative = {u for u in words if pow(u, (p - 1) // 2, p) == p - 1}
    current = {1, p // 4}
    for round_no in range(1, 6):
        free = {x: [z for z in w if z not in current]
                for x, w in words.items() if x not in current}
        add = {x: tail[0] for x, tail in free.items() if len(tail) == 1}
        assert add and all(add[y] == x for x, y in add.items())
        if not current & negative and add.keys() & negative:
            positions = Counter((words[x].index(y) + 1, words[y].index(x) + 1)
                                for x, y in add.items() if x in negative)
            print('first negative positions', p, sorted(positions.items()))
        current.update(add)
        pairs = []
        for x in current & negative:
            for y in current - negative:
                i, j = words[x], words[y]
                # Both lists have odd length and start with the same orientation;
                # equal suffix positions therefore have the same orientation.
                r = 0
                while r < min(len(i), len(j)) and i[-1-r] == j[-1-r]:
                    r += 1
                if len(i) + len(j) - 2*r == 2:
                    pairs.append((x, y))
        print('peel', p, round_no, len(current), len(current & negative), sorted(pairs))
        if pairs:
            return


if __name__ == '__main__':
    check(193, 5, ((2, 5, 5), (25, 1, 10)))
    check(2521, 11, ((2, 11, 29), (319, 1, 22)))
    peel(2521)
    peel(3361)
