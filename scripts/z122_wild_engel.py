"""One-engine arithmetic controls of WILD §§10–11; no ES census."""

from fractions import Fraction
from math import gcd, isqrt, prod


def prime(p):
    return p > 1 and all(p % i for i in range(2, isqrt(p) + 1))


def chi(n, p):
    return pow(n, (p - 1) // 2, p)


def expand(u, n, core):
    assert gcd(u, n) == 1 and 0 < u < n and n % core == 0
    b, h = n, u
    digits = []
    while h:
        smooth = b // core
        # Small controls only; enumerate the available divisors directly.
        g = max(j for j in range(1, smooth + 1) if smooth % j == 0 and j * h <= b)
        m = g * ((b + g * h - 1) // (g * h))
        digits.append(m)
        remove = gcd(m, smooth)
        h = (h * m - b) // remove
        b //= remove
        assert 0 <= h < b
    product = prod(digits)
    t, rem = divmod(product, n)
    assert rem == 0 and all(m > 1 for m in digits)
    assert sum(product // prod(digits[:i]) for i in range(1, 1 + len(digits))) == t * u
    return t, digits[::-1]


def check(p, d, Q, h, start, labels, paid):
    assert p % 24 == 1 and prime(p) and d % 4 == 3 and d * d < p
    assert Q == next(j for j in range(2, isqrt(p) + 1) if chi(j, p) == p - 1)
    assert h == -pow(p, -1, d) % d and h % 4 == 3
    t, path = expand(h, d, Q)
    assert path == labels and t * (h * d + 1) == start < p
    assert chi(labels[0], p) == p - 1 and all(chi(z, p) == 1 for z in labels[1:])
    k = start
    for z in labels:
        k, rem = divmod(p + k, z)
        assert rem == 0 and 0 < k < p
    assert k * d == 1 + h * (p + d) and (p + d) % (4 * h)
    M = k - h
    m = (d + h - 1) // h
    J, e = m * h - d, m * M - p
    assert 0 < e < p and 0 < J < h and e * h == 1 + J * M
    assert chi(M, p) == p - 1 and M % 4 == 0
    assert (M * m * m % (4 * J) == 0) == paid
    if paid:
        g = gcd(J, m)
        assert J // g == 2 and chi(g, p) == 1
        X, price = (p + e) // 4, M * J // 4
        # For e/(pX) take opposite ratio p·price/X and construct both denominators.
        u, v = p * price, X
        f = gcd(u, v)
        u, v = u // f, v // f
        assert p * X % (u * v) == 0 and (u + v) % e == 0
        slots = [X] + [p * X * ((u + v) // e) // q for q in (u, v)]
        assert sum(Fraction(1, z) for z in slots) == Fraction(4, p)
        print('slots', slots)
    print('p,k,M,m,J,e,chi(h),switch', p, k, M, m, J, e, chi(h, p), paid)


check(610681, 351, 13, 119, 292390, [13, 63, 3], True)
check(65521, 51, 17, 11, 26976, [17, 6, 4, 6], False)
