"""Exact arithmetic for FLOOR §7. No distribution or interval claim."""

from fractions import Fraction
from math import gcd, isqrt, prod


def prime_by_trial(n):
    return n >= 2 and all(n % i for i in range(2, isqrt(n) + 1))


p = 100000000054921
factors = (2, 2, 2, 3, 5, 7, 214939, 553867)
assert prod(factors) == p - 1 and all(map(prime_by_trial, factors))
assert pow(11, p - 1, p) == 1
assert all(gcd(pow(11, (p - 1) // l, p) - 1, p) == 1 for l in factors)
assert p % 840 == 1

M = d = 11
B = 43
R = 26261
D = M * R
J = (B + 1) // d
P = (p + D) // (4 * B)
assert 4 * B * P == p + D and D**2 < P
assert prime_by_trial(R) and R % 4 == 1 and pow(R, (p - 1) // 2, p) == 1
q = (p + 4 * P) // d
Q = p * J + B
assert q * d == p + 4 * P and q % M == 0
assert q * B == p * J + R
h = 17**2
m = Q // h
assert h * m == Q and m > 40 * isqrt(p) and gcd(m, q * B) == 1
assert m > J * B * (J + B) and (m + 1) % (4 * J * B) == 0
assert (Q + 1) % (4 * J * B) != 0
C = (m + 1) // (4 * J * B)
j = (h - 1) // (4 * J)
assert h == 4 * J * j + 1 and B * h * C == (p + d) // 4 + j
assert Fraction(1, B * h * C) + Fraction(1, p * J * B * C) + Fraction(1, p * J * h * C) == Fraction(4, p)


def check(a, s, t, u, v, r):
    w = a * u - p * t
    b = 4 * u * v - 1
    assert pow(a, (p - 1) // 2, p) == p - 1
    assert a == 4 * s * t - 1 and w > 0 and 4 * v * w - a == r
    assert a * b - 4 * t * v * p == r and 0 < 16 * r**2 < p
    print('q,Q,w,r:', a, b, w, r)
    return b, w


assert check(B, d, J // 4, (q + 1) // 4, 1, R) == (q, (B + R) // 4)
assert check(q, 1, (q + 1) // 4, (p + d) // 4, J, R) == (Q, P)
assert P > isqrt(p) and R < 4 * P // gcd(P, (q + 1) // 4)
assert check(m, B * C, J, h, J * C, 1)[1] == B
print('paid at d+4j =', d + 4 * j, 'C =', C)
