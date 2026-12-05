#!/usr/bin/env python3
"""z84 lane 8 -- parity census of ES solution counts (Attack 1, step 0).

For numerator M in {4, 8} and odd n, enumerate ALL unordered solutions
    M/n = 1/x + 1/y + 1/z,  x <= y <= z,
via (m y - N)(m z - N) = N^2 with m = M x - n, N = n x, and report the parities of
  g      : number of unordered solutions
  T1,T2  : (n prime) unordered Type I (p | exactly one denominator) / Type II (p | two)
  T12    : T1 + T2 (= g at primes)
  P2     : Type II parameter count  #{(a,b,c,d): M abcd = a+b+pc, a<=b}  (gcd(a,b) not required: the coprime
           quadruple (a0,b0,c0,d0) contributes one quadruple (a0 j, b0 j, c0 j, d0/j^2) for every j^2 | d0)
  Rh     : (star) count #{(u,B,C): M uBC - u - B = p, u <= B}   (c = 1 slice, coprime quadruples)
For composite n only g and the counts T1, T2 of solutions of primitive Type I/II shape (n | exactly one / two
denominators, the others prime to n) are reported (P2 = Rh = -1).
Usage:  z84_egypt_descent_parity.py [PMAX] [M]
Output: table on stdout + summary of which columns have constant parity on primes p = 1 (4).
"""
import sys
from math import gcd
from sympy import factorint, isprime


def divisors_sq(fx):
    """divisors of N^2 given factorisation dict of N."""
    ds = [1]
    for q, e in fx.items():
        ds = [d * q**j for d in ds for j in range(2 * e + 1)]
    return ds


def solutions(n, M=4):
    """all unordered (x<=y<=z) with M/n = 1/x+1/y+1/z."""
    out = []
    fn = factorint(n)
    for x in range(n // M + 1, 3 * n // M + 1):
        m = M * x - n
        N = n * x
        f = dict(fn)
        for q, e in factorint(x).items():
            f[q] = f.get(q, 0) + e
        r = (-N) % m
        for d in divisors_sq(f):
            if d > N or d % m != r:
                continue
            y = (d + N) // m
            if y < x:
                continue
            if (N * N // d + N) % m:
                continue
            z = (N * N // d + N) // m
            assert M * x * y * z == n * (x * y + y * z + z * x)
            out.append((x, y, z))
    return out


def num_sq_divs(d):
    c = 1
    for q, e in factorint(d).items():
        c *= e // 2 + 1
    return c


def census(p, M=4):
    sols = solutions(p, M)
    g = len(sols)
    T1 = T2 = P2 = Rh = 0
    if not isprime(p):
        # composite n: only the T1-relevant fact is recorded -- solutions with gcd-primitive Type I/II shape
        # (n | exactly one / exactly two denominators, the others prime to n)
        for (x, y, z) in sols:
            k = sum(1 for t in (x, y, z) if t % p == 0)
            co = all(gcd(t, p) == 1 for t in (x, y, z) if t % p)
            if k == 1 and co:
                T1 += 1
            elif k == 2 and co:
                T2 += 1
        return dict(g=g, T1=T1, T2=T2, P2=-1, Rh=-1, T12=T1 + T2)
    for (x, y, z) in sols:
        k = sum(1 for t in (x, y, z) if t % p == 0)
        if k == 1:
            T1 += 1
        elif k == 2:
            T2 += 1
            # x not div by p; y = p*y', z = p*z'
            a_, b_, c_ = sorted((x, y, z), key=lambda t: (t % p == 0, t))
            yy, zz = b_ // p, c_ // p
            t0 = gcd(yy, zz)
            a0, b0 = yy // t0, zz // t0
            d0 = a_ // (a0 * b0)
            assert a0 * b0 * d0 == a_ and t0 % d0 == 0
            c0 = t0 // d0
            assert M * a0 * b0 * c0 * d0 == a0 + b0 + p * c0
            P2 += num_sq_divs(d0)
            # star slice: c = 1 among the fibre (a0 j, b0 j, c0 j, d0/j^2) -> impossible unless c0 = 1, j = 1
            if c0 == 1:
                Rh += 1
    return dict(g=g, T1=T1, T2=T2, P2=P2, Rh=Rh, T12=T1 + T2)


def main():
    PMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 1000
    M = int(sys.argv[2]) if len(sys.argv) > 2 else 4
    cols = ["g", "T1", "T2", "T12", "P2", "Rh"]
    print("# numerator", M)
    print("# n kind n%4 n%840 " + " ".join(cols))
    par = {c: {} for c in cols}
    for n in range(5, PMAX + 1, 2):
        sq = int(round(n**0.5)) ** 2 == n
        if not (isprime(n) or sq):
            continue
        if sq and n > 169 and PMAX <= 2000:
            pass
        c = census(n, M)
        kind = "P" if isprime(n) else "SQ"
        print(n, kind, n % 4, n % 840, " ".join(str(c[k]) for k in cols))
        if kind == "P":
            for k in cols:
                par[k].setdefault((n % 4, c[k] % 2), []).append(n)
    print("# --- parity summary on primes (class mod 4, parity) -> count, first few")
    for k in cols:
        for key in sorted(par[k]):
            v = par[k][key]
            print("#", k, key, len(v), v[:8])


if __name__ == "__main__":
    main()
