"""Finite high-cut test at specified integers, no search for new prime zeros."""
from itertools import combinations, product
from math import gcd, prod
from sympy import primerange, n_order


def plant(p,limit,R=1,Q=1,dyadic=False):
    pool=[r for r in primerange(7,limit) if r%4==3 and pow(p,(r-1)//2,r)==r-1]
    roots={r:pow(-p*pow(4,-1,r),(r+1)//4,r) for r in pool}
    if R>1:
        assert R in pool and n_order(Q,R)==R-1
    pool=[r for r in pool if gcd(r,Q*R)==1]
    counts=[0,0,0]
    best=None
    for n in ((3,) if dyadic else (1,3)):
        for primes in combinations(pool,n):
            A=prod(primes)
            if 16*A*A>=p:continue
            if R>1 and (A*A+4*Q*Q*p)%R:continue
            pieces=[roots[r]*(A//r)*pow(A//r,-1,r) for r in primes]
            for signs in product((-1,1), repeat=n):
                u=sum(i*j for i,j in zip(signs,pieces))%A
                h=4*u-A
                if not 0<h<A//2 or u%Q or (h-R)%(R*R):continue
                if R>1 and gcd(h//R,2*3*5*7)!=1:continue
                d=(p+4*u*u)//A
                v=d-u
                k=d*h
                assert 4*u*v==p+k and k<p and pow(d,(p-1)//2,p)==p-1
                assert (u+v)%d==0 and gcd(k,u*v)==1
                if R>1:
                    assert gcd(d,R)==1 and (u//Q+Q*v)%R==0
                counts[0]+=1
                counts[1]+=h==1
                counts[2]+=(u//Q+Q*v)%k==0
                if best is None or h*best[1]<best[0]*A:
                    best=(h,A,u,v,k,d,primes)
    print(p,R,Q,counts,best)


if __name__=='__main__':
    for p in (73,241,409,577,8813281,11119687681,3153419441929):
        plant(p,900)
    plant(3189177846574333650961,2200,19,3,True)
