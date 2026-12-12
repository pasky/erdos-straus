"""Same-anchor transfers to even powers; small exact pressure tests."""
from math import gcd, isqrt
from functools import lru_cache


def prime(p):
    return p >= 2 and all(p % i for i in range(2, isqrt(p)+1))


def div(n):
    for i in range(1, isqrt(n)+1):
        if not n % i:
            yield i
            if i*i < n:
                yield n//i


@lru_cache(maxsize=50000)
def factors(n):
    f = []
    i = 2
    while i*i <= n:
        while n % i == 0:
            f.append(i)
            n //= i
        i += 1
    if n > 1:
        f.append(n)
    return f


def power(p, mod):
    order = mod
    for l in set(factors(mod)):
        order = order//l*(l-1)
    for l in factors(order):
        if pow(p,order//l,mod)==1:
            order //= l
    return order


def payments(p):
    for x in range(p//4+1, 3*p//4+1):
        k = 4*x-p
        for a in div(x):
            for b in div(x//a):
                if (p*a+b) % k == 0 and gcd(a,b) == 1:
                    c = (p*a+b)//k
                    if c < a:
                        continue
                    d = x//(a*b)
                    y = b*c*d
                    z = p*a*c*d
                    assert 4*x*y*z == p*(x*y+y*z+z*x)
                    assert gcd(c,b)==1 and (p*c+b)%(4*y-p)==0
                    assert pow(a*c,(p-1)//2,p) == p-1
                    left,right = power(p,4*a*b), power(p,4*c*b)
                    assert left*right%2==0
                    yield x,a,b,c,d,left,right


if __name__ == '__main__':
    record = 0
    count = 0
    for p in (i for i in range(17,15000,8) if prime(i)):
        hits = list(payments(p))
        count += 1
        least = min((o+1 for r in hits for o in r[-2:] if o%2),default=None)
        if least is None:
            print('miss',p,len(hits),flush=True)
        elif least > record:
            print('record',p,least,len(hits),flush=True)
            record = least
    print('tested',count)
    p = 422041
    assert prime(p) and prime(3517) and p==120*3517+1
    hs = list(payments(p))
    assert all(o != 1 for row in hs for o in row[-2:])
    print(len(hs), min(o+1 for r in hs for o in r[-2:] if o%2), hs[0])
    # Separate order-one check from the factors of p-1, no anchor cutoff.
    checked = 0
    for a in div(p//4):
        for b in div(p//4//a):
            if gcd(a,b)>1 or (4*a*b-1)*(4*a*b-a-b)>p*a+b:
                continue
            checked += 1
            assert all((k+1)%(4*a*b) for k in div(p*a+b))
    print('checked nontrivial order-one tests',checked)
