#!/usr/bin/env python3
"""z110 RISE: a rootless local search for P = b^2 + 4a^2 (notes/z110/RISE.md section 4, route C).

States: integer forms (a,b,c) with b^2 - 4ac = P, a > 0 > c (a finite set S(P), all classes of discriminant P).
Potential: |a + c|  (zero exactly at P = b^2 + 4a^2).
Moves:  mode 0: the four elementary SL2 substitutions that stay in S(P), and b -> -b;
        mode 1: also (a,c) -> (a/k, ck), (ak, c/k) for primes k;   mode 2: the same for every divisor k
        (a single transfer in one direction);   mode 3: every refactorization (a',c') with a'c' = ac.
Reports, for the primes P = 1 (4) below N, how many have a local minimum of the potential with a + c != 0.
Exact integers.  Usage: z110_rise_twosq.py [N=3000]
"""
import sys
from math import isqrt

def is_prime(m):
    if m < 2: return False
    i = 2
    while i * i <= m:
        if m % i == 0: return False
        i += 1
    return True

def divisors(n):
    ds = []; i = 1
    while i * i <= n:
        if n % i == 0:
            ds.append(i)
            if i * i != n: ds.append(n // i)
        i += 1
    return ds

def build(P):
    S = set()
    for b in range(-isqrt(P), isqrt(P) + 1):
        if (P - b * b) % 4: continue
        N = (P - b * b) // 4
        if N <= 0: continue
        for a in divisors(N):
            S.add((a, b, -(N // a)))
    return S

def nbrs(s, S, mode):
    a, b, c = s; out = [(a, -b, c)]
    for e in (1, -1):
        for t in ((a, b + 2 * e * a, a + e * b + c), (a + e * b + c, b + 2 * e * c, c)):
            if t in S:
                assert t[1] ** 2 - 4 * t[0] * t[2] == s[1] ** 2 - 4 * s[0] * s[2]
                out.append(t)
    if mode >= 1:
        for k in divisors(-a * c):
            if mode == 1 and not is_prime(k): continue
            if a % k == 0: out.append((a // k, b, c * k))
            if (-c) % k == 0: out.append((a * k, b, c // k))
    if mode >= 3:
        N = -a * c
        out.extend((k, b, -(N // k)) for k in divisors(N))
    return out

def spurious(P, mode):
    S = build(P)
    return sorted((s for s in S if s[0] + s[2] != 0 and
                   all(abs(t[0] + t[2]) >= abs(s[0] + s[2]) for t in nbrs(s, S, mode))),
                  key=lambda s: abs(s[0] + s[2]))

def main():
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 3000
    primes = [P for P in range(5, N, 4) if is_prime(P)]
    for mode in (0, 1, 2, 3):
        bad = [(P, spurious(P, mode)) for P in primes]
        nmin = sum(len(b) for P, b in bad)
        bad = [(P, b) for P, b in bad if b]
        print(f"mode {mode}: {len(primes)} primes P=1 (4) below {N}; {len(bad)} have a local minimum with a+c != 0 ({nmin} such minima);"
              f" first: " + "; ".join(f"P={P}: {b[0]}" for P, b in bad[:4]))

if __name__ == "__main__":
    main()
