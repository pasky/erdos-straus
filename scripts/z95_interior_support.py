"""Full p-free first-coordinate sweep at a single prime, independent of h cutoffs."""
from math import gcd, isqrt
from pathlib import Path


def square_divisors(x):
    ds = [1]
    for r in range(2, isqrt(x)+1):
        if x % r:
            continue
        v = 0
        while x % r == 0:
            x //= r
            v += 1
        ds = [d*r**e for e in range(2*v+1) for d in ds]
    if x > 1:
        ds = [d*x**e for e in range(3) for d in ds]
    return ds


p = 29761
assert all(p % i for i in range(2, isqrt(p)+1))
hits = []
for x in range(p//4+1, p//2+1):
    Q = 4*x-p
    for h in square_divisors(x):
        if (x+h) % Q:
            continue
        D = (p+4*h)//Q
        assert Q*D == p+4*h and D % 4 == 3 and ((D+1)//4)**2 % h == 0
        assert gcd(D, p*p-4) == 1
        hits.append((x, h, D))
print('p, mod 840, ordered hits:', p, p % 840, len(hits))
print('D:', sorted(D for x, h, D in hits))
for F in (11, 111):
    n = (F+1)//4
    assert pow(F, (p-1)//2, p) == p-1
    prices = sorted(((-4*h*pow(p, -1, F)) % F, h) for h in square_divisors(n))
    print('F, (e, h):', F, prices)


# Direct positive controls (delta, a, F); no claim of minimality.
controls = ((2, 1, 7), (2, 1, 231), (2, 1, 47), (2, 1, 519), (2, 1, 7),
            (2, 3, 791), (3, 5, 1319), (2, 1, 131847), (2, 1, 23),
            (2, 1, 7), (2, 1, 265263), (2, 1, 5223), (2, 1, 359487), (3, 7, 1175))
rows = Path('data/z58/screens/star_prime_zeros.txt').read_text().splitlines()
for p, (delta, a, F) in zip((int(x) for x in rows if x.isdigit()), controls, strict=True):
    C = (F+1)//(4*a)
    b = (p*delta+a)//F
    assert F == 4*C*a-1 and F*b == p*delta+a
    assert pow(F, (p-1)//2, p) == p-1 and C*a*a % delta == 0
    h = C*a*a//delta
    assert (p+4*h) % F == 0 and ((F+1)//4)**2 % h == 0
print('F4 small signed determinants:', len(controls))
