"""One-engine exact examples and common-slot pressure tests for z120 MULTIPLIER."""

from array import array
from fractions import Fraction
from math import gcd, isqrt, prod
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


def certify(p, factors):
    # Full Lucas criterion, trial division on the prime factors of p-1.
    assert prod(factors) == p - 1
    for f in set(factors):
        assert prime(f) and any(pow(a, p - 1, p) == 1 and gcd(pow(a, (p - 1) // f, p) - 1, p) == 1
                                for a in range(2, 80))


def split(n, x, k, v, d):
    assert 4 * x * v == n * (v + k * x) and v * v % d == 0
    assert (d + v) % k == (v * v // d + v) % k == 0
    y, z = (d + v) // k, (v * v // d + v) // k
    assert 4 * x * y * z == n * (x * y + x * z + y * z)
    return (x, *sorted((y, z)))


def adaptive():
    # No indication of the second multiplier, its row, the correcting divisor or the winning branch.
    cases = [
        (389796898029557209, [2] * 3 + [3, 30962597, 524553461], False, 569, 19),
        (404957347859569, [2] * 4 + [3, 7, 233, 59447, 87013], False, 173, 2473),
        (35374027016430601, [2] * 3 + [3, 5, 5, 353777, 166649363], True, 569, 19),
        (966393649190881, [2] * 5 + [3] * 4 + [5, 74567411203], True, 173, 2473),
    ]
    q, s = 3675, 5
    for p, factors, direct, a, b in cases:
        certify(p, factors)
        assert p % 840 in (1, 121, 169, 289, 361, 529)
        Y = (p + q) // 4 if direct else (p * q + 1) // 4
        x = Y if direct else p * Y
        M = p if direct else 1
        v = M * Y
        assert Y % (a * b) == 0 and (a - b) % s**2 == (a + b) % (q // s**2) == 0
        g = Y // (a * b)
        ds = sorted(z for z in divisors_square(g) if g % z == 0)
        matches = []
        for r in ds:
            delta = r * pow(M, -1, q) % q
            if delta * delta % q != 1:
                continue
            t = isqrt(gcd(q, delta + 1))
            if t * t != gcd(q, delta + 1) or t == s or not prime(t) or q % (s * t)**2:
                continue
            L = q // (s * t)**2
            for c in ds:
                if c == 1 or r % c or any((c * c - a * a) % j or
                                          (c - a) % j and (c + a) % j for j in (L, s * s, t * t)):
                    continue
                for d in ds:
                    if d <= c or r % (c * d) or gcd(c, d) != 1:
                        continue
                    if (c - d) % t**2 or (c + d) % (q // t**2):
                        continue
                    for u, i, j in ((s, a, b), (t, c, d)):
                        lift = split(p * u * u, x * u * u, q // u**2, v, v * i // j)
                        if not direct:
                            assert gcd(p * u * u, lift[1] * lift[2]) == 1
                    gamma = g // r
                    good = []
                    for i in (a, b):
                        for j in (c, d):
                            for kind, div in [('ratio', v * j // i), ('product', M * M * gamma * i * j)]:
                                assert v * v % div == 0
                                if (div + v) % q == 0:
                                    good.append((kind, i, j, split(p, x, q, v, div)))
                    assert len(good) == 1
                    matches.append((t, c, d, r, gamma, *good[0]))
        assert matches
        # All full completions from a separate scan on the residual numerator and denominator.
        full = divisors_square(Y)
        if direct:
            full = [d * f for d in full for f in (1, p, p * p)]
        triples = [split(p, x, q, v, d) for d in full if d <= v and (d + v) % q == 0]
        assert len(triples) == 1 and all(t[-1] == triples[0] for t in matches)
        print('direct' if direct else 'inverse', p, 'matches', len(matches), matches[0], flush=True)


if __name__ == '__main__':
    examples()
    adaptive()
    panel()
