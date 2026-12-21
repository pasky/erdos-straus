"""Odd Pell carrier, class-pair incidence balance and the conditional windmill.
No external modules. No claim that a general p passes the support test.
"""
from collections import Counter, defaultdict
from math import isqrt

from z115_crtwind_chambers import Chamber, anchor, graph
from z115_crtwind_switch import PANEL, divs


def tokens(p):
    for D in range(1, isqrt(p)+1, 2):
        n = (p+D*D)//2
        for x in divs(n):
            z = n//x
            if D < min(x, z):
                assert x%4 == z%4
                yield (x, z, D)


def reduce_class(p, x, W):
    # Subtract shears until 0 < W < x < y and W even. Result is the
    # unique conorm triple up to conjugation. None means ambiguous.
    while True:
        W %= x
        if W%2:
            W = x-W
        if W == 0:
            assert x in (1, p)
            return None
        assert 0 < W < x and x%2
        y, rem = divmod(p+W*W, x)
        assert rem == 0 and y%4 == x%4
        if y == x:
            assert x == (p+1)//2
            return None
        if y > W:
            break
        x = y
    x, y = sorted((x, y))
    D = x-W
    return x, (x+y)//2-W, D


def twists(p, q, v, token):
    # Class times the two prime ideals of norm q. D and -D give
    # conjugate classes; always use D here, with no arbitrary sign at q.
    x, _, D = token
    assert (p+v*v)%q == 0 and (p+D*D)%x == 0
    if x%q:
        for z in (v, -v):
            W = D + x*((z-D)*pow(x, -1, q)%q)
            yield reduce_class(p, x*q, W)
    else:
        W = D+x*(-((p+D*D)//x)*pow(2*D, -1, q)%q)
        yield reduce_class(p, x*q, W)
        yield reduce_class(p, x//q, D)


def attach(p, token):
    x, z, D = token
    assert x%4 == 3
    if x > 2*z+1:
        x, z = z, x
    r, s = (x-D)//2, (x+D)//2
    d = (2*z-x+1)//4
    assert 4*(r*s+x*d) == p+x and d >= 0
    return Chamber(False, x, 1, r, s, d)


def class_path(p):
    a = anchor(p)
    q, v = a.t, a.s-a.r
    P = sorted(tokens(p))
    fixed, = [u for u in P if u[0] == u[1]]
    neg = {u: [] for u in P if u[0]%4 == 3}
    edges = {}
    for u in P:
        if u not in neg:
            f, g = twists(p, q, v, u)
            assert f != g
            edges[u] = f, g
            neg[f].append(g)
            neg[g].append(f)
    assert all(len(L) <= 2 for L in neg.values())
    assert len(neg) == 1+len(edges)
    source = q, (p+v*v)//(2*q), v
    assert attach(p, source) == a
    path = [source]
    seen = {source}
    for u in path:
        for nbr in neg[u]:
            if nbr not in seen:
                seen.add(nbr)
                path.append(nbr)
    assert len(neg[source]) < 2 and sum(2-len(neg[u]) for u in path) == 2
    assert fixed in seen or fixed in edges and set(edges[fixed]) <= seen
    return P, fixed, path, edges


def pair(inv, a, b):
    assert a not in inv and b not in inv
    inv[a], inv[b] = b, a


def route(p, transpose=False, audit=False):
    P, fixed, path, twists_by_token = class_path(p)
    _, key, marked = graph(p)
    # Plain Pell states are triples. Chamber states are (row, flag).
    # Flags 0,1 are the edge; flags 2,3 stand at its r end.
    S, J, at, endpoints = {}, {}, {}, {}
    incidence = defaultdict(list)
    for c in sorted(marked):
        pair(S, (c, 0), (c, 1))
        pair(S, (c, 2), (c, 3))
        endpoints[c] = key[c, c.r].x, key[c, c.s].x
    for u in P:
        if u not in S:
            pair(S, u, (u[1], u[0], u[2]))
        if u in twists_by_token:
            endpoints[u] = tuple(endpoints[attach(p, y)][0] for y in twists_by_token[u])
            at[u] = endpoints[u][0]
        else:
            at[u] = endpoints[attach(p, u)][0]
    bridges = set()
    if transpose:
        for e in key.values():
            if e.G == 1:
                edge = tuple(sorted((e.x, e.k)))
                assert edge[0] != edge[1]
                bridges.add(edge)
        for edge in sorted(bridges):
            pair(S, (edge, 0), (edge, 1))
            endpoints[edge] = edge
    for edge, (x, y) in endpoints.items():
        incidence[x].append((y, edge))
        incidence[y].append((x, edge))
    # Spanning forests for the parity equations. First incident marked row
    # in the odd component is a necessary input, not a consequence of parity.
    heads, parent, forest = {}, {}, []
    for root in sorted(incidence):
        if root in heads:
            continue
        nodes = [root]
        heads[root] = root
        for x in nodes:
            for y, edge in incidence[x]:
                if y not in heads:
                    nodes.append(y)
                    heads[y] = root
                    parent[y] = x, edge
        forest.append(nodes)
    demand = Counter(heads[x] for x in at.values())
    odd, = [root for root, n in demand.items() if n%2]
    assert heads[at[fixed]] == heads[endpoints[anchor(p)][0]] == odd
    hits = sorted(c for c in marked if marked[c] and heads[endpoints[c][0]] == odd)
    row_count = Counter(heads[endpoints[c][0]] for c in marked)
    hit_count = Counter(heads[endpoints[c][0]] for c in marked if marked[c])
    if not transpose:
        print('  profile', p, 'components/total rows/no mark', len(forest), len(marked),
              len(forest)-len(hit_count), 'nonempty token counts (tokens,rows,marked)',
              sorted((d, row_count[h], hit_count[h]) for h, d in demand.items()))
    if audit:
        odd_rows = [c for c in sorted(marked) if heads[endpoints[c][0]] == odd]
        print('  audit', p, 'Pell', len(P), fixed, 'path', len(path),
              'all rows/marked', len(marked), sum(map(bool, marked.values())),
              'odd labels/rows/marked', sum(h == odd for h in heads.values()),
              len(odd_rows), len(hits), 'odd tokens', demand[odd])
        if p in (2017, 28921):
            for u in P:
                if heads[at[u]] == odd:
                    print('    token', u, 'at', endpoints.get(u, (at[u],)))
            for c in odd_rows:
                print('    edge', tuple(c), endpoints[c], marked[c])
    if not hits:
        return None
    target = hits[0]
    parity, change = Counter(at.values()), set()
    parity[endpoints[target][0]] += 1
    for nodes in forest:
        for y in reversed(nodes[1:]):
            if parity[y]%2:
                x, edge = parent[y]
                change.add(edge)
                parity[x] += 1
        assert not parity[nodes[0]]%2
    # Implement the actual two involutions on the whole carrier.
    buckets = defaultdict(list)
    for u in P:
        if u in change:
            at[u] = endpoints[u][1]
        buckets[at[u]].append(u)
    for c in sorted(marked):
        x, y = endpoints[c]
        if c in change:
            buckets[x].append((c, 0))
            buckets[y].append((c, 1))
        else:
            pair(J, (c, 0), (c, 1))
        if not marked[c]:
            pair(J, (c, 2), (c, 3))
        else:
            pair(J, (c, 3), (c, 3))
            if c == target:
                buckets[x].append((c, 2))
            else:
                pair(J, (c, 2), (c, 2))
    for edge in sorted(bridges):
        if edge in change:
            for tag, x in enumerate(edge):
                buckets[x].append((edge, tag))
        else:
            pair(J, (edge, 0), (edge, 1))
    for flags in buckets.values():
        assert len(flags)%2 == 0
        for a, b in zip(flags[::2], flags[1::2]):
            pair(J, a, b)
    assert set(S) == set(J) and len(S) == len(P)+4*len(marked)+2*len(bridges)
    for z in S:
        assert S[S[z]] == J[J[z]] == z
        assert (S[z] == z) == (z == fixed)
        if J[z] == z:
            assert len(z) == 2 and marked[z[0]]
    assert sum(z == J[z] for z in J) == 2*sum(map(bool, marked.values()))-1
    reached = [fixed]
    while J[reached[-1]] != reached[-1]:
        reached.append(J[reached[-1]])
        reached.append(S[reached[-1]])
    assert reached[-1] == (target, 3) and len(set(reached)) == len(reached)
    return len(P), fixed[:1]+fixed[2:], len(path), len(hits), len(S), len(reached), target


if __name__ == '__main__':
    print('p |Pell| (x,D) negative-vertices-in-path hits-in-odd-component |carrier| orbit target')
    for prime in PANEL+(2017, 2377, 8761, 9433, 9697, 28921, 51913):
        value = route(prime, audit=prime in (2017, 28921, 51913))
        print(prime, *(value if value else ('no routing',)))
        if not value:
            print('  with transposition', route(prime, transpose=True))
