"""Test the minimum positive charge and both full levels at 7681."""
from fractions import Fraction
from math import isqrt
from sympy import divisors, isprime


def witnesses(p, charge):
    for a in range(1, isqrt(p) + charge + 1):
        for y in divisors(p+4*a*a):
            if y % 4 != 3:
                continue
            b, r = divmod(p+charge*y, 4*a)
            if r or b < a or (a+b) % y:
                continue
            u = (a+b)//y
            x, z = 4*u*a-charge, 4*u*b-charge
            assert x*y == p+4*a*a and z*y == p+4*b*b
            assert x*z == 4*p*u*u+charge**2
            yield a, b, u, x, y, z


def level(p, k):
    assert k % 4 == 3
    for M in ((p+k)//4, (p*k+1)//4):
        s = {d % k for d in divisors(M)}
        if any(-d % k in s for d in s):
            return M
    return None


if __name__ == '__main__':
    p = 7681
    assert isprime(p) and p % 840 == 121
    for charge in (1, 5):
        rows = list(witnesses(p, charge))
        print(charge, rows)
        labels = {k for a, b, u, x, y, z in rows for k in (x, y, z, charge*y)}
        for k in sorted(labels):
            print('level', k, level(p, k))
    a, b, u, x, y, z = rows[0]
    d, t = 5, 1
    v, r = divmod((d*t*charge-u)*y-(d-1)*a, 4*a*d*t-1)
    assert r == 0 and 0 < v < b and (b-v) % d == 0
    M, c = a*(b-v), (b-v)//d
    assert a+c == t*(4*M-p)
    triple = M, p*d*t*a, p*d*t*c
    assert sum(Fraction(1, j) for j in triple) == Fraction(4, p)
    print('shift', v, 'pays', 4*M-p, triple)
    p = 225289
    assert isprime(p) and p % 840 in (1, 121, 169, 289, 361, 529)
    for charge in (1, 5):
        rows = list(witnesses(p, charge))
        print(p, charge, rows)
        for a, b, u, x, y, z in rows:
            assert all(level(p, k) is None for k in (x, y, z, charge*y))
            for i in (a, b):
                assert not any((f+1) % (4*charge*i) == 0
                               for f in divisors(p+4*charge*i*i))
    print('no synchronized or fixed-charge shift hits')
    for p in (225289, 285121):
        assert isprime(p) and p % 840 in (1, 121, 169, 289, 361, 529)
        assert not list(witnesses(p, 1))
        rows = list(witnesses(p, 5))
        hits = []
        for a, b, u, x, y, z in rows:
            assert all(level(p, k) is None for k in (x, y, z, 5*y))
            for i in (a, b):
                for c in range(1, (p+i)//(4*i-1)+1):
                    for k in divisors(i+c):
                        d, r = divmod(p+k, 4*i*c)
                        if not r:
                            hits.append((i, c, k, d))
        print('free shift', p, rows, hits)
        if p == 285121:
            for i in [end for row in rows for end in row[:2]]:
                count = 0
                for b in range(1, p*(i+1)//(4*i-1)+1):
                    for d in range(p//(4*i*b)+1, (p*(i+1)+b)//(4*i*b)+1):
                        k = 4*d*i*b-p
                        assert (p*i+b) % k != 0
                        count += 1
                print('Type I misses', i, count)
