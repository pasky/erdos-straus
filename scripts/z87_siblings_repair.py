"""Symbolic paths for the original CRT and the second-packet variant, SIBLINGS §§6–8."""
from math import gcd
from z87_siblings import q, s, h, Y, R, A, G, L, C, forms, leg, prime, progression

Z = tuple(a*g for a, g in zip(A, G))
D = (14, 3, 18, 1)
F = (1151, 1129, 1787, 8243)


def negative(x, M):
    assert M % x == 0
    # The only possible multiple negative prime in M is q, at most squared.
    return sum(x % l == 0 and x % (l*l) != 0 for l in (q, L, *G, *F)) % 2 == 1


def route(p, M, path, face_divisor, debt, dual=False):
    y = q
    record = loans = 0
    products = set()
    for a, d in path:
        assert a*y not in products
        products.add(a*y)
        assert M % (a*y) == 0 and (p+y) % a == 0 and negative(a*y, M)
        f = -((p+y)//a) % y or y
        assert f > 1 and f % d == 0 and (not negative(d, M) or (negative(y, M) and d == f))
        loans = 0 if a*y > record else loans+1
        record = max(record, a*y)
        print(y, a, f, d, 'debt', loans)
        assert loans <= debt
        y = a*d
    if dual:
        x = (p*y+1)//4
        assert y % 4 == 3 and gcd(M//4, x)**2 % face_divisor == 0
        assert (4*face_divisor+1) % y == 0 and (face_divisor+x) % y == 0
        print('dual', y, face_divisor)
        return
    fixed = face_divisor or 1
    assert y % 4 == 3 and M % (4*y*fixed) == 0
    x = (p+y)//4
    assert gcd(face_divisor or p, y) == 1
    assert x % fixed == 0 and (p*x+(face_divisor or p)) % y == 0
    print('face', y, face_divisor or 'p')


def extended(Q):
    p = q*Q-R
    return forms(Q)+tuple(p+z for z in Z)


def variant():
    # Preserve the shape and the exact removed factors C, but change the CRT residues.
    loc = {2: (16, 7), 3: (27, 2), 5: (25, 7), h: (h*h, 46),
           s: (s*s, 436), q: (q*q, 1), L: (L, 954), 7: (49, 1)}
    den = C+tuple(Y*d for d in D)
    for r in list(filter(prime, range(3, q))) + list(G)+list(F):
        if r in loc:
            continue
        if r in G:
            j = G.index(r)
            x = (R-h*D[j]*F[j])*pow(q, -1, r) % r
        else:
            x = next(i for i in range(1, r) if leg(q*i-R, r) == (1 if r < q else -1)
                     and all(v % r for v in extended(i)))
        loc[r] = (r, x)
    Q, M = 0, 1
    for r, (m, x) in sorted(loc.items()):
        assert m % r == 0 and gcd(M, m) == 1
        Q += M*((x-Q)*pow(M, -1, m) % m)
        M *= m
        while m % r == 0:
            m //= r
        assert m == 1
    p = q*Q-R
    assert p % 24 == 1 and p % L == L-4 and all(map(prime, F))
    assert all(leg(p, r) == (1 if r < q else -1) for r in loc if r != 2)
    for i, (n, d) in enumerate(zip(extended(Q), den)):
        assert n % d == 0 and gcd(n//d, M) == 1 and all(M % (d*r) == 0 for r in loc), i
    assert tuple(-p*pow(a, -1, Y) % Y for a in A) == G
    for c, g, z, d, f in zip(A, G, Z, D, F):
        B = d*h
        assert -p*pow(B, -1, z) % z == f
        rows = []
        for b in range(1, B+1):
            if B % b:
                continue
            # Positive pivots b and b times the unbounded prime. The latter
            # have complement qB/b and constant defect.
            assert -(q*B//b) % z != 1
            if b*z > max(q*R, Y*c):
                assert -p*pow(b, -1, z) % z == f*(B//b)
                rows.append(b)
        print('variant', z, B, f, 'bounded active', rows)
    print('variant modulus bits', M.bit_length())
    # The second packet still reaches 4, then a word of rank 281.
    y = 219*1129
    assert M % (2*y) == 0 and -((p+y)//2) % y == 182284
    assert p % L == L-4 and L % 4 == 3 and leg(p, L) == -1
    assert (L+1)//4 == 281 and (p+4) % L == 0
    return p, M


if __name__ == '__main__':
    Q, M, _, _ = progression()
    prefix = [(1, R), (q, h), (1, G[0])]
    route(q*Q-R, M, prefix+[(511, 10058), (31177, 11), (2, 231544),
                            (658801187, 157), (2135, 1)], 3351, 1)
    route(q*Q-R, M, prefix+[(1, 26610), (8760737, 19), (27641, 28489),
                            (1123, 5)], None, 2)
    p, N = variant()
    route(p, N//(L*61*F[2]*F[3]), prefix+[(73, 16114), (437, 798541), (3528966, 4),
                                (13, 2651)], 485506128, 1, dual=True)
    route(p, N//(L*F[0]*F[1]*F[2]), [(1, R), (q, h), (1018, 53617), (1, 601739),
                                       (509, 16), (74187, 17), (61, 35)], 3351, 1)
