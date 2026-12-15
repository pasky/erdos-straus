"""z108 FIBRE: R(n) and signed R±(n) = #{(u,B,C) in (Z\\0)^3 : 4uBC-u-B=n}; checks that the map
(u,B,C) -> t=(4uBC/n, 4BC, 4uC) lands in U_3 (no vanishing subsums), is injective, has pole primes | n and
height <= log(3n).  Usage: python scripts/z108_fibre_signedR.py n1 n2 ...   (bound (4|u|-1)(4|B|-1) <= 4n+1)"""
import sys
from fractions import Fraction as Fr
from math import log
def run(n):
    pos = sgn = 0; seen = set(); maxh = 0.0
    U = n + 1
    for u in range(-U, U+1):
        if u == 0: continue
        for B in range(-U, U+1):
            if B == 0 or (4*abs(u)-1)*(4*abs(B)-1) > 4*n+1: continue
            num = n + u + B
            if num % (4*u*B): continue
            C = num // (4*u*B)
            if C == 0: continue
            assert 4*u*B*C - u - B == n
            t = (Fr(4*u*B*C, n), Fr(4*B*C), Fr(4*u*C))
            s = [1/x for x in t]
            assert sum(s) == 1
            for m in range(1, 7):   # nonempty proper-or-full subsets J: sum_J s != 0
                if sum(s[i] for i in range(3) if m >> i & 1) == 0: raise SystemExit(f"degenerate {n,u,B,C}")
            assert t not in seen; seen.add(t)
            for x in t:
                d = x.denominator
                assert n % d == 0 or all(n % p == 0 for p in range(2, d+1) if d % p == 0 and all(p % q for q in range(2, p)))
                maxh = max(maxh, log(max(abs(x.numerator), d)))
            sgn += 1; pos += (u > 0 and B > 0 and C > 0)
    return pos, sgn, maxh/log(3*n)
for a in sys.argv[1:]:
    n = int(a); print(n, run(n))
