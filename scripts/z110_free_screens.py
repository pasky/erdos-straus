"""Finite diagnostics only; not inputs to the asymptotic theorem in FREE.md."""
from pathlib import Path
from math import gcd


def jacobi(a,n):
    s = 1
    while a:
        a %= n
        if not a:
            break
        while a%2 == 0:
            a //= 2
            if n%8 in (3,5):
                s *= -1
        if a%4 == n%4 == 3:
            s *= -1
        a,n = n,a
    return s if n == 1 else 0


def records(n,a):
    X,x,Y,y = 0,1,n,a
    while y:
        yield x,y
        c = (Y+y-1)//y
        X,x,Y,y = x,c*x-X,y,c*y-Y


def hit(n, bound=20000):
    for a in range(2,min(bound+1,n)):
        if jacobi(a,n) == -1:
            b = (-n)%a
            if b and (a+1)%b == 0:
                assert len(list(records(n,a))) in (2,3)
                return a
    return None


def screen(name):
    return [int(line.split()[0]) for line in (Path('data/z58/screens')/name).read_text().splitlines()
            if line and not line.startswith('#')]


def diagnostics():
    for name in ['star_prime_zeros.txt','gstar_zeros.txt','r8_zeros_1e10.txt','composite_zeros_le8e6.txt']:
        inputs = screen(name)
        miss = [n for n in inputs if not hit(n)]
        print(name,len(inputs),'no Jacobi-negative length <=3 through denominator 20000:',len(miss),miss[:10])
    for n in range(3,350,2):
        for a in range(1,n):
            if gcd(a,n) != 1:
                continue
            y = n
            out = []
            for i in range(1,n):
                if (b:=a*i%n)<y:
                    y=b
                    out.append((i,y))
            assert out == list(records(n,a))
            if n in [i*i for i in range(3,19,2)]:
                assert jacobi(a,n)==1
    for n in (11,17,131,241,311,2521,3361,4545):
        print(n, hit(n))
    a=22
    chain = list(records(2521,a))
    print(2521,a,chain,'negative endpoint projections and lengths',
          [(z,len(list(records(2521,z)))) for pt in chain[1:-1] for z in pt if jacobi(z,2521)<0])


if __name__ == '__main__':
    diagnostics()
