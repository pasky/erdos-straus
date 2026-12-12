"""Local and transition certificate for the H-trap, notes/z87/SIBLINGS.md."""
from fractions import Fraction
from math import gcd, isqrt


def prime(n):
    return n >= 2 and all(n % i for i in range(2, isqrt(n)+1))


def leg(x, r):
    v = pow(x, (r-1)//2, r)
    return -1 if v == r-1 else v


q, s, h, L = 1117, 509, 73, 1123
R, Y = 2*s, q*h
C = (1, 1, 2, R, 2, 3, 30, 24, 24, 24)
A = (1, 2, s, R)
G = (31177, 56359, 25693, 53617)


def forms(Q):
    p = q*Q-R
    return (p, Q, p+q, p+Y, p+1, p+2, p+s, Q+1, p+Q, p*Q+1)


def progression():
    assert all(map(prime, (q, s, h, L, 2*R-q, *G)))
    assert len(set(G)) == 4 and min(G) > L > q and L % 4 == 3
    D = R*R-4*q
    assert isqrt(D)**2 < D
    # CRT: prescribe Q modulo prime powers; moduli at 2,3,5,s include
    # one digit beyond the valuations removed from the polynomials.
    loc = {2: (16, 7), 3: (9, 2), 5: (25, 7), h: (h, 46),
           s: (s*s, 436), q: (q, 1), L: (L, 954)}
    for r in list(filter(prime, range(7, q))) + list(G):
        if r not in loc:
            sign = 1 if r < q else -1
            x = next(i for i in range(1, r) if all(z % r for z in forms(i))
                     and leg(q*i-R, r) == sign)
            loc[r] = (r, x)
    Q0, M = 0, 1
    for r, (m, x) in sorted(loc.items()):
        assert m % r == 0 and gcd(M, m) == 1
        Q0 += M*((x-Q0)*pow(M, -1, m) % m)
        M *= m
        while m % r == 0:
            m //= r
        assert m == 1
    p = q*Q0-R
    assert p % 24 == 1 and p % L == L-4 and Q0 % 4 == 3
    assert all(leg(p, r) == (1 if r < q else -1)
               for r in loc if r not in (2, L))
    for v, c in zip(forms(Q0), C):
        assert M % c == v % c == 0 and gcd(v//c, M) == 1
        assert all(M % (c*r) == 0 for r in loc)
    assert [-(p+q)//a % q for a in (1, 2)] == [R, s]
    assert -Q0 % R == h and -q % R == 2*R-q
    assert tuple(-(p+Y)//a % Y for a in A) == G
    assert all((p+Y) % a == 0 for a in A)
    return Q0, M, len(loc), D


def check():
    Q0, M, size, D = progression()
    print('CRT primes', size, 'modulus bits', M.bit_length(), 'discriminant', D)
    print('defects at', Y, list(zip(A, G)))
    # Fixed residues modulo the growing Q. Units are evaluated at Q=0.
    bound = 0
    for base, targets in ((-R, (-R, 1)), (1, (1,))):
        for x in targets:
            B = Fraction(base*x, 4)
            for i in range(3 if base != 1 else 1):
                for j in range(3):
                    for d in (1, 2, 3, 4, 6, 9, 12, 18, 36):
                        diff = B + d*base**i*Fraction(x, 24)**j
                        assert diff
                        bound = max(bound, abs(diff.numerator))
    print('all face residue differences nonzero; max abs numerator', bound)


if __name__ == '__main__':
    check()
