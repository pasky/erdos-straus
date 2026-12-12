"""Probe the proposed small-volume supply by exhaustive Type II enumeration."""
from math import isqrt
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
    print(p, len(solutions), min(solutions), p*p)


for p in (577,1009,3361):
    probe(p)
