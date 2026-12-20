#!/usr/bin/env python3
"""z113 TRYHARD Lemma W+ : on S(n) = {(x,y,z): xyz - x - y = n}, n == 1 (mod 4), a point gives an explicit ES triple if
  (i)   4 | z                         -> Type II c=1  ((★)):   (xy d, x d n, y d n),              d = z/4
  (ii)  4 | x  (or 4 | y, swap)       -> Type II a=1:          (b d, z d n, b z d n),             d = x/4, b = yz - 1
  (iii) 4 | yz - 1 (or 4 | xz - 1)    -> Type I  b=1, e=z:     (x a d, x d, n a d),               a = xz - 1, d = (yz-1)/4
and, whenever f = xz - 1 is odd (x even or z even):   (i) or (ii) or (iii)  <=>  Jacobi symbol (n/f) = -1.
Checks every point exactly (Fractions) and lists the n with no ES point in S(n).
usage: z113_tryhard_wplus.py NMAX
"""
import sys
from fractions import Fraction
from math import isqrt
sys.path.insert(0, 'scripts')
from z113_tryhard_lib import is_prime
from z113_tryhard_words import S, jacobi


def es_triples(n, x, y, z):
    out = []
    if z % 4 == 0:
        d = z // 4
        out.append(('i', (x * y * d, x * d * n, y * d * n)))
    for (u, v) in ((x, y), (y, x)):
        if u % 4 == 0:
            d, b = u // 4, v * z - 1
            out.append(('ii', (b * d, z * d * n, b * z * d * n)))
        if (v * z - 1) % 4 == 0:
            a, d = u * z - 1, (v * z - 1) // 4
            out.append(('iii', (u * a * d, u * d, n * a * d)))
    for tag, t in out:
        assert sum(Fraction(1, q) for q in t) == Fraction(4, n), (n, x, y, z, tag, t)
    return out


if __name__ == '__main__':
    NMAX = int(sys.argv[1])
    zeros, zeros_U, npts, neven = [], [], 0, 0
    lines = {'i': 0, 'ii': 0, 'iii': 0}
    for n in range(5, NMAX + 1, 4):
        sq = isqrt(n) ** 2 == n
        any_es = any_u = False
        for (x, y, z) in S(n):
            npts += 1
            tr = es_triples(n, x, y, z)
            tags = {t for t, _ in tr}
            for t in tags:
                lines[t] += 1
            any_es |= bool(tags)
            any_u |= bool(tags & {'i', 'ii'})
            for (u, v) in ((x, y), (y, x)):
                if (u * z) % 2 == 0:                                          # f = uz - 1 odd (u even or z even)
                    neven += 1
                    w = u * z - 1
                    assert (jacobi(n, w) == -1) == bool(tags), (n, x, y, z)   # Lemma W+ (b), all odd f
                    # shift form of J+: r = u, f = w | n + r, f == -1 (mod r)
                    if u % 4 in (0, 3):
                        rule = True
                    elif u % 4 == 1:
                        rule = (w % 4 == 3)
                    else:
                        rule = (w % (4 * u)) in ((4 * u - 1) % (4 * u), (3 * u - 1) % (4 * u))
                    assert rule == bool(tags), (n, x, y, z, u)
            if sq:
                assert not tags, (n, x, y, z)                                 # T1
        if not sq and not any_es:
            zeros.append(n)
        if not sq and not any_u:
            zeros_U.append(n)
    print('n == 1 (mod 4), 5 <= n <= %d: %d points of S(n) (x<=y), %d (point, letter) pairs with odd f = xz-1; all identities exact' % (
        NMAX, npts, neven))
    print('points on line (i) 4|z: %d ; (ii) 4|x or 4|y: %d ; (iii) 4|xz-1 or 4|yz-1: %d' % (
        lines['i'], lines['ii'], lines['iii']))
    print('non-squares with no point on (i),(ii):', zeros_U)
    print('non-squares with no point on (i),(ii),(iii):', zeros)
