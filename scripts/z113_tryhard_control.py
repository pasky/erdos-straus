#!/usr/bin/env python3
"""z113 TRYHARD K1 control: hit rates of the q-lines (a,c)=(q,1) [Jacobi-forced] and (1,q) [not forced]
(q = least nonresidue of p) against control lines (a,c)=(s,1),(1,s) with s the least prime > q that is a quadratic RESIDUE of p.
'hit' = N=pc+a has a divisor == -1 or == -p mod 4ac (NF1).  Also the forced line restricted to 'the forced
factor alone': some prime l | N with (l/p) = -1 is itself == -1 or -p mod 4ac.
usage: z113_tryhard_control.py PMAX
"""
import sys
sys.path.insert(0, 'scripts')
from z113_tryhard_lib import is_prime, factor, least_qnr, hard_primes, legendre
from z113_tryhard_qlines import line_hits


def next_residue_prime(p, q):
    s = q + 1
    while not (is_prime(s) and legendre(s, p) == 1):
        s += 1
    return s


if __name__ == '__main__':
    PMAX = int(sys.argv[1])
    n = f_hit = c_hit = f_prime = 0
    for p in hard_primes(1000, PMAX):
        q = least_qnr(p)
        s = next_residue_prime(p, q)
        n += 1
        hf = any(any(line_hits(p, a, c)) for a, c in ((q, 1), (1, q)))
        hc = any(any(line_hits(p, a, c)) for a, c in ((s, 1), (1, s)))
        f_hit += hf
        c_hit += hc
        ok = False
        for a, c in ((q, 1), (1, q)):
            N, mod = p * c + a, 4 * a * c
            for l in factor(N):
                if legendre(l, p) == -1 and ((l + 1) % mod == 0 or (l + p) % mod == 0):
                    ok = True
        f_prime += ok
    print('hard primes in (1000,%d): %d' % (PMAX, n))
    print('q-lines (q,1) [forced], (1,q) [not forced]: hit at %d (%.1f%%)' % (f_hit, 100.0 * f_hit / n))
    print('  primes where a single nonresidue prime factor of N is itself in the class: %d (%.1f%% of all primes)' % (f_prime, 100.0 * f_prime / n))
    print('control lines (s,1),(1,s), s least residue prime > q: hit at %d (%.1f%%)' % (c_hit, 100.0 * c_hit / n))
