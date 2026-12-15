"""Reviewer replay (REVIEW_POWER_OPUS.md, MUST-1). Independent of scripts/z108_power.py.

ScaledFrame.At p 3 2 (cktang88 ESC/ScaledFrame.lean @0b5819d, l.16):
  exists s a b d A : N, 0<s, p+s=4*A*a*d, b^2+d*t^2=L*s, gcd(s,t)=1, (2ab)^2 = t^2 mod s   (L,t)=(3,2).
Shows that p=144t^4+1 with p, X=(p+3)/4, K=(3p+1)/4 all prime (so Confined3 X, K) still has an At-hit,
hence is NOT a 'two misses' input of PairedNorm; each hit gives an exact ES solution (ScaledFrame.md denominators).
Usage: (ulimit -v 2000000; timeout 900 uv run --offline --no-project --with sympy python -B <this> [--search])
"""
import sys
from fractions import Fraction as F
from sympy import isprime, divisors

HITS = [(66598700, (159, 3767104423807045491457551063830, 17, 47, 4)),
        (11505, (31, 164, 7, 11, 349633034565977)),
        (15625, (23, 14, 5, 11, 13933553324117289))]

def check(t, hit):
    s, a, b, d, A = hit
    p = 144*t**4 + 1; X = (p+3)//4; K = (3*p+1)//4
    assert isprime(p) and isprime(X) and isprime(K) and X % 3 == 1 and K % 3 == 1
    assert 0 < s and p+s == 4*A*a*d and b*b+4*d == 3*s and s % 2 == 1 and ((2*a*b)**2-4) % s == 0
    assert (A+p*a) % s == 0
    v = (A+p*a)//s
    x, y, z = A*a*d, A*v*d, p*a*v*d
    assert F(4, p) == F(1, x)+F(1, y)+F(1, z)
    print(t, 'p,X,K prime; At(p,3,2) hit', hit, '; ES solution verified')

def at_hit(p, Bmax=200, Dmax=4000):
    for d in range(1, Dmax):
        for b in range(1, Bmax):
            if (b*b+4*d) % 3: continue
            s = (b*b+4*d)//3
            if s % 2 == 0 or (p+s) % (4*d): continue
            W = (p+s)//(4*d)
            for a in divisors(W):
                if (4*a*a*d+1) % s == 0:
                    return (s, a, b, d, W//a)

if __name__ == '__main__':
    for t, h in HITS:
        check(t, h)
    if '--search' in sys.argv:   # every t<=19240 (t=0 mod 5 forced mod 5) with p,X,K prime has a hit
        for t in range(5, 19245, 5):
            p = 144*t**4+1
            if isprime(p) and isprime((p+3)//4) and isprime((3*p+1)//4):
                h = at_hit(p); print(t, h); assert h; check(t, h)
