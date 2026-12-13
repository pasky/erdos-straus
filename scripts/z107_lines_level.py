"""Exhaustive necessary angle test with seed level varying (z107 LINES §7)."""
from fractions import Fraction
from math import isqrt

from z107_lines import divisors


def candidates(p):
    # K <= u+v implies (4u-1)v <= p+u and 3uv <= p+1.
    for u in range(1, isqrt((p+1)//3)+1):
        for v in range(u, (p+u)//(4*u-1)+1):
            for E in range(p//(4*u*v)+1, (p+u+v)//(4*u*v)+1):
                K = 4*E*u*v-p
                if (u+v) % K:
                    continue
                F = (u+v)//K
                A = 4*E*F*u-1
                assert p*F+u+v == 4*E*F*u*v
                assert sum(Fraction(1, d) for d in (E*u*v, p*E*F*u, p*E*F*v)) == Fraction(4, p)
                angles = []
                for J in divisors(E*F*F):
                    for C in range(1, isqrt(4*J//A)+1):
                        H = isqrt(4*J-A*C*C)
                        if H*H+A*C*C == 4*J:
                            angles.append((J, H, C))
                if u == 1:
                    assert (E*F, 1, 1) in angles
                yield (E, F, u, v, A), angles


if __name__ == '__main__':
    for p in (193, 2521, 66529, 3361):
        found = list(candidates(p))
        print(p, len(found), [item for item in found if item[1]])
    p = 63841
    assert p % 840 == 1 and all(p % i for i in range(2, isqrt(p)+1))
    K, k = (p+32)//47, (p+784)//47
    assert k == K+16 and (p+k)//4 == 12*k-196 < 14*(k-14)
    assert ((2, 3, 2, 3*K-2, 47), [(18, 5, 1)]) in list(candidates(p))
    print(p, 'K, k:', K, k)
