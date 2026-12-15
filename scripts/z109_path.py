"""Finite PATH checks at 51769: exact least orbit, complementary exit, fresh prefix."""
from fractions import Fraction
from math import gcd, isqrt

p = 51769
assert all(p % i for i in range(2, isqrt(p) + 1))


def label(x):
    return pow(-p, -1, 4*x)


def negative(x):
    return pow(x, (p-1)//2, p) == p-1


def solution(x, y, d, n):
    assert gcd(x, y) == 1 and negative(x*y)
    assert 4*d*x*y-p*(x+y) == n > 0 and d % n == 0
    slots = (d*x, d*y, p*d*x*y//n)
    assert all(t > 0 for t in slots)
    assert sum(Fraction(1, t) for t in slots) == Fraction(4, p)
    return slots


orbit = []
x = 1
while x not in orbit:
    orbit.append(x)
    x = -x % label(x)
    assert 0 < x < p
cycle = orbit[orbit.index(x):]
assert orbit == [1, 2, 5, 6, 17, 38, 73] and cycle == [6, 17, 38, 73]
print('orbit', orbit, 'back to', x)
exits = []
for i, x in enumerate(cycle):
    v = cycle[i-1]
    y = cycle[(i+1) % len(cycle)]
    z = cycle[(i+2) % len(cycle)]
    e = label(x)
    assert e == x+y and label(y) == y+z and (z-x) % 4 == 0
    h = (z-x)//4
    assert h % y and gcd(h, y) == gcd(y, (p*e+1)//(4*x))
    print(x, y, 'label', e, 'defect', h, 'opposite', negative(x*y))
    assert (p*x+1) % v == 0
    k = v*e
    if (p*x+1) % k == 0 and (p+k) % (4*x) == 0:
        partner = (p*x+1)//k
        print('complement', v, e, k, x, partner, solution(x, partner, (p+k)//(4*x), 1))
        exits.append((v, e, x, partner))
assert exits == [(73, 23, 6, 185)]

fresh = []
W = Fraction(0)
for y in range(2, 186):
    for x in range(1, y):
        if not negative(x*y):
            continue
        d = p*(x+y)//(4*x*y)+1
        n = 4*d*x*y-p*(x+y)
        assert 0 < d < p and n > 0
        w = Fraction(x, n)
        if w > W:
            W = w
            if fresh and fresh[-1][1] == y:
                fresh.pop()
            fresh.append((x, y, d, n))
assert fresh == [(15, 19, 1544, 14), (22, 23, 1151, 19), (31, 36, 777, 5), (89, 169, 222, 6)]
print('fresh through 185', fresh)
assert label(89) == label(169) == 43 and 89 + 169 == 6*43
print('paid fresh', solution(*fresh[-1]))
