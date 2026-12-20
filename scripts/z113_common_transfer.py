"""Finite 8/241 control for COMMON §§10–11. Run from repository root with -B."""

from math import gcd

from z112_hinge2_reflect import prime


def main():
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


if __name__ == '__main__':
    main()
