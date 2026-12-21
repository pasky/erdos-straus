"""Finite instances of VOJTAINV §15: integer checks, no large factorization."""

from fractions import Fraction
from math import gcd, log

from sympy import isprime


def crt(pairs):
    a, n = 0, 1
    for b, m in pairs:
        a += n * ((b - a) * pow(n, -1, m) % m)
        n *= m
    return a, n


def div(x, y):
    a, r = divmod(x, y)
    assert r == 0
    return a


def row(p, h, r, n, j):
    """Use v_p(t)=n, v_2(t)=j and t=0 mod 105; s in {3,9}."""
    assert (p % 8 == 1 if h == 1 else h == 8 and p in (131, 241))
    s = 2*r+1
    assert s in (3, 9)
    d0 = next(x for x in range(2, p - 1) if pow(x, (p-1)//2, p) == p-1)
    E = 2521 if s == 3 else 7561  # 1 mod 840 or a multiple thereof
    assert isprime(E) and E % 840 == 1 and E != p
    bp = (E-d0**2) % p
    d2 = 3 if h == 1 else -1
    b2 = E*(1+2**j)-d2**2
    mod2 = 2**(j+1)
    u0, step = crt([(-1, 105), (E**(s-1)*pow(d0, -1, p), p),
                    (-h*p*(E-1)**s-E**(s-1), E**2),
                    ((h*p*b2**s+E**(s-1))*pow(d2, -1, mod2), mod2)])
    u = next(z for z in range(u0, u0 + 500*step, step) if z > p and isprime(z))
    assert u < 2**64 and gcd(s, u-1) == 1
    bu = pow(-E**(s-1)*pow(h*p, -1, u), pow(s, -1, u-1), u)
    # Lift the root of u² t, then deliberately miss the last digit.
    power = 1
    while power < n+1:
        power = min(2*power, n+1)
        modulus = p**power
        v = h*p*bp**s+E**(s-1)
        value = v*v+(bp-E)*u*u
        slope = 2*v*h*p*s*bp**(s-1)+u*u
        bp = (bp - value * pow(slope, -1, modulus)) % modulus
    b, step = crt([(0, 105), (b2, mod2), (E-1, E**2), (bu, u),
                   (bp+p**n, p**(n+1))])
    b += step
    d = div(h*p*b**s+E**(s-1), u)
    Q = div(d*d+b, E)
    t = Q-1
    assert t % 105 == 0 and div(t, p**n) % p and div(t, 2**j) % 2
    L, C = Q**r, p*Q**s
    P = L*C
    B = div(1+d*L, h*E)
    A = div(C+B, d)
    k = A+L*B
    J = h*E*A-L
    assert gcd(A, B) == gcd(A*B*E*k, P) == gcd(d, p) == 1
    assert h*E*A*B == P+k and h*E*B == 1+L*d
    assert B*J == P+A and d*J == 1+h*E*C
    if h == 1:
        assert (A % 8, B % 8, d % 8, J % 8) == (7, 4, 3, 6)
        assert pow(A*B, (p-1)//2, p) == p-1
    z = [Fraction(E*A*B, L*Q**s), Fraction(p*E*A, L), Fraction(p*E*B)]
    assert [v.denominator for v in z] == [L*Q**s, L, 1]
    assert sum(1/v for v in z) == Fraction(h, p)
    diff = Fraction(A, L*B) - p*h
    assert diff == p*h*(Fraction(E*Q*L, d*(1+d*L))-1) + Fraction(1, d*L)
    rate = (log(diff.denominator) - log(diff.numerator))/log(Q)
    print(f'{h=} {p=} {s=} {n=} {j=} {u=} bits(Q)={Q.bit_length()} {rate=:.6f}')


if __name__ == '__main__':
    for prime, num in ((17, 1), (3361, 1), (131, 8), (241, 8)):
        for depth, np, n2 in ((1, 24, 3), (4, 120, 7)):
            row(prime, num, depth, np, n2)
