"""Finite checks for notes/z120/REGULATOR.md; no CAS or L-value input."""
from math import gcd, isqrt
from pathlib import Path


def words(n, h):
    # Ordered by smaller endpoint. h*j*u*v-u-v=n, v>=u.
    u = 1
    while (h*u-2)*u <= n:
        for j in range(1, (n+2*u)//(h*u*u)+1):
            v, r = divmod(n+u, h*u*j-1)
            if not r:
                assert v >= u
                yield u, v, j
        u += 1


def controls():
    table = Path(__file__).resolve().parents[1] / 'data/z58/screens/star_prime_zeros.txt'
    row = [int(s) for s in table.read_text().splitlines() if s and not s.startswith('#')]
    assert len(set(row)) == 14
    for n in [9, 25, 1969, 4545] + row:
        assert not list(words(n, 4))
    for n in [131, 241]:
        assert not list(words(n, 8))
        assert any(j % 2 for u, v, j in words(n, 4))
    assert list(words(3361, 4)) == [(5, 34, 5)]
    print('F1–F4 word controls OK')


def prime(n):
    assert n > 2 and n % 2
    return all(n % r for r in range(3, isqrt(n)+1, 2))


def check(n, u, v, w, k):
    m, t = 2*n, 2*(u+v-w)
    a, b, d = 2*u, 2*v, 2*w
    assert t == 4 and k % 2 and n % 8 == 1
    assert m == k*a*b*d-a-b
    N = m+t
    assert N == d*(k*a*b-1)
    assert gcd(k, a*b*d) == gcd(d, k*a*b-1) == gcd(a-b, k*b*(d+a)-1) == 1
    assert all(k % (r*r) for r in range(3, isqrt(k)+1, 2))
    B = -16 + 27*k*m*m + 18*k*m*t - k*t*t + k*k*m*t**3
    assert B != 0
    x, y = -k*k*a*b, k*k*b*(k*a*b-1)
    assert y*y + (k*t*x-k*k*m)*y == x*(x+k)**2
    xp, xm = k*k*b*d-k, k*k*a*d-k
    for yp, xs in [(0, xp), (k*k*N, xm)]:
        slope, rem = divmod(y-yp, x+k)
        assert not rem and xs == slope*(slope+k*t)-k-x
    # Normalized duplication has 1/2 <= max norm <= 16 on max norm one.
    U = k*k*m  # K cubed
    assert (100*k)**3 <= U**2 and (100*k*t)**3 <= U
    depth = 5
    h = 4**depth

    def arch(X):
        Z = 1
        for _ in range(depth):
            V = X+k*Z
            T = V*(V*(X-k*Z)**2 + k**3*m*t*V*Z**2 - 2*k**4*m*N*Z**3)
            D = Z*(4*X*V**2 + (k*t*X-k*k*m*Z)**2*Z)
            X, Z = T, D
        # Cube of the max norm after unscaled duplication, weighted by K^2.
        return max(abs(X)**3, U**2 * abs(Z)**3)

    def enclose(A, D, lo, hi, power=6):
        # A/D approximates exp(power*h*value), with a factor <= 16^2.
        assert (lo**(power*h))*D*256 < A*(100**(power*h))
        assert A*256*(100**(power*h)) < D*(hi**(power*h))

    # exp(H(R)-A) vs exp(H(P)-A/2). No floating-point arithmetic.
    low, high = (136, 140) if x < 0 else (148, 151)
    enclose(arch(x)**2, (abs(x+k)**3*U**2)**h, low, high)
    enclose(arch(-k)**2*m**(3*h), (U**4*N**3)**h, 99, 101)
    # exp(B(P,R)): the two local errors add, each in a third-power sample.
    blo, bhi = (99, 101) if x < 0 else (119, 122)
    enclose(arch(xp), arch(xm), blo, bhi, 12)
    print(f'n={n} k={k} (u,v,w)={u,v,w} exp(H(R)-A) in ({low}/100,{high}/100)')


if __name__ == '__main__':
    controls()
    p = 7659352681
    assert p % 840 == 1 and prime(p)
    check(p, 419, 420, 837, 13)
    root = 101
    u = (root**2-1)//2
    v = -u-root**2
    w = -root**2-2
    L = 4*u*v*w
    check((root+L//2)**2, u, v, w, root+L//4)
