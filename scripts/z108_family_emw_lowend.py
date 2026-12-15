"""z108 FAMILY: independent low-end check of the EMW step-1 table (family 385, pinned d8a83e95).
Enumerates all powerful n <= X with 4 | n and n+1 powerful by brute force (n = a^2 b^3, b squarefree),
compares with the published table rows n <= X, and checks a simple prime of n-1 for each pair.
Usage: uv run --offline --no-project --with sympy python scripts/z108_family_emw_lowend.py TABLE.tsv [X]
"""
import sys
from math import isqrt
from sympy import factorint
tab, X = sys.argv[1], int(float(sys.argv[2])) if len(sys.argv) > 2 else 10**13
def sqfree(b):
    return all(e == 1 for e in factorint(b).values())
pw = set()
b = 1
while b**3 <= X:
    if sqfree(b):
        a = 1; b3 = b**3
        while a*a*b3 <= X:
            pw.add(a*a*b3); a += 1
    b += 1
mine = sorted(n for n in pw if n % 4 == 0 and n + 1 in pw)
pub = []
for line in open(tab):
    if line.startswith('n'): continue
    f = line.split('\t'); pub.append((int(f[0]), int(f[5])))
publow = sorted(n for n, _ in pub if n <= X)
print("powerful <= X:", len(pw), " X =", X)
print("mine pairs (4|n):", len(mine), " published rows <= X:", len(publow), " agree:", mine == publow)
bad = [(n, p) for n, p in pub if not ((n - 1) % p == 0 and ((n - 1)//p) % p != 0)]
print("published rows failing p | n-1 and p^2 !| n-1 (divisibility only; primality of p NOT tested):", bad)
big = sum(1 for n, _ in pub if n >= 10**30)
print(f"published rows < 10^30 (skipping {big} of {len(pub)} rows >= 10^30): 4|n and n, n+1 powerful (sympy):",
      all(n % 4 == 0 and min(factorint(n).values()) >= 2 and min(factorint(n+1).values()) >= 2 for n, _ in pub if n < 10**30))
