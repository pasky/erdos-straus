"""WINDSEMI: positive nullwords, Hardy checks and ET falsifiers (pure integers)."""
from fractions import Fraction
from math import gcd, isqrt
from pathlib import Path


HARD = (73, 193, 241, 409, 577, 2521, 3361, 5569, 9601, 21841)
STAR = tuple(int(r) for r in Path('data/z58/screens/star_prime_zeros.txt').read_text().splitlines() if r.isdigit())
I = (1, 0, 0, 1)


def mul(M, N):
    a, b, c, d = M
    e, f, g, h = N
    return a*e+b*g, a*f+b*h, c*e+d*g, c*f+d*h


def shear(k, x):
    return (1, -2*x, 0, 1) if k % 2 else (1, 0, 2*x, 1)


def check(X, modulus, expected=None):
    M = I
    word = [shear(k, x) for k, x in enumerate(X)]
    assert min(X) > 0 and not len(X) % 2
    turns = 0
    for step in word:
        N = mul(M, step)
        turns += M[2] <= 0 < N[2]
        M = N
    assert M == I and turns == 1, (X, M, turns)
    width = True
    for j in range(len(X)):
        M = I
        for step in word[j:]+word[:j]:
            M = mul(M, step)
            if any(modulus % a.denominator for a in M):
                width = False
    if expected is not None:
        assert width == expected
    return width


def divs(n):
    for i in range(1, isqrt(n)+1):
        if n % i == 0:
            yield i
            if i*i < n:
                yield n//i


def hardy(n, i):
    # J_i(n), with all division by positive integers. Threshold summation
    # avoids long loops when the index is much larger than n.
    assert gcd(n,i) == 1 and n % 4 == 1
    if i < n:
        return -sum((-1)**(n*j//(2*i) % 2) for j in range(1, i))
    return 1-i+2*sum((-1)**(k % 2)*(2*i*k//n) for k in range(1,(n+1)//2))


def screen(n, kind, bound):
    # I: e|a+b, n e+1=4Dab, e<bound. II: n=-4ur mod q, u,r|(q+1)/4.
    for k in range(3, bound, 4):
        h = (n*k+1)//4 if kind == 1 else (k+1)//4
        ds = sorted(divs(h))
        for u in ds:
            for r in ds:
                if kind == 1:
                    if (u+r) % k:
                        continue
                    g = gcd(u, r)
                    a,b = u//g, r//g
                    D = h//(a*b)
                    c = (a+b)//k
                    v, s = h//u, h//r
                    q = n*k
                    X = (u, v, Fraction(u+r,q), s, r, Fraction(v+s,q))
                else:
                    if (n+4*u*r) % k:
                        continue
                    a = gcd(u,r)
                    D = u*r//(a*a)
                    c = h//(a*D)
                    b = (n*c+a)//k
                    X = (b, c*D, a, Fraction(D*b,n), n*c, Fraction(D*a,n))
                assert 4*D*a*b*c == (n*(a+b)+c if kind == 1 else n*c+a+b)
                check(X, n, True)
                if gcd(a*b,n) == 1:
                    assert hardy(n,a)+hardy(n,b)==c
                    return (k,a,b,c,D)
    return ()


def brute(n, L):
    # Independent exhaustive three-unit-fraction count. Small controls only.
    out = []
    for x in range(n//L+1, 3*n//L+1):
        a, b = L*x-n, n*x
        for y in range(max(x,b//a+1), 2*b//a+1):
            z, r = divmod(b*y, a*y-b)
            if not r:
                out.append((x,y,z))
    return out


def main():
    print('positive I / II contacts (e or q < 4000; then a,b,c,D); first unit witness only')
    for n in dict.fromkeys(HARD+STAR+(4545, 9, 25, 49, 121, 625)):
        row = tuple(screen(n,kind,4000) for kind in (1,2))
        print(n,*row)
        if n in HARD+STAR:
            assert row[1]
        if n in STAR:
            assert row[1][3] > 1
        if isqrt(n)**2 == n:
            assert row == ((),())
        if n == 4545:
            assert row[0] and not row[1]
    for n in (131,241):
        print('brute',n,'4/n and 8/n solution counts',len(brute(n,4)),len(brute(n,8)))
        assert not brute(n,8)
    # Scaled exponents (multiply A and B exponents by n).
    print('level : runs, nonintegral, width-one, and scaled exponents (w=1)')
    for n,E,expected in (
        (9, (9,18,9,3,54,3), True),
        (9, (1,594,21,1,594,21), None),
        (25, (2,3375,160,1,6750,80), None),
        (49, (2,103929,301,2,103929,301), None),
        (5, (1,5,5,1,25,7,1,75), False),
        (13, (1,169,1,52,117,1,65,26), True),
        (73, (1,5329,1,1168,584,2,5329,1,1533,1460), True),
    ):
        ok = check([Fraction(t,n) for t in E], n, expected)
        print(n,':',len(E),sum(t%n!=0 for t in E),ok,E)


if __name__ == '__main__':
    main()
