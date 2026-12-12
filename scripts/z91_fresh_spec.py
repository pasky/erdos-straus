# z91 FRESH (EVIDENCE only, one engine): numerator spectrum G(p) = {(N; x<=y<=z): N/p = 1/x+1/y+1/z}, all N (N<=3p). Counts by N mod 4, primitivity.
import sys, json, os
from math import gcd
def factor(n):
    f={};d=2
    while d*d<=n:
        while n%d==0: f[d]=f.get(d,0)+1; n//=d
        d+=1
    if n>1: f[n]=f.get(n,0)+1
    return f
def divisors_sq(b):
    ds=[1]
    for q,e in factor(b).items():
        ds=[d*q**i for d in ds for i in range(2*e+1)]
    return ds
def G(p):
    out=[]
    for N in range(1,3*p+1):
        for x in range(p//N+1, 3*p//N+1):
            a=N*x-p; b=p*x
            if a<=0: continue
            g=gcd(a,b); a//=g; b//=g
            # a/b = 1/y+1/z, x<=y<=z : (a y - b)(a z - b) = b^2
            for e in divisors_sq(b):
                if e*e>b*b: continue
                if (b+e)%a or (b+b*b//e)%a: continue
                y=(b+e)//a; z=(b+b*b//e)//a
                if y<x: continue
                out.append((N,x,y,z))
    return out
if __name__=="__main__":
    P=int(sys.argv[1]) if len(sys.argv)>1 else 420; assert P<=1000, 'bounded replay'; res={}
    from z91_fresh_check import primes
    for p in primes(P):
        if p%4!=1 or p<13: continue
        S=G(p)
        A=[0]*4; Ap=[0]*4
        for (N,x,y,z) in S:
            A[N%4]+=1
            if gcd(gcd(x,y),z)==1: Ap[N%4]+=1
        spec=sorted(set(N for (N,_,_,_) in S))
        res[p]=dict(A=A,Ap=Ap,nspec=len(spec),spec4=[N for N in spec if N%4==0][:5],miss=[N for N in range(1,41) if N not in spec])
        print(p,A,Ap,len(spec),res[p]['miss'][:12])
    json.dump(res,open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','data','z91','fresh','spec_%d.json'%P),'w'))
