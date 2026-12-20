#!/usr/bin/env python3
"""z113 TRYHARD K1: per-line, per-type hit counts of the q-lines (q,1) [Jacobi-forced] and (1,q) [not forced]
over the hard primes in (1000, PMAX).  usage: z113_tryhard_k1split.py PMAX"""
import sys
sys.path.insert(0, 'scripts')
from z113_tryhard_lib import least_qnr, hard_primes
from z113_tryhard_qlines import line_hits

if __name__ == '__main__':
    c = {'q1': 0, '1q': 0, 'q1_II': 0, 'q1_I': 0, '1q_II': 0, '1q_I': 0, 'any': 0}
    n = 0
    for p in hard_primes(1000, int(sys.argv[1])):
        q = least_qnr(p)
        n += 1
        a, b = line_hits(p, q, 1), line_hits(p, 1, q)
        c['q1'] += any(a)
        c['1q'] += any(b)
        c['any'] += any(a) or any(b)
        c['q1_II'] += a[0]
        c['q1_I'] += a[1]
        c['1q_II'] += b[0]
        c['1q_I'] += b[1]
    print(n, c)
