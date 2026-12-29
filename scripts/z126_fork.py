#!/usr/bin/env python3
"""Finite arithmetic controls for notes/z126/FORK.md. No graph enumeration."""
from fractions import Fraction
from math import gcd, isqrt


def prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n) + 1))


def divisors(n):
    assert n > 0
    out = [1]
    d = 2
    while d*d <= n:
        piece = out[:]
        while n % d == 0:
            n //= d
            piece = [v*d for v in piece]
            out.extend(piece)
        d += 1
    if n > 1:
        out.extend([v*n for v in out])
    return sorted(out)


def pay(p, a, b, k, h):
    c, rem = divmod(a+b, h)
    assert min(a, b, k, c) > 0 and not rem and 4*k*a*b == p*h+1
    ds = (k*a*c, k*b*c, p*k*a*b)
    assert sum(Fraction(1, x) for x in ds) == Fraction(4, p)
    assert [x % p == 0 for x in ds] == [False, False, True]
    print('I', p, ds)


def inventory(n, h, m=1):
    ds = divisors(n)
    return [(a, b) for a in ds for b in ds if n % (a*b) == (a+m*b) % h == 0]


def three_faces(p, h):
    assert h % 4 == 3 and gcd(h, p) == 1
    i, j, s = (p*h+1)//4, (p+h)//4, (h+1)//4
    return [inventory(i, h), inventory(j, h), inventory(j, h, p),
            inventory(s, h), inventory(s, h, p)]


def e(p, f, g):
    d, x, y, z = 1, 0, 0, -p
    for v in f:
        d, x, y, z = 2*v*d-x, d, 2*v*y-z, y
    for v in g:
        d, x, y, z = 2*v*d-y, 2*v*x-z, d, x
    assert x*y-d*z == p
    return d, x, y, z


def symmetric_three(p, f, j):
    g = f[::-1]
    assert len(f) == 7 and min(f) > 0
    assert e(p, f[:-1], g[:-1])[:3] == (1, 2*f[-1], 2*g[-1])
    for i in range(7):
        for k in range(7):
            d = e(p, f[:i], g[:k])[0]
            assert d > 0 and gcd(p, d) == 1
    a, x, y, z = e(p, f[:j], g[:5-j])
    q, r = 2*f[j]*a-x, 2*g[5-j]*a-y
    assert q*r == p+a*a
    if not j % 2:
        x, y, q, r = y, x, r, q
    print('cut', p, (a, x, y, z), (q, r))
    return a//2, (q, r)


def normalized(p):
    # All Type I parameters with pk = 1 mod h, no restriction on products.
    by_k, by_a = [], []
    for k in range(1, p//2+1):
        for h in divisors(p*k-1):
            t, r = divmod(p*h+1, 4*k)
            if not r:
                for a in range(1, isqrt(t)+1):
                    if not t % a and not (a+t//a) % h:
                        by_k.append((a,t//a,k,h))
        for a in range(1, p//(2*k)+1):
            for h in divisors(gcd(p*k-1, 4*k*a*a+1)):
                b, r = divmod(p*h+1, 4*k*a)
                if b >= a and not r:
                    by_a.append((a,b,k,h))
    assert sorted(by_k) == sorted(by_a)
    print('normalized', p, by_k)
    return sorted(by_k)


def cuts():
    for p, f, j in [(3361, (1126,4,3,72,17,1,1), 2),
                    (7681, (2219,11,44,1,2,2,1), 1)]:
        assert prime(p)
        assert all(m % 4 == 1 for m in divisors(p+4))
        a, pair = symmetric_three(p, f, j)
        assert a == 2 and all(prime(q) and q % 8 == 3 for q in pair)
        for h in pair:
            matches = three_faces(p, h)
            print('faces', p, h, matches)
            if p == 7681 or h != 11:
                assert not any(matches)
    b, pair = symmetric_three(3361, (1345,4,63,1,1,1,1), 1)
    assert b == 3 and 79 in pair
    pay(3361, 9, 13, 79, 11)
    assert normalized(3361) == [(9,13,79,11), (9,79,13,11)]
    assert not normalized(7681)
    heights = [i for i in range(1, 12) if any(j % 4 == 3 for j in divisors(7681+4*i*i))]
    assert heights == [2, 5, 11]
    b, pair = symmetric_three(7681, (2022,61,13,2,8,5,1), 1)
    assert b == 5 and set(pair) == {31, 251}
    for h in pair:
        assert not any(three_faces(7681, h))
    a, pair = symmetric_three(7681, (2272,2,1,1,1,2,1), 0)
    assert a == 11 and 71 in pair
    levels = {q for i in range(1,12) for q in divisors(7681+4*i*i)}
    fit = []
    for h in levels:
        if h % 4 == 3:
            y = (7681*h+1)//4
            fit.extend((a,b,y//(a*b),h) for a,b in inventory(y,h)
                       if a <= b and y//(a*b) in levels)
    assert fit == [(2,2199,31,71)]
    pay(7681, 2, 2199, 31, 71)
    a, pair = symmetric_three(4545, (1,3,7,1,1,10,1241), 4)
    assert a == 13 and set(pair) == {23, 227}
    for h in pair:
        assert not inventory((4545*h+1)//4, h)


def inverse(p, k, n, h, x, r):
    y = n*h*r-x
    assert 4*k*x*y == p*h+r*r and gcd(r, h) == 1
    assert x <= y and r <= 2*k*n*h*x and min(x, r) > 0
    return y


def two_marks(p, k, n, d, b, u):
    assert prime(p) and prime(k) and p % 4 == 1
    q = 4*k*n*n*d*d - 1
    h = d*(q+2)
    v = b+n*d*u
    assert p*d == 4*k*q*b*v-(q+2)*u*u
    r, t = 4*k*n*d*v+u, 4*k*n*d*b-u
    assert (p*d+2*u*u) == q*(4*k*b*v-u*u)
    assert d*(p+8*k*n*n*d*u*u) == q*(4*k*b*v+u*u)
    for x, root in ((b, r), (v, t)):
        y = inverse(p, k, n, h, x, root)
        if p == 974089:
            for w in (x, y):
                f = 4*k*n*root*w-p
                assert f*h == 4*k*w*w+root*root
                lhs = {s % f for s in divisors(k*w*w)}
                rhs = {(root*root*j*m) % f for j in divisors(k*n*n*root*root)
                       for m in (1, pow(p, -1, f))}
                assert not lhs & rhs
                slot = k*n*w*root
                assert gcd(p*slot, f) == 1
                ds = divisors(slot)
                # Products of two divisors of slot cover the divisors of its square.
                assert not any((p*slot + a*b*c) % f == 0
                               for c in (1,p,p*p) for a in ds for b in ds)
                print('OFFAXIS and full slot miss', root, w, f)
    print('fork', p, h, b, v, r, t, q)
    return h, q


def peel():
    p = 974089
    h, q = two_marks(p, 11, 1, 3, 4, 13)
    assert h == 1191 and q == 395
    for e0 in divisors(h):
        if e0 % 4 == 3:
            assert not inventory((p*e0+1)//4, e0)
    assert inverse(p, 17, 1102, 3, 1, 13) == 42977
    x = 17*1102*13
    assert 4*x-p == gcd(q, 2*3*13+1) == 79
    assert (2 + 551) % 79 == 0 and x % (2*551) == 0
    a, b = 2, 29
    j, rem = divmod(a+p*b, 79)
    assert not rem and x % (a*b) == 0
    ds = x, p*(x//a)*j, (x//b)*j
    assert sum(Fraction(1, v) for v in ds) == Fraction(4, p)
    print('I', p, ds)
    p = 5164928370289
    h, q = two_marks(p, 11, 1, 3, 29839, 13)
    f = gcd(q, 2*3*13+1)
    k = (3*f - 13**2)//4
    n = (p+f)//(4*k*13)
    assert (f, k, n) == (79, 17, 5842679152) and n % 16 == 0
    inverse(p, k, n, 3, 1, 13)
    x, a = k*n*13, 16*k*13
    j, rem = divmod(a+p, f)
    assert not rem and x % a == 0
    ds = x, p*(x//a)*j, x*j
    assert sum(Fraction(1, v) for v in ds) == Fraction(4, p)
    print('I', p, ds)


if __name__ == '__main__':
    cuts()
    peel()
