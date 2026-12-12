"""All one-negative solutions, then the universal finite recurrent set at one p."""
from math import gcd, isqrt, lcm
from z92_adverse import closed


def divisors(n):
    ds = [1]
    for r in range(2, isqrt(n)+1):
        if r*r > n:
            break
        if n % r:
            continue
        old = ds[:]
        v = 1
        while n % r == 0:
            n //= r
            v *= r
            ds.extend(d*v for d in old)
    if n > 1:
        ds += [n*d for d in ds]
    return ds


def negative(p):
    for x in range(1, p//2+1):
        k, M = 4*x-p, p*x
        for h in divisors(M*M):
            # k*y-M = -M*y/z < 0 and -k*z-M = -M*z/y.
            h = -h
            if (h+M) % k or (M*M//h+M) % k:
                continue
            y, z = (h+M)//k, -(M*M//h+M)//k
            if x <= y and z > 0:
                assert 4*x*y*z == p*(y*z+x*z-x*y)
                yield x,y,z


def solve(p, cap=1500):
    assert 73 <= p <= 50000 and p % 24 == 1
    assert all(p % j for j in range(2,isqrt(p)+1))
    triples = list(negative(p))
    starts = {z//r for x,y,z in triples for r in divisors(gcd(x,y,z))}
    U = lcm(*(z//gcd(z,p) for z in starts))
    m = 4*U
    assert U % p
    inv = pow(p,-1,m)
    S = {p*U//z % m for z in starts}
    assert all((p*U) % z == 0 for z in starts)
    todo = list(S)
    for i in range(cap):
        if i >= len(todo):
            break
        t = todo[i]
        for u in todo[:i+1]:
            w = (t+u) % m
            if w and w not in S and (U % w == 0 or U % (inv*w % m) == 0):
                S.add(w)
                todo.append(w)
        if len(todo)>cap:
            print(p,'generation aborted at cap',cap)
            return
    n = len(S)
    for _ in range(n+1):
        T = {t for t in S if any((t-x) % m in S for x in S)}
        if T == S:
            break
        S = T
    C = U//gcd(U,*S)
    assert C==1 or gcd(p,C)==1
    z = any((-t-x)%m in S for t in S for x in S)
    q = next(q for q in range(2,p) if pow(q,(p-1)//2,p)==p-1)
    print(p, 'neg',len(triples),'Ubits',U.bit_length(),'gen',n,'core',len(S),
          'C',C,'q',q,'q|U',not U%q,'q|C',not C%q,'cross',z)


def check3361():
    p = 3361
    assert all(p % j for j in range(2, isqrt(p)+1))
    for e in range(3,p,4):
        for c in divisors((p+e)//4):
            if (p*c-1)%e:
                continue
            d = (p*c-1)//e
            if d < c:
                continue
            for z in divisors((p+e)//(4*c)):
                L = c*d*z
                a = p % (4*L)
                for b in range(1,a//2+1):
                    if L % b == L % (a-b) == 0:
                        print('simultaneous L, splits:', L, (b,a-b), (c,d))
    starts = list(negative(p))
    U = lcm(*(z//gcd(z,p) for x,y,z in starts))
    print('one-negative',len(starts),'U bits',U.bit_length())
    count = 0
    for x in range(p//4+1, 3*p//4+1):
        k, M = 4*x-p, p*x
        for h in divisors(M*M):
            if h>M or (M+h)%k or (M+M*M//h)%k:
                continue
            y,z = (M+h)//k,(M+M*M//h)//k
            if x>y:
                continue
            assert 4*x*y*z == p*(y*z+x*z+x*y)
            count += 1
            C = lcm(x,y,z)//p
            V = {a*b%(4*C) for a in divisors(C) for b in (1,p)}
            assert not closed(4*C,V)
            if U % C:
                print('outside U', (x,y,z), C, C//gcd(U,C))
    print('positive with empty core at own conductor', count)


if __name__ == '__main__':
    solve(73)
    check3361()
