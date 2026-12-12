"""Finite arithmetic controls for §§19–20. Not a rank or ES decision engine."""
from math import gcd,isqrt
from sympy import divisors, isprime, sqrt_mod


def hit(k, n):
    v = {int(d)%k for d in divisors(n)}
    return any(-a%k in v for a in v)


def check(p,q,r,s,a,b,split):
    assert isprime(p) and isprime(q) and p%8==1 and q%8==7
    assert pow(q,(p-1)//2,p)==p-1
    eps=pow(1+int(sqrt_mod(2,p)), (p-1)//2, p)
    assert (eps==p-1)==split
    P,Q=(p,q) if split else (1,p*q)
    assert r*r+2*r*s-s*s==P*a*a and -r*r+2*r*s+s*s==Q*b*b
    assert gcd(r,s)==1 and r%2==1 and s%2==0
    assert (r+s)%q!=0
    K=(P+Q)//4
    assert gcd(K,r*s)==gcd(r*s,abs(a*a-b*b)//4)
    return K, gcd(K,r*s), hit(q,gcd(K,r*s)),hit(q,K)


for row in [(113,47,25,56,17,1,False),(313,7,85,44,113,1,False),
            (193,3607,71,46,7,1,True),(1009,463,23,16,1,1,True),
            (125329,71,275,114,1,1,True)]:
    print(row, check(*row))

c=[0]*4
for r in range(1,501,2):
    for s in range(2,501,2):
        if gcd(r,s)!=1: continue
        p=r*r-s*s+2*r*s
        q=4*r*s-p
        if p<2 or q<2 or p%8!=1 or q%8!=7 or not(isprime(p) and isprime(q)):
            continue
        if pow(q,(p-1)//2,p)!=p-1: continue
        good=check(p,q,r,s,1,1,True)[-1]
        hard=p%840 in [1,121,169,289,361,529]
        c[0]+=1
        c[1]+=good
        c[2]+=hard
        c[3]+=good and hard
print('all, success, hard, hard success',c)

for p in (3153419441929,6955940568721):
    T=(p+3)//4
    if hit(3,T):continue
    for l in (2,5,11,17,23):
        for t in divisors(T):
            s=l*t
            k=(p+4*s)//3
            C=(k+1)//4
            assert k*3==p+4*s and C%t==0 and C%l!=0 and s//gcd(C*C,s)==l
    print('Hall',p,len(divisors(T)))
