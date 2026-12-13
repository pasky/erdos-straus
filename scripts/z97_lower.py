"""Finite falsification tests for notes/z97/LOWER.md; standard library only."""
from collections import Counter
from math import gcd, isqrt
from pathlib import Path


SCREENS = Path('data/z58/screens')


def screen(stem):
    for row in (SCREENS / (stem + '.txt')).read_text().splitlines():
        if row and row[0] != '#':
            yield int(row.split()[0])


def jacobi(a, n):
    result = 1
    while a:
        a %= n
        if not a:
            break
        low = a & -a
        if (low.bit_length() - 1) % 2 and n % 8 in (3, 5):
            result = -result
        a //= low
        if a % 4 == n % 4 == 3:
            result = -result
        n, a = a, n
    return result if n == 1 else 0


def divs(n):
    for i in range(1, isqrt(n) + 1):
        if n % i == 0:
            yield i
            if i * i != n:
                yield n // i


def costs(p, m=4):
    # Ordered, sign filtered. Record each central pair also without aliases.
    raw, hist, sample = 0, Counter(), None
    B = isqrt(isqrt(p**3))
    for d in range(m - 1, p, m):
        if gcd(p, d) != 1:
            continue
        g = pow(d, -1, p)
        if g < d or g % m != m - 1:
            continue
        x, y = (d + 1) // m, (g + 1) // m
        C = (d * g - 1) // (m * p)
        assert C * p == m * x * y - x - y
        R = x * y % C
        if 2 * R > C:
            R -= C
        j = (x + y - m * R) // C
        assert j % m == -p % m and C * j + m * R == x + y
        if j <= 0 or 2 * R == C:
            continue
        k = gcd(x, y)
        if abs(R) > max(16, B) * k * k or jacobi(p, d) != -1:
            continue
        count = 1 if d == g else 2
        if not R:
            assert x * x % C == 0
            raw += count
            sample = sample or (d, g, j)
        allowed = [A for A in divs(k) if C % (A * A) == 0]
        for A in allowed:
            r = R // (A * A)
            assert r * A * A == R
            assert (j*d-p)*(j*g-p) == (p+j)**2 - m*m*A*A*p*j*r
            if abs(r) <= 16:
                if m == 4:
                    h = C // (A * A)
                    odd = h // (h & -h)
                    sign = jacobi(2, d) ** ((h & -h).bit_length() - 1)
                    assert ((x // A - y // A)**2 - 4*r*(4*A*A*r-1)) % h == 0
                    for term in (-r, 1 - 4*A*A*r):
                        if gcd(term, odd) == 1:
                            assert jacobi(term, odd) == sign
                hist[r] += count
            if 0 < abs(r) <= B:
                hist['broad'] += count
                if A == max(allowed):
                    hist['distinct'] += count
    return raw, hist, sample


def check_small():
    # Cross-check central counts through 4 v u w = p+j, c j = u+w.
    for p in range(5, 400, 4):
        expected = set()
        for v in range(1, p):
            for u in range(1, (p-1)//(4*v)+1):
                for w in range(1, (p-1)//(4*v)+1):
                    j = 4*v*u*w-p
                    if j <= 0 or (u+w) % j:
                        continue
                    c = (u+w)//j
                    d, g = 4*c*v*u-1, 4*c*v*w-1
                    if max(d,g) < p:
                        expected.add((d,g))
        assert costs(p)[0] == len(expected), p


def main():
    check_small()
    print('n m raw central shell1 shell4 shell16 broad distinct_broad B first(d,g,j)')
    for p in [9, 25, 121, 841, 10201, 4545, 105, 193, 2521, 3361,
              *screen('star_prime_zeros'), 17401609, 11, 17, 131, 241]:
        for m in ((4, 8) if p in (11, 17, 131, 241) else (4,)):
            raw, h, sample = costs(p, m)
            shells = [sum(v for r, v in h.items() if isinstance(r, int) and 0 < abs(r) <= B)
                      for B in (1, 4, 16)]
            print(p, m, raw, h[0], *shells, h['broad'], h['distinct'], isqrt(isqrt(p**3)),
                  sample, flush=True)


if __name__ == '__main__':
    main()
