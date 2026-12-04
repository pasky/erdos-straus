"""Finite cap-0 realization with first forced windows 31 (miss) and 127 (hit).
CRT makes both odd cofactors rough at small primes; prove selected primes by Lucas.
"""
from math import gcd,prod
from sympy import primerange,isprime,primitive_root
from sympy.external.ntheory import jacobi
from sympy.ntheory.modular import crt
from z83_jug_dyadic import prime


def main():
    g=int(primitive_root(127));H={pow(g,j,127) for j in range(0,126,6)}
    ss=list(primerange(129,10000));l=next(r for r in ss if r%127 in H and pow(r,7,127)!=1)
    u=next(r for r in ss if r%127==g);v=next(r for r in ss if r*g%127==1)
    F=l*u*v;mods=[256];values=[1]
    for r in primerange(3,128):
        mods.append(r);values.append(3 if r==31 else (g*F)%r if r==127 else 1)
    for r in (l,u,v):mods.append(r*r);values.append((r-127)%(r*r))
    a,W=map(int,crt(mods,values));assert gcd(a,W)==1
    for t in range(200000):
        p=a+t*W;R1=(p+31)//32;R2=(p+127)//(128*F)
        if isprime(R1) and isprime(R2) and isprime(p):break
    else:raise AssertionError('no prime candidates')
    for n in (R1,R2,p):assert prime(n)
    ks=[k for k in range(3,128,4) if jacobi(p,k)<0];assert ks==[31,127]
    print('p',p,'t',t,'forced through 127',ks,'l,u,v',l,u,v,'R31,R127',R1,R2)
    for k,R in zip(ks,(R1,R2)):
        x=(p+k)//4
        axes=[(p,1),(2,3),(R,1)] if k==31 else [(p,1),(2,5),(l,1),(u,1),(v,1),(R,1)]
        assert prod(a**v0 for a,v0 in axes)==p*x
        S={1:(0,1,1)}
        for a,b in axes:
            T={}
            for i in range(-b,b+1):
                j=int(jacobi(a,k)<0 and a!=p and i!=0)
                for z,(s,A,B) in S.items():
                    y=z*pow(a,i,k)%k
                    if y not in T or s+j<T[y][0]:T[y]=s+j,A*a**max(i,0),B*a**max(-i,0)
            S=T
        print('k',k,'full box size',len(S),'minimum marked support, A,B:',S.get(k-1))
        if k==31:assert k-1 not in S
        else:
            s,A,B=S[k-1];assert s==2 and (p*x)%(A*B)==(A+B)%k==0
    assert p%840==1


if __name__=='__main__':main()
