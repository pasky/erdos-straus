"""FLOW: small controls for deleting whole projected slits, no flow computation."""
from math import isqrt
from pathlib import Path

from z114_eisen_theta import solutions, splits, winding


def forbidden(p):
    # Encode a projected B exit by the slope of the bottom row before that B.
    rows = [(2*j, 1) for j in range(2, isqrt(p)+1)] + [(2, -3)]
    # Reverse the edge across B, then reflect both exponents.
    rows.extend([(-c, d-2*c) for c, d in rows])
    return {c*pow(d, -1, p) % p if d % p else p for c, d in rows}


def hits(p, exps, disabled):
    c, d = 0, 1
    for i, n in enumerate(exps):
        if i % 2 == 0:
            c = (c+2*n*d) % p
        else:
            for _ in range(n):
                slope = c*pow(d, -1, p) % p if d else p
                if slope in disabled:
                    return True
                d = (d-2*c) % p
    return False


def count(p):
    disabled = forbidden(p)
    total = missed = 0
    for a, b, d, D in solutions(p):
        for m, k in splits(D):
            total += 1
            x = [k*b, d*m, k*a]
            y = [m*a, d*k, m*b]
            # Detect first and last B hits by endpoint labels without a long loop.
            if not any(hits(p, [u, min(v, 2)], disabled)
                       for z in (x, y) for u, v, _ in (z, z[::-1])):
                missed += 1
    return total, missed


def length(q, a):
    n = 0
    while a and n <= 10:
        t = -(-q//a)
        if t % 2:
            return 0
        q, a = a, t*a-q
        n += 1
    return n if q == 1 and not a else 0


def example(p):
    disabled = forbidden(p)
    for q in range(3, 3000, 2):
        if q % p == 0:
            continue
        for a in range(2, q, 2):
            i = length(q, a)
            b = -p*a % (2*q)
            if not i or not 0 < b < q or i + length(q, b) != 12:
                continue
            k = pow(b, -1, q)
            sign = 1 if q % 4 == 1 else -1
            X = tuple(sign*j for j in ((1+p*a*k)//q, a, p*k, q))
            n, f, g = winding(X, p)
            xx, yy = [e for _, e in f], [-e for _, e in g]
            assert n == 3 and min(xx + yy) > 0 and f[0][0] == 'a' and g[0][0] == 'b'
            if not hits(p, xx, disabled) and not hits(p, yy, disabled):
                print('avoiding', p, X, xx, yy)
                return
    print('no example up to q < 3000 at', p)


def progression():
    p = 420001
    assert all(p % j for j in range(2, isqrt(p)+1))
    assert p % 840 == 1 and p % 11 == 10 and p % 13 == 10 and (16*p+9) % 31 == 0
    for n, digits in ((2, [1, 1, 1, 2, (5*p+2)//13]),
                      (3, [1, 1, 2, 1, 1, 1, (11*p+12)//31])):
        a, b, c, d = 1, 0, 0, 1
        for i, t in enumerate(digits):
            if i % 2:
                b, d = b-2*t*a, d-2*t*c
            else:
                a, c = a+2*t*b, c+2*t*d
        assert c == p*b
        degree, f, g = winding((a, b, c, d), p)
        assert degree == n and [e for _, e in f] == digits and [-e for _, e in g] == digits[::-1]
        for z in (digits, digits[::-1]):
            assert not hits(p, z, forbidden(p))
        print('progression', p, degree, digits)


if __name__ == '__main__':
    panel = Path('data/z58/screens/star_prime_zeros.txt').read_text().splitlines()
    print('p ordered-pairs no-hit-in-first-or-last-two')
    for p in (17, 73, 193, 241, 2521, 3361, *(int(x) for x in panel if x.isdigit())):
        total, missed = count(p)
        print(p, total, missed)
        if p % 12 == 1:
            assert total and not missed
    for p in (241, 409, 3361):
        example(p)
    progression()
