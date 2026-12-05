#!/usr/bin/env python3
"""Verify, with exact rational arithmetic, every I_q witness (x,b) printed by z84_geom_lattice_union.c,
and re-derive the II_1-zero status of each listed prime <= PMAX with an independent Python engine."""
import sys
from fractions import Fraction
sys.path.insert(0, "scripts")
from z84_geom_lattice_probe import is_prime, divisors, least_qnr

def main(fn, pmax):
    nw = nz = 0
    for line in open(fn):
        if not line.startswith("Z1 "): continue
        t = line.split()
        p = int(t[1]); kv = dict(s.split("=") for s in t[2:])
        q, ok, x, b = int(kv["q"]), int(kv["I_q"]), int(kv["x"]), int(kv["b"])
        assert is_prime(p) and p % 4 == 1 and least_qnr(p) == q, p
        if ok:
            m = 4 * x - p
            assert x % (q * b) == 0 and (4 * q * b * b + 1) % m == 0, p
            d = x // (q * b); k = (4 * q * b * b + 1) // m; tt = k * d - b
            assert tt >= 1
            assert Fraction(1, q * b * d) + Fraction(1, q * d * tt) + Fraction(1, p * q * b * tt) == Fraction(4, p), p
            nw += 1
        if p <= pmax:
            bb = 1; hit = False
            while bb * (4 * bb - 2) <= p and not hit:
                g = 4 * bb
                hit = any((A + 1) % g == 0 for A in divisors(p + g * bb)); bb += 1
            assert not hit, p
            nz += 1
    print(f"verified {nw} I_q witnesses exactly; re-derived II_1 = 0 at {nz} primes <= {pmax} (independent engine)")

if __name__ == "__main__":
    main(sys.argv[1], int(sys.argv[2]))
