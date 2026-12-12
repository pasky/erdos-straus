"""Use only the one-odd 2/p source, no ES enumeration."""
from collections import defaultdict
from fractions import Fraction
from itertools import combinations_with_replacement
from math import gcd, isqrt


def square_divisors(n):
    ds = [1]
    for r in range(2, isqrt(n)+1):
        if n%r == 0:
            v = 0
            while n%r == 0:
                n //= r
                v += 2
            ds = [i*r**e for e in range(v+1) for i in ds]
    if n > 1:
        ds = [i*n**e for e in range(3) for i in ds]
    return ds


def sources(p):
    out = defaultdict(set)
    for x in range(p//2+1, 3*p//2+1):
        n, k = p*x, 2*x-p
        for D in square_divisors(x):
            for m in (1, p, p*p):
                d = D*m
                if d > n or (n+d)%k:
                    continue
                y, r = divmod(n+d, k)
                z, t = divmod(n+n*n//d, k)
                if r or t or y < x or not ((x+y+z)%2):
                    continue
                assert 2*x*y*z == p*(x*y+y*z+z*x)
                u, = [a for a in (x,y,z) if a%2]
                for v in (x,y,z):
                    if v%2 == 0:
                        g = gcd(2*v-p, p*v)
                        K, N = (2*v-p)//g, p*v//g
                        d = K*u-N
                        assert d>0 and d%2 and N*N%d==0
                        out[v,K,N].add(d)
    return out


def assess(p):
    out = sources(p)
    collisions = adjacent = prime_adjacent = 0
    hits = {}
    expansion = []
    for (v,k,n), ds in out.items():
        rho = Fraction(2*v,p)
        L = sorted(ds)
        if len(L)>1 and all(k%r for r in range(2,isqrt(k)+1)):
            groups = [[b for b in L if isqrt(a*b)**2 == a*b] for a in L]
            m = max(len({g*h for g in C for h in C}) for C in groups)
            if m>len(L):
                expansion.append((v,k,m,len(L)))
        for a,b in zip(L,L[1:]):
            if isqrt(a*b)**2 == a*b:
                adjacent += 1
                assert isqrt(a*b) not in ds and k>=3
                if all(k%r for r in range(2,isqrt(k)+1)):
                    prime_adjacent += 1
                    assert (isqrt(a*b)-n)%k == 0
        for a,b in combinations_with_replacement(L, 2):
            for sign in (-1,1):
                for t in (0,-1,1,-2,2):
                    w = Fraction(a,n)*Fraction(b,n)**sign*rho**t
                    A, B = isqrt(w.numerator), isqrt(w.denominator)
                    if A*A != w.numerator or B*B != w.denominator:
                        continue
                    plain = sign == -1 and t == 0 and a != b
                    collisions += plain
                    if (A+B)%k or n%(2*A*B):
                        continue
                    T = (n//(2*A*B))*((A+B)//k)
                    assert Fraction(4,p)==Fraction(2,v)+Fraction(1,T*A)+Fraction(1,T*B)
                    kind = 'plain' if plain else 'shift'
                    hits.setdefault(kind,(v,k,a,b,sign,t,A,B))
    print(p, len(out), collisions, adjacent, prime_adjacent, expansion, hits,flush=True)


if __name__ == '__main__':
    for p in (13,17,73,97,193,241,337,409,577,1009,2521,3361,5569,9601,21841):
        assess(p)
