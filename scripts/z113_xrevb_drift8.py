# z113 XREVB independent replay (see data/z112/xreview/*_OPUS.md)
from math import isqrt, gcd
from itertools import product
def isprime(n):
    if n<2: return False
    for q in (2,3,5,7,11,13,17,19,23,29,31,37):
        if n%q==0: return n==q
    d=n-1;s=0
    while d%2==0: d//=2;s+=1
    for a in (2,3,5,7,11,13,17,19,23,29,31,37):
        x=pow(a,d,n)
        if x in(1,n-1): continue
        for _ in range(s-1):
            x=x*x%n
            if x==n-1: break
        else: return False
    return True
def factor(n):
    f={};d=2
    while d*d<=n and d<10**4:
        while n%d==0: f[d]=f.get(d,0)+1; n//=d
        d+=1
    stack=[n] if n>1 else []
    while stack:
        m=stack.pop()
        if isprime(m): f[m]=f.get(m,0)+1; continue
        r=rho(m); stack+=[r,m//r]
    return f
import random
def rho(n):
    if n%2==0: return 2
    while True:
        c=random.randrange(1,n); x=y=random.randrange(2,n); d=1
        while d==1:
            x=(x*x+c)%n; y=(y*y+c)%n; y=(y*y+c)%n; d=gcd(abs(x-y),n)
        if d!=n: return d
p=31398620306089
assert isprime(p) and p%840==169 and p%8==1
chi=lambda q: pow(q%p,(p-1)//2,p)
Q=next(q for q in range(2,1000) if chi(q)==p-1); print("Q",Q)
t=49
for N in (p+t, p*t+1):
    f=factor(N); print(N,f,[ (q, chi(q)==p-1, q%196, q%49) for q in f])
# compute local charges at t=49 for all negative divisors
def negdivs(N):
    f=factor(N); ps=list(f)
    out=[]
    for es in product(*[range(f[q]+1) for q in ps]):
        d=1
        for q,e in zip(ps,es): d*=q**e
        if d>1 and chi(d)==p-1: out.append(d)
    return out
def charges(t,q):
    c1=(-q)%t; c2=(-pow(q,-1,t))%t if gcd(q,t)==1 else None
    c3=t//gcd(t,q+1)
    return c1,c2,c3
mins=[]
for N in (p+t,p*t+1):
    for q in negdivs(N):
        c=charges(t,q); mins.append(min(x for x in c if x is not None));
print("min charge at t=49:",min(mins), sorted(set(mins)))
# global minimum B over all t<p? only can scan small t: check charges for t<49 too
best=None
for tt in range(1,200):
    for N in (p+tt,p*tt+1):
        for q in negdivs(N):
            c=[x for x in charges(tt,q) if x is not None]
            # note charge [x]_t least positive residue: 0 -> t?
            m=min(x if x>0 else tt for x in c)
            if best is None or m<best[0]: best=(m,tt,N==p+tt,q)
print("min over t<200",best)
