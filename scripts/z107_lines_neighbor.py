"""Forward tests of the two §8 selectors. No solution/exit list as input."""
from fractions import Fraction
from math import gcd, isqrt


def seed(p):
    for k in range(3, p, 4):
        for n in range(1, k//2+1):
            if (p+4*n*n) % k == 0:
                return k, n
    raise ValueError('no seed')


def trial(p):
    k, n = seed(p)
    A = (p+4*n*n)//k
    h = (A+1)//4
    t = (h+n-1)//n
    D = 4*(n*t-h)+1
    print('seed', p, k, n, A, 'ceiling', t, D)
    if t % D == 0:
        K = k*D
        F = t//D
        v = F*K-n
        assert (p+K)//4 == n*v and (4*n*F-1)*D == A
        xyz = n*v, p*n*F, p*v*F
        assert sum(Fraction(1, w) for w in xyz) == Fraction(4, p)
        print('  paid', K, F, n, v, xyz)
    for d in range(2, isqrt(A)+1):
        if A%d or gcd(d, A//d) != 1:
            continue
        j = A//d
        z = (n-2*n*j*pow(j, -1, d)) % A
        if 2*z > A:
            z -= A
        assert (z+n)%d == (z-n)%j == 0 and (p+4*z*z)%A == 0
        K = (p+4*z*z)//A
        u = min(z%K, K-z%K)
        assert u > 0 and (p+4*u*u)%K == 0
        B = (p+4*u*u)//K
        print('  flip', d, z, K, u, B, 'payment remainder', (B+1)%(4*u))
        break


if __name__ == '__main__':
    for p in (2521, 66529, 200041):
        trial(p)
