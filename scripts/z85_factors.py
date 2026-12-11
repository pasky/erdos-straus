"""Finite arithmetic checks for notes/z85/FACTORS.md (not used by the general proofs)."""
from fractions import Fraction
from math import isqrt
from pathlib import Path


def check(n, k, d):
    assert 0 < k <= 2*n and (n+k) % 4 == 0
    x = (n+k)//4
    h, rem = divmod(n+d, k)
    assert not rem and x % d == 0
    triple = x, h*x, h*n*x//d
    assert sum(Fraction(1, a) for a in triple) == Fraction(4, n)
    return triple


def carry(a, m):
    r = a*a+1
    assert a % 8 == 3 and m % 4 == 2 and m % r == 0
    n = m*m-r-1
    rows = [(m-a, 2), (m+1, r)]
    assert sum((n+k) % (4*d) == 0 for k, d in rows) == 1
    k, d = rows[m % 8 == 6]
    return n, k, check(n, k, d)


def divisors(n):
    return {d for i in range(1, isqrt(n)+1) if n % i == 0 for d in (i, n//i)}


def rival(m):
    p, k, triple = carry(3, m)
    assert p % 840 == 529 and len(divisors(p)) == 2
    other = 2*m-2-k
    r = {(d*e) % other for d in divisors((p+other)//4) for e in (1, p)}
    assert not r.intersection(-e % other for e in r)
    print('hit', p, k, triple, 'miss', other, sorted(r))


def main():
    for a in range(-101, 100, 8):
        for t in range(1, 201, 2):
            carry(a, (a*a+1)*t)
    for m in range(4, 10004):
        n = m*m-11
        if m % 2 or n % 5 == 0:
            continue  # scaling from 2 or 5
        if m % 4 == 0:
            x = (n+3)//4
            assert x % 2 == 0
            assert sum(Fraction(1, a) for a in (x, n*x, n*x//2)) == Fraction(4, n)
        elif n % 5 == 3:
            check(n, (n+2)//5, 2)
        else:
            carry(3, m)
    for m in (90, 510):
        rival(m)
    zeros = [int(s) for s in Path('data/z58/screens/star_prime_zeros.txt').read_text().splitlines()
             if s and s[0].isdigit()]
    panel = zeros + [105, 1465, 3865, 4545, 10305, 12145, 39361, 67425, 17401609,
                     11, 17, 131, 241, 1590284203561, 6955940568721, 193, 2521, 66529,
                     3361, 21841, 76441, 113035442521, 183783601, 2238327841, 4367159449,
                     3153419441929, 3189177846574333650961, 87481, 944329, 1915201,
                     5410441, 4071162211201, 152790772681]
    print('m^2-11 in panel:', [n for n in panel if isqrt(n+11)**2 == n+11])
    # All carry inputs have m = ceil(sqrt(n)); a may be signed.
    for n in panel:
        m = isqrt(n)+1
        a = isqrt(max(0, m*m-n-2))
        if m*m-n == a*a+2 and m % (a*a+1) == 0 and m % 4 == 2 and a % 8 in (3, 5):
            print('carry in panel:', carry(a if a % 8 == 3 else -a, m))
    print('OK')


if __name__ == '__main__':
    main()
