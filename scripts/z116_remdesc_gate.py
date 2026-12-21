"""Exact small gate for the compact chamber, shifts at either end."""
import sys
from functools import lru_cache
from math import isqrt
from sympy import divisors, mobius, primerange, sqrt_mod


@lru_cache(maxsize=10000)
def ds(n):
    return list(map(int, divisors(n)))


def start(p):
    for t in primerange(3, isqrt(p + 8) + 1):
        if t % 4 != 3:
            continue
        for r in range(1, (t+1)//2):
            if (4*r*r + p) % t == 0:
                s = t-r
                n = (p+t)//4
                d = (n-r*s)//t
                e = d % r
                for m in range(1, d//s+1):
                    e = min(e, (d-m*s) % (r+m*t))
                    if e == 0:
                        break
                return t, r, s, d, e
    raise ValueError(p)


def labels(p, a):
    i, t, g, u, v, e = a
    P, c = (1, p) if i else (p, 1)
    j, rem = divmod(u+v, t)
    assert rem == 0 and 4*g*(u*v+t*e) == P+c*t and 0 < u < v and t % 4 == 3
    return (t, 4*g*(j*u+e)-c, 4*g*(j*v+e)-c)


def contact(p, z, e):
    for i, (P, c) in enumerate(((p,1),(1,p))):
        for inv in (0,1):
            M = (z+c if inv else P+c*z)//4
            for g in ds(M):
                b = M//g - (1 if inv else z)*e
                if b <= 0:
                    break
                if not mobius(g):
                    continue
                for u in ds(b):
                    if inv:
                        t, rem = divmod(P+4*g*u*u, z)
                        if rem:
                            continue
                        v = b//u*t-u
                    else:
                        t, v = z, b//u
                        if v <= u:
                            break
                    if v <= 0 or (u+v) % t:
                        continue
                    a = (i,t,g,min(u,v),max(u,v),e)
                    assert z in labels(p,a)
                    yield a


def scan(p, verbose=False):
    t,r,s,d,e = start(p)
    src = {a for a in contact(p,t,e) if a[:3] == (0,t,1)}
    assert src
    print('start',p,t,r,s,d,e,sorted(src), flush=True)
    if e == 0:
        return 0
    seen = set()
    q = {z for a in src for z in labels(p,a)}
    depth = 1
    while q:
        nxt = set()
        for z in sorted(q):
            seen.add(z)
            if verbose:
                print(' check',z)
            for k in range(e+1):
                for a in contact(p,z,k):
                    if verbose:
                        print('  ',a,labels(p,a))
                    if k < e:
                        print('drop',p,depth,'on',z,'to',a,'seen',len(seen))
                        return depth
                    nxt.update(labels(p,a))
        depth += 1
        q = nxt-seen
    print('closed',p,sorted(seen), flush=True)
    return -1


def any_remainder(p,z):
    """All rows incident via a lift at any slack. No bound on e."""
    for i, (P,c) in enumerate(((p,1),(1,p))):
        for inv in (0,1):
            b = (z+c if inv else P+c*z)//4
            if not inv and not i and 3*z > p+4:
                continue
            for g in ds(b):
                if not mobius(g):
                    continue
                for root in sqrt_mod(-P*pow(4*g,-1,z),z,all_roots=True):
                    if not root:
                        continue
                    for w in range(root,b//g+1 if inv else z,z):
                        t = (P+4*g*w*w)//z if inv else z
                        n = (P+c*t)//(4*g)
                        r = min(w%t, t-w%t)
                        if w*(t-w%t)>n:
                            continue
                        assert r and (n-r*(t-r))%t==0
                        yield (i,t,g,r,t-r,(n-r*(t-r))//t)


def exits(p,row):
    i,t,g,r,s,d = row
    P = 1 if i else p
    for w in (r,s):
        for u in range(w,w+t*(1+d//(t-w)),t):
            yield (P+4*g*u*u)//t


def full(p):
    t,r,s,d,e = start(p)
    q = {t}
    seen, rows = set(), set()
    while q:
        nxt = set()
        for z in sorted(q):
            seen.add(z)
            for row in any_remainder(p,z):
                if row in rows:
                    continue
                rows.add(row)
                i,T,g,r,s,d = row
                if any(u%T == r for u in ds(r*s+T*d)):
                    print('full',p,'mark',row,'seen',len(seen))
                    return True
                nxt.add(T)
                nxt.update(exits(p,row))
        q = nxt-seen
    print('full',p,'closed',sorted(rows),sorted(seen),flush=True)
    return False


def screen8():
    for p,x,k,g,w in ((131,135,5,17,2),(241,7,39,1,2)):
        assert x*k == p+8*g*w*w and (x+1)%(8*g)==0 and (p+k)%(8*g)==0
        h = (p+k)//(8*g)
        assert not any(h%(m*m)==0 for m in range(2,isqrt(h)+1))
        count = sum((1+8*h*z*z)%k == 0 for z in range(k))
        print('8',p,'K',k,'H',h,'roots',count)
        assert count==0


if __name__ == '__main__':
    if sys.argv[1] == 'full':
        for p in sys.argv[2:]:
            full(int(p))
    elif sys.argv[1] == 'panel':
        screen8()
        for p in (193,241,409,577,2017,2521,3361,5569,9601,21841,28921,51913,102001,712321,
                  1201,9769,12049,12601,19441,21169):
            scan(p,True)
            full(p)
    elif sys.argv[1] == 'range':
        for p in primerange(73,int(sys.argv[2])+1):
            if p % 840 in (1,121,169,289,361,529):
                scan(p)
    else:
        for p in sys.argv[1:]:
            scan(int(p),True)
