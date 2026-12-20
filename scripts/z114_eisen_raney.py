"""EISEN §§1–4: exact cost-graded transfer, subcritical derivative and degree tests.

Run from the root (Python 3.14 and python-flint for the two modular tests):
uv run --offline --no-project --python 3.14 --with python-flint python -B scripts/z114_eisen_raney.py
"""
from math import isqrt
from pathlib import Path


def jacobi(a, n):
    z = 1
    while n > 1:
        a %= n
        if not a:
            return 0
        while a % 2 == 0:
            a //= 2
            if n % 8 in (3, 5):
                z = -z
        if a % 4 == n % 4 == 3:
            z = -z
        a, n = n, a
    return z


def height(n, a):
    """HJ length minus one, jumping strings of twos."""
    h = -1
    while a:
        gap = n - a
        if gap <= a:
            j = a // gap
            n, a = n-j*gap, a-j*gap
            h += j
        else:
            n, a = a, -n % a
            h += 1
    return h


def kernel(m, p):
    a, b, c, d = m
    if a % p:
        return -b*pow(a, -1, p) % p, 1
    if c % p:
        return -d*pow(c, -1, p) % p, 1
    return 1, 0


def advance(m, right, p):
    a, b, c, d = m
    if right:
        b += a
        d += c
    else:
        a += b
        c += d
    changed, weight = False, right
    while True:
        if a >= c and b >= d:
            r = min(a//c, b//d) if c else b//d
            a -= r*c
            b -= r*d
        elif c >= a and d >= b:
            r = min(c//a, d//b) if b else c//a
            c -= r*a
            d -= r*b
            weight += r
        else:
            break
        changed = True
    out = a, b, c, d
    assert a > c and d > b and a*d-b*c == p
    x, y = kernel(out, p)
    if right:
        x += y
    else:
        y += x
    u, v = kernel(m, p)
    lam = (y if v else x) % p
    assert lam and (x-u*lam) % p == (y-v*lam) % p == 0
    return out, weight, jacobi(lam, p), changed


def transfer(p):
    """Each edge reads through the first nonempty output. Graph rows: (dest,cost,sign)."""
    states = [(p, 0, 0, 1)]
    ids = {states[0]: 0}
    graph = []
    for m in states:
        row = []
        w, z = 0, 1
        while True:
            postpone = None
            for right in (0, 1):
                n, c, s, emitted = advance(m, right, p)
                if not emitted:
                    assert postpone is None
                    postpone = n, w+c, z*s
                    continue
                assert n[0] > n[1] and n[3] > n[2] and w+c > 0
                if n not in ids:
                    ids[n] = len(states)
                    states.append(n)
                row.append((ids[n], w+c, z*s))
            if postpone is None:
                break
            m, w, z = postpone
        graph.append(row)
    assert len(states) == p
    for a, b, c, d in states:
        if b and c:
            A = c*pow(a, -1, p) % p
            assert height(p, A) == 1 + height(a, b) + height(d, c)
    return graph


def jet(g, h, first=True, mod=None):
    """Negative loops only; first-return if first, all nonempty returns otherwise."""
    edges = [(i, j, c, s) for i, row in enumerate(g) for j, c, s in row if c <= h]
    # Only small modular degree probes and H<=10 pressure tests use this array.
    assert (h+1)*len(g) <= 200000
    series = []
    for twisted in (False, True):
        result = [0]
        v = [[1]+[0]*(len(g)-1)]
        for k in range(1, h+1):
            a = [0]*len(g)
            for i, j, c, s in edges:
                if c <= k:
                    a[i] += (s if twisted else 1)*v[k-c][j]
            if mod:
                a = [x % mod for x in a]
            result.append(a[0])
            if first:
                a[0] = 0
            v.append(a)
        series.append(result)
    if mod:
        return [((x-y)*pow(2, -1, mod)) % mod for x, y in zip(*series)]
    return [(x-y)//2 for x, y in zip(*series)]


def degrees(g):
    from flint import nmod_poly as poly
    mod = 65537
    bound = 2*sum(max(c for j, c, s in row) for row in g)
    f = jet(g, 2*bound, first=False, mod=mod)
    big = poly([0]*len(f)+[1], mod)
    r, t = big, poly(f, mod)
    u, v = poly([], mod), poly([1], mod)
    while t.degree() > bound:
        q, w = divmod(r, t)
        r, t, u, v = t, w, v, u-q*v
    assert v[0] and v.degree() <= bound and (v*poly(f, mod)-t) % big == 0
    h = t.gcd(v)
    return (t//h).degree(), (v//h).degree()


def moment(g, f, u, v):
    # Positive integer supersolution, using only rounded-UP edge weights.
    scale = 10**14
    wt = [scale]
    while wt[-1] > 1:
        wt.append((wt[-1]*u+v-1)//v)
    rows = [[(j, wt[c] if c < len(wt) else 1) for j, c, s in row] for row in g]
    x = [1]*len(g)
    for _ in range(100):
        y = [(sum(x[j]*a for j, a in row)+scale-1)//scale+1 for row in rows]
        if all(a <= b for a, b in zip(y, x)):
            break
        x = y
    else:
        raise ValueError('no supersolution')
    assert all(sum(x[j]*a for j, a in row) < xi*scale for row, xi in zip(rows, x))
    n = len(f)-1
    excess = sum((k-4)*a*u**k*v**(n-k) for k, a in enumerate(f))
    assert excess > 0
    return max(x), excess


def screen(n):
    # Search (v,t,u) with t*u-1=A via the forced remainder u mod A.
    # All screened large inputs stop well before the cutoff.
    for a in range(2, min(n, 100000)):
        if jacobi(a, n) != -1:
            continue
        u = -n % a
        if u == 1 or (a+1) % u == 0:
            h = height(n, a)
            assert h in (1, 2)
            return a, h
    assert n <= 100000
    return None


def sink(p, a, graph):
    # One explicit failure for each of two descent graphs (undirected).
    inv = [0]+[pow(i, -1, p) for i in range(1, p)]
    rep = [min(i, p-i, j, p-j) for i, j in enumerate(inv)]
    neigh = set()
    for i in range(2, p):
        if jacobi(i, p) != -1:
            continue
        if graph == 'contour':
            u, v, b, d = 0, 1, p, i
            targets = []
            while d:
                k = (b+d-1)//d
                b, d, u, v = d, k*d-b, v, k*v-u
                if v < p:
                    targets.append(u*inv[v] % p)
            assert len(targets) == height(p, i)
        else:
            b = next(x for x in range(2, p) if i*x % p < x)
            r, s = divmod(i*b, p)
            t = pow(r, -1, b)
            d = (p+s*t)//b
            assert max(s, t) < min(b, d) and b*d-s*t == p
            z = {1, b, d, s, t, b-s, b-t, d-s, d-t, b+d-s-t}
            assert max(z) < p
            targets = [i-1]+[x*inv[y] % p for x in z for y in z if x > y]
        for j in targets:
            if jacobi(j, p) == -1 and a in (rep[i], rep[j]):
                neigh.update((rep[i], rep[j]))
    neigh.remove(a)
    cost = lambda x: min(height(p, x), height(p, p-x))
    print(graph, p, a, cost(a), 'distinct others', len(neigh), 'min', min(map(cost, neigh)))


def main():
    for n in (105, 625, 131, 241, 4545):
        print('control', n, screen(n))
    for path in sorted(Path('data/z58/screens').glob('*.txt')):
        tests = [int(l.split()[0]) for l in path.read_text().splitlines() if l and l[0].isdigit()]
        misses = [n for n in tests if not screen(n)]
        print(path.name, len(tests), 'no negative H<=3:', *misses)
    for p in (17, 41, 73, 193, 241, 409, 577, 2521, 3361, 5569):
        assert all(p % i for i in range(2, isqrt(p)+1))
        g = transfer(p)
        f = jet(g, 10)
        hs = [height(p, i) for i in range(1, p) if pow(i, p//2, p) == p-1]
        assert (f[1], f[2], f[3]) == (0, hs.count(1), 2*hs.count(2))
        print('p', p, 'states/edges', len(g), sum(map(len, g)), 'negative first H=1..4', f[1:5])
        if p in (17, 41):
            print('modular degrees', *degrees(g))
        if p in (409, 5569):
            u, v = (3, 20) if p == 409 else (1, 10)
            print('pressure test', u, v, *moment(g, f, u, v), 'H=5..10', f[5:])
    sink(409, 84, 'contour')
    sink(5569, 938, 'split')
    for p, pair in ((15121, (1375, 602)), (26881, (114, 21237))):
        print('board', p, [(a, height(p, a), jacobi(a, p)) for a in pair])


if __name__ == '__main__':
    main()
