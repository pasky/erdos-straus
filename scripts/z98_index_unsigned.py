"""Exact real and wrapped mixed splits on the INDEX R2a controls."""
from fractions import Fraction
from sympy import divisors, isprime


def real(p, k):
    d = (p+k)//4
    for C in divisors(d*d):
        e, r = divmod(p*d+C, k)
        n, s = divmod(d*e, C)
        if r == s == 0 and e % p:
            assert Fraction(1, n)+Fraction(p, e)+Fraction(p, d) == 4
            yield d, e, n


def wrapped(p, k, sign):
    d = (p+k)//4
    for z in range(1 if sign == 1 else 3, k, 4):
        for i in divisors((p-sign*z)//4):
            if i*z >= k:
                continue
            e = (p-sign*z)//(4*i)
            C = k*e-z*d
            if C > 0 and d*e % C == 0:
                n = d*e//C
                assert Fraction(k, d) == Fraction(1, n)+abs(Fraction(p, e)-4*i)
                yield z, i, e, n


for p in (1201, 285121):
    assert isprime(p)
    k = 3
    while 12*p > 12*k*k+k**3:
        assert not list(wrapped(p, k, -1))
        assert not list(wrapped(p, k, 1))
        hit = next(real(p, k), None)
        if hit:
            print('real', p, k, hit)
            break
        k += 4
    else:
        print('no real through', p, k-4)
    for k in range(3, 500, 4):
        hit = next(real(p, k), None)
        if hit:
            print('first real', p, k, hit)
            break
print('wrong sign outside cut', next(wrapped(285121, 2159, -1)))
for k in (1199, 399, 79):
    p = 1201
    print('descent', k, list(real(p, k)), list(wrapped(p, k, 1)), list(wrapped(p, k, -1)))
