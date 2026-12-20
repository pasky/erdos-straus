#!/usr/bin/env python3
"""z113 TRYHARD: small exact helpers (pure Python, no deps).

Normal forms used in notes/z113/TRYHARD.md (all elementary):
  Type II  <=> exist coprime a,c>=1 and a divisor Q of N=p*c+a with Q == -1 (mod 4ac)
  Type I   <=> exist coprime a,c>=1 and a divisor Q of N=p*c+a with Q == -p (mod 4ac)
  pivot form: x in (p/4, 3p/4], m=4x-p, exists D | (p x)^2 with D == -p x (mod m).
"""
import sys
from math import gcd, isqrt

HARD = (1, 121, 169, 289, 361, 529)


def is_prime(n):
    if n < 2:
        return False
    for q in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % q == 0:
            return n == q
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def factor(n):
    """trial division; fine for n < ~1e13."""
    f = {}
    for q in (2, 3, 5):
        while n % q == 0:
            f[q] = f.get(q, 0) + 1
            n //= q
    q = 7
    inc = (4, 2, 4, 2, 4, 6, 2, 6)
    i = 0
    while q * q <= n:
        while n % q == 0:
            f[q] = f.get(q, 0) + 1
            n //= q
        q += inc[i]
        i = (i + 1) & 7
    if n > 1:
        f[n] = f.get(n, 0) + 1
    return f


def divisors(n):
    ds = [1]
    for q, e in factor(n).items():
        ds = [d * q ** k for d in ds for k in range(e + 1)]
    return sorted(ds)


def legendre(a, p):
    a %= p
    if a == 0:
        return 0
    return 1 if pow(a, (p - 1) // 2, p) == 1 else -1


def least_qnr(p):
    q = 2
    while legendre(q, p) != -1:
        q += 1
    return q


def hard_primes(lo, hi):
    for n in range(lo + (1 - lo) % 24, hi, 24):
        if n % 840 in HARD and is_prime(n):
            yield n


def all_solutions(p, M=4):
    """all (x,y,z), x<=y<=z, with M/p = 1/x+1/y+1/z (exact, via the pivot form)."""
    out = set()
    x = p // M + 1
    while M * x <= 3 * p:
        m = M * x - p
        N = p * x
        g = gcd(m, N)
        m1, N1 = m // g, N // g
        # m1/N1 = 1/y+1/z  <=>  (m1 y - N1)(m1 z - N1) = N1^2
        fN = factor(N1)
        ds = [1]
        for q, e in fN.items():
            ds = [d * q ** k for d in ds for k in range(2 * e + 1)]
        N2 = N1 * N1
        for D in ds:
            if D * D > N2:
                continue
            if (D + N1) % m1 == 0 and (N2 // D + N1) % m1 == 0:
                y = (D + N1) // m1
                z = (N2 // D + N1) // m1
                if y >= x:
                    out.add((x, y, z))
        x += 1
    return sorted(out)


def classify(p, sol):
    """'I' if exactly one denominator divisible by p, 'II' if two, 'III' if three."""
    k = sum(1 for t in sol if t % p == 0)
    return {1: 'I', 2: 'II', 3: 'III'}.get(k, '?')


if __name__ == '__main__':
    p = int(sys.argv[1])
    M = int(sys.argv[2]) if len(sys.argv) > 2 else 4
    S = all_solutions(p, M)
    print(p, 'M=', M, 'n_solutions=', len(S), 'leastQNR=', least_qnr(p))
    for s in S:
        print(classify(p, s), s, [factor(t // (p if t % p == 0 else 1)) for t in s])
