"""Reciprocal obstruction tests. Trial-division reference implementation, not a bulk scan."""
from fractions import Fraction
from math import gcd, isqrt, prod
from pathlib import Path


def divisors(n):
    ds = [1]
    r = 2
    while r * r <= n:
        m = 1
        while n % r == 0:
            n //= r
            m *= r
        if m > 1:
            old = ds[:]
            while m > 1:
                ds.extend(d * m for d in old)
                m //= r
        r += 1 if r == 2 else 2
    if n > 1:
        ds += [d*n for d in ds]
    return ds


def check(p, kind, e, b, d, t):
    assert min(e, b, d, t) > 0
    if kind == 1:
        triple = (e*b*d, e*t*d, p*e*b*t)
    else:
        triple = (e*b*t, p*e*b*d, p*e*t*d)
    assert sum(Fraction(1, x) for x in triple) == Fraction(4, p)
    assert sum(x % p == 0 for x in triple) == kind
    return tuple(sorted(triple))


def paired(p, u, v, r, kind):
    # r*t = v*p+u; u,v respectively d,b (I) or b,f (II).
    assert (p*v+u) % r == 0
    t = (p*v+u)//r
    h = r + (p if kind == 1 else 1)
    assert h % (4*u*v) == 0
    b, d = (v, u) if kind == 1 else (u, v)
    return check(p, kind, h//(4*u*v), b, d, t)


def pell():
    p, z = 1, -47
    for _ in range(10):
        p, z = 1681*p + 116*z + 7156, 58*(420*p+1789) + 1681*z
        assert z*z == 210*(p*p+1) + 1789*p
    # Lucas certificate, prime factors of p-1 checked by trial division.
    fs = [2]*3 + [3]*3 + [5,7,11,29,31,47,107,239,311,661,10613,47279,20066041]
    assert prod(fs) == p-1 and p % 840 == 1 and pow(57,p-1,p) == 1
    for q in set(fs):
        assert len(divisors(q)) == 2 and gcd(pow(57,(p-1)//q,p)-1,p) == 1
    print('Pell prime', p, 'Z', z)
    for k, s in [(1,37),(3,33),(7,17)]:
        assert 210*(k*k+1)-1789*k == -k*s*s
        assert gcd((p+k)*(k*p+1), s) == 1
        assert p % k == 1 % k
    print('short I', paired(p, (p+23)//632, 2, 23, 1))
    print('long II', paired(p, 1, 45, 179, 2))
    e, b, t, d = (p*55+1)//(4*7*158), 7, 158, 3
    k = 4*e*b*d-p
    assert k*k > 4*p*d
    print('long I', k, paired(p, d, b, k, 1))


def exact(p, K):
    """All triples at prime p=1 (4), classified by first chart producing them."""
    assert p % 4 == 1 and 2 <= K < p
    out = {}
    def add(tag, i, e, b, d, t):
        out.setdefault(check(p, i, e, b, d, t), tag)
    for j in range(3, max(isqrt(4*p), K)+1, 4):
        x = (p+j)//4
        for b in divisors(x):
            for d in divisors(x//b):
                e = x//(b*d)
                if j <= K and (4*e*b*b+1) % j == 0:
                    add('I-X',1,e,b,d,(4*e*b*b+1)//j*d-b)
                if j*j <= 4*p and (b+d) % j == 0:
                    add('II-X',2,e,b,(b+d)//j,d)
        if j <= K:
            Y = (j*p+1)//4
            for b in divisors(Y):
                for t in divisors(Y//b):
                    if (b+t) % j == 0:
                        add('I-Y',1,Y//(b*t),b,(b+t)//j,t)
        if j*j <= 4*p:
            C = (j+1)//4
            for b in divisors(C):
                for f in divisors(C//b):
                    if (p*f+b) % j == 0:
                        add('II-C',2,C//(b*f),b,f,(p*f+b)//j)
    # I: k,H>K, x=e*b*d<=3p/4. Split on b vs e until d exceeds K^2/p.
    D = 9*p*p//(4*(K*K-1))
    for d in range(1, isqrt(D)+1):
        B = isqrt(3*p//(4*d)) if d*p <= K*K else None
        for b in range(1, (B or 0)+1):
            for k in divisors(p*b+d):
                if k > K and (p+k) % (4*b*d) == 0:
                    add('I-bd',1,(p+k)//(4*b*d),b,d,(p*b+d)//k)
        E = min(3*p//(4*d), D//(d*d))
        for e in range(1, (E if B is None else min(B, E))+1):
            for k in divisors(p*p+4*e*d*d):
                if k > K and (p+k) % (4*e*d) == 0:
                    b = (p+k)//(4*e*d)
                    add('I-ed',1,e,b,d,(4*e*b*b+1)//k*d-b)
    return out


def direct(p):
    out = set()
    for x in range(p//4+1, 3*p//4+1):
        k, L = 4*x-p, p*x
        for a in divisors(L*L):
            if a <= L and (L+a) % k == 0:
                y, z = (L+a)//k, (L+L*L//a)//k
                if x <= y:
                    out.add((x,y,z))
    return out


def controls():
    # Compare to direct Egyptian splitting, not to an ET parametrization.
    for p in (193,409,577,2521,3361):
        assert set(exact(p, isqrt(p))) == direct(p)
    p = 200041
    got = exact(p, 2*isqrt(p))
    hidden = check(p,1,71,719,1,34616)
    assert got[hidden] == 'I-ed' and paired(p,1,719,4155,1) == hidden
    print('hidden', hidden, 'chart', got[hidden])
    # Small short-circuit witness check, not a complete census.
    for f in ('star_prime_zeros','gstar_zeros','r8_zeros_1e10'):
        entries = Path('data/z58/screens/'+f+'.txt').read_text().splitlines()
        primes = [int(s.split()[0]) for s in entries if s and not s.startswith('#')]
        for p in primes:
            hit = False
            for r in range(3, 5000, 4):
                C = (r+1)//4
                for b in divisors(C):
                    for d in divisors(C//b):
                        if (p*d+b) % r == 0:
                            paired(p,b,d,r,2)
                            hit = True
                            break
                    if hit:
                        break
                if hit:
                    break
            assert hit, p
        print(f, len(primes), 'Type II hits')


if __name__ == '__main__':
    pell()
    controls()
