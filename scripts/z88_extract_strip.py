"""Type I: conservation of the negative block and actual signed stripping."""
from fractions import Fraction
from itertools import product
from math import prod
from scripts.z88_extract import prime


def factors(n):
    p = 2
    while p*p <= n:
        while n%p == 0:
            yield p
            n //= p
        p += 1
    if n > 1:
        yield n


def geometry(s, seed):
    H = {i*i%s for i in range(1,s)}
    D = {1}
    for i in seed:
        assert i%s in H
        D |= {v*j%s for v in D for j in (i, pow(i,-1,s))}
    T = H-D
    w = pow(4*prod(seed),-1,s)
    B = T & {w*pow(i,-1,s)%s for i in T}
    return D,T,B,w


def digits(n):
    r = 0
    while r < n:
        d = min(2*r+1,n-r)
        yield d
        r += d


def build(s):
    h,j = (s-1)//2, (s-3)//8
    L = next(i for i in range(1,h+1) if pow(4,i,s)==1)
    g = h//L
    u = (h-g)//2
    z = next(a for a in range(1,s) if pow(a,u,s)==4 and pow(a,h,s)==1 and
             all(pow(a,h//q,s)!=1 for q in set(factors(h))))
    c = 2*j - ((u-j)%2)
    b = c-u
    R = (j+abs(b))//2
    a = 1 if b>=0 else -1
    seed = [pow(z,a*i,s) for i in digits(R)]
    if R < j:
        seed.append(pow(z,-a*(j-R),s))
    D,T,B,w = geometry(s,seed)
    assert w==pow(z,-c,s) and len(D)==2*j+1 and len(B)==2*j-c
    assert all(pow(z,i*2*j,s) in T for i in (1,3))


def strip(p):
    s = 19
    assert prime(p) and p%840 in (1,121,169,289,361,529)
    x = (p*s+1)//4
    f = list(factors(x))
    print(p, f)
    if p == 25979661214249:
        assert f == [13,13,31,31,31,31,67,11801]
        assert all(pow(i,9,s)==18 for i in f)
        assert geometry(19,[13*31]*2)==geometry(19,[23]*2)
        f = [13*31,13*31,31,31,67,11801]
    n = 0
    for a in product((-1,0,1), repeat=len(f)):
        b = prod(i for i,j in zip(f,a) if j==1)
        t = prod(i for i,j in zip(f,a) if j==-1)
        if (b+t)%s:
            continue
        d,e = (b+t)//s, x//(b*t)
        sol = (d*e*b,d*e*t,p*x)
        assert min(sol)>0 and sum(Fraction(1,i) for i in sol)==Fraction(4,p)
        if p==31486449409:
            assert sum(j!=0 for i,j in zip(f,a) if i!=23)==3 and (b*t)%23==0
        if not n:
            print('split', b,t,sol)
        n += 1
    assert bool(n) == (p!=18080329)


if __name__ == '__main__':
    for s in range(19,10000,8):
        if prime(s):
            build(s)
    print('D,T,B,w',geometry(19,[23,23]))
    for p in (31486449409,18080329,2761152**2+25,25979661214249):
        strip(p)
