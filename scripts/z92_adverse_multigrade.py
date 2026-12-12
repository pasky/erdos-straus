"""Probe the proposed small-volume supply by exhaustive Type II enumeration."""
from math import isqrt
from fractions import Fraction
from z92_adverse_fixed import divisors


def probe(p):
    assert all(p % i for i in range(2, isqrt(p)+1))
    solutions = []
    for x in range(p//4+1, 3*p//4+1):
        b = 4*x-p
        for h in divisors(x*x):
            if h>x or (h+x)%b or (x+x*x//h)%b:
                continue
            y,z = (x+h)//b,(x+x*x//h)//b
            assert 4*x*y*z == p*y*z+x*(y+z)
            c,a = 4*y-1,4*z-1
            D,E,F = (c*a-1)//p,c*b-p,a*b-p
            assert p*D==c*a-1 and min(D,E,F)>0
            assert D*E==(c+1)**2 and D*F==(a+1)**2 and E*F==(b+p)**2
            solutions.append((a*b*c, x,y,z))
            if p==3361:
                for root in (c,a):
                    rate=Fraction(2*(root+1),root*b-p)
                    print('exit test', b, root, rate)
                    assert rate.denominator!=1 or rate.numerator%2==0
    print(p, len(solutions), min(solutions), p*p)


def exit_test(p):
    assert p % 840 == 1 and p % 23 == 7
    assert all(p % j for j in range(2,isqrt(p)+1))
    c,k,E=23,3,16
    b=(p+E)//c
    t=2*k*b-1
    N=b+p*t
    W=2*k*p+c+3
    D=W*W//E
    a=(1+p*D)//c
    assert pow(c,p//2,p)==p-1 and a%4==b%4==3
    assert c*a==1+p*D and c*b==p+E
    assert E*D==W*W and E*(a*b-p)==N*N
    assert c+1<=k*p and E*(2*(c+1)+k*E)<2*p-1
    for root in (a, (1+p*((c+1)**2//E))//c):
        xyz=((p+b)//4,p*(c+1)//4,p*(root+1)//4)
        success=sum(Fraction(1,x) for x in xyz)==Fraction(4,p)
        print('Pell',p,root,xyz,success)
        assert success == (root != a)


for p in (577,1009,3361):
    probe(p)
exit_test(29401)
