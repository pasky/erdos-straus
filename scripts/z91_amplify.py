"""Reverse the two-arm lift without assuming primitive ET output or integral j."""
from fractions import Fraction
from math import isqrt, gcd


def prime(n):
    return n >= 2 and all(n % i for i in range(2, isqrt(n) + 1))


def div(n):
    for i in range(1, isqrt(n) + 1):
        if n % i == 0:
            yield i
            if i*i != n:
                yield n // i


def rows(p):
    for x in range(p//4+1, 3*p//4+1):
        t = 4*x-p
        for m in div(x):
            a = x//m
            for c in div(m):
                d = m//c
                b, r = divmod(p*a+c, t)
                if r or b < a or (a+b) % c:
                    continue
                e = (a+b)//c
                assert 4*d*a*b == p*e+1
                yield a,b,c,d,e,t,4*b*c*d-p


def lift(q,row,r,s):
    a,b,c,d,e,t,u = row
    assert t*u == q*q+4*c*c*d and (r+s)%c == 0
    A,B = a+t*r,b+u*s
    H,J = (A+B)//c,(r+s)//c+4*d*r*s
    G = gcd(H,t*u*J)
    h = H//G
    C = c*h
    p = (4*d*A*B-1)//G
    T,U = 4*A*C*d-p,4*B*C*d-p
    assert p*G == 4*d*A*B-1 == q*H+t*u*J
    assert T*G == t*(H*(1+4*c*d*r)-u*J)
    assert U*G == u*(H*(1+4*c*d*s)-t*J)
    assert sum(Fraction(1,x) for x in (A*C*d,B*C*d,p*A*B*d)) == Fraction(4,p)
    return p,(A,B,C,d,G,T,U),J%G == 0


def reverse(p):
    top = 0
    count = 0
    links = []
    for out in rows(p):
        A,B,C,d,G,T,U = out
        count += 1
        top = max(top,isqrt(A*B))
        for c in div(C):
            for q in range(5, min(isqrt(A*B)+1,p),4):
                if not prime(q):
                    continue
                for t in div(q*q+4*c*c*d):
                    u = (q*q+4*c*c*d)//t
                    if t >= A or u >= B:
                        continue
                    a,m = divmod(t+q,4*c*d)
                    b,n = divmod(u+q,4*c*d)
                    if m or n or (a+b)%c:
                        continue
                    r,m = divmod(A-a,t)
                    s,n = divmod(B-b,u)
                    if m or n or min(r,s)<1 or (r+s)%c:
                        continue
                    row = (a,b,c,d,(a+b)//c,t,u)
                    pp,rr,integral = lift(q,row,r,s)
                    if (pp,rr)==(p,out):
                        links.append((q,row,r,s,integral))
    print('reverse',p,count,top,len(links),links[:1])


def example():
    q = 2521
    a,b,c,d,e,t,u = row = (17,91,4,11,27,471,13495)
    assert row in rows(q)
    p,out,ok = lift(q,row,c*e*5,c*e*84)
    assert ok and out[4] == e and out[5] > t and out[6] > u
    M = 840*17*13*471*13495*2356
    assert p == 50746823138761 and prime(p) and p%840 == 1
    assert gcd(p*q,M) == gcd(u,2356) == 1
    print('forward',q,row,p,out)
    print('old-chart checks',(p-q)%17,(p-q)%13,(p*p-q*q)%t,(p*p-q*q)%u)


if __name__ == '__main__':
    example()
    for p in (193,409,577,2521,3361,5569,9601,23929,83449,102001):
        assert prime(p)
        reverse(p)
