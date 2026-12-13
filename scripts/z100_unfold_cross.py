"""z100 UNFOLD R2b: are 'cross pairs' (u | A_k, v | B_k, gcd(u,v)=1, k | u+v; A_k=(p+k)/4, B_k=(pk+1)/4)
solutions in disguise?  For primes p=1(4) <= N, k=3(4) <= (p+4)/3, count windows with a cross pair but no
Type II (pair in A_k) and no Type I (pair in B_k) hit at the same k.  usage: N"""
import sys
from math import gcd, isqrt
def divs(n):
    s = [d for d in range(1, isqrt(n)+1) if n % d == 0]
    return sorted(set(s + [n//d for d in s]))
def hit(D, k, N):
    return any(gcd(u, v) == 1 and (N//u) % v == 0 and (u+v) % k == 0 for u in D for v in D)
N = int(sys.argv[1]); W = C = 0; ex = None
for p in range(5, N+1, 4):
    if any(p % q == 0 for q in range(2, isqrt(p)+1)): continue
    for k in range(3, (p+4)//3 + 1, 4):
        A, B = (p+k)//4, (p*k+1)//4
        DA, DB = divs(A), divs(B)
        cross = any(gcd(u, v) == 1 and (u+v) % k == 0 for u in DA for v in DB)
        if not cross: continue
        C += 1
        if not hit(DA, k, A) and not hit(DB, k, B):
            W += 1; ex = ex or (p, k)
print(f"p<= {N}: windows with a cross pair = {C}; of these with no Type I/II hit at the same k = {W}; first {ex}")
