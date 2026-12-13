"""Pressure tests of signed Type I donor extraction, fixed p. No lattice inputs."""
from math import gcd, isqrt
from z96_signs import divisors


def comparable(p):
    # Enumerate all positive Type II solutions with marked f,b (both orders).
    count = 0
    assert divisors(p) == [1, p]
    for i in range(1, isqrt((p+1)//3)+1):
        for r in range(1, (p+1)//(3*i*i)+1):
            n = 4*i*r
            for l in range(max(i,p//n+1), (p+i)//(n-1)+1):
                j = n*l-p
                if (i+l) % j or gcd(i, l) != 1:
                    continue
                assert i != l  # equality would force i=l=1 and j<=2
                a = (i+l)//j
                for b, d in ((i,l),(l,i)):
                    count += 1
                    L = 4*a*b*r-1
                    assert L*d == p*a+b
                    for k in divisors(d):
                        if (p-k) % (4*a*b) == 0:
                            yield 1, k, a, b, d, r
                        if (p+k) % (4*a*b) == 0 and k*L < p:
                            yield -1, k, a, b, d, r
    print(p, 'ordered II', count)


def verify(p, a, b, k, j):
    X = a*b
    assert gcd(a,b) == 1 and 0 < k < p and j > 0
    u, r = divmod(p-k, 4*X)
    e, s = divmod(p+j, 4*X)
    t, r1 = divmod(p*a+b, k)
    h, s1 = divmod(p*a+b, j)
    assert r == s == r1 == s1 == 0
    S, P = (X*u, -b*u*t, -p*a*u*t), (X*e, b*e*h, p*a*e*h)
    for x,y,z in (S,P):
        assert 4*x*y*z == p*(x*y + x*z + y*z)
    g = gcd(k,j)
    print('exchange', k//g, j//g, 'signed', S, 'positive', P)


if __name__ == '__main__':
    for p in (174169,422041,317209,16267729):
        print('comparable',sorted(comparable(p)))
    verify(317209,5,1,113289,11)
    verify(317209,5,1,113289,24031)
    verify(16267729,9,1,13,59)
    p, a, b, k, L = 16267729, 17, 1, 21, 5439
    assert (p-k) % (4*a*b) == 0 and (p*a+b) % k == 0
    assert L*50846 == p*a+b and L == 4*a*b*80-1
