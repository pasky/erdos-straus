"""Exact local checks on quintic packets. No recurrence primality assumptions."""
from fractions import Fraction as Q
from math import gcd
from pathlib import Path


def screen(name):
    return [int(line.split()[0]) for line in Path('data/z58/screens', name + '.txt').read_text().splitlines() if line and not line.startswith('#')]


def val(n, p):
    if n == 0:
        return float('inf')
    return vp(n.numerator, p) - vp(n.denominator, p)


def vp(n, p):
    v = 0
    while n % p == 0:
        n //= p
        v += 1
    return v


def phi(t):
    return t**4 - t**3 + t**2 - t + 1


def divisors(n):
    d = 1
    while d*d <= n:
        if n % d == 0:
            yield d
            if d*d != n:
                yield n//d
        d += 1


def check(p, s, m):
    K, f = (p+m)//4, (s**5+1)//m
    assert 4*K == p+m and m*f == 1+s**5 and K%s == 0 and gcd(s, K//s) == 1
    y = p*K*f
    z = Q(y, s**5)
    assert Q(1, K)+Q(1, y)+1/z == Q(4, p) and z.denominator == s**4
    assert pow(s, (p-1)//2, p) == p-1
    for w in [Q(p*f), Q(m, p)]:
        k = (1+w)/s
        T = s+k
        L = (T*T-T-1)/w
        D = L*(L-4)
        assert val(L, p) == -1 and val(D/L**2-1, p) == 1
        a = {0: Q(s), 1: k}
        for i in range(1, 11):
            a[i+1] = (L-2)*a[i]+1-a[i-1]
            a[-i] = (L-2)*a[1-i]+1-a[2-i]
        j = 0 if w == p*f else -1
        for i in range(-10, 12):
            assert val(a[i], p) == min(i-j, j+1-i, 0)
        if j == 0:
            assert val(L, 2) == -val(s+1, 2) and val(D/L**2-1, 2) >= 3
            assert val(k+1, 2) >= val(s+1, 2)+2
        else:
            assert val(L, 2) == 0 and val(D-5, 2) >= 3 and val(a[-1], 2) >= 1
        wins = []
        for i in range(j, j+2):
            t = a[i]
            assert (t*a[i-1]-1)*(t*a[i+1]-1) == phi(t)
            if t <= 0 or t.denominator != 1 or t % 2 == 0:
                continue
            for b in (a[i-1], a[i+1]):
                W = t*b-1
                for mm in (p*W, p*(1+t**5)/W):
                    if mm > 0 and mm.denominator == 1 and (1+t**5)%mm == 0 and (p+mm)%(4*t) == 0 and mm%p:
                        wins.append((t, mm))
        assert wins == [(s, m)]


def eight(p):
    # Sorted x <= y <= z, split the residual via divisors of B^2.
    for x in range(p//8+1, 3*p//8+1):
        r = Q(8, p) - Q(1, x)
        a, b = r.numerator, r.denominator
        for d in divisors(b*b):
            if (d+b)%a == 0 and (b*b//d+b)%a == 0:
                return True
    return False


def dual_return():
    p, s, m = 577, 29, 2051115
    check(p, s, m)
    W = Q(m, p)
    T = s+(1+W)/s
    assert (T*T-T-1)/W == Q(11119, 1731)
    p, h = 17, Q(17, 3)
    s, k = 39, Q(1052, p)
    check(p, s, 41011)
    for _ in range(6):
        s, k = -56*(s+h)+85*(k+h)-h, -85*(s+h)+129*(k+h)-h
        assert (s+k)**2-s-k-1 == Q(71, p)*(s*k-1)
    assert s == 3*103*12071*1799261 and p*k == 173128861277612
    assert all(list(divisors(n)) == [1, n] for n in (3, 103, 12071, 1799261))
    check(p, int(s), int(p*(s*k-1)))


def main():
    dual_return()
    assert not any(eight(p) for p in (11, 17, 131, 241))
    cases = {'square': [n*n for n in range(3, 60, 2)], 'composite': screen('composite_zeros_le8e6'),
             'star': screen('star_prime_zeros'), 'gstar': screen('gstar_zeros'),
             'eight': screen('r8_zeros_1e10'), 'extra': [1009, 2521, 3361, 21841, 76441, 3153419441929, 6955940568721]}
    primes = set(sum((cases[k] for k in ('star', 'gstar', 'eight', 'extra')), []))
    todo = set(sum(cases.values(), []))
    hits = {}
    for s in range(3, 402, 2):
        ms = sorted({a*b for a in divisors(s+1) for b in divisors(phi(s)) if a*b % 4 == 3})
        for p in sorted(todo):
            for m in ms:
                if (p+m)%(4*s) == 0 and gcd(p, m*s) == 1 and gcd((p+m)//(4*s), s) == 1:
                    if p in primes:
                        check(p, s, m)
                    hits[p] = (s, m)
                    todo.remove(p)
                    break
    assert not set(cases['square']) & hits.keys()
    for key, group in cases.items():
        print(key, len(set(group) & hits.keys()), '/', len(group))
    for p in sorted(primes):
        print(p, hits.get(p))


if __name__ == '__main__':
    main()
