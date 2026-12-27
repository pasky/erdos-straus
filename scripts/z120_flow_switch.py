"""FLOW §§14–16: one projected orbit on the four choices of Type I gap ends."""
from math import gcd, isqrt
from z114_eisen_theta import solutions


def same(p, u, r):
    return (u-r) % p == 0 or (4*u*r-u-r) % p == 0


def scan(p):
    tuples = straight = mixed = 0
    for a in range(1, p//2+1):
        for D in range(1, p//(2*a)+1):
            for c in range(p//(4*D*a)+1, p//(2*D*a)+1):
                b, r = divmod(p*a+c, 4*D*a*c-p)
                if r or b <= a or gcd(a, b) > 1:
                    continue
                e, r = divmod(a+b, c)
                assert not r and e*p == 4*D*a*b-1
                tuples += 1
                for k in range(1, D+1):
                    if D % k:
                        continue
                    m = D//k
                    # Since k,m vary over all ordered splits, the second straight
                    # test is already counted with the other orientation.
                    u, v, s, r = k*a, m*b, m*a, k*b
                    if same(p, u, r):
                        assert (u-r) % p
                        L, rem = divmod(m*(a+b)-1, p)
                        assert L > 0 and not rem
                        K = 4*k*c*L-2
                        N = (a+b)**2-4*k*c*L*a*b
                        assert N*m == a+b-c*L and N > 0
                        if K > 2:
                            H = K*a-b
                            assert a > H >= 0
                            if H == 0:
                                assert a == c == 1 and (p+1) % (4*k-1) == 0
                        straight += 1
                    if same(p, u, s) or same(p, v, r):
                        assert not same(p, v, r) and c == 1
                        assert p == 4*k*m*a-k-m and (4*k*m*a*a+1) % (k+m) == 0
                        mixed += 1
    return tuples, straight, mixed


if __name__ == '__main__':
    print('p ordered-II1 primitive-I straight mixed')
    for p in (17, 37, 41, 97, 109, 241, 3361, 7681, 31081):
        assert p % 4 == 1 and all(p % j for j in range(2, isqrt(p)+1))
        print(p, sum(D == 1 for a, b, d, D in solutions(p)), *scan(p))
