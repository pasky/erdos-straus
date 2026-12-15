"""Point control for notes/z108/POWER.md; run without -O. No search needed."""

from functools import cache
from math import gcd, prod

from sympy import factorint


@cache
def factors(n):
    assert n >= 1
    ff = tuple((int(r), int(e)) for r, e in sorted(factorint(n).items()))
    assert prod(r**e for r, e in ff) == n
    for r, e in ff:
        assert 1 < r <= n and e > 0
        prime(r)
    return ff


@cache
def prime(n):
    # Full Lucas criterion, recursively checking the proposed factors of n-1.
    if n == 2:
        return
    assert n >= 3 and n % 2
    ff = factors(n - 1)
    for a in range(2, min(n, 10000)):
        if pow(a, n - 1, n) == 1 and all(
            gcd(n, pow(a, (n - 1) // r, n) - 1) == 1 for r, _ in ff
        ):
            return
    raise ValueError(f'no witness for {n}')


def main():
    assert __debug__
    t = 66598700
    p = 144*t**4 + 1
    X, K = (p+3)//4, (3*p+1)//4
    x, y, u, v = 1-6*t*t, 2*t, 1, 6*t*t
    assert x*x+3*y*y == X and u*u+3*v*v == K and p % 840 == 1
    for n in p, X, K:
        prime(n)
    print('t p X K', t, p, X, K)
    sources = {abs(3*y+s*u) for s in (-1, 1)} | {abs(v+s*x) for s in (-1, 1)}
    M = (p-1)//4
    for sign in (-1, 1):
        c, D = abs(x*u-3*sign*y*v), abs(x*v*sign+y*u)
        i, j = (M-D)//2, (M+D)//2
        assert c*c+3*D*D == X*K and c*c == p+12*i*j and 0 < i < j and i+j == M
        print('i j c', i, j, c)
        sources.update((c-1, c, c+1))
    qs = set()
    for n in sorted(sources):
        ff = factors(n)
        qs.update(r for r, _ in ff)
        print(n, ff)
    assert all(pow(r, (p-1)//2, p) == 1 for r in qs)
    print('distinct primes, all positive:', len(qs))
    print('least nonresidue:', next(a for a in range(2, 100) if pow(a, (p-1)//2, p) == p-1))
    # QuickII counter-control: split 7/W after 1/W, then rescale by p.
    W, R = (p+7)//4, 250174916
    assert W*W % R == (W+R) % 7 == (W+W*W//R) % 7 == 0
    Y, Z = p*((W+R)//7), p*((W+W*W//R)//7)
    assert 4*W*Y*Z == p*(W*Y + W*Z + Y*Z)
    print('Type II at k = 7:', W, Y, Z)
    # REVIEW_POWER_OPUS: confinement of K does not imply failure of ScaledFrame.At.
    s, a, b, d, A = 159, 3767104423807045491457551063830, 17, 47, 4
    assert p+s == 4*A*a*d and b*b+4*d == 3*s and gcd(s, 2) == 1
    assert ((2*a*b)**2-4) % s == (4*a*a*d+1) % s == (A+p*a) % s == 0
    v = (A+p*a)//s
    W, Y, Z = A*a*d, A*v*d, p*a*v*d
    assert 4*W*Y*Z == p*(W*Y + W*Z + Y*Z)
    print('ScaledFrame.At p 3 2:', s, a, b, d, A)


if __name__ == '__main__':
    main()
