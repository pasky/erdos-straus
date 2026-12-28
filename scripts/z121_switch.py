"""SWITCH §§3,5: direct word and rational checks, 3361 only, no graph search."""
from fractions import Fraction
from math import gcd

p = 3361
H = (p - 1) // 2
I = 1, 0, 0, 1


def mul(Y, Z):
    a, b, c, d = Y
    e, f, g, h = Z
    return a*e+b*g, a*f+b*h, c*e+d*g, c*f+d*h


def runs(T, g=False):
    M = I
    for i, t in enumerate(T):
        M = mul(M, (1, -2*t, 0, 1) if i % 2 != g else (1, 0, 2*t, 1))
    return M


def ret(F, G):
    a, b, c, d = runs(F)
    x, y, z, w = runs([-i for i in G], True)
    assert (a, p*b, c, d) == (x, y, p*z, w)
    assert len(F) + len(G) - 2 == 12


def cen(x):
    return (x+H) % p-H


def labels(F):
    for i in range(1, len(F)):
        _, _, c, d = runs(F[:i])
        yield cen(c*pow(2*d, -1, p)), cen(d*pow(2*c, -1, p))


def inv(u):
    return cen(pow(4*u, -1, p))


def screen():
    ret([9, 12, 928], [94, 1, 1, 1, 1, 1, 2, 1, 1, 3, 1])
    ret([13, 1, 1516], [66, 3, 1, 1, 1, 1, 1, 1, 1, 1, 1])
    assert runs([-93, 1, 1, 1, -1, -1], True) == (p, -2054, 18, -11)
    assert runs([-65, -1, -1, -1, 1, -1], True) == (p, -1422, 26, -11)
    for i in [9, 1027]:
        for j in [13, 711]:
            assert (i-j) % p and (4*i*j-i-j) % p
    den = (p*79*9*13, 79*9*2, 79*13*2)
    assert sum(Fraction(1, d) for d in den) == Fraction(4, p)
    print('Type I denominators', den)

    F = [7, 7, 3, 4, 1, 1, 121]
    ret(F, F[::-1])
    turns = list(labels(F))
    print('unused turns', turns)
    # All private I matches in the centered half interval, by (1),(2).
    arms = [(u, inv(u), (4*u*inv(u)-1)//p) for u in range(1, H+1) if inv(u)>0]
    payI = {(u, v, r, s) for u, v, e in arms for r, s, f in arms
            if e == f and (u+r) % e == (v+s) % e == 0}
    # II with ordered u=k*a, D=k*m, 1<=4Dab-p<=a+b.
    payII = set()
    for u in range(1, H+1):
        for k in range(1, u+1):
            if u % k:
                continue
            a = u//k
            for m in range(1, (p+1)//(3*u)+1):
                for b in range(p//(4*u*m)+1, (p+a)//(4*u*m-1)+1):
                    if gcd(k, m) == 1 and (a+b) % (4*u*m*b-p) == 0:
                        payII.add(u)
    print('I starts', sorted({u for u, _, _, _ in payI}))
    print('II starts', sorted(payII))
    assert {abs(i) for t in turns for i in t}.isdisjoint(
        payII | {u for u, _, _, _ in payI})


if __name__ == '__main__':
    screen()
