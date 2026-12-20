#!/usr/bin/env python3
"""z113 TRYHARD K11: least J+ certificate  f*(p) = min{ odd f >= 3 : Jacobi (p/f) = -1, r | f+1, r == -p (mod f), 1 <= r <= f+1 }
over the primes p in the Mordell classes, p <= PMAX.  Prints the successive records of f* and the distribution tail.
(J+ : such an f gives an explicit ES triple; note §3 K11.  The scan is exhaustive in f up to the first hit.)
usage: z113_tryhard_fstar.py PMAX   |   z113_tryhard_fstar.py --all NMAX   (all non-squares n == 1 mod 4)
"""
import sys
sys.path.insert(0, 'scripts')
from z113_tryhard_lib import hard_primes
from z113_tryhard_words import jacobi


def fstar(n, fmax=10**7):
    f = 3
    while f <= fmax:
        r = (-n) % f
        if r == 0:
            f += 2
            continue
        if (((f + 1) % r == 0) or r == 1) and jacobi(n, f) == -1:    # r == 1: both r = 1 and r = f+1 divide f+1
            return f
        f += 2
    return None


def all_nonsquares(NMAX):
    """every non-square n == 1 (mod 4), n <= NMAX: list those with no J+ certificate f <= 2n+3 (exhaustive in f)."""
    from math import isqrt
    zeros, mx = [], (0, 0)
    for n in range(5, NMAX + 1, 4):
        if isqrt(n) ** 2 == n:
            continue
        f = fstar(n, fmax=2 * n + 3)
        if f is None:
            zeros.append(n)
        elif f > mx[1]:
            mx = (n, f)
    print('non-square n == 1 (4), n <= %d with no J+ certificate (f <= 2n+3): %s' % (NMAX, zeros))
    print('largest least certificate (n, f*):', mx)


if __name__ == '__main__':
    if sys.argv[1] == '--all':
        all_nonsquares(int(sys.argv[2]))
        sys.exit(0)
    PMAX = int(sys.argv[1])
    rec, cnt, big = 0, 0, []
    hist = {}
    for p in hard_primes(1000, PMAX):
        f = fstar(p)
        cnt += 1
        b = f.bit_length()
        hist[b] = hist.get(b, 0) + 1
        if f > rec:
            rec = f
            print('record: p = %d, f* = %d' % (p, f))
        if f >= 1000:
            big.append((p, f))
    print('hard primes in (1000, %d): %d ; max f* = %d' % (PMAX, cnt, rec))
    print('distribution of bit length of f*:', sorted(hist.items()))
    print('primes with f* >= 1000:', big)
