"""Census of 2-cycles {u,B} of the remainder map in the balanced block (Z53_HYP2CYCLE defs).
For prime p, U = floor(p^{1/4}); f(x) = unique y in (U,2U] with y == -p (mod x), or None.
N2 = #2-cycles {u,B} (f(u)=B, f(B)=u; uB | p+u+B automatic at primes); k=(p+u+B)//(uB);
N4 = #2-cycles with 4|k; N5 = #2-cycles in any of the five slices.
Model predictions (Z53_HYP2CYCLE Prop C): mean N2 ~ 0.365090, N4 ~ 0.073018, N5 ~ 0.274; N4/N5 -> 4/15.
Usage: python z118_twocycle_census.py BOUND OUT.csv
"""
import sys, csv
from math import isqrt

def primes_upto(n):
    sieve = bytearray([1]) * (n + 1)
    sieve[0:2] = b"\x00\x00"
    for i in range(2, isqrt(n) + 1):
        if sieve[i]:
            sieve[i*i::i] = b"\x00" * len(sieve[i*i::i])
    return [i for i in range(n + 1) if sieve[i]]

def f_map(p, U):
    # f[x] for x in (U, 2U]: unique y in (U, 2U] with y = -p mod x, else None
    f = {}
    for x in range(U + 1, 2 * U + 1):
        r = (-p) % x
        # smallest y in (U, 2U] congruent to r mod x
        y = r + ((U - r) // x + 1) * x
        if U < y <= 2 * U:
            f[x] = y
    return f

def counts(p):
    U = int(p ** 0.25)
    while (U + 1) ** 4 <= p: U += 1
    while U ** 4 > p: U -= 1
    f = f_map(p, U)
    N2 = N4 = N5 = 0
    seen = set()
    for u, B in f.items():
        if u in seen or u == B:
            continue
        if f.get(B) == u:
            seen.add(u); seen.add(B)
            k = (p + u + B) // (u * B)
            assert (p + u + B) % (u * B) == 0, (p, u, B)
            N2 += 1
            if k % 4 == 0: N4 += 1
            if k % 4 == 0 or u % 4 == 0 or B % 4 == 0 or (k * u) % 4 == 1 or (k * B) % 4 == 1:
                N5 += 1
    return U, N2, N4, N5

def main():
    bound, out = int(sys.argv[1]), sys.argv[2]
    ps = [p for p in primes_upto(bound) if p >= 5]
    with open(out, "w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["p", "U", "N2", "N4", "N5"])
        for p in ps:
            w.writerow((p, *counts(p)))
    print(f"wrote {len(ps)} rows to {out}")

if __name__ == "__main__":
    main()
