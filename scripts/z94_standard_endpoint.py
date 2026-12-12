"""Exact endpoint test at one ordinary prime and a numerator-8 control."""
from fractions import Fraction
from math import gcd
from sympy import divisors, isprime


def witnesses(m, p, x):
    """All ordered completions, no size truncation."""
    e, n = m*x-p, p*x
    assert e > 0 and gcd(e, n) == 1
    for d in divisors(n*n):
        if (d+n) % e == 0:
            y, z = (n+d)//e, (n+n*n//d)//e
            assert Fraction(m, p) == sum(Fraction(1, t) for t in (x, y, z))
            yield y, z


def check(m, p):
    assert isprime(p) and p % m == 1
    q = (p-1)//m
    endpoints = [q+h for h in divisors(q*q)]
    assert all(not list(witnesses(m, p, x)) for x in endpoints)
    print(m, p, len(endpoints), 'retained endpoints, no completion')


if __name__ == '__main__':
    check(8, 241)
    p = 11929129
    check(4, p)
    x, d = 2982290, 7455725
    e = 4*x-p
    a = (4*d-1)//e
    q = (a*p-1)//4
    y = q*x//d
    assert Fraction(a, q) == Fraction(1, x)+Fraction(1, y)
    assert Fraction(a, q) == Fraction(4, p)+Fraction(1, p*q)
    print('moving donor', a, q, x, y, 'completion', next(witnesses(4, p, x)))
