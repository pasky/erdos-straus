"""Small exact checks for SEVENTEEN §§1–3. No orbit size extrapolation."""
from fractions import Fraction
from math import gcd, isqrt


def prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n) + 1))


def primitive(n):
    for a in range(1, isqrt(n) + 1):
        x = isqrt(n - a*a)
        if x*x + a*a == n and gcd(x, a) == 1:
            return x, a
    raise ValueError(n)


def payment(n):
    for h in range(2, 101):
        z = n + 4*h*h
        for k in range(1, isqrt(z) + 1):
            if z % k:
                continue
            for r in (k, z // k):
                f, rem = divmod(r + 1, 4*h)
                if rem or f < 2 or not prime(r):
                    continue
                d, rem = divmod(n*f + h, r)
                assert not rem and d > 0
                triple = (h*d, n*h*f, n*d*f)
                assert sum(Fraction(1, a) for a in triple) == Fraction(4, n)
                return h, r, f, triple
    raise ValueError(n)


for p in (2521, 6180049, 45361):
    assert prime(p) and p % 17 == 5 and p % 840 in (1, 121, 169, 289, 361, 529)
    v = (p + 12) // 17
    m = 3*v - 2
    assert 17*m == 3*p + 2
    print(p, primitive(v), primitive(m), payment(p))
