"""One exact control of the moving decoder (not the asymptotic H conditions)."""
from fractions import Fraction

from z108_norm import divisors, prime


def main():
    ell, F, e = 19, 6650253221, 47
    t, y = 30999028344952, -31003480356455
    C = 20 * ell**2
    H = e**2 * C + e * F
    V = Fraction(y*y + H - t*t, 2*e*t)
    p = (V**2 + C) / F
    a, z = (e*V+t+y) / (2*e*ell), (e*V+t-y) / (2*F)
    A = (a+z) / e
    assert all(n.denominator == 1 for n in (p, V, a, z, A))
    p, V, a, z, A = map(int, (p, V, a, z, A))
    assert prime(F) and prime(e) and prime(p) and prime(a) and prime(A)
    assert p % 840 in (1, 121, 169, 289, 361, 529)
    assert next(j for j in range(2, p) if pow(j, (p-1)//2, p) == p-1) == ell
    assert 4*ell*a*z == p*e+1
    X = ell*a*A
    s, other = 4*X-p, 4*ell*A*z-p
    den = (X, ell*A*z, p*ell*a*z)
    assert 0 < s < p and 4*ell*A*A < p
    assert sum(Fraction(1, x) for x in den) == Fraction(4, p)
    assert [r for r in divisors(X*X) if (4*r+1) % s == 0] == [ell*a*a]
    assert not any((X+r) % s == 0 for r in divisors(X*X))
    assert not any((p+4*r) % s == 0 for r in divisors(((s+1)//4)**2))
    print('p,V,a,z,A,s,other:', p, V, a, z, A, s, other)
    print('denominators:', *den)
    for j in (a, A):
        n = 4*ell*j*j
        m = 4*ell*j
        n_hits = sorted(d for d in divisors(p*p+n) if (d+p) % m == 0)
        assert not any((d+1) % m == 0 for d in divisors(p+n))
        assert not any((d+1) % m == 0 for d in divisors(p*n+1))
        if j == A:
            assert n_hits == sorted([s, other])
        print('j,N hits:', j, n_hits)


if __name__ == '__main__':
    main()
