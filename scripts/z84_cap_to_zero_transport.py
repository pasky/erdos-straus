"""Root reflection, full-fibre filters and a separate two-move local escape."""
from fractions import Fraction as F
from itertools import permutations
from math import gcd,isqrt,prod
from z84_cap_to_zero_chords import chart,residual,signed,factors


def data(n,M,P):
    x,y,z=P;g=gcd(x,y);a=x//g;b=y//g;d=gcd(a+b,g);l=(a+b)//d;k=g//d
    r=isqrt(z.denominator);assert r*r==z.denominator and d%r==0;t=d//r
    c=(M*k*a*b-n*l)//r**2
    assert c==gcd(n*k*a*b,M*k*a*b-n*l) and c*r*r+M*k*a*a+n*l==M*k*a*l*t*r
    J=F(n*k*l*l*t*t,c);assert J==z*F((x+y)**2,x*y)
    return a,b,r,t,k,l,c,J


def signature(P):return prod(s for s,i in factors(prod(prod(s for s,i in factors(F(x).numerator*F(x).denominator) if i%2) for x in P)) if i%2)


def family():
    n=26881;t=(n+3)//44;a=15*t-1;k=11;l=15;R=44*a*a+n*l;b=l*t*R-a
    assert factors(n)==[(n,1)] and factors(R)==[(R,1)] and R>n*(n-1)//2
    P=(k*t*R*a,k*t*R*b,F(n*k*a*b,R*R));assert data(n,4,P)[:7]==(a,b,R,t,k,l,1)
    r1=4*k*a*l*t-R;assert r1==1
    S=(k*t*a,k*t*(l*t-a),F(n*k*a*(l*t-a)));assert data(n,4,S)[2]==1
    assert sum(1/F(v) for v in S)==sum(1/F(v) for v in P)==F(4,n)
    assert all(x%R and y%R for x,y in [(a,t),(k,n)])
    print('one root exchange at p=26881, debt root',R,'full input',P,'output',S)
    r2=4*k*b*l*t-R; b2=l*t*r2-b
    P2=(k*t*r2*b,k*t*r2*b2,F(n*k*b*b2,r2*r2))
    assert data(n,4,P2)[:7]==(b,b2,r2,t,k,l,1) and all(j==1 for _,j in factors(r2))
    print('two-step roots',r2,R,1,'factorization of outer root',factors(r2))


def fibres():
    for n in (409,577,2521,3361):
        pts=[t for t in signed(n,4) if min(t)>0];Js={F(z*(x+y)**2,x*y) for w in pts for x,y,z in permutations(w)}; sigs=set(map(signature,pts));Ls={(4*x-n)*(4*y-n) for w in pts for x,y,_ in permutations(w)}
        seeds=list(chart(n,4));frozen=single=mixed=0
        for P,r in seeds:
            *_,J=data(n,4,P);single+=J not in Js;frozen+=signature(P) not in sigs
            # c=Mz? Local clearance for minimally linked primes by pivot + signed chord
            x,y,z=P
            if gcd(x//r,r)>1:continue
            h=F(n,4);w=z/h-1;Q=(x*w,y*w,z/w);assert all(gcd(r,F(v).denominator)==r for v in Q[:2]);a=(n-1)//2
            S=(F(a),F(-n*a),2*h);U=residual(Q,S,h)
            if U is None:continue
            assert all(gcd(r,v.denominator)==1 for v in U);mixed+=1
        print(n,'#integral/#seeds/single-conic miss/any-relabelled-conic miss by squareclass/2-move local clears/cancellation-hyperbola miss',len(pts),len(seeds),single,frozen,mixed,sum((4*x-n)*(4*y-n) not in Ls for (x,y,z),r in seeds))

def mixed_pencils():
    p=3361
    def cls(P):
        q=F(-4,p)*prod(P)
        return (-1 if q<0 else 1)*prod(s for s,i in factors(abs(q.numerator)*q.denominator) if i%2)
    G={1}
    for w in (-1,2*p,-73942,-63859,-3361):
        G|={(s//gcd(s,w))*(w//gcd(s,w)) for s in G}
    pos={cls(P) for P in signed(p,4) if min(P)>0};seeds=list(chart(p,4))
    used=[r for P,r in seeds if cls(P) in G]
    assert not pos&G
    print('3361 elliptic/chord closure: class group size, seeds, admitted roots, positive classes',len(G),len(seeds),used,sorted(pos))
    z=F(11304164,289);a,b,r,t,k,l,c,_=data(2521,4,(646,76228,z));rr=4*k*min(a,b)*l*t-r
    assert c==1 and rr>=r and F(4,2521)==F(1,646)+F(1,76228)+1/z
    print('2521 stopping root / smaller neighbor',r,rr)

if __name__=='__main__':family();fibres();mixed_pencils()
