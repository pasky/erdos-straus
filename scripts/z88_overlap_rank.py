"""Exact signed/unsigned rank checks for OVERLAP §§4–6. No probable-prime input."""
from functools import lru_cache
from itertools import product
from math import gcd, isqrt, prod
from z86_wild import jac, screen


def trial_factors(n):
    out = []
    i = 2
    while i*i <= n:
        if n%i == 0:
            out.append(i)
            while n%i == 0:
                n //= i
        i += 1
    if n > 1:
        out.append(n)
    return out


@lru_cache(None)
def prove_prime(n):
    assert n >= 2
    if n <= 10**8:
        assert trial_factors(n) == [n]
        return
    # Complete n−1 factorization, certify a unit of order n−1.
    primes = trial_factors(n-1)
    for r in primes:
        prove_prime(r)
    assert any(pow(g,n-1,n) == 1 and all(pow(g,(n-1)//r,n) != 1 for r in primes)
               for g in range(2,500))


def row(p,a,b,u,d):
    X,Y = (p+a)//4,(p*b+1)//4
    assert a%4 == b%4 == 3 and min(a,b,u,d) > 0 and a*b == 4*u*d+1
    assert X*X%d == Y*Y%d == 0
    if u == 1:
        y,z = b*(X*X//d)-X,p*Y
        assert min(X,y,z)>0 and 4*X*y*z == p*(X*y+X*z+y*z)
    return X,Y


def seed(p):
    q = next(q for q in range(2,p) if jac(q,p)==-1)
    a,b = -p%(4*q),pow(-p,-1,4*q)
    u = (a*b-1)//(4*q)
    row(p,a,b,u,q)
    return a,b,u,q


def moves(p,r,left,factors,budget,verbose=False):
    # Supply is squarefree in both closed-component examples.
    N = (p+r)//4 if left else (p*r+1)//4
    assert N == prod(factors) and len(set(factors)) == len(factors)
    for f in factors:
        prove_prime(f)
    heights, found = [],set()
    for exps in product(range(3),repeat=len(factors)):
        d = prod(f**e for f,e in zip(factors,exps))
        u0 = -pow(4*d,-1,r)%r
        heights.append(u0)
        for u in range(u0,budget+1,r):
            end = (4*u*d+1)//r
            v = (r,end,u,d) if left else (end,r,u,d)
            row(p,*v)
            found.add(v)
    if left:  # no Type II escape holding X either
        ds = {prod(f**e for f,e in zip(factors,exps))%r
              for exps in product(range(2),repeat=len(factors))}
        assert all((-d)%r not in ds for d in ds)
    if verbose:
        print(r,'a' if left else 'b',heights)
    return found


def fixed_d(p,d,M,budget):
    # M minimal such that d|N² iff M|N, in these examples d = M or M²,
    # M prime or 1. The smaller of the two ends is below 4M.
    assert d in (M,M*M) and 4*budget*d+1 < 16*M*M
    if M>1:
        prove_prime(M)
    out=set()
    for u in range(1,budget+1):
        for left,r in [(True,-p%(4*M)),(False,pow(-p,-1,4*M))]:
            k,rem = divmod(4*d*u+1,r)
            if rem: continue
            v = (r,k,u,d) if left else (k,r,u,d)
            row(p,*v)
            out.add(v)
    return out


def trap():
    w=2097503564353303
    p,t,J,K = 356*w-19,75*w-4,89*w+14,1691*w-90
    prove_prime(p)
    start = seed(p)
    assert start == (19,75,4,89)
    edges=fixed_d(p,89,89,4)
    for r,left,fs in [(19,True,[89,w]),(75,False,[89,t]),(19,False,[K]),(75,True,[J])]:
        edges |= moves(p,r,left,fs,4,True)
    assert edges == {start}
    prove_prime(227)
    assert (w+1)%227 == 183 and (w+2)%885 == 0
    row(p,731,431,1,89*885)
    print('trap and escape',p,w%885)


def neutral():
    p=322030801
    prove_prime(p)
    x,y,r,s,z=(p+3)//4,(3*p+1)//4,(p+1)//2,(p+2)//3,(2*p+1)//3
    rows={(3,3,2,1)}
    for n in (x,y):
        for d in (n,n*n):
            end=(8*d+1)//3
            rows.add((3,end,2,d) if n==x else (end,3,2,d))
    assert len(rows)==5
    for a,b,u,d in rows:
        X,Y=row(p,a,b,u,d)
        for m,left,N in ((a,True,X),(b,False,Y)):
            fs=[f for f in [x,y,r,s,z] if N%f==0]
            assert moves(p,m,left,fs,u)<=rows
        assert fixed_d(p,d,1 if d==1 else x if d%x==0 else y,u)<=rows
    print('neutral',sorted(rows))


def checks():
    for p,path in [(229849,[(59,131,4),(1991,131,1)]),(471241,[(35,367,1)]),
                   (8089,[]),(11119687681,[(15,7,1)]),(322030801,[(63,16279,1)]),
                   (2031121,[(39,7,1)]),(266401,[(47,31,1)]),(260089,[(15,7,1)]),
                   (9601,[(19,39,1)]),(26041,[(11,10263,1)]),(1672609,[(7,131,1)]),
                   (3153419441929,[(424879511583,79,1)])]:
        prove_prime(p)
        a,b,u,d=seed(p)
        for A,B,U in path:
            assert (A==a or B==b) and U<u
            d=(A*B-1)//(4*U)
            assert jac(d,p)==-1
            row(p,A,B,U,d)
            a,b,u=A,B,U
        assert u==1
    X,_=row(229849,59,2063,3,10143)
    assert X*X%(3*10143) and jac(10143,229849)==-1
    for name in ['star_prime_zeros','gstar_zeros','r8_zeros_1e10']:
        tests=[p for p in screen(name) if p%8==1]
        print(name,len(tests),sum(seed(p)[2]==1 for p in tests))
    print('exact path checks OK')


if __name__=='__main__':
    trap()
    neutral()
    checks()
