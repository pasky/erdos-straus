"""Evaluate the 4- and 8-traces by exact cyclic convolution; no height cut."""
from math import gcd

from z114_eisen_theta import jacobi, solutions


def hardy(n, i, L):
    return -sum((-1)**((n*h)//((L//2)*i)) for h in range(1,i))


def lifts(n, L):
    return [0]+[i+n*hardy(n,i,L) for i in range(1,n)]


def trace_table(p, L):
    W = [1-2*int(2 <= m % L <= L//2+1)-int(m == 1) for m in range(p)]
    a = [0]+[pow(i,-1,p) for i in range(1,p)]
    U = [[]]+[[j*a[i] % p for j in range(1,i+1)] for i in range(1,p)]
    f = lifts(p,L)
    if L == 4:
        for i in range(1,p):
            assert (f[i]-jacobi(i,p)) % 4 == 0
            assert f[i] == p*(1+p//2)-2*sum(4*i*k % p for k in range(1,p//2+1))
    valid = 0
    equal = []
    for i in range(1,p):
        H = [sum(W[(b+k) % p] for b in U[i]) for k in range(p)]
        for y in range(i,p):
            q = (a[i]+a[y]) % p
            Z = sum(H[b] for b in U[y])
            assert (Z+1)*p == f[i]+f[y]-i-y
            hit = f[i]+f[y] > 0 and (f[i]+f[y]) % (L*i*y) == 0
            if not q or q % L:
                assert not hit
                continue
            valid += 1
            g = gcd(i,y)
            d, r = divmod(q*i*y-i-y,p)
            assert r == 0 and d > 0 and d % g == 0
            assert Z <= d-1 and (Z == d-1) == (q % (L*(d//g)) == 0) == hit
            if Z == d-1:
                equal.append((i,y,q,d))
    prim = {(i,y,d,q//(4*d)) for i,y,q,d in equal if gcd(i,y)==1}
    ref = {(a,b,d,D) for a,b,d,D in solutions(p) if gcd(a,b)==1 and a<=b and 4*D % L == 0}
    assert prim == ref, (p,L,prim^ref)
    print('p L admissible equal primitive', p, L, valid, len(equal), len(prim))


if __name__ == '__main__':
    for p in (13,17,29,41,73,113,193,241,281,409):
        trace_table(p,4)
        if p%8 == 1:
            trace_table(p,8)
    for n in (625,4545):
        f = lifts(n,4)
        units = [i for i in range(1,n) if gcd(n,i)==1]
        count = sum(f[i]+f[y] > 0 and (f[i]+f[y]) % (4*i*y) == 0
                    for i in units for y in units if i<=y)
        assert count == 0
        print('composite unit-pair matches',n,count)
