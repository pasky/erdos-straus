#!/usr/bin/env python3
"""Resolve the primes left without a witness by the CF engine (lines 'NOWIT p'): for each, find an II_1 witness
(b, A) with the independent Python engine (Miller-Rabin + Pollard rho on p+4b^2, all b with b(4b-2) <= p) and verify
the resulting solution with exact fractions.  Primes with no witness in the complete b-range are II_1 zeros."""
import sys
from fractions import Fraction as F
sys.path.insert(0, "scripts")
from z84_geom_lattice_probe import is_prime, divisors

def main(files):
    ps = sorted(set(int(l.split()[1]) for fn in files for l in open(fn) if l.startswith("NOWIT ")))
    zeros = []; maxb = 0
    for p in ps:
        assert is_prime(p)
        b = 1; hit = None
        while b * (4 * b - 2) <= p and hit is None:
            g = 4 * b
            for A in divisors(p + g * b):
                if (A + 1) % g == 0: hit = (b, A); break
            b += 1
        if hit is None:
            zeros.append(p); continue
        b, A = hit; f = (A + 1) // (4 * b); s = (p + 4 * b * b) // A; d = f * s - b
        assert d >= 1 and F(1, b * d) + F(1, p * b * f) + F(1, p * d * f) == F(4, p)
        maxb = max(maxb, b)
    print(f"resolve: {len(ps)} NOWIT primes; {len(ps) - len(zeros)} have a verified II_1 witness (largest least b = {maxb}); "
          f"II_1 zeros (complete b-range, no witness): {zeros}")

if __name__ == "__main__":
    main(sys.argv[1:])
