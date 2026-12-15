"""Constructive replay of NORM §3/§4 reductions: every finite fixed-part hit must be converted,
by the note's own recipe, into an explicit I or II solution with theta in the forbidden class."""
from norm_opus_replay import *

def dj(n):
    j=1
    for t in range(1,isqrt(n)+1):
        if n%(t*t)==0: j=t
    return n//(j*j), j

def red_n(l,theta,n,row,s):
    """s a divisor (avoiding the private prime) of row value at n in its target class mod h0."""
    d,j=dj(n); h0=4*d*j; C=4*n+1
    if row in ('C','N'):
        assert C%s==0
        assert d%l==0, ('character contradiction violated',n,row,s)
        a=vp(n,l); m=l**a; fh=n//m  # n = m f h^2
        rest=n//m; 
        # f squarefree part of rest, h
        h=1
        for t in range(1,isqrt(rest)+1):
            if rest%(t*t)==0: h=t
        f=rest//(h*h)
        assert a%2==1 and h0==4*f*h*l**((a+1)//2)
        u=C//s
        assert (s+1)%(4*f*h)==0 and (u+1)%(4*f*h)==0
        x=(s+1)//(4*f*h); y=(u+1)//(4*f*h)
        assert (x+y)%h==0; k=(x+y)//h
        assert 4*f*x*y-k==m and h*k==x+y
        assert (theta+s)%(l**((a+1)//2))==0
        return ('II',a)
    # A or B'
    ma=vp(s,l); m=l**ma; t=s//m
    if ma==0:
        return red_n(l,theta,n,'C',s) if (s+pmod(h0,l,theta))%h0==0 else ('IMPOSSIBLE-1',)
    assert n%l and C%t==0 and (m*t+1)%h0==0
    u=C//t; assert (u+m)%h0==0
    x=(u+m)//(4*d*j); assert (m*j+x)%u==0; y=(m*j+x)//u
    assert 4*d*x*j*y==m*(j+y)+x
    tgt=(-4*d*j*j) if row=='A' else -pow(4*d*j*j,-1,m)
    assert (theta-tgt)%m==0, (row,n,s)
    return ('I',ma)

def red_s(l,theta,s,z,e,b):
    c=(s+1)//4; Ds=(c//l**vp(c,l))*l**vp(theta+s,l)
    if e==2: z,e,b=Ds*Ds//z,0,2-b
    if e==0:
        row=['C','A','N'][b]
        n=z; d,j=dj(n); h0=4*d*j; p=pmod(h0,l,theta)
        assert (s+p)%h0==0
        if row=='N' and d%l: raise AssertionError('N char')
        if row=='N': row='C'
        if row=='A':  # s divides fixed part of A
            return red_n(l,theta,n,'A',s)
        return red_n(l,theta,n,'C',s)
    # e==1: R = z*Pi, R/X = z/Ds reduced = U/V
    g=gcd(z,Ds); U=z//g; V=Ds//g
    assert Ds%(U*V)==0
    if s%l:
        if U%l==0 or V%l==0:
            if V%l==0: U,V=V,U
            a=vp(U,l); m=l**a; U0=U//m
            assert c%(U0*V)==0; f=c//(U0*V)
            assert s==4*f*U0*V-1 and (m+4*f*V*V)%s==0
            k=(m+4*f*V*V)//s; x=V; y=U0*k-V; h=U0
            assert y>0 and 4*f*x*y-k==m and h*k==x+y and (theta+s)%m==0
            return ('II',a)
        raise AssertionError('U+V size case should be impossible')
    m=l**vp(s,l); t=s//m
    assert Ds==c and c%(U*V)==0
    dd=c//(U*V)
    p=pmod(s,l,theta)
    cases=[]
    if (p*U+V)%s==0: cases.append((U,V))
    if (U+p*V)%s==0: cases.append((V,U))
    assert cases
    for jj,yy in cases:
        assert (jj+yy)%t==0; x=(jj+yy)//t
        assert 4*dd*x*jj*yy==m*(jj+yy)+x and (theta*jj+yy)%m==0
    return ('I',vp(s,l))

for l,B,S in [(19,360,76),(31,960,124),(43,1848,172),(103,2048,63)]:
    sq={(x*x)%l for x in range(1,l)}
    nh=0; kinds={}
    rng=range(1,l**2) if l<100 else range(1,l)
    for theta in rng:
        if theta%l==0 or theta%l in sq: continue
        for h in fixed_hits(l,theta,B,S):
            nh+=1
            r=red_n(l,theta,h[2],h[1],h[3]) if h[0]=='n' else red_s(l,theta,*h[1:5])
            kinds[r[0]]=kinds.get(r[0],0)+1
    print(l,'hits',nh,'all reduced:',kinds)
