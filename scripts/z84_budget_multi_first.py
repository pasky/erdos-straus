"""First sufficient Type-II occurrence test with a paid positive seed (no p-axis).
Use its exact stabilizer, then the product-of-primary thresholds of Thm B.
This need not be the best test on unsaturated boxes or tied letters.
"""
from math import gcd,prod
from pathlib import Path
from sympy.external.ntheory import jacobi
from z83_jug_dyadic import factors


def first(p,cap,require_forced):
    for k in range(3,min(2*p,cap)+1,4):
        if gcd(k,p)>1 or (require_forced and jacobi(p,k)!=-1):continue
        x=(p+k)//4;f=factors(x);n=sum(v for l,v in f.items() if jacobi(l,k)==-1)
        if not n:continue
        B={1}
        for l,v in f.items():
            if jacobi(l,k)==1:B={c*pow(l,e,k)%k for c in B for e in range(-v,v+1)}
        H={h for h in B if all(h*c%k in B for c in B)}
        ker=[u for u in range(1,k) if jacobi(u,k)==1]
        sz=len(ker)//len(H)
        if not sz%2:continue
        threshold=1
        for r,v in factors(sz).items():
            d=1;old=len(H)
            for i in range(1,v+1):
                tot=sum(pow(u,r**i,k) in H for u in ker);ncomp=0;z=tot//old
                while z%r==0:z//=r;ncomp+=1
                assert z==1 and tot==old*r**ncomp
                d+=(r**i-r**(i-1))*ncomp;old=tot
            threshold*=d
        if n>=threshold:
            # Independently recover the actual hit from the original full axes.
            S={1}
            for l,v in f.items():S={c*pow(l,e,k)%k for c in S for e in range(-v,v+1)}
            assert k-1 in S
            return k,n,threshold,len(H)
    return '-'


if __name__=='__main__':
    ps=[int(s) for s in Path('data/z58/screens/star_prime_zeros.txt').read_text().splitlines() if s and s[0].isdigit()]
    ps += [2521,3361,21841,76441,113035442521,183783601,2238327841,4367159449,3153419441929,3189177846574333650961,1590284203561,6955940568721,983880241]
    print('p all; forced only: first k, actual negative count, sufficient primary budget, stabilizer size (cap=1607)')
    for p in ps:print(p,first(p,1607,False),first(p,1607,True),flush=True)
