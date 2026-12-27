"""Small exact falsifiers for notes/z120/LIULIFT.md; standard library only."""
from fractions import Fraction
from math import gcd, isqrt


def prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n) + 1))


def square_divisors(x):
    factors, r = [1], 2
    while r * r <= x:
        v = 0
        while x % r == 0:
            x //= r
            v += 1
        if v:
            factors = [d * r**i for d in factors for i in range(2 * v + 1)]
        r += 1
    if x > 1:
        factors = [d * x**i for d in factors for i in range(3)]
    return factors


def equation(p, triple, numerator=4):
    assert all(x > 0 for x in triple)
    assert sum(Fraction(1, x) for x in triple) == Fraction(numerator, p)


def triples(p, numerator=4):
    # Least-denominator enumeration; p is prime, numerator >= 4, so x < p.
    hits = set()
    for x in range(p // numerator + 1, 3 * p // numerator + 1):
        t, b = numerator * x - p, p * x
        for w in square_divisors(x):
            for d in (w, p * w, p * p * w):
                if d > b or (d + b) % t:
                    continue
                y, z = (b + d) // t, (b + b * b // d) // t
                if y >= x:
                    equation(p, (x, y, z), numerator)
                    hits.add((x, y, z))
    return hits


def levels(p, triple):
    return tuple((Fraction(4, p) - Fraction(1, x)).numerator for x in triple)


def check(p, g, a, t, ell, s):
    assert all(prime(w) for w in (p, a, t, ell, s))
    assert p % 4 == 1 and pow(g, (p - 1) // 2, p) == p - 1
    assert a * a < t < ell < s and t % 4 == 3
    assert gcd(a, 2 * p * g * t) == 1 and s % (4 * g * a * a) == 1
    c, rem = divmod(p + t, 4 * g * a)
    assert rem == 0 and gcd(a, c) == 1 and c % ell
    A, n = a * ell, p * s * s
    h, rem = divmod(4 * g * A * A + 1, t)
    assert rem == 0 and (n + t) % (ell * ell)
    C, rem = divmod(n + t, 4 * g * A)
    assert rem == 0 and gcd(A, C) == 1
    B, rem = divmod(n * A + C, t)
    assert rem == 0
    x = g * A * C
    twist = (x, g * B * C, n * g * A * B)
    equation(n, twist)
    assert gcd(*twist) == g and gcd(twist[0] * twist[1], n) == 1
    assert levels(n, twist) == (t, (n * n + 4 * g * C * C) // t, h)
    scaled = {twist[2] // (s * s)}
    labels = set(levels(n, twist))
    if n % t == 1:
        other = (x, n * (x + g * A * A) // t, n * (x + g * C * C) // t)
        equation(n, other)
        assert all(y % n == 0 for y in other[1:])
        assert levels(n, other) == (t, (n + 4 * g * A * A) // t, (n + 4 * g * C * C) // t)
        labels.update(levels(n, other))
        scaled.update(y // (s * s) for y in other[1:])
    x0 = (p + t) // 4
    y0 = p * (x0 + p * g * A**2) // t
    z0 = Fraction(p * x0 * ell**2 + g * c**2, t * ell**2)
    equation(p, (x0, y0, z0))
    assert z0.denominator == ell**2 and (x0 * y0) % ell
    hits = triples(p)
    old = set().union(*(levels(p, w) for w in hits))
    retained = set().union(*hits) & scaled
    g_hit = any(gcd(*w) == g and sum(y % p == 0 for y in w) == 1 for w in hits)
    print(p, 'g', g, 'n-types', 'I+II' if n % t == 1 else 'I', 'solutions', len(hits),
          'old gcd', int(g_hit), 'levels retained', sorted(labels & old),
          'scaled slots retained', sorted(retained))


if __name__ == '__main__':
    for row in [(17, 6, 5, 103, 7753, 353631001), (241, 14, 3, 599, 21377, 72073),
                (409, 7, 3, 11, 23, 7057), (2521, 11, 3, 383, 6529, 5146494013),
                (2689, 13, 3, 3083, 6011, 167077), (3361, 11, 3, 71, 193, 16852177),
                (9769, 19, 3, 4139, 21727, 727777), (19441, 43, 3, 167, 26111, 351397)]:
        check(*row)
    for p in (131, 241):
        assert not triples(p, 8)
    print('numerator 8: no solutions at 131, 241')
