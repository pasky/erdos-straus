"""Endpoint-supported rows only: no empty row can beat its capacity."""
from collections import Counter
from functools import lru_cache
from math import gcd, isqrt
import sys


def prime(p):
    return p > 1 and all(p % a for a in range(2, isqrt(p) + 1))


def endpoints(p):
    # X=s*b*d, k=4X-p. At the p endpoint order b<=t and restore both orders.
    for X in range(p // 4 + 1, (3 * p) // 4 + 1):
        k = 4 * X - p
        for s in divisors[X]:
            for b in divisors[X // s]:
                d = X // (s * b)
                for j in (1, p):
                    t, rem = divmod(s + j * b, k)
                    if rem or gcd(t,s) != 1 or (j == p and b > t):
                        continue
                    yield j, b, t, s, d
                    if j == p and b < t:
                        yield j, t, b, s, d


def limits(p, b, t, s, d, clip):
    fstep = 4*b*t*d - 1
    k = 4*s*b*d - p
    yield 'D', s*t, p
    upper = ((4*d-2)*p*t*t - 1) // (2*t*b - 1)
    yield 'U', fstep, min(p, upper) if clip else p
    upper = ((4*d-2)*s*s - 1) // (2*s*b-p) if 2*s*b > p else p
    yield 'K', k, min(p, upper) if clip else p


@lru_cache(maxsize=4096)
def unit_budget(p, top, h, m, j):
    # Interior-only maximum over all possible phases, without fixing either endpoint.
    # Return actual total at the endpoint phase and this capacity.
    if m == 1:
        return (1 + (j-1)//(4*h) + (top-j)//(4*h),
                ((min(top,p-1)-1)//4+h-1)//h)
    actual = sum(gcd(value, m) == 1 for value in range(j % (4*h), top+1, 4*h))
    # It suffices to truncate the maximum at `actual`.
    maximum = 0
    for a in range(1, min(h, (min(top,p-1)-1)//4)+1):
        n = sum(gcd(value, m) == 1 for value in range(4*a+1, min(top,p-1)+1, 4*h))
        maximum = max(maximum, n)
        if maximum >= actual:
            return actual, actual
    return actual, maximum


def assess(p):
    assert 5 <= p <= 1200000 and prime(p) and p % 8 == 1
    n = (3*p)//4
    global divisors
    divisors = [[] for _ in range(n+1)]
    for i in range(1, n+1):
        for a in range(i, n+1, i):
            divisors[a].append(i)
    stats = Counter()
    best = {}
    for j, b, t, s, d in endpoints(p):
        f = 4*t*s*d - j
        assert f*b == p*t+s and gcd(t,s)==1 and gcd(b,t)==1 and gcd(s,b)==1
        stats['j='+str(j)] += 1
        if f <= 2*t*s:
            continue
        stats['CF j='+str(j)] += 1
        for clip in (False, True):
            for label, h, top in limits(p, b, t, s, d, clip):
                assert top >= j
                # Allow nonprimitive intermediate rows. Endpoint anchor fixes progression.
                count = 1 + (j-1)//(4*h) + (top-j)//(4*h)
                interior = (min(top,p-1)-1)//4
                cap = (interior+h-1)//h
                key = ('clip ' if clip else 'full ') + label
                if count > cap:
                    stats[key] += 1
                    best.setdefault(key,(j,b,t,s,d,h,count,cap))
                if clip:
                    actual, unit_cap = unit_budget(p, top, h, {'D':1, 'U':t, 'K':s}[label], j)
                    assert actual <= count and unit_cap <= cap
                    if actual > unit_cap:
                        key = 'unit ' + label
                        stats[key] += 1
                        best.setdefault(key, (j,b,t,s,d,h,actual,unit_cap))
    print(p, dict(stats), best)


for arg in sys.argv[1:]:
    assess(int(arg))
