"""Local node screen, with exhaustive signed anchors on small inputs only."""
from fractions import Fraction as F
from itertools import combinations,permutations
from math import gcd,isqrt,prod
from pathlib import Path
from functools import lru_cache


@lru_cache(None)
def factors(n):
    out=[]; s=2
    while s*s<=n:
        if n%s==0:
            j=0
            while n%s==0: n//=s;j+=1
            out.append((s,j))
        s=3 if s==2 else s+2
    if n>1:out.append((n,1))
    return out


def chart(n,M):
    """x=nA, modulus f=MA-1. Odd squarefree root only. No prime test on n."""
    for A in range(1,501):
        f=M*A-1
        if gcd(n,f*A)!=1:continue
        ds=[1]
        for s,b in factors(A):ds=[d*s**i for d in ds for i in [*range(2*b+1)]+([2*b+2] if s%2 else [])]
        for d in ds:
            for T in (d,n*n*d):
                g=n*A
                if (g+T)%f:continue
                y=(g+T)//f; z=F(g*y,T); r=isqrt(z.denominator)
                if r==1:continue
                assert r*r==z.denominator and y%r==g%r==0 and gcd(r,2*n)==1
                assert all(i==1 for _,i in factors(r)) and F(M,n)==F(1,g)+F(1,y)+1/z
                yield (g,y,z),r


def residual(P,S,h):
    V=[a-b for a,b in zip(P,S)]
    if 0 in V:return None
    t=sum((h-b)/v for b,v in zip(S,V))-1
    R=tuple(b+t*v for b,v in zip(S,V))
    if 0 in R:return None
    assert sum(1/x for x in R)==1/h
    return R


def signed(n,M):
    """Enumerate all signed integral points sorted numerically. Minimum abs first."""
    out=set()
    for a0 in range(1,3*n//M+1):
        for x in (a0,-a0):
            rem=F(M,n)-F(1,x); a=rem.numerator;b=rem.denominator
            if not a:raise ValueError('infinite slice')
            ds=[1]
            for s,i in factors(b):ds=[d*s**j for d in ds for j in range(2*i+1)]
            for d0 in ds:
                for d in (d0,-d0):
                    if (d+b)%a:continue
                    j=b*b//d
                    if (j+b)%a:continue
                    y=(b+d)//a; z=(b+j)//a
                    if not y or not z:continue
                    assert F(1,x)+F(1,y)+F(1,z)==F(M,n)
                    out.add(tuple(sorted((x,y,z))))
    return sorted(out)


def panel():
    star=[int(s) for s in Path('data/z58/screens/star_prime_zeros.txt').read_text().splitlines() if s and not s.startswith('#')]
    for key,M,ns in [('F1',4,[9,25,49,81,121,169]),('F2',8,[11,17,131,241,1590284203561,6955940568721]),('F3',4,[105,1465,3865,4545,10305,12145,39361,67425]),('F4',4,star+[17401609,2521,3361,21841,76441,113035442521,183783601,2238327841,4367159449,3153419441929,3189177846574333650961])]:
        for n in ns:
            seeds=list(chart(n,M)); h=F(n,M); counts=[0,0,0]; exc=0
            anchors={t for P in [(2*h,(n+1)*F(2,M),n*(n+1)*F(2,M)),((n-1)*F(2,M),(n+1)*F(2,M),-n*(n*n-1)*F(1,M))] for t in permutations(P)}
            assert all(sum(1/x for x in t)==1/h for t in anchors)
            for P,r in seeds:
                for S in anchors:
                    R=residual(tuple(map(F,P)),S,h)
                    if not R:continue
                    counts[0]+=1
                    for s,_ in factors(r):
                        assert all(a.denominator%s for a in S)
                        if S[0].numerator%s or S[1].numerator%s:
                            # projective specialization to [0:0:1:0]
                            d=prod(a.denominator for a in R); v=[a.numerator*(d//a.denominator) for a in R]+[d]; g=gcd(*v); v=[a//g%s for a in v]
                            assert v[0]==v[1]==v[3]==0 and v[2]; counts[1]+=1; break
                    else:exc+=1
                    counts[2]+=min(R)>0 and all(a.denominator==1 for a in R)
            # One positive residual integral at every debt prime, using the
            # denominator-M signed cancellation line (t,-t,h).
            for (x,y,z),r in seeds:
                t=F(x*y*r);S=(t,-t,h);R=residual((F(x),F(y),z),S,h)
                K=h*x*y/z;u=(t*t+K)/((t-x)*(t+y))
                assert R==(y-(y*y+K)/(t+y),x+(x*x+K)/(t-x),h+u*(z-h))
                assert min(R)>0 and all(gcd(r,v.denominator)==1 for v in R)
            csec=[0,0,0,0]
            W=(2*h,(n+1)*F(2,M),n*(n+1)*F(2,M))
            for (A,_),(C,_) in combinations(seeds,2):
                T=residual(tuple(map(F,A)),tuple(map(F,C)),h)
                if T is None:continue
                assert sum(v<0 for v in T)==1;csec[0]+=1
                for S in permutations(W):
                    R=residual(T,S,h)
                    if R is not None:
                        csec[1]+=1;csec[2]+=min(R)>0;csec[3]+=min(R)>0 and all(v.denominator==1 for v in R)
            print(key,M,n,'seeds',len(seeds),'proper(nonaxis)/node-block/integral+',*counts,'not blocked',exc,'cap pair/then W/positive/integral+',*csec)
            if key=='F1':assert not seeds
            if n in [11,17,131,241,409,577,2521,3361]:
                pts=signed(n,M); lifts=set(s for xyz in pts for x,y,_ in permutations(xyz) for s,_ in factors(gcd(abs(x),abs(y))))
                frozen=[(r,P) for P,r in seeds if any(s not in lifts for s,_ in factors(r))]; print('  all signed unordered',len(pts),'positive',sum(min(t)>0 for t in pts),'all-anchor trapped seeds',len(frozen),'first',frozen[:1])
                if M==8:assert all(min(t)<0 for t in pts)

if __name__=='__main__':panel()
