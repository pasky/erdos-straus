#!/usr/bin/env python3
"""z110 RISE: sanity replay for the genus search Gamma' (notes/z110/RISE.md section 1; the note cites z108 COMPLEX for the proofs).

(G) at odd n: positive d,t,u,r with d odd, n+d=4tu, gcd(d,t)=1, r^2 = -t (mod d).
Checks, for every n = 1 (mod 4), 5 <= n < N:
  (a) n nonsquare  => a (G) witness with d < DMAX is found (only the largest least d is printed);
  (b) n a square   => no (G) witness with d < DMAX (the proof is the Jacobi computation in the note);
  (c) the first witness, and every witness with d < min(DMAX,200), has Jacobi symbol (t/n) = -1;
  (d) for prime n the Linnik-type recipe of the note (prime l = 3 (4), (l/n) = -1) yields a witness.
Exact integer arithmetic only.  Usage: z110_rise_gamma.py [N=4000] [DMAX=4000]
"""
import sys
from math import gcd, isqrt

def jacobi(a, n):
    assert n > 0 and n % 2 == 1
    a %= n; s = 1
    while a:
        while a % 2 == 0:
            a //= 2
            if n % 8 in (3, 5): s = -s
        a, n = n, a
        if a % 4 == 3 and n % 4 == 3: s = -s
        a %= n
    return s if n == 1 else 0

def is_prime(m):
    if m < 2: return False
    i = 2
    while i * i <= m:
        if m % i == 0: return False
        i += 1
    return True

def squares_mod(d):
    return {(x * x) % d for x in range(d)}

def witnesses(n, dmax, first_only=True):
    out = []
    for d in range(3, dmax, 4):          # n = 1 (4) forces d = 3 (4)
        m = (n + d) // 4
        sq = None
        t = 1
        while t <= m:
            if m % t == 0 and gcd(d, t) == 1:
                if sq is None: sq = squares_mod(d)
                if (-t) % d in sq:
                    out.append((d, t, m // t))
                    if first_only: return out
            t += 1
    return out

def recipe(p):
    """Witness for prime p = 1 (4) from the least prime l = 3 (4) with (l/p) = -1."""
    l = 3
    while not (is_prime(l) and jacobi(l, p) == -1 and p % l):
        l += 4
    rho = next(x for x in range(l) if (x * x + p) % l == 0)
    r = (rho * pow(2, -1, l)) % l
    if r % p == 0: r = l - r
    s = (l + 1) // 4
    d = (p + 4 * r * r) // l
    t = d * s - r * r
    assert (p + 4 * r * r) % l == 0 and d % 2 == 1 and p + d == 4 * t and gcd(d, t) == 1
    assert (r * r + t) % d == 0 and jacobi(t, p) == -1
    return l, d, t, 1, r

def main():
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 4000
    DMAX = int(sys.argv[2]) if len(sys.argv) > 2 else 4000
    nsq = nnon = npr = 0; maxd = (0, 0); maxl = (0, 0)
    for n in range(5, N, 4):
        k = isqrt(n)
        if k * k == n:
            assert not witnesses(n, DMAX), ("square with (G)", n)
            nsq += 1
            continue
        w = witnesses(n, DMAX)
        assert w, ("nonsquare without (G) below DMAX", n)
        d, t, u = w[0]
        assert jacobi(t, n) == -1, (n, d, t, u)
        for (d2, t2, u2) in witnesses(n, min(DMAX, 200), first_only=False):
            assert jacobi(t2, n) == -1, (n, d2, t2, u2)
        nnon += 1
        if d > maxd[0]: maxd = (d, n)
        if is_prime(n):
            l = recipe(n)[0]; npr += 1
            if l > maxl[0]: maxl = (l, n)
    print(f"n=1 (4), 5<=n<{N}: {nnon} nonsquares all have (G) with d<{DMAX} (largest least d = {maxd[0]} at n={maxd[1]});")
    print(f"  {nsq} squares have no (G) with d<{DMAX}; all witnesses have (t/n)=-1;")
    print(f"  {npr} primes: recipe witness verified (largest least l = {maxl[0]} at p={maxl[1]}).")

if __name__ == "__main__":
    main()
