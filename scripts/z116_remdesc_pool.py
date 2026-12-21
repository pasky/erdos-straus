"""Finite arithmetic for REMDESC §15. This checks no prime-tuple conjecture.

Constant labels use exact Lucas-checked factors (from the singleton verifier)
and complete root lists, verified by the number of roots at prime powers.
Growing labels use coefficients only. Run with assertions enabled.
"""
from collections import Counter
from fractions import Fraction
from functools import lru_cache
from itertools import combinations
from math import gcd, isqrt, prod

from sympy import Rational, cancel, sqrt_mod

import z116_remdesc_private as orig
from z116_remdesc_singletons import divisors, factors

q, p = orig.q, orig.p
DIGITS = [(5, 4), (37, 4), (181, 4), (q, q-4*orig.r**2)]


def part(a, b):
    """Fixed part of a*p+b, all polynomials queried here nonzero locally."""
    h = abs(a+b)
    assert h
    for ell, z in DIGITS:
        while h % ell == 0:
            h //= ell
        value = abs(a*z+b)
        assert value
        while value % ell == 0:
            value //= ell
            h *= ell
    return h


def digit(t):
    ans = 1
    for ell, z in DIGITS:
        m = t
        while m % ell == 0:
            m //= ell
        if m != t:
            ans += m*((z-ans)*pow(m, -1, t//m) % (t//m))
    return ans % t


@lru_cache(maxsize=2000)
def roots(t, a):
    count = 1
    for ell, exponent in factors(t):
        x, v = a, 0
        while v < exponent and x % ell == 0:
            v += 1
            x //= ell
        if v == exponent:
            count *= ell**(v//2)
        elif v % 2 or pow(x, ell//2, ell) != 1:
            return ()
        else:
            count *= 2*ell**(v//2)
    assert count <= 100000
    values = tuple(map(int, sqrt_mod(a, t, all_roots=True)))
    assert len(set(values)) == len(values) == count
    assert all(0 <= r < t and (r*r-a) % t == 0 for r in values)
    return values


def test(t, a, b, cost, kind, e, g):
    """All positive x|cost with a*x²+b = 0 mod t."""
    if cost <= 0:
        return
    for residue in roots(t, -b*pow(a, -1, t) % t):
        if cost//t > 50000:
            xs = (x for x in divisors(cost) if x % t == residue)
        else:
            xs = (x for x in range(residue or t, cost+1, t) if cost % x == 0)
        for x in xs:
            yield kind, t, e, g, x


def constant(t):
    P = digit(t)
    A = (t+1)//4
    # II secondary: (G/t) = 1. Thus (p/t) must be negative.
    if t % q == 0:
        for g in divisors(A, True):
            for e in (0, 1):
                yield from test(t, 4*g, P, A//g-e, 'II sec', e, g)
    for kind, a, b in [('II', 1, t), ('I', t, 1)]:
        D, rem = divmod(part(a, b), 4)
        assert rem == 0 and gcd(D, t) == 1
        # G=g times the private prime in (p+t)/4, I secondary.
        if kind == 'II' and (not t % q or A % D):
            for g in divisors(D, True):
                C = D//g
                for e in (0, 1):
                    yield from test(t, P, C, C-e, 'I sec private', e, g)
        # Primary with G=g times private.
        if D >= t-1:
            for g in divisors(D, True):
                for e in (0, 1):
                    n = D//g-t*e
                    if n >= t-1:
                        for u in divisors(n):
                            if u*u < n and (u+n//u) % t == 0:
                                yield kind+' private', t, e, g, u
        if t % q and D % q:
            continue
        for g in divisors(D, True):
            if kind == 'II' and g % q == 0:
                for e in (0, 1):
                    C, rem = divmod(part(1, t-4*g*e), 4*g)
                    assert rem == 0
                    yield from test(t, 4*g, 1, C, 'I sec u', e, g)
                    yield from test(t, 4*g, (P-4*g*e)**2, C, 'I sec j', e, g)
            if (kind == 'II' and t % q == 0) != (g % q != 0):
                continue
            for e in (0, 1):
                C, rem = divmod(part(a, b-4*g*t*e), 4*g)
                assert rem == 0
                yield from test(t, 4*g, P if kind == 'II' else 1, C,
                                kind+' primary', e, g)


def affine(H, a, b, d):
    """For S=H(ap+b)/d with gcd(a,b)=1."""
    assert gcd(a, b) == 1 and a % 2 and b != 0
    if d % H or b < 0:
        return
    c = d//H
    # I-primary G linear: a*k²-b*k+c=0 has no integer k.
    disc = b*b-4*a*c
    assert disc < 0 or isqrt(disc)**2 != disc
    if (a+c) % b == 0:  # I-secondary G linear
        assert (c*digit(a)+b) % a
        assert not (isqrt(a)**2 == a and b > 1 and (b-1) % isqrt(a) == 0)
    if (b+c) % a == 0:  # II-secondary G linear
        assert (a*digit(b)+c) % b
        assert not (isqrt(b)**2 == b and a > 1 and (a-1) % isqrt(b) == 0)
    if a == 1 and b % 4 == 0:  # II-primary or II-secondary G,u fixed
        assert b == 4*orig.r**2 and d == q and H == 1


def quadratic(H, a, b, c, d):
    """For S=H(ap²+bp+c)/d. Return identity candidates only."""
    assert b*b >= 4*a*c
    disc = (H*b+d)**2-4*a*c*H*H
    if disc >= 0 and isqrt(disc)**2 == disc:
        for sign in (-1, 1):
            k, rem = divmod(H*b+d+sign*isqrt(disc), 2*H*a)
            if rem or k <= 0 or k % 4 != 3:
                continue
            ratio = Fraction(k*a*H, d)
            num, den = ratio.numerator, ratio.denominator
            if (isqrt(num)**2 == num and isqrt(den)**2 == den
                    and (num == den or isqrt(num)+1 == isqrt(den))):
                yield 'I', k, H, a, b, c, d
    if b % a or c % a or d % (a*H) or c < 0 or isqrt(c//a)**2 != c//a:
        return
    for ht in [isqrt(c//a), -isqrt(c//a)]:
        m = b//a+2*ht
        if m <= 0 or m % 4 or d % (a*H*m):
            continue
        t = d//(a*H*m)
        if t % 4 != 3 or ht % t:
            continue
        g = prod(x for x, e in factors(m//4) if e % 2)
        if ht//t in (-1, 4*g-1):
            yield 'II', t, g, ht//t, H, a, b, c, d


def main():
    sources = [Rational(orig.r), orig.v, orig.j]
    for t in (Rational(q), orig.z, orig.W):
        sources.extend((t, (t+1)/4, (p+t)/4, (p*t+1)/4))
    private = []
    N = 1
    for y in sources:
        if y.has(p):
            assert orig.valuation(y.subs(p, 1), 181) == orig.valuation(y.subs(p, 4), 181) == 0
            assert orig.poly(y).is_irreducible
            dy = orig.fixed(y)
            private.append(cancel(y/dy))
        else:
            dy = int(y)
        N *= dy
    print('fixed', N, factors(N))
    odds = [d for d in divisors(N) if d % 2]
    ts = [t for t in odds if t % 4 == 3]
    hits = [x for t in ts for x in constant(t)]
    print('constants', len(ts), hits)
    assert hits == [('II primary', 227, 1, 1, 34)]
    linear = [f for f in private if orig.poly(f).degree() == 1]
    quad = [f for f in private if orig.poly(f).degree() == 2]
    quad.extend(x*y for x, y in combinations(linear, 2))
    totals = Counter()
    hits = []
    for f in linear+quad:
        F = orig.poly(f)
        val = F.eval(1)
        assert val.q % 2 and val.p % 2
        d, numerator = F.clear_denoms(convert=True)
        d = int(d)
        coeffs = tuple(map(int, numerator.all_coeffs()))
        print('form', coeffs, '/', d)
        for H in odds:
            if (H*val.p - 3*val.q) % 4:
                continue
            if F.degree() == 1:
                assert H*val.p != -val.q
                affine(H, *coeffs, d)
                totals[1] += 1
            elif H*coeffs[0] <= 2*d:
                hits.extend(quadratic(H, *coeffs, d))
                totals[2] += 1
    print('growing', sorted(totals.items()), hits)
    assert hits == [('II', 227, 1, 3, 2525, 1, 3262, 463761, 2650361200)]


if __name__ == '__main__':
    main()
