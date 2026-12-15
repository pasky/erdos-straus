"""z108 HU: replay checks for Hu hexagon:2612.02171v1 identities (not a test of the Vojta step).
(1) identity (1.3): F_k(N) = sum_{a in R_k(N)} tau(gcd a), for k=2,3, N<=NMAX (direct enumeration of both sides);
(2) f_2(1,N) = (tau(N^2)+1)/2;
(3) the curve t(u)=(2,2+4u,2+1/u) solves 1/t1+1/t2+1/t3=1 identically; t2=t3=0 at u=-1/2, two-term subsums vanish
    at u=-1,-1/4 (so these points are outside U_3); poles only at u=0 (t3) and u=oo (t2);
(4) HU §7.3: on Sigma_M: b^2+4h-1=4c(M+h), c=2, odd b gives integral h=(b^2-1)/4-2M;
(5) max of f_3(1,N) for N<=NMAX (sanity, no asymptotic claim).
"""
from fractions import Fraction as Fr
from math import gcd
import sys
NMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 60

def tau(n):
    c, d = 0, 1
    while d * d <= n:
        if n % d == 0:
            c += 1 if d * d == n else 2
        d += 1
    return c

def reps(q, k, lo):
    """nondecreasing k-tuples x>=lo of positive ints with sum 1/x = q (Fraction)."""
    if q <= 0:
        return
    if k == 1:
        if q.numerator == 1 and q.denominator >= lo:
            yield (q.denominator,)
        return
    x = max(lo, -(-q.denominator // q.numerator))  # 1/x <= q
    while Fr(k, x) >= q:
        for rest in reps(q - Fr(1, x), k - 1, x):
            yield (x,) + rest
        x += 1

def f(k, m, N):
    return sum(1 for _ in reps(Fr(m, N), k, 1))

ok = True
for N in range(1, NMAX + 1):
    assert f(2, 1, N) == (tau(N * N) + 1) // 2, N
    for k in (2, 3):
        R = list(reps(Fr(1, N), k, 1))
        rhs = 0
        for a in R:
            g = 0
            for ai in a:
                g = gcd(g, ai)
            rhs += tau(g)
        lhs = sum(f(k, m, N) for m in range(1, k * N + 1))
        if lhs != rhs:
            ok = False
            print("MISMATCH", k, N, lhs, rhs)
print("identity (1.3) k=2,3 and f_2 formula for N<=%d:" % NMAX, "OK" if ok else "FAIL")
import random
for _ in range(20):
    u = Fr(random.randint(-50, 50) or 1, random.randint(1, 50))
    if u in (0, Fr(-1, 2), Fr(-2, 1)) : continue
    t = (Fr(2), 2 + 4 * u, 2 + 1 / u)
    assert sum(1 / x for x in t) == 1
u = Fr(-1, 2); assert 2 + 4*u == 0 and 2 + 1/u == 0
assert Fr(1,2) + 1/(2+4*Fr(-1)) == 0 and Fr(1,2) + 1/(2+1/Fr(-1,4)) == 0
print("curve (2,2+4u,2+1/u): identity, zeros at -1/2, vanishing subsums at -1,-1/4: OK")
for M in (16842, 173922):
    for b in range(1, 2001, 2):
        h = (b*b - 1)//4 - 2*M
        assert (b*b - 1) % 4 == 0 and b*b + 4*h - 1 == 4*2*(M + h)
print("Sigma_M c=2 polynomial curve integral for odd b (M=16842,173922): OK")
best = max(range(1, NMAX + 1), key=lambda N: f(3, 1, N))
print("max f_3(1,N) for N<=%d at N=%d: %d" % (NMAX, best, f(3, 1, best)))
