"""Finite controls for notes/z111/MIRROR.md. No third-party dependencies."""

from math import gcd, isqrt, lcm


def prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n) + 1))


def numerator_eight(p):
    for x in range(p // 8 + 1, 3 * p // 8 + 1):
        a, b = 8 * x - p, p * x
        for y in range(b // a + 1, 2 * b // a + 1):
            if (b * y) % (a * y - b) == 0:
                return True
    return False


def marks(p, k, ell, M, modulus):
    return (1 + k * pow(p, M + 1, modulus)) % modulus == 0 and (
        pow(p, M - 1, modulus) + ell
    ) % modulus == 0


for p in (131, 241):
    assert prime(p) and not numerator_eight(p)

for h, p, A, B, k, ell, M, period, first, second in (
    (8, 131, 2, 4903, 5, 981, 8772, 9804, 656, 1112),
    (4, 193, 31, 77, 3, 27, 22, 30, 580, 220),
):
    m = h * A * B
    assert prime(p) and gcd(A, B) == gcd(p, m * k * ell * (A + B)) == 1
    assert (A + B) % lcm(k, ell) == 0 and k != ell
    assert marks(p, k, ell, M, m) and pow(p, period, m) == 1
    assert M % (period & -period) == 0
    assert ((1 + p * k) % m, (p + ell) % m) == (first, second)


def div(n, d):
    q, r = divmod(n, d)
    assert r == 0
    return q


# Compute the split labels from the two backwards recurrences alone.
p, h, q, n, L = 17, 4, 3, 5, 4
i, u = 2 * n + 1, h // 2
P = p ** (2 * i - 1)
assert (P + 1) % (q * q) == (4 * n + 1) % q == 0
F = div(p * p * (P * P - 1), 4 * u * q) - 1
b1, b = -1, div(P + 1, 2 * q)
c1, c = 1, div(P - 1, 2 * u)
for j in range(i - 1, 0, -1):
    e, v = (u, q) if j % 2 else (q, u)
    b1, b = b, div(2 * e * F * b - b1, p * p)
    c1, c = c, div(2 * v * F * c - c1, p * p)
a = div(2 * u * F * c - c1, p)
d = div(2 * q * F * b - b1, p)
A, B = a * d, b * c
k = div(A + B, F)
assert p * k == 2 * q * a * b + 1 == 2 * u * c * d - 1
assert gcd(A, B) == gcd(p, A * B * k * F) == 1
assert min(a, b, c, d, k, F) > 0
assert (a % (4 * L), b % (4 * L)) == (1 + 2 * L, 1)
assert (pow(a, 8, p), pow(b, 8, p)) == (p - 1, 1)

M, modulus, support = L, 1, []
for r in range(2, 212):
    if not prime(r):
        continue
    power = 1
    while (h * A * B) % (power * r) == 0:
        power *= r
    if power > 1:
        support.append(r)
        modulus *= power
        M = lcm(M, power // r * (r - 1))
assert support == [2, 43, 151] and M & -M == L
assert marks(p, k, k, M, modulus)
assert prime(227) and a * b % 227 == 0 and 227 % 4 == 3
# Propagate the large integer pair back to its specified terminal data by §7.
x, y = A, B
H = 4 * u * q * F**2
for j in range(i):
    assert x > y > 0
    x, y = p * p * y, (H - 2 * p * p) * y - p * p * x
assert (x, y) == (F + 1, -1)
print('MIRROR controls OK; bits of A,B,k:', *(x.bit_length() for x in (A, B, k)))
