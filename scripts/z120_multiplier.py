"""One-engine exact examples and common-slot pressure tests for z120 MULTIPLIER."""

from array import array
from fractions import Fraction
from math import gcd, isqrt
from pathlib import Path


def prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n) + 1))


def divisors_square(n, sieve=None):
    ds = [1]
    r = 2
    while n > 1:
        if sieve is not None:
            r = sieve[n] or n
        else:
            while r * r <= n and n % r:
                r = 3 if r == 2 else r + 2
            if r * r > n:
                r = n
        k = 0
        while n % r == 0:
            n //= r
            k += 1
        ds += [d * f for f in (r**j for j in range(1, 2 * k + 1)) for d in ds]
    return ds


def inverse(q, p, s):
    """All unordered clean pairs through n*Z via complementary factors of Z²."""
    assert q % 4 == 3 and q % (s * s) == 0 and p % 4 == 1
    Z = (p * q + 1) // 4
    n = p * s * s
    k = q // (s * s)
    results = {}
    for d in divisors_square(Z):
        if d > Z or (d + Z) % k or (Z * Z // d + Z) % k:
            continue
        x = (d + Z) // k
        y = (Z * Z // d + Z) // k
        assert x <= y and k * x * y == Z * (x + y)
        if gcd(n, x * y) != 1:
            continue
        u = gcd(x, y)
        a, b = x // u, y // u
        g = gcd(u, n * Z)
        assert Z == g * a * b and (a + b) * g == u * k
        assert (g, a, b) not in results
        results[g, a, b] = [Fraction(s * s, x), Fraction(s * s, y), Fraction(1, p * Z)]
        assert sum(results[g, a, b]) == Fraction(4, p)
    return results


def examples():
    for p, s, t, l in [(384874729, 5, 7, 3), (81001, 3, 5, 11)]:
        assert all(map(prime, (p, s, t, l))) and p % 840 in (1, 121, 169, 289, 361, 529)
        q = l * s**2 * t**2
        Z = (p * q + 1) // 4
        hits = {d: inverse(q, p, d) for d in (1, s, t, s * t)}
        print('p, q, Z:', p, q, Z, {d: sorted(h) for d, h in hits.items()})
        if p == 81001:
            assert all(len(hits[d]) == int(d != 1) for d in hits)
            assert all(pow(p, (r - 1) // 2, r) == (r - 1 if r == 11 else 1) for r in (3, 5, 7, 11))
        else:
            g, a, h, b = 257, 1, 29, 883
            assert Z % (g * a * b) == 0 and (a - b) % (q // s**2) == (g * a - h * b) % (s**2) == 0
            A = hits[s][g, a, Z // (g * a)]
            B = hits[t][h, b, Z // (h * b)]
            T = hits[1][g * a * b, 1, Z // (g * a * b)]
            assert len(hits[1]) == 1
            w = (T[0] - B[0]) / (A[0] - B[0])
            assert 0 < w < 1 and all(w * u + (1 - w) * v == z for u, v, z in zip(A, B, T))
            print('weight:', w, 'output:', [1 / z for z in T])


def levels(p, sieve):
    """All Type I triples at p; x is the smaller p-free coordinate."""
    result = []
    for x in range(p // 4 + 1, p // 2 + 1):
        f = 4 * x - p
        for d in divisors_square(x, sieve):
            if (4 * d + 1) % f:
                continue
            q = (4 * d + 1) // f
            Z = (p * q + 1) // 4
            assert p * q + 1 == 4 * Z and x * Z % d == 0
            y = x * Z // d
            if x <= y:
                assert gcd(x * y * Z, p) == 1 and 4 * x * y * Z == p * Z * (x + y) + x * y
                result.append(q)
    return sorted(result)


def panel():
    root = Path(__file__).resolve().parents[1]
    path = root / 'data/z58/screens/star_prime_zeros.txt'
    ps = sorted([int(s) for s in path.read_text().splitlines() if s and not s.startswith('#')] + [2521, 3361])
    # One array of 32-bit entries (~18 MB on the given panel), short lists per x.
    maximum = max(ps) // 2
    assert maximum < 5_000_000
    sieve = array('I', [0]) * (maximum + 1)
    for i in range(2, isqrt(maximum) + 1):
        if not sieve[i]:
            for k in range(i * i, maximum + 1, i):
                sieve[k] = i
    for p in ps:
        assert prime(p)
        qs = levels(p, sieve)
        candidates = []
        for q in set(qs):
            ss = [s for s in range(3, isqrt(q) + 1, 2) if q % (s * s) == 0 and prime(s)]
            if len(ss) >= 2:
                rest = q
                for s in ss:
                    rest //= s * s
                assert len(ss) == 2 and all(rest % (s * s) for s in ss)
                counts = [len(inverse(q, p, s)) for s in ss]
                candidates.append((q, ss, counts))
        print('p, #I, #levels, square pairs:', p, len(qs), len(set(qs)), sorted(candidates),
              qs if p in (2521, 3361) else '', flush=True)


if __name__ == '__main__':
    examples()
    panel()
