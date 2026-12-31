"""Finite checks for notes/z136/ODD.md. Python 3, no dependencies."""

from itertools import product
from math import gcd, isqrt


def prime(n):
    return n > 1 and all(n % d for d in range(2, isqrt(n) + 1))


def divisors(n):
    for d in range(1, isqrt(n) + 1):
        if n % d == 0:
            yield d
            if d * d != n:
                yield n // d


def supported(n, primes):
    for q in primes:
        while n % q == 0:
            n //= q
    return n == 1


def views():
    """List all paying *ratios* supported by the seed, up to inversion."""
    p = 12289
    old = (2, 13, 67, 97, p)
    assert all(map(prime, old)) and p % 840 == 529
    A, u, v, t, L = 134, 13, 97, 2, 55
    assert 4 * A * u * v == p * L + 1 and u + v == L * t
    rows = []
    # X, S: direct tests on the entire range, including the p-letter.
    for R in range(3, p, 4):
        for face, C in [('X', (p + R) // 4), ('S', (R + 1) // 4)]:
            for d in divisors(C):
                if not supported(d, old):
                    continue
                for cost in (d, d * p):
                    # Only factors of d need enumeration; attach p to the
                    # second factor when it occurs, avoiding a long loop.
                    for a in divisors(d):
                        b = cost // a
                        if cost == d and a >= b:
                            continue
                        if gcd(a, b) == 1 and (a + b) % R == 0:
                            rows.append((face, R, a, b))
    # Y: u < p/2, v < p^2 in primitive type I, L | u+v. No cap at L=p.
    smooth = [1]
    for q in old[:-1]:
        extra = []
        for n in smooth:
            while n * q < p * p:
                n *= q
                extra.append(n)
        smooth.extend(extra)
    for u in smooth:
        if 2 * u >= p:
            continue
        for v in smooth:
            if u >= v or gcd(u, v) != 1:
                continue
            for R in divisors(u + v):
                if R % 4 == 3 and (p * R + 1) % (4 * u * v) == 0:
                    rows.append(('Y', R, u, v))
    assert sorted(rows) == [('S', 535, 2, 67 * p),
                            ('X', 1647, 2, 13 * p), ('Y', 55, 13, 97)]
    for face, R, a, b in rows:
        Z = {'X': p * (p + R) // 4, 'Y': (p * R + 1) // 4,
             'S': p * (R + 1) // 4}[face]
        assert Z % (a * b) == 0 and supported(Z, old)
    print('supported views', sorted(rows))


def smooth_slots():
    """Exact small part of the profinite sieve; no giant CRT modulus."""
    limit = 2 ** 180
    count = tested = 0
    hits = []
    for i in range(181):
        for j in range(181):
            C = 2 ** i * 3 ** j
            if C > limit:
                break
            count += 1
            m = d = 4 * C - 1
            for q in (5, 23):
                while d % q == 0:
                    d //= q
            if d ** 3 > 20 * C ** 2:
                continue
            tested += 1
            for a, b in product(range(-i, i + 1), range(-j, j + 1)):
                W = 2 ** max(a, 0) * 3 ** max(b, 0)
                t = 2 ** max(-a, 0) * 3 ** max(-b, 0)
                # First allow every lift of 11 mod 23 (conservative),
                # then verify each survivor also passes the prescribed lift.
                if ((W + t) % d == 0 and (W + 6 * t) % gcd(m, 25) == 0
                        and (W + 11 * t) % gcd(m, 23) == 0):
                    assert (W + 11 * t) % gcd(m, 529) == 0
                    hits.append((C, W, t))
    assert hits == [(6, 1, 2)]
    print('smooth slots', count, 'after size filter', tested, 'hits', hits)


if __name__ == '__main__':
    views()
    smooth_slots()
