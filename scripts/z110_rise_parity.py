#!/usr/bin/env python3
"""z110 RISE: parity census of the solution counts of 4/p (notes/z110/RISE.md section 4, route P).

For every prime p = 1 (24), p < N, enumerate all unordered solutions x<=y<=z of 4/p = 1/x+1/y+1/z
(divisor search on (ky-N)(kz-N) = N^2, k = 4x-p, N = px) and print
   p  f  f_I  f_II  (f mod 2, f_I mod 2, f_II mod 2)  #solutions-with-two-equal-denominators
where f_I / f_II count solutions with exactly one / two denominators divisible by p.
Exact integers.  Usage: z110_rise_parity.py [N=3000]
"""
import sys
from collections import Counter

def is_prime(m):
    if m < 2: return False
    i = 2
    while i * i <= m:
        if m % i == 0: return False
        i += 1
    return True

def factor(m):
    f = {}; i = 2
    while i * i <= m:
        while m % i == 0:
            f[i] = f.get(i, 0) + 1; m //= i
        i += 1
    if m > 1: f[m] = f.get(m, 0) + 1
    return f

def divisors_of_square(m):
    ds = [1]
    for q, e in factor(m).items():
        ds = [d * q**j for d in ds for j in range(2 * e + 1)]
    return ds

def sols(p):
    S = set()
    for x in range(p // 4 + 1, 3 * p // 4 + 1):
        k = 4 * x - p; N = p * x; N2 = N * N
        for d in divisors_of_square(N):
            if d * d > N2: continue
            e = N2 // d
            if (d + N) % k == 0 and (e + N) % k == 0:
                y = (d + N) // k; z = (e + N) // k
                if y >= x:
                    assert 4 * x * y * z == p * (x * y + y * z + z * x)
                    S.add((x, y, z))
    return S

def main():
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 3000
    pat = Counter(); eq = 0
    for p in range(25, N, 24):
        if not is_prime(p): continue
        S = sols(p)
        m = [sum(1 for v in s if v % p == 0) for s in S]
        f1 = m.count(1); f2 = m.count(2)
        assert f1 + f2 == len(S)
        e = sum(1 for (x, y, z) in S if x == y or y == z)
        eq += e
        pat[(len(S) % 2, f1 % 2, f2 % 2)] += 1
        print(p, len(S), f1, f2, len(S) % 2, f1 % 2, f2 % 2, e)
    print("# parity patterns (f,f_I,f_II) mod 2 -> #primes:", dict(sorted(pat.items())))
    print("# solutions with two equal denominators:", eq)

if __name__ == "__main__":
    main()
