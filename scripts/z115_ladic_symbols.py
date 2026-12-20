"""z115 LADIC: exact prime-level symbol and counterfactual checks. See the note for conventions."""
from collections import Counter, defaultdict
from math import comb, gcd
from pathlib import Path

from flint import nmod_mat

from z114_eisen_theta import balanced, contact, jacobi


def hj(n, a):
    while a:
        t = -(-n // a)
        n, a = a, t*a-n
        yield t


def continuants(digits):
    a, b = 0, 1
    yield b
    for t in digits:
        a, b = b, t*b-a
        yield b


def fricke(p, a):
    """x_i and shifts in the Fricke word (C_s evaluated at q_{i-1} j)."""
    q = list(continuants(hj(p, pow(a, -1, p))))
    assert q[-2:] == [a, p]
    for i, j in zip(q, q[1:-1]):
        yield (-i*pow(j, -1, p)) % p, i


def coeff(p, x, j):
    """6p^2 times the [j] coefficient of C_x. The two signs are combined."""
    y = pow(x, -1, p)
    u = 2*(j % p)-p
    v = 2*(j*y % p)-p
    assert u != -p and v != -p
    return 3*u*v - (y*(3*u*u-p*p) + (x-p)*(3*v*v-p*p))//2


def check_symbols(p):
    for x in range(1, p):
        s = (-pow(x, -1, p)) % p
        for j in range(1, p):
            c = coeff(p, x, j)
            assert c + coeff(p, s, j*s) == 0
            if x != 1:
                y = pow(1-x, -1, p)
                z = pow(1-y, -1, p)
                assert c + coeff(p, y, j*s) + coeff(p, z, j*z) == 0
        word = list(fricke(p, x))
        digits = list(hj(p, x))
        phi = sum(3-t for t in digits)
        seen = []
        nr = 0
        for j in range(1, p):
            y = j*x % p
            r = sum(b < y for b in seen)
            nr += (r == 0)
            seen.append(y)
            c = sum(coeff(p, u, i*j) for u, i in word)
            assert c == p*p*(3-phi-p+6*(j-1-r)) + 6*p*j*(y-j), (p, x, j, c)
        assert nr == len(digits)
    print('twisted relations + all Fricke coefficients OK', p)


class Layers:
    """C coefficients mapped to F_l[t]/t^l via the specified order-l character."""
    def __init__(self, p, ell, w=None):
        self.p, self.l = p, ell
        if w is None:
            w = next(v for i in range(2, p) if (v := pow(i, (p-1)//ell, p)) != 1)
        roots = {pow(w, r, p): r for r in range(ell)}
        assert len(roots) == ell and pow(w, ell, p) == 1
        self.L = L = [0] + [roots[pow(i, (p-1)//ell, p)] for i in range(1, p)]
        self.M = sum(i*L[i] for i in range(1, p//2+1)) % ell
        self.R = sum(i*(i-1)*L[i] for i in range(1, p)) % ell
        assert (3*self.R+4*self.M) % ell == 0
        self.w = w
        self.memo = {}

    def jet(self, x):
        if x not in self.memo:
            p, l, L = self.p, self.l, self.L
            buckets = [0]*l
            for j in range(1, p//2+1):
                buckets[L[j]] += coeff(p, x, j)
            jet = tuple(sum(c*comb(r, k) for r, c in enumerate(buckets)) * pow(6*p*p, -1, l) % l
                        for k in range(l))
            phi = sum(3-t for t in hj(p, x))
            assert (12*jet[0]+phi-x-pow(x, -1, p)) % l == 0
            self.memo[x] = jet
        return self.memo[x]

    def h(self, x):
        u = self.L[x]
        v, z, *_ = self.jet(x)
        return u, v, (z-u*v*pow(2, -1, self.l)) % self.l

    def check(self):
        p, l = self.p, self.l
        assert self.h(1) == (0, 0, self.R*pow(2, -1, l) % l)
        for x in range(1, p):
            a, b, z = self.h(x)
            assert self.h(-pow(x, -1, p) % p) == ((-a) % l, (-b) % l, (-z) % l)
            if x > 1:
                y = pow(1-x, -1, p)
                u, v, t = self.h(y)
                assert self.h(y-1) == ((a+u) % l, (b+v) % l, (t+z+(a*v-b*u)*pow(2, -1, l)) % l)


def null(a, l):
    m, d = a.nullspace()
    return nmod_mat([[m[i, j] for j in range(d)] for i in range(a.ncols())], l)


def board_table(p, l):
    """Rebuild the board's (T2,T3) comparator with FLINT. Largest panel p=1289."""
    def act(a, b, c, d, x):
        r, s = (1, 0) if x == p else (x, 1)
        i, j = (a*r+c*s) % p, (b*r+d*s) % p
        return (i*pow(j, -1, p)) % p if j else p

    n = p+1
    rel = nmod_mat(2*n, n, l)
    for k, (t, order) in enumerate([(0, 2), (-1, 3)]):
        for i in range(n):
            x = i
            for _ in range(order):
                rel[k*n+i, x] += 1
                x = act(0, -1, 1, t, x)
            assert x == i
    basis = null(rel, l)
    rows = basis.tolist()
    # Coordinates are obtained by restricting to independent rows of the basis.
    reduced, dim = basis.transpose().rref()
    assert dim == basis.ncols()
    pivots = [next(i for i, x in enumerate(r) if x) for r in reduced.tolist()]
    inv = nmod_mat([rows[i] for i in pivots], l).inv()
    maps = [
        [(1, 0, 0, 2), (2, 0, 0, 1), (2, 1, 0, 1), (1, 0, 1, 2)],
        [(1, 0, 0, 3), (3, 1, 0, 1), (1, 0, 1, 3), (3, 0, 0, 1), (3, -1, 0, 1), (-1, 0, 1, -3)]
    ]
    def tmap(q, mats):
        h = nmod_mat(n, n, l)
        for i in range(n):
            for m in mats:
                h[i, act(*m, i)] += 1
            h[i, i] -= q+1
        hb = h*basis
        t = inv*nmod_mat([[hb[i, j] for j in range(dim)] for i in pivots], l)
        assert hb == basis*t
        return t
    m2, m3 = (tmap(i, ms) for i, ms in enumerate(maps, 2))
    assert m2*m3 == m3*m2
    def common(k):
        return null(nmod_mat((m2**k).tolist()+(m3**k).tolist(), l), l)
    eig = common(5)
    assert eig.ncols() == common(6).ncols() == 5
    symbols = (basis*eig).tolist()
    def value(x):
        q = list(continuants(hj(p, x)))
        v = [p]+[j*pow(i, -1, p) % p for i, j in zip(q, q[1:])]
        return tuple(sum(int(symbols[i][k]) for i in v) % l for k in range(5))
    return value


def panel(p, l):
    h = Layers(p, l)
    h.check()
    val = board_table(p, l)
    short, long = defaultdict(list), defaultdict(list)
    for a in range(1, p):
        if jacobi(a, p) < 0:
            b = pow(a, -1, p)
            good = gcd(a+1, b+1) == (a*b-1)//p
            assert good == (len(list(hj(p, a))) <= 3)
            (short if good else long)[val(a)].append(a)
    pairs = [(a, b) for v in short for a in short[v] for b in long[v]]
    assert {(pow(a, -1, p), pow(b, -1, p)) for a, b in pairs} == set(pairs)
    controls = [(a, b) for xs in long.values() for a in xs for b in xs if a < b]
    def depth(a, b):
        assert h.h(a)[:2] == h.h(b)[:2]
        return next((k for k, (x, y) in enumerate(zip(h.jet(a), h.jet(b))) if x != y), l)
    print('panel', p, l, h.w, 'short', sum(map(len, short.values())), 'board collisions', len({a for a, _ in pairs}))
    print('ordered short/long triples (a,b,first differing degree; l for tie)', [(a, b, depth(a,b)) for a,b in pairs])
    print('unordered long/long controls', sorted(Counter(depth(a,b) for a,b in controls).items()))


def first_short(n):
    for a in range(2, n):
        if jacobi(a, n) != -1:
            continue
        r = -n % a
        if r == 1 or (a+1) % r == 0:
            b = tuple(hj(n, a))
            assert len(b) in (2, 3)
            return a, b
    return None


def main():
    for p in (5, 13, 17, 29, 41, 73, 113, 241):
        check_symbols(p)
    for p, l in [(41, 5), (113, 7), (409, 17), (2521, 5), (3361, 5)]:
        h = Layers(p, l)
        h.check()
        print('layer check p,l,w,M,R,H(1)', p, l, h.w, h.M, h.R, h.h(1))
    for p, l, w, a, b in [(15121, 7, 9543, 1375, 602), (26881, 5, 67, 114, 21237)]:
        h = Layers(p, l, w)
        print('pair', p, l, w, h.M)
        for x in (a, b):
            print(x, list(hj(p, x)), h.h(x), h.jet(x))
    for p, l in [(281, 5), (401, 5), (761, 5), (1289, 7)]:
        panel(p, l)
    for n in (625, 105, 4545, 131, 241):
        print('control n, 4-II/8-II/paired counts, first short', n, balanced(n), first_short(n))
    assert contact(4545, 11, 6, 10) == 3
    for row in Path('data/z58/screens/star_prime_zeros.txt').read_text().splitlines():
        if row.isdigit():
            print('star zero', row, first_short(int(row)))


if __name__ == '__main__':
    main()
