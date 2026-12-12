"""Pooled normal unit-translation tests on full primitive discriminant intervals."""
from fractions import Fraction
from math import gcd, prod, isqrt
from functools import lru_cache
from sympy import divisors, factorint


@lru_cache(maxsize=50000)
def factors(d):
    return factorint(d)


@lru_cache(maxsize=50000)
def trace(r):
    f=factors(r)
    if max(f.values(),default=0)>1:
        return Fraction(0)
    return Fraction((-1)**len(f),prod(q-1 for q in f))


def rows(p):
    for x in range(p//4+1, 3*p//4+1):
        A=4*x-p
        for g in divisors(x):
            X=x//g
            H=4*X*X//A+1
            for h in range(H, (4*X*X+p)//A+1):
                D=A*h-4*X*X
                Y=g*h-X
                if X>=Y or Y%p==0 or D%4==0 or (D%2==0 and X%2):continue
                d=D//gcd(D,2)
                assert d>1 and 4*X*Y-p*h==D
                f=factors(d)
                if any(pow(-2*A,(q-1)//2,q)!=1 for q in f): continue
                wt=1<<(len(f)-1)
                r=d//gcd(X,d)
                t=gcd(X,D)
                u,v,s=X//t,Y//t,h//t
                assert D==r*t and Y==t*v and h==s*t
                assert A*s==4*t*u*u+r and A*v==p*u+g*r
                assert A*(4*g*t*v-p)==p*p+4*g*g*t*r
                yield x,g,h,d,r,wt


def test(p):
    N=mass=boundary=small=extra=0
    freq={}
    for x,g,h,d,r,w in rows(p):
        N+=1
        mass+=w
        freq[r]=freq.get(r,0)+w
        small+=w*(r<=isqrt(isqrt(p)))
        if d%(r*r)==0:
            if r==1:
                boundary+=w
            else:
                extra+=w
                assert x%(g*r)==0 and h%(r*r)==0
                g,h=g*r,h//(r*r)
            X=x//g
            D=(4*X*(g*h-X)-p*h)
            assert X%D==0 and h%D==0
            y=g*(g*h-X)
            z=p*((p*(h//D)+1)//4)
            assert x<y<z and 4*x*y*z==p*(x*y+y*z+z*x)
    print(p,N,mass,boundary,small,extra,'cheap',[(r,freq.get(r,0)) for r in (3,5,7,11)])
    for j in (1,2,3,4):
        # D<=p. Bound rounding by grouping directed integer intervals.
        unit=10**9
        L=sum((w*unit*trace(r)**(2*j)*(8*trace(r)-1))//7 for r,w in freq.items())
        U=L+len(freq)
        print(' ',j,L,U,'up to',unit,'rounded lower',-(-L//unit))
        assert L<=unit*boundary


if __name__=='__main__':
    for p in (73,97,193,241,409,577,1201,2689,3361,4801): test(p)
