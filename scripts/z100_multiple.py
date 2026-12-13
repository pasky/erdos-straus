"""Mismatched reciprocal midpoints, z100 MULTIPLE. Exact integer arithmetic."""
from fractions import Fraction as F
from functools import cache
from math import gcd
from sympy import factorint, isprime
from itertools import permutations
from sys import argv


@cache
def factor(n):
    assert n > 0
    d = 2
    out = []
    while d*d <= n:
        k = 0
        while n % d == 0:
            k += 1
            n //= d
        if k:
            out.append((d, k))
        d = 3 if d == 2 else d+2
    if n > 1:
        out.append((n, 1))
    return out


@cache
def splits(x):
    ds = [1]
    for p, k in factor(x):
        ds += [d*p**j for j in range(1, 2*k+1) for d in ds]
    return [(d, x*x//d) for d in ds if (x+d) % 2 == (x+x*x//d) % 2 == 0]


def targets(p):
    # All sorted ordinary triples. Search factors <= px including p.
    for x in range(p//4+1, 3*p//4+1):
        h = 4*x-p
        n = p*x
        for i in range(1, x+1):
            if x*x % i:
                continue
            for u in {i, x*x//i}:
                for d in (u, p*u, p*p*u):
                    if d > n:
                        continue
                    y, rem = divmod(n+d, h)
                    if rem or y < x:
                        continue
                    z, rem = divmod(n+n*n//d, h)
                    if not rem:
                        assert 4*x*y*z == p*(x*y+y*z+z*x)
                        yield x, y, z


def check(p, q, A, B, T):
    assert all(v > 0 for v in A+B)
    assert all(sum(F(1, v) for v in row) == F(4, p*q) for row in (A, B))
    assert all(any(v % q for v in row) for row in (A, B))
    assert all(q*(F(1, x)+F(1, y)) == F(2, z) for x, y, z in zip(A, B, T))


@cache
def odd_primes(n):
    assert 0 < n < 2**64
    fs = factorint(n)
    for q, k in fs.items():
        assert isprime(q)
        n, rem = divmod(n, q**k)
        assert rem == 0
    assert n == 1
    return [int(q) for q in fs if q != 2]


def powers(q, L):
    s = q
    while s <= L:
        yield s
        s *= q


def joins(p, T, common):
    # W=Y+s*b <= V=Z+t*c in the all-mixed case. For common put s=1.
    X, Y, Z = T
    H = 2*p*X//(2*X-p) if 2*X > p else 2*p*(p*X**3+X*X)
    R = 2*p*X*H*H if 2*X > p else p*X*X
    if not common and Y >= H:
        return
    for b, b1 in splits(Y):
        n = (2*Z-p)*(Y+b if common else Y)-p*Z
        if common:
            n = gcd(n, (2*X-p)*(Y+b1)-p*X)
        for q in odd_primes(abs(n)):
            if not common and b1 % q == 0:
                continue
            for s in ([1] if common else powers(q, (H-Y)//b)):
                W = Y+s*b
                for a, a1 in splits(X):
                    if a % q == 0:
                        continue
                    for r in powers(q, R):
                        U = r*X+a
                        h = (2*W-p)*U-p*r*W
                        if h <= 0:
                            break
                        V, rem = divmod(p*U*W, h)
                        if rem or V <= Z or (not common and V < W):
                            continue
                        # V-Z=t*c with q not dividing c1=Z²/c.
                        c = gcd(Z*Z, V-Z)
                        c1 = Z*Z//c
                        t = (V-Z)//c
                        if t == 1 or c1 % q == 0 or (Z+c) % 2 or (Z+c1) % 2:
                            continue
                        v = t
                        while v % q == 0:
                            v //= q
                        if v != 1:
                            continue
                        m = max(r, s, t)
                        A = (m//r)*(U//2), m*(W//2), m*(V//2)
                        B = m*((X+r*a1)//2), (m//s)*((s*Y+b1)//2), (m//t)*((t*Z+c1)//2)
                        check(p, m, A, B, T)
                        yield m, A, B, T


def run(p):
    ts = list(targets(p))
    for common in (False, True):
        hits = set()
        for T in ts:
            for T1 in permutations(T):
                # With no common column normalise by ordering the last two.
                if not common and T1[1] > T1[2]:
                    continue
                hits.update(joins(p, T1, common))
        print(p, len(ts), 'common' if common else 'all-mixed', len(hits), min(hits, default=None), flush=True)


if __name__ == '__main__':
    for p in map(int, argv[1:]):
        run(p)
