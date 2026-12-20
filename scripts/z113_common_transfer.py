"""Exact 8/241 controls for COMMON §§10–14. Run from repository root with -B."""

from math import gcd

from z112_hinge2_reflect import prime


def quotient_test():
    p, h, M = 241, 8, 266490678087616840073216
    r, s, k = 1341839, 3189743, 10581359
    A, C = 345 * s, 276 * r
    assert all(map(prime, (p, r, s, (r - 1) // 2, (s - 1) // 2, k)))
    assert 175 * s == 416 * r + 1
    assert C + 1 == 35 * k and A + 1 == 104 * k
    f = gcd(A, C)
    assert f == 69 and A - C == k * f
    assert (M & -M) == 2**36
    assert (1 + k * pow(p, M + 1, h * A)) % (h * A) == 0
    assert (pow(p, M - 1, h * C) + k) % (h * C) == 0
    assert gcd(p, A * C * k * (A + 1) * (C + 1)) == 1
    assert pow(p, M, f) == 1 and (C // f - 1) % 35 == 0
    assert pow(C // f, (p - 1) // 2, p) == 1
    assert r % 8 == s % 8 == 7 and k % 32 == 15
    assert all(1 < x % p and pow(x, (p - 1) // 2, p) == 1 for x in (r, s))
    assert all(x > 23 for x in (r, s, (r - 1) // 2, (s - 1) // 2, k))
    x, y, z = 69, 2 * p, 2 * p * 69
    assert 4 * x * y * z == p * (x * y + x * z + y * z)
    print('both marks, first determinant at h=8; 4/241:', x, y, z)


def norm_boundary():
    p, h, Q = 241, 8, 7
    x, y = 5549, 24868
    M = 18531955304778599634567433296159668273984569344
    k = Q * x**2 + y**2
    A, B = Q * x**2, y**2
    C, D = Q * (x - y)**2, (Q * x + y)**2
    assert k == 833957231 and prime(k)
    assert next(t for t in range(2, p) if pow(t, 120, p) == p-1) == Q
    assert (M & -M) == 2**56
    assert gcd(A, B) == gcd(C, D) == 1 and gcd(A * B, C * D) == Q
    assert gcd(p, A * B * C * D * k * (A+B) * (C+D)) == 1
    assert A + B == k and C + D == (Q+1) * k
    assert B % Q == D % Q == 2
    assert (1 + k * pow(p, M + 1, h * A * B)) % (h * A * B) == 0
    assert (pow(p, M - 1, h * C * D) + k) % (h * C * D) == 0
    assert 8 * A * B == 2**7 * 7 * (31 * 179 * 6217)**2
    assert 8 * C * D == 8 * 7 * 3**4 * (19319 * 7079)**2
    print('norm boundary at h=8: k, A, B, C, D =', k, A, B, C, D)


def exact_sums(d, ell, A, B, C, D, P, M):
    p, h = 241, 8
    k = d * ell
    assert prime(ell) and ell > d
    assert (M & -M) >= 2**56
    assert gcd(A, B) == gcd(C, D) == 1 and gcd(A * B, C * D) == P
    assert gcd(p, A * B * C * D * k) == 1
    assert A + B == C + D == k and A not in (C, D)
    assert (1 + k * pow(p, M + 1, h * A * B)) % (h * A * B) == 0
    assert (pow(p, M - 1, h * C * D) + k) % (h * C * D) == 0
    print('exact sums at h=8: k, d, P =', k, d, P)


if __name__ == '__main__':
    quotient_test()
    norm_boundary()
    exact_sums(3, 39517733, 7 * 1391**2, 2 * 7246**2, 14 * 2879**2, 1585**2,
               14, 3607556125585759907441809496989683941376)
    exact_sums(9, 3649437751, 7 * 2891**2, 2 * 128036**2, 7 * 58511**2, 2 * 66634**2,
               56, 52813015563586066401995824745001019866239308136448)
