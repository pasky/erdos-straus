"""z108 FIBRE: hostile numeric probe of the r=2 diagonal-repulsion consequence of truncated Vojta (Theorem A)
on X~^2, X~ = Bl_3 P^2 compactifying U_3 (pole boundary only, K+D ~ 0).
For 1/a+1/b+1/c = 1/N (a<=b<=c) and pairs of distinct solutions with no shared coordinate, compute
g* = prod_{p not| N*prod(a_i a_i')} p^{min_i v_p(a_i - a_i')}  (on the finite unit chart: log g* <= h_E(P') + O(1)).
Theorem A predicts log g* <= log rad(N) + eps*h + O(1) off a fixed proper closed Z (eps>0 arbitrary).
Variant of z108_fibre_pairs.py: keeps only pairs with both row heights h(t) >= HMIN and prints the top 25 by
rho = (log g* - log rad N)/(h+h').  EVIDENCE/DATA only; says nothing about which pairs lie in Z.
Usage: python scripts/z108_fibre_pairs2.py NMAX HMIN   (data file: NMAX=150, HMIN=6)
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


def ht(t, N):
    tot = 0.0
    for a in t:
        g = gcd(a, N); tot += math.log(max(a//g, N//g))
    return tot
NMAX = int(sys.argv[1]); HMIN = float(sys.argv[2])
import heapq
best = []   # bounded min-heap of the 25 largest tuples (memory-bounded; same output as a full sort)
for N in range(2, NMAX+1):
    S = sols(N); lr = math.log(rad(N))
    H = [ht(s, N) for s in S]
    for i in range(len(S)):
        if H[i] < HMIN: continue
        for j in range(i+1, len(S)):
            if H[j] < HMIN: continue
            g = gstar(S[i], S[j], N)
            if not g or g == 1: continue
            rho = (math.log(g) - lr)/(H[i]+H[j])
            rec = (rho, N, math.log(g)/math.log(N), S[i], S[j], round(H[i],1), round(H[j],1))
            if len(best) < 25: heapq.heappush(best, rec)
            elif rec > best[0]: heapq.heapreplace(best, rec)
best.sort(reverse=True)
for b in best[:25]: print(b)
