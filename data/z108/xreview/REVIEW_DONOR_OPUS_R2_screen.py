# Independent reviewer replay of DONOR §5 (3361), sympy-based enumeration.
from sympy import divisors, factorint
from math import gcd
from fractions import Fraction as Fr
p=3361
rows=set()
for x in range(p//2+1, 3*p//2+1):
    k=2*x-p; N=p*x
    for a in divisors(N*N):
        if a>N: continue
        if (N+a)%k or (N+N*N//a)%k: continue
        y=(N+a)//k; z=(N+N*N//a)//k
        t=tuple(sorted((x,y,z)))
        assert Fr(1,x)+Fr(1,y)+Fr(1,z)==Fr(2,p)
        if sum(v%2 for v in t)==1: rows.add(t)
print('one-odd rows',len(rows))
gens=set()
for (x,y,z) in rows:
    for a,b in [(x,y),(x,z),(y,z),(2*x,p),(2*y,p),(2*z,p)]:
        f=Fr(a,b)
        if f!=1: gens.add(min(f,1/f))
def oddrad_outside(n):  # odd primes other than p
    return [q for q in factorint(n) if q not in (2,p)]
bands={}
for f in gens:
    a,b=f.numerator,f.denominator
    for s in (1,-1):
        for h in divisors(b-s*a):
            if h%4==3 and h%p: bands.setdefault(h,set()).add((a,b,s))
def analyse(noncheap_only):
    out=[]; nb=0
    for h,G in bands.items():
        C=(h+1)//4; pC=p*C
        def cheap(a,b): return not oddrad_outside(a*b//gcd(a*b,pC))
        G=[g for g in G if not (noncheap_only and cheap(g[0],g[1]))]
        if not G: continue
        nb+=1
        if not any(s==-1 for *_,s in G): continue
        sup=set()
        for a,b,s in G: sup|=set(factorint(a*b))
        K=1
        for q,e in factorint(pC).items():
            if q in sup: K*=q**e
        Kd=divisors(K*K)
        cands=[Fr(d,K) for d in Kd if (d+K)%h==0]
        if cands:
            out.append((h,sorted(min(c,1/c) for c in set(cands)),sorted((a,b,s) for a,b,s in G if cheap(a,b))))
    return nb,out
for flag in (True,False):
    nb,out=analyse(flag)
    print('noncheap_only' if flag else 'all', 'bands',nb,'candidate bands',len(out))
    for o in out: print('  ',o)
