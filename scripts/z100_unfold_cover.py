"""z100 UNFOLD: profinite covering test.
Classes: Type II  n = -e (mod 4ab), Type I  n = -1/e (mod 4ab), gcd(a,b)=1, e | a+b, gcd(e,4ab)=1.
Both give 4/n = 1/x+1/y+1/z for EVERY positive integer n in the class (ET Prop 1.6 families).
Question: for a fixed odd prime ell, do classes with moduli 4ab | L cover every unit residue r mod L
with r = 1 (mod 8), r a square mod 3,5,7 (Mordell-hard) and (r/ell) = -1 ?  Report uncovered fraction,
also restricted to r that are squares at every odd prime of L except ell ("square elsewhere").
usage: z100_unfold_cover.py ell p1 p2 ...   (L = 8*3*5*7*ell*p1*p2*...)"""
import sys, numpy as np
from math import gcd
from itertools import product
ell = int(sys.argv[1]); extra = [int(x) for x in sys.argv[2:]]
odd = sorted(set([3,5,7,ell] + extra))
L = 8
for q in odd: L *= q
half = L // 4                      # ab | 2*prod(odd)
pr = [2] + odd
cov = np.zeros(L, dtype=bool)
ncls = 0
for expo in product(range(3), repeat=len(pr)):   # each prime: in a, in b, or neither
    a = 1; b = 1
    for q, t in zip(pr, expo):
        if t == 1: a *= q
        elif t == 2: b *= q
    if a > b: continue
    M = 4*a*b; s = a + b
    for e in range(1, s+1):
        if s % e or gcd(e, M) != 1: continue
        for r0 in {(-e) % M, (-pow(e, -1, M)) % M}:
            if r0 % 4 != 1: continue
            cov[r0::M] = True; ncls += 1
r = np.arange(L)
def sq(q):
    return np.isin(r % q, [(x*x) % q for x in range(1, q)])
T = (r % 8 == 1)
for q in (3,5,7): T &= sq(q)
T &= ~sq(ell) & (r % ell != 0)
for q in extra: T &= (r % q != 0)
T2 = T.copy()
for q in extra: T2 &= sq(q)
print(f"ell={ell} L={L} classes={ncls}  T={T.sum()} uncovered={(T&~cov).sum()} frac={(T&~cov).sum()/T.sum():.4f}"
      f" | square-elsewhere T2={T2.sum()} uncovered={(T2&~cov).sum()}")
