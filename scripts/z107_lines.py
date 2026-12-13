"""Finite pressure on prescribed-line commutator planes, not an ES census."""
from fractions import Fraction
from math import gcd, isqrt
from pathlib import Path


def divisors(n):
    for i in range(1, isqrt(n) + 1):
        if n % i == 0:
            yield i
            if i * i != n:
                yield n // i


def rows(p, k):
    assert p % 4 == 1 and k % 4 == 3
    if gcd(p, k) != 1:
        return
    x = (p + k) // 4
    for e in sorted(divisors(x)):
        m = x // e
        for n in range(1, k // 2 + 1):
            if (n * n + m) % k:
                continue
            r = (m - n * (k - n)) // k
            a, b, h = e * (n + r), e * (k - n + r), 2 * e * r
            assert a > 0 and b > 0 and 4*a*b - a - b + h - h*h == p*e
            exits = []
            for u in divisors(m):
                v = m // u
                if (u - n) % k or (u+v) % k:
                    continue
                f = (u+v) // k
                y, z = p*e*f*u, p*e*f*v
                assert Fraction(1, x) + Fraction(1, y) + Fraction(1, z) == Fraction(4, p)
                exits.append((u, v, f))
            yield e, n, r, exits


def first(p):
    seed = None
    for k in range(3, 128, 4):
        found = list(rows(p, k))
        if found and seed is None:
            seed = (k, found)
        wins = [(e, t) for e, _, _, hits in found for t in hits]
        if wins:
            return seed, (k, wins)
    return seed, None


if __name__ == '__main__':
    for p in (3361, 2521, 200041, 409, 577, 121, 4545, 241):
        print(p, first(p))
    assert all(first(j*j) == (None, None) for j in range(1, 40, 2))
    for name in ('star_prime_zeros', 'gstar_zeros', 'r8_zeros_1e10', 'composite_zeros_le8e6'):
        lines = (Path('data/z58/screens') / (name + '.txt')).read_text().splitlines()
        pp = [int(s.split()[0]) for s in lines if s and not s.startswith('#')]
        print(name, len(pp), 'first seeded k misses (k<=31):', end=' ')
        for p in pp:
            for k in range(3, 32, 4):
                found = list(rows(p, k))
                if found:
                    if not any(row[-1] for row in found):
                        print((p, k))
                        break
                    break
            if found and not any(row[-1] for row in found):
                break
        else:
            print('none found')
