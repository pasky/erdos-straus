"""Small exact arithmetic replay for notes/z123/SEAM.md, §§3–5."""

from fractions import Fraction
from math import gcd, isqrt


def prime(p):
    return p > 1 and all(p % n for n in range(2, isqrt(p) + 1))


def mat(p, X, G):
    a, b, c, d = p, 0, 0, 1
    for k, n in enumerate(X):
        if k % 2:
            b, d = b - 2 * n * a, d - 2 * n * c
        else:
            a, c = a + 2 * n * b, c + 2 * n * d
    for k, n in enumerate(G):
        if k % 2:
            c, d = c + 2 * n * a, d + 2 * n * b
        else:
            a, b = a - 2 * n * c, b - 2 * n * d
    assert a * d - b * c == p
    return a, b, c, d


def check_family(E, l):
    p = (2 * l - 1) * E**2 + 4 * l * E - 4
    assert prime(p) and p % 8 == 1
    v = ((2 * l - 1) * E + 1) // 4
    s = (v + l) * E - 1
    a, b, c, d = mat(p, (1, v), (s,))
    assert (a, b, c, d) == (-E, 2 - 2 * l * E, 2, -(2 * l - 1) * E)
    assert a + d == b - c and a * b * c * d < 0
    z = (l - 1) * E + 2 * l
    k = l * (E + 2) - 2
    assert mat(p, (1, v), (s + 1,) + (1,) * (l - 1)) == (-k - 4, z, z, -k)
    assert z < k < 2 * z - 1
    assert mat(p, (1, v + l), (s,)) == (-E, 2, 2, -((2 * l - 1) * E + 4 * l))
    assert mat(p, (1, v + l, s), (s, v + l, 1)) == (p, 0, 0, 1)
    assert p * (v + l) == 4 * s * (v + l) - (1 + s)
    return p


def turns(p, F):
    u = 0
    for idx, n in enumerate(F[:-1]):
        if idx % 2:
            v = (v - n) % p
            u = pow(4 * v, -1, p)
        else:
            u = (u + n) % p
            v = pow(4 * u, -1, p)
        yield min(u, p - u), min(v, p - v)


def private_i(p, u, v):
    e, h = divmod(4 * u * v - 1, p)
    if h:
        return []
    assert e > 0
    return [(r, u * v // r) for r in range(1, p // 2 + 1)
            if u * v % r == 0 and u * v // r <= p // 2
            and (u + r) % e == (v + u * v // r) % e == 0]


def test(p, U, z, K):
    j = U // (2 * z) + 1
    b = 2 * j * z - U
    u, r = divmod(b + 1 - z // 2, 3)
    assert not r and u > 0
    s, r = divmod(b + 3 * p, 12 * u - 4)
    if r:
        return None
    t, _, w, a = mat(p, (u, 1, 1), (s, 1))
    assert t == b and w == z
    i, r = divmod(K + a, 2 * z)
    assert not r and i > 0
    assert mat(p, (u, 1, 1, i), (s, 1, j)) == (-U, z, z, -K)
    return i, j, b, u, s, a


def main():
    assert check_family(7, 5) == 577
    assert check_family(115, 5) == 121321
    assert 121321 % 840 == 361 and gcd(121321, 420 * 2 * 115 * 117) == 1
    p = 3361
    assert prime(p)
    F, G = (872, 1, 1, 1), (1, 7, 5)
    assert mat(p, F, G) == (-103, 48, 48, -55)
    a, b, c, d = mat(p, (872,), (1, 7, 1))
    assert (a, b, c, d) == (-59, 52, -34, -27)
    assert a + d == c - b and a * b * c * d < 0
    F1, G1 = (873, 1, 1, 1), (1, 7, 1, 3)
    assert mat(p, F1, G1) == (-31, 24, 24, -127)
    assert test(p, 103, 48, 55) is None
    assert test(p, 31, 24, 127) == (17, 1, 17, 2, 505, 689)
    original = [(872, 741), (1394, 742), (1393, 1435), (244, 1436), (249, 847), (1, 840)]
    assert list(turns(p, F + G[::-1])) == original
    assert list(turns(p, G + F[::-1])) == original[::-1]
    seam = [(873, 821), (1105, 822), (1106, 1192), (248, 1196), (249, 847), (1, 840)]
    # Both new prefixes end B: merge those runs at the midpoint.
    full = F1[:-1] + (F1[-1] + G1[-1],) + G1[-2::-1]
    assert list(turns(p, full)) == seam
    assert list(turns(p, full[::-1])) == seam[::-1]
    for u, v in original + seam:
        assert not private_i(p, u, v) and not private_i(p, v, u)
    assert (90, 1111) in private_i(p, 505, 198)
    assert (4 * 505 * 198 - 1) // p == 119
    assert sum(Fraction(1, x) for x in (336066390, 5555, 990)) == Fraction(4, p)
    p = 446401
    assert p % 840 == 361 and prime(p)
    assert mat(p, (259, 1, 1, 1), (432, 1, 1)) == (-2071, 1898, 1898, -1955)
    assert p + 2 * 115**2 == (2 * 2 * 115 + 173) * (2 * 3 * 115 + 57)
    assert (p + 2 * 115**2) % (2 * 4 * 115 + 173) == 675
    assert mat(p, (259, 1), (431,)) == (-115, -632, 518, -1035)
    assert mat(p, (259, 4), (431, 2)) == (-115, 58, 58, -3911)
    assert mat(p, (259, 6, 431), (431, 6, 259)) == (p, 0, 0, 1)
    print('SEAM: OK')


if __name__ == '__main__':
    main()
