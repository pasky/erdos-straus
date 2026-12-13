"""z100 UNFOLD: residues -b/w mod ell of Type-II data of n = ell^j:
   4*b*w*t - D = n,  D | b+w,  D > 0  (all b,w,t >= 1).  Prints the set of -b/w mod ell (and mod ell^2 count).
usage: ell jmax"""
import sys
from math import gcd
ell, jmax = int(sys.argv[1]), int(sys.argv[2])
def divisors(N, spf):
    ds = [1]
    while N > 1:
        q = spf[N]; e = 0
        while N % q == 0: N //= q; e += 1
        ds = [d*q**k for d in ds for k in range(e+1)]
    return ds
NMAX = (ell**jmax + 4)//3 + 2
spf = list(range(NMAX+1))
i = 2
while i*i <= NMAX:
    if spf[i] == i:
        for k in range(i*i, NMAX+1, i):
            if spf[k] == k: spf[k] = i
    i += 1
for j in range(1, jmax+1):
    n = ell**j; res = {}; cnt = 0
    for D in range(1, (n+4)//3 + 1):
        if (n + D) % 4: continue
        N = (n + D)//4
        ds = divisors(N, spf)
        dset = set(ds)
        for b in ds:
            for w in ds:
                if (N // b) % w: continue
                if (b + w) % D: continue
                if b % ell == 0 or w % ell == 0: continue
                r = (-b * pow(w, -1, ell)) % ell
                res.setdefault(r, (b, w, (N//b)//w, D)); cnt += 1
    print(f"ell={ell} j={j}: data={cnt}  -b/w mod ell in {sorted(res)}  e.g. {res}")
