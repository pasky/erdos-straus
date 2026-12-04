"""Exhaustive at each reduced residual numerator up to the first hit or limit.
No reliance on prime-vector labels for hits: reconstruct exact reciprocal triples.
Relies on sympy.factorint to exhaust divisors for composite inputs and box words.
"""
from fractions import Fraction as F
from math import gcd,isqrt,prod
from pathlib import Path
from functools import lru_cache
from sympy import factorint

@lru_cache(None)
def fac(k):
    out={int(s):int(i) for s,i in factorint(k).items()};assert prod(s**i for s,i in out.items())==k
    return out


def first(n,M,E,limit):
    # g divides n² because M*n*x - n*(M*x-n) = n². At these
    # inputs (n,M)=1, so g | n² and integral x also imply g | nx.
    assert gcd(n,M)==1
    ds=[1]
    for s,i in fac(n).items():ds=[d*s**j for d in ds for j in range(2*i+1)]
    for a in range(1,limit+1):
        for g in sorted(ds):
            if (n+a*g)%M:continue
            x=(n+a*g)//M;B,rem=divmod(n*x,g);assert not rem
            if gcd(B,a)>1:continue
            u=B; f={}
            for s in fac(n):
                b=0
                while u%s==0:u//=s;b+=1
                if b:f[s]=b
            f.update(fac(u));res={1%a:1}
            for s,b in f.items():
                js=[*range(-b,b+1)]+([b+2*i for i in range(1,E+1)] if 2*n%s else [])
                # Store splitting integer via its positive s-adic digits b+j.
                res={v*pow(s,j,a)%a:t*s**(b+j) for v,t in res.items() for j in js}
            T=res.get((-1)%a)
            if T is None:continue
            y=(B+T)//a;z=F(B*y,T);r=isqrt(z.denominator)
            assert z.denominator==r*r and gcd(r,2*n)==1 and max(fac(r).values(),default=0)<=E
            assert all(x%s==y%s==0 for s in fac(r)) and min(x,y,z)>0 and F(M,n)==F(1,x)+F(1,y)+1/z
            return a,g,r
    return None


def main():
    star=[int(s) for s in Path('data/z58/screens/star_prime_zeros.txt').read_text().splitlines() if s and not s.startswith('#')]
    for key,M,ns in [('F1',4,[9,25,49,81,121,169]),('F2',8,[11,17,131,241,1590284203561,6955940568721]),('F3',4,[105,1465,3865,4545,10305,12145,39361,67425]),('F4',4,star+[17401609,2521,3361,21841,76441,113035442521,183783601,2238327841,4367159449,3153419441929,3189177846574333650961])]:
        for n in ns:print(key,n,'M',M,'first (a,g,r) at E=0,1; limit 511:',first(n,M,0,511),first(n,M,1,511),flush=True)

if __name__=='__main__':main()
