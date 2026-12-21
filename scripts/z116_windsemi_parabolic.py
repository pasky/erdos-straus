"""WINDSEMI §16. Both parabolic traces, their cusps and three Hardy readings."""
from collections import Counter
from functools import lru_cache
from math import gcd,isqrt

from z114_eisen_theta import syllables
from z116_windsemi_null import HARD,STAR,divs,hardy
from z116_windsemi_labels import cost


@lru_cache(maxsize=16384)
def readings(p,i):
    x=pow(4*i,-1,p)
    return (cost(p,2*i+p)-1)//2,hardy(p,i),x+p*hardy(p,x)


def lifts(p,i,y):
    s=i+y
    m=4*i*y
    for ep in (1,-1):
        n=y+ep*i
        if not n:
            continue
        for D in divs(n):
            for C in divs(n//D):
                if gcd(C,D)!=1:
                    continue
                T=n//(C*D)
                d,f=T*D*D,T*C*C
                if (p*d+s)%m or (p*s+f)%m:
                    continue
                yield ep,T,C,D


def check(p,i,y,ep,T,C,D,word=True):
    s=i+y
    m=4*i*y
    d,f=T*D*D,T*C*C
    assert p*d+s>0 and (p*d+s)%m==0 and (p*s+f)%m==0
    c=(p*d+s)//m
    r=(p*s+f)//m
    a=1-4*c*y
    b=2*p*c+2*r*a
    v=1-4*c*i+4*d*r
    N=a,b,2*d,v
    assert a+v==2*ep and a*v-b*2*d==1
    H,J,F=[x+y for x,y in zip(readings(p,i),readings(p,y))]
    L,rem=divmod(F-p*r-c,p)
    assert rem==0
    if word:
        w=tuple(syllables(N))
        assert (J-H,L-H)==tuple(sum(e for h,e in w if h==t) for t in 'ab')
    if ep==1:
        U=(C+p*D)//(i*y)
        assert U*i*y==C+p*D and T*U%4==0
        assert N==(1-T*D*U*y,-T*(U*y)**2//2,2*T*D*D,1+T*D*U*y)
        assert (H,J,L)==(T*(U%4==2),T*(U%4==0),T//4*(U%2))
        return 'plus:'+str(gcd(U,4))
    X,Y=r*D+c*C,r*D-c*C
    assert min(X,Y)>0 and gcd(X,D)==1 and (X*Y*T*C*D)%2
    assert N==(-1-2*T*D*X,-2*T*X*X,2*T*D*D,-1+2*T*D*X)
    assert (H,J,L)==(1-T,1,1)
    return 'minus'


def panel(p,cap):
    counts=Counter()
    for i in range(1,cap+1):
        if gcd(i,p)!=1:
            continue
        for y in range(i,cap+1):
            if gcd(p*i,y)!=1:
                continue
            W=list(lifts(p,i,y))
            for row in W:
                counts[check(p,i,y,*row)]+=1
            plus=[(T,C,D) for ep,T,C,D in W if ep==1]
            minus=[(T,C,D) for ep,T,C,D in W if ep==-1]
            if plus and minus:
                counts['double']+=1
                assert all(T==1 for T,C,D in plus+minus)
                for _,C,D in plus:
                    for _,a,b in minus:
                        if C==a or D==b:
                            assert (C==a==1 or D==b==1)
                            continue
                        counts['cross']+=1
                        if C<D:
                            D,C=C,D
                            b,a=a,b
                        h=(b*b-D*D)//(4*i*y)
                        assert h>=1 and (h+1)*D*D-h*a*a==1 and (h+1)*b*b-h*C*C==1
    print('box',p,cap,sorted(counts.items()))


if __name__=='__main__':
    for p in dict.fromkeys(HARD+STAR+(9,25,49,121,625,4545)):
        # Full lift sets in a finite pair box. Skip large p to avoid linear Hardy loops.
        if p>25000:
            continue
        panel(p,96)
    print('bounded simultaneous lifts at hard/zero controls: p i y type')
    for p in dict.fromkeys(HARD+STAR+(4545,)):
        hit=False
        for i in range(1,151):
            if gcd(p,i)>1:
                continue
            for typ,n,z in ((1,p*i+1,p),(2,p+i,1)):
                for k in divs(n):
                    y=n//k
                    if (k+z)%(4*i) or not i<y<=969*i or gcd(p*i,y)>1:
                        continue
                    W=list(lifts(p,i,y))
                    assert {w[0] for w in W}=={-1,1}
                    assert any(ep==1 and T==1 and min(C,D)==1 for ep,T,C,D in W)
                    print('hit',p,i,y,typ)
                    hit=True
                    break
                if hit:
                    break
            if hit:
                break
        assert hit
    # Simultaneous plus/minus, but not a paid pair.
    for p,i,y,C,D,a,b in ((222533,6,1189,239,5,7,169),(3406009,10,9701,1079,9,11,881)):
        assert all(p%j for j in range(2,isqrt(p)+1))
        assert gcd(i,y)==gcd(p,i*y)==1
        W=list(lifts(p,i,y))
        assert sorted(W)==[(-1,1,a,b),(1,1,C,D)]
        for row in W:
            check(p,i,y,*row,word=False)
        print('cross',p,i,y,sorted(W))
