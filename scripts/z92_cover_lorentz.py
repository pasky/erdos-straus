"""Greedy determinant -1, rational directions at ellipse denominator C=p."""
from collections import Counter
from math import gcd, isqrt


def directions(p):
    root = next(r for r in range(p) if (r*r+2) % p == 0)
    for U in range(-isqrt(6*p*p-1), isqrt(6*p*p-1)+1):
        limit = isqrt((6*p*p-U*U-1)//2)
        if U % p == 0:
            for V in range(-limit, limit+1):
                if V % p:
                    yield U,V
        else:
            for r in {0, U*pow(root,-1,p) % p, -U*pow(root,-1,p) % p}:
                for V in range((r+limit)%p-limit, limit+1, p):
                    yield U,V


def test(p):
    assert p % 24 == 1 and all(p % i for i in range(2, isqrt(p)+1))
    x = (p+3)//4
    y = (p*x+2)//3
    z = (p*x*y-1)//2
    counts = Counter()
    for U,V in directions(p):
        assert gcd(U,V,p)==1 and U*U + 2*V*V < 6*p*p
        counts['sieve'] += 1
        C = p
        h = (2*U+p*(V+p*x*C+2*C),3*(V+p*x*C),6*C)
        assert min(h)>0
        u = [4*v*a-p*sum(h) for v,a in zip((x,y,z),h)]
        D = -sum(a*b for a,b in zip(u,h))
        assert D == 12*(6*C*C-U*U-2*V*V)
        F = [p*D-u[i-2]*u[i-1] for i in range(3)]
        if min(F)<=0:
            continue
        counts['positive'] += 1
        out = [divmod(4*p*D*h[i-2]*h[i-1], F[i-2]*F[i-1]) for i in range(3)]
        counts['integral '+str(sum(not rem for _,rem in out))] += 1
        if all(not rem for _,rem in out):
            X,Y,Z = (v for v,_ in out)
            assert 4*X*Y*Z==p*(X*Y+Y*Z+Z*X)
            print('solution',p,U,V,X,Y,Z)
    print(p,dict(counts))


for p in (73,97,193,241,409,577,1009,2521,3361):
    test(p)
