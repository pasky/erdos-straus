"""Small exact checks for ADD §9. No external dependencies."""

from math import isqrt, log
from pathlib import Path


SCREENS = Path('data/z58/screens')


def prime(n):
    return n >= 2 and (n == 2 or (n % 2 == 1 and all(n % d for d in range(3, isqrt(n)+1, 2))))


def complete(p, x, factors):
    """Solve d/(px) = 1/y + 1/z via (dy-px)(dz-px) = (px)^2."""
    d, w = 4*x-p, p*x
    if d <= 0:
        return None
    # Factors may repeat; the list is a multiset.
    divisors = [1]
    for t in (p, *factors):
        divisors = [a*b for a in divisors for b in (1, t, t*t)]
    assert max(divisors) == w*w
    for a in divisors:
        b = w*w//a
        if (w+a) % d == (w+b) % d == 0:
            y, z = (w+a)//d, (w+b)//d
            assert 4*x*y*z == p*(y*z+x*z+x*y)
            return x, y, z
    return None


def first_pair(p):
    for a in range(3, (p+1)//2+1, 2):
        b = p+1-a
        if prime(a) and prime(b):
            return a, b
    raise AssertionError(p)


for name in ('star_prime_zeros', 'gstar_zeros', 'r8_zeros_1e10', 'composite_zeros_le8e6'):
    rows = (SCREENS/(name+'.txt')).read_text().splitlines()
    ns = [int(s.split()[0]) for s in rows if s and not s.startswith('#')]
    tested = 0
    for n in ns:
        a, b = first_pair(n)
        if n % 24 == 1 and prime(n):
            assert all(complete(n, x, [x]) is None for x in (a, b))
            tested += 1
    print(name, len(ns), 'first pairs;', tested, 'in scope')

for p in (193, 2521, 3361, 66529, 5101441):
    pair = first_pair(p)
    assert prime(p) and p % 24 == 1
    assert all(complete(p, x, [x]) is None for x in pair)
    print(p, pair)

# Seek a genuine exception to 'none', rather than to the upper bound in §6.
for p in range(25, 100000, 24):
    if not prime(p):
        continue
    for m in (5, 7, 11, 13, 17, 19, 23):
        if (p+1) % m:
            if not (log(p+1)**.15 < log(m) <= 2*log(p+1)**.15):
                continue
            for q in range(max(m+2, (p//(4*m)+1) | 1), p//m+1, 2):
                x = m*q
                if prime(q) and prime(p+1-x):
                    triple = complete(p, x, [m, q])
                    if triple:
                        print('marked hit:', p, p+1-x, m, q, triple)
                        raise SystemExit
raise AssertionError('no marked hit in box')
