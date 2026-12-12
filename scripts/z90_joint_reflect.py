"""Parity-visible frames in a reflection plane of I4, J=diag(2,1,1)."""
from functools import lru_cache
from math import isqrt, gcd
from itertools import product
from z90_joint_frames import triples, weight
from sympy import divisors, factorint


@lru_cache(maxsize=3000)
def vectors(N):
    out = []
    for i in range(1, isqrt(N//2)+1, 2):
        for j in range(1, isqrt(N-2*i*i)+1, 2):
            k = isqrt(N-2*i*i-j*j)
            if 2*i*i+j*j+k*k == N:
                for a,b,c in product((-i,i),(-j,j),sorted({-k,k})):
                    out.extend(((a,b,c),(a,c,b)))
    return out


def pairs(p, x, y):
    for a,b,c in vectors(4*x-p):
        for d,e,f in vectors(4*y-p):
            if 2*a*d+b*e+c*f == -p:
                yield (a,b,c), (d,e,f), (b*f-c*e, 2*(c*d-a*f), 2*(a*e-b*d))


def compare(p,x,y,n):
    Q = 4*x*y-p*(x+y)
    if Q <= 0 or (x+y+8*n*n) % Q:
        return
    h = (x+y+8*n*n)//Q
    if h % 4 != 3:
        return
    z = p*((p*h+1)//4)
    if (x%2)+(y%2)+(z%2)>1:
        return
    total = 0
    for u,v,r in pairs(p,x,y):
        for t in ((n,-n) if n else (0,)):
            a = tuple(-y*i-x*j+t*k for i,j,k in zip(u,v,r))
            if all(i % Q == 0 for i in a):
                b,c,d = (i//Q for i in a)
                assert 2*b*b+c*c+d*d == h
                assert all(2*b*i+c*j+d*k == -1 for i,j,k in (u,v))
                total += 1
    assert total%16 == 0
    if n == 0:
        D,w = weight(p,4,(x,y,z))
        assert (w-12*total)%384 == 0
    return h, z, total//16


def period(p,x,y):
    Q = 4*x*y-p*(x+y)
    visible = []
    for n in range(Q//2+1):
        s = compare(p,x,y,n)
        if s and s[2] % 2:
            visible.append(n)
    complete = linear = 0
    for u,v,r in pairs(p,x,y):
        g = gcd(*r, Q)
        count = sum(all((n*k-y*i-x*j)%Q == 0 for i,j,k in zip(u,v,r)) for n in range(Q))
        assert count in (0,g)
        complete += count
        linear += count > 0
    assert complete%16 == linear%16 == 0
    assert len(visible)%2 == (linear//16)%2 == (complete//16)%2
    total = boundary = lifted = 0
    for g in divisors(gcd(x,y)):
        if Q % (g*g):
            continue
        d = Q//(g*g)
        primes = factorint(d)
        if all(pow(-2*(4*x-p), (q-1)//2, q) == 1 for q in primes):
            cnt = 2**(len(primes)-1)
            total += cnt
            lifted += g*cnt
            if x*g % Q == 0:
                boundary += cnt
    assert (total,lifted) == (linear//16, complete//16)
    assert boundary%2 == (0 in visible)
    print('period', p,x,y,Q,visible,linear//16,complete//16)


def test(p):
    for x,y,z in triples(p,4):
        if y % p == 0:
            continue
        assert z % p == 0
        assert compare(p,x,y,0)[1] == z
    for x in range(p//4+1, 3*p//4+1):
        for y in range(x+1, 20*p):
            if y % p == 0:
                continue
            r = compare(p,x,y,0)
            if not r or not r[2]%2:
                continue
            Q = 4*x*y-p*(x+y)
            for n in range(1,Q+1):
                s = compare(p,x,y,n)
                if s and s[2]%2:
                    print('same pair', p, x, y, Q, r, n, s)
                    return
    print('none',p)


if __name__ == '__main__':
    for p in (73,97,193,241,409):
        test(p)
    for args in [(73,19,464),(73,21,150),(97,25,850),(241,99,154),(577,150,3765)]:
        period(*args)
