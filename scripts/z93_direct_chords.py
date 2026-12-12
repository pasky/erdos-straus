"""One-odd 2/p donors only. No ordinary ES search used in constructing lines."""
from fractions import Fraction
from itertools import combinations, permutations, product
from math import gcd, isqrt, lcm
from subprocess import check_output
import sys


def dot(x,y):
    return sum(a*b for a,b in zip(x,y))


def cross(x,y):
    a,b,c = x
    u,v,w = y
    return b*w-c*v, c*u-a*w, a*v-b*u


def primitive(x):
    common = gcd(*x)
    return tuple(i//common for i in x)


def donors(p, bound, cut):
    """Standardize positions: I=(p,p,1); II=(1,1,p), c|a+b."""
    divisors = [[] for _ in range(2*bound+1)]
    for c in range(1,bound+1):
        if c%p:
            for i in range(c,2*bound+1,c):
                divisors[i].append(c)
    seen = []
    for a in range(1,min(bound,cut)+1):
        if a%p==0:
            continue
        for b in range(a,bound+1):
            if b%p==0 or gcd(a,b)>1:
                continue
            for c in divisors[a+b]:
                q = 2*a*b*c
                if (p*(a+b)+c)%(2*q)==q:
                    seen.append(((p,p,1),(a,b,c)))
                if (a+b+p*c)%(2*q)==q:
                    seen.append(((1,1,p),(a,b,c)))
    for U,(a,b,c) in seen:
        for P in sorted({(a,b,c),(b,a,c)}):
            assert dot(U,P)%(4*a*b*c)==2*a*b*c
            yield U,P


def div(n):
    for i in range(1,isqrt(n)+1):
        if n%i==0:
            yield i
            if i*i<n:
                yield n//i


def solve(p,U,P,Q):
    n = primitive(cross(P,Q))
    C = cross(U,n)
    if 0 in n or 0 in C:
        return
    i,j,k = sorted(range(3),key=lambda l:abs(C[l]))
    for a,b in product(div(abs(C[i])),div(abs(C[j]))):
        c,rem = divmod(-n[i]*a-n[j]*b,n[k])
        if rem or c<=0 or C[k]%c or gcd(a,b)*gcd(a*b,c)*gcd(a*b*c,p)!=1:
            continue
        R = [0]*3
        R[i],R[j],R[k] = a,b,c
        d,r = divmod(dot(U,R),4*a*b*c)
        if r:
            continue
        xyz = [p*a*b*c*d//(u*t) for u,t in zip(U,R)]
        assert sum(Fraction(1,x) for x in xyz)==Fraction(4,p)
        yield R,xyz


def first(p,B,K):
    assert p%8==1 and all(p%d for d in range(2,isqrt(p)+1))
    pools = {}
    for U,P in donors(p,B,K):
        pools.setdefault(U,[]).append(P)
    pairs = sorted((max(P+Q),U,P,Q) for U,ps in pools.items() for P,Q in combinations(ps,2))
    for z,(_,U,P,Q) in enumerate(pairs,1):
        for R,xyz in solve(p,U,P,Q):
            print(p, z, U, P, Q, R, xyz, flush=True)
            return True
    print('miss',p,len(pairs), flush=True)
    return False


def pressure(path,p):
    # Separate complete falsifier. Compare the candidate lines against all targets.
    rows = {tuple(map(int,s.split())) for s in check_output([path,str(p)]).splitlines()}
    S,T = {},{}
    for row in rows:
        x,y,z = row
        assert 2*x*y*z == p*(x*y+y*z+z*x)
        idx = [i for i in range(3) if row[i]%p]
        if not idx:
            continue
        j = next(i for i in range(3) if (i in idx)==(len(idx)==1))
        order = [i for i in range(3) if i!=j]+[j]
        U = tuple(p if row[i]%p else 1 for i in order)
        a,b,c = (lcm(*row)//(row[i]*u) for i,u in zip(order,U))
        d,r = divmod(dot(U,(a,b,c)),2*a*b*c)
        assert not r and d%2==sum(row)%2
        if d%2:
            S.setdefault(U,set()).update([(a,b,c),(b,a,c)])
        else:
            T.setdefault(U,set()).add((min(a,b),max(a,b),c))
    heights=[]
    for U in T:
        for R in T[U]:
            lines = {}
            for P in S.get(U,set()):
                n = cross(P,R)
                if 0 in n or 0 in cross(U,n):
                    continue
                n = primitive(n)
                if n[0]<0:
                    n = tuple(-x for x in n)
                lines.setdefault(n,[]).append(P)
            for n,pool in lines.items():
                for P,Q in combinations(pool,2):
                    heights.append(max(P+Q))
    print('pressure',p,sum(map(len,T.values())),len(heights),min(heights,default=None))


def any_type(path,p):
    # No alignment or exclusion of the all-p-divisible source. Work directly
    # with slopes on the plane of reciprocal coordinates, in Q, not mod p.
    rows = {tuple(map(int,s.split())) for s in check_output([path,str(p)]).splitlines()}
    assert all(2*x*y*z == p*(x*y+y*z+z*x) for x,y,z in rows)
    sources = {s for r in rows if sum(r)%2 for s in permutations(r)}
    targets = {r for r in rows if not sum(r)%2}
    hits = 0
    for x,y,z in targets:
        count = {}
        for a,b,c in sources:
            if x==a or y==b or z==c or x*b==y*a or x*c==z*a or y*c==z*b:
                continue
            u,v = (x-a)*b*y,(y-b)*a*x
            g = gcd(u,v)*(1 if v>0 else -1)
            key = u//g,v//g
            hits += count.get(key,0)
            count[key] = count.get(key,0)+1
    print('any type',p,len(sources),len(targets),hits)
    if p==5410441:
        assert (len(sources),len(targets),hits)==(2853,104,0)


if __name__ == '__main__':
    if len(sys.argv)==3 and sys.argv[2]=='stress':
        with open('data/z58/screens/star_prime_zeros.txt') as panel:
            for line in panel:
                if line.strip() and not line.startswith('#'):
                    pressure(sys.argv[1],int(line))
        for p in (7909441,8604961,944329,1915201,5410441,1378441):
            pressure(sys.argv[1],p)
            if p in (5410441,1378441):
                any_type(sys.argv[1],p)
        sys.exit()
    for p in (3361,876481,1724209,422041,120121):
        if len(sys.argv)>1:
            pressure(sys.argv[1],p)
        else:
            assert first(p,5000 if p==120121 else 64,40)
