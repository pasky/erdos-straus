#!/usr/bin/env python3
"""Summarise z84_geom_lattice_typeI.c output (p q N1 NI EI): the p-free model for I_q, by least non-residue q,
and the correlation between the II_1 and I_q row counts."""
import sys, math
d = [(int(t[0]), int(t[1]), int(t[2]), int(t[3]), float(t[4]), float(t[5])) for t in (l.split() for l in open(sys.argv[1]))]
def corr(x, y):
    n = len(x); mx = sum(x) / n; my = sum(y) / n
    sxx = sum((a - mx) ** 2 for a in x); syy = sum((b - my) ** 2 for b in y)
    return sum((a - mx) * (b - my) for a, b in zip(x, y)) / math.sqrt(sxx * syy) if sxx and syy else float("nan")
def rank(v):
    o = sorted(range(len(v)), key=lambda i: v[i]); r = [0.0] * len(v); i = 0
    while i < len(o):
        j = i
        while j + 1 < len(o) and v[o[j + 1]] == v[o[i]]: j += 1
        for k in range(i, j + 1): r[o[k]] = (i + j) / 2
        i = j + 1
    return r
n = len(d)
print(f"n={n} M-primes; mean N1={sum(x[2] for x in d)/n:.2f}, mean NI={sum(x[3] for x in d)/n:.2f}, mean EI={sum(x[4] for x in d)/n:.2f} "
      f"(naive EI0={sum(x[5] for x in d)/n:.2f}); "
      f"I_q zeros={sum(1 for x in d if x[3]==0)}, sum exp(-EI)={sum(math.exp(-x[4]) for x in d):.2f}; II_1 zeros={sum(1 for x in d if x[2]==0)}")
print(f"Pearson corr(NI, EI)={corr([x[3] for x in d],[x[4] for x in d]):.3f}; "
      f"Pearson corr(N1, NI)={corr([x[2] for x in d],[x[3] for x in d]):.3f}; "
      f"Spearman corr(N1, NI)={corr(rank([x[2] for x in d]), rank([x[3] for x in d])):.3f}")
print("by q:   q  n  mean NI  mean EI  NI/EI  EI*phi(4q)/log^2(p/2q)  I_q zeros  mean N1")
def phi(m):
    r = m; k = 2
    while k * k <= m:
        if m % k == 0:
            while m % k == 0: m //= k
            r -= r // k
        k += 1
    if m > 1: r -= r // m
    return r
for q in sorted(set(x[1] for x in d)):
    s = [x for x in d if x[1] == q]
    mNI = sum(x[3] for x in s) / len(s); mEI = sum(x[4] for x in s) / len(s)
    sc = sum(x[4] * phi(4 * q) / math.log(x[0] / (2 * q)) ** 2 for x in s) / len(s)
    print(f"  {q:3d} {len(s):4d} {mNI:7.2f} {mEI:7.2f} {mNI/mEI if mEI else float('nan'):6.2f} {sc:8.3f} {sum(1 for x in s if x[3]==0):4d} {sum(x[2] for x in s)/len(s):7.2f}")

print("within-q correlation of (N1, NI):   q  n  Pearson  Spearman   (small n: not a population estimate)")
for q in sorted(set(x[1] for x in d)):
    g = [x for x in d if x[1] == q]
    if len(g) >= 9:
        print(f"  {q:3d} {len(g):4d} {corr([x[2] for x in g],[x[3] for x in g]):+.3f} {corr(rank([x[2] for x in g]), rank([x[3] for x in g])):+.3f}")
