"""z115 LADIC: finite tests for the level-shifted quadratic projector."""
from fractions import Fraction
from math import gcd
from z115_ladic_gap import autocor
from z115_ladic_match import divs


def signed(i,n):
    return -sum((-1)**(n*j//(2*i)) for j in range(1,i) if (n*j)%(2*i))


def mobius(n):
    sign = 1
    p = 2
    while p*p<=n:
        if n%p == 0:
            sign = -sign
            n //= p
            if n%p == 0:
                return 0
        p += 1
    return -sign if n>1 else sign


def weight(t, D, g):
    return sum((D+r*t)%g == 0 and gcd((D+r*t)//g,t)==1 for r in range(g))


def direct(n,u,v,g):
    total = Fraction()
    M = 4*u*v
    counts = {}
    nonunit = 0
    for r in range(g):
        N = n+M*r
        S = signed(g*u,N)+signed(g*v,N)
        for h in range(1,M*g+1):
            c, rem = divmod(N*h+u+v,M*g)
            if rem:
                continue
            d = g*h
            V = 1-4*c*g*u
            assert autocor(d,V)==S
            nonunit += gcd(N,g)>1
            total += Fraction(S,d)**2
            t = h//gcd(h,c)
            counts[t] = counts.get(t,0)+1
    for t in range(1,M*g+1):
        e = -t*n%M
        expected = 0
        if e and (u+v)%e == 0 and (u+v)*t//e<=M*g:
            expected = weight(t,(n*t+e)//M,g)
        assert expected==counts.get(t,0)
    return total, sum(counts.values()), nonunit


if __name__ == '__main__':
    count,non = 0,0
    for u,v in [(1,2),(1,3),(1,4),(2,3)]:
        for n in range(1,38,4):
            if gcd(n,u*v)>1:
                continue
            for g in range(1,9):
                _,c,b = direct(n,u,v,g)
                count += c
                non += b
    print('direct shifted tests, total and nonunit',count,non)
    checks = 0
    for t in range(1,41,2):
        for D in range(1,2*t+1):
            for m in range(1,50):
                w = sum(mobius(m//a)*weight(t,D,a) for a in divs(m))
                assert t%m==0 or not w
                assert weight(t,D,m)==weight(t,D,gcd(m,t))
                checks += 1
    print('local multiplicity and Mobius',checks)
    print('small examples: n,u,v,H,L, floor(10^8 * projected sum)')
    for n,u,v in [(73,1,2),(157,1,8),(41,1,11),(337,1,17),(625,1,8),(4545,1,2)]:
        H,L=4,4
        S = sum(mobius(m//a)*direct(n,u,v,a*L)[0] for m in range(1,H+1) for a in divs(m))
        print(n,u,v,H,L,(10**8*S)//1)
