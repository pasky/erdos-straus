"""Finite two-type chamber graph, ranked root incidence and canonical source."""
from collections import defaultdict
from math import isqrt
from typing import NamedTuple

from z115_crtwind_switch import Edge, PANEL, divs, exits, factors, sf, turn


class Chamber(NamedTuple):
    is_I: bool
    t: int
    G: int
    r: int
    s: int
    d: int

    def flag(self, p, w):
        assert w in (self.r, self.s)
        y = 4*self.G*(w+self.d) - (p if self.is_I else 1)
        e = (Edge(1, self.t, y, self.G, w) if self.is_I else
             Edge(p, y, self.t, self.G, w))
        return e.check(p)

    def project(self, p, w):
        e = self.flag(p, w)
        return turn(p, e, False, True, 'rank', False) if self.is_I else e

    def marks(self, p):
        # Return all lifts (m,n), each with its unordered solution.
        I, t, G, r, s, d = self
        N = r*s + t*d
        assert 0 < r < s and r+s == t and d >= 0 and G == sf(G)
        assert 4*G*N == (p*t+1 if I else p+t)
        for u in divs(N):
            if u%t != r:
                continue
            v = N//u
            m, n = u//t, v//t
            assert v%t == s and d == m*s+n*r+m*n*t
            pair = set()
            for w in (u, v):
                y = ((1 if I else p)+4*G*w*w)//t
                e = Edge(1, t, y, G, w) if I else Edge(p, y, t, G, w)
                pair.add(e)
            triples = {e.triple(p) for e in pair}
            assert len(triples) == 1 and len(pair) == 2
            yield (m, n), triples.pop(), pair


def rows(p):
    for t in range(3, (p+4)//3+1, 4):
        for G in divs((p+t)//4):
            if G != sf(G):
                continue
            N = (p+t)//(4*G)
            # r(t-r) <= N, r<t/2.
            for r in range(1, 1+min(t//2, 2*N//t)):
                s = t-r
                d, m = divmod(N-r*s, t)
                if not m and d >= 0:
                    yield Chamber(False, t, G, r, s, d)
    for G in range(1, p//2+1):
        if G != sf(G) or pow(G, p//2, p) != p-1:
            continue
        for r in range(1, 1+p//(2*G)):
            for k in divs(4*G*r*r+1):
                d, m = divmod(p+k, 4*G)
                if m or k >= 2*G*r or d < r:
                    continue
                t = (1+4*G*r*r)//k
                yield Chamber(True, t, G, r, t-r, d-r)


def anchor(p):
    q = next(q for q in range(3, isqrt(p)+1, 4)
             if list(factors(q)) == [(q, 1)] and pow(q, p//2, p) == p-1)
    v = next(v for v in range(1, q, 2) if (p+v*v)%q == 0)
    r, h = (q-v)//2, (p+v*v)//(2*q)
    d = (2*h-q+1)//4
    assert h >= q and p+8 >= (q+2)**2 and d >= (q+1)//4
    assert (r == 1) == ((p+4)%q == 0)
    assert r == 1 or p+32 >= (q+4)**2
    return Chamber(False, q, 1, r, q-r, d)


def graph(p):
    adj, key, marked = defaultdict(list), {}, {}
    recovered = {}
    for c in rows(p):
        assert c not in marked
        marked[c] = []
        for params, sol, pair in c.marks(p):
            assert sol not in recovered
            recovered[sol] = pair
            marked[c].append(params)
        for w in (c.r, c.s):
            f = c, w
            e = c.project(p, w)
            adj[e.x].append(f)
            key[f] = e
    # Second enumeration through least denominator, not through chambers.
    assert recovered == exits(p)
    return adj, key, marked


def walk(adj, key, marked, source, alternate=False):
    z = source, source.s if alternate else source.r
    X, J = {z: z}, {}
    # Primary rule keeps just the r flag on a marked row; diagnostic
    # alternate keeps both. The reachability test always uses both.
    space = {(c, w) for c, w in key if alternate or not marked[c] or w == c.r}
    for group in adj.values():
        edges = [f for f in group if f in space]
        def order(f):
            e = key[f]
            return (e.W, e.G, f) if alternate else (e.G, e.W, f)
        L = sorted((f for f in edges if f != z), key=order)
        X.update(zip(L, reversed(L)))
        for c, w in edges:
            J[c, w] = (c, w) if marked[c] else (c, c.t-w)
    assert set(X) == set(J) == space
    assert sum(f == J[f] for f in J) == (1+alternate)*sum(map(bool, marked.values()))
    for f in X:
        assert X[X[f]] == J[J[f]] == f
        assert (f == J[f]) == bool(marked[f[0]])
    path, f = [z], z
    while True:
        other = (J if len(path)%2 else X)[f]
        if other == f:
            break
        assert other not in path
        path.append(other)
        f = other
    assert (len(path)%2 == 1) == bool(marked[path[-1][0]])
    return path


def component(adj, key, source):
    # Overconnect by allowing *all* turns at equal projected x.
    comp = [source]
    for c in comp:
        for w in (c.r, c.s):
            for row, _ in adj[key[c, w].x]:
                if row not in comp:
                    comp.append(row)
    return comp


def report(p):
    adj, key, marked = graph(p)
    a = anchor(p)
    comp = component(adj, key, a)
    counts = [sum(c.is_I == I for c in marked) for I in (False, True)]
    paid = sum(bool(marked[c]) for c in comp)
    path = walk(adj, key, marked, a)
    alt = walk(adj, key, marked, a, True)
    print(p, 'rows II I', *counts, 'q,r,s,d', (a.t, a.r, a.s, a.d),
          'marked', sum(map(bool, marked.values())), 'component rows/marked', len(comp),
          paid, 'paths', len(path), len(alt))
    if p in (193, 3361, 2017):
        print('  flags (II=0/I=1,t,G,r,s,d; w; projected x,k,G,W)')
        for c, w in path:
            print(' ', (int(c.is_I), *c[1:]), w, key[c, w][1:], marked[c])
    if p == 2017:
        print('  full component, including projected x endpoints')
        for c in comp:
            print(' ', tuple(c), (key[c, c.r].x, key[c, c.s].x), marked[c])
        assert not paid


if __name__ == '__main__':
    for prime in PANEL+(2017, 2377):
        report(prime)
