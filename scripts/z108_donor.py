"""Exact shared-slot construction, independent of enumerations of ES solutions."""
from fractions import Fraction
from math import gcd, isqrt, lcm, prod


def prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n) + 1))


def join(x, M, y, N):
    return x + M * ((y - x) * pow(M, -1, N) % N), M * N


def strip(x, y):
    while (d := gcd(x, y)) > 1:
        x //= d
    return x


def make():
    # Seven path edges, common slot. No p or ES triple is input.
    B, k, h = 3, 6299, 59
    m = (k - 1) // 2
    q = [1, 709, 827, 1063, 1181, 1889, 2243, 1]
    L = [5 * a * b for a, b in zip(q, q[1:])]
    r = len(L)
    t = prod(L[::2]) // prod(L[1::2])
    assert all(prime(x) and x % h == 1 for x in q[1:-1])
    assert (h + 1) % (4 * B * t) == 0
    b = [k * x - 2 * m * B for x in L]
    # A private prime exists iff some non-unit remains after support stripping.
    constants = 2 * k * m * h * B * prod(q) * (h + 1)
    left = [strip(x, constants * prod(b[:i] + b[i + 1:])) for i, x in enumerate(b)]
    assert min(left) > 1 and strip(m, (h + 1) * prod(q)) > 1
    base = 2 * B * lcm(*b, 105)
    support = constants * base
    J, W, H = [x for x in range(101, 1000) if prime(x) and
               (support * t * (t - B) * (k * t - B)) % x][:3]
    # V zero at J, 1 at W, pt+B zero at H. p ≡ 1 mod 2^e for Proth.
    x, M = join(0, base * J, 1, W)
    x, M = join(x, M, (k * t - B) * pow(2 * m * t, -1, H), H)
    x, M = join(x, M, -B * pow(t, -1, h), h)
    e = (k * M).bit_length() + 16
    v0 = ((k + 1) // 2 * pow(m, -1, 2 ** (e - 1))) % 2 ** (e - 1)
    assert v0 % 4 == 2
    y, step = join(x // 2, M // 2, v0 // 2, 2 ** (e - 2))
    for i in range(10000):
        V = 2 * (y + step * i)
        p = 2 * m * V - k
        assert (p - 1) % 2 ** e == 0 and 2 ** e > isqrt(p)
        root = next((a for a in range(2, 25) if pow(a, (p - 1) // 2, p) == p - 1), None)
        if root:
            break
    else:
        raise AssertionError('no certificate')
    assert p % 840 == 1 and p % h == V % h
    print('p', p)
    print('2-exponent at least', e, 'base', root)
    print('B k h m V', B, k, h, m, V)
    print('b', b)
    print('private remainders', left)
    print('J W H', J, W, H)
    assert V % J == (V - 1) % W == (p * t + B) % H == 0
    assert p > max(support, J, W, H)
    U = m * V
    rows = [(U, p * m * (V - 1), V * m * (V - 1))]
    for f, v in zip(L, b):
        R = V // (2 * B * v)
        assert V == 2 * B * v * R
        rows.append((U, 2 * m * B * p * R * f, v * p * R * f))
    for row in rows:
        assert sum(n % 2 for n in row) == 1
        assert sum(Fraction(1, n) for n in row) == Fraction(2, p)
    assert len(set(tuple(sorted(row)) for row in rows)) == r + 1
    C = (h + 1) // 4
    G = [Fraction(rows[0][1], rows[0][2])] + [Fraction(2 * z, p) for _, _, z in rows[1:]]
    assert all((g.numerator + (1 if i else -1) * g.denominator) % h == 0 for i, g in enumerate(G))
    assert all((g.numerator * g.denominator) % J == 0 for g in G)
    assert p * C % J
    out = G[0] * prod(G[1::2]) / prod(G[2::2])
    a, d = out.numerator, out.denominator
    assert out == Fraction(p * t, B) and (a + d) % h == 0
    T = (a + d) // h
    assert p * C % (a * d) == 0 and T % H == 0 and prod(prod(z) for z in rows) % H != 0
    triple = p * C, p * C * T // a, p * C * T // d
    assert sum(Fraction(1, n) for n in triple) == Fraction(4, p)
    print('L', L)
    print('T', T)
    print('triple', *triple)


def miss():
    q = 7561
    p = 2 * q - 1
    assert p % 840 == 1 and all(map(prime, (p, q, q - 2)))
    print('shared-slot miss', p, 'q', q)


if __name__ == '__main__':
    make()
    miss()
