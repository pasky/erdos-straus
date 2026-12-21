"""Finite side of REMDESC §14: all single cuts at a formal singleton.

SymPy is used only for small integer factoring, polynomial arithmetic and
irreducibility over Q. No prime tuple is assumed in these finite checks.
"""
from collections import Counter
from itertools import chain
from math import gcd, isqrt

from sympy import Poly, Rational, Symbol, cancel, divisors, isprime, mobius

p = Symbol('p')
q = 227
r = 34
A = (q + 1) // 4
z = (p + 4*r*r) / q
W = ((p-3*q)**2 + 4*r*r*p) / (4*r*r*q)
v = (p-3*q)/(4*r)
j = (z-3)/(4*r)
polyset = set()


def poly(y):
    return Poly(cancel(y), p, domain='QQ')


def fixed(y):
    # p tends to 1 off q,5,37; to 4 at 5,37. The arguments of this
    # function are all q-units on the progression, checked in main().
    n = abs(y.subs(p, 1))
    for ell in (5, 37, q):
        n /= Rational(ell) ** valuation(n, ell)
    for ell in (5, 37):
        n *= Rational(ell) ** valuation(y.subs(p, 4), ell)
    assert n.q == 1
    return int(n)


def valuation(y, ell):
    assert y != 0
    v = 0
    while y.p % ell == 0:
        y /= ell
        v += 1
    while y.q % ell == 0:
        y *= ell
        v -= 1
    return v


def include(y):
    f = poly(y)
    if f.degree() <= 0:
        return
    assert f.LC() > 0 and f.is_irreducible and f.eval(1)*f.eval(4) != 0, f
    polyset.add(f.monic())


def q_contacts():
    assert isprime(q) and 20*r == 3*q-1
    assert int(-4*r*r % q) == 143 and pow(143, (q-1)//2, q) == q-1
    include(p)
    out = []
    for g in divisors(A):
        if mobius(g) == 0:
            continue
        for e in range(2):
            # II primary: g fixed, one factor of (p+q)/(4g) - qe fixed.
            Y = (p+q)/(4*g) - q*e
            include(Y)
            print('primary', g, e, fixed(Y))
            for u in divisors(fixed(Y)):
                if (g*u*u-r*r) % q == 0:
                    out.append(('II primary', e, g, u))
            # II secondary: g fixed. I secondary: G=g times private.
            if A//g > e:
                for u in divisors(A//g-e):
                    if (g*u*u-r*r) % q == 0:
                        out.append(('II secondary', e, g, u))
                    if (4*r*r*u*u-A//g) % q == 0:
                        out.append(('I secondary', e, g, u))
    assert out == [('II primary', 1, 1, 34)], out
    print('q tests', out)


def residue(m):
    # Only called at moduli coprime to 5,37 and not divisible by q².
    assert gcd(m, 5*37) == 1
    if m % q:
        return 1
    assert m % (q*q)
    return 1 + (m//q) * (142 * pow(m//q, -1, q) % q)


def affine(s):
    d, f = poly(s).clear_denoms(convert=True)
    a, b = map(int, f.all_coeffs())
    d = int(d)
    assert gcd(a, b) == 1 and a % 2 == 1 and min(a, d) > 0
    if b < 0:
        assert cancel(s-v) == 0 and [h for h in divisors(-b) if h % 4 == 3] == [3, 227]
        print('negative affine', a, b, d)
        return
    if (a+d) % b == 0:  # I secondary at e=0 or e=1
        assert (d*residue(a)+b) % a
        assert not (isqrt(a)**2 == a and b > 1 and (b-1) % isqrt(a) == 0)
    if (b+d) % a == 0:
        assert (a*residue(b)+d) % b          # II secondary proportional
        assert not (isqrt(b)**2 == b and a > 1 and (a-1) % isqrt(b) == 0)
    # II primary, or secondary with the arm fixed.
    if a == 1 and b % 4 == 0:
        assert b == 4*r*r and mobius(r) and cancel(s-z) == 0
        assert (d+1) % (4*r) and (d-3) % (4*r)
    print('affine', a, b, d)


def quadratic(s):
    d, f = poly(s).clear_denoms(convert=True)
    a, b, c = map(int, f.all_coeffs())
    assert a == 1 and b > 0 and c > 0
    hits = []
    if isqrt(c)**2 == c:
        # II secondary necessary coefficient comparison, including both signs.
        for ht in [isqrt(c), -isqrt(c)]:
            if (b+2*ht) % 4 or b+2*ht <= 0 or int(d) % (b+2*ht):
                continue
            t = int(d) // (b+2*ht)
            if t % 4 != 3 or ht % t:
                continue
            for u in range(1, isqrt((b+2*ht)//4)+1):
                if (b+2*ht) % (4*u*u):
                    continue
                g = (b+2*ht)//(4*u*u)
                if mobius(g) and ht//t in (-1, 4*g-1):
                    hits.append((t, g, u, ht//t))
    assert hits == ([(q, 1, r, 3)] if cancel(s-W) == 0 else []), hits
    print('quadratic', b, c, int(d), hits)


def main():
    q_contacts()
    small = set()
    large = []
    require_units = []
    sources = [(t, (t+1)/4, (p+t)/4, (p*t+1)/4) for t in (Rational(q), z, W)]
    sources.append((Rational(r), v, j))
    for y in chain.from_iterable(sources):
        include(y)
        if not y.has(p):
            small.update(d for d in divisors(int(y)) if d % 4 == 3)
            continue
        require_units.append(y)
        y1 = y.subs(p, 1)
        a = fixed(y)
        print('funding', cancel(y), a)
        assert a % q and valuation(y1, 2) == valuation(Rational(a), 2)
        small.update(d for d in divisors(a) if d % 4 == 3)
        for d in divisors(a):
            if (y1/d).q % 2 and ((y1/d).p - 3*(y1/d).q) % 4 == 0:
                large.append(cancel(y/d))
    assert small == {3, 19, q}
    print('small', sorted(small))
    for s in sorted(small-{q}):
        for n in ((p+s)/4, (p*s+1)/4):
            include(n)
            assert ((s+1)//4) % fixed(n) == 0
            require_units.append(n)
    counts = Counter(poly(s).degree() for s in large)
    assert counts == {1: 14, 2: 12, 3: 2}
    print('degrees', sorted(counts.items()))
    for s in large:
        deg = poly(s).degree()
        if deg == 3:
            print('cubic', s)
            continue
        # All I contacts: the primary and secondary budgets. At an affine
        # II secondary also force a prime cofactor in the static budget.
        for n in ((p*s+1)/4, (p+s)/4):
            include(n)
            require_units.append(n)
        if deg == 1:
            include((s+1)/4)
            require_units.append((s+1)/4)
            affine(s)
        else:
            quadratic(s)
    for lam in range(1, q):
        value = q*lam-4*r*r
        if all(y.subs(p, value).p % q and y.subs(p, value).q % q for y in require_units):
            break
    else:
        raise AssertionError('no free q-digit')
    assert lam == 1 and len(polyset) == 80 and sum(f.degree() for f in polyset) == 132
    print('lambda', lam, 'private polynomials', len(polyset), 'degree sum',
          sum(f.degree() for f in polyset))


if __name__ == '__main__':
    main()
