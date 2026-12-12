"""Exact scaled controls for BRIDGE §7, iterating the actual prime divisor first."""
from math import gcd, isqrt


def primes(limit):
    flags = bytearray([1])*(limit+1)
    for r in range(2,limit+1):
        if flags[r]:
            yield r
            if r*r <= limit:
                flags[r*r::r] = bytes((limit-r*r)//r+1)


def squarefree(n):
    return all(n % (i*i) for i in range(2, isqrt(n)+1))


def panel(p, W):
    Q = isqrt(p)//2
    E = Q//50
    b, R, D = 3, 5, 3
    assert p % 8 == 1 and p % R in (1,4)
    rows = 0
    costs = [p]*4
    hits = []
    for q in primes(2*Q):
        A = q*R
        if q <= Q or (A+1) % (4*b*W) or pow(p, (q-1)//2, q) != q-1:
            continue
        e = -p * pow(4*b*b, -1, q) % q
        if not (E < e <= 2*E and e % W == 0 and -e*p % D == 1 and squarefree(e)):
            continue
        s = e*b*b
        S, rem = divmod(p+4*s, A)
        if rem:
            continue
        r = (p-1)//4+s
        assert S % 4 == 3 and A*S == 4*r+1
        assert ((A+1) % (4*e*b) == 0) == ((S+p) % (4*e*b) == 0)
        rows += 1
        for i,k in enumerate((A,S)):
            C, X = (k+1)//4, (p+k)//4
            J, L = gcd(s,C), gcd(r,X)
            u,v = s//J,C//J
            assert (p*v+u) % k == 0 and X-r == C-s
            costs[i] = min(costs[i],u)
            costs[i+2] = min(costs[i+2],r//L)
            assert (L % (r//L) == 0) == ((C-s)**2 % r == 0)
            if L % (r//L) == 0:
                hits.append(('moving', i, q, e))
            assert (J % u == 0) == (C % (e*b) == 0)
            if J % u == 0:
                f = C//(e*b)
                assert (p*f+b) % k == 0
                d = (p*f+b)//k
                x,y,z = e*b*d,p*e*b*f,p*e*d*f
                assert 4*x*y*z == p*(x*y+y*z+z*x)
                hits.append(('static', i, q, e))
    print(p, W, rows, costs if rows else '-', hits)


for p in (40524390481,11119687681,3153419441929,6955940568721):
    for W in (1,7):
        panel(p,W)
