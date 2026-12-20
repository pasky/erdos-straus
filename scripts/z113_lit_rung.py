"""Spot-check an external census claim: least rung r (r = 4A - p, A = (p+r)/4) such that
(pA)^2 has a divisor d == -pA (mod r), i.e. 4/p = 1/A + 1/y + 1/z with y,z integral.
Usage: z113_lit_rung.py p [p ...]   (prints p, isprime(p), p mod 840, least rung, A, an explicit triple)"""
import sys
from math import gcd
from sympy import factorint, isprime


def residues_of_divisors(fac, r):
    res = {1 % r}
    for q, e in fac.items():
        new = set()
        qq = [pow(q, k, r) for k in range(e + 1)]
        for x in res:
            for t in qq:
                new.add(x * t % r)
        res = new
    return res


def least_rung(p, rmax=10**4):
    r = (-p) % 4 or 4
    while r <= rmax:
        if (p + r) % 4 == 0:
            A = (p + r) // 4
            N = p * A
            fac = factorint(A)
            fac[p] = fac.get(p, 0) + 1
            fac2 = {q: 2 * e for q, e in fac.items()}
            if (-N) % r in residues_of_divisors(fac2, r):
                # explicit divisor: brute over divisors with that residue (small search via enumeration)
                divs = [1]
                for q, e in fac2.items():
                    divs = [d * q**k for d in divs for k in range(e + 1)]
                for d in sorted(divs):
                    if (d + N) % r == 0 and d <= N:
                        y, z = (N + d) // r, (N + N * N // d) // r
                        from fractions import Fraction as F
                        assert F(4, p) == F(1, A) + F(1, y) + F(1, z)
                        return r, A, (A, y, z)
                raise AssertionError('residue found but no divisor <= N')
        r += 4 if r >= 3 else 1
    return None


if __name__ == '__main__':
    for a in sys.argv[1:]:
        p = int(a)
        print(p, isprime(p), p % 840, *least_rung(p))
