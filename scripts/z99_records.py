"""Exact all-budget records; see notes/z99/RECORDS.md. Standard library only."""
from fractions import Fraction
from math import gcd, isqrt


def donors(p, a, b):
    n = p*a + b
    return sorted(k for i in range(1, isqrt(n)+1) if n % i == 0
                  for k in {i, n//i} if k < p and (p-k) % (4*a*b) == 0)


def audit(p, all_lifts):
    assert p % 24 == 1 and p >= 73 and all(p % j for j in range(2, isqrt(p)+1))
    signs = [-1]*p
    signs[0] = 0
    for i in range(1, p):
        signs[i*i % p] = 1
    rows = []
    for d in range(1, p//2+2 if all_lifts else 2):
        for x in range(p//(4*d)+1, p//(2*d)+2):
            e = 4*d*x-p
            y = max(x, p*x//e+1)
            while signs[x]*signs[y % p] != -1:
                y += 1
            n = e*y-p*x
            rows.append((y, Fraction(n, x*y), x, d, n))
    best = None
    count = 0
    paid = []
    for y, gap, x, d, n in sorted(rows):
        if best is not None and best < gap:
            continue
        best = gap
        count += 1
        z, rem = divmod(p*d*x*y, n)
        if rem:
            continue
        assert Fraction(1, d*x)+Fraction(1, d*y)+Fraction(1, z) == Fraction(4, p)
        g = gcd(x, y)
        a, b, h = x//g, n//g, y//g
        assert n % g == 0 and d*g % b == 0 and (a+h) % b == 0
        assert (p*a+b) == (4*d*g*a-p)*h
        paid.append((x, y, d, n, donors(p, a, b), donors(p, h, b)))
    print(p, 'all' if all_lifts else 'd=1', count, 'paid', len(paid), paid)


if __name__ == '__main__':
    for p in (193, 409, 2521, 3361):
        for full in (False, True):
            audit(p, full)
