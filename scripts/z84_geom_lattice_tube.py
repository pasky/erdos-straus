#!/usr/bin/env python3
"""z84 GEOM_LATTICE: tube main-term calibration.
N1(p) = #{(b,A): 1<=b, b(4b-2)<=p, A | p+4b^2, A == -1 mod 4b}  (II_1 solutions, b<=d representative)
Compare with L(1,chi_{-4p}) * (log p)^2 on random primes p == 1 (4).
Also: overlap statistics of II_1 / I_q zeros by size bucket (from the dump of the C census)."""
import sys, random
from math import log
sys.path.insert(0, "scripts")
from z84_geom_lattice_probe import is_prime, divisors, L1, small_primes

def N1(p):
    c = 0; b = 1
    while b * (4 * b - 2) <= p:
        g = 4 * b
        c += sum(1 for A in divisors(p + g * b) if (A + 1) % g == 0)
        b += 1
    return c

def corr(x, y):
    n = len(x); mx = sum(x) / n; my = sum(y) / n
    sxy = sum((a - mx) * (b - my) for a, b in zip(x, y))
    sxx = sum((a - mx) ** 2 for a in x); syy = sum((b - my) ** 2 for b in y)
    return sxy / (sxx * syy) ** .5

def main():
    random.seed(84)
    pr = small_primes(20000)
    for lo, hi, n in ((10**5, 2 * 10**5, 250), (10**6, 2 * 10**6, 250), (10**7, 2 * 10**7, 120)):
        ps = []
        while len(ps) < n:
            m = random.randrange(lo, hi) | 1
            if m % 4 == 1 and is_prime(m): ps.append(m)
        cnt = [N1(p) for p in ps]
        l1 = [L1(p, pr) for p in ps]
        model = [l * log(p) ** 2 for l, p in zip(l1, ps)]
        kappa = sum(cnt) / sum(model)
        resid = [c - kappa * m for c, m in zip(cnt, model)]
        rms = (sum(r * r for r in resid) / n) ** .5
        print(f"[{lo},{hi}] n={n}: mean N1={sum(cnt)/n:.2f} min={min(cnt)} | corr(N1, L1)={corr(cnt, l1):.3f} "
              f"| kappa = sum N1 / sum L1*log^2 p = {kappa:.4f} | rms resid={rms:.2f} (Poisson sqrt(mean)={ (sum(cnt)/n)**.5:.2f})",
              flush=True)

if __name__ == "__main__":
    main()
