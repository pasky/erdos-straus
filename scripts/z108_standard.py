"""Translate the hidden prime and exhaust both types over the same support."""
from collections import defaultdict
from fractions import Fraction
from math import gcd, isqrt, prod

from z101_obstruction import check, controls, direct, divisors

B = 724634171
E = 2648045843
T = 207444810506743291
P = 15350915980075480561
D = 114240
Q = P - D
FACTORS = {
    B: [2, 5, 13, 5574109],
    E: [2, 13, 113, 901309],
    T: [2, 3, 5, 13, 17, 31253, 1001145811],
    P: [2]*4 + [3]*4 + [5, 7, 338424073634821],
    Q: [2]*4 + [3, 5, 7, 2029, 4503425326831],
    338424073634821: [2, 2, 3, 5, 29, 3373, 57662791],
    4503425326831: [2, 3, 3, 5, 71, 293, 409, 5881],
}


def prime(n):
    if n not in FACTORS:
        assert 1 < n < 2**31 and all(n % d for d in range(2, isqrt(n)+1))
        return
    fs = FACTORS[n]
    assert prod(fs) == n-1
    for r in set(fs):
        prime(r)
        assert any(pow(a, n-1, n) == 1 and gcd(pow(a, (n-1)//r, n)-1, n) == 1
                   for a in range(2, 100))


def smooth(limit, primes, x=1):
    if not primes:
        yield x
        return
    while x <= limit:
        yield from smooth(limit, primes[1:], x)
        x *= primes[0]


def letters(x, primes):
    ds = [1]
    for r in primes:
        d = 1
        old = ds[:]
        while x % r == 0:
            x //= r
            d *= r
            ds.extend(d*u for u in old)
    assert x == 1
    return ds


def splits(p, x, ds):
    # Full binary split after 1/x, via opposite divisors of px.
    k = 4*x-p
    slots = defaultdict(list)
    for u in ds:
        for a in (u, p*u):
            for b in slots[-a % k]:
                c = (a+b)//k
                y, z = sorted((p*x//a*c, p*x//b*c))
                assert Fraction(1, x)+Fraction(1, y)+Fraction(1, z) == Fraction(4, p)
                if y >= x:
                    yield x, y, z
            slots[a % k].append(a)


def support(p):
    alphabet = (T, E, B, 7, 5, 3, 2)
    out = set()
    count = 0
    for x in smooth(3*p//4, alphabet):
        if 4*x <= p:
            continue
        count += 1
        # Any hit has a negative letter of x, see note. Includes prime p separately.
        if x % B == 0 or x % E == 0:
            out.update(splits(p, x, letters(x, alphabet)))
    print(p, count, sorted(out))
    return out


def main():
    for n in (B, E, T, P, Q):
        prime(n)
    k, h = 74*B+9, (16*B**2-74*B+9)//81
    assert 81*E == 296*B-1333 and T == 2*h-B and P == 8*E*B-k
    assert k*h == 4*E*B**2+1 and 36*((B+1)//36) == B+1
    assert k > 8*max(E, B) and h > 4*max(E, B) and T*min(E, B) > P
    assert T % 4 == B % 4 == E % 4 == 3
    for p in (P, Q):
        assert p % 840 == 1
        for r in (2, 3, 5, 7, B, E, T):
            assert pow(r, (p-1)//2, p) == (p-1 if r in (B, E) else 1)
    assert support(P) == {check(P, 1, E, B, 2, T)}
    assert not support(Q)
    print('outside P', check(P, 2, (B+1)//36, 9, 1, 8*E-74))
    assert (Q+3) % 92 == 0
    print('outside Q', check(Q, 2, (Q+3)//92, 1, 8, 23))
    m = D//2
    assert 32+229*m+18*m*m == 64*97*9462239
    assert gcd(prod((B,E,T,P,Q)), 840*38083*677*97*9462239) == 1
    print('large gaps', k, h)
    for p, x in [(200041, 51049), (3361, 841), (3361, 850)]:
        wins = set(splits(p, x, divisors(x)))
        assert wins
        if p == 200041:
            assert check(p, 1, 71, 719, 1, 34616) in wins
        print('control', p, sorted(wins))
    assert direct(3361) == {v for x in range(841, 3*3361//4+1)
                           for v in splits(3361, x, divisors(x))}
    controls()


if __name__ == '__main__':
    main()
