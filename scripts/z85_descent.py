"""Exact pooled two-term completion at one prime. No symbolic oracle or search cap."""
from collections import Counter
from fractions import Fraction
from functools import cache
from itertools import combinations, product
from math import gcd, prod

from sympy import factorint

P = 322030801
TARGET = Fraction(4, P)


@cache
def prove(q):
    # Full Lucas criterion; factorint supplies guesses only.
    if q == 2:
        return
    assert q > 2 and q % 2
    factors = factor(q - 1)
    for a in range(2, q):
        if pow(a, q - 1, q) == 1 and all(
            gcd(pow(a, (q - 1) // r, q) - 1, q) == 1 for r in factors
        ):
            return
    raise ValueError(q)


@cache
def factor(n):
    assert n > 0
    fs = {int(q): int(k) for q, k in factorint(n).items()}
    assert all(k > 0 for k in fs) and prod(q**k for q, k in fs.items()) == n
    for q in fs:
        prove(q)
    return fs


def ratios(axes, a):
    for parts in product(*axes):
        r = prod(u for u, _ in parts)
        s = prod(v for _, v in parts)
        yield r * pow(s, -1, a) % a, r, s


@cache
def splits(x, y):
    """All ordered-small-first unit pairs after fixing x,y (0 = unused)."""
    residual = TARGET
    letters = {P}
    for t in (x, y):
        if t:
            residual -= Fraction(1, t)
            letters.update(factor(t))
    a, b = residual.as_integer_ratio()
    if a <= 0:
        return ()
    assert a != 1, ('direct collapse', x, y)
    width = [1, 1]
    halves = [[], []]
    c = b
    for q in sorted(letters):
        if c % q:
            continue
        choices = [(1, 1)]
        d = 1
        while c % q == 0:
            c //= q
            d *= q
            choices.extend(((1, d), (d, 1)))
        i = int(width[0] > width[1])
        width[i] *= len(choices)
        halves[i].append(choices)
    assert c == 1
    table = {}
    for m, r, s in ratios(halves[0], a):
        table.setdefault(m, []).append((r, s))
    ans = []
    for m, r, s in ratios(halves[1], a):
        for h, k in table.get(-pow(m, -1, a) % a, ()):
            u, v = r * h, s * k
            if u <= v:
                assert (u + v) % a == 0 and b % (u * v) == 0
                t = (u + v) // a * (b // (u * v))
                assert Fraction(1, t * u) + Fraction(1, t * v) == residual
                ans.append((t * u, t * v))
    return tuple(ans)


def greedy():
    r = TARGET
    seed = []
    while r:
        x = (r.denominator + r.numerator - 1) // r.numerator
        seed.append(x)
        r -= Fraction(1, x)
    assert len(seed) == 4
    return tuple(seed)


def component(seed):
    queue = [seed]
    dist = {seed: 0}
    for node in queue:
        for x, y in combinations(node, 2):
            for z, w in splits(x, y):
                child = tuple(sorted((x, y, z, w)))
                if child not in dist:
                    dist[child] = 1 + dist[node]
                    queue.append(child)
    hist = Counter(dist.values())
    print(len(queue), 'nodes, shells:', [hist[i] for i in range(len(hist))])
    return set(queue)


def main():
    prove(P)
    assert P % 840 == 1
    print('p', P, 'least nonresidue', next(t for t in range(2, P) if pow(t, (P - 1) // 2, P) != 1))
    ex = (80507708, 836321344964976, 146502940225437123207213596496)
    assert sum(Fraction(1, t) for t in ex) == TARGET
    seeds = [(P,) * 4, greedy()]
    print('greedy', seeds[1])
    left, right = map(component, seeds)
    assert left.isdisjoint(right)
    pool = sorted({x for row in seeds for x in row})
    rows = set()
    for i, x in enumerate(pool):  # also visit all subsequently appended entries
        assert not splits(0, x), ('three-term hit', x)
        for y in pool[:i+1]:
            for z, w in splits(*sorted((x, y))):
                rows.add(tuple(sorted((x, y, z, w))))
                for t in (z, w):
                    if t not in pool:
                        pool.append(t)
    assert left | right <= rows
    assert not set(ex).intersection(pool)
    print('pool', len(pool), 'pairs with repetition', len(pool) * (len(pool) + 1) // 2)
    print('four-term nodes', len(rows), 'three-term exits 0')
    for row in sorted(rows - left - right):
        print('new', *row)


if __name__ == '__main__':
    main()
