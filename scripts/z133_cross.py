"""Bounded replay for notes/z133/CROSS.md §§3–4. No prime search on the families.

ulimit -v 850000 && timeout 60 uv run --offline --no-project --with python-flint==0.9.0 python -B scripts/z133_cross.py
"""

from fractions import Fraction
from math import gcd, isqrt, prod

from flint import fmpz_poly, nmod_poly


def prime(n):
    return n >= 2 and all(n % k for k in range(2, isqrt(n) + 1))


def example():
    d = y = 3
    I, F, L, R = 267, 611, 285767, 7715708
    S, n = d * y**2, 4 * d - 1
    V, Z, i = (4 * I - 1) // n, (S * L - 1) // R, I * R // F
    B = (4 * I**2 * R - F * Z) // (F * L)
    A = B * R
    v, p = V * A, (4 * I - 1) * A - S
    x, X, k, q, j = d * v, I * A, v + S, A + S, B * L - i
    assert p == 103739754154009 and p % 840 == 169 and prime(p)
    assert (V, Z, B, A) == (97, 1, 12601, 97225636508)
    assert (k, q, i, j) == (9430886741303, 97225636535, 3371676, 3597578291)
    assert 4 * x == p + k and 4 * X == p + q and (gcd(v, X), gcd(v, B)) == (A, B)
    assert gcd(v, y) == 1 and (p + 4 * (d * y)**2) == k * n and F * i == I * R
    assert (1 + 4 * d**2 * y**2) * k**2 + 16 * x**2 * y**2 < k**3
    assert 64 * x**2 * d**4 * y**8 + 4 * d**4 * y**6 * k**2 < k**3
    assert Fraction(1, x) + Fraction(1, p * d) + Fraction(y**2, p * v) == Fraction(4, p)
    paid = (X, F * j * B, p * F * i * j)
    assert sum(Fraction(1, t) for t in paid) == Fraction(4, p)
    print('§3', p, paid)


def exact(f, k):
    q, r = divmod(f, k)
    assert not r
    return q


def rabin(f, n):
    w = nmod_poly([0, 1], 101)
    assert f.degree() == n
    u = w
    for j in range(1, n + 1):
        u = u**101 % f
        if n % j == 0 and prime(n // j):
            assert (u - w).gcd(f) == 1
    assert u == w


def family(a):
    # CRT: prescribe residues modulo the small cubes, 839² and 101.
    P = prod(r for r in range(2, 101) if prime(r))**3
    M = P * 839**3
    mods = (P, 839**2, 101)
    N = prod(mods)

    def crt(*digits):
        return sum(d * (N // m) * pow(N // m, -1, m) for d, m in zip(digits, mods)) % N

    root = 177
    root += 839 * (-((44 * root**2 + 1) // 839) * pow(88 * root, -1, 839) % 839)
    assert (44 * root**2 + 1) % 839**2 == 0
    c3 = (11 * root - 7) * pow(21, -1, 839**2) % 839**2
    t = fmpz_poly([0, 1])
    w = M * t
    lam = w + crt(0, 1, 0)
    U = w**3 + crt(0, 629, 2) if a else w
    K = 0 if a else w**11 + crt(0, c3, 0)
    W = (4 * lam - 1) * U + 1
    d, y = lam * W, 4 * lam * (W + 1) - 1
    n, S = 4 * d - 1, d * y**2
    I = d * y * (W + n * K)
    assert y * W == n * (W + 1) + 1
    if a:
        F, L = 839, 4 * I**2 + 839
        R, B = S * L - 1, exact(4 * S * I**2 - 1, F)
    else:
        F, L, R = 11, 839, 1
        B = exact(4 * F * exact(I, F)**2 + 1, L) - S
    i, Z = exact(I * R, F), exact(S * L - 1, R)
    assert F * L * B == 4 * I**2 * R - F * Z
    A = B * R
    p = (4 * I - 1) * A - S
    assert (A + S) * L == 4 * F * i**2 + 1
    degree = 100 if a else 60
    assert p.degree() == degree and p.content() == 1
    assert gcd(*(int(p(j)) for j in range(degree + 1))) == 1
    assert all(int(c) % 840 == (j == 0) for j, c in enumerate(p))
    assert int(p(0)) % (839 if a else 11) == (835 if a else 7)
    # Check p(t), and also the displayed polynomial in w = M t.
    f = nmod_poly([int(c) for c in p], 101)
    rabin(f, degree)
    scale = F if a else F * L
    g = nmod_poly([int(c) * scale * pow(M, -j, 101) for j, c in enumerate(f)], 101)
    assert (int(g[degree]), int(g[0])) == ((13, 100) if a else (70, 90))
    rabin(g, degree)
    print('§4', 'a' if a else 'b', 'degree', degree, 'irreducible mod 101, no fixed divisor')


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Run with assertions enabled')
    example()
    family(True)
    family(False)
