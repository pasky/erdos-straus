# z113 XREVB independent replay (see data/z112/xreview/*_OPUS.md)
from math import gcd
from fractions import Fraction as Fr
def primes(n):
    s=[1]*(n+1); s[0]=s[1]=0
    for i in range(2,int(n**.5)+1):
        if s[i]: s[i*i::i]=[0]*len(s[i*i::i])
    return [i for i in range(n+1) if s[i]]
def divisors(n):
    out=[];i=1
    while i*i<=n:
        if n%i==0: out+=[i,n//i] if i*i!=n else [i]
        i+=1
    return out
cnt=fail=0
for p in primes(400):
    if p%4!=1: continue
    for x in range(p//4+1, 3*p):
        k=4*x-p
        if k<=0: continue
        X2=x*x
        ds=divisors(X2)
        for u in ds:
            for v in ds:
                if u*v> X2 or X2%(u*v) or gcd(u,v)!=1 or (u+v)%k: continue
                g=gcd(u*v,x); rho=u*v//g
                if x%rho: print("rho not divide x",p,x,u,v); continue
                H=x//rho
                if 4*H<=p: continue
                q=u//gcd(u,x); r=v//gcd(v,x);
                ok = u%(q*q)==0 and v%(r*r)==0
                a=u//(q*q) if ok else None; c=v//(r*r) if ok else None
                cnt+=1
                if not ok or H%(a*c): fail+=1; print("int fail",p,x,u,v); continue
                J=H//(a*c); F=(u+v)//k
                if Fr(4,p)!=Fr(1,H)+Fr(1,p*J*F*a)+Fr(1,p*J*F*c): fail+=1; print("sol fail",p,x,u,v,H,a,c,J,F)
print("checked",cnt,"fail",fail)
