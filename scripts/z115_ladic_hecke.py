"""z115 LADIC: Hecke labels, Siegel periods and dilation-scale spectrum."""
from collections import Counter
from math import gcd, isqrt

from z114_eisen_theta import jacobi, mul, phi, solutions


def rectangle(c, d, i, y):
    # Strictly interior points of the lattice l=d*k mod c; sizes may exceed c.
    return sum((y-1-d*k)//c-(-d*k)//c for k in range(1, i))


def F(g, j, p):
    # 6p times the V-period; c is positive or g a pure translation.
    a, b, c, d = g
    if not c:
        return -p*b*a
    assert c > 0 and c % p == 0
    i = c//p * (j % p)
    y = d*i % c
    return p*(3-phi(g)-6*(1+rectangle(c, d, i, y))) + 6*(j % p)*y


def transfer(p, q):
    reps = [(1, k, 0, q) for k in range(q)]+[(q, 0, 0, 1)]
    def pull(g, r):
        a, b, c, d = mul(r, g)
        if a % q == c % q == 0:
            return a//q, b, c//q, d
        j = next(x for x in range(q) if (b-a*x) % q == (d-c*x) % q == 0)
        return a, (b-a*j)//q, c, (d-c*j)//q
    gs = [(1, 1, 0, 1)]
    for x in range(1,p):
        b = pow(x, -1, p)
        gs.append((b, (x*b-1)//p, p, x))
    for g in gs:
        lifts = [pull(g, r) for r in reps]
        if g[2]:
            assert Counter(h[2] for h in lifts) == {p: 2, q*p: q-1}
        for j in range(1,p):
            i = j*pow(q, -1, p) % p
            assert F(g, j, p)+q*F(g, i, p) == sum(F(h, i, p) for h in lifts[:-1])+F(lifts[-1], j, p)
    print('T_q transfer', p, q, len(gs)*(p-1))


def spectrum(p, i, y):
    m = i*y
    assert gcd(i, y) == 1 and p > 3*m
    A = pow(i, -1, p)*y % p
    edge = []
    for t in range(1,m+1):
        r = 1+(-t*p*pow(y, -1, i)-1) % i
        s = 1+(-t*p*pow(i, -1, y)-1) % y
        e, rem = divmod(t*p+r*y+s*i, m)
        assert not rem and (not edge or e > edge[-1])
        edge.append(e)
    a, b = pow(i, -1, p), pow(y, -1, p)
    exp = sorted((u*a+v*b) % p for u in range(1,i+1) for v in range(1,y+1))
    assert edge[-1] == p+2 and exp == [2] + edge[:-1]
    for q in range(1,p+1):
        r = rectangle(p, A, q*i, q*y)
        assert r == q-1+2*sum(max(q+1-e, 0) for e in edge)
        if q<p:
            j = (q*i)%p
            k = (q*y)%p
            assert r == ((q*i-1)*(q*y-1)-(j-1)*(k-1))//p+rectangle(p, A, j, k)
    if m == 1:
        return None
    q = (a+b) % p
    d = exp.index(q)
    assert q*m == d*p+i+y
    if q % (4*d) == 0:
        assert jacobi(m,p) == -1
        return i,y,d,q//(4*d)
    return None


def compare(p):
    out = set()
    count = 0
    for i in range(1,isqrt(p//3)+1):
        for y in range(i,(p-1)//(3*i)+1):
            if gcd(i,y)==1:
                count += 1
                row = spectrum(p,i,y)
                if row:
                    out.add(row)
    ref = {(a,b,d,D) for a,b,d,D in solutions(p) if gcd(a,b)==1 and a<=b}
    assert out==ref, (p, out^ref)
    print('spectra and vs Type II, p/pairs/primitive hits', p, count, len(out))


def corners(p,n):
    for q in range(4,n+1,4):
        target = []
        for i in range(1,isqrt(p//3)+1):
            if (q*i-1)%p==0:
                continue
            y = i*pow(q*i-1,-1,p) % p
            if y>=i and 3*i*y<p and gcd(i,y)==1 and jacobi(i*y,p)==-1:
                d, r = divmod(q*i*y-i-y,p)
                assert not r and d>0
                target.append((i,y,q,d))
        if target:
            return target
    return []


if __name__ == '__main__':
    for p in (13,17,41):
        for q in (2,3,5,7):
            transfer(p,q)
    for p in (73,97,193,241):
        compare(p)
    for p in (409,2521,3361,26881,114601,225289):
        print('first corners (i,y,q,d)',p,corners(p,64))
