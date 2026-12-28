"""One fixed reciprocal exchange. Exact Lucas checks; SymPy only proposes factors."""
from functools import cache
from math import gcd, prod
from sympy import factorint


@cache
def factors(n):
    fs = {int(l): int(e) for l, e in factorint(n).items()}
    assert all(l >= 2 and e >= 1 for l, e in fs.items())
    assert n == prod(l**e for l, e in fs.items())
    for l in fs:
        prime(l)
    return fs


@cache
def prime(n):
    assert n >= 2
    if n > 2:
        for l in factors(n - 1):
            assert any(pow(z, n - 1, n) == 1 and gcd(pow(z, (n - 1)//l, n) - 1, n) == 1
                       for z in range(2, 1024)), n


def check(b, m):
    values = {1}
    for l, e in factors(b).items():
        values = {a*pow(l, j, m) % m for a in values for j in range(-e, e + 1)}
    assert m - 1 not in values
    return len(values)


p, g, a, h = 8141704444441, 11, 3, 47
rows = [(384002051, 4589), (177432611, 6751)]
prime(p)
assert p % 840 == 1 and pow(11, (p-1)//2, p) == p-1
for (t, r), (_, s) in (rows, rows[::-1]):
    assert (p + t) % (4*g*a*r) == 0
    c = (p+t)//(4*g*a*r)
    assert gcd(a*r, c) == 1 and gcd(a*r*c, s) == 1
    assert len(factors(r)) == sum(factors(r).values()) == 2
    assert 4*g*(a*s)**2 + 1 == t*h
    print('t,R,C:', t, r, c)
for m in [h] + [t for t, _ in rows]:
    prime(m)
    assert m % 4 == 3 and m < p
    print('m,direct,static,inverse:', m, check(p*((p+m)//4), m), check(p*((m+1)//4), m),
          check((p*m+1)//4, m))
