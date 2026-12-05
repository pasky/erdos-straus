#!/usr/bin/env python3
"""Summarise output of z84_geom_lattice_cond.c (lines: p N1 E): calibration of N1 against the conditional predictor E."""
import sys, math
d = [(int(a), int(b), float(c)) for a, b, c in (l.split() for l in open(sys.argv[1]))]
n = len(d); mN = sum(x[1] for x in d) / n; mE = sum(x[2] for x in d) / n
cx = sum((x[1] - mN) * (x[2] - mE) for x in d) / math.sqrt(sum((x[1] - mN) ** 2 for x in d) * sum((x[2] - mE) ** 2 for x in d))
print(f"n={n} mean N1={mN:.2f} mean E={mE:.2f} corr(N1,E)={cx:.3f} zeros={sum(1 for x in d if x[1] == 0)} "
      f"sum exp(-E)={sum(math.exp(-x[2]) for x in d):.2f}")
for lo, hi in ((0, 2), (2, 4), (4, 6), (6, 8), (8, 12), (12, 16), (16, 24), (24, 40), (40, 999)):
    s = [x for x in d if lo <= x[2] < hi]
    if s:
        m = sum(x[1] for x in s) / len(s)
        print(f" E in [{lo},{hi}): n={len(s)} mean N1={m:.2f} zeros={sum(1 for x in s if x[1] == 0)} "
              f"sum exp(-E)={sum(math.exp(-x[2]) for x in s):.2f} n*exp(-mean N1)={len(s) * math.exp(-m):.2f}")
print(" zeros (p,E):", [(x[0], round(x[2], 1)) for x in d if x[1] == 0])
