"""Finite dyadic chain checks for OVERLAP §§10–11, not the asymptotic cutoffs."""
from math import gcd
from z86_wild import jac, screen
from z88_overlap_rank import prove_prime, row


def chains(p,cap=200000):
    found=[]
    for B in range(3,cap+1,4):
        if B**3>=p:
            break
        if jac(B,p)!=-1:
            continue
        X=(p+B)//4
        alpha=-pow(p,-1,B)%B
        if X%alpha==0:
            continue
        u=alpha
        Vs=[]
        for j in range(X.bit_length()):
            L=1<<j
            if X%L or u<=0:
                break
            d=X//L
            b,r=divmod(4*u*d+1,B)
            assert not r
            xx,Y=row(p,B,b,u,d)
            V=L*b-u
            assert xx==X and Y==V*d and V>0 and jac(V,p)==jac(d,p)==-1
            if any(gcd(V,z)>1 for z in Vs):
                break
            if Vs:
                assert V==2*Vs[-1]-p and V<Vs[-1]
            Vs.append(V)
            if X*X%(u*d)==0:
                assert j>=1 and L*X%u==0
                row(p,B,b,1,u*d)
                found.append((j,B,alpha,u,X,b))
                break
            u=2*u-B
    return found


if __name__=='__main__':
    for p in (1299601,229849,471241,8089,11119687681,322030801,3153419441929,
              927017569,746711268909775849):
        prove_prime(p)
        paths=chains(p)
        print(p,len(paths),max(paths,default=None))
    for panel in ['star_prime_zeros','gstar_zeros','r8_zeros_1e10']:
        inputs=[p for p in screen(panel) if p%8==1]
        print(panel,len(inputs),sum(bool(chains(p)) for p in inputs))
