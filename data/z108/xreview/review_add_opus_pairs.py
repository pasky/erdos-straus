# Independent check of Theorem B(i): for prime p = 1 mod 24, no prime summand x of any
# two-prime representation p+1 = x + z is an ES denominator at p.
# Criterion (different from author's): d/N = 1/y+1/z  iff  exist coprime y',z' with y'z' | N
# and d | (N/(y'z'))*(y'+z').
import sys
from math import gcd
LIM = int(sys.argv[1])
sieve = bytearray([1])*(LIM+2); sieve[0]=sieve[1]=0
for i in range(2,int((LIM+2)**.5)+1):
    if sieve[i]: sieve[i*i::i]=bytearray(len(sieve[i*i::i]))
def divs(N, fac):
    ds=[1]
    for q,e in fac:
        ds=[a*q**k for a in ds for k in range(e+1)]
    return ds
def two_unit(d, N, fac):
    ds = divs(N, fac)
    for a in ds:
        for b in ds:
            if a<=b and gcd(a,b)==1 and N%(a*b)==0 and ((N//(a*b))*(a+b))%d==0:
                return True
    return False
np_=0; npairs=0; hits=[]
for p in range(25, LIM, 24):
    if not sieve[p]: continue
    np_+=1
    for x in range(p//4+1, p):
        z=p+1-x
        if z<2 or not sieve[x] or not sieve[z]: continue
        if 4*x<=p: continue
        npairs+=1
        d=4*x-p; N=p*x
        if two_unit(d, N, [(p,1),(x,1)]): hits.append((p,x))
print("primes",np_,"pairs(x>p/4)",npairs,"hits",hits[:10])
# control: same test finds denominators when they exist (sanity): count primes x<p that ARE denominators for p=1 mod 24
ctl=0
for p in range(25, 3000, 24):
    if not sieve[p]: continue
    for x in range(p//4+1,p):
        if sieve[x] and two_unit(4*x-p,p*x,[(p,1),(x,1)]): ctl+=1
print("control: prime denominators x<p (any x) for p<3000:",ctl)
