"""Opus reviewer: numeric spot check of the §3 two-window construction (charge identity, ranges, signs)."""
import bisect, sys
from fractions import Fraction as F
from math import isqrt
def chi(v, p): v %= p; return 0 if v == 0 else (1 if pow(v, (p-1)//2, p) == 1 else -1)
def check(p, path=None, delta=0.05):
    W = None
    if path:
        rows = [tuple(map(int, l.split())) for l in open(path)]
        ys = [r[1] for r in rows]; ws = [F(r[0], r[3]) for r in rows]
        W = lambda Y: ws[bisect.bisect_right(ys, Y)-1] if bisect.bisect_right(ys, Y) else F(0)
    d = 1
    while d**6 <= p:
        R = next(R for R in range(1, 2*d+1, 2) if (7*R*R+p) % d == 0)
        top = isqrt(7*p*d*d) // (d*d)  # floor(sqrt(7p)/d)
        if top*top*d*d >= 7*p: top -= 1
        L = int(p**(0.25+delta)); found = None
        for m in range(top, max(top-L, 0), -1):
            for u in (R, R+2*d):
                S = (p+7*u*u)//d
                if (S-m) % 2: continue
                x, y = (S-u*m)//2, (S+u*m)//2
                assert (p+7*u*u) % d == 0
                if chi(x, p)*chi(y, p) == -1:
                    n = 4*d*x*y-p*(x+y)
                    assert n*d == u*u*(7*p+49*u*u-d*d*m*m) and n > 0 and 0 < x < y <= p//d
                    found = (u, m, x, y, n); break
            if found: break
        u, m, x, y, n = found
        s = f'd={d} R={R} u={u} steps={top-m} x={x} y={y} n={n} w={float(F(x,n)):.4g} p^(1/4)/d^3={p**0.25/d**3:.4g}'
        if W: s += f' W(p/d)={float(W(p//d)):.4g}'; assert W(p//d) >= F(x, n)
        print(p, s); d *= 2
check(int(sys.argv[1]), sys.argv[2] if len(sys.argv) > 2 else None)
