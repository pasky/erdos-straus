"""Exact canonical word-pair splices at a fixed p (trial bounds for small controls)."""
from collections import defaultdict
from fractions import Fraction
from math import gcd, isqrt


def length(p, x):
    n = 0
    while x and n < 4:
        p, x = x, (-p) % x
        n += 1
    return n  # capped at 4


def splice(p, x, y):
    g = gcd(x, y)
    u, v = pow(x, -1, p), pow(y, -1, p)
    h, j = x*u//p, y*v//p
    K, T = x*j + y*h - x*y, u+v-p
    assert p*K+x+y == T*x*y
    if g % 2 or T <= 0 or 2*K != g*T:
        return None
    a, b = x//g, y//g
    D, c = g//2, K//g
    assert c*2 == T and c > 0 and (a+b) == c*(4*D*a*b-p)
    ans = (D*a*b, p*D*a*c, p*D*b*c)
    assert sum(Fraction(1,z) for z in ans) == Fraction(4,p)
    assert pow(x*y, (p-1)//2, p) == p-1
    return (x,y,u,v,h,j,K,T,a,b,c,D,ans)


def pairs(X):
    ds = {f for i in range(1, isqrt(X)+1) if X%i == 0 for f in (i, X//i)}
    for a in sorted(ds):
        for b in sorted(ds):
            if a < b and X%(a*b)==0 and gcd(a,b)==1:
                yield a,b


def canonical(p):
    for X in range(p//4+1, p//2+1):
        e = 4*X-p
        for a,b in pairs(X):
            if (a+b)%e == 0:
                z = splice(p,2*X//b,2*X//a)
                assert z is not None
                yield z


def outer(p):
    for X in range(p//4+1,p//2+1):
        e = 4*X-p
        for a,b in pairs(X):
            x,y = 2*X//b,2*X//a
            u,v = pow(x,-1,p),pow(y,-1,p)
            T = u+v-p
            if T<=0 or T%2 or pow(a*b,(p-1)//2,p)!=p-1:
                continue
            c = T//2
            n,rem = divmod(e*c-a-b,p)
            assert not rem and n >= 0
            if n:
                yield n,(X,a,b,c,x,y)


def chords(p, donors):
    for R in donors:
        X,a,b,c,x,y = R
        for Q in donors:
            Y,h,j,k,z,w = Q
            if c<=k or X==Y or len({x,y,z,w})<4:
                continue
            Z,rem = divmod(c*X-k*Y,c-k)
            if rem or not p<4*Z<2*p:
                continue
            for u,v in ((a-h,b-j),(a-j,b-h)):
                if min(u,v)<=0:
                    continue
                g = gcd(u,v)
                if (c-k)%g or Z % (u*v//(g*g)):
                    continue
                U,V = sorted((u//g,v//g))
                assert U<V
                sol = splice(p,2*Z//V,2*Z//U)
                assert sol is not None
                yield R,Q,sol


def unbalanced(p,donors,baseline,relax=False):
    pool = sorted((c+n,a,b,c,x,y,X,n) for n,ds in donors.items()
                  for X,a,b,c,x,y in ds if relax or X not in baseline)
    for i,L in enumerate(pool):
        s,a,b,c,x,y,X,n = L
        for l in range(i-1,-1,-1):
            R = pool[l]
            t,h,j,k,z,w,Y,m = R
            r = s-t
            if 3*r >= a+b:
                break
            if not r or X==Y or (n==m and not relax) or len({x,y,z,w})<4:
                continue
            Z,rem = divmod(c*X-k*Y,r)
            if rem or Z in (X,Y) or not p<4*Z<2*p:
                continue
            for u,v in ((a-h,b-j),(a-j,b-h)):
                if min(u,v)<=0:
                    continue
                g = gcd(u,v)
                if r%g or Z%(u*v//(g*g)):
                    continue
                U,V = sorted((u//g,v//g))
                assert U<V
                sol = splice(p,2*Z//V,2*Z//U)
                assert sol is not None and Z in baseline
                yield L,R,Z,u,v


def main():
    for p in (193,241,409,577,1201,2521,3361,3529,5569,7681,23929,66529,102001):
        rows = list(canonical(p))
        if p <= 577:
            brute = [z for x in range(2,p,2) for y in range(x+2,p,2)
                     if (z:=splice(p,x,y))]
            assert sorted(brute)==sorted(rows)
        strict = [z for z in rows if min(length(p,x) for x in z[:2])==4]
        donors = defaultdict(list)
        for n,R in outer(p):
            if min(length(p,x) for x in R[-2:])==4:
                donors[n].append(R)
        good = [(n,z) for n,ds in donors.items() for z in chords(p,ds)]
        print(p,len(rows),len(strict),len(donors.get(1,[])),sum(map(len,donors.values())),len(good),good[:1])
        if p <= 7681:
            mixed = list(unbalanced(p,donors,{z[-1][0] for z in rows}))
            print('mixed',len(mixed),mixed[:1])
        if p in (193,241,1201):
            loose = defaultdict(list)
            for n,R in outer(p):
                loose[n].append(R)
            assert not list(unbalanced(p,loose,{z[-1][0] for z in rows},relax=True))
            print('all lengths, all defects, no window deletion: no new window')


if __name__ == '__main__':
    main()
