"""Build and check both matchings of the anchored Type II windmill on a panel."""
from collections import Counter, defaultdict
from fractions import Fraction
from math import gcd, isqrt

from z114_windmill_pencils import cycle, moves, states


def divisors(n):
    return sorted({d for j in range(1, isqrt(n)+1) if n%j == 0 for d in (j, n//j)})


def shear_keys(x):
    w, k, _, g, c, a, b = x
    # Undo the squarefree normalisation, allocating one factor at the
    # first endpoint. Equal (k, u, w mod u) gives an integral shear.
    for t in divisors(gcd(gcd(a, b), c)):
        for e in divisors(g*t*t):
            for i in (a, b):
                u = e*(i//t)
                yield 'shear', k, u, w%u


def orbit_keys(x, Hcounts, Dcounts):
    # Use only already normalised allocations for these extra moves.
    for key in moves(x, Hcounts):
        if key[-1] != 'singular':
            yield key
    w, k, _, g, c, a, b = x
    for i in (a, b):
        D = g*i*i
        if Dcounts[D] <= 1:
            continue
        for z in (-2*w, 2*w):
            name = cycle(k, z, 4*g*c*i-1)
            if name != 'singular':
                yield 'D', D, name


def groups(S):
    # Every list below is a clique. Expand each clique only once in BFS.
    Hcounts = Counter(x[2] for x in S if x[2] <= 250)
    Dcounts = Counter(g*i*i for _, _, _, g, _, a, b in S for i in (a, b))
    rows = defaultdict(set)
    swaps = defaultdict(list)
    for x in S:
        for key in shear_keys(x):
            rows[key].add(x)
        for key in orbit_keys(x, Hcounts, Dcounts):
            rows[key].add(x)
        w, k, _, g, c, a, b = x
        for i in (a, b):
            swaps[g*i*i, w].append((x, 4*g*i, 4*g*i*c-1))
    # Only k'|f, k' == k (mod 4L) at fixed w,D. These are pair keys.
    for (D, w), batch in swaps.items():
        by_k = {x[1]: x for x, _, _ in batch}
        for x, mod, f in batch:
            k = x[1]
            for t in divisors(f):
                if t > k and t in by_k and (t-k)%mod == 0:
                    rows['swap', D, w, k, t].update((x, by_k[t]))
    return {key: sorted(batch) for key, batch in rows.items() if len(batch) > 1}


def path(S, source):
    rows = groups(S)
    parity = Counter()
    for key, batch in rows.items():
        if key[0] in ('shear', 'swap') and len(batch)%2 == 0:
            parity.update(batch)
    print('  shear/swap degree mod 2: source', parity[source]%2,
          'other odd non-centres', sum(parity[x]%2 for x in S if x[0] and x != source))
    keys = defaultdict(list)
    for key in sorted(rows):
        for x in rows[key]:
            keys[x].append(key)
    back, queue = {source: None}, [source]
    for x in queue:
        if x[0] == 0:
            steps = []
            while x != source:
                prev, op = back[x]
                steps.append((op, x))
                x = prev
            return steps[::-1]
        for op in keys[x]:
            for z in rows.pop(op, ()):
                if z not in back:
                    back[z] = (x, op)
                    queue.append(z)
    return None


def test(p):
    all_states = list(states(p))
    source = min(x for x in all_states if x[1] == 3 and x[5] == x[6])
    assert source[0] in (1, 2, 4)
    S = [x for x in all_states if x[5] != x[6] or x == source]
    # Orientation 0 is increasing, 1 decreasing. The source has just one copy.
    I = {(x, i): (x, i if x == source else 1-i)
         for x in S for i in range(1 if x == source else 2)}
    assert [v for v in I if I[v] == v] == [(source, 0)]
    assert all(I[I[v]] == v for v in I)
    print('p', p, 'size', len(I), 'source', source)
    steps = path(S, source)
    if steps is None:
        print('  no path')
        return False
    J = I.copy()
    v = (source, 0)
    for op, x in steps:
        print(' ', op, '->', x)
        J[v], J[x, 0] = (x, 0), v
        v = (x, 1)
    J[v] = v
    assert set(I) == set(J) and all(J[J[y]] == y for y in J)
    assert [y for y in J if J[y] == y] == [v]
    w, _, _, g, c, a, b = v[0]
    assert w == 0
    den = (g*a*b, p*g*c*a, p*g*c*b)
    assert sum(Fraction(1, z) for z in den) == Fraction(4, p)
    print('  fixed', den)
    return True


if __name__ == '__main__':
    for p in (73, 193, 241, 409, 577, 2521, 3361, 5569, 9601, 21841):
        test(p)
