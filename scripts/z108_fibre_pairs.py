"""z108 FIBRE: hostile numeric probe of the r=2 diagonal-repulsion consequence of truncated Vojta (Theorem A)
on X~^2, X~ = Bl_3 P^2 compactifying U_3 (pole boundary only, K+D ~ 0).
For 1/a+1/b+1/c = 1/N (a<=b<=c) and pairs of distinct solutions with no shared coordinate, compute
g* = prod_{p not| N*prod(a_i a_i')} p^{min_i v_p(a_i - a_i')}  (on the finite unit chart: log g* <= h_E(P') + O(1)).
Theorem A predicts (heuristic reading; DATA only) log g* <= log rad(N) + eps*h + O(1) off a fixed proper closed Z (eps>0 arbitrary).
Usage: python scripts/z108_fibre_pairs.py NMAX
"""
import sys, math
from math import gcd
from sympy import factorint

def sols(N):
    out = []
    for a in range(N+1, 3*N+1):
        num, den = a - N, a*N      # 1/b+1/c = num/den
        g = gcd(num, den); num//=g; den//=g
        # b in [max(a, ceil(den/num)), floor(2den/num)]
        lo = max(a, -(-den//num)); hi = (2*den)//num
        for b in range(lo, hi+1):
            r = num*b - den
            if r > 0 and (den*b) % r == 0:
                c = den*b//r
                if c >= b: out.append((a, b, c))
    return out

def rad(n): return math.prod(factorint(n))

def gstar(s, t, N):
    d = [abs(x-y) for x, y in zip(s, t)]
    if 0 in d: return None
    g = gcd(gcd(d[0], d[1]), d[2])
    bad = N*math.prod(s)*math.prod(t)
    while True:
        h = gcd(g, bad)
        if h == 1: break
        g //= h
    return g

NMAX = int(sys.argv[1])
rows = []
for N in range(2, NMAX+1):
    S = sols(N)
    best = (0, None)
    for i in range(len(S)):
        for j in range(i+1, len(S)):
            g = gstar(S[i], S[j], N)
            if g and g > best[0]: best = (g, (S[i], S[j]))
    if best[1]:
        rows.append((N, len(S), rad(N), best[0], math.log(best[0])/math.log(N), best[1]))
for r in rows:
    if r[4] > 1.0 or r[0] % max(1, NMAX//20) == 0:
        print(r)
print("max ratio log g*/log N:", max(r[4] for r in rows))
print("max ratio log(g*/rad N)/log N:", max(math.log(r[3]/r[2])/math.log(r[0]) for r in rows))
