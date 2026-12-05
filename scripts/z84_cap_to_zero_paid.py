"""Finite arithmetic test of the planted, positive even-shift correction.
q is a negative digit; the two required signs are checked directly. No claim
that it is the *least* negative digit on this synthetic sample.
"""
from fractions import Fraction as F
from itertools import product
from math import gcd,isqrt,prod
from z84_cap_to_zero_chords import factors


def prime(n):return n>1 and factors(n)==[(n,1)]
def chi(a,l):return pow(a,(l-1)//2,l)==l-1

def packets():
    seen=set()
    for q in (37,41,43,47,53,59,61,67,71,73,79,83,89,97):
        for s in range(3,q,2):
            if s*q%8!=3 or not prime(s):continue
            donors=[b for b in range(7,70,2) if prime(b) and chi(b,q) and chi(b,s)]
            if len(donors)<2:continue
            b1,b2=donors[:2];m=q*s
            for u in range(1,201,2):
                K=15*b1*b2*u;p=4*K-m
                if p<=max(q,s,70) or not prime(p) or gcd(u,b1*q*s)>1 or not chi(p,q) or chi(p,s):continue
                if q%4 in seen:continue
                seen.add(q%4);B=K//b1 if q%4==1 else K
                fac=[(t,v) for t,v in factors(K) if q%4!=1 or t!=b1];H={1:()}
                for t,_ in fac:
                    j=0;z=1;axis={}
                    while z not in axis:
                        axis[z]=j;j+=1;z=z*t*t%m
                    new={}
                    for v,word in H.items():
                        for z,j in axis.items():
                            w=word+(j,);a=v*z%m
                            if a not in new or max(w)<max(new[a]):new[a]=w
                    H=new
                js=H[-pow(B,-1,m)%m];w=B*prod(t**(2*j) for (t,_),j in zip(fac,js));assert (w+1)%m==0
                y=p*K*((w+1)//m);Z=F(y,w);r=isqrt(Z.denominator)
                assert F(4,p)==F(1,K)+F(1,y)+1/Z and r==prod(t**j for (t,_),j in zip(fac,js)) and r*r==Z.denominator
                L=1;ball={prod(pow(t,2*j,m) for (t,_),j in zip(fac,ex))%m for ex in product(range(-L,L+1),repeat=len(fac))}
                reached={1};diam=0
                while len(reached)<len(H):
                    new={v*d%m for v in reached for d in ball};assert len(new)>len(reached);reached=new;diam+=1
                assert diam*len(ball)<=3*len(H) and max(js)<=2*L*diam
                if q==37:assert diam>1
                print('q,s,p,K',q,s,p,K,'subgroup, ball, diameter, cap',len(H),len(ball),diam,max(js));break
    assert seen=={1,3}

def two_lifts():
    # Use small bases covering all squares by DP instead of prescribed powers.
    # Reverse-construct finite local examples; do not model simultaneous prime supply.
    from math import lcm
    from sympy import isprime
    for q,Sfac in [(173,(23,47,167)),(179,(23,47)),(239,(23,3)),(193,(23,47,3))]:
        b=5;S=prod(Sfac);Sbad=S//23*103
        assert S%5==Sbad%5 and S%25!=Sbad%25 and (q*S)%8==3
        H={1:1};basis=[]
        for v in (11,13,17,19,29,31,37,41,53,59,61,67,71):
            add={d*v*v%q:n*v for d,n in H.items()};H.update(add);basis.append(v)
            if len(H)==(q-1)//2:break
        assert len(H)==(q-1)//2
        for a in range(1,100000,2):
            K=b*prod(basis)*a;p=4*K-q*S
            if p<=2*q or a%b==0 or (p+q*Sbad)%25 or not chi(p,q) or any(t>=q or p%t==0 or chi(p,t) for t in Sfac):continue
            if p>=2**64 or not isprime(p):continue  # deterministic primality range
            # Factor the known constituents, not the potentially large K by trial division.
            f=dict(factors(a));
            for v in [b]+basis:f[v]=f.get(v,0)+1
            G=prod(v for v,j in f.items() if v!=b and j%2);cor=H[-pow(G,-1,q)%q];h=lcm(*[(t-1)//2 for t in Sfac]);w=G*cor**2
            assert not chi(p,b) and h%2 and pow(w,h,q*S)==q*S-1
            assert all(e<=3*h and (e<=j or (e-j)%2==0) for v,j in f.items() for e in [h*(int(G%v==0)+2*int(cor%v==0))])
            print('squarefree window factors, actual p, sign prime, basis size, odd power',Sfac,p,q,len(basis),h);break
        else:raise AssertionError(q)


if __name__=='__main__':
    print('# z84_cap_to_zero_paid.py; full residue and denominator identity, not an asymptotic test')
    packets();two_lifts()
