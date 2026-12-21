"""Finite contact checks for MINWIND.  Run from repository root."""

from fractions import Fraction
from math import gcd, isqrt
from pathlib import Path


def k4(u, v, w, t):
    return (4*u*v-1)*(4*w*t-1)-4*u*t


def divisors(n):
    for i in range(1, isqrt(n)+1):
        if n % i == 0:
            yield i
            if i*i < n:
                yield n//i


def hits(n, h):
    for a in divisors(n):
        for b in divisors(n//a):
            if a <= b and (a+b) % h == 0:
                yield a, b, (a+b)//h, n//(a*b)


def solutions(n):
    # Full ET II: k=4abd-n=(a+b)/c <= a+b <= abd+1, so k <= (n+4)/3.
    for k in range((-n) % 4, (n+4)//3+1, 4):
        yield from hits((n+k)//4, k)


def check(n, kind, a, b, c, d):
    x, y, z = a*b*d, a*c*d, b*c*d
    if kind == 'I':
        x *= n
    else:
        y *= n
        z *= n
    assert min(x, y, z) > 0
    assert Fraction(4, n) == Fraction(1, x)+Fraction(1, y)+Fraction(1, z)


def decode(u, v, w, t):
    n = k4(u, v, w, t)
    h, s = 4*v*w-1, 4*w*t-1
    A, B = h*t-v, h*u-w
    assert h*n+1 == 4*A*B and n+s == 4*u*A
    assert (u*A % t == 0) == (u*v % t == 0)
    assert (A*B % v == 0) == (t*(u+w) % v == 0)
    for kind, a1, a2, r, k in [('I', A, B, v, h), ('II', A, u, t, s)]:
        if a1*a2 % r == 0:
            g = gcd(a1, r)
            a, b = a1//g, r//g
            assert a2 % b == 0 and (a+b) % k == 0
            check(n, kind, a, b, (a+b)//k, g*(a2//b))
            yield kind


def main():
    print('n: N_II D_even D_one (unordered)')
    for n in (25, 625, 131, 241, 105, 3361, 4545):
        ts = list(solutions(n))
        for row in ts:
            check(n, 'II', *row)
        print(n, len(ts), sum(d % 2 == 0 for *_, d in ts), sum(d == 1 for *_, d in ts))
    print('p: u v w t (single K4 paying II)')
    screen = Path('data/z58/screens/star_prime_zeros.txt')
    for row in screen.read_text().splitlines():
        if row.startswith('#'):
            continue
        p = int(row)
        word = next((u, v, ((p+4*u)//(4*u*v-1)+1)//4, 1)
                    for u in range(1, 301) for v in range(1, 301)
                    if (p+4*u) % (4*u*v-1) == 0)
        assert k4(*word) == p and 'II' in set(decode(*word))
        print(p, *word)
    for word in [(28, 1, 2, 6), (25, 1, 2, 5), (4, 9, 11, 14)]:
        n = k4(*word)
        print('word', n, word, sorted(set(decode(*word)) | set(decode(*word[::-1]))))
    u, v, w, t = 4, 9, 11, 14
    n = k4(u, v, w, t)
    assert n == 87721 and all(n % d for d in range(2, isqrt(n)+1))
    h, s, q = 4*v*w-1, 4*w*t-1, 4*u*v-1
    A, B = h*t-v, h*u-w
    for N, k in [(A*B, h), (u*A, s), (t*B, q)]:
        pairs = list(hits(N, k))
        print('slice', N, k, pairs)
        assert not pairs


if __name__ == '__main__':
    main()
