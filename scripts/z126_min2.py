"""Substitution checks for the examples of z126 MIN §§8–10 (not a census)."""

from fractions import Fraction
from itertools import product
from math import gcd, isqrt

from z126_min import k, matrix


def label(p, f, g):
    z = k(f) * k(g)
    if f and g:
        z -= p * k(f[1:]) * k(g[1:])
    return z


def divs(n):
    return {d for a in range(1, isqrt(n) + 1) if n % a == 0 for d in (a, n // a)}


def check(p, f, g, j=None):
    """The three noncanonical A examples only: m=1 in (9)–(16)."""
    assert p % 24 == 1 and len(divs(p)) == 2
    for i, r in product(range(len(f) + 1), range(len(g) + 1)):
        z = label(p, f[:i], g[:r])
        assert z > 0 and z % p
    u, v, w = f
    s, t = g
    Q, B = k((u, v)), k((v, w))
    x, y = label(p, f[:-1], g), label(p, f, g[:-1])
    m, rem = divmod(label(p, f, g), 2)
    assert rem == 0 and m == 1 and y > 1 and x < p
    h, L = (y - 1) // 4, (p - x) // 4
    assert y == 1 + 4 * h and p == x + 4 * L
    assert label(p, (s, t, h), (u, v)) == 2 * L
    assert label(p, (s, t, h), (u,)) == 1 + 4 * L * w
    X = (p + Q) // 4
    I = {(4 * d + 1) // Q for d in divs(X**2) if (4 * d + 1) % Q == 0}
    assert (B in I) == (t == 1 and h * k(g) ** 2 % (4 * v) == 0)
    print(p, 'x y Q B L v', x, y, Q, B, L, v)
    if j is None:
        assert v**2 * (1 - t)**2 >= (Q * B - 1) // 4 and B not in I
        return
    assert t == 1 and j in I and j == (B if p == 15289 else w // u)
    assert I == {(4 * h * b // a + 1) // Q
                 for a in divs(h) for b in divs(h * x * x)
                 if gcd(a, b) == 1 and (a - u * b) % Q == 0}
    Y, D = (p * j + 1) // 4, (Q * j - 1) // 4
    triple = X, p * Y, X * Y // D
    assert sum(Fraction(1, n) for n in triple) == Fraction(4, p)
    assert sum(n % p == 0 for n in triple) == 1
    print('Type I', sorted(I), triple)
    if p == 15289:
        assert w % u != 0
        R = {d % Q for d in divs(X)}
        assert not R.intersection({-r % Q for r in R})
    else:
        assert B not in I


def main():
    check(193, (2, 4, 1), (25, 6))
    check(3361, (1, 25, 7), (849, 1), 7)
    p = 15289
    f = (138, 1, 6, 2, 1, 1, 6116)
    g = (28, 1, 3086, 1, 1, 1, 1)
    a, b, c, d = matrix(f)
    A, B, C, D = matrix(g)
    assert (a, p * b, c, d) == (D, C, p * B, A)
    check(p, f[:3], g[:2], 23)


if __name__ == '__main__':
    main()
