"""Determinant-p cuts: search for a crossed involution, by parity equations.

Python 3; no dependencies. Run from repository root.
"""
from collections import Counter, defaultdict
from math import gcd, isqrt

PANEL = (73, 193, 241, 409, 577, 2521, 3361, 5569, 9601)
# Additional primes appearing in a dependent-row certificate for rank+runs.
EXTRA = (21841, 76441, 10009, 10169, 10177, 10193, 10273, 10289, 10321,
         10337, 10369, 10433, 10513, 10529, 10729, 10753, 11329, 12241,
         12601, 12721, 12889, 13729, 14449, 16249)


def cuts(a, p):
    x, y, u, v = 1, 1, a, p - a
    while True:
        yield x, y, u, v
        if u == v:
            assert u == 1
            return
        if u > v:
            y += x
            u -= v
        else:
            x += y
            v -= u


def height(a, p):
    # Number of ceiling divisions minus 1, with p/a in lowest terms.
    h = 0
    while a != 1:
        p, a = a, -p % a
        h += 1
    return h


class Graph:
    def __init__(self, p):
        assert p % 8 == 1 and all(p%d for d in range(3, isqrt(p)+1, 2))
        self.p = p
        qr = {j * j % p for j in range(1, p)}
        neg = set(range(1, p)) - qr
        self.q = min(neg)
        assert len(neg) * 2 == p - 1 and self.q**2 < p
        rep = {}
        for a in sorted(neg):
            if a in rep:
                continue
            inv = pow(a, -1, p)
            for b in (a, inv, p - a, p - inv):
                assert b in neg and b not in rep
                rep[b] = a
        self.edges = edges = {}
        self.h = {}
        for a in sorted(set(rep.values())):
            L = R = 0
            for x, y, u, v in cuts(a, p):
                L += u > v
                R += u < v
                assert x*u + y*v == p and a*y % p == u
                if (x in qr) == (y in qr):
                    continue
                if x in neg:
                    n, r, s, t = x, u, y, v
                else:
                    n, r, s, t = y, v, x, u
                if s > t:
                    n, r, s, t = r, n, t, s
                assert n in neg and r in neg and s < t and s in qr and t in qr
                assert rep[r * pow(s, -1, p) % p] == a
                e = (n, r, s, t)
                assert e not in edges
                edges[e] = a
            assert L == height(a, p) and R == height(p-a, p)
            self.h[a] = min(L, R)
        diagonals = [a for (n, r, s, t), a in edges.items() if n == r]
        assert len(set(diagonals)) == len(diagonals)
        # Also take a cap beyond the endpoints of the positive chamber.
        for r in sorted(neg):
            n = p//r + 1
            t = p - n*r
            if -t < min(n, r) and n in neg:
                assert -t in qr
                edges[n, r, 1, t] = rep[r]
        self.nbr = nbr = {a: set() for a in self.h}
        for (n, r, s, t), a in edges.items():
            b = edges[r, n, s, t]
            assert t < 0 or (a == b) == (n == r)
            if a != b:
                nbr[a].add(b)
        q = self.q
        assert edges[q, q, 1, p-q*q] == q
        # All *oriented marked cuts* on q; duplicates as neighbours possible.
        assert {(n, r, s, t) for (n, r, s, t), a in edges.items() if a == q and t > 0} == {
            (j, q, 1, p-j*q) for j in neg if j*q < p}
        assert edges[p//q+1, q, 1, p-(p//q+1)*q] == q
        assert all(h > 2 or a == q or a in nbr[q] for a, h in self.h.items())
        seq = defaultdict(list)
        for e, v in edges.items():
            seq[v].append(e)
        self.rank = {e: (i, len(es)-i-1) for es in seq.values() for i, e in enumerate(es)}

    def components(self):
        unseen = set(self.h)
        while unseen:
            a = min(unseen)
            todo, c = [a], {a}
            while todo:
                new = self.nbr[todo.pop()] - c
                todo.extend(new)
                c |= new
            unseen -= c
            yield sorted(c)


def inspect(g):
    q, h = g.q, g.h
    short = {a for a in h if h[a] <= 2}
    reach = short & (g.nbr[q] | {q})
    diag = sorted(n for n, r, _, _ in g.edges if n == r)
    comps = list(g.components())
    barren = [c for c in comps if not short.intersection(c)]
    print(f'p={g.p} q={q} vertices={len(h)} flags={len(g.edges)} diagonal={len(diag)}',
          f'components={len(comps)} barren={barren}')
    print('  short:', sorted(short), 'outside q star:', sorted(short - reach))


def side(x, y):
    """Two run totals in the Euclidean algorithm, clipped after 3."""
    L = R = 0
    while x != y and min(L, R) < 3:
        if x > y:
            k = (x - 1)//y
            R += k
            x -= k*y
        else:
            k = (y - 1)//x
            L += k
            y -= k*x
    return min(L, 3), min(R, 3)


def labels(e, g):
    n, r, s, t = e  # n <= r, s < t unless cap
    b = (s == 1, n == r, n == g.q, t < 0)
    prefix = sorted((g.rank[e], g.rank[r, n, s, t]))
    parity = tuple(sorted((i%2, j%2) for i, j in prefix))
    clipped = tuple(sorted((min(i, 2), min(j, 2)) for i, j in prefix))
    t = abs(t)
    order = tuple(k < j for k in (n, r) for j in (s, t))
    rem = tuple(a % z == z-1 for a in (n, r) for z in (s, t))
    back = tuple(z % a == a-1 for a in (n, r) for z in (s, t))
    dyad = tuple(x % 4 for x in e)
    runs = tuple(side(a, z) for a in (n, r) for z in (s, t))
    yield 'order', b + order
    yield 'mod4', b + dyad
    yield 'boundary', b + rem + back
    yield 'order+boundary', b + order + rem + back
    yield 'runs', b + runs
    yield 'order+mod4', b + order + dyad
    yield 'rank+order', b + parity + order
    yield 'edge+order', b + clipped + order
    yield 'rank+edge', b + parity + clipped
    yield 'rank+runs', b + parity + runs


class System:
    """Incremental F2 elimination. Bit zero denotes constant 1."""
    def __init__(self):
        self.cols, self.pivots = {}, {}
        self.count = 0

    def bit(self, key):
        i = self.cols.setdefault(key, len(self.cols) + 1)
        return 1 << i

    def add(self, row):
        self.count += 1
        while row > 1:
            i = row.bit_length() - 1
            if i not in self.pivots:
                self.pivots[i] = row
                return True
            row ^= self.pivots[i]
        return row == 0


def test(g, systems, dead):
    # Test arbitrary union of cells, with diagonal forced to odd parity.
    rows = {a: Counter() for a in g.h if g.h[a] > 2}
    rows[0] = Counter()
    for (n, r, s, t), a in g.edges.items():
        if n > r:
            continue
        c = g.edges[r, n, s, t] if n != r else 0
        for name, key in labels((n, r, s, t), g):
            if name in dead:
                continue
            b = systems[name].bit(key)
            for j in (a, c):
                if j in rows:
                    rows[j][name] ^= b
    for a, counts in rows.items():
        for name, sys in systems.items():
            if name not in dead and not sys.add(counts[name] ^ (a == 0)):
                print(f'{name} inconsistent at p={g.p} row={a} after {sys.count} equations',
                      f'({len(sys.cols)} cells, rank {len(sys.pivots)})')
                dead.add(name)


def negative_units(n):
    qs = []
    m = n
    for d in range(3, n+1, 2):
        while m % d == 0:
            qs.append(d)
            m //= d
    return [a for a in range(1, n) if gcd(n, a) == 1
            and sum(pow(a, q//2, q) != 1 for q in qs) % 2]


def main():
    # F1/F3: all odd squares through 625, and the composite target 105.
    assert not any(negative_units(m*m) for m in range(3, 26, 2))
    neg = negative_units(105)
    print('105:', 'q', min(neg), 'lambda', 1+min(height(a, 105) for a in neg),
          'first nonunit cut', next(c for c in cuts(min(neg), 105) if gcd(c[1]*c[2], 105)>1))
    D = defaultdict(System)
    dead = set()
    for p in PANEL:
        g = Graph(p)
        inspect(g)
        test(g, D, dead)
    for p in EXTRA:
        test(Graph(p), D, dead)
    print('surviving labels:', sorted(set(D) - dead))


if __name__ == '__main__':
    main()
