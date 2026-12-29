"""Check the finite entropy inequalities of notes/z132/RIVER.md, no dependencies.

Only rational arithmetic is used for certificates. No finite-p calculations.
Run: uv run --offline --no-project python -B scripts/z132_river.py
"""
from fractions import Fraction as Q
from functools import lru_cache

# a_i = .151750 + (i-1)*.043500. Cols: q_i, unnormalized length.
ROWS = """
.999618284901 .001398276020
.997485785061 .004488405503
.990803455944 .011008878905
.975786738517 .021818674954
.948258212053 .037397442650
.904467824381 .057134402567
.842118234367 .078797523926
.761373367853 .098590961667
.665415359592 .112191096866
.560136244513 .116466425165
.452918794214 .110846957175
.350969666846 .097397924936
.259904714754 .079645763551
.183062815918 .061072743964
.121575073321 .044144721994
.074899347898 .030094962769
.041480423346 .019193854388
.019314312050 .011152396173
.006336158626 .005452522051
.000641382774 .001706064776
"""


def require(ok):
    if not ok:
        raise ValueError("inequality not certified")


# Rigorous log bounds in units of SCALE, rounding the 32 terms down.
SCALE = 10**32


@lru_cache(maxsize=16384)
def unit_log(x):
    require(1 <= x <= 2)
    t = (x - 1) / (x + 1)
    a, b = t.numerator, t.denominator
    s = sum((2 * SCALE * a**i) // (i * b**i) for i in range(1, 64, 2))
    # tail <= 2*(1/3)^65/(65*(1-1/9))
    return Q(s, SCALE), Q(s + 32, SCALE) + Q(18, 8 * 65 * 3**65)


def bounds(x):
    require(x > 0)
    j = 0
    while x < 1:
        x *= 2
        j -= 1
    while x > 2:
        x /= 2
        j += 1
    lo, hi = unit_log(x)
    l2, h2 = unit_log(Q(2))
    return lo + min(j*l2, j*h2), hi + max(j*l2, j*h2)


def D(x, upper=0):
    return 1 - x + x * bounds(x)[upper]


def c_lower(a, q):
    # Minimize f(y) = D(a)+D(y)-q D(a+y), y>=0, by bracketing the
    # derivative and using a tangent at the left endpoint.
    def deriv(y):
        lo, hi = bounds(y)
        l, h = bounds(a + y)
        return lo - q*h, hi - q*l

    l, h = Q(1), Q(256)
    require(deriv(l)[1] < 0 < deriv(h)[0])
    for _ in range(33):
        y = (l+h)/2
        low, high = deriv(y)
        if high < 0:
            l = y
        else:
            require(low > 0)
            h = y
    return D(a) + D(l) - q*D(a+l, 1) + (h-l)*deriv(l)[0]


def check():
    q, raw = zip(*(map(Q, line.split()) for line in ROWS.strip().splitlines()))
    require(len(q) == 20)
    a = [Q('.15175')+Q('.0435')*i for i in range(20)]
    eta = Q('1e-12')
    lengths = [x*(1-eta)/sum(raw) for x in raw]
    E = eta + sum(l*D(z, 1) for l, z in zip(lengths, a))
    C = sum(l*z for l, z in zip(lengths, a))
    require(C*bounds(Q(2))[0] > Q('.384'))
    gaps = []
    for j in range(20):
        c = [l*c_lower(z, q[j]) for l, z in zip(lengths[:j+1], a[:j+1])]
        gaps.append(q[j]*Q('.13850') - E + sum(c[:-1]) + min(0, c[-1]))
    require(min(gaps) > Q('1e-7'))
    z = Q('.56754')
    require(D(z, 1) < Q('.110981'))
    require(c_lower(z, Q(1, 2)) > Q('.000007'))
    require(D(Q('.58'), 1) < Q('.10406'))
    require(c_lower(Q('.58'), Q(1, 2)) > -Q('.01118'))
    # D(u)+D(1+u) is minimized at u(1+u)=1, between .618 and .619.
    # D decreases below 1 and increases above 1: take opposite endpoints
    # to lower-bound its two summands throughout this bracket.
    require(D(Q('.619')) + D(Q('1.618')) > Q('.24'))
    require(D(Q('.60')) > Q('.09'))
    require(D(Q('1.60')) > Q('.15'))
    require(D(Q('1.58')) > Q('.13'))
    print('PASS: launch entropy > .384, all prefix margins > 1e-7;')
    print('D(.56754)<.110981, c_(1/2)(.56754)>.000007;')
    print('D(.58)<.10406, c_(1/2)(.58)>-.01118; §6 lower bounds.')


if __name__ == '__main__':
    check()
