"""Exact signed-cancellation chords and one-pivot connections, not an ES oracle."""
from fractions import Fraction as F
from math import isqrt,prod
from z84_cap_to_zero_chords import chart,residual,signed


def sq(x):
    n=isqrt(x.numerator);d=isqrt(x.denominator)
    return F(n,d) if n*n==x.numerator and d*d==x.denominator else None


def good(h,P):
    assert min(P)>h and sum(1/v for v in P)==1/h


def hyper(h,P,Q):
    if Q==P or Q==(P[1],P[0],P[2]):return 0
    x,y,z=P
    t=(x+y)*(y-h)/(y-Q[0])-y
    S=(t,-t,h);assert t!=0 and residual(P,S,h)==Q
    return 1


def pair(h,P,Q):
    # Free permutations. Each end uses its largest two normalized axes.
    P=tuple(sorted(P,reverse=True));Q=tuple(sorted(Q,reverse=True))
    def w(R):return (R[0]/h-1)*(R[1]/h-1)
    W,V=w(P),w(Q);root=sq((W-1)*(V-1));assert root and root>=3
    b=root-1; M=tuple(h*(1+u) for u in (W/b,b,V/b));good(h,M)
    return hyper(h,P,M)+hyper(h,(M[1],M[2],M[0]),Q)


def connect(h,P,Q):
    P,Q=tuple(map(F,P)),tuple(map(F,Q));good(h,P);good(h,Q)
    D=prod(P)/h;d=prod(Q)/h
    if sq(D/d):return 0,pair(h,P,Q)
    k=1/(1+D);t=(1+d)*2*k/(1-D*k*k);a=d;b=(1+D*t*t)/a;c=(a+b+2)/(a*b-1)
    U=tuple(h*(1+u) for u in (a,b,c));V=(U[0]*c,U[1]*c,U[2]/c);good(h,U);good(h,V)
    return 1,pair(h,P,U)+pair(h,V,Q)


def main():
    # (e,b,f) and (q,b,m) from GEOM_LATTICE at 0e7bf0513; use equations,
    # not assertions about rank or census completeness, to rebuild the endpoints.
    cases=[(409,1,1,2,7,3,11),(577,1,1,2,5,1,3),(5569,1,3,5,13,20,671),(9601,1,3,2,13,27,227),(23929,1,1,2,7,3,11),(83449,1,3,5,13,321,11),(102001,1,1,6,23,0,0),(329617,1,2,19,5,1,3),(712321,1,49,11,23,152,863),(1134241,1,1,2,7,3,11),(1724209,1,3,28,13,59,7),(1726201,1,4,276,19,27,1583),(5212561,1,4,14,11,35,339),(8813281,1,6,7,17,26,199),(2521,1,4,3,11,17,471),(3361,5,5,1,11,0,0),(21841,1,3,11,11,71,27),(76441,1,4,9,11,22,31),(183783601,1,1,32,19,133,55),(2238327841,1,13,60,11,214,6015),(4367159449,1,3,35,17,7781,152481087),(113035442521,1,2,189,17,2,39),(3153419441929,1,4,18084,41,109,2651),(3189177846574333650961,1,3,9,13,9,11)]
    print('# z84_cap_to_zero_orbits.py: per input, actual path counts (pivot count,chord count):number')
    for p,e,b,f,q,B,m in cases:
        d,r=divmod(p*f+b,4*e*f*b-1);assert not r
        targets=[(e*b*d,p*e*b*f,p*e*d*f)]
        if m:
            d,r=divmod(p+m,4*q*B);t,rr=divmod(d+p*B,m);assert not r and not rr
            targets.append((q*B*d,q*d*t,p*q*B*t))
        h=F(p,4);seeds=list(chart(p,4));assert seeds;counts={}
        if p==2521:
            trapped=(F(646),F(76228),F(11304164,289));good(h,trapped)
            print('2521 stopping-root-17 paths to II_1,I_11',*[connect(h,trapped,Q) for Q in targets])
        for Q in targets:
            for P,r in seeds:
                path=connect(h,P,Q);counts[path]=counts.get(path,0)+1
        dual=connect(h,seeds[0][0],seeds[-1][0]);bridge=connect(h,*targets) if len(targets)==2 else None
        print(p,'seeds',len(seeds),'to integral',sorted(counts.items()),'seed pair',dual,'II->I',bridge)
    # Non-forcing controls. At squares and composites the surface is the full one.
    for M,ns in [(4,[9,25,49,121,105,1465,3865,4545,10305,12145,39361,67425,17401609]),(8,[11,17,131,241,1590284203561,6955940568721])]:
        for n in ns:
            h=F(n,M);S=(2*h,2*F(n+1,M),2*F(n*(n+1),M));P=next(chart(n,M),(S,1))[0]
            Q=(3*h,3*h,3*h);path=connect(h,P,Q)
            if M==8 and n<250:assert not any(min(w)>0 for w in signed(n,M))
            print('control',M,n,'to equal rational triple',path)

if __name__=='__main__':main()
