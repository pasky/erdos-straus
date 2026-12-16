"""Exact replay of the finite reflections in notes/z112/HINGE2.md."""

from fractions import Fraction
from math import gcd, isqrt


def prime(p):
    return p >= 2 and all(p % d for d in range(2, isqrt(p) + 1))


def check(p, h, M, F, e, u, s, b, bp):
    assert prime(p) and p % 8 == 1 and M >= 2 and M % 2 == 0
    H = e * u * F**2
    d, rem = divmod(H - 1, s)
    assert not rem and u * d * bp**2 - e * s * b**2 == p
    a, ap = F * u * bp + s * b, d * bp + F * e * b
    A, B = a * ap, b * bp
    k = e * a * b + u * ap * bp
    assert A > B and gcd(A, B) == gcd(p, A * B * k * (A+B)) == 1
    assert k > p and F*k == A + B
    n = h * A * B
    assert (pow(p, M+1, n) + k) % n == (k * pow(p, M-1, n) + 1) % n == 0
    assert (p+k) % n and (p*k+1) % n
    assert pow(p, M, a*b) == (-1) % (a*b)
    assert pow(H-1, (p-1)//2, p) == p-1
    print('p,k,a,ap,b,bp,D:', p, k, a, ap, b, bp, H-1)
    return k, n


def replay():
    # One step out from (x,1); the whole support is tested by modular powers.
    p, e, u, F, x = 381975699289, 311, 99, 3, 118
    M = 139715914766827651363887161532896100
    H = e*u*F**2
    d = H-1
    bp, b = (2*H-1)*x + 2*F*e, 2*F*u*d*x + 2*H-1
    assert b > 1 and b*b % d == 1
    k, n = check(p, 4, M, F, e, u, 1, b, bp)
    assert p % 840 == 289 and M % 8 == 4
    assert (pow(p, M+1, 2*n) + k) % (2*n) or (k * pow(p, M-1, 2*n) + 1) % (2*n)
    g, T = u*x*x, u*F**2
    assert p == d*g-e and g % 8 == 4
    den = (d*g//4, p*T*g//4, p*T*d*g//4)
    assert sum(Fraction(1, z) for z in den) == Fraction(4, p)
    print('4/p denominators:', *den)
    # Small h=4 example and numerator-eight control.
    check(193, 4, 14, 2, 13, 2, 1, 1, 1)
    check(241, 8, 66, 2, 31, 4, 5, 1, 1)
    assert all(496 % r or (241+r) % 495 for r in range(1, 497))
    # Direct failures: order denominators X <= Y <= Z and solve for Z.
    for p in (131, 241):
        for X in range(p//8 + 1, 3*p//8 + 1):
            v = 8*X - p
            for Y in range(max(X, p*X//v + 1), 2*p*X//v + 1):
                assert p*X*Y % (v*Y - p*X)
    print('controls OK')


def small_classes():
    # Section 6: q = a,b,c/2,d and L = 1 at each tested precision.
    for r, residues in [(8, (1,)), (3, (1,)), (5, (1, 4)), (7, range(1, 6))]:
        for p in residues:
            x = n = t = 0
            if r == 8:
                n, t = 5, 2
            if r == 5 and p == 4:
                x, n, t = 1, 4, 4
            if r == 7 and p == 4:
                n = 1
            b = (t*x - 1) * pow(p, -1, r) % r
            c = (n*(x+1) + 1) * pow(p, -1, r) % r
            a, d = (c+x+1) % r, (b+x) % r
            if r == 8:
                assert (a, b, c, d) == (7, 7, 6, 7)
            else:
                assert all(q not in (0, 1) for q in (a, b, c*pow(2, -1, r) % r, d))
    print('small classes OK')


def projection():
    p, k, M = 154462197709681, 19, (1 << 473)*3325705343880285
    assert prime(p) and p % 840 == 1 and (M & -M) > p**10
    R, T = 83*103, 83*11
    A, C = R**3*T, R*T**3
    assert A == 570448876045037 and C == 6506203600853
    assert gcd(p, k*A*C*(A+1)*(C+1)) == 1
    assert (A+1) % k == (C+1) % k == 0
    assert (1+k*pow(p, M+1, 4*A)) % (4*A) == 0
    assert (pow(p, M-1, 4*C)+k) % (4*C) == 0
    assert (gcd(A, C)+1) % k == 9
    assert all(n % (4*a) for a in (A, C) for n in (p+k, 1+p*k))
    assert pow(p, M, 4*R*T) == 1
    assert (R+1) % k == (T-1) % k == (1+p*k) % (4*R) == 0
    assert (1+p*k) % (8*R)
    f, v = (R+1)//k, (1+p*k)//(4*R)
    assert sum(Fraction(1, n) for n in (p*v*R, v*f, v*f*R)) == Fraction(4, p)
    print('cubic projection OK:', A, C, R, T)


def asymmetric():
    p, q, r, k = 2021030873401, 47, 97, 4567
    assert prime(p) and p % 840 == 1 and prime(k)
    C, D = q*r, 8
    A, B = C**3 * q**88, 2
    assert (p*k+1) % 64 == 32 and (p*k-1) % r**3 == 0
    assert (p*k+1) % q == 0 and (p*k+1) % q**2 != 0
    assert pow(p, 46, q**2) != 1 and (2*pow(q, 11, k)+1) % k == 0
    assert gcd(p, k*A*B*C*D*(A+B)*(C+D)) == 1
    assert (A+B) % k == 0 and C+D == k
    # Lift odd y one digit at a time; the step includes 8, not 16.
    L, y, step = 8*23*3*r**2, 1, 2
    for n in range(2, 92):
        modulus = q**n
        candidates = (y+i*step for i in range(q))
        y = next(z for z in candidates if (k*pow(p, L*z+1, modulus)+1) % modulus == 0)
        step *= q
    M = L*y
    assert M & -M == 8
    assert pow(p, M, r**3) == r**3-1 and pow(p, M, q) == 1
    assert (1+k*pow(p, M+1, 4*A*B)) % (4*A*B) == 0
    assert (pow(p, M-1, 8*C*D)+k) % (8*C*D) == 4*C*D
    for n in (p+k, 1+p*k):
        assert all(n % (4*a) for a in (A*B, C*D, 2*q**11))
    t, rem = divmod(p+288, q)
    assert rem == 0 and t > 6
    b = t-6
    assert sum(Fraction(1, n) for n in (12*b, 12*p, 2*p*b)) == Fraction(4, p)
    print('asymmetric projection OK: M =', M)


def single_defect_8():
    p, k, L = 241, 47, 11716
    A, B, C, D = 59**171, 809**3*3, 59, 809*3**3
    assert prime(k) and all(prime(r) for r in (3, 59, 809))
    assert gcd(A, B) == gcd(C, D) == gcd(p, k*A*B*C*D*(A+B)*(C+D)) == 1
    assert (A+B) % k == (C+D) % k == 0
    assert (59**64 + 809) % k == (3*59**21 - 1) % k == 0
    # Lift y odd. At each step p^(L*step) = 1 + slope*q^(n-1) mod q^n.
    y, step = 1, 2
    for q, e, first in [(809, 3, True), (3, 3, False), (59, 171, True)]:
        for n in range(2, e+1):
            place = q**(n-1)
            W = pow(p, L*y, q*place)
            error = (1+p*k*W if first else p*k+W) % (q*place)
            assert error % place == 0
            slope, rem = divmod(pow(p, L*step, q*place) - 1, place)
            assert rem == 0
            coeff = slope * (p*k*W if first else W)
            y += (-(error//place) * pow(coeff, -1, q) % q) * step
            step *= q
    M = L*y
    assert M % 8 == 4
    assert (1+k*pow(p, M+1, 8*A*B)) % (8*A*B) == 0
    assert (pow(p, M-1, 8*C*D)+k) % (8*C*D) == 0
    print('fixed cubic one-defect control OK: 8/241')


if __name__ == '__main__':
    replay()
    small_classes()
    projection()
    asymmetric()
    single_defect_8()
