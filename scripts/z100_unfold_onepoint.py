"""z100 UNFOLD: the adversarial profinite point x = (nu at ell, 1 at every other prime).
A Type II/I class (a,b,e) [n = -e or -1/e mod 4ab] contains x iff ell^j || ab (j>=1),
writing ab = ell^j * m with gcd(m,ell)=1:  e = -1 mod 4m  (both types)  and nu = -e or -1/e mod ell^j.
Enumerate a = ell^j a', b with a'b = m (coprime splits; also ell^j in b is symmetric), e | a+b.
Report which nonresidue classes nu mod ell^J are covered (a class mod ell^j covers ell^(J-j) lifts).
usage: ell J MMAX"""
import sys
from math import gcd
ell, J, MMAX = map(int, sys.argv[1:4])
mod = ell**J
nonres = [v for v in range(1, mod) if v % ell and pow(v, (ell-1)//2, ell) == ell-1]
cov = set(); wit = {}
for j in range(1, J+1):
    P = ell**j
    for m in range(1, MMAX+1):
        if m % ell == 0: continue
        for ap in range(1, m+1):
            if m % ap: continue
            bp = m // ap
            if gcd(ap, bp) != 1: continue
            a, b = P*ap, bp
            s = a + b; M = 4*m
            # divisors e of s with e = -1 mod 4m
            e = M - 1
            while e <= s:
                if s % e == 0 and gcd(e, ell) == 1:
                    for typ, c in (("II", (-e) % P), ("I", (-pow(e, -1, P)) % P)):
                        for lift in range(c, mod, P):
                            if lift not in cov:
                                cov.add(lift); wit[lift] = (typ, j, a, b, e)
                e += M
unc = [v for v in nonres if v not in cov]
print(f"ell={ell} J={J} MMAX={MMAX}: nonresidues mod ell^J = {len(nonres)}, uncovered = {len(unc)}")
print("uncovered (first 20):", unc[:20])
print("witnesses (sample):", sorted(set(wit[v] for v in nonres if v in wit))[:12])
