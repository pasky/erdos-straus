"""Finite trace-one turns. Construct the second quaternion before decoding ES."""
from fractions import Fraction
from math import gcd, isqrt

from z107_lines import divisors, rows


def turns(p, k, e, n):
    """All paid pairs in §4 modulo swapping, conjugation and C -> -C."""
    assert p > 8 and gcd(k, p) == 1 and (p+k+4*e*n*n) % (4*e*k) == 0
    for L in range(1, isqrt(k)+1, 2):
        radius = isqrt(p*(k-L*L)//(4*e))
        for N in range((radius+n*L) % k - radius, radius+1, k):
            A = (p*L*L+4*e*N*N)//k
            if (A+1) % (4*e):
                continue
            for F in divisors((A+1)//(4*e)):
                for C in range(isqrt(4*F*F//A)+1):
                    hh = 4*F*F - A*C*C
                    if isqrt(hh)**2 != hh:
                        continue
                    for H in sorted({isqrt(hh), -isqrt(hh)}):
                        t, j = -L-2*e*N*H, -2*N+p*L*H
                        if t % A or j % A:
                            continue
                        t //= A
                        j //= A
                        if t % 2 == 0 or (2*n*t-j-k*C) % (2*k):
                            continue
                        assert L*j-2*N*t == H*k and p*L*t+2*e*N*j == -k
                        B = (p*t*t+e*j*j)//k + p*e*C*C
                        assert A*B == 1+4*e*p*F*F and (B+1) % (4*e*F) == 0
                        if B < A:
                            continue
                        u, v = (A+1)//(4*e*F), (B+1)//(4*e*F)
                        x, y, z = e*u*v, p*e*F*u, p*e*F*v
                        assert Fraction(1, x)+Fraction(1, y)+Fraction(1, z) == Fraction(4, p)
                        yield (L, N, t, j, C, H), (u, v, F, 4*x-p)


if __name__ == '__main__':
    for p, k in [(2521, 11), (3361, 3), (200041, 11), (5569, 47), (409, 39), (577, 47)]:
        for e, n, r, ex in rows(p, k):
            result = list(turns(p, k, e, n))
            print((p, k, e, n), 'line', len(ex), 'turns', result)
            line = {(min(u, v), max(u, v), f) for u, v, f in ex}
            paid = {t[:3] for _, t in result}
            assert line <= paid
            if k < min(p, 4*e) and all(k % (j*j) for j in range(2, isqrt(k)+1)):
                assert line == paid
