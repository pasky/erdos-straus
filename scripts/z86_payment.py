"""Finite arithmetic controls for notes/z86/PAYMENT.md; not a prefix census."""
from fractions import Fraction
from math import gcd, isqrt
from pathlib import Path


def prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n) + 1))


def factor(n):
    d = 2
    while d*d <= n:
        if n % d == 0:
            v = 0
            while n % d == 0:
                n //= d
                v += 1
            yield d, v
        d += 1 if d == 2 else 2
    if n > 1:
        yield n, 1


def verify(p, m, w):
    assert (p+m) % 4 == 0
    x = (p+m)//4
    y = p*x*(1+w)/m
    z = y/w
    assert y.denominator == 1 and min(x, y, z) > 0
    assert Fraction(1, x)+1/y+1/z == Fraction(4, p)
    return z.denominator


def dual(p, t, j, b, h):
    assert prime(p) and p % 840 == 1
    assert t % 4 == 2 and gcd(j, t*p) == 1 and b*h == (t*p)**2-t*p*j+j*j
    s, k = (t*p+b)//j, (b+j)//t
    assert prime(s) and s > 2*p and s*j == t*p+b and (s+1) % t == 0
    assert t*k == b+j and k % 4 == 0 and k % s
    m = b*((s+1)//t)
    assert k*s == p+m and (s**2-s+1) % b == 0
    assert verify(p, m, Fraction(s**3)) == s**2
    v = (h+j)//t
    assert t*v == h+j and v % 4 == 3 and (p+v) % (4*j) == 0
    x = (p+v)//4
    assert gcd(x//j, h) == gcd(3, h)
    if h in (1, 3):
        assert verify(p, v, Fraction(j, h)) == 1
        print('dual paid', p, s, h, v, x, f'{j}/{h}')
    else:
        assert gcd(p*x, v) == 1
        residues = {1}
        count = 1
        for l, a in factor(p*x):
            residues = {(r*pow(l, d, v)) % v for r in residues for d in range(2*a+1)}
            count *= 2*a+1
        assert (-p*x) % v not in residues
        print('dual missed', p, s, h, v, x, 'divisors', count)


def branches(n, a):
    """All sorted solutions of a/n via discriminant-free last-pair test."""
    for x in range(n//a+1, 3*n//a+1):
        for y in range(max(x, n*x//(a*x-n)+1), 2*n*x//(a*x-n)+1):
            f = a*x*y-n*(x+y)
            if n*x*y % f == 0:
                yield x, y, n*x*y//f


def main():
    # T1 and F2: these assertions test the local and the integral obstructions,
    # not a putative cap-zero numerator-eight positive statement.
    for m in range(3, 500, 4):
        A = (m+1)//4
        for l, _ in factor(A):
            assert all(pow(l, (t-1)//2, t) in (1, t-1) for t, _ in factor(m))
            sign = 1
            for t, v in factor(m):
                if pow(l, (t-1)//2, t) != 1 and v % 2:
                    sign = -sign
            assert sign == 1
    for n in (11, 17, 131, 241):
        assert not list(branches(n, 8))
    print('static Jacobi through 499, four numerator-eight controls OK')
    # A missing one-block test and an actual two-base split on one window.
    p, l, r = 5174401, 1013, 1277
    assert p % 840 == 1 and all(map(prime, (p, l, r))) and p+3 == 4*l*r
    assert (l*r) % 3 == p % 3 == 1 and verify(p, 3, Fraction(l)) == 1
    print('split', p, l, r)
    dual(51241, 10, 149, 262487681211, 1)
    dual(74761, 22, 1559, 900871508089, 3)
    dual(13441, 74, 15, 60961, 16228111)
    panel = Path(__file__).resolve().parents[1]/'data/z58/screens/star_prime_zeros.txt'
    ps = [int(x) for x in panel.read_text().splitlines() if x and not x.startswith('#')]
    for p in ps+[2521, 3361, 21841, 76441]:
        # Direct verification of (1) at small actual sides and all signed
        # monomials with one exposed letter; no all-window hit count.
        for m in range(3, min(p, 128), 4):
            for k, power in (((p+m)//4, 1), ((p*m+1)//4, 0)):
                for l, v in factor(k):
                    D = l**v
                    for j in (-1, 0, 1, 3):
                        for d in range(-v, v+3):
                            lhs = pow(k//D, j, m)*pow(l, d, m)
                            rhs = pow(p, j*power, m)*pow(4, -j, m)*pow(l, d-j*v, m)
                            assert (lhs-rhs) % m == 0
    print('moving identities', len(ps)+4, 'prime controls')


if __name__ == '__main__':
    main()
