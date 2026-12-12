"""One-prime quaternion difference experiment (z88 EXTRACT)."""
from collections import Counter
from fractions import Fraction
from math import gcd, isqrt
from pathlib import Path


def prime(p):
    return p > 1 and all(p % i for i in range(2, isqrt(p) + 1))


def words(p, f, e=1):
    m = 1 + 4 * f * f * e * p
    for a in range(4 * f * e - 1, isqrt(m) + 1, 4 * f * e):
        if m % a == 0:
            yield a


def decode(p, f, e, a):
    m = 1 + 4 * f * f * e * p
    assert m % a == 0 and (a + 1) % (4 * e * f) == 0
    b, d = (a + 1) // (4 * e * f), (m // a + 1) // (4 * e * f)
    terms = (e * b * d, p * e * f * b, p * e * f * d)
    assert min(terms) > 0 and sum(Fraction(1, x) for x in terms) == Fraction(4, p)
    return terms


def direct(p):
    r = isqrt(p)
    sphere = []
    for i in range(-r, r+1):
        t = isqrt(p - i*i)
        for j in range(-t, t+1):
            v = p - i*i - j*j
            k = isqrt(v)
            if k*k == v:
                for z in {k, -k}:
                    sphere.append((i, j, z))
    return Counter(p - a*x - b*y - c*z for a,b,c in sphere for x,y,z in sphere)


def dual(p):
    # chi_{-4p}(d) and its divisor convolution on [1,2p).
    assert prime(p) and p % 4 == 1
    r = [0] * (2*p)
    for i in range(1, 2*p, 2):
        a = pow(i, (p-1)//2, p)
        v = (1 if a == 1 else -1 if a else 0) * (1 if i % 4 == 1 else -1)
        for j in range(i, 2*p, i):
            r[j] += v
    return {i:24*r[i]*r[2*p-i] for i in range(1, 2*p) if i != p and r[i] and r[2*p-i]}


def test(p, brute=False):
    hist = dual(p)
    if brute:
        raw = direct(p)
        raw.pop(p, None)  # orthogonal pairs only give gcd 1
        assert raw.pop(0) == raw.pop(2*p) and hist == raw
    missing, found = [], []
    for f in range(1, isqrt(p)+1):
        m = 4*f*f*p + 1
        for a in words(p, f):
            decode(p, f, 1, a)
            g = m // a
            n = sum(hist.get(i, 0) for i in range(a, 2*p, a) if gcd(i, m) == a)
            k = sum(hist.get(i, 0) for i in range(g, 2*p, g) if gcd(i, m) == g)
            (found if n+k else missing).append((f,a,g,n,k))
    return found, missing


def main():
    for p in (5,13,17,29,37,41,97,193,241,409,577,3361,5569):
        a,b = test(p, True)
        print('raw+dual', p, len(a), len(b), (a+b)[:2])
    for p in (37, 3361):
        assert not any(list(words(p, f)) for f in range(1, p+1))
    p, f, a = 55609, 732, 2927
    m = 1 + 4*f*f*p
    print('lost', p, f, a, m//a, decode(p,f,1,a))
    assert prime(p) and m//a > 2*p
    raw = direct(p)
    assert not any(gcd(i,m) == a for i in raw if i)
    print('larger', sorted({gcd(i,m) for i in raw if i and i%a == 0}))
    # explicit dilation at this input, independently of the dual formula
    for h in range(2, 4):
        if gcd(h, m) > 1:
            continue
        raw = direct(h*h*p)
        n = sum(c for i,c in raw.items() if gcd(m,i) == a)
        if n:
            print('regained', h, n)
            break
    root = Path('data/z58/screens')
    for file in ('star_prime_zeros','gstar_zeros','r8_zeros_1e10','composite_zeros_le8e6'):
        rows = [int(s.split()[0]) for s in (root/(file+'.txt')).read_text().splitlines() if s and not s.startswith('#')]
        # Bounded screen only: II_1, 1 <= f <= 8. No assumption of completeness.
        rescued = 0
        for p in rows:
            sol = [(f,a) for f in range(1,9) for a in words(p,f)]
            for f,a in sol:
                decode(p,f,1,a)
            rescued += bool(sol)
        print(file, rescued, '/', len(rows))


if __name__ == '__main__':
    main()
