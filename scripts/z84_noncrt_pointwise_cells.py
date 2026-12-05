"""Scalar signed vs cellwise unsigned two-hit discrepancy on one finite prime dyad.
No asymptotic inference.  All prime row and CRT intersection counts must agree exactly.
"""
from math import gcd,isqrt
from z84_noncrt_pointwise_checks import crt


def main():
    X=2_000_000
    pp=bytearray(b'\1')*(2*X+1); pp[0:2]=b'\0\0'
    for r in range(2,isqrt(2*X)+1):
        if pp[r]: pp[r*r::r]=b'\0'*((2*X-r*r)//r+1)
    npr=sum(pp[X+1:]); limit=12000
    phi=list(range(limit))
    for r in range(2,limit):
        if phi[r]==r:
            for k in range(r,limit,r):phi[k]-=phi[k]//r
    print('# (2000000,4000000] prime only. chart parity atoms primes Haar1 emp1 Haar2fac emp2fac signed2diff unsigned2diff')
    for chart in 'ODP':
        for i in [0,1]:
            cells=[]; rows={}
            for a in range(3,10):
                for b in range(83,131):
                    if chart=='P':
                        if gcd(a,b)>1 or (a+b)%2==0:continue
                        q,r=8*a*b,-a-b+4*i*a*b
                    else:
                        if (b if chart=='O' else a)%2!=i:continue
                        q,r=4*a*b-1,-(a if chart=='O' else b)
                    cells.append((q,r))
                    start=X+1+(r-X-1)%q
                    for n in range(start,2*X+1,q):
                        if pp[n]:rows[n]=rows.get(n,0)+1
            h1=sum(1/phi[q] for q,r in cells); h2=unsigned=0.; joint=0
            for idx,(q,r) in enumerate(cells):
                for s,t in cells[:idx]:
                    pair=crt([(r,q),(t,s)])
                    if pair is None:continue
                    b,T=pair
                    h=phi[gcd(q,s)]/(phi[q]*phi[s]);start=X+1+(b-X-1)%T
                    z=sum(pp[n] for n in range(start,2*X+1,T))
                    h2+=2*h;joint+=2*z;unsigned+=2*abs(z/npr-h)
            assert joint==sum(z*(z-1) for z in rows.values())
            emp1=sum(rows.values())/npr;emp2=joint/npr
            print(chart,i,len(cells),npr,*[f'{s:.9f}' for s in [h1,emp1,h2,emp2,emp2-h2,unsigned]])


if __name__=='__main__':main()
