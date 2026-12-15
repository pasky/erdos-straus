"""z108 HU §4 extension replay: signed reps m/n = 1/x1+1/x2+1/x3 (nonzero ints, no vanishing nonempty subsum),
sorted |x1|<=|x2|<=|x3|. Searches a WIDER box than the lemma allows and checks the sorted bounds
|x1| <= 3n/|m|, |x2| <= 2 n |x1|, |x3| <= n |x1||x2| (lemma: |x_{j+1}| <= (k-j) n prod_{i<=j}|x_i|)."""
from fractions import Fraction as Fr
from itertools import combinations
import sys
NMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 10
viol = tot = 0
for n in range(1, NMAX + 1):
    for m in (4, -4, 1, 8):
        q = Fr(m, n)
        for a in range(1, 2 * 3 * n + 1):          # twice the x1 bound
            for x1 in (a, -a):
                for b in range(a, 4 * n * a + 1):  # twice the x2 bound
                    for x2 in (b, -b):
                        r = q - Fr(1, x1) - Fr(1, x2)
                        if r == 0 or r.numerator not in (1, -1):
                            continue
                        x3 = r.denominator * r.numerator
                        if abs(x3) < b:
                            continue
                        xs = (x1, x2, x3)
                        if any(sum(Fr(1, xs[i]) for i in J) == 0
                               for s in (1, 2, 3) for J in combinations(range(3), s)):
                            continue
                        tot += 1
                        if not (a * abs(m) <= 3 * n and b <= 2 * n * a and abs(x3) <= n * a * b):
                            viol += 1; print("VIOLATION", n, m, xs)
print("signed sorted reps found (n<=%d, m in 4,-4,1,8): %d, bound violations: %d" % (NMAX, tot, viol))
