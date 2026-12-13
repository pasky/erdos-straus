"""Fixed-input paired rows. Replay standard-library certificates; --build uses sympy only for unresolved factoring."""
from collections import Counter
from functools import cache
from fractions import Fraction
from math import gcd, prod, lcm
from pathlib import Path
import sys
import json
from z101_obstruction import check, divisors

P = 19*lcm(*range(1,38))+1
B = 1024
PATH = Path('data/z101/obstruction/rows.json')
BUILD = '--build' in sys.argv
if BUILD:
    from sympy import factorint
    records = {'prime': {}, 'rows': {}}
else:
    records = json.loads(PATH.read_text())


def jac(a, n):
    assert n > 0 and n%2 == 1
    sign = 1
    a %= n
    while a:
        while a%2 == 0:
            if n%8 in (3,5):
                sign = -sign
            a //= 2
        if a%4 == n%4 == 3:
            sign = -sign
        a,n = n%a,a
    return sign if n == 1 else 0


@cache
def prove(n):
    if n < 10000:
        assert n >= 2 and len(divisors(n)) == 2
        return
    if BUILD:
        records['prime'][str(n)] = factor(n-1)
    fs = records['prime'][str(n)]
    assert prod(fs) == n-1
    for q in set(fs):
        prove(q)
        assert any(pow(a,n-1,n) == 1 and gcd(pow(a,(n-1)//q,n)-1,n) == 1
                   for a in range(2,1000))


def factor(n):
    return sorted(int(q) for q,e in factorint(n).items() for _ in range(e))


def divs(factors):
    ds = [1]
    for q,e in Counter(factors).items():
        ds += [d*q**i for i in range(1,e+1) for d in ds]
    return ds


small = [r for r in range(2,98) if len(divisors(r)) == 2]


def root(a, n):
    # No primality assumptions. Accept only the final exact identity.
    if n == 1:
        return True
    if jac(a,n) != 1:
        return False
    s = ((n-1)&(1-n)).bit_length()-1
    w = (n-1)>>s
    x = pow(a,(w+1)//2,n)
    if (x*x-a)%n == 0:
        return True
    z = next((b for b in small if jac(b,n) == -1), None)
    if z is None:
        return False
    g = pow(z,w,n)
    t = pow(a,w,n)
    while s > 1:
        i = next((j for j in range(1,s) if pow(t,1<<j,n) == 1),None)
        if i is None:
            return False
        u = pow(g,1<<(s-i-1),n)
        x = x*u%n
        if (x*x-a)%n == 0:
            return True
        g = u*u%n
        t = t*g%n
        s = i
    return False


def obstruction(R, peeled, letters, target, T):
    masks = [(a,jac(a,target)) for a in letters if root(a,R)]
    return not any(all(jac(a,d) == t for a,t in masks) and
                   (R > 1 or (d-target)%T == 0) for d in divs(peeled))


def candidates(p,D,kind):
    h = max(i for i in divisors(D) if D%(i*i) == 0)
    e = D//(h*h)
    T = 4*e*h
    N,m = (p*p+4*D,p) if kind == 1 else (1+4*p*D,1)
    if kind == 1 and jac(e,p) == 1:
        return 'sign', []
    # All quadratic characters used below have period dividing T.
    letters = [-1] + ([2] if T%8 == 0 else []) + [(-1 if q%4==3 else 1)*q
                for q in divisors(T) if q%2 and len(divisors(q)) == 2]
    target = (-m)%T
    if obstruction(N,[],letters,target,T):
        return 'whole', []
    R = N
    fs = []
    for q in small:
        while R%q == 0:
            R //= q
            fs.append(q)
    if obstruction(R,fs,letters,target,T):
        return 'peeled', []
    # Exact fallback strictly AFTER the opaque-cofactor screens.
    key = f'{p}:{kind}:{D}'
    if BUILD:
        records['rows'][key] = factor(R)
    fac = records['rows'][key]
    assert prod(fac) == R
    for q in set(fac):
        prove(q)
    hits = []
    for r in divs(fs+fac):
        if r*r > N or (r+m)%T:
            continue
        b = (r+m)//T
        t = (N//r+m)//T
        triple = check(p,kind,e,b,h,t)
        k = 4*triple[0]-p
        H = (b+t)//h if kind == 1 else r
        assert k > 0 and (kind == 2 or (k == r and h*H == b+t))
        hits.append((D,k,H,r,triple))
    return ('hit' if hits else 'factored'), hits


def depth_bound(k,H):
    # Maximum of (p+x)^2/(4*(xH-1)) on [k,2p] is at an endpoint.
    return max(Fraction((P+x)**2, 4*(x*H-1)) for x in (k, 2*P))


def controls():
    from z101_obstruction import exact
    p = 3361
    old = set()
    for tri in exact(p,80):
        x,y,z = tri
        if y%p:
            D = (4*x-p)*y-p*x
        else:
            D = y*z//(p*p*x)
        if D <= 64:
            old.add(tri)
    new = {h[-1] for kind in (1,2) for d in range(1,65) for h in candidates(p,d,kind)[1]}
    assert new == old and new
    assert any(h[-1] == (51049,2457736,353494888399544)
               for h in candidates(200041,71,1)[1])
    print('3361 matches',len(old),'and hidden 200041 present')


if __name__ == '__main__':
    prove(P)
    assert P%840 == 1
    least = next(i for i in range(2,100) if jac(i,P)==-1)
    assert least == 47 and B < P
    print('p',P,'least NR',least)
    for kind in (1,2):
        stats = Counter()
        rows = []
        for D in range(1,B+1):
            tag, hits = candidates(P,D,kind)
            stats[tag] += 1
            rows.extend(hits)
        assert len({hit[-1] for hit in rows}) == len(rows)
        print(kind,stats,'hits',len(rows))
        print('first', min(rows))
        print('largest k', max(rows,key=lambda h:h[1]))
        print('late32',sum(32*k>P and (kind == 2 or 100*H>P) for _,k,H,*_ in rows))
        top = max(rows,key=lambda h:min(h[1],h[2]) if kind==1 else h[1])
        d,k,H = top[:3]
        if kind == 1:
            length = min(k,H)
            assert depth_bound(length,length) <= B
            assert depth_bound(P//32,P//100) <= B
            assert (47*B) > 219**2 and 47*(3*(P//4)-1) > (15*10**8)**2
            # Exclude every small-D hit in the certified rational cones.
            for _,gap,*_ in rows:
                if 4*gap > P:
                    assert all((-r*pow(gap,-1,P))%P > 2**27 for r in range(1,129))
        else:
            assert (P+k)**2 <= 4*k*k*B and 32*k < P
        print('top joint',top)
    controls()
    if BUILD:
        PATH.parent.mkdir(parents=True, exist_ok=True)
        # One short line per factorization for inspection and targeted diffs.
        chunks = []
        for name, table in records.items():
            lines = [json.dumps(k)+': '+json.dumps(v) for k,v in sorted(table.items())]
            chunks.append(json.dumps(name)+': {\n'+',\n'.join(lines)+'\n}')
        PATH.write_text('{\n'+',\n'.join(chunks)+'\n}\n')
    else:
        print('certificates replayed')
