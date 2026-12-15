"""Small standard-integer checks for notes/z108/COMPLEX.md; no model check."""
from collections import Counter
from math import gcd, isqrt
from pathlib import Path


def jac(a, n):
    s = 1
    assert n > 0 and n % 2
    a %= n
    while a:
        while a % 2 == 0:
            a //= 2
            if n % 8 in (3, 5):
                s = -s
        if a % 4 == n % 4 == 3:
            s = -s
        a, n = n % a, a
    return s if n == 1 else 0


def extract(n, xyz):
    assert n > 1 and n % 2
    assert min(xyz) > 0
    x, y, z = xyz
    assert 4*x*y*z == n*(x*y + x*z + y*z)
    if n % 4 == 3:
        return 'minus', n-1
    div, unit = [], []
    for t in xyz:
        g = gcd(t, n)
        if g == n:
            div.append(t//n)
        elif g == 1:
            unit.append(t)
        else:
            return 'factor', g
    if len(unit) == 1:
        x, = unit
        u, v = div
        g = gcd(u, v)
        a, b = u//g, v//g
        d = 4*x-n
        assert x % (a*b) == (a+b) % d == 0 and d > 0
        assert jac(a*b, d) == jac(a*b, n) == -1
        return 'II', (a*b) % n
    x, y = unit
    w, = div
    g = gcd(x, y)
    a, b = x//g, y//g
    c, rem = divmod(w, a*b)
    assert not rem and g % c == 0
    k = g//c
    d, e = 4*x-n, 4*y-n
    assert d > 0 and e > 0 and d*e == n*n+4*c*k*k
    assert jac(-c, d) == 1 and jac(c, d) == jac(c, n) == -1
    return 'I', c % n


def square_divisors(n):
    d, ds = 2, [1]
    while n > 1:
        if d*d > n:
            d = n
        m = 1
        while n % d == 0:
            n //= d
            m *= d*d
        if m > 1:
            old = ds[:]
            while m > 1:
                ds.extend(v*m for v in old)
                m //= d
        d += 1
    return ds


def triples(n, prime=False):
    # (k*y-h)(k*z-h)=h², with k=4x-n, h=nx. x<=y<=z.
    for x in range(n//4+1, 3*n//4+1):
        h, k = n*x, 4*x-n
        ds = square_divisors(x if prime else h)
        if prime:
            ds += [n*t for t in ds]  # x<n, n²>h
        for t in ds:
            if t > h or (h+t) % k or (h+h*h//t) % k:
                continue
            y, z = (h+t)//k, (h+h*h//t)//k
            if x <= y:
                yield x, y, z


def screen(name):
    path = Path('data/z58/screens') / (name+'.txt')
    for line in path.read_text().splitlines():
        if line and not line.startswith('#'):
            yield int(line.split()[0])


def check(n, xyz):
    kind, a = extract(n, xyz)
    if kind == 'factor':
        assert 1 < a < n and n % a == 0
    else:
        assert 0 < a < n and jac(a, n) == -1 and isqrt(n)**2 != n
    return kind


def collisions():
    counts = Counter()
    for n in range(5, 58, 2):
        for a in range(1, n):
            if jac(a, n) != 1:
                continue
            for b in range(1, n):
                if jac(b, n) != -1:
                    continue
                seen = {}
                for i, c in enumerate((1, a, b)):
                    for x in range(1, (n+1)//2):
                        key = c*x*x % n
                        for j, y in seen.get(key, ()):
                            if gcd(x*y, n) != 1:
                                assert any(1 < gcd(t, n) < n for t in (x, y))
                                counts['nonunit'] += 1
                            elif i == j:
                                assert 1 < gcd(x-y, n) < n
                                counts['same'] += 1
                            else:
                                assert (j, i) == (0, 1) and (y*pow(x, -1, n))**2 % n == a
                                counts['root'] += 1
                        seen.setdefault(key, []).append((i, x))
                assert len(seen) < 3*(n-1)//2
    print('all collisions with +,- signs, 5..57:', dict(counts))


if __name__ == '__main__':
    c = Counter()
    for n in range(3, 502, 2):
        cases = [check(n, xyz) for xyz in triples(n)]
        assert cases
        c.update(cases)
    print('all sorted triples, odd 3..501:', dict(c))
    for name in ('star_prime_zeros', 'gstar_zeros', 'r8_zeros_1e10', 'composite_zeros_le8e6'):
        c = Counter()
        for n in screen(name):
            if name.startswith('composite'):
                p = next(p for p in range(3, isqrt(n)+1, 2) if n % p == 0)
                xyz = tuple(n//p*t for t in next(triples(p, True)))
            else:
                xyz = next(triples(n, True))
            c[check(n, xyz)] += 1
        print(name, 'one triple each:', dict(c))
    collisions()
