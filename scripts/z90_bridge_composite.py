"""Finite graph, orientation and pair checks for BRIDGE R3c, exact integers."""
from itertools import product
from math import gcd,isqrt,prod
from sympy import isprime,sqrt_mod,divisors,primerange


def mul(x,y):
    a,b=x; c,d=y
    return (a*c+2*b*d,a*d+b*c)


def conj(x):
    return x[0],-x[1]


def normprime(p):
    for b in range(1,2*isqrt(p)+5):
        a=isqrt(p+2*b*b)
        if a*a==p+2*b*b: return a,b
    raise ValueError(p)


def negative(x,p):
    assert x%p
    return pow(x,(p-1)//2,p)==p-1


def eps(p):
    return int(negative(1+int(sqrt_mod(2,p)),p))


def graph(rs):
    assert len(set(rs))==len(rs) and all(isprime(l) for l in rs)
    assert rs[0]%8==7 and all(l%8==1 for l in rs[1:])
    adj=[[j for j,y in enumerate(rs) if i!=j and negative(y,x)] for i,x in enumerate(rs)]
    def lap(x):
        return tuple(sum(x[i]^x[j] for j in v)%2 for i,v in enumerate(adj) if i)
    labels=[(0,)+tail for tail in product([0,1],repeat=len(rs)-1)]
    assert len(set(map(lap,labels)))==len(labels)
    x=next(x for x in labels if lap(x)==tuple(map(eps,rs[1:])))
    norms=list(map(normprime,rs)); choices=[]
    for z in product([0,1],repeat=len(rs)):
        pis=[conj(t) if b else t for t,b in zip(norms,z)]
        U,V=(1,0),(1,0)
        for pi,c in zip(pis,x):
            if c: U=mul(U,pi)
            else: V=mul(V,pi)
        if (U[0]-U[1]-V[1])%4: continue
        for i in range(1,len(rs)):
            r=rs[i];a,b=pis[i]; t=-a*pow(b,-1,r)%r
            a,b=mul(V,conj(U)) if x[i] else mul(U,conj(V))
            if negative((a+b*t)*(1+t*pow(2,-1,r)),r): break
        else:
            choices.append((pis,mul(mul(U,V),(-1,1))))
    assert len(choices)==1
    P=prod(r for j,r in enumerate(rs) if x[j]); Q=prod(rs)//P
    return x,P,Q,*choices[0]


def hit(n,q):
    ds=divisors(n)
    z={a%q:a for a in ds}
    for a in ds:
        if -a%q in z:
            b=z[-a%q]; g=gcd(a,b)
            return a//g,b//g


def main():
    for p,q in [(3049,31),(577,79)]:
        x,P,Q,pis,(a,b)=graph([q,p])
        assert negative(a+3*b,7)
        for w in range(617,10000000,616):
            if not isprime(w) or negative(w,p) or not negative(w,q) or eps(w):continue
            y,U,V,rhos,(a,b)=graph([q,p,w]);assert y==x+(0,)
            if negative(a+3*b,7):continue
            K=(U+V)//4; K0=(P+Q)//4
            assert K%154==K0%154==0 and 154%q!=0
            assert hit(154,q) and not hit(K0//7,q)
            print('change',p,q,w,y,U,V,rhos,K,hit(154,q)); break
        else: raise ValueError(p)
    for rs in ([31,3049,17],[79,577,17]):
        print('branches',rs,graph(rs))
    for p in (1297,21121):
        x,P,Q,*_=graph([7,p,17])
        assert eps(p) and P==p and Q==119 and (P+Q)%472==0
        assert negative(119,p)
        X=(p+119)//4
        Y,Z=p*X,p*(X//118)
        assert 4*X*Y*Z==p*(X*Y+Y*Z+Z*X)
        qs=[q for q in primerange(7,(p+4)//3+1) if q%8==7 and negative(q,p)]
        print('119',p,x,X,len(qs),[q for q in qs if hit((p+q)//4,q)])
    for p,s in [(17,92788),(41,1398212)]:
        r=s+(1 if eps(p) else -1)
        t=(2*r*r-1)//p; q=2*s*s-1
        assert s%4==0 and isprime(s//4) and isprime(r) and min(s//4,r)>p**3
        assert negative(t*q,p) and 2*r*r-1==p*t
        x,P,Q,*_=graph([q,p,t])
        assert x==(0,1,1) and P==p*t and Q==q and P+Q==4*r*s
        print('empty',p,r,s,t,q)


if __name__=='__main__':main()
