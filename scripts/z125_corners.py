"""Verify the two symmetric donors per row of data/z125/corners.tsv.

With --regenerate, reconstruct the table using the *paying* rows first.
This is a finite check on z84's 27 inputs, not an independent search for ES.
"""
import argparse
import csv
from math import gcd, isqrt
from pathlib import Path


TABLE = Path(__file__).resolve().parents[1] / 'data/z125/corners.tsv'


def matrix(word):
    a, b, c, d = 1, 0, 0, 1
    for i, n in enumerate(word):
        assert n > 0
        if i % 2:
            b, d = b - 2*n*a, d - 2*n*c
        else:
            a, c = a + 2*n*b, c + 2*n*d
    assert a*d - b*c == 1
    return a, b, c, d


def paired(p, f, g):
    a, b, c, d = matrix(f)
    A, B, C, D = matrix(g)
    return (c, d, p*a, p*b) == (p*B, A, p*D, C)


def divisors(n):
    for i in range(1, isqrt(n) + 1):
        if n % i == 0:
            yield i
            if i*i < n:
                yield n // i


def first_payment(p):
    for e in range(3, 120, 4):
        m = (p+e)//4
        residues = {a % e for a in divisors(m)}
        if any(-a % e in residues for a in residues):
            return e
    raise ValueError(f'no small successful window for {p}')


def check(p, e, f, g):
    assert p % 840 in (1, 121, 169, 289, 361, 529)
    assert all(p % i for i in range(2, isqrt(p) + 1))
    assert first_payment(p) == e
    m = (p+e)//4
    for word in (f, g):
        assert len(word) == 7 and paired(p, word, word[::-1])
        assert word[0]*word[-1] == m
        assert (word[0] + word[-1]) % e != 0
    u, s = f[0], f[-1]
    w, z = g[0], g[-1]
    assert u != w and (u+w) % e == (s+z) % e == 0
    v, t = (s+z)//e, (u+w)//e
    assert v != t and paired(p, (u, v, w), (s, t, z))
    x, y, b = m, p*(m//u)*t, p*(m//w)*t
    assert x % p and x < min(y, b) and y != b
    assert 4*x*y*b == p*(y*b + x*b + x*y)


def donor(p, e, u, s, limit, cap):
    # Solve the symmetry equation for the next-to-last power; see CORNERS §3.
    for a in range(-s % e, cap + 1, e):
        for i in range(1, limit + 1):
            for j in range(1, limit + 1):
                U = 4*i*j - 1
                for k in range(1, limit + 1):
                    B, V = U*k - i, 4*j*k - 1
                    den = 4*B*a - e*V
                    if den <= 0:
                        continue
                    d, rem = divmod(B*p + e*U*a - j*e*e, den)
                    if not rem and (d+u) % e == 0 and d > 0:
                        return u, (a+s)//e, i, j, k, (d+u)//e, s
    return None


def regenerate(p, e):
    m = (p+e)//4
    for limit, cap in ((8, 50), (17, 200), (36, 360)):
        pool = {}
        for u in divisors(m):
            if u not in pool:
                s = m//u
                f = donor(p, e, u, s, limit, cap)
                if f:
                    pool[u], pool[s] = f, f[::-1]
        for u in pool:
            for w in pool:
                if (u+w) % e == 0:
                    return pool[u], pool[w]
    raise ValueError(f'no donor pair for {p} at {e}')


def coverage(p, e):
    # Count an unordered pair once if the small-a search works in either orientation.
    m = (p+e)//4
    total = found = 0
    for u in divisors(m):
        s = m//u
        if u <= s:
            total += 1
            word = donor(p, e, u, s, 10, 900) or donor(p, e, s, u, 10, 900)
            if word:
                assert paired(p, word, word[::-1])
                found += 1
    return found, total


def mixed_controls():
    # The larger boxes used for these examples are NOT part of --coverage.
    p, e, m = 225289, 19, 56327
    words = [(1, 2966, 1, 1, 8, 144, 56327), (23, 129, 4, 1, 1, 4209, 2449),
             (31, 99, 71, 1, 117, 48, 1817), (79, 38, 1, 1, 3, 1205, 713)]
    assert 4*m-p == e
    for f in words:
        assert paired(p, f, f[::-1]) and f[0]*f[-1] == m
    assert {u for f in words for u in (f[0], f[-1])} == set(divisors(m))
    residues = {u % e for u in divisors(m)}
    assert not any(-a % e in residues for a in residues)
    t, rem = divmod(1 + 79*p, e)
    y, z = (m//79)*t, p*m*t
    assert not rem and y % p and 4*m*y*z == p*(y*z + m*z + m*y)

    p, e, m = 231961, 27, 57997
    f = (59, 65, 17, 39, 8, 5, 983)
    assert 4*m-p == e and f[0]*f[-1] == m and paired(p, f, f[::-1])
    assert len({pow(f[0], i, e) for i in range(18)}) == 18
    residues = {u % e for u in divisors(m)}
    assert residues == {1, 5, 11}
    assert all(-k*a % e not in residues for k in (1, p) for a in residues)


def trace_control():
    # OFFAXIS (1), (7) with n=1. K=11 is prime, so Div(K b²) = {1,K} Div(b) Div(b).
    p, K, h = 753001, 11, 1191
    assert p % 840 == 361 and all(p % i for i in range(2, isqrt(p) + 1))
    assert K*h*h == 15603291

    def inventory(b):
        ds = list(divisors(b))
        return {k*i*j for k in (1, K) for i in ds for j in ds}

    for x, r in ((10, 1717), (13, 1319)):
        y = h*r - x
        assert 4*K*x*y == p*h + r*r and gcd(r, h) == 1
        assert x <= y and 1 < r <= 2*K*h*x
        for a in (x, y):
            F = 4*K*r*a - p
            left = {s % F for s in inventory(a)}
            right = {(r*r*t*k) % F for t in inventory(r) for k in (1, pow(p, -1, F))}
            assert left.isdisjoint(right)
    m = (p+7)//4
    assert m == 76*2477 and (1+76) % 7 == (1+19*p) % 7 == 0


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--regenerate', action='store_true')
    parser.add_argument('--coverage', action='store_true', help='print bounded donor counts')
    args = parser.parse_args()
    mixed_controls()
    trace_control()
    seen = set()
    if args.coverage:
        print('p', 'e', 'pays', 'found', 'unordered_pairs', sep='\t')
    with TABLE.open() as stream:
        for row in csv.DictReader(stream, delimiter='\t'):
            p, e = int(row['p']), int(row['e'])
            assert p not in seen
            seen.add(p)
            f, g = (tuple(map(int, row[col].split(','))) for col in ('first', 'second'))
            check(p, e, f, g)
            if args.regenerate:
                assert regenerate(p, e) == (f, g)
            if args.coverage:
                for offset in range(3, e+1, 4):
                    print(p, offset, int(offset == e), *coverage(p, offset), sep='\t')
    assert len(seen) == 27
    if args.coverage:
        return
    print(f'{len(seen)} primes: symmetric threes, asymmetric ones and exact triples checked')
    if args.regenerate:
        print('All pairs regenerated')


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('run without -O: verification needs assertions')
    main()
