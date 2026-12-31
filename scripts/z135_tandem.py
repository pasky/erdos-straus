"""Finite guard of notes/z135/TANDEM.md §1. Standard library only.

uv run --offline --no-project python -B scripts/z135_tandem.py
"""
from collections import Counter, defaultdict
from math import gcd, isqrt


def divisors(n):
    for i in range(1, isqrt(n) + 1):
        if n % i == 0:
            yield i
            if i * i < n:
                yield n // i


def active_rows(p, full):
    # X payment direct; Y and S payments inverted, so no cutoff on Y's R.
    rows = set()
    for k in range(3, p, 4):
        x = (p + k) // 4
        for u in divisors(x):
            for t in divisors(x // u):
                a = x // (u * t)
                if (u + t) % k == 0:
                    rows.add(('X', k, x))
                    if full:
                        v = (u + t) // k
                        q = 4 * a * u * v - 1
                        if q < p:
                            assert q * t == u + p * v
                            rows.add(('S', q, a * u * v))
                if (p * u + t) % k == 0:
                    if full:
                        rows.add(('X', k, x))
                    v = (p * u + t) // k
                    q, rem = divmod(4 * a * u * u + 1, k)
                    assert rem == 0 and q % 4 == 3 and q * t == u + v
                    assert 4 * a * u * v == p * q + 1
                    rows.add(('Y', q, a * u * v))
    return sorted(rows)


def ratios(z, q, integral):
    # Numerator, denominator, cost and residue. Includes 1.
    for cost in divisors(z):
        for u in ((cost,) if integral else divisors(cost)):
            v = cost // u
            if gcd(u, v) == 1:
                yield u, v, cost, u * pow(v, -1, q) % q


def funded(z, q, integral):
    pool = list(ratios(z, q, integral))
    roots = defaultdict(list)
    for a, b, cost, val in pool:
        roots[-val * val % q].append((a, b, cost))
    for a, b, m, w in pool:
        candidates = [r for r in roots[w] if z % (m * r[2]) == 0]
        for i, (c, d, r) in enumerate(candidates):
            for e, f, s in candidates[i:]:
                if z % (m * r * s) == 0:
                    yield (a, b), (c, d), (e, f)


def prime_power(q):
    ell = min(d for d in divisors(q) if d > 1)
    while q % ell == 0:
        q //= ell
    return q == 1


def main():
    p = 2521
    assert set(divisors(p)) == {1, p}
    for face, q, n in active_rows(p, False):
        if not prime_power(q):
            print(face, q, n, 'multiple prime factors: skipped')
            continue
        integers = list(funded(n, q, True))
        # With rational M, taking the payment itself and r=s=1 is automatic.
        signed = [(m, r, s) for m, r, s in funded(n, q, False)
                  if (r, s) != ((1, 1), (1, 1))]
        print(face, q, n, 'integer:', integers, 'nontrivial rational:', signed)
        assert not integers
        if set(divisors(q)) == {1, q}:
            assert not signed

    p = 295201
    assert set(divisors(p)) == {1, p}
    rows = active_rows(p, True)
    counts = Counter()
    for face, q, n in rows:
        if not prime_power(q):
            continue
        counts[face] += 1
        z = n if face == 'Y' else p * n
        for m, r, s in funded(z, q, True):
            assert min(r[0], s[0]) == 1, (face, q, m, r, s)
        if face != 'S':
            for m, r, s in funded(n, q, False):
                if r != (1, 1) and s != (1, 1):
                    assert r == s, (face, q, m, r, s)
    print(p, 'rows:', len(rows), 'prime powers:', counts)


if __name__ == '__main__':
    main()
