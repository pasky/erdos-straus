"""Finite obstruction table for the ordinary 2-isogeny example, LANDING §4.

Enumerate primitive projective pairs over Z/m by using the two unit charts.
These are exclusion checks, not a local solver or a search in U-models.
"""
from math import isqrt, prod


def prime(p):
    return p > 1 and all(p % j for j in range(2, isqrt(p) + 1))


def candidates(B, factors):
    assert prod(p ** e for p, e in factors) == B
    ds = {1, -1}
    for p, _ in factors:
        assert prime(p)
        ds.update({p * d for d in ds})
    return ds


def obstruction(A, B, d, m):
    assert B % d == 0
    squares = {i * i % m for i in range(m)}
    return all((d * u**4 + A * u*u * v*v + (B // d) * v**4) % m not in squares
               for i in range(m) for u, v in ((i, 1), (1, i)))


def table(A, B, factors):
    ds = candidates(B, factors)
    real = {d for d in ds if d < 0 and A < 0 and B > 0}
    dyadic = {d for d in ds - real if obstruction(A, B, d, 256)}
    odd = {d for d in ds - real - dyadic if obstruction(A, B, d, 821)}
    left = ds - real - dyadic - odd
    print('real', sorted(real), 'mod256', sorted(dyadic), 'mod821', sorted(odd), 'left', sorted(left))
    return left


if __name__ == '__main__':
    b, k = 8152, 80
    assert table(4*b, 4*k, [(2, 6), (5, 1)]) == {1, 5}
    assert table(-2*b, b*b-k, [(2, 4), (821, 1), (5059, 1)]) == {1, 821 * 5059}
