#!/usr/bin/env python3
"""z110 NOVA: replay of section 9 of notes/z110/NOVA.md (Lemma D: dyadic profile; Lemma E: mixed-sign Pell factorisations).

Usage: uv run --offline --no-project python scripts/z110_nova_extra.py [NMAX=600]
Exits non-zero on any mismatch; about 1 minute at the default.
  (D)  every solution x<=y<=z of 4/n, n odd, 3 <= n < NMAX: 2-adic valuations (a,b,b), a<b, v2(y'+z') = b-a
  (D') every solution of 4/131 has its least-valuation denominator odd  (so 8/131 = 2/x+1/y+1/z has near-hits)
  (G)  greedy near-hit 4/p = 1/x+1/y+2/(pxy), x=(p+3)/4, y=(p^2+3p+8)/12 odd, for primes p = 1 (24), p < 20000
  (E)  forward: all (c,t,g,F,U) with ct=p+g^2, cF^2-tU^2=1, cF=gU (2) found by search (primes p = 1 (4), p<2000, g<40, U<400)
       converse: all positive factorisations 1+4f^2p = A*A' (primes p = 1 (4), p<300, f<60) with f=FU, U odd>=1, gcd(F,U)=1,
                 A=A'=-1 (4F), A=A'=1 (U) come from such data
"""
import sys
from fractions import Fraction as Fr
from math import gcd, isqrt

def v2(n):
    v = 0
    while n % 2 == 0: n //= 2; v += 1
    return v

def is_prime(n):
    if n < 2: return False
    i = 2
    while i * i <= n:
        if n % i == 0: return False
        i += 1
    return True

def solutions(n):
    for x in range(n // 4 + 1, 3 * n // 4 + 1):
        num, den = 4 * x - n, n * x
        if num <= 0: continue
        y = max(x, den // num + 1)
        while num * y <= 2 * den:
            a, b = num * y - den, den * y
            if a > 0 and b % a == 0: yield x, y, b // a
            y += 1

def main():
    NMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 600
    nD = 0
    for n in range(3, NMAX, 2):
        for t in solutions(n):
            vs = sorted((v2(u), u) for u in t)
            (a, _), (b, y), (c, z) = vs
            assert a < b == c, ("D", n, t)
            assert v2((y >> b) + (z >> b)) == b - a, ("D sum", n, t)
            nD += 1
    n131 = 0
    for t in solutions(131):
        assert min(t, key=v2) % 2 == 1, ("D'", t); n131 += 1
    nG = 0
    for p in range(25, 20000, 24):
        if not is_prime(p): continue
        x, y = (p + 3) // 4, (p * p + 3 * p + 8) // 12
        assert (p + 3) % 4 == 0 and (p * p + 3 * p + 8) % 12 == 0 and x % 2 == 1 and y % 2 == 1
        assert Fr(4, p) == Fr(1, x) + Fr(1, y) + Fr(2, p * x * y); nG += 1
    nE = 0; seen = set()
    for p in range(5, 2000, 4):
        if not is_prime(p): continue
        for g in range(0, 40):
            D = p + g * g
            for c in range(1, D + 1):
                if D % c: continue
                t = D // c
                for U in range(1, 400):
                    v = 1 + t * U * U
                    if v % c: continue
                    F = isqrt(v // c)
                    if F * F * c != v: continue
                    if (c * F - g * U) % 2: continue
                    B, Dp = (c * F - g * U) // 2, (c * F + g * U) // 2
                    A, A2 = 4 * F * B - 1, 4 * F * Dp - 1
                    assert B >= 1 and A * A2 == 1 + 4 * (F * U) ** 2 * p, ("E", p, g, c, F, U)
                    assert (A - 1) % U == 0 and (A2 - 1) % U == 0
                    assert Fr(4, p) == Fr(U * U, B * Dp) + Fr(1, p * F * Dp) + Fr(1, p * F * B)
                    nE += 1
                    if p < 300 and F * U < 60 and U % 2 == 1 and gcd(F, U) == 1: seen.add((p, F, U, min(A, A2)))
    nC = 0
    for p in range(5, 300, 4):
        if not is_prime(p): continue
        for f in range(1, 60):
            N = 1 + 4 * f * f * p
            for A in range(1, isqrt(N) + 1):
                if N % A: continue
                A2 = N // A
                for U in range(1, f + 1, 2):
                    if f % U: continue
                    F = f // U
                    if gcd(F, U) != 1: continue
                    if (A + 1) % (4 * F) or (A2 + 1) % (4 * F) or (A - 1) % U or (A2 - 1) % U: continue
                    B, Dp = (A + 1) // (4 * F), (A2 + 1) // (4 * F)
                    assert (B + Dp) % F == 0 and (Dp - B) % U == 0
                    c, g = (B + Dp) // F, (Dp - B) // U
                    assert (c * F * F - 1) % (U * U) == 0
                    t = (c * F * F - 1) // (U * U)
                    assert c * t == p + g * g, ("converse", p, f, A)
                    if g < 40 and U < 400: assert (p, F, U, A) in seen, ("converse not found by the forward search", p, F, U, A)
                    nC += 1
    print(f"Lemma D on {nD} solutions (odd n < {NMAX}); 4/131: {n131} solutions, pivot always odd; greedy near-hits: {nG}")
    print(f"Lemma E forward instances: {nE}; converse factorisations: {nC}")
    print("ALL CHECKS PASSED")

if __name__ == "__main__":
    main()
