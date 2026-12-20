#!/usr/bin/env python3
"""z113 TRYHARD attempt K1: 'forced-QNR lines'.

For a hard prime p with least quadratic nonresidue q, the numbers N = p*c + a with (a/p) = -1 have a
Jacobi-forced prime factor l with (l/p) = -1 (odd multiplicity): (N/p) = (a/p).  So a line (q*s, t) is forced exactly when (s/p) = +1
(e.g. s = q is not), and the mirrors (s, q*t) with (s/p) = +1 are NOT forced (corrected after review).  Test: is there a divisor == -1 (Type II) or == -p (Type I) mod 4ac ?

Lines tested per prime (W = max multiplier):  (a,c) = (q*s, t), (s, q*t) with s*t <= W, gcd(a,c)=1.
Reports, for each W, the hard primes <= PMAX on which every tested q-line fails.

usage: z113_tryhard_qlines.py PMAX [numerator M=4]
"""
import sys
from math import gcd
sys.path.insert(0, 'scripts')
from z113_tryhard_lib import is_prime, divisors, least_qnr, hard_primes, legendre


def line_hits(p, a, c, M=4):
    """(typeII, typeI) booleans for the pair (a,c)."""
    N = p * c + a
    mod = M * a * c
    II = I = False
    for Q in divisors(N):
        if (Q + 1) % mod == 0:
            II = True
        if (Q + p) % mod == 0:
            I = True
    return II, I


def q_pairs(q, W):
    out = []
    for s in range(1, W + 1):
        for t in range(1, W // s + 1):
            if gcd(q * s, t) == 1:
                out.append((q * s, t))
            if gcd(s, q * t) == 1:
                out.append((s, q * t))
    return sorted(set(out), key=lambda ac: ac[0] * ac[1])


def first_hit(p, q, W, M=4):
    for a, c in q_pairs(q, W):
        II, I = line_hits(p, a, c, M)
        if II or I:
            return a, c, ('II' if II else '') + ('I' if I else '')
    return None


if __name__ == '__main__':
    PMAX = int(sys.argv[1])
    M = int(sys.argv[2]) if len(sys.argv) > 2 else 4
    special = [193, 409, 577, 2521, 3361, 5569, 9601, 23929, 66529, 83449, 87481, 102001]
    if M == 4:
        for p in special:
            q = least_qnr(p)
            base = {ac: line_hits(p, *ac) for ac in [(q, 1), (1, q)]}
            print('p=%d q=%d p mod q=%d  (q,1):%s (1,q):%s  first q-line hit (W<=60): %s' % (
                p, q, p % q, base[(q, 1)], base[(1, q)], first_hit(p, q, 60)))
    ps = list(hard_primes(1000, PMAX)) if M == 4 else [p for p in range(11, PMAX, 2) if is_prime(p)]
    for W in (1, 2, 6, 12, 30):
        fails = []
        for p in ps:
            q = least_qnr(p)
            if q == 2 and M != 4:
                pass
            if first_hit(p, q, W, M) is None:
                fails.append(p)
        print('M=%d W=%d: %d primes tested, %d with no hit on any q-line; first: %s last: %s' % (
            M, W, len(ps), len(fails), fails[:12], fails[-3:]))
