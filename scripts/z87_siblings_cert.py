"""Independent arithmetic checklist for the explicit z87 SIBLINGS trap.

No imports from rank search. SymPy supplies factor guesses only. Check both
orientations for each divisor; no pruning by square root, face or path length.
"""
from fractions import Fraction
from functools import cache
from math import gcd, prod
from sympy import factorint


@cache
def certify(n):
    assert n >= 2
    if n == 2:
        return
    # Full Lucas criterion via a separate order witness per prime power.
    for r in factors(n-1):
        a = 2
        while a < n:
            if pow(a, n-1, n) == 1 and gcd(n, pow(a, (n-1)//r, n)-1) == 1:
                break
            a += 1
        assert a < n


@cache
def factors(n):
    f = {int(r): int(e) for r, e in factorint(n).items()}
    assert all(r >= 2 and e > 0 for r, e in f.items())
    assert prod(r**e for r, e in f.items()) == n
    for r in f:
        certify(r)
    return f


def divisors(n, exponent=1):
    ds = [1]
    for r, e in factors(n).items():
        ds = [d*r**j for d in ds for j in range(e*exponent+1)]
    return ds


p = 152217035788476481
Q = 1569247791633779


def neg(y):
    assert y % p
    return pow(y, (p-1)//2, p) == p-1


def verify():
    certify(p)
    assert p % 840 in (1, 121, 169, 289, 361, 529)
    assert p == 97*Q-82 and next(i for i in range(1, 98) if neg(i)) == 97
    # Invariant: bounds at most these values, not the depth of a search.
    bounds = {97: p+2, 1: p+2, 2: p+2, 41: p+2, 82: p+2,
              1261: Q//82+1, Q: 2, 67*Q: 2}
    for y, cap in bounds.items():
        assert 1 <= y < p
        if y % 4 == 3:
            assert y == Q
            for B in (p*((p+y)//4), p*((y+1)//4), (p*y+1)//4):
                assert gcd(B, y) == 1
                ds = divisors(B, 2)
                assert all((d+B) % y for d in ds)
                print('face', factors(B), len(ds))
        if cap == 2:
            assert (p+y) % (y-1)
            continue
        pivots = []
        for a in sorted(divisors(p+y)):
            if a >= p or not neg(a*y):
                continue
            b = (p+y)//a
            t = b//y+1
            f = t*y-b
            pivots.append((a, t, f))
            if t >= cap:
                continue
            assert f != 1
            if t == 1:
                continue
            for d in divisors(f):
                if neg(d) or a*d >= p:
                    continue
                assert t <= bounds[a*d]
        print('row', y, factors(p+y), pivots)
    u, v, t = 3, 2201387, 23048656111
    assert p == t*u*v-u-v and (t*u-1) % 4 == 0
    m = (t*u-1)//4
    xyz = m*v, m*v*(t*v-1), p*m*(t*v-1)
    assert sum(Fraction(1, i) for i in xyz) == Fraction(4, p)
    print('outside word', xyz)


if __name__ == '__main__':
    verify()
