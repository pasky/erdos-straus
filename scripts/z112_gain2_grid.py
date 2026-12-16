"""One exact window check for notes/z112/GAIN2.md; no third-party packages."""

from itertools import product
from math import isqrt, prod


def prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n) + 1))


def determinant(matrix):
    # Fraction-free elimination with row swaps; exact division by previous pivot.
    a = [row[:] for row in matrix]
    n = len(a)
    sign = previous = 1
    for i in range(n - 1):
        pivot = next(j for j in range(i, n) if a[j][i])
        if pivot != i:
            sign = -sign
            a[i], a[pivot] = a[pivot], a[i]
        for j in range(i + 1, n):
            for k in range(i + 1, n):
                numerator = a[i][i] * a[j][k] - a[i][k] * a[j][i]
                a[j][k], rem = divmod(numerator, previous)
                assert not rem
        previous = a[i][i]
    return sign * a[-1][-1]


def main():
    p, k = 679415689, 67
    assert prime(p) and prime(k) and p % 840 in (1, 121, 169, 289, 361, 529)
    assert pow(p, (k - 1) // 2, k) == k - 1
    labels = (19, 83, 37, 71)
    d = prod(labels)
    assert p + k == 4 * 41 * d
    assert all(prime(r) for r in labels)
    divs = [prod(ds) for ds in product(*[(1, r) for r in labels])]
    support = {a % k for a in divs}
    assert len(support) == 16 and all(pow(a, 33, k) == 1 for a in support)
    # A and B use the *same* divisors, not two copies of d.
    grid = (0, 1, 2, 3, 4, 34, 35, 36)
    diffs = {(a - b) % k for a in grid for b in grid if a != b}
    assert diffs <= support | {k - a for a in support}
    a = len(grid)
    matrix = [[int((i - j) % k in grid) for j in range(k)] for i in range(k)]
    norm, rem = divmod(abs(determinant(matrix)), a)
    assert not rem and norm**2 * (k - 1)**33 > (a * a * (k - a * a))**33
    print('p, k, D, positive lifts, norm:', p, k, d, sorted(diffs & support), norm)
    # Independent direct identity after the determinant test.
    x = 41 * d
    b = 5893
    assert d % b == 0 and (1 + p * b) % k == 0
    y, ry = divmod(p * x + x // b, k)
    z, rz = divmod(p * x + p * p * x * b, k)
    assert ry == rz == 0 and 4 * x * y * z == p * (x * y + y * z + z * x)
    print('x, y, z:', x, y, z)


if __name__ == '__main__':
    main()
