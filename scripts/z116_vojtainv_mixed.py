"""Finite checks of the mixed chart and its phase control; no test of Vojta."""

from collections import Counter
from math import gcd

from z108_geom import divisors_of_square, screen


def triples(h, P):
    # All positive sorted solutions, not only ones with a p-free minimum.
    for X in range(P // h + 1, 3 * P // h + 1):
        n, m = P * X, h * X - P
        g = gcd(n, m)
        n //= g
        m //= g
        for d in divisors_of_square(n):
            if d <= n and (n + d) % m == 0:
                Y, Z = (n + d) // m, (n + n * n // d) // m
                if X <= Y:
                    assert h * X * Y * Z == P * (Y * Z + X * Z + X * Y)
                    yield X, Y, Z


def order(n, p):
    a = 0
    while n % p == 0:
        a += 1
        n //= p
    return a, n


def mixed(h, p, j, row):
    (a, X), (b, y), (c, z) = sorted(order(n, p) for n in row)
    if a:
        return 'scaled'
    assert c == j
    r, P = j - b, p**j
    g = gcd(y, z)
    A, B = y // g, z // g
    E, F = X // (A * B), g * A * B // X
    k = h * X - P
    assert X == E * A * B and g == E * F and k * F == A + p**r * B
    assert gcd(p, E * F * A * B * k) == 1
    assert order(h * E * F * B - 1, p)[0] == r
    return r


def hj(hits, p):
    # A D=C+B, E B=1+L D, Z=E A-L.  Test the *two* specializations.
    for r in (0, 1):
        L, C = p**r, p**(1-r)
        for A in range(1, p + 3):
            for B in range(1, p + 3):
                if (C+B) % A or p in (A, B):
                    continue
                D = (C+B) // A
                if D % p == 0 or (1 + L * D) % B:
                    continue
                E = (1 + L * D) // B
                Z = E * A - L
                assert Z > 0 and p == E * A * B - A - L * B
                u, t, v = (A, E, B) if r == 0 else (A, D, Z)
                assert p == t * u * v - u - v
                assert sorted((A,B,D,E,Z)) == sorted((u,v,t,t*u-1,t*v-1))
                if any(c % 4 == 0 for c in (A,B,D,E,Z)):
                    assert pow(t*u-1, (p-1)//2, p) == p-1
                    hits[r] += 1


def mixed_sign(p, j):
    P = p**j
    counts = Counter()
    for r in range(j+1):
        L, C = p**r, p**(j-r)
        for A in range(1, 121):
            if A % p == 0:
                continue
            for B in divisors_of_square(P+A):
                if (P+A) % B or (C+B) % A:
                    continue
                D = (C+B) // A
                E = (P+A+L*B) // (A*B)
                Z = E*A-L
                if D % p == 0:
                    continue
                assert E * B == 1 + L * D and B * Z == P + A
                neg = pow(B if r % 2 else A*B, (p-1)//2, p) == p-1
                assert neg == any(i % 4 == 0 for i in (A,B,D,E,Z))
                counts[neg] += 1
    return counts


def main():
    panels = [(5, 3), (5, 5), (7, 3), (11, 3), (13, 3), (17, 3)]
    for h in (4, 8):
        for p, j in panels:
            counts = Counter(mixed(h, p, j, row) for row in triples(h, p**j))
            print('h,p,j', h, p, j, 'r counts', dict(counts))
    for p in (11, 17, 131, 241):
        assert not list(triples(8, p))
    for p,k in ((131,21), (241,7)):
        for j in (5, 7, 25, 121):
            E, F = (p**j+k)//8, (1+p**3)//k
            assert mixed(8,p,j,(E,p**(j-3)*E*F,p**j*E*F)) == 3
        print('8 wrong r=3', p, 'ok')
    for p in (17, 73, 89, 97, 113, 193, 241, 409):
        hits = Counter()
        hj(hits, p)
        print('HJ box', p, dict(hits))
    for p in (17, 41, 73, 89):
        print('mixed sign j=3 A<=120', p, dict(mixed_sign(p, 3)))
    for p in screen('star_prime_zeros.txt')+[3361]:
        # Only the first unrestricted hit per prime here; no star test.
        row = next(triples(4,p))
        assert mixed(4,p,1,row) in (0,1)
    print('star and 3361 first-hit mixed checks ok')


if __name__ == '__main__':
    main()
