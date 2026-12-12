"""z89 PROOF R2b: forced-nonresidue slice. e0 = least prime e = 3 (4) with (p/e) = -1. Then N=(p+e0)/4 has an odd number
of prime factors l with (l/p) = -1 (exact). Test whether the e0 Type II slice fires: -1 in {a/b mod e0 : ab | N, gcd(a,b)=1}.
Usage: python3 scripts/z89_proof_e0.py LO HI [step]   (hard primes p in M-classes mod 840)"""
import sys
def isprime(n):
    if n < 2: return False
    for q in (2,3,5,7,11,13,17,19,23,29,31,37):
        if n % q == 0: return n == q
    d, s = n-1, 0
    while d % 2 == 0: d//=2; s+=1
    for a in (2,3,5,7,11,13,17,19,23,29,31,37):
        x = pow(a,d,n)
        if x in (1,n-1): continue
        for _ in range(s-1):
            x = x*x % n
            if x == n-1: break
        else: return False
    return True
def factor(n):
    f = {}; d = 2
    while d*d <= n:
        while n % d == 0: f[d] = f.get(d,0)+1; n//=d
        d += 1 if d == 2 else 2
    if n > 1: f[n] = f.get(n,0)+1
    return f
def leg(a,p):
    r = pow(a % p,(p-1)//2,p); return -1 if r == p-1 else r
def fires(N, e):
    # ratio set: each prime power l^j contributes l^{+-i} with 0<=i<=j but a,b coprime => per prime choose sign side
    S = {1}
    for l, j in factor(N).items():
        if l % e == 0: continue
        S = {s * pow(l, s_i, e) % e for s in S for s_i in range(-j, j+1)}
    return (e-1) in S
M = {1,121,169,289,361,529}
lo, hi = int(sys.argv[1]), int(sys.argv[2]); step = int(sys.argv[3]) if len(sys.argv) > 3 else 1
tot = fire = 0; fails = []
for p in range(lo, hi, 840*step):
    for r in M:
        P = p - p % 840 + r
        if not isprime(P): continue
        e = 3
        while not (e % 4 == 3 and isprime(e) and leg(P, e) == -1): e += 4
        tot += 1
        if fires((P+e)//4, e): fire += 1
        else: fails.append((P, e))
print('hard primes', tot, 'e0-slice fires', fire, 'fails', len(fails), 'first fails', fails[:8])
