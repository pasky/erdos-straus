"""BRANCH §5: all mixed donors and all paid orbits at p=2521.

Only Python integers and trial division. No cutoff on the pivot paths.
"""

from itertools import permutations
from math import gcd, isqrt

p = 2521
source = (8, 207, 145, 960)


def factor(n):
    q = 2
    while q*q <= n:
        v = 0
        while n % q == 0:
            v += 1
            n //= q
        if v:
            yield q, v
        q = 3 if q == 2 else q+2
    if n > 1:
        yield n, 1


def pairs(n):
    """Ordered coprime a,b with ab|n."""
    z = [(1, 1)]
    for q, e in factor(n):
        z += [(q**j*a, b) for j in range(1, e+1) for a, b in z] + [
            (a, q**j*b) for j in range(1, e+1) for a, b in z]
    return z


def donors():
    for w in range(3, isqrt(4*p**3)+1, 4):
        if w % p == 0:
            continue
        for x, v in (((p*p+w)//4, p), ((p+w)//4, p*p)):
            for a, j in pairs(x):
                k, rem = divmod(a+v*j, w)
                if rem:
                    continue
                b, c = (j, k) if v == p else (k, j)
                d = x//(a*j)
                assert 4*d*a*b*c == a+p*b+p*p*c and (a*b*c*d) % p
                yield a, b, c, d


def payments():
    for x in range(p//4+1, 3*p//4+1):
        g, h = 4*x-p, p*x
        for a, b in pairs(h):
            t, rem = divmod(a+b, g)
            if rem:
                continue
            y, z = t*h//a, t*h//b
            if x <= y <= z:
                assert 4*x*y*z == p*(x*y+x*z+y*z)
                yield x, y, z


def strip(t):
    while t % p == 0:
        t //= p
    return t


def labels(w):
    out = {4*w-1, 4*w-p}
    if (4*w-1) % p == 0:
        out.add((4*w-1)//p)
    return {j for j in out if j > 0}


def card(x):
    a, b, c, d = x
    T, A, Z = d*a*b, d*a*c, d*b*c
    r = (4*Z-1)//p
    return {4*T-p*p}.union(*(labels(w) for w in (T, A, Z, r*T, r*A)))


def ray(x, y):
    def square(n):
        return isqrt(n)**2 == n
    return any(square(a*b) and square(c*d)
               for a, c in permutations(x[:3], 2)
               for b, d in permutations(y[:3], 2))


def base(x, i):
    return x[3]*x[(i+1) % 3]*x[(i+2) % 3]


def veto(x, i, y, j):
    """A prime in x's numerator cannot occur in y's numerator."""
    for q, _ in factor(base(x, i)):
        if q == 2 or base(y, j) % q == 0:
            continue
        if y[j] % q == 0 or all(
                pow(-y[j]*y[k]*p**((j+k) % 2), (q-1)//2, q) == q-1
                for k in range(3) if k != j):
            return True
    return False


def main():
    assert list(factor(p)) == [(p, 1)]
    mixed, paid = set(donors()), set(payments())
    assert source in mixed
    assert all(base(source, i) % 8 == 0 for i in range(3))
    L = card(source)
    print(len(mixed), len(paid), sorted(L))
    for x, y, z in sorted(paid):
        assert all(w % 8 for w in (x, y, z))
        assert all(L.isdisjoint(labels(strip(w))) for w in (x, y, z))
        g = gcd(y*z, z*x, x*y)
        assert not ray(source, [strip(v//g) for v in (y*z, z*x, x*y)])
    matches = 0
    for y in mixed - {source}:
        assert L.isdisjoint(card(y)) and not ray(source, y)
        for i in range(3):
            for j in range(3):
                a, b = base(source, i), base(y, j)
                if (a & -a) == (b & -b):
                    matches += 1
                    assert veto(source, i, y, j) or veto(y, j, source, i)
    print('dyadic slot matches vetoed:', matches)


if __name__ == '__main__':
    main()
