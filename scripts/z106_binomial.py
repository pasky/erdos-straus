"""Adverse tests for the two factorial edges. Python integers; no libraries."""
from math import comb, gcd, isqrt, prod
from pathlib import Path


def prime(n):
    return n >= 2 and all(n % q for q in range(2, isqrt(n)+1))


def factors(n):
    for t in range(1, isqrt(n)+1):
        if n % t == 0:
            yield t
            if t*t != n:
                yield n//t


def powerbase(n):
    if n == 1:
        return None
    q = next((i for i in range(2, isqrt(n)+1) if n % i == 0), n)
    while n % q == 0:
        n //= q
    return q if n == 1 else None


def cells(p):
    """All (orientation, a, b, d, multiplier, w, prime base or None)."""
    assert p % 24 == 1 and prime(p)
    P = p//4
    for a in range(1, P+1):
        k, A = 4*a-1, P+a
        for d in factors(A):
            w = gcd(d, P)
            q = powerbase(d//w)
            if pow(d, P*2, p) == p-1:
                for c in (1, 2, 3):
                    j, rem = divmod(4*d*c+1, k)
                    if rem:
                        continue
                    b, B = (j+1)//4, (p*j+1)//4
                    assert j % 4 == 3 and B % d == 0
                    assert A*A % (c*d) == B*B % (c*d) == 0
                    if a*b < d:
                        yield '+', a, b, d, c, w, q
            h = -(A//d) % k
            if 1 <= h <= 3 and pow(A//d, P*2, p) == p-1:
                b, r = divmod(A+h*d, k)
                assert not r and b % d == 0 and A*A % (d*h) == 0
                yield '-', a, b, d, h, w, q


def replay(p, row):
    sign, a, b, d, c, w, q = row
    i, t, R, L = a//w, b//w, (p//4)//w, d//w
    assert w*i == a and w*t == b and gcd(R, L) == 1
    assert L > 1 and (R+i) % L == 0 and i % L != 0
    assert ((p*t-R) if sign == '+' else t) % L == 0
    W = gcd(p//4, a, b)
    assert W % w == 0 and gcd(L, (p//4)//W) == 1
    assert (p//4+a) % (W*L) == 0
    if sign == '+':
        assert a < L and b < L and a*b < W*L and (p*b-p//4) % (W*L) == 0
    else:
        k = 4*a-1
        assert b == L*(1+(p//4+a)//(k*L)) and b % (W*L) == 0
        assert k*b-(p//4+a) <= 3*W*L
    if max(i, t) <= 1000:
        x = comb(R+i, i)
        y, r = divmod(prod(p*s-R for s in range(1, t+1)), prod(range(1, t+1)))
        assert t < p and not r and x % L == 0
        if sign == '+':
            assert y % L == 0 and L > w*i*t
        else:
            prev = y*t//(p*t-R)
            assert y*t == prev*(p*t-R) and prev % L == 0
    k, j, H = 4*a-1, 4*b-1, d*c
    if sign == '+':
        B = p*b-p//4
        u, v, z = (H+B)//j, (B*B//H+B)//j, p*B
    else:
        u = p//4+a
        v, z = p*((u+H)//k), p*((u+u*u//H)//k)
    assert 4*u*v*z == p*(u*v+v*z+u*z)
    return u, v, z


def tower():
    p, k, q = 302445361, 103, 131
    assert p % 840 == 1 and all(map(prime, (p, k, q)))
    a, A = (k+1)//4, (p+k)//4
    assert gcd(p//4, a) == 2 and A % q**2 == 0 and A % q**3
    assert pow(p, (k-1)//2, k) == k-1
    table = {}
    for w in factors(gcd(p//4, a)):
        for r in (1, 2):
            d = w*q**r
            c = -pow(4*d, -1, k) % k
            h = -p*pow(4*d, -1, k) % k
            assert (a+c*d) % k == (A+h*d) % k == 0
            b1, b2 = (a+c*d)//k, (A+h*d)//k
            assert (p*b1-p//4) % d == b2 % d == 0
            assert min(c,h) > 3
            table[w,r] = (c,h)
    assert table[1,1][0]+table[1,2][1] == k and (p+q) % k == 0
    y, z = A*(p+q)//k, p*A*(p+q)//(k*q)
    assert 4*A*y*z == p*(A*y+A*z+y*z)
    print('mixed', table, (A,y,z))
    m = (k-1)//2
    powers = [pow(q,v,k) for v in range(m)]
    assert len(set(powers)) == m and pow(q,m,k) == 1
    D = powers.index(2)
    starts = sorted((g+2)*D % m for g in range(3))
    gap = max(y-x for x,y in zip(starts, starts[1:]+[m+starts[0]]))
    for E in range(1, gap+1):
        missing = [v for v in range(m) if not any(
            (4*2**g*pow(q,r,k))%k == powers[v]
            for g in range(3) for r in range(1,E+1))]
        assert bool(missing) == (E < gap)
        if E >= gap-1:
            print('D, starts, gap, E, missing', D, starts, gap, E, missing)


def joint():
    # One specified cyclic group, no search over primes or windows.
    k, m = 103, 51
    assert pow(2, m, k) == 1 and len({pow(2, j, k) for j in range(m)}) == m
    T = range(-16, 29, 4)
    F = {(x+g) % m for x in T for g in (2, 3, 4)}
    M = {(x-y+g) % m for x in T for y in T for g in (-1, 0, 1)}
    single = {(u*x+g) % m for x in T for u in (-1, 0, 1) for g in (-1, 0, 1)}
    square = {(u*x+g) % m for x in T for u in (0, 1, 2) for g in (2, 3, 4)}
    assert set(range(m))-M == {2, 49} and F | M == set(range(m))
    assert 33 not in single | square and 33 == 28+1-(-4)
    assert 49 in F-M and 33 in M-F
    print('joint: fall, mixed, union, mixed-only witness', len(F), len(M), len(F | M), 33)


def main():
    joint()
    tower()
    for p in (20521, 118801, 21169, 52369):
        rows = list(cells(p))
        up = [r for r in rows if r[0] == '+']
        print(p, 'rise, raw power rise, coprime rise, scaled power rise, raw power either:',
              len(up), sum(bool(r[-1]) and r[-2] == 1 for r in up),
              sum(r[-2] == 1 for r in up), sum(bool(r[-1]) for r in up),
              sum(bool(r[-1]) and r[-2] == 1 for r in rows))
        row = next(r for r in rows if r[-1])
        print('  first scaled', row, replay(p, row))
        if p in (20521, 21169):
            print('  all rises', up)
        if p == 52369:
            scaled = [r for r in rows if r[-1]]
            assert len(scaled) == 3 and {4*r[1]-1 for r in scaled} == {47, 255}
            print('  all scaled', scaled)
    seen = set()
    for name in ('star_prime_zeros', 'gstar_zeros', 'r8_zeros_1e10'):
        path = Path('data/z58/screens') / (name+'.txt')
        panel = [int(s.split()[0]) for s in path.read_text().splitlines() if s and not s.startswith('#')]
        ok = 0
        for p in panel:
            if p % 24 != 1:
                continue
            if p not in seen:
                row = next(r for r in cells(p) if r[-1])
                replay(p, row)
                seen.add(p)
            ok += 1
        print(name, ok, 'of', len(panel), 'in scope and paid')
    for p in (193, 2521, 3361, 66529, 87481, 944329, 1915201, 5101441, 5410441):
        row = next(r for r in cells(p) if r[-1])
        print(p, row, replay(p, row))


if __name__ == '__main__':
    main()
