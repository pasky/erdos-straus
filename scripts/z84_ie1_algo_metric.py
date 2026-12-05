"""Finite diagnostics: a varying metric with odd-degree determinant, and the Pell unit filter."""
from fractions import Fraction as F
from itertools import product
from math import gcd, isqrt


def nearest(x):
    return (2*x.numerator+x.denominator)//(2*x.denominator)


def image(t, v):
    x, y, z = v
    return (2*x+t*y+t*t*z, 3*y+t*z, z)


def err(t, target, v):
    a,b,c = (x-y for x,y in zip(target,image(t,v)))
    return a*a+b*b+(t+1)*c*c


def check(t, target):
    # Coordinates of the target in the *image* space of the triangular rational map.
    y=-nearest(F(t,3)); x=-nearest(F(t*t+t*y,2))
    basis=((1,0,0),(-nearest(F(t,2)),1,0),(x,y,1))
    A,B,C=(image(t,v) for v in basis)
    assert A==(2,0,0) and B[1:]==(3,0) and C[2]==1
    assert abs(B[0])<=1 and abs(C[0])<=1 and abs(C[1])<=1
    # The triangular image has orthogonal components on the three axes.
    hs=(A[0]**2,B[1]**2,(t+1)*C[2]**2)
    adj=(F(B[0],A[0]),F(C[1],B[1]))
    assert all(F(hs[i+1],hs[i])+adj[i]**2>=F(3,4) for i in range(2))
    a,b,c=target
    z0=nearest(c); y0=nearest((b-t*z0)/3); x0=nearest((a-t*y0-t*t*z0)/2)
    base=(x0,y0,z0)
    # An exhaustive ellipsoid check, not an unrestricted cube on the huge true coordinates.
    budget=err(t,target,base)
    zr=2+isqrt(int(budget/(t+1))); optimum=budget; sols=[]
    for z in range(z0-zr,z0+zr+1):
        rem=budget-(t+1)*(c-z)**2
        if rem<0: continue
        yr=2+isqrt(int(rem))//3; yc=nearest((b-t*z)/3)
        for y in range(yc-yr,yc+yr+1):
            # Nearest one or two x for this y,z suffice for *all* minimizers.
            xc=nearest((a-t*y-t*t*z)/2)
            for x in range(xc-1,xc+2):
                d=err(t,target,(x,y,z))
                if d<optimum: optimum=d; sols=[]
                if d==optimum: sols.append((x,y,z))
    assert sols
    maxcoef=0
    for x,y,z in sols:
        k=z-z0; j=y-y0-k*basis[2][1]; i=x-x0-k*basis[2][0]-j*basis[1][0]
        maxcoef=max(maxcoef,abs(i),abs(j),abs(k))
    return maxcoef


def powers(m):
    # Unit group element epsilon=1+sqrt(2), tested in the nonsplit and split algebras alike.
    a,b=1,0; acc=[]
    while True:
        acc.append((a,b)); a,b=(a+2*b)%m,(a+b)%m
        if (a,b)==(1,0): return acc
        assert len(acc)<=m*m

if __name__=='__main__':
    count=mx=0
    for t in (7,8,9,10,11,12,21,34,217,1291,9601,83449):
        for a,b,c in product(range(4),range(4),range(5)):
            mx=max(mx,check(t,(F(a,3),F(b,3),F(c,4))))
            count+=1
    print('weighted CVP cases',count,'largest coefficient difference from Babai',mx)
    pairs=0
    for l in range(2,200):
        if any(l%i==0 for i in range(2,isqrt(l)+1)): continue
        ps=powers(l); order=len(ps)
        for j,(a,b) in enumerate(ps):
            if gcd(j,order)==1:
                assert b%l!=0
                pairs+=1
    print('unit exponent / prime pairs below 200',pairs,'all ordinates nonzero')
    a,b=1,0
    for j in range(1,122):
        a,b=a+2*b,a+b
        if j%2:
            t=(a-1)//2
            assert b*b==t*t+(t+1)**2 and b%2==1
    print('61 exact odd powers; checked P((A_j-1)/2)=B_j^2')
