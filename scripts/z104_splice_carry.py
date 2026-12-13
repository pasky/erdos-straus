"""Exact short carry, product transfer and pressure on mixed seeds (SPLICE R2a)."""
from fractions import Fraction
from math import gcd, isqrt


def divisors(n):
    return {d for i in range(1,isqrt(n)+1) if n%i==0 for d in (i,n//i)}


def check(p):
    assert p%840 in (1,121,169,289,361,529)
    assert not any(p%i==0 for i in range(2,isqrt(p)+1))


def opposite(n,e):
    D = {d%e for d in divisors(n)}
    return any(-d%e in D for d in D)


def shift(p,r):
    return (p-1)//4+r


def mixed(p,a,b,c,d):
    check(p)
    m,n,H = a*c,b*d,a*b
    assert 4*H+p == (4*m-1)*(4*n-1)
    for r in (m,n,c*d):
        e,X = 4*r-1,shift(p,r)
        assert all(not opposite(t,e) for t in (X,p*X,p*r,(p*e+1)//4))
    return m,n,H


def decode(p,r,h):
    e,Z = 4*r-1,shift(p,r)
    w,rem = divmod(Z+h,e)
    assert not rem and h>0 and w*w%h==0
    g = gcd(w,h)
    A,C,d = h//g,w//g,g*g//h
    assert d*A*A==h and d*A*C==w
    B=C*e-A
    assert B>0 and Z==d*A*B and (p+4*d*A*A)%e==0
    xyz=(Z,p*d*A*C,p*d*B*C)
    assert sum(Fraction(1,i) for i in xyz)==Fraction(4,p)
    print('pay',p,r,h,w,(A,B,C,d),xyz)


def main():
    p=1724209
    m,n,H=mixed(p,9,123,7,14)
    assert n%2==0
    r=2*m
    q,e=4*m-1,4*r-1
    t,h=divmod(H-m+n//2,e)
    K=H-m-2*q*t
    assert h and K*K%h==0
    print('double',q,e,t,K)
    decode(p,r,h)
    p=5569
    check(p)
    r,s=15,31
    assert p==12*r*s-11
    decode(p,r,2*r-3*((s-3)//4))
    for p,M in ((1201,101),(132409,85*98)):
        if p==132409:
            m,n,H=mixed(p,5,7,17,14)
            assert m*n==M
            new = (m-1)*n
            r = new & -new
            w = new//r + n//2
            assert M%r and w == 1078
            decode(p,r,(4*r-1)*w-shift(p,r))
        else:
            check(p)
            assert p==12*M-11
        rs=sorted(r for r in divisors(M) if 4*r-1<p)
        assert all(not opposite(shift(p,r),4*r-1) for r in rs)
        print('all shifted misses',p,len(rs))


if __name__=='__main__':
    main()
