#!/usr/bin/env python3
"""z113 TRYHARD: machine check of the normal forms NF1/NF2 against brute force.

NF1: Type II solutions of 4/p  <-> (a,c,Q): gcd(a,c)=1, Q | p*c+a, Q == -1 (mod 4ac)   [2 triples per solution]
     Type I  solutions of 4/p  <-> (a,c,Q): gcd(a,c)=1, Q | p*c+a, Q == -p (mod 4ac), Q>0 [2 triples per solution]
NF2: Type II  <-> r,r'>0 with r r' = 1+k p, g=gcd(r+1,r'+1), 4k | g^2 (soundness on a box + completeness on solutions).

usage: z113_tryhard_nf.py PMAX [M]
"""
import sys
from math import gcd
sys.path.insert(0, 'scripts')
from z113_tryhard_lib import is_prime, divisors, all_solutions, classify


def nf1(p, M=4):
    """enumerate NF1 triples. Bounds: Q=Mac d-1 <= pc+a (II); for I, Q = M a c d - p >=1 and Q | pc+a."""
    II, I = [], []
    for c in range(1, 2 * p):
        for a in range(1, 2 * p):
            if gcd(a, c) != 1:
                continue
            mod = M * a * c
            if mod - 1 > p * c + a and (mod - p) > p * c + a:
                break
            N = p * c + a
            for Q in divisors(N):
                if (Q + 1) % mod == 0:
                    II.append((a, c, Q))
                if (Q + p) % mod == 0:
                    I.append((a, c, Q))
    return II, I


def sols_from_nf1(p, II, I, M=4):
    out = set()
    for a, c, Q in II:
        d = (Q + 1) // (M * a * c)
        b = (p * c + a) // Q
        out.add(tuple(sorted((a * b * d, a * c * d * p, b * c * d * p))))
    for a, c, Q in I:
        # renamed Type I: Q | p c + a, Q = M a c d - p ; original roles a<->c:  (c d a?, ...)
        d = (Q + p) // (M * a * c)
        b = (p * c + a) // Q          # p(c+b) + a = M a b c d  with roles: 'a' here is ET's c
        out.add(tuple(sorted((b * a * d, c * a * d, b * c * d * p))))
    return out


def nf2_check(p, sols, J=6):
    """soundness: every (r,r') in a box with 4k | g^2 gives a Type II solution; completeness on brute-force list."""
    found = set()
    for r in range(1, p):
        rb = pow(r, -1, p)
        for j in range(J):
            r2 = rb + j * p
            k = (r * r2 - 1) // p
            if k == 0:
                continue
            g = gcd(r + 1, r2 + 1)
            if (g * g) % (4 * k) == 0:
                c = k // g
                d = g // (4 * c)
                a, b = (r + 1) // g, (r2 + 1) // g
                assert p * c + a + b == 4 * a * b * c * d, (p, r, r2)
                found.add(tuple(sorted((a * b * d, a * c * d * p, b * c * d * p))))
    typeII = {s for s in sols if classify(p, s) == 'II'}
    assert found <= typeII, (p, found - typeII)          # soundness on the box
    return len(found), len(typeII)


def nf2_complete(p, II):
    """completeness: every NF1 Type II triple gives (r,r') with 4k | g^2."""
    for a, c, Q in II:
        b = (p * c + a) // Q
        r, r2 = Q, (Q + 1) // a * b - 1
        k, rem = divmod(r * r2 - 1, p)
        g = gcd(r + 1, r2 + 1)
        assert rem == 0 and (g * g) % (4 * k) == 0, (p, a, c, Q)
    return True


if __name__ == '__main__':
    PMAX = int(sys.argv[1])
    M = int(sys.argv[2]) if len(sys.argv) > 2 else 4
    bad = 0
    for p in range(5, PMAX, 4 if M == 4 else 2):
        if not is_prime(p):
            continue
        S = all_solutions(p, M)
        II, I = nf1(p, M)
        S2 = sols_from_nf1(p, II, I, M)
        nII = sum(1 for s in S if classify(p, s) == 'II')
        nI = sum(1 for s in S if classify(p, s) == 'I')
        # Type I triples are enumerated only for c < 2p (the mirrored triple can have c ~ p^2/4), so only
        # the solution SET and the Type II count are asserted.
        ok = (set(S) == S2) and len(II) == 2 * nII and nI <= len(I) <= 2 * nI
        extra = ''
        if M == 4:
            f, t = nf2_check(p, S)
            nf2_complete(p, II)
            extra = ' NF2 sound(box %d/%d) complete' % (f, t)
        if not ok:
            bad += 1
        print(p, 'brute', len(S), 'II', nII, 'I', nI, 'NF1', len(II), len(I), 'OK' if ok else 'MISMATCH', extra)
    print('mismatches:', bad)
