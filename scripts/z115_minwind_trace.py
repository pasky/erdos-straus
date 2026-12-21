"""Finite checks for the unbased and based trace comparison in MINWIND."""

from collections import Counter
from math import gcd, isqrt

from z115_minwind_splice import F, G, mul


def reduced(p):
    # gCD r x < p.  Solve the quadratic in x, keeping the smaller root.
    for D in range(3, p, 4):
        for C in range(1, (p-1)//D + 1):
            for g in range(1, (p-1)//(C*D) + 1):
                for r in range(1, (p-1)//(g*C*D) + 1, 2):
                    xy, rem = divmod(p+D*r*r, 4*C)
                    s = g*D*r
                    d = s*s-4*xy
                    if rem or d < 0 or isqrt(d)**2 != d:
                        continue
                    x, y = (s-isqrt(d))//2, (s+isqrt(d))//2
                    if r <= 2*g*C*x:
                        assert 4*C*x*y-D*r*r == p
                        yield g, D, C, r, x, y


def verify(p, g, D, C, r, x, y):
    assert 4*C*x*y-D*r*r == p and x+y == g*D*r
    assert x <= y and r <= 2*g*C*x
    M = r, -2*C*x, 2*y, -D*r
    X = mul(F(g), G(g*C*D))
    Y = mul(G(-g*C), F(-g*D))
    assert mul(M, X) == mul(Y, M)
    t = 4*g*C*x-r
    assert tuple(-i for i in mul(Y, M)) == (t, -2*C*(g*D*t-x), 2*x, -D*t)
    return gcd(*M)


def main():
    for p in (25, 625, 285, 3361, 4545):
        rows = list(reduced(p))
        print('level', p, 'reduced', len(rows))
        for row in rows:
            g, D, C, r, x, y = row
            print('g D C r x y', *row, 'N', g*g*C*D, 'content', verify(p, *row))
        print('repeated parameters', sorted(z for z, k in Counter(
            (g, D*C) for g, D, C, *_ in rows).items() if k > 1))
    M = 47
    p = 1209542881
    assert p % 840 == 1 and all(p % q for q in range(2, isqrt(p)+1))
    for j, g, r, x, y in [(3, 185, 5, 8694, 34781), (5, 34409, 1, 187, 1617036)]:
        assert verify(p, g, M, 1, r, x, y) == 1
        X, Y, Z = x*y, g*x//r, g*y//r
        assert 4*X*Y*Z == p*Y*Z+X*(Y+Z)
        N = g*g*M
        assert Y+Z == N
        # Power in Z[sqrt(M*(M-1))], via direct pair multiplication.
        a, b = 1, 0
        for _ in range(j):
            a, b = a*(2*M-1)+2*b*M*(M-1), 2*a+b*(2*M-1)
        assert a == 2*N-1 and b*b*M*(M-1) == 4*N*(N-1)
        print('power', j, 'N', N, 'X Y Z', X, Y, Z)


if __name__ == '__main__':
    main()
