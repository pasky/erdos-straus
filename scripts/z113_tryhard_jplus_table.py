#!/usr/bin/env python3
"""z113 TRYHARD K11: least J+ certificate at the trap primes.
J+ : odd f >= 3 with Jacobi (n/f) = -1 and r | f+1, r == -n (mod f), 1 <= r <= f+1  ==> explicit ES triple.
For each n prints the least such f, the word (x,y,z) = (r, (n+r)/f, (f+1)/r), the line used and the triple (verified exactly).
usage: z113_tryhard_jplus_table.py [n ...]   (default: trap primes and the 14 (★)-zero primes)
"""
import sys
from fractions import Fraction
sys.path.insert(0, 'scripts')
from z113_tryhard_lib import least_qnr
from z113_tryhard_words import S, jacobi
from z113_tryhard_wplus import es_triples

DEFAULT = [193, 2521, 3361, 66529, 87481,
           409, 577, 5569, 9601, 23929, 83449, 102001, 329617, 712321, 1134241, 1724209, 1726201, 5212561, 8813281]

if __name__ == '__main__':
    ns = [int(a) for a in sys.argv[1:]] or DEFAULT
    for n in ns:
        best = None
        cnt = 0
        for (x, y, z) in S(n):
            for (u, v) in ((x, y), (y, x)):
                f = u * z - 1
                if f % 2 == 1 and f >= 3 and jacobi(n, f) == -1:
                    cnt += 1
                    if best is None or f < best[0]:
                        best = (f, u, v, z)
        if best is None:
            print('%d: NO J+ certificate' % n)
            continue
        f, u, v, z = best
        assert (n + u) % f == 0 and (f + 1) % u == 0
        tr = es_triples(n, u, v, z)
        tag, t = tr[0]
        assert sum(Fraction(1, q) for q in t) == Fraction(4, n)
        print('n=%d (q=%d): %d J+ certificates; least f=%d, r=%d, word (x,y,z)=(%d,%d,%d), line (%s), 4/n = 1/%d + 1/%d + 1/%d' % (
            n, least_qnr(n), cnt, f, u, u, v, z, tag, *sorted(t)))
