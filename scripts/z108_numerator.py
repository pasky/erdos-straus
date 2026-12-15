"""Finite controls for notes/z108/NUMERATOR.md. No outside code or data needed."""
from fractions import Fraction
from math import gcd, isqrt
from pathlib import Path


SCREENS = Path(__file__).resolve().parents[1] / 'data/z58/screens'


def screen(name):
    return [int(s.split()[0]) for s in (SCREENS / (name + '.txt')).read_text().splitlines()
            if s and not s.startswith('#')]


def prime(p):
    return p > 1 and all(p % i for i in range(2, isqrt(p) + 1))


def square_divisors(n):
    ds, q = [1], 2
    while q*q <= n:
        t = 1
        while n % q == 0:
            n //= q
            t *= q*q
        if t > 1:
            old = ds.copy()
            while t > 1:
                ds.extend(t*d for d in old)
                t //= q
        q += 1
    if n > 1:
        ds += [n*d for d in ds] + [n*n*d for d in ds]
    return ds


def triples(m, p):
    """All sorted triples via the smallest denominator. Require prime p > m >= 4."""
    assert p > m >= 4 and prime(p)
    for x in range(p//m + 1, 3*p//m + 1):
        k, b = m*x - p, p*x
        for d in square_divisors(x):
            for f in (d, p*d, p*p*d):
                if f <= b and (b + f) % k == 0:
                    y, z = (b + f)//k, (b + b*b//f)//k
                    if x <= y:
                        assert y <= z and sum(Fraction(1, w) for w in (x, y, z)) == Fraction(m, p)
                        yield x, y, z


def probe(m, p):
    t = next(triples(m, p), None)
    print(m, p, t)
    return t


def nr(p):
    q = 2
    while q < p:
        if prime(q) and pow(q, (p-1)//2, p) == p-1:
            yield q
        q += 1


def profile_examples():
    # p ≡ 1 mod 840, −1 mod ell, close to the two signs.
    for ell, m in [(11, 4), (29, 5)]:
        p = next(p for p in range(841, 1_000_000, 840) if (p+1) % ell == 0 and prime(p))
        a, b = (ell+1)//m, (p+1)//ell
        t = (a*b, p*a*b, p*a)
        assert sum(Fraction(1, x) for x in t) == Fraction(m, p)
        print('source', ell, m, p, t)
        assert probe(9-m, p)  # forbidden polynomial propagation is NOT a zero


def main():
    # Full zeros vs the first working multiple (prime denominator only in the search).
    for m, p in [(8, 11), (8, 17), (8, 131), (8, 241), (12, 1873), (12, 2593)]:
        assert not probe(m, p)
        assert probe(4, p)
        assert probe(5, p)
    # Adjacent primes.
    for p in (127, 137, 239, 251):
        assert probe(8, p)
    for p in [193, 2521, 3361, *screen('star_prime_zeros')]:
        assert probe(5, p)
    # 4 and 8: the gcd fibre of 2. Also check T10 via the gcd itself.
    for p in (193, 409, 577, 2521, 3361):
        four = list(triples(4, p))
        eight = list(triples(8, p))
        assert [tuple(x//2 for x in t) for t in four if gcd(*t) % 2 == 0] == eight
        ds = sorted({gcd(*t) for t in four if sum(x % p == 0 for x in t) == 1})
        assert all(pow(d, p//2, p) == p-1 for d in ds)
        print('gcd', p, '4,8 counts', len(four), len(eight), 'I gcds', ds)
    # ct4 at 0b5819dc. Independent of its implementation.
    for p in (120121, 196081, 349801, 1672609):
        gen = nr(p)
        q1, q2 = next(gen), next(gen)
        assert not probe(4*q1, p)
        assert probe(4*q2, p)
    profile_examples()


if __name__ == '__main__':
    main()
