# z91 FRESH: brute-force check of the corrected reformulations in notes/z91/FRESH.md §1 (primes 5<=p<P, p≡1 mod 4).
import sys
from math import gcd
P = int(sys.argv[1]) if len(sys.argv) > 1 else 1500
def primes(n):
    s = bytearray([1])*n; s[0]=s[1]=0
    for i in range(2,int(n**.5)+1):
        if s[i]: s[i*i::i]=bytearray(len(s[i*i::i]))
    return [i for i in range(n) if s[i]]
def typeII_direct(p):
    # 4/p = 1/x + 1/(p y) + 1/(p z), p∤x : (4x-p) y z = x (y+z)  -> count ordered (x,y<=z)
    S=set()
    for x in range(p//4+1, p+1):
        k=4*x-p
        if k<=0 or x%p==0: continue
        # k/x = 1/y+1/z, y<=z : (k y - x)(k z - x) = x^2
        X2=x*x
        for e in range(1,x+1):
            if X2%e: continue
            if (x+e)%k==0 and (x+X2//e)%k==0: S.add((x,(x+e)//k,(x+X2//e)//k))
    return S
def typeII_m(p):
    # exists m, d | 4pm+1, d≡3 (4), m | ((d+1)/4)^2 ; m <= ? : d<=e => d^2<=4pm+1, m|u^2 with u=(d+1)/4 ... enumerate u,m
    S=set()
    for u in range(1, p+2):
        d=4*u-1
        # m | u^2, d | 4pm+1, e=(4pm+1)/d ≡3 mod 4
        uu=u*u
        for m in range(1, uu+1):
            if uu%m: continue
            N=4*p*m+1
            if N%d==0 and (N//d)%4==3:
                v=(N//d+1)//4
                S.add((m,u,v))
    return S
def R2(p):
    hit=False
    for d in range(2, 2*p+3):
        if gcd(d,p)!=1: continue
        r=(-p)%d; k=(-pow(p,-1,d))%d
        if r==0 or k==0: continue
        if r*k==d+1 and k%4==0: hit=True
    if any(d%4==3 for d in range(3,p+2) if (p+1)%d==0): hit=True
    return hit
def star(p):
    return any((p+u+B)%(4*u*B)==0 for u in range(1,p+1) for B in range(1,(p+u)//(4*u)+2))
bad=0
for p in primes(P):
    if p%4!=1 or p<5: continue
    A=len(typeII_direct(p))>0
    if p<400:
        B=len(typeII_m(p))>0
        if A!=B: print("TypeII mismatch",p,A,B); bad+=1
    if R2(p)!=star(p): print("R2 mismatch",p); bad+=1
print("checked p<",P,"mismatches",bad)
# count comparison (bijection (x,y,z) <-> (m,u=y,v=z))
for p in [q for q in primes(400) if q%4==1 and q>5]:
    a=sorted((y,z) for (x,y,z) in typeII_direct(p))
    b=sorted((u,v) for (m,u,v) in typeII_m(p) if u<=v)
    if a!=b: print("count mismatch",p,len(a),len(b))
print("bijection check done")
