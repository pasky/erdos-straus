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


def terminal_mod(p, e, u, t, n, modulus, dyadic_only=False):
    """§14 values modulo a test modulus, never constructing p^(4n+1)."""
    def mul(a, b):
        x, y, z, w = a
        i, j, k, ell = b
        return tuple(v % modulus for v in (
            x*i + y*k, x*j + y*ell, z*i + w*k, z*j + w*ell))

    def apply(mat, x, y):
        exponent = n
        while exponent:
            if exponent % 2:
                x, y = ((mat[0]*x + mat[1]*y) % modulus,
                        (mat[2]*x + mat[3]*y) % modulus)
            exponent //= 2
            mat = mul(mat, mat)
        return x, y

    P = pow(p, 4*n + 1, 2*e*u*modulus)

    def quotient(x, y):
        if not dyadic_only:
            return div(x, y) % modulus
        twos = y & -y
        return div(x, twos) * pow(y // twos, -1, modulus) % modulus

    X, Y = quotient(P + t, 2*e), quotient(P - t, 2*u)
    F = (p*p*X*Y - 1) * pow(t, -1, modulus) % modulus
    inv = pow(p, -1, modulus)

    def matrix(d):
        return (2*d*F*inv**2, -inv**2, 1, 0)

    b, b1 = apply(mul(matrix(u), matrix(e)), X, -1)
    bp, bp1 = apply(mul(matrix(e), matrix(u)), Y, 1)
    a = (2*u*F*bp - bp1) * inv % modulus
    ap = (2*e*F*b - b1) * inv % modulus
    assert (2*e*a*b + 1) % modulus == (2*u*ap*bp - 1) % modulus
    return a, b, ap, bp, F


# Projection at an actual failure (dyadic calculation, not an actual terminal prime).
assert terminal_mod(241, 23015, 28, 17, 1, 16, True)[:2] == (1, 1)
assert div(2*23015 + 1, 241) == 191 and div(23015 + 1, 28) == 822
assert all((x + 822 // x) % 191 for x in range(1, isqrt(822)+1) if 822 % x == 0)

# An actual terminal prime: only the residues of the very long recurrence are used.
p, e, u, t, n = 17, 263, 6, 8877593, 3461552387
assert prime(t) and t - 1 == 8*151*7349 and prime(151) and prime(7349)
assert all(pow(p, (t-1)//r, t) != 1 for r in (2, 151, 7349))
assert pow(p, 8*n + 4, t) == 4*e*u
assert terminal_mod(p, e, u, t, n, 16) == (1, 1, 7, 4, 5)
odd = []
for r in range(3, 1200, 2):
    if r != p and prime(r):
        a, b, ap, bp, _ = terminal_mod(p, e, u, t, n, r)
        assert a*b % r
        if ap*bp % r == 0:
            odd.append(r)
            assert (r-1) % 8 != 0
assert odd == [3, 5, 13, 43]
# Independent of the actual prime t above: test the extra prescribed signs in §17.
e, n, t = 168359, 3, 23610323897
assert e % 4 == 3 and (e+1) % u == (2*e+1) % p == 0
assert pow(p, 8*n + 4, 5*41) == (4*e*u) % (5*41)
assert terminal_mod(p, e, u, t, n, 16)[:2] == (1, 1)
assert terminal_mod(p, e, u, t, n, 41)[1] == 0
assert terminal_mod(p, e, u, t, n, 5)[3] == 0
assert pow(p, 20, 41) == 40 and pow(p, 20, 5) == 1
# §17 unipotent rule: check all four columns with distinct exact valuations.
def extend(x, modulus, residue, prime_power):
    return x + modulus * ((residue - x) * pow(modulus, -1, prime_power) % prime_power)


for column, ell in enumerate((41, 41, 5, 5)):  # a, b, a′, b′
    for r in (1, 3):
        modulus = ell ** (r + 1)
        n = extend(3, 256, (ell**r - 1) // 2 if column % 2 == 0 else ell**r, modulus)
        P = pow(p, 4*n + 1, modulus)
        e = extend(263, 256*3*p, p*p*P*P*pow(u, -1, modulus), modulus)
        t = extend(25, 256, pow(p, 4*n + 1, 3), 3)
        t = extend(t, 256*3, -pow(p, 4*n + 1, e), e)
        t = extend(t, 256*3*e, P if column in (0, 3) else -P, modulus)
        values = terminal_mod(p, e, u, t, n, modulus)
        for j, value in enumerate(values[:4]):
            assert gcd(value, modulus) == (ell**r if j == column else 1)
        assert terminal_mod(p, e, u, t, n, 16)[:2] == (1, 1)
print('MIRROR projected and terminal controls OK')
