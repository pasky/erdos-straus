"""Deterministic AP search; records within this sample only. No PRP above 2^64 used."""
from sys import argv
from sympy import factorint,isprime
from sympy.external.ntheory import jacobi

Q=442616254080 # 128*3*5*7*11*13*17*19*23*31
ks=[k for k in range(3,6000,4)];primes={k for k in ks if isprime(k)}


def run(lo,hi):
    fr=ar=0;cnt=0
    for t in range(lo,hi):
        n=Q*t+1
        assert n<2**64
        if not isprime(n):continue
        cnt+=1;index=0;ak=fk=None
        for k in ks:
            chi=jacobi(n,k);forced=k in primes and chi==-1
            even=k%8==7
            if forced:index+=1
            if (ak is not None or not even) and (fk is not None or not forced):continue
            x=(n+k)//4; v=(x&-x).bit_length()-1
            seed={pow(2,j,k)*pow(n,e,k)%k for e in (-1,0,1) for j in range(-v,v+1)}
            good=k-1 in seed
            if not good:
                fs=factorint(x>>v)
                if fk is None and forced:
                    S=seed
                    for l,b in fs.items():
                        powers={pow(l,i,k) for i in range(-b,b+1)}
                        S={s*b0%k for b0 in powers for s in S}
                        if k-1 in S:fk=(index,k);break
                if ak is None and even:
                    for l,b in fs.items():
                        if any((-pow(l,i,k))%k in seed for i in range(-b,b+1)):
                            ak=k;break
            else:
                if forced and fk is None:fk=index,k
                if even and ak is None:ak=k
            if ak is not None and fk is not None:break
        assert ak and fk,(n,ak,fk)
        if fk[0]>fr:fr=fk[0];print('forced-index record',fr,'k',fk[1],'n',n,flush=True)
        if ak>ar:ar=ak;print('sparse record',ar,'n',n,flush=True)
    print('t half-open interval',lo,hi,'nprimes',cnt,'max',fr,ar)


if __name__=='__main__':run(*map(int,argv[1:]))
