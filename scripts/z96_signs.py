"""Finite pressure tests: exact, nonzero signed triples; no large searches."""
from collections import Counter
from math import gcd, isqrt


def divisors(n):
    ds = [1]
    for q in range(2, isqrt(n) + 1):
        if q * q > n:
            break
        if n % q == 0:
            p = 1
            new = []
            while n % q == 0:
                n //= q
                p *= q
                new.extend(p * d for d in ds)
            ds.extend(new)
    if n > 1:
        ds += [n * d for d in ds]
    return ds


def triples(p, k):
    rows = [set() for _ in range(3)]
    for x in range(1, 3 * p // k + 1):
        a, b = k * x - p, p * x
        for d in divisors(b * b):
            if d > b:
                continue
            for h in (d, -d):
                y, r = divmod(h + b, a)
                z, s = divmod(b * b // h + b, a)
                if r or s or not y * z or 0 < y < x or 0 < z < x:
                    continue
                assert k * x * y * z == p * (x * y + x * z + y * z)
                t = tuple(sorted((x, y, z)))
                rows[sum(i < 0 for i in t)].add(t)
    return rows


def kernel(n):
    return n // max(d * d for d in divisors(n) if n % (d * d) == 0)


def lab(t, p):
    return sum(i % p == 0 for i in t), kernel(gcd(*t))


def gram(t):
    sign = -1 if min(t) < 0 else 1
    a, b, c = (sign * x // gcd(*t) for x in t)
    return a + b, a, a + c


def det(F):
    a, b, c = F
    return a * c - b * b


def dot(F, u, v):
    a, b, c = F
    x, y = u
    return (a * x + b * y) * v[0] + (b * x + c * y) * v[1]


def egcd(a, b):
    if not b:
        return abs(a), (1 if a > 0 else -1), 0
    g, x, y = egcd(b, a % b)
    return g, y, x - a // b * y


def combine(s, u, t, v):
    return tuple(s * x + t * y for x, y in zip(u, v))


def shortest(F, M, K):
    u, v = (1, 0), (0, 1)
    for r, s in M:
        a, b = (r * x + s * y for x, y in (u, v))
        g, x, y = egcd(a, b)
        if g:
            h = K // gcd(K, g)
            u, v = combine(h*x, u, h*y, v), combine(-b//g, u, a//g, v)
    assert abs(u[0]*v[1] - u[1]*v[0]) == K
    while True:
        if dot(F, v, v) < dot(F, u, u):
            u, v = v, u
        n = dot(F, u, u)
        k = (2 * dot(F, u, v) + n) // (2*n)
        if not k:
            return u
        v = combine(1, v, -k, u)


def bridge(S, P):
    F, G = gram(S), gram(P)
    g = gcd(det(F), det(G))
    U, V = isqrt(det(F)//g), isqrt(det(G)//g)
    assert det(F) == g * U**2 and det(G) == g * V**2
    a, b, c = F
    A, B, C = G
    K = U * A
    for w in (-V, V):
        M = [(U*B-w*b, -w*c), (w*a, U*B+w*b)]
        u = shortest(F, M, K)
        assert all((r*u[0] + s*u[1]) % K == 0 for r, s in M)
        v = tuple((r*u[0] + s*u[1])//K for r, s in M)
        t, r = divmod(dot(F, u, u), A)
        assert not r and dot(F, u, v) == t*B and dot(F, v, v) == t*C
        m, r = divmod(t, U**2)
        assert not r and u[0]*v[1] - u[1]*v[0] == m*U*w
        assert 3*m*m <= 4*g
        yield m*U*V, U, V, m, S, P, u, v


def test(p, k):
    rows = triples(p, k)
    tags = [Counter(lab(t, p) for t in s) for s in rows]
    common = set(tags[0]) & set(tags[2])
    opts = [z for s in rows[2] for t in rows[0] if lab(s,p) == lab(t,p) for z in bridge(s,t)]
    print(k, p, list(map(len, rows)), 'common', sorted(common), 'best', min(opts, default=None))
    if p == 3361:
        print('min UV', min(z[1]*z[2] for z in opts), 'min m', min(z[3] for z in opts))


if __name__ == '__main__':
    for k in (8, 4):
        for p in (131, 241):
            test(p, k)
    for p in (73, 193, 409, 577, 1009, 2521, 3361, 5569, 9601):
        test(p, 4)
