"""Pointwise word tests. Large factors checked by the z83 recursive Lucas verifier.
Run from repo root; use --small for a consecutive-prime cross-check.
"""
from collections import Counter
from pathlib import Path
from sys import argv
from math import prod
from sympy import primerange, jacobi_symbol
from z83_jug_dyadic import factors, prime, divisors


def negative(m, r, t):
    return any(x % 4 == 0 for x in (m,r,t,m*r-1,m*t-1))


def check_es(n,m,r,t):
    a=m*r-1;b=m*t-1
    if m%4==0:
        c=m//4;x,y,z=c*r*t,c*r*n,c*t*n
    elif r%4==0 or t%4==0:
        if r%4:w=t//4;f=a
        else:w=r//4;f=b
        x,y,z=w*f,m*n*w,m*n*w*f
    else:
        if b%4:r,t=t,r;a,b=b,a
        assert b%4==0
        w=b//4;x,y,z=a*w*n,r*w,r*a*w
    assert min(x,y,z)>0 and 4*x*y*z==n*(x*y+y*z+z*x)


def at_outer(n,r):
    hits=[]
    for a in divisors(n+r):
        if a % r != r-1: continue
        m=(a+1)//r; t=(n+r)//a
        if min(m,t)<2: continue
        sg=negative(m,r,t)
        assert sg==(jacobi_symbol(a,n)==-1) and m*r*t==n+r+t
        if sg:
            check_es(n,m,r,t)
            hits.append((m,r,t))
    return sorted(hits)


def classify11(n):
    assert n%24==1 and n>132 and pow(n,5,11)==10
    p=n%11
    if p not in (2,6): return 'fixed'
    h=4 if p==2 else 3
    ls=sorted(b%11 for b,e in factors((n+11)//12).items() for _ in range(e) if b%11!=1)
    u=(-h*h)%11; v=(-h**3)%11
    for i,pat in enumerate(([v],[h,u],[u,v,v]),1):
        if ls==sorted(pat): return 'miss'+str(i)
    return 'hit'


def miss_middle11(n):
    J=(11*n+1)//12
    h=3; u=(-h**2)%11; v=pow(u,-1,11)
    ls=sorted(b%11 for b,e in factors(J).items() for _ in range(e) if b%11!=1)
    return (all(pow(l,5,11)==1 for l in ls) or ls in
            [sorted(pat) for pat in ([u,v],[u,u,v,v],[u,u,h],[v,v,4])])


def middle11(n):
    for a in divisors(11*n+1):
        b=(11*n+1)//a
        if min(a,b)<21 or a%11!=10:continue
        r=(a+1)//11;t=(b+1)//11
        assert 11*r*t-r-t==n
        if negative(11,r,t):return (11,r,t)


def small(bound):
    from z84_word_sign_cores import cores
    missing=set(cores(23,[1,2,3,4,6,8,12],7))
    cc=Counter(); c23=Counter(); first={}
    for n in primerange(133,bound+1):
        if n%24!=1:continue
        assert miss_middle11(n)==(middle11(n) is None), n
        if n>576 and pow(n,11,23)==22:
            core=tuple(sorted(l%23 for l,e in factors((n+23)//24).items() if l%23!=1 for _ in range(e)))
            raw=(n%23,core) not in missing; actual=bool(at_outer(n,23))
            assert raw or not actual
            if raw and not actual:assert (n+23)%22==0 and at_outer(n,11)
            c23[raw,actual]+=1
        if pow(n,5,11)!=10:continue
        k=classify11(n); w=at_outer(n,11)
        assert bool(w)==(not k.startswith('miss')), (n,k,w)
        cc[k]+=1; first.setdefault(k,(n,factors((n+11)//12)))
    print('outer11',bound,sorted(cc.items()),sorted(first.items()))
    print('outer23 (raw,interior) counts',sorted(c23.items()))


def first_middle(n):
    for m in range(2,81):
        for a in sorted(divisors(m*n+1)):
            b=(m*n+1)//a
            if a>b:break
            if a%m!=m-1 or a<2*m-1:continue
            r=(a+1)//m; t=(b+1)//m
            assert m*r*t==n+r+t
            if negative(m,r,t):
                assert jacobi_symbol(a,n)==-1
                check_es(n,m,r,t)
                return (m,r,t)


def panel():
    star=[int(s) for s in Path('data/z58/screens/star_prime_zeros.txt').read_text().splitlines() if s and s[0].isdigit()]
    hard=[2521,3361,21841,76441,113035442521,183783601,2238327841,4367159449,3153419441929,3189177846574333650961]
    f1=[25,49,121,169,289,361,529,841,2521**2]
    f2=[11,17,131,241,1590284203561,6955940568721]; f3=[105,1465,3865,4545,10305,12145,39361,67425,17401609]
    print('n class11 actual_outer11 first_middle_to_80 (m,r,t); - inapplicable')
    for n in f1+f2+f3+star+hard:
        k='-'; w='-'; m='-'
        if n%4==1:
            w=next(iter(at_outer(n,11)),None)
            if n>132 and n%24==1 and pow(n,5,11)==10:
                k=classify11(n); assert bool(w)==(not k.startswith('miss'))
            if n%24==1:assert miss_middle11(n)==(middle11(n) is None)
            m=first_middle(n)
            if n in f1:assert not w and not m
            if n in star:assert m and m[0]%4!=0
        print(n,k,w,m)
        if n in star+hard+f2[-2:] and n%24==1:
            q=next(l for l in primerange(2,n) if pow(l,(n-1)//2,n)==n-1)
            r=q if q%4==3 else 4*q
            A=[l for l in primerange(3,q) if (n+r)%l==0]
            # Enumerate ALL squarefree subproducts for this panel only.
            assert len(A)<=16
            for i in range(1<<len(A)):
                d=prod(l for j,l in enumerate(A) if i>>j&1)
                t=4*d if r==q else d
                if (n+r)%t or (n+t)%r:continue
                D=(n+r)//t; m0=(D+1)//r
                if min(t,m0)<2:continue
                assert m0*r*t==n+r+t and negative(m0,r,t)
                check_es(n,m0,r,t)
            print(' reservoir',q,r,A)
    for n in f2[:4]:
        # For an ordered solution x<=y<=z, n/8<x<=3n/8.
        for x in range(n//8+1,3*n//8+1):
            a=8*x-n; b=n*x
            for y in range(max(x,b//a+1),2*b//a+1):
                assert (b*y)%(a*y-b)!=0
    assert all(prime(n) for n in star+hard+f2)

if __name__=='__main__':
    if len(argv)==3 and argv[1]=='--small':small(int(argv[2]))
    else:panel()
