"""High-C only: enclose the weighted count, BM mass and its hit/empty decomposition.
Batch factorization; all reported reals rounded down to six decimals, asserted
within 2e-6 from rational interval arithmetic. Sign at each hit uses rigorous intervals.
"""
from math import gcd,isqrt,prod
from z84_noncrt_pointwise_panel import facts,tau,divisors


def jacobi(a,n):
    s=1
    while n>1:
        a%=n
        if not a:return 0
        while a%2==0:
            if n%8 in (3,5):s=-s
            a//=2
        if a%4==n%4==3:s=-s
        a,n=n,a
    return s


def high(p):
    P=p**43
    bot,top=0,isqrt(p)+1
    while top-bot>1:
        c=(bot+top)//2
        if c**100<P:bot=c
        else:top=c
    lo,hi=top,isqrt(p)
    Q=1<<80; sums=[0]*4; err=[0]*4
    occupied=negative_at_hit=hits=0
    for begin in range(lo,hi+1,180):
        cs=range(begin,min(begin+180,hi+1))
        fs=facts([4*c*p+1 for c in cs]+[4*c for c in cs]); items=[]; charges=set()
        for c in cs:
            t=4*c; N=t*p+1; ff=fs[N]; tt=tau(ff)
            phi=prod(q**(e-1)*(q-1) for q,e in fs[t].items())
            at=[]
            for d in divisors(ff):
                g=N//d
                if d>g:continue
                sign=jacobi(-t,d); hit=(d+1)%t==0
                assert not hit or sign==-1
                if sign==1:continue
                assert sign==-1
                A=d*((g+1)//gcd(t,g+1)); B=g*((d+1)//gcd(t,d+1)); mult=1+(d!=g)
                charges.update((A,B)); at.append((A,B,mult,hit))
            items.append((tt,phi,at))
        ts={v:tau(f) for v,f in facts(charges).items()}
        for tt,phi,at in items:
            # indices: raw W, M, M on occupied, M on empty levels
            live=any(hit for A,B,m,hit in at)
            occupied+=live
            q0,m0,er0,er1=0,0,0,0
            for A,B,m,hit in at:
                den=max(tt,ts[A],ts[B]);md=(2*m*Q)//(den*phi)
                if hit:
                    hits+=m;q0+=(m*Q)//den;er0+=1
                m0+=md;er1+=1
            for i,v,e in [(0,q0,er0),(1,m0,er1),(2 if live else 3,m0,er1)]:
                sums[i]+=v;err[i]+=e
            if live:
                # Explicitly bound comparison-error from both sides; no floating sign test.
                if q0>=m0+er1:pass
                elif m0>q0+er0:negative_at_hit+=1
                else:raise ValueError(('unresolved equality',p,q0,m0,er0,er1))
    assert sums[1]==sums[2]+sums[3] and max(err)*10**6<Q
    def show(s):
        t=(10**6*s)//Q
        return f'{t//10**6}.{t%10**6:06}'
    print(p,lo,hi,occupied,hits,negative_at_hit,*map(show,sums),flush=True)


if __name__=='__main__':
    print('# p firstC lastC occupied ordered_hits neg_X_on_occupied W3 M3 M3[hit] M3[empty]')
    m=40013
    for p in (m*m-840,m*m+840):
        assert p%840==169 and all(p%q for q in range(2,isqrt(p)+1))
    for p in (8813281,183783601,2238327841,4367159449,113035442521,m*m-840,m*m,m*m+840):
        high(p)
