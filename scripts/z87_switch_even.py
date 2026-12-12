"""R2: explicit corridor, odd debt, mixed polynomial and inverse-letter controls."""
from fractions import Fraction as Q
from math import gcd, isqrt
from z87_switch import phi, screen, divisors, vp


def prime(n):
    return n >= 2 and all(n%d for d in range(2, isqrt(n)+1))


def packet(p, r, m):
    x, f = (p+m)//4, (1+r**5)//m
    assert 4*x == p+m and m*f == r**5+1 and x%r == 0 and gcd(x, p)==1
    y = p*x*f
    z = Q(y, r**5)
    assert Q(1, x)+Q(1, y)+1/z == Q(4, p)
    return x, z.denominator


def corridor(p, s, g, factors, d=1):
    assert prime(p) and p%840 in [1,121,169,289,361,529]
    t = (p*g+1)//s
    k = s*(t+1)-1
    assert s*t == p*g+1 and phi(s)%g == phi(t)%g == phi(k)%g == 0
    m, n, j = phi(s)//g, phi(t)//g, s*phi(k)//g
    # The two trace coefficients agree across their own return, not across the pivot.
    def L(a, W):
        T = a+(W+1)/a
        return (T*T-T-1)/W
    assert L(s, Q(m,p)) == L(t, Q(n,p)) == L(s, Q(p*g))
    assert L(t, Q(p*(t+1)*g)) == L(k, Q(p*(t+1)*g))
    assert packet(p,s,m)[1] == s**4 and packet(p,t,n)[1] == t**4//d
    x, den = packet(p,k,j)
    if not factors:
        assert (p, t, n, den) == (2689, 1740, 832826978351, k**4)
    else:
        assert t%1024 == 768 and s%8 == 5 and gcd(t,s-1)==4*d and t%d**4 == 0
        w = k//(4*d)
        assert vp(x,2) >= 10 and k == 4*d*w and w%2 and den == w**4
        assert gcd(w,p)==1 and gcd(w,x//k)==1
        assert len(set(factors)) == len(factors)
        for q in factors:
            assert prime(q) and w%q == 0
            w //= q
        assert w == 1
    print('corridor', p, s, m, t, n, k, j, 'v2(x)', vp(x,2), 'den', den)


def inverse():
    for p in (2689, 3361, 2521, *screen('star_prime_zeros')):
        for s in range(3, 100, 2):
            if s%p == 0:
                continue
            for m in divisors(p+s**5):
                if (p+m)%(4*s) or gcd(s,(p+m)//(4*s)) != 1:
                    continue
                f = (p+s**5)//m
                x = (p+m)//4
                y = x*f
                z = Q(p*y,s**5)
                assert z.denominator == s**4 and Q(1,x)+Q(1,y)+1/z == Q(4,p)
                H, k = 4*x//s, (f+1)//s
                D = H*k-s**3
                assert D*s == H+p*k and D*k*s == p*k*k+s**3+D
                print('inverse', p, s, m, k, D)
                break
            else:
                continue
            break
        else:
            print('inverse', p, 'miss')


def mixed_return(p,s,m,r,U,V):
    x, old = packet(p,s,m)
    assert prime(p) and old == s**4 and s*s%r==0 and gcd(U,V)==1
    assert (p*x)%(s*U*V)==0 and V>1
    y = Q(p*x*(s*r*r*U+V),m*V)
    z = y*V/(s*r*r*U)
    assert y.denominator == 1 and y%x and y%r == 0
    assert z.denominator == r*r and Q(1,x)+1/y+1/z == Q(4,p)
    print('mixed return', p, s, r, U, V, y, z)


def mixed():
    for u in (Q(i,j) for i in range(-23,24) for j in range(1,19)):
        P = 1+3*u*u
        a, b = [P*(P+6)+sgn*6*u*(P+2) for sgn in (1,-1)]
        assert a*b == P**4+48
        x, y = [P*(P+6)*v/96 for v in (a,b)]
        z = (P**4+48)/(4*P**4)
        assert 1/x+1/y+1/z == 4 and z.denominator%2 == 0


if __name__ == '__main__':
    corridor(2689,17,11,[])
    corridor(110881,29,31,[3,5,59,971])
    corridor(12103561,117,71,[41,109,48073])
    corridor(2359316048161,77,31,[3,320784199531],19)
    mixed()
    mixed_return(10773657233,27,271,9,499,4)
    mixed_return(359125552801,117,2616911,39,2863313,2)
    inverse()
