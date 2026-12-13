"""Root selector for §19. Input p was reverse-selected; no X,Y,j,n supplied."""
from math import gcd,isqrt


def prime(n):
    return n >= 3 and n%2==1 and all(n%d for d in range(3,isqrt(n)+1,2))


def endpoints(p,r,s,C,g):
    # X=x0+s*g*k, Y=y0-r*g*k. F=-A*k²+H*k+J.
    x0 = (pow(r,-1,s)*(C//g)%s)*g
    y0 = (C-r*x0)//s
    A = 4*r*s*g*g
    H = g*(4*(s*y0-r*x0)-p*(s-r))
    J = 4*x0*y0-p*(x0+y0)
    disc = H*H+4*A*J
    if disc<=0:
        return
    # Include the nearest exterior integers as signed controls.
    z = isqrt(disc)
    up = z+(z*z!=disc)
    k1 = (H-up)//(2*A)+1
    k2 = -((-H-up)//(2*A)+1)
    for k in sorted({k1-2,k1-1,k1,k2,k2+1,k2+2}):
        x,y = x0+s*g*k,y0-r*g*k
        if min(x,y)<=0 or gcd(x,y)!=g or x*y%p==0:
            continue
        F = 4*x*y-p*(x+y)
        if 0<abs(F)<=g*g and x*y%F==0:
            yield x,y,F


def trial():
    a,b,c,d = 2,23,11,1
    p = 9936826189441
    assert prime(p) and p%840==361 and b*d-a*c==1
    B=b*c
    for R in range(-p*pow(4,-1,B)%B,10*B,B):
        m=8*B*R
        C=(m+p*(b+c)**2)//4
        gs=[g for g in range(1,101) if C%g==0]
        if R==2363:
            # This one line is exhaustive via its complete factorization.
            assert prime(17) and C%17==0 and prime(C//17)
            gs=[1,17,C//17,C]
        for g in gs:
            for x,y,F in endpoints(p,b*b,c*c,C,g):
                D,E=4*x-p,4*y-p
                j=(a*c+b*d)*p-a*b*D-c*d*E
                n=a*a*D-2*a*d*p+d*d*E
                assert m*a*d+n*b*c+(a*c+b*d)*j==p
                assert m*n-j*j==4*F
                Z=p*x*y//F
                assert p*(x*y+x*Z+y*Z)==4*x*y*Z
                print(R,m,C,g,j,n,F,x,y,Z)


if __name__ == '__main__':
    trial()
