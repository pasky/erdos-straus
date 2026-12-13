"""z100 UNFOLD R2b: size test for the negative-Pell windows k = j*y^2 (j>=3, j=3 mod 4).
Type I windows satisfy k <= (p+1)(2p+1)/4 + 1, Type II windows k <= (p+4)/3 (proofs in UNFOLD §8b).
For primes p = 1 (4) <= N: fundamental solution of x^2 - p y^2 = -1 via the continued fraction of sqrt(p);
count p with 3*y^2 <= (p+1)(2p+1)/4 + 1 (some Pell window k=jy^2 can exist at all).  usage: N"""
import sys
from math import isqrt
N = int(sys.argv[1])
def negpell(p):
    a0 = isqrt(p); m, d, a = 0, 1, a0
    h1, h0, k1, k0 = 1, a0, 0, 1
    while True:
        if h0*h0 - p*k0*k0 == -1: return h0, k0
        m = d*a - m; d = (p - m*m)//d; a = (a0 + m)//d
        h1, h0 = h0, a*h0 + h1; k1, k0 = k0, a*k0 + k1
sieve = bytearray([1])*(N+1); sieve[0]=sieve[1]=0
for i in range(2, isqrt(N)+1):
    if sieve[i]: sieve[i*i::i] = bytearray(len(sieve[i*i::i]))
tot = fit = 0; ex = []
for p in range(5, N+1, 4):
    if not sieve[p]: continue
    x, y = negpell(p); tot += 1
    if 3*y*y <= (p+1)*(2*p+1)//4 + 1:
        fit += 1
        if len(ex) < 12: ex.append((p, y))
print(f"primes p=1(4) <= {N}: {tot}; with 3y^2 within the Type I window bound: {fit}; first: {ex}")
