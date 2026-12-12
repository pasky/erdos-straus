"""Sign-preserving two-sided defect division. See notes/z89/OBSTRUCT.md §§6ff."""
from functools import lru_cache
from fractions import Fraction
from math import gcd
from sympy import divisors as all_divisors, isprime
from scripts.z89_obstruct import lift, panels


@lru_cache(maxsize=16384)
def ds(n):
    return list(map(int,all_divisors(n)))


def test(p,k,x,parts):
    # completion after 1/x; k is the reduced numerator, remaining denominator N
    g = gcd(4*x-p,p*x)
    N = p*x//g
    assert k == (4*x-p)//g
    a,b=parts
    assert N==a*b
    run={}
    for i in ds(a):
        for j in ds(b):
            d=i*j
            if -d%k in run:
                z=run[-d%k]
                g=gcd(z,d)
                u,w=z//g,d//g
                y,z=(u+w)*N//(u*k),(u+w)*N//(w*k)
                assert Fraction(4,p)==sum(Fraction(1,n) for n in (x,y,z))
                return (x,y,z)
            run[d%k]=d


@lru_cache(maxsize=16384)
def x_exit(p,D):
    k=-p%(4*D)
    X=(p+k)//4
    assert X% D==0 and X%p
    triple=test(p,k,X,(p,X))
    if triple:
        return 'X',k,triple
    C=(k+1)//4
    if C%p:
        triple=test(p,k,p*C,(p,C))
        if triple:
            return 'C',k,triple


def step(p,q,v,allow_unsigned=False):
    neg=lambda x: pow(x,(p-1)//2,p)==p-1
    assert neg(q) and (p+4*v)%q==0 and (allow_unsigned or not neg(v)) and v%p
    Q=(p+4*v)//q
    r,s=(p+q)//4,(p+Q)//4
    n=r*s
    visited=set()
    for i in ds(r):
        for j in ds(s):
            D=i*j
            if D in visited or not (allow_unsigned or neg(D)):
                continue
            visited.add(D)
            for u in ds(v):
                if neg(u)==neg(D):
                    continue
                R=D*pow(u,-1,p)%p
                E=(n//D)*pow(v//u,-1,p)%p
                H=(4*R*E-1)//p
                assert neg(R) and neg(E) and 4*R*E==p*H+1
                out=x_exit(p,R)
                if not out:
                    hit=test(p,H,p*R*E,(R,E))
                    if hit:
                        out='Y',H,hit
                if out:
                    return v,D,u,R,E,out


def run(p,multipliers):
    assert isprime(p) and p%24==1
    q,c,trace,v,Q=lift(p)
    used=set()
    for m in multipliers:
        if gcd(m,q)!=1:
            continue
        a=m*(c*pow(m,-1,q)%q)
        if a in used or pow(a,(p-1)//2,p)!=1:
            continue
        used.add(a)
        out=step(p,q,a)
        if out:
            return m,out
    return None


if __name__=='__main__':
    for p in (329617,1724209,183783601,1299601,4189609,322030801,3153419441929,7623960367129):
        print(p,run(p,range(1,4)),flush=True)
    print('dyadic',run(1724209,(2**j for j in range(16))))
    p=54211053961
    assert isprime(p) and lift(p)[:4]==(123,89,[89,53,44],704)
    assert [pow(v,(p-1)//2,p) for v in (89,212,335)]==[p-1,p-1,1]
    for p in (329617,1724209,183783601,2094481,4617649):
        q,c,*_=lift(p)
        print('full, least c',p,step(p,q,c,True))
    for panel,nums in panels():
        if panel.startswith('composite'):
            continue
        cases = [p for p in nums if p%24==1]
        print(panel,len(cases),'miss',[p for p in cases if not run(p,range(1,4))],flush=True)
