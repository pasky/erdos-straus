"""Finite pressure tests for z88 OVERLAP. Integer arithmetic; run from repo root."""
from functools import lru_cache
from itertools import combinations_with_replacement
from math import gcd, isqrt
from z86_wild import jac, frac, hj, screen


@lru_cache(maxsize=6000)
def divisors(n):
    ds = set()
    for i in range(1, isqrt(n)+1):
        if n % i == 0:
            ds.update((i, n//i))
    return ds


def box(p, w):
    return range(isqrt(p)//2+1, 1+isqrt(p*(w+1)**2)//(2*w))


def certificate(p, x, y, primes):
    n = x*y
    k = 4*n-p
    if k <= 0 or gcd(n, p) != 1:
        return None
    # k coprime to p*n for odd p (including controls). No coprimality of x,y needed.
    D = {a*b for a in divisors(x) for b in divisors(y)}
    reps = {a*b % k:a*b for a in ((1,p) if primes else divisors(p)) for b in D}
    for r, u in reps.items():
        if -r % k in reps:
            v = reps[-r % k]
            g = gcd(u,v)
            u,v = u//g,v//g
            h, rem = divmod(u+v,k)
            assert not rem and (p*n) % (u*v) == 0
            a,b = h*(p*n//u),h*(p*n//v)
            assert 4*n*a*b == p*(n*a+n*b+a*b)
            return tuple(sorted((u,v))), h
    return None


def anchors(p, x, w):
    ans = []
    for y in box(p,w):
        if gcd(x,y) != 1 or jac(x*y,p) != -1:
            continue
        s,t = -p*pow(y,-1,x)%x,-p*pow(x,-1,y)%y
        if 2*s <= x or 2*t <= y or 5*x*y-s*y-x*t != p:
            continue
        l,r = hj(x,s),hj(y,t)
        n,A = frac(l[::-1]+[5]+r)
        assert l[0] == r[0] == 2 and n == p and jac(A,p) == -1
        ans.append((min(l[1],r[1]),y,s,t))
    return sorted(ans,reverse=True)


if __name__ == '__main__':
    for p,w in [(11119687681,80),(322030801,10)]:
        assert all(p%d for d in range(2,isqrt(p)+1))
        b = box(p,w)
        print(p, b, len(b)*(len(b)+1)//2, flush=True)
        for x,y in combinations_with_replacement(b,2):
            c = certificate(p,x,y,True)
            if c:
                print(x,y,gcd(x,y),jac(x*y,p),c,'best',anchors(p,x,w)[:1],anchors(p,y,w)[:1],flush=True)
    # Deliberately allow every geometrically possible wing and drop all arithmetic filters.
    for p in (229849,471241,8089):
        S = set(box(p,10))
        for x in box(p,10):
            for s in range(x//2+1,(10*x-1)//18+1):
                assert 0 < (2*s-x)*9 < x
                S.update((s,5*x-s))
        assert not any(certificate(p,x,y,True) for x,y in combinations_with_replacement(S,2))
        print('full envelope miss',p,len(S))
    for name in ['odd squares','8 misses','r8_zeros_1e10','composite_zeros_le8e6','star_prime_zeros','gstar_zeros','extra']:
        panel = {'odd squares':[m*m for m in range(3,104,2)], '8 misses':[11,17,131,241],
                 'extra':[3361,229849,471241,2031121,266401,8089,260089]}.get(name)
        if panel is None:
            panel = screen(name)
        primes = name not in ('odd squares','composite_zeros_le8e6')
        nonempty = hits = 0
        for p in panel:
            b = box(p,80)
            nonempty += bool(b)
            if name == 'odd squares':
                assert not any(certificate(p,x,y,True) for x,y in combinations_with_replacement(b,2))
            hits += any(certificate(p,x,y,primes) for x,y in combinations_with_replacement(b,2))
        print(name,len(panel),nonempty,hits, flush=True)
