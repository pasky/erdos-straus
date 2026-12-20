#!/usr/bin/env python3
"""z113 TRYHARD K11: sign statistics of chi_n on the even-letter points of S(n) (Lemma W+ (b)):
for primes n == 1 (mod 4) in [LO, HI], total number of points with Jacobi (n/(xz-1)) = +1 / -1 (x the even letter),
split by n mod 24 == 1 or not, and the primes (if any) with no (-) point.
usage: z113_tryhard_signs.py LO HI
"""
import sys
sys.path.insert(0, 'scripts')
from z113_tryhard_lib import is_prime
from z113_tryhard_words import S, jacobi

if __name__ == '__main__':
    LO, HI = int(sys.argv[1]), int(sys.argv[2])
    tot = {True: [0, 0, 0], False: [0, 0, 0]}      # key: n == 1 mod 24 ; values: primes, plus, minus
    nominus = []
    for n in range(LO + (1 - LO) % 4, HI + 1, 4):
        if not is_prime(n):
            continue
        plus = minus = 0
        for (x, y, z) in S(n):
            e = x if x % 2 == 0 else (y if y % 2 == 0 else None)
            if e is None:
                continue
            if jacobi(n, e * z - 1) == 1:
                plus += 1
            else:
                minus += 1
        k = (n % 24 == 1)
        tot[k][0] += 1
        tot[k][1] += plus
        tot[k][2] += minus
        if minus == 0:
            nominus.append(n)
    for k in (False, True):
        c, p, m = tot[k]
        print('primes n == 1 (4) in [%d,%d] with n %s 1 (mod 24): %d primes, (+) points %d, (-) points %d, ratio -/+ = %.3f' % (
            LO, HI, '==' if k else '!=', c, p, m, m / max(p, 1)))
    print('primes with no (-) point:', nominus)
