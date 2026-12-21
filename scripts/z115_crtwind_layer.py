"""Support falsifier for Hecke-5 plus transposition, not an ES proof."""
from collections import Counter
from functools import lru_cache
from math import isqrt
from pathlib import Path
from random import Random

from review_r275_windows import primes_upto, sqrt_mod
from z115_crtwind_flow import Chamber, anchor, attach, twists
from z115_crtwind_switch import divs, factors, sf

# z84 GEOM_LATTICE §7.2 (only the inputs, no assumption of S1 emptiness used).
S1 = (3361, 7681, 31081, 51361, 58321, 88729, 167521, 197521, 217681, 225289,
      231961, 285121, 290761, 291481, 370801, 704449, 711649, 1093681, 1312921,
      1456921, 2084041, 2476321, 3622081, 3888889, 6193441, 18133369, 11119687681)

# Sparse certificates when the simpler direct II test did not suffice.
# Full search not used by replay: each row and all its incident labels checked.
EXTRA = {
    3361: [Chamber(True, 11, 79, 2, 9, 9)],
    229681: [Chamber(True, 703, 5303, 11, 692, 0)],
    270001: [Chamber(True, 149807, 66, 436, 149371, 588), Chamber(False, 71, 3, 1, 70, 316)],
    610681: [Chamber(False, 19, 1, 3, 16, 8033)],
    684961: [Chamber(True, 6919, 19027, 1, 6918, 8)],
}


def negative_count(p):
    # Count (x,z,D) with x <= z, then include swaps. CRT/Hensel, all roots.
    count = 0
    for x in range(3, isqrt(p)+1, 4):
        u, roots = 1, [0]
        for l, e in factors(x):
            if pow(-p, l//2, l) != 1:
                roots = []
                break
            a, v = sqrt_mod(-p, l), l
            for _ in range(1, e):
                a += v*(-((p+a*a)//v)*pow(2*a, -1, l)%l)
                v *= l
            m = pow(u, -1, v)
            roots = [r+u*((b-r)*m%v) for r in roots for b in (a, -a)]
            u *= v
        for D in roots:
            if D%2:
                z, rem = divmod(p+D*D, 2*x)
                assert not rem and 0 < D < x
                if z >= x:
                    count += 1+(z > x)
    return count


def layer(p, five=True):
    a = anchor(p)
    q, v = a.t, a.s-a.r
    start = q, (p+v*v)//(2*q), v
    L, seen = [start], {start}
    for t in L:
        yield t
        nbrs = set()
        for u in twists(p, q, v, t):
            if u is not None:
                nbrs.update(twists(p, q, v, u))
        if five and p%5 in (1, 4):
            nbrs.update(twists(p, 5, 2 if p%5 == 1 else 1, t))
        for n in sorted(nbrs-seen):
            assert n[0]%4 == 3 and 0 < n[2] < min(n[:2]) and 2*n[0]*n[1] == p+n[2]**2
            L.append(n)
            seen.add(n)


def labels(p, token):
    c = attach(p, token)
    return c.t, 4*(c.r+c.d)-1, 4*(c.s+c.d)-1


@lru_cache(maxsize=16384)
def squares(n):
    return tuple(divs(n, 2))


def direct(p, x):
    assert 0 < x < p and x%4 == 3 and pow(x, p//2, p) == p-1
    C = (x+1)//4
    for D in squares(C):
        k, rem = divmod(p+4*D, x)
        if rem:
            continue
        G = sf(D)
        w = isqrt(D//G)
        if w < k:
            r, s = sorted((w, k-w))
            c = Chamber(False, k, G, r, s, C//G-w)
            assert c.project(p, w).x == x and any(c.marks(p))
            return c
    return None


def verify_more(p, allowed):
    if p not in EXTRA:
        return False
    for c in EXTRA[p]:
        incident = set()
        for w in (c.r, c.s):
            e = c.project(p, w)
            incident.add(e.x)
            if e.G == 1:
                incident.add(e.k)
        assert incident & allowed
        allowed.update(incident)
        marks = list(c.marks(p))
    return bool(marks)


def test(p):
    tried = set()
    for token in layer(p):
        for x in labels(p, token):
            if x not in tried:
                tried.add(x)
                if direct(p, x):
                    return 'direct'
    return 'extra' if verify_more(p, tried) else 'miss'


def profile(p):
    n = negative_count(p)
    plain = set(layer(p, False))
    extended = set(layer(p))
    assert plain <= extended and n%len(extended) == 0
    X = sorted({x for t in extended for x in labels(p, t)})
    hit = {x: c for x in X if (c := direct(p, x))}
    if not hit:
        assert verify_more(p, set(X))
    # Diagnostic only. Sample with replacement within each dyadic bucket,
    # using the same Jacobi-negative sign but not requiring all factors split.
    rng = Random(p)
    samples = []
    for _ in range(8):
        wins = 0
        for x in X:
            a = 1 << (x.bit_length()-1)
            while True:
                y = rng.randrange(a, min(2*a, p))
                if y%4 == 3 and pow(y, p//2, p) == p-1:
                    break
            wins += direct(p, y) is not None
        samples.append(wins)
    if hit:
        x = min(hit)
        c = hit[x]
        w = (x+1)//(4*c.G)-c.d
        first = x, c.G, w, c.t
    else:
        first = 'extra'
    print(p, n, len(plain), len(extended), len(X), len(hit), samples, first)


if __name__ == '__main__':
    initial = [p for p in primes_upto(10**6) if p%24 == 1 and p%5 in (1, 4)]
    print('primes 1 (24), ±1 (5), ≤10^6', Counter(map(test, initial)))
    for name in ('star_prime_zeros', 'gstar_zeros', 'r8_zeros_1e10'):
        lines = (Path('data/z58/screens') / (name+'.txt')).read_text().splitlines()
        primes = [int(s.split()[0]) for s in lines if s and not s.startswith('#')]
        print(name, '1 (8)', Counter(test(p) for p in primes if p%8 == 1))
    print('S1: p negative q-path q+5-layer labels direct controls×8 first (x,G,W,k)')
    for p in S1:
        profile(p)
