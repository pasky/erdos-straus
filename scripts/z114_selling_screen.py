"""Finite decoder tests only. No analytic input. See notes/z114/SELLING.md."""
from fractions import Fraction
from math import isqrt
from pathlib import Path


def prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n) + 1))


def check(p, xyz):
    assert min(xyz) > 0 and sum(Fraction(1, x) for x in xyz) == Fraction(4, p)


def decode(p, a, t, b):
    assert p == a * t * b - a - b
    if t % 4 == 0:
        h = t // 4
        return h*a*b, p*h*a, p*h*b
    for u, v in ((a, b), (b, a)):
        f = t*v - 1
        if u % 4 == 0:
            h = u // 4
            return h*f, p*t*h, p*t*h*f
        if (t*u-1) % 4 == 0:
            h = (t*u-1) // 4
            return h*v, h*v*f, p*h*f
    raise AssertionError((p, a, t, b))


def divisors(n):
    fs = []
    for i in range(2, isqrt(n) + 1):
        if i*i > n:
            break
        if n % i == 0:
            power = 1
            while n % i == 0:
                n //= i
                power *= i
            fs.append((i, power))
    if n > 1:
        fs.append((n, n))
    out = [1]
    for d, e in fs:
        old = out.copy()
        while e > 1:
            out.extend(e*x for x in old)
            e //= d
    return out


def word(p):
    for a in range(2, min(p, 100000)):
        for q in divisors(p+a):
            if (q+1) % a == 0 and pow(q, (p-1)//2, p) == p-1:
                t, b = (q+1)//a, (p+a)//q
                if min(t, b) >= 2:
                    return a, t, b
    raise AssertionError(p)


def panel(name):
    lines = Path(f'data/z58/screens/{name}.txt').read_text().splitlines()
    return {int(line.split()[0]) for line in lines if line and not line.startswith('#')}


def main():
    cs = panel('composite_zeros_le8e6') | {4545, 897961}
    squares = {x*x for x in range(1, 200, 2)}
    assert not any(prime(n) for n in cs | squares)
    print('primality gate rejects', len(cs), 'composites and', len(squares), 'odd squares')
    check(131, (33, 2*33*131, 2*33*131))
    ps = {193, 241, 2521, 3361, 66529, 5101441, 11119687681, 6955940568721}
    ps |= panel('star_prime_zeros') | panel('gstar_zeros') | panel('r8_zeros_1e10')
    print('p a t b x y z')
    for p in sorted(ps):
        assert p % 4 == 1 and prime(p)
        w = word(p)
        xyz = decode(p, *w)
        check(p, xyz)
        print(p, *w, *xyz)


if __name__ == '__main__':
    main()
