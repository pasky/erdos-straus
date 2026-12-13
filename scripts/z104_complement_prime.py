"""One square shift. Enumerate forced scales, not Egyptian solutions."""
from math import isqrt


def squares(r, factors):
    ds = [1]
    w = r*r
    for q in factors:
        t = 1
        prefix = ds[:]
        while w % q == 0:
            w //= q
            t *= q
            ds.extend(t*k for k in prefix)
    return ds


def choices(p):
    # Each entry: branch, donor, free divisor, first positive scale.
    prime_factors = [[] for _ in range(p)]
    for i in range(2,p):
        if not prime_factors[i]:
            for j in range(i,p,i):
                prime_factors[j].append(i)
    for r in range(3,p):
        for v in squares(r,prime_factors[r]):
            x = r+v
            if 2*x>p:
                L = p*x//(4*x-p)+1-(p-r)
                yield 'free',r,v,L,prime_factors
            b = (4*r-p)+v*(3*p-4*r)
            delta = b*b+16*v*(2*r-p)**2
            L = 1+(isqrt(delta)-b)//(8*v)
            yield 'charged',r,v,L,prime_factors


def test(p):
    hits = {1:set(),-1:set()}
    for mode,r,v,L0,primes in choices(p):
        for sign,L in [(1,L0),(-1,L0-1)]:
            if not (2<=L<r and len(primes[L])==1 and primes[L][0]==L):
                continue
            u = v if mode == 'free' else L*v
            x,y = r+u,p-r+L
            if x<y or 2*x<=p or (x*y)%p==0 or (mode=='charged' and r*r%u==0):
                continue
            D = 4*x*y-p*(x+y)
            assert sign*D>0 and (L*r*r)%u==0
            if x*y%D==0:
                z = p*x*y//D
                assert 4*x*y*z == p*(y*z+x*z+x*y)
                hits[sign].add((mode,r,v,L,x,y,z))
    print(p,*(f'{s}: {sorted(h)[:3]} ({len(h)})' for s,h in hits.items()))


if __name__ == '__main__':
    for target in [409,577,3361,5569,9601]:
        test(target)
