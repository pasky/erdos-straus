"""Inverse grid test of a genuine automatic interval; exact, one engine."""
from fractions import Fraction
from functools import lru_cache
from itertools import permutations
from math import gcd, lcm
from sympy import divisors


D = lru_cache(maxsize=1024)(divisors)


def triples(p):
    for a in range(p//4+1, 3*p//4+1):
        t, N = 4*a-p, p*a
        for k in D(N*N):
            if k > N:
                break
            if (N+k) % t:
                continue
            b, c = (N+k)//t, (N+N*N//k)//t
            if a <= b:
                assert 4*a*b*c == p*(a*b+b*c+a*c)
                yield from permutations((a,b,c))


def intervals(p, x, y, z, lower=2):
    L = 1
    for g in range(1,4*y.bit_length()+4):
        L = lcm(L,g)
        if g < lower or g*y % L:
            continue
        for b in D(g*y):
            if b*b % g:
                continue
            for e in D(b*b):
                if (b+e) % z:
                    continue
                d = (b+e)//z
                if gcd(b,d) > 1 or gcd(b*b,y*d+b) != b*b//g:
                    continue
                assert b*z % e == 0
                v = b*z//e
                B = 1/(Fraction(1,z)+Fraction(1,v))
                A = 1/(Fraction(4,p)+Fraction(1,v)-Fraction(1,x))
                h = lcm(A.denominator,B.denominator)
                assert h*(B-A) == g and h*A*B == g*y
                yield g,v,x,y,z


def first(p):
    for t in triples(p):
        for hit in intervals(p,*t):
            return hit


def covering_hurdle(p, ts):
    possible = []
    for x in sorted({x for x,_,_ in ts}):
        a = Fraction(4,p)-Fraction(1,x)
        T,N = a.numerator,a.denominator
        for W in range(T,max(256,4*N.bit_length()),T):
            if all(N*N % j == 0 for j in range(1,W) if gcd(j,W) == 1):
                possible.append((x,T,W))
    return possible


if __name__ == '__main__':
    for p in (73,97,193,241,337,409,577,2521,3361,20521,21529,48409,66529,76441,944329):
        print(p,first(p))
    for p in (73,97,193,241,337,409,577,2521,3361):
        ts = list(triples(p))
        hits = [h for t in ts for h in intervals(p,*t)]
        s = {(x,z) for x,y,z in ts if z < y}
        adjacent = sorted((x,z) for x,z in s if (x,z+1) in s)
        print(p,'least V',min(h[1] for h in hits), 'adjacent',adjacent[:3],
              'hurdle',covering_hurdle(p,ts))
