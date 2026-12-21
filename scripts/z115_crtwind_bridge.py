"""One shared norm between Q and Q^3: enumerate primitive values independently."""
from math import gcd, isqrt

from z115_crtwind_flow import reduce_class
from z115_crtwind_switch import factors


def values(p, a, w, limit):
    # a*norm(i,j) = (a*i+w*j)^2 + p*j^2. Overall sign allows j >= 0.
    out = set()
    for j in range(isqrt(a*limit//p)+1):
        r = isqrt(a*limit-p*j*j)
        for i in range(-((r+w*j)//a), (r-w*j)//a+1):
            if gcd(i, j) == 1:
                n, rem = divmod((a*i+w*j)**2+p*j*j, a)
                assert not rem and n <= limit
                if n%2 and n%p:
                    out.add(n)
    return out


def check(p):
    assert list(factors(p)) == [(p, 1)] and p > 11**4 and p%8 == 1
    v = next(i for i in range(2, 242, 2) if (p+i*i)%121 == 0 and (p+i*i)%1331)
    s = (p+v*v)//121
    n = 11*s
    z = v-2*s*(v*pow(s, -1, 11)%11)
    assert (z+v)%11 == (z-v)%s == 0
    u = next(v+121*j for j in range(11) if (p+(v+121*j)**2)%1331 == 0)
    a, b = reduce_class(p, 11, v), reduce_class(p, 1331, u)
    assert a != b and {reduce_class(p, n, v), reduce_class(p, n, z)} == {a, b}
    common = values(p, 11, v, n) & values(p, 1331, u, n)
    assert n in common and 11*min(common) >= p
    if p%1331 == 117:
        assert min(common) == n == (p+4)//11
    print(p, 'tokens', a, b, 'least / exhibited n', min(common), n,
          'roots', v%n, z%n)


if __name__ == '__main__':
    for p in (21841, 28921, 58321, 218401, 684961, 5808601):
        check(p)
