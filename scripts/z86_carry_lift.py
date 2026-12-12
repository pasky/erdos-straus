"""Reciprocal anchors for CARRY R2. All searches are local finite checks."""
from math import gcd, isqrt
from pathlib import Path
from z86_carry import divs, prime


CELL = {z for z in range(35) if z % 5 in (1, 4) and z % 7 in (1, 2, 4)}


def decode(p, a, b):
    assert (a % 4, b % 4, p % 4) == (3, 3, 1)
    x, D = (p+a)//4, (a*b-1)//4
    assert x*x % D == 0
    E = x*x//D
    y, z = b*E-x, p*(b*x-D)
    assert min(x, y, z) > 0 and 4*x*y*z == p*(y*z+x*z+x*y)
    return x, y, z


def row(p, M):
    a, b = -p % (4*M), pow(-p, -1, 4*M)
    C = (a*b-1)//(4*M)
    R = (p+a)//(4*M)
    assert (p*b+1)//(4*M) == b*R-C
    return a, b, C, R


def lifts(p, cap):
    # Don't read p mod 5 or 7, even in the M loop or its stopping test.
    seen, one, squarefree = {}, set(), set()
    for M in range(1, cap+1):
        if gcd(M, 35) > 1 or gcd(p, M) > 1:
            continue
        a, b = -p % (4*M), pow(-p, -1, 4*M)
        for d in divs(M):
            for e in (5, 7, 25, 35, 49, 175, 245, 1225):
                n = 4*M*d*e+1
                for rev, i in enumerate((a, b)):
                    for u in range(i, isqrt(n)+1, 4*M):
                        if n % u:
                            continue
                        A, B = (n//u, u) if rev else (u, n//u)
                        L = gcd(35, e)
                        T = {z for z in CELL if not (z+A) % L}
                        if L != 35:
                            one.update(T)
                        if e == L:
                            squarefree.update(T)
                        for z in T:
                            seen.setdefault(z, (M, A, B, d, e))
        if set(seen) == CELL:
            break
    # Verify each covered cell by decoding a representative on the corresponding CRT row.
    for z, (M, a, b, d, e) in seen.items():
        assert (p+a) % (4*M) == 0 and a*b == 4*M*d*e+1
        n = p+4*M*((z-p)*pow(4*M, -1, 35) % 35)
        assert n % 35 == z
        decode(n, a, b)
        if z == p % 35:
            decode(p, a, b)
    return seen, one, squarefree


def panel(name):
    return [int(s.split()[0]) for s in Path('data/z58/screens', name+'.txt').read_text().splitlines()
            if s and s[0].isdigit()]


def main():
    for p, q in ((9601, 13), (2031121, 17), (3361, 11), (471241, 19), (26041, 13), (1672609, 37)):
        assert prime(p) and next(i for i in range(2, p) if pow(i, (p-1)//2, p) == p-1) == q
        paid = None
        for M in range(q, p, q):
            a, b, C, R = row(p, M)
            if not (M*R*R % C):
                paid = M, a, b, C, R, decode(p, a, b)
                break
        print('least', p, q, row(p, q), paid)
    for p, q, a, b in ((26041, 13, 11, 10263), (1672609, 37, 194942579, 2351)):
        M = gcd((p+a)//4, (p*b+1)//4)
        assert M % q == 0 and not (a*b-1) % (4*M) and not M % ((a*b-1)//(4*M))
        print('lift', p, M, (a*b-1)//(4*M), a, b, decode(p, a, b))
    p, M = 471241, 19
    seq = []
    while M not in seq:
        seq.append(M)
        a, b, C, R = row(p, M)
        assert M*R*R % C and len(seq) < 20
        M = C
    print('trap', seq, M)
    for p in (266401, 331921, 471241, 2031121, 322030801, 3153419441929, 3189177846574333650961):
        seen, one, sq = lifts(p, 4000)
        print('blind', p, CELL-one, CELL-sq, {z: seen[z] for z in sorted(seen)})
    for name in ('star_prime_zeros', 'gstar_zeros', 'r8_zeros_1e10', 'composite_zeros_le8e6'):
        inputs = panel(name)
        results = [lifts(p, 256)[0] for p in inputs]
        print(name, len(inputs), sum(set(z) == CELL for z in results),
              sum(p % 35 in z for p, z in zip(inputs, results)))
    for p in (105, 4545, 17401609, 193, 2521, 66529, 1590284203561, 6955940568721):
        print('extra', p, sorted(lifts(p, 256)[0]))
    for p in (9, 25, 49, 121, 169, 289, 361, 529, 841):
        assert not lifts(p, 256)[0]


if __name__ == '__main__':
    main()
