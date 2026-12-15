"""Finite arithmetic controls for notes/z108/NORM.md, not a test of H."""
from fractions import Fraction
from math import isqrt
from pathlib import Path


def prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n) + 1))


def divisors(n):
    for i in range(1, isqrt(n) + 1):
        if n % i == 0:
            yield i
            if i * i != n:
                yield n // i


def part(n, ell):
    assert n > 0
    u = 1
    while n % ell == 0:
        u *= ell
        n //= ell
    return u


def profile(mod, ell, theta):
    """theta at ell and 1 away from ell."""
    q = part(mod, ell)
    t = mod // q
    return (1 + t * ((theta - 1) * pow(t, -1, q) % q)) % mod


def obstruction(ell, theta, B, S):
    # Use the actual fixed parts, not the covering estimates of section 2.
    for n in range(1, B + 1):
        j = max(t for t in range(1, isqrt(n) + 1) if n % (t*t) == 0)
        mod = 4 * (n // j)
        p = profile(mod, ell, theta)
        C = 4*n + 1
        C0 = C // part(C, ell)
        # For N when ell does not divide the squarefree kernel, the character
        # argument handles the whole integer. Check the fixed part as well.
        rows = [(C, (-p,)),
                (C0 * part(theta**2 + 4*n, ell), (-p,)),
                (C0 * part(theta + 4*n, ell), (-1, -p)),
                (C0 * part(4*n*theta + 1, ell), (-1,))]
        for r, (base, targets) in enumerate(rows):
            for s in divisors(base):
                if any((s - t) % mod == 0 for t in targets):
                    return 'n', n, r, s
    for s in range(3, S + 1, 4):
        c = (s + 1) // 4
        D = c // part(c, ell) * part(theta + s, ell)
        p = profile(s, ell, theta)
        large = p * pow(4*D, -1, s) % s
        for z in divisors(D**2):
            for e in range(3):
                for b in range(3):
                    if (4 * z * large**e + p**b) % s == 0:
                        return 's', s, z, e, b
    return None


def controls():
    B, S, ell = 2048, 63, 103
    assert prime(ell)
    for theta in range(2, ell):
        if pow(theta, (ell-1)//2, ell) == ell-1 and not obstruction(ell, theta, B, S):
            print('finite fixed parts only:', ell, theta, B, S)
            break
    else:
        raise AssertionError('no surviving digit in the finite test')
    p = 7029961
    assert p % 840 == 1 and p % 19 == 18
    assert all(prime(i) for i in [p, (p+3)//4, (3*p+1)//4])
    assert next(t for t in range(2, p) if pow(t, (p-1)//2, p) == p-1) == 19
    s, q, r = 39, 19, 20
    W = (p+s)//(4*q)
    assert W*4*q == p+s and W**2 % r == 0 and (4*q*r+1) % s == 0
    a, D, A = 2, 5*q, W//10
    z = A*((4*a*a*D+1)//s)-a
    den = (A*a*D, A*z*D, p*a*z*D)
    assert sum(Fraction(1, x) for x in den) == Fraction(4, p)
    print('involution trap:', p, W, den)


def screens():
    root = Path(__file__).resolve().parents[1] / 'data/z58/screens'
    for filename in ['star_prime_zeros', 'gstar_zeros', 'r8_zeros_1e10', 'composite_zeros_le8e6']:
        values = [int(line.split()[0]) for line in (root / (filename+'.txt')).read_text().splitlines()
                  if line and not line.startswith('#')]
        hard = [p for p in values if p % 840 in (1, 121, 169, 289, 361, 529) and prime(p)]
        for p in hard:
            ell = next(i for i in range(2, p) if pow(i, (p-1)//2, p) == p-1)
            assert prime(ell) and pow(-5, (p-1)//2, p) == 1
            for b in (1, 3):
                h = isqrt(4+5*b*b)
                assert pow(2*(2+h), (p-1)//2, p) == 1
        print(filename, len(values), 'hard primes', len(hard))


if __name__ == '__main__':
    controls()
    screens()
