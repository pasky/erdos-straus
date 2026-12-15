"""Finite stress of the two pole lifts in notes/z108/GEOM.md; no Vojta test."""

from math import gcd, isqrt
from pathlib import Path


SCREENS = Path('data/z58/screens')


def screen(name):
    return [int(s.split()[0]) for s in (SCREENS / name).read_text().splitlines()
            if s and not s.startswith('#')]


def divisors_of_square(x):
    d = 2
    divisors = [1]
    while d * d <= x:
        count = 0
        while x % d == 0:
            x //= d
            count += 1
        if count:
            divisors = [a * d**k for a in divisors for k in range(2 * count + 1)]
        d += 1
    if x > 1:
        divisors = [a * x**k for a in divisors for k in range(3)]
    return divisors


def first(h, p):
    # (kY-pX)(kZ-pX)=(pX)^2 for k=hX-p. X is the least denominator.
    for x in range(p // h + 1, 3 * p // h + 1):
        k, t = h * x - p, p * x
        for d in divisors_of_square(x):
            for v in (d, p*d, p*p*d):
                if v <= t and (v+t) % k == 0 and (t*t//v+t) % k == 0:
                    y, z = (v+t)//k, (t*t//v+t)//k
                    if x <= y:
                        return x, y, z
    return None


def verify(h, p, triple):
    x, y, z = triple
    assert h*x*y*z == p*(y*z+x*z+x*y)
    poles = [n for n in triple if n % p]
    finite = [n//p for n in triple if not n % p]
    assert all(n % p for n in finite)
    if len(poles) == 1:
        x, = poles
        for a, b in (finite, finite[::-1]):
            m = h*a-1
            D = m*x-a*p
            assert D > 0 and a*a % D == 0 and m % p
            for P in (p, p*(1+m), p*(1+2*m)):
                X, r = divmod(a*P+D, m)
                B, s = divmod((a*a//D)*P+a, m)
                assert not r and not s and X % p and B % p
                assert h*X*a*B == P*a*B+X*(a+B)
                if P == p:
                    assert (X, B) == (x, b)
        return 'II'
    x, y = poles
    z, = finite
    g = gcd(x, y)
    a, b = y//g, x//g
    k, r = divmod(h*z-1, p)
    assert not r and k % p and (a+b) % k == 0
    d, m = (a+b)//k, h*a*b
    assert m % p
    for P in (p, p*(1+m), p*(1+2*m)):
        e, r = divmod(k*P+1, m)
        X, Y, Z = e*d*b, e*d*a, e*a*b
        assert not r and X % p and Y % p and Z % p
        assert h*X*Y*Z == X*Y+P*(X+Y)*Z
        if P == p:
            assert (X, Y, Z) == (x, y, z)
    return 'I'


def small_primes():
    for p in range(5, 400):
        if all(p % d for d in range(2, isqrt(p)+1)):
            yield p


if __name__ == '__main__':
    for label, h, primes in (
        ('small4', 4, list(small_primes())), ('small8', 8, list(small_primes())),
        ('star', 4, screen('star_prime_zeros.txt')),
        ('gstar', 4, screen('gstar_zeros.txt')),
        ('r8', 8, screen('r8_zeros_1e10.txt')),
        ('extra', 4, [193, 2521, 3361, 66529, 11119687681])):
        misses = []
        kinds = []
        for p in primes:
            t = first(h, p)
            if t is None:
                misses.append(p)
            else:
                kinds.append(verify(h, p, t))
        print(label, 'prime inputs:', len(primes), 'I:', kinds.count('I'),
              'II:', kinds.count('II'), 'misses:', misses)
    for p in (131, 241):
        assert pow(p, 3, 7) == 6 and p % 7 != 6
        # Explicit one-pole approach to (7,1,0) on the wrong sequence j=3 mod 6.
        for j in (3, 9, 15):
            P = p**j
            X = (P+1)//7
            assert X % p and 8*X == P+X+1
        print('h=8, wrong phase:', p, 'passes at j=3,9,15')
