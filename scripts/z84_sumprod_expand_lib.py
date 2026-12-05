"""z84 lane 6 (SUMPROD_EXPAND): dependency-free helpers.

Objects (notation of notes/z84/SUMPROD_EXPAND.md):
  n odd (usually a prime p), numerator M (4 or 8), x with k := M*x - n > 0.
  D(m)   = positive divisors of m.
  R(m,k) = { d mod k : d | m }  (set of residues).
  Type II at x : exists a,b | x  with a + b == 0 (mod k)   <=>  R(x,k) meets -R(x,k).
  full    at x : exists a,b | nx with a + b == 0 (mod k)   (n prime, n !| x).
"""
import math
import random

_SMALL = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41)
_MR_LIMIT = 3317044064679887385961981  # the 13 prime bases <= 41 are a deterministic test below this (Sorenson-Webster)


def is_prime(n):
    if n < 2:
        return False
    assert n < _MR_LIMIT, "is_prime: outside the deterministic range of the 13-base Miller-Rabin test"
    for q in _SMALL:
        if n % q == 0:
            return n == q
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in _SMALL:  # deterministic for n < _MR_LIMIT (R1 review: 12 bases stop at 318665857834031151167461)
        y = pow(a, d, n)
        if y in (1, n - 1):
            continue
        for _ in range(s - 1):
            y = y * y % n
            if y == n - 1:
                break
        else:
            return False
    return True


def _rho(n, rng):
    if n % 2 == 0:
        return 2
    while True:
        c = rng.randrange(1, n)
        y = rng.randrange(0, n)
        g, r, q, m = 1, 1, 1, 128
        while g == 1:
            x0 = y
            for _ in range(r):
                y = (y * y + c) % n
            k = 0
            while k < r and g == 1:
                ys = y
                for _ in range(min(m, r - k)):
                    y = (y * y + c) % n
                    q = q * abs(x0 - y) % n
                g = math.gcd(q, n)
                k += m
            r *= 2
        if g == n:
            g = 1
            while g == 1:
                ys = (ys * ys + c) % n
                g = math.gcd(abs(x0 - ys), n)
        if g != n:
            return g


def factor(n, _rng=random.Random(84)):
    """dict prime -> exponent."""
    f = {}
    for q in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97):
        while n % q == 0:
            f[q] = f.get(q, 0) + 1
            n //= q
    stack = [n] if n > 1 else []
    while stack:
        m = stack.pop()
        if m == 1:
            continue
        if is_prime(m):
            f[m] = f.get(m, 0) + 1
            continue
        r = math.isqrt(m)
        if r * r == m:
            stack += [r, r]
            continue
        d = _rho(m, _rng)
        stack += [d, m // d]
    return f


def divisors(f):
    ds = [1]
    for q, e in f.items():
        ds = [d * q**i for d in ds for i in range(e + 1)]
    return ds


def residues(f, k, extra=()):
    """R = {d mod k : d | prod q^e} times the subset products of `extra` (each used 0/1 times)."""
    R = {1 % k}
    for q, e in f.items():
        qq, pw, new = q % k, 1, set(R)
        for _ in range(e):
            pw = pw * qq % k
            new |= {r * pw % k for r in R}
        R = new
    for g in extra:
        R |= {r * g % k for r in R}
    return R


def hits(R, k):
    """True iff 0 in R + R (mod k)."""
    if k == 1:
        return True
    return any((k - r) % k in R for r in R)


def jacobi(a, n):
    assert n > 0 and n % 2 == 1
    a %= n
    t = 1
    while a:
        while a % 2 == 0:
            a //= 2
            if n % 8 in (3, 5):
                t = -t
        a, n = n, a
        if a % 4 == 3 and n % 4 == 3:
            t = -t
        a %= n
    return t if n == 1 else 0


def phi(k):
    r = k
    for q in factor(k):
        r -= r // q
    return r


def primes_upto(N):
    s = bytearray([1]) * (N + 1)
    s[0:2] = b"\0\0"
    for i in range(2, math.isqrt(N) + 1):
        if s[i]:
            s[i * i :: i] = bytearray(len(s[i * i :: i]))
    return [i for i in range(N + 1) if s[i]]


MORDELL = (1, 121, 169, 289, 361, 529)
STAR_ZERO_PRIMES = (409, 577, 5569, 9601, 23929, 83449, 102001, 329617, 712321, 1134241, 1724209, 1726201, 5212561, 8813281)
HARD_PRIMES = (2521, 3361, 21841, 76441, 183783601, 2238327841, 4367159449, 113035442521, 3153419441929, 3189177846574333650961)
