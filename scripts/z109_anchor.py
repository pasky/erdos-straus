"""z109 ANCHOR: consecutive donor jump and all single-row obstructions."""
from collections import Counter
from fractions import Fraction
from itertools import combinations
from math import gcd, isqrt


def divisors(n):
    out = []
    for i in range(1, isqrt(n) + 1):
        if n % i == 0:
            out.append(i)
            if i*i < n:
                out.append(n//i)
    return out


def donors(p):
    rows = set()
    for x in range(p//2+1, 3*p//2+1):
        n, k = p*x, 2*x-p
        ds = divisors(x)
        for d in {a*b*c for a in ds for b in ds for c in (1, p, p*p)}:
            if d > n or (n+d) % k:
                continue
            y = (n+d)//k
            assert (n+n*n//d) % k == 0
            z = (n+n*n//d)//k
            if x <= y and sum(t % 2 for t in (x, y, z)) == 1:
                assert y <= z and 2*x*y*z == p*(x*y+y*z+z*x)
                rows.add((x, y, z))
    return rows


def valuations(n):
    out = Counter()
    d = 2
    while d*d <= n:
        while n % d == 0:
            out[d] += 1
            n //= d
        d += 1 if d == 2 else 2
    if n > 1:
        out[n] = 1
    return out


def rank(vs, ell):
    basis = {}
    for v in vs:
        w = {k: a % ell for k, a in v.items() if a % ell}
        while w:
            pivot = min(w)
            if pivot not in basis:
                inv = pow(w[pivot], -1, ell)
                basis[pivot] = {k: a*inv % ell for k, a in w.items()}
                break
            mult = w[pivot]
            for k, a in basis[pivot].items():
                b = (w.get(k, 0) - mult*a) % ell
                if b:
                    w[k] = b
                else:
                    w.pop(k, None)
    return len(basis)


def vector(a, b):
    v = valuations(a)
    v.subtract(valuations(b))
    return {k: t for k, t in v.items() if t}


def main():
    p = 12049
    assert len(divisors(p)) == 2
    rows = donors(p)
    # Use the first slot and either p-dependent slot of the first two windows.
    candidates = []
    for row in sorted(rows):
        x = row[0]
        if 2*x-p in (1, 3):
            for y in row[1:]:
                if y % p == 0:
                    candidates.append((x, 2*y//p, row))
    hits = []
    for (x, f, u), (y, g, v) in combinations(candidates, 2):
        if y != x+1:
            continue
        for h in (w for eps in (-1, 1) for w in divisors(gcd(f-eps, g+eps))):
            if h % 4 != 3:
                continue
            d = gcd(f, g)
            a, b = f//d, g//d
            n = (p*h+1)//4
            if min(a, b) == 1 or n % (a*b):
                continue
            if not (set(valuations(d))-set(valuations(2*p*n))):
                continue
            assert (a+b) % h == 0
            t = (a+b)//h
            triple = (p*n, n*t//a, n*t//b)
            assert sum(Fraction(1, z) for z in triple) == Fraction(4, p)
            hits.append((h, f, g, u, v, triple))
    print('one-odd rows', len(rows), 'first two window charges', len(candidates))
    print('hits', hits)
    [(h, f, g, u, v, triple)] = [h0 for h0 in hits if h0[0:3] == (31, 13300, 4370)]
    counts = Counter()
    targets = [vector(a, b) for a, b in combinations(triple, 2)]
    for row in rows:
        generators = [vector(2*a, p) for a in row]
        support = set().union(*generators)
        for t in targets:
            if not set(t) <= support:
                counts['support'] += 1
                continue
            for ell in (2, 3, 5, 7, 11):
                if rank(generators+[t], ell) > rank(generators, ell):
                    counts[ell] += 1
                    break
            else:
                raise AssertionError((row, t))
    print('single-row exclusions', counts)
    assert sum(counts.values()) == 3*len(rows)


if __name__ == '__main__':
    main()
