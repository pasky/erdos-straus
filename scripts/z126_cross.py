"""Finite arithmetic for CROSS: two transfers and a blocked nearest recenter."""
from math import gcd, isqrt


def prime(p):
    return p > 1 and all(p % i for i in range(2, isqrt(p) + 1))


def div(n):
    for i in range(1, isqrt(n) + 1):
        if n % i == 0:
            yield i
            if i*i < n:
                yield n//i


def miss(D, m):
    R = {i % m for i in div(D)}
    assert all((-i % m) not in R for i in R)
    return len(R)


def chart(p, f, g):
    a, b, c, d = p, 0, 0, 1
    for i, t in enumerate(f):
        if i % 2:
            b, d = b - 2*t*a, d - 2*t*c
        else:
            a, c = a + 2*t*b, c + 2*t*d
    for i, t in enumerate(g):
        if i % 2:
            c, d = c + 2*t*a, d + 2*t*b
        else:
            a, b = a - 2*t*c, b - 2*t*d
    return a, b, c, d


def minimum(p, K, n, h, x, r):
    # OFFAXIS pins n,h on the trace. Independently test all reduced pairs there.
    assert prime(p) and all(K % (d*d) for d in range(2, isqrt(K)+1))
    s = h*n
    assert [(a, b) for a in range(1, p//(K*n)+1)
            for b in range(1, p//(K*n*a)+1, 2)
            if 2*a <= s*b and b <= 2*K*s*a and gcd(b, h) == 1
            and 4*K*a*(s*b-a) == p*h+b*b] == [(x, r)]


def cross(p, K, n, h, x, r, Q):
    B, rem = divmod(p-r*Q, 4*x)
    tau, rem2 = divmod(-Q*h-r, 4*x)
    assert not rem and not rem2 and B > 0
    assert K*(n*h*r-x) + tau*r == B*h
    u = 4*B//Q + 1
    u += (u+1) % 2
    t = u*Q - 4*B
    H = r + u*x
    if gcd(u, t*x) != 1:
        return set()
    v = ((3*t*x-1)*pow(u, -1, 4*t*x)-1) % (4*t*x) + 1
    w = (-u*r-1) % (4*x) + 1
    found = set()
    for i in (v, H//w):
        if i < 1 or H % i or (i-v) % (4*t*x):
            continue
        s = H//i
        k, rem = divmod(s+u*r, 4*x)
        if rem or not k or B % k:
            continue
        c = B//k
        j, e = x*Q-c*r, (u*i+1)//(t*x)
        y = (Q+u*c)//t
        assert y*t == Q+u*c and i+y == j*e and 4*k*i*y == p*e+1
        X, Y, Z = k*j*i, k*j*y, p*k*i*y
        assert X*Y % p and 4*X*Y*Z == p*(X*Y + Y*Z + Z*X)
        found.add((k, i, y, e, j))
    print('p, Q, B, tau, u, t, H, v, w, payments:', p, Q, B, tau, u, t, H, v, w, sorted(found))
    return found


def single():
    p, K, n, h, x, r = 32089, 65, 6, 19, 7, 3
    minimum(p, K, n, h, x, r)
    assert cross(p, K, n, h, x, r, 19) == {(26, 338, 3541, 3879, 1)}
    for D in ((p*h+1)//4, p*((p+h)//4), p*((h+1)//4)):
        miss(D, h)
    # Use trial division for the two initial coordinates, known factors for the third.
    for a in (x, n*h*r-x):
        W = K*n*r*a
        print('initial W, residue count:', W, miss(p*W, 4*W-p))
        R = 4*K*n*h*a-r
        W = K*n*R*a
        if W < 2*p*p:
            assert W == 2*3**3*5*7*13*23053 and prime(23053)
            classes = {d*f*g % (4*W-p) for d in div(2*3**3*5*7*13)
                       for f in (1, 23053) for g in (1, p)}
            assert not any(-d % (4*W-p) in classes for d in classes)
            print('unreduced W, residue count:', W, len(classes))
        b = n*h*R-a
        assert K*n*R*b >= 2*p*p and b > a
        # Next root at b increases; its retained end b exceeds the bound too.
        assert 4*K*n*h*b-R > R


def positive():
    p = 7681
    f = (2219, 11, 44, 1, 2, 2, 1)
    assert chart(p, f, f[::-1]) == (p, 0, 0, 1)
    assert chart(p, (1962,), (1, 2)) == (-167, -2, 3256, -7)
    minimum(p, 23, 12, 3, 1, 7)
    assert cross(p, 23, 12, 3, 1, 7, 167) == {(74, 2, 1025, 79, 13)}
    E = 4*f[0]*f[-1]-p
    for D in ((p*E+1)//4, p*((p+E)//4), p*((E+1)//4)):
        miss(D, E)
    # SWITCH positive private input gap, even allowing a nonprivate partner.
    for i in range(1, len(f)):
        _, _, c, d = chart(p, f[:i], ())
        u, v = c*pow(2*d, -1, p) % p, d*pow(2*c, -1, p) % p
        if u > p//2:
            u, v = p-u, p-v
        if v <= p//2:
            e = (4*u*v-1)//p
            assert not any((u+b) % e == 0 for b in div(u*v))


def blocked():
    p = 753001
    for x, r in ((10, 1717), (13, 1319)):
        for Q in range(p*pow(r, -1, 4*x) % (4*x), p//r+1, 4*x):
            B = (p-r*Q)//(4*x)
            for k in div(B):
                c = B//k
                for u in range(4*B//Q+1, (4*k*x-1)//r+1):
                    assert (r+u*x) % (4*k*x-u*r) or (Q+u*c) % (u*Q-4*B)


if __name__ == '__main__':
    single()
    positive()
    blocked()
