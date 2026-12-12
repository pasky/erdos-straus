"""Small exact checks for SIMULTANEOUS §§1–3; run from repo root."""
from math import gcd, isqrt
from pathlib import Path


def divisors(n):
    for i in range(1, isqrt(n) + 1):
        if n % i == 0:
            yield i
            if i*i != n:
                yield n//i


def check(p, r, b, c, z, e):
    B = 4*e*b
    v = (B*b+1)//z
    u = (p+B*b)//r
    f = (b+c)//z
    t = (p*c+b)//r
    d = u*f-b
    x = (4*e*c*c+1)//z
    w = (1+4*e*p*c*c)//r
    assert B*d-p == u*v > 0 and not (b+d) % u and not (B*b+1) % v
    assert z*v == B*b+1 and u*r == p+B*b and z*f == b+c
    assert B*c == r*z+1 and p*c+b == r*t and t == u*c-b*z
    assert v*x == r*r+4*e*f*f and u*w == p*z*z+4*e*t*t
    assert u == B*t-p*z and w == 4*e*c*t-z


def slopes(r):
    out = {}
    for b in range(1, r//2 + 1):
        for e in range(1, r//(2*b) + 1):
            for z in divisors(4*e*b*b + 1):
                c, rem = divmod(r*z + 1, 4*e*b)
                if rem or c < b or gcd(b, c) > 1 or (b+c) % z:
                    continue
                for i, j in {(b, c), (c, b)}:
                    a = -i*pow(j, -1, r) % r
                    assert pow(a, (r-1)//2, r) == r-1
                    check(a+24*r, r, i, j, z, e)
                    out.setdefault(a, []).append((i, j, z, e))
    return out


def exceptions(m, h, goals):
    """All sorted multisets after deleting 1,h, with h multiplicity parity."""
    bad = {-pow(d, -1, m) % m for d in divisors(55)}
    rest = [a for a in range(2, m) if gcd(a, m) == 1 and a != h and a not in bad]
    assert h*h % m == 1
    assert all(any(pow(a, i, m) in bad for i in range(1, m)) for a in rest)

    def extend(start, seq, prod, subs):
        for parity in (0, 1):
            k = h**parity
            total = prod*k % m
            if total in goals and all(d*k % m not in bad for d in subs):
                yield total, seq, parity
        for i in range(start, len(rest)):
            a = rest[i]
            extra = {a*d % m for d in subs}
            if extra.isdisjoint(bad):
                yield from extend(i, seq+(a,), prod*a % m, subs | extra)

    return sorted(extend(0, (), 1, {1}))


def survives(p):
    if p % 11 == 2:
        a, d = p+64, 324*p+1
    else:
        assert p % 11 == 6
        a, d = 64*p+1, p+324
    assert a % 55 == d % 55 == 0
    return p % 13 != 1 and all(j % m != m-1 for n, m in [(a, 16), (d, 36)] for j in divisors(n))


def stress():
    for p in range(1, 5000000, 840):
        if p % 11 not in (2, 6) or any(p % i == 0 for i in range(2, isqrt(p)+1)):
            continue
        if survives(p):
            yield p


if __name__ == '__main__':
    for r in (3, 5, 7, 11, 13, 17, 19):
        s = slopes(r)
        miss = set(range(1, r)) - {i*i % r for i in range(1, r)} - s.keys()
        print(r, len(s), sorted(miss), {a: s[a] for a in s if a in (2, 6)} if r == 11 else '')
    for args in [(16, 7, [7]), (36, 19, [19, 31])]:
        print(args[0], exceptions(*args))
    for name in ['star_prime_zeros', 'gstar_zeros', 'r8_zeros_1e10', 'composite_zeros_le8e6']:
        rows = (Path('data/z58/screens') / (name+'.txt')).read_text().splitlines()
        ns = [int(s.split()[0]) for s in rows if s and not s.startswith('#')]
        panel = [n for n in ns if n % 120 == 1 and n % 11 in (2, 6)]
        print(name, len(ns), 'in profile', panel, 'survive', [n for n in panel if survives(n)])
    from itertools import islice
    print('stress primes', list(islice(stress(), 6)))
