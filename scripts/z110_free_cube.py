"""Small exact diagnostics for FREE §§7–8; no height-theorem input."""
from fractions import Fraction
from math import gcd, isqrt
from z110_free_screens import jacobi, screen


def divisors(n):
    for i in range(1, isqrt(n)+1):
        if n%i == 0:
            yield i
            if i*i != n:
                yield n//i


def friezes(p):
    for y in range(1, p+2):
        if gcd(p,y)>1:
            continue
        for d in divisors(p+y):
            x, rem = divmod(p*p+d,y)
            if rem or x<y:
                continue
            a = (p+y)//d
            t = (p+x)//d
            assert d*a*t == p*(a+t)+1 and y*t==p*a+1 and x*a==p*t+1
            yield a,t,d,x,y


def test_dual(p,y,d):
    x = (p*p+d)//y
    s = (x*x+p*y)//d
    c = (y*y+p*x)//d
    b = (s*c-1)//p
    m = x*s-p
    m2 = c*y-p
    assert x*y == p*p+d and x%4 == 0 and c*y > p and m>0
    assert s*c==b*p+1 and m*b == s**3+1 and m2*b == c**3+1
    assert x*b == s*s+c and y*b == c*c+s and b*d == m+m2+3*p
    assert m*d == x**3+p**3 and m2*d == y**3+p**3
    K=x*s//4
    Y=p*K*b
    assert Fraction(1,K)+Fraction(1,Y)+Fraction(s**3,Y) == Fraction(4,p)
    return s,m


def audit(p,B):
    direct=set()
    for s in range(1,B+1,2):
        if gcd(s,p)>1:
            continue
        for m in divisors(s**3+1):
            if (m+p)%(4*s) or gcd(m,p)>1:
                continue
            b=(s**3+1)//m
            c=(p*b+1)//s
            y=(c*c+s)//b
            if y<=B:
                direct.add((s,m))
    dual=set()
    for y in range(1,B+1,2):
        if gcd(y,p)>1:
            continue
        for d in divisors(y**3+p**3):
            if (p*p+d)%(4*y):
                continue
            s,m=test_dual(p,y,d)
            if s<=B:
                dual.add((s,m))
    assert direct==dual,(p,direct-dual,dual-direct)
    return len(dual)


def check(p):
    total=negative=paid=0
    for a,t,d,x,y in friezes(p):
        total+=1
        neg=any(v%4==0 for v in (a,t,d,x,y))
        assert neg == (jacobi(d,p)<0)
        negative+=neg
        if d%4==0:
            k=d//4
            assert Fraction(4,p)==Fraction(1,k*a)+Fraction(1,k*t)+Fraction(1,k*p*a*t)
            paid+=1
    return total,negative,paid


if __name__=='__main__':
    print('cube matches',sum(audit(n,120) for n in range(5,150,4)))
    print('pentagons',tuple(map(sum,zip(*(check(n) for n in range(5,2000,4))))))
    for n in (17,241,2521,3361,4545):
        print(n,check(n))
    # Here only the signs of the five labels and the Type I identities are tested.
    for n in screen('star_prime_zeros.txt')[:4]+screen('composite_zeros_le8e6.txt')[:10]:
        check(n)
