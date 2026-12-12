"""Finite falsifiers for the three-window incidence in notes/z89/OBSTRUCT.md."""
from math import gcd, isqrt
from pathlib import Path


def divisors(n):
    out = [1]
    f = 2
    while f*f <= n:
        l = len(out)
        while n % f == 0:
            n //= f
            out.extend([x*f for x in out[-l:]])
        f += 1
    if n > 1:
        out += [x*n for x in out]
    return out


def edges(p):
    for q in range(3, isqrt(9*p//5)+1, 4):
        a, x = (q+1)//4, (p+q)//4
        for r in divisors(x):
            S = -r % q
            if not S or a % S:
                continue
            A, T, B = a//S, (r+S)//q, x//r
            Q = 4*B*T-1
            if q <= Q:
                assert p == q*Q-4*B*S
                yield (S, A, T, B)


def labels(e):
    S,A,T,B = e
    return 4*S*A-1, 4*T*B-1, 4*A*T-1


def sterile(p,k):
    for n in ((p+k)//4, (p*k+1)//4, p*((p+k)//4), p*((k+1)//4)):
        ds = {d % k for d in divisors(n)}
        if any((-d) % k in ds for d in ds):
            return False
    return True


def panels():
    for file in ('star_prime_zeros','gstar_zeros','r8_zeros_1e10','composite_zeros_le8e6'):
        rows = (Path('data/z58/screens')/(file+'.txt')).read_text().splitlines()
        yield file, [int(s.split()[0]) for s in rows if s and not s.startswith('#')]


def lift(p):
    neg = lambda n: pow(n,(p-1)//2,p)==p-1
    q = next(q for q in range(3,p,4) if neg(q))
    c = -p*pow(4,-1,q) % q
    d,m = c,1
    if neg(d) and d%2==0:
        d,m = d//2,2
    trace = [d]
    while neg(d):
        assert (d+q)%4==0 and 3*d>q
        d,m = (d+q)//4,4*m
        trace.append(d)
    v = m*d
    assert v%q==c and m<8*q and v<8*q*q and not neg(v)
    Q = (p+4*v)//q
    r,s = (p+q)//4,(p+Q)//4
    assert neg(r) and neg(s) and Q%4==3
    return q,c,trace,v,Q


def egypt(n,M):
    for x in range(n//M+1, 3*n//M+1):
        a,b = M*x-n,n*x
        g = gcd(a,b)
        ds = divisors(b//g)
        if any((u+v)%(a//g)==0 for u in ds for v in ds):
            return True
    return False


if __name__ == '__main__':
    p = 1724209
    E = list(edges(p))
    e = 9,7,14,123
    assert e in E and all(sterile(p,k) for k in labels(e))
    assert all(pow(k,(p-1)//2,p)==p-1 for k in labels(e))
    assert [f for f in E if set(labels(f)) & set(labels(e))]==[e]
    print('isolated',p,e,labels(e),len(E))
    for n in (329617,1724209,183783601,7909441):
        assert len(divisors(n))==2
        q,c,trace,v,Q = lift(n)
        blocked = sterile(n,q) and sterile(n,Q)
        if n == 7909441:
            assert not blocked and v==((q+1)//4)**2
        else:
            assert blocked
        print(n, (q,c,trace,v,Q), 'both sterile', blocked)
    print('8/n', [(n,egypt(n,8)) for n in (11,17,131,241)])
    for panel,nums in panels():
        if 'composite' in panel:
            continue
        tests = [lift(n) for n in nums if n%8==1 and n%3==1]
        print(panel,len(tests),'nontrivial lifts',[a for a in tests if a[1]!=a[3]])
