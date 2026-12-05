"""Finite checks for F/Q/U/T2, not estimates of asymptotic rates."""
from fractions import Fraction as Q
from itertools import product
from math import gcd,prod,log,sqrt


def area():
    xi=Q(1,25000); ka=Q(4,10000); la=Q(4,1000)
    pts=list(product([Q(22,100),Q(23,100)],[1,1+xi]))
    for x,E in pts:
        y=(E-x)*2/3
        assert 0<x<y-x<1-y<=Q(1,2)
        assert 2*y-x<1 and 2*x+y<Q(981,1000)
        for nu in [Q(14,100),Q(15,100)]:
            assert x/2<nu<x-2*ka-la and nu+ka<y
            savings=[ka/2,ka/6,la/4-ka/2,(x-nu)/2-ka-la,(2*x+nu-y)/4-ka-la]
            assert all(E-saving<1 for saving in savings)
    a=4*Q(1,100)*xi*2/3
    assert a==Q(1,937500)
    print('strip rational area coefficient:',a,'marked increment:',f'{float(a)*log(15/14):.12g}')
    # Independent quadrature for residual normalized area and new upper charge
    n=20000
    area=charge=0.
    for i in range(n):
        x=(i+.5)/(3*n); lo=(1-x)/2; hi=min(.5,1-2*x,(1+2*x)/3)
        dy=12*max(0.,hi-lo)/(3*n)
        area+=dy;charge+=dy*3/(1-x)
    assert abs(area-1/7)<1e-8 and abs(charge-36*log(64/63))<1e-8
    print('U mean cap:',f'{6/7+charge:.9f}','shadow exponent:',f'{2*sqrt(2)-2:.9f}')


def local_sieve():
    ncases=0
    for d,pr in [(6,[2,3]),(15,[3,5]),(35,[5,7]),(42,[2,3,7]),(105,[3,5,7])]:
        for h in range(1,22):
            for i in [0,1]:
                zs=[(b,c) for b in range(d) for c in range(d) if
                    (4*h*b*c-(h if i==0 else c)-b)%d==0]
                assert len(zs)==prod(r if 2*h%r==0 else r-1 for r in pr)
                for r in pr:
                    if 2*h%r:assert all((((4*h*c-1)*b-h) if i==0 else ((4*h*b-1)*(4*h*c-1)-1))%r==0 for b,c in zs)
                ncases+=1
    print('squarefree polynomial sieve densities:',ncases)


def lift_test():
    # For modest fixed parameters compare the entire list of (C,b) to the
    # factorization after choosing one Dirichlet approximant per second row.
    ntested=ndegen=nlive=0
    for a in range(5,14):
        for ap in range(5,14):
            if a==ap:continue
            for cp in range(7,18):
                qp=4*ap*cp-1
                def sym(v):return (v+qp//2)%qp-qp//2
                u=min(range(1,38),key=lambda j:abs(sym(4*a*j)))
                v=sym(4*a*u)
                literal={(c,b) for c in range(5,19) for b in range(7,34) if ((4*a*c-1)*b-a+ap)%qp==0}
                if v==0:
                    assert gcd(4*a,qp)*u>=qp;ndegen+=1;continue
                if any(v*c==u for c,b in literal):
                    assert gcd(a-ap,qp)*u>=qp;ndegen+=1;continue
                via=set()
                edges=[(v*c-u)*b-u*(a-ap) for c in (5,18) for b in (7,33)]
                for j in range(min(edges)//qp,max(edges)//qp+1):
                    m=u*(a-ap)+qp*j
                    if not m:continue
                    for b in range(7,34):
                        if m%b or (m//b+u)%v:continue
                        c=(m//b+u)//v
                        if 5<=c<=18 and ((4*a*c-1)*b-a+ap)%qp==0:via.add((c,b))
                assert via==literal;ntested+=1;nlive+=len(literal)
    print('nondegenerate lifts / ordered hits / degenerate checks:',ntested,nlive,ndegen)


def correlation():
    # For the coprime part of (10) test the CRT phase after shifting a nonunit-step AP.
    # Keep both unit indicators.  Check singular (j,v)>1 as well as generic j.
    totals=sing=0
    for r,v,step in [(11,15,4),(7,55,12),(5,77,8)]:
        n=r*v
        for m0,k,j in product([1,3,7],[1,2,4],range(1,25)):
            if gcd(k,n)>1:continue
            for i in range(110):
                m=m0+i*step;mp=m+r*j*step
                if gcd(m*mp,n)>1:continue
                diff=(k*(pow(mp,-1,n)-pow(m,-1,n)))%n
                corr=r*((k*pow(r,-1,v)*(pow(mp,-1,v)-pow(m,-1,v)))%v)
                assert corr==diff;totals+=1;sing+=(gcd(j,v)>1)
    print('squarefree shifted phases / exceptional shift gcds:',totals,sing)


def marked_haar():
    from math import lcm
    from z84_noncrt_pointwise_panel import facts
    sizes=[]
    for i in [0,1]:
        atoms=[(8*a*b,-a-b+4*i*a*b) for a in (7,14) for b in range(2,10) if gcd(a,b)==1 and (a+b)%2]
        P=lcm(*(q for q,r in atoms)); units=[s for s in range(P) if gcd(s,P)==1]
        counts=[sum((s-r)%q==0 for q,r in atoms) for s in units]
        fs=facts({1,*[q for q,r in atoms],*[gcd(q,v) for q,r in atoms for v,t in atoms]})
        phi=lambda v:prod(r**(e-1)*(r-1) for r,e in fs[v].items())
        expected=sum((Q(1,phi(q)) for q,r in atoms),Q(0)); pair=Q(0)
        for j,(q,r) in enumerate(atoms):
            for v,t in atoms[:j]:
                g=gcd(q,v)
                if (t-r)%g==0:pair+=Q(2*phi(g),phi(q)*phi(v))
        assert Q(sum(counts),len(units))==expected
        assert Q(sum(v*(v-1) for v in counts),len(units))==pair
        sizes.append((len(atoms),len(units)))
    print('marked P parity panels: exact Haar mean and factorial pairs',sizes)


def tilted():
    pr=[3,5,7,11];P=prod(pr);z=Q(3,4)
    for v0,step in [(1,2),(27,4*13),(41,4*17)]:
        mass=j0=j1=j2=Q(0)
        for i in range(P):
            v=v0+step*i
            a,b=(sum((v+j)%r==0 for r in pr) for j in (0,1))
            w=z**(a+b);mass+=w;j0+=w*a;j1+=w*b;j2+=w*a*a
        probs=[z/(r-2*(1-z)) for r in pr]
        assert mass/P==prod(1-2*(1-z)/r for r in pr)
        assert j0==j1 and j0/mass==sum(probs)
        assert j2/mass-(j0/mass)**2==sum(a*(1-a) for a in probs)
    print('two-color tilted mean, variance and normalizer exact on three progressions')


if __name__=='__main__':area();local_sieve();lift_test();correlation();marked_haar();tilted()
