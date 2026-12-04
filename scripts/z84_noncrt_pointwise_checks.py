"""Exact finite checks for the two-cell completion (W) and the short-level examples.
No external modules. Histograms are validations of identities, not of asymptotics.
"""
from collections import Counter
from fractions import Fraction
from math import gcd,isqrt,lcm
from random import Random
from z84_noncrt_pointwise_panel import words


def smooth_part(n,d):
    g=gcd(n,d)
    t=1
    while g>1:
        t*=g
        n//=g
        g=gcd(n,d)
    return t


def periods(c,i):
    for a in range(1,35):
        for b in range(1,44):
            if c=='O' and b%2==i:
                yield a,b,4*a*b-1,-a,1,-a,0
            elif c=='D' and a%2==i:
                yield a,b,4*a*b-1,-b,4*a,-1,-1
            elif c=='P' and gcd(a,b)==1 and (a+b)%2:
                yield a,b,8*a*b,-a-b+4*i*a*b,8*a,-8*a*a,-1+4*i*a


def crt(cells):
    # Iterative CRT directly on the input (no launch from the phase expression)
    z,U=0,1
    for a,v in cells:
        d=gcd(U,v)
        if (z-a)%d: return None
        b=(a-z)//d*pow(U//d,-1,v//d)%(v//d)
        z+=U*b
        U*=v//d
    return z,U


def cells():
    rng=Random(92435)
    for chart in 'ODP':
        hist=Counter()
        for i in [0,1]:
            pp=list(periods(chart,i))
            for _ in range(70000):
                a,b,q,r,D,S,B=rng.choice(pp)
                ap,bp,qp,rp,Dp,Sp,Bp=rng.choice(pp)
                t=rng.choice([1,2,3,5,7,9,10,11,13,16])
                z=crt([(r,q),(rp,qp),(0,t)])
                if a==ap or z is None: continue
                z,T=z
                g=gcd(q,qp); m,n=q//g,qp//g
                assert T==t*g*m*n and gcd(T//t,t)==1 and gcd(m,n)==1
                hist['compatible']+=1
                delta=D*Sp-Dp*S
                assert delta!=0 and delta%g==0 and (D*rp-S)%g==0
                K=(D*rp-S)//g
                J=(rp-r)//g
                assert Dp*K==delta//g+D*Bp*n and D*J==K-B*m
                phi4=r+t*g*m*J*pow(t*m,-1,n)-g*m*n*r*pow(q*n,-1,t)
                assert phi4%T==z
                h=smooth_part(n,D); n0=n//h
                hist['bad_prime']+=h>1
                # e_n(J/(tm)) = the CRT product of the frozen bad part and (5) with its constant.
                phi5=n0*J*pow(t*m*n0,-1,h)+h*(K*pow(m,-1,n0)-B)*pow(t*D*h,-1,n0)
                assert (phi5-J*pow(t*m,-1,n))%n==0
                if chart=='P':
                    c=gcd(g,Dp); s=Dp//c; b0=g//c; j=bp//b0
                    sb=smooth_part(s,D); sg=s//sb; jb=smooth_part(j,D); jg=j//jb
                    k=rng.randrange(1,150)
                    assert n==s*j and bp==b0*j and gcd(s,b0)==1
                    rhs=sb*gcd(k,sg)*gcd(K,sg)*jb*gcd(k*delta//g,jg)
                    assert rhs%(h*gcd(k*K,n0))==0
                    e=gcd(K,sg); v=jb*gcd(k*delta//g,jg)
                    assert (a-ap-b0*j)%e==0 and gcd(v,e)==1 and e*v<=n
                    hist['forcing']+=e>1
                    hist['forced_bad']+=sb>1
        assert hist['compatible']>0 and (chart=='O' or hist['bad_prime']>0)
        if chart=='P': assert min(hist['forcing'],hist['forced_bad'])>0
        print(chart,dict(sorted(hist.items())))


def incomplete_progressions():
    tested=0
    # Lift the index Fourier twist at all gcds to one twist in the ambient variable on one coset.
    for n in range(2,63):
        for v in range(1,23):
            c=gcd(n,v); period=n//c
            for frequency in [0,1,7,19]:
                z=frequency*pow(v//c,-1,period)%period
                m0=11
                actual=sorted((m%n,frequency*j*c%n) for j in range(period)
                              if gcd(m:=m0+v*j,n)==1)
                ambient=[(m,(z*(m-m0))%n) for m in range(n) if (m-m0)%c==0 and gcd(m,n)==1]
                assert actual==ambient
                tested+=1
    print('complete index cosets and twists',tested)


def area():
    Q=Fraction
    # Clip each ordered central cell in raw planar coordinates (log a,log b), not x,s.
    # Third coordinate =1-r-s. All inequalities are linear; collect feasible vertices.
    from itertools import combinations,permutations
    letters=[(1,0,0),(0,1,0),(-1,-1,1)]
    def plus(u,v,m=1):return tuple(a+m*b for a,b in zip(u,v))
    def at(f,v):return f[0]*v[0]+f[1]*v[1]+f[2]
    from math import atan2
    total=0
    for x,mid,big in permutations(letters):
        y=plus(x,mid)
        inequalities=[x,plus(mid,x,-1),plus(big,mid,-1),plus((0,0,Q(1,2)),big,-1),
                      plus(plus((0,0,1),x,-1),y,Q(-3,2))]
        pts=set()
        for (a,b,c),(d,e,f) in combinations(inequalities,2):
            det=a*e-b*d
            if not det: continue
            u,v=Q(b*f-e*c,det),Q(c*d-a*f,det)
            if all(at(h,(u,v))>=0 for h in inequalities):pts.add((u,v))
        mx=sum(a for a,b in pts)/len(pts); my=sum(b for a,b in pts)/len(pts)
        pts=sorted(pts,key=lambda v: atan2(v[1]-my,v[0]-mx))
        norm=abs(sum(a*d-b*c for (a,b),(c,d) in zip(pts,pts[1:]+pts[:1])))
        assert norm==Q(1,56)
        total+=norm
    print('W added area',total,'union',total+Q(3,4))


def norm_screen():
    rows=set()
    for a in range(1,180,2):
        for b in range(1,80):
            if gcd(a,b)>1:continue
            p=3*(a*a+8*b*b)-2
            if p%840==1 and all(p%q for q in range(2,isqrt(p)+1)):
                rows.add(p)
    for p in rows:
        assert all(2 not in (a,b) for a,b,c in words(p))
    print('primitive norm two-endpoint test',len(rows),'distinct primes; first,last',min(rows),max(rows))


if __name__=='__main__':
    cells();incomplete_progressions();area();norm_screen()
