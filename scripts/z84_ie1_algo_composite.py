"""Repeated-prime numerical check on the whole-value symbol for Phi_24 (same proof as Phi_840)."""
from math import gcd
from sympy import jacobi_symbol

def P(t): return t**8-t**4+1

if __name__=='__main__':
    p=97
    roots=[z for z in range(p*p) if P(z)%(p*p)==0]
    assert len(roots)==8
    cnt=0; mx=0
    for c in range(-10,11):
        # N(beta^deg H H^rev(beta)) for H(T)=T+c has absolute value P(-c).
        M=840*P(-c)
        if gcd(M,p)!=1: continue
        for z in roots:
            base=M*((z*pow(M,-1,p*p))%(p*p))
            for k in range(3):
                t=base+k*M*p*p; n=P(t)
                assert n>p*p and n%(p*p)==0 and n%840==1
                assert gcd(n,t+c)==1 and jacobi_symbol(t+c,n)==1
                cnt+=1; mx=max(mx,n.bit_length())
    print('Phi24(T) known composite with 97^2 dividing; expected symbol for T+c: +1')
    print('tests',cnt,'max norm bits',mx,'all passed')
