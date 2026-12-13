"""Exhaustive primitive Type II pressure test for two-support Gaussian differences."""
from math import gcd, isqrt


def prime(n):
    return n >= 2 and all(n%d for d in range(2, isqrt(n)+1))


def norm(n):
    if n == 0:
        return True
    while n%2 == 0:
        n //= 2
    for t in range(3, isqrt(n)+1, 4):
        if n%t:
            continue
        # Any composite 3 (4) has an earlier 3 (4) prime divisor.
        while n%t == 0:
            if n%(t*t):
                return False
            n //= t*t
    return n%4 == 1


def rows(p):
    for b in range(1, isqrt(p)+1):
        if 4*b*b-2*b > p:
            break
        cut = isqrt(p//b)
        for d in range(b, cut+1):
            e = p//(4*b*d)+1
            f, r = divmod(b+d, 4*b*d*e-p)
            if not r and gcd(b,d) == 1:
                yield b,d,e,f
        for e in range(1, min(cut,(p+2*b)//(4*b*b))+1):
            t = 4*e*b
            for d in range(max(b,cut+1,p//t+1), (p+b)//(t-1)+1):
                f, r = divmod(b+d, t*d-p)
                if not r and gcd(b,d) == 1:
                    yield b,d,e,f


def ratios(p):
    for b,d,e,f in rows(p):
        assert 4*e*f*b*d == p*f+b+d
        for k in {b,d}:
            u,v = 3*k-2*f,k-12*f
            if u*v >= 0 and norm(abs(u)) and norm(abs(v)):
                yield f,k,4*e*f*k-1


def scaled(p, f, k):
    L, T = abs(3*k-2*f), abs(k-12*f)
    g = gcd(L,T)
    return L//g*((p+12)//17), T//g*((3*p+2)//17)


def first_possible(a, c, D, limit):
    # Necessary only; the dot and cross product constraints do not test divisibility in Z[i].
    for s in range(1, limit+1):
        if not norm(s) or s*(a-c)%D:
            continue
        cap = (isqrt(s*a)+isqrt(s*c)+2)**2//(D*D)
        for q in range(1, cap+1):
            y = s*(a-c)//D+D*q
            z = 4*a*s*q-y*y
            if z >= 0 and isqrt(z)**2 == z and norm(q):
                return s,q,y,isqrt(z)


if __name__ == '__main__':
    p = 96769
    assert p%840 in {1,121,169,289,361,529} and p%17 == 5
    assert all(prime(n) for n in (p,(p+12)//17,(3*p+2)//17))
    print('primitive rows', len(list(rows(p))))
    for f,k,D in sorted(ratios(p)):
        a,c = scaled(p,f,k)
        out = first_possible(a,c,D,281)
        assert out is None or out[0] == 281
        print(f,k,D,a,c,out)
    f,k = 43,4
    x,y,u,v = 3475,6864,-23344,-26144
    a,c = scaled(p,f,k)
    assert (x*x+y*y, u*u+v*v) == (281*a,281*c)
    D = gcd(x-u,y-v)
    assert (D+1)%(4*f*k) == (p*f+k)%D == 0
    e,d = (D+1)//(4*f*k), (p*f+k)//D
    X,Y,Z = e*k*d, p*e*k*f, p*e*d*f
    assert 4*X*Y*Z == p*(X*Y+Y*Z+Z*X)
    print('paid', D,e,d,(X,Y,Z))
