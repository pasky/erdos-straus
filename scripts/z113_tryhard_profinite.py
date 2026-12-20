#!/usr/bin/env python3
"""z113 TRYHARD attempt K5: which l-adic residues r are covered at the profinite point u = (r at l, 1 elsewhere)?

A class  u == -m (Type II)  or  u == -1/m (Type I)  (mod 4ab),  gcd(a,b)=1, m | a+b,  contains the point iff
  l^f || ab (f>=1),  B := 4ab/l^f divides m+1 (so -m == 1, resp. -1/m == 1, mod B),  and  r == -m resp. -1/m (mod l^f).
WLOG l^f | a, a = l^f a'.  With m = 4a'b j - 1 and m t = l^f a' + b:   a' (4 b j t - l^f) = b + t   (finite search).

Prints, per level f <= F, the classes mod l^f that are covered, and the cumulative uncovered proportion of the
nonresidue units (a class at level f covers l^-(f-1)/(l-1) of Z_l^*).
usage: z113_tryhard_profinite.py l F
"""
import sys
from math import gcd
from fractions import Fraction


def level(l, f):
    L = l ** f
    out = set()
    # a'(4bjt - L) = b + t, a' >= 1  =>  4bjt - L <= b + t
    b = 1
    while 3 * b <= L + 1 + b:            # crude: 4bjt - L <= b + t with j=t=1 needs 4b - L <= b+1
        if b % l:
            j = 1
            while True:
                # smallest t with 4bjt > L
                t = L // (4 * b * j) + 1
                if 4 * b * j * t - L > b + t and t == 1 and 4 * b * j - L > b + 1:
                    break
                while 4 * b * j * t - L <= b + t:
                    den = 4 * b * j * t - L
                    if den > 0 and (b + t) % den == 0:
                        a1 = (b + t) // den
                        a = L * a1
                        m = 4 * a1 * b * j - 1
                        if a1 % l and gcd(a, b) == 1 and (a + b) % m == 0 and m % l:
                            out.add((-m) % L)                 # Type II
                            out.add((-pow(m, -1, L)) % L)     # Type I
                    t += 1
                j += 1
        b += 1
    return out


if __name__ == '__main__':
    l, F = int(sys.argv[1]), int(sys.argv[2])
    qnr = {r for r in range(1, l) if pow(r, (l - 1) // 2, l) == l - 1}
    covered = []          # list of (f, residue mod l^f)
    unc = Fraction(1)     # proportion of QNR units still uncovered
    for f in range(1, F + 1):
        S = level(l, f)
        L = l ** f
        new = [r for r in sorted(S) if not any(r % (l ** g) == s for g, s in covered)]
        bad = [r for r in new if r % l not in qnr]
        assert not bad, bad            # every class is a nonresidue class (T1)
        for r in new:
            covered.append((f, r))
        unc -= Fraction(len(new) * 2, (l - 1) * l ** (f - 1))
        show = sorted(S) if f <= 2 else '%d classes' % len(S)
        print('l=%d level %d: classes mod %d: %s ; new %d ; uncovered share of nonresidue units = %s = %.6f' % (
            l, f, L, show, len(new), unc, float(unc)))
    left = sorted(qnr - {r % l for g, r in covered if g == 1})
    print('nonresidues mod %d not covered at level 1: %s' % (l, left))
