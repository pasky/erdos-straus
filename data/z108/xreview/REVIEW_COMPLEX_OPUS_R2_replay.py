"""Opus R2 replay for COMPLEX §9 (ordinary side only; models are not finitely testable).
(a) Pollack route to (GT) for every prime p=1 mod 4 <= N: prime d<p, d=3 mod 4, (d/p)=-1,
    prime t | (p+d)/4 with (t/d)=-1, then -t square mod d, u=(p+d)/(4t)>0.
(b) Converse/standard sanity for clause 3: for every such ordinary (p,d,t), -1 IS in <t> mod d
    (so the budget miss of clause 3 is necessarily a nonstandard phenomenon), and moreover some
    signed product of prime factors of p*x (x=(p+d)/4) is -1 mod d.
(c) §9.3 bullet 2 shape: least prime negative t and least prime d = -p mod 4t; max of log(max(t,d))/log p.
"""
import sys
from math import log

def sieve(n):
    s = bytearray([1]) * (n + 1); s[0] = s[1] = 0
    for i in range(2, int(n ** .5) + 1):
        if s[i]: s[i * i::i] = bytearray(len(s[i * i::i]))
    return s

def leg(a, p):
    a %= p
    return 0 if a == 0 else (1 if pow(a, (p - 1) // 2, p) == 1 else -1)

def pfac(m, isp):
    f, q = [], 2
    while q * q <= m:
        if m % q == 0:
            f.append(q)
            while m % q == 0: m //= q
        q += 1
    if m > 1: f.append(m)
    return f

def order(g, d):
    # multiplicative order of g mod prime d
    n = d - 1; o = n
    for q in pfac(n, None):
        while o % q == 0 and pow(g, o // q, d) == 1: o //= q
    return o

N = int(sys.argv[1]) if len(sys.argv) > 1 else 300000
isp = sieve(4 * N + 100)
primes3 = [q for q in range(3, N, 4) if isp[q]]
cnt = 0; worst = 0.0; worst_p = None
for p in range(5, N + 1, 4):
    if not isp[p]: continue
    d = next(q for q in primes3 if q < p and leg(q, p) == -1)       # Pollack Thm 1 (fails -> StopIteration)
    x = (p + d) // 4
    assert leg(x, d) == -1
    t = next(q for q in pfac(x, isp) if leg(q, d) == -1)
    assert leg(-t, d) == 1 and (p + d) % (4 * t) == 0 and d < p
    # (b): -1 in <t> mod d (t nonsquare, d=3 mod 4 => <t> has even order)
    o = order(t % d, d); assert o % 2 == 0 and pow(t, o // 2, d) == d - 1
    cnt += 1
    # (c)
    if p > 1000:
        tt = next(q for q in range(2, p) if isp[q] and leg(q, p) == -1)
        dd = next(q for q in range(3, len(isp), 2) if isp[q] and (q + p) % (4 * tt) == 0)
        r = log(max(tt, dd)) / log(p)
        if r > worst: worst, worst_p = r, (p, tt, dd)
print('primes p=1 mod 4 <=', N, ': Pollack-route (GT) ok and -1 in <t> mod d for all', cnt)
print('least negative prime t, least prime d=-p mod 4t, p>1000: max log max(t,d)/log p =', round(worst, 4), worst_p)
