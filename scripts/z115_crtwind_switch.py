"""Full two-type CRT switch. Exact arithmetic; no external modules."""
from collections import Counter
from fractions import Fraction
from math import gcd, isqrt
from typing import NamedTuple

PANEL = (73, 193, 241, 409, 577, 2521, 3361, 5569, 9601, 21841)


def factors(n):
    d = 2
    while d*d <= n:
        if n%d == 0:
            e = 0
            while n%d == 0:
                n //= d
                e += 1
            yield d, e
        d += 1 if d == 2 else 2
    if n > 1:
        yield n, 1


def sf(n):
    for q, e in factors(n):
        n //= q**(2*(e//2))
    return n


def divs(n, power=1):
    out = [1]
    for q, e in factors(n):
        out = [a*q**i for a in out for i in range(power*e+1)]
    return out


def pp(t):
    return len(list(factors(t))) == 1


class Edge(NamedTuple):
    P: int  # p (Type II) or 1 (Type I)
    x: int
    k: int
    G: int
    W: int

    def check(self, p):
        P, x, k, G, W = self
        assert P in (p, 1) and min(self) > 0
        assert x%4 == k%4 == 3 and k%p and gcd(x, P) == 1
        assert x*k == P+4*G*W*W and gcd(x*k, G*W) == 1
        assert sf(G) == G and (p+k)%(4*G) == (p//P*x+1)%(4*G) == 0
        assert ((p+k)%(4*G*W) == 0) == ((p//P*x+1)%(4*G*W) == 0)
        return self

    def exit(self, p):
        return (p+self.k)%(4*self.G*self.W) == 0

    def triple(self, p):
        P, x, k, G, W = self.check(p)
        M = (p+k)//4
        V, r = divmod(M, G*W)
        assert r == 0 and (V+p//P*W)%k == 0
        y = p*(p//P*x+1)//4
        z, r = divmod(p*M+P*G*V*V, k)
        assert r == 0 and (z%p == 0) == (P == p)
        assert sum(Fraction(1, a) for a in (M, y, z)) == Fraction(4, p)
        return tuple(sorted((M, y, z)))


def exits(p):
    """All exits via a least denominator and its two labelled companions."""
    sols = {}
    for M in range(p//4+1, 3*p//4+1):
        k = 4*M-p
        for D in divs(M, 2):
            for P in (p, 1):
                x, r = divmod(P+4*D, k)
                if r:
                    continue
                G = sf(D)
                W = isqrt(D//G)
                e = Edge(P, x, k, G, W)
                s = e.triple(p)
                if M != s[0]:
                    continue
                V = M//(G*W)
                if P == p:
                    f = Edge(P, (p+4*G*V*V)//k, k, G, V)
                else:
                    H = (p*x+1)//(4*G*W)
                    f = Edge(P, x, (1+4*G*H*H)//x, G, H)
                assert f != e and f.triple(p) == s
                assert sols.setdefault(s, {e, f}) == {e, f}
    return sols


def admissible(p, P, t, G, w, X):
    if P == p:
        return w%p != 0
    return not X or (1+4*G*w*w)//t%p != 0


def transport(p, e, X, swap, flip=True, half=False):
    P, x, k, G, w = e
    t = x if X else k
    N = (p//P*x+1)//4 if X else (p+k)//4
    Q, H = P, G
    if swap:
        H = sf(N//G)
        j = isqrt(N//(G*H))
        if not X:
            Q = p//P
        z = (P if X else 1)*j*pow(2*w, -1, t)%t
    else:
        z = w%t
    if flip:
        l, a = list(factors(t))[-1]
        d = l**a
        u = t//d
        mul = 1 - 2*u*pow(u, -1, d)
        def order(a):
            v = a*mul%t
            return min(a%t, -a%t) < min(v, t-v)
        if flip != 'rank' or order(z) != order(w):
            z = z*mul%t
    r = w%t
    if (2*z > t) ^ (2*r > t) ^ half:
        z = t-z
    assert r and z and (Q+4*H*z*z)%t == 0
    # Preserve the ordinal of w in its positive residue progression,
    # omitting invalid lifts in *both* directions.
    rank = sum(admissible(p, P, t, G, b, X) for b in range(r, w, t))
    while True:
        if admissible(p, Q, t, H, z, X):
            if not rank:
                break
            rank -= 1
        z += t
    y = (Q+4*H*z*z)//t
    return Edge(Q, t if X else y, y if X else t, H, z)


def turn(p, e, *args):
    f = transport(p, e, *args).check(p)
    assert transport(p, f, *args) == e
    return f


def sources(p, bound=None):
    for x in range(3, (bound or isqrt(p))+1, 4):
        if not pp(x) or pow(x, p//2, p) != p-1:
            continue
        for G in sorted(g for g in divs((x+1)//4) if sf(g) == g):
            w = next(w for w in range(1, x//2+1) if (p+4*G*w*w)%x == 0)
            yield Edge(p, x, (p+4*G*w*w)//x, G, w).check(p)


def stopped(p, e, X, rule):
    if X:
        return turn(p, e, True, e.P == 1 and rule[2], True, rule[3] and e.P == 1)
    f = turn(p, e, False, True, *rule[:2])
    return e if e.exit(p) or f.exit(p) else f


def walk(p, start, rule, bound=10**8):
    """Raw stopped walk, classify the first attempted box crossing separately."""
    path, X = [start], False
    assert stopped(p, start, True, rule) == start
    while True:
        f = stopped(p, path[-1], X, rule)
        if max(f) > bound:
            return 'BX' if X else 'BK', path
        if f == path[-1]:
            if X:
                return 'X', path
            # Either end of a K-pair containing an exit is a certificate.
            if not f.exit(p):
                g = turn(p, f, False, True, *rule[:2])
                g.triple(p)
                return 'D', path
            f.triple(p)
            return 'E', path
        assert stopped(p, f, X, rule) == path[-1] and f not in path
        path.append(f)
        X = not X


def panel():
    from itertools import product
    print('p I II classes-I classes-II sources paths: default, union of 16, odd lengths')
    for p in PANEL:
        sols = exits(p)
        cls = {P: [e.G for pair in sols.values() for e in pair if e.P == P]
               for P in (1, p)}
        A, B = cls[1], cls[p]
        seeds = list(sources(p))
        counts = Counter()
        wins = set()
        sizes = set()
        for rule in product((False, True), repeat=4):
            for start in seeds:
                kind, path = walk(p, start, rule)
                if rule == (True, False, True, False):
                    counts[kind] += 1
                if kind in ('E', 'D'):
                    assert len(path)%2
                    wins.add(start)
                    sizes.add(len(path))
        print(p, len(A)//2, len(B)//2, sorted(set(A)), sorted(set(B)), len(seeds),
              sorted(counts.items()), len(wins), sorted(sizes))


RULE = ('rank', False, False, True)


def inside(p, e):
    B = 2*p*p
    return max(e) <= B and (e.exit(p) or max(turn(p, e, False, True, *RULE[:2])) <= B)


def induced(p, e, X):
    assert inside(p, e)
    f = stopped(p, e, X, RULE)
    if inside(p, f):
        return f
    assert X
    return e


def verify_path(p, path, odd):
    for i, e in enumerate(path):
        for X in (False, True):
            peer = i + (1 if bool(i%2) == X else -1)
            if not 0 <= peer < len(path):
                peer = i
            assert induced(p, e, X) == path[peer]
    assert len(path)%2 == odd


def sorted_panel():
    print('K by CRT rank. p x≤√p results, first odd orbit with G>1 (x≤p); exact odd orbit examples')
    for p in PANEL:
        q = isqrt(p)
        for pair in exits(p).values():
            for e in pair:
                assert induced(p, e, False) == e
        counts = Counter()
        first = None
        special = None
        for s in sources(p, p):
            if s.x > q and first and (p != 193 or special):
                break
            kind, path = walk(p, s, RULE, 2*p*p)
            if s.x <= q:
                counts[kind] += 1
            if s == Edge(409, 11, 47, 3, 3):
                assert kind == 'X' and all(not e.exit(p) for e in path)
                verify_path(p, path, False)
                print('  barren', [tuple(e) for e in path])
            if kind not in ('D', 'E'):
                continue
            verify_path(p, path, True)
            if s.G != 1 and not first:
                first = s.x, s.G, len(path), kind
            if s in (Edge(193, 47, 119, 6, 15), Edge(3361, 43, 115, 11, 6)):
                assert kind == 'E'
                special = path
        print(p, sorted(counts.items()), first)
        if special:
            print('  path', [tuple(e) for e in special], 'triple', special[-1].triple(p))


if __name__ == '__main__':
    panel()
    sorted_panel()
