"""Finite arithmetic for notes/z126/TRACE.md. No prime search in the examples."""

from math import gcd, isqrt


def prime(p):
    return p > 1 and all(p % i for i in range(2, isqrt(p) + 1))


def factors(m):
    assert m > 0
    d = 2
    while d*d <= m:
        k = 0
        while m % d == 0:
            k += 1
            m //= d
        if k:
            yield d, k
        d += 1 if d == 2 else 2
    if m > 1:
        yield m, 1


def divisors(m, power=1):
    ds = [1]
    for q, e in factors(m):
        ds += [d*q**i for d in ds for i in range(1, power*e + 1)]
    return ds


def check(p, a, b, c):
    assert min(a, b, c) > 0 and 4*a*b*c == p*(a*b + b*c + c*a)


def reduced(p, k, n, h):
    # OFFAXIS (4) and uniqueness of h on a supplied trace. Both controls
    # have prime k; no enumeration over discriminants or other traces.
    assert prime(k) and prime(p) and p % 840 in (1, 121, 169, 289, 361, 529)
    sol = []
    s = n*h
    for r in range(1, 1 + (p-1)//(k*n), 2):
        v, rem = divmod(p*h + r*r, 4*k)
        D = (s*r)**2 - 4*v
        if rem or gcd(h, r) != 1 or D < 0 or isqrt(D)**2 != D:
            continue
        x = (s*r - isqrt(D))//2
        y = s*r - x
        assert 0 < x <= y and 4*k*x*y == p*h + r*r
        if r <= 2*k*s*x:
            sol.append((x, y, r))
    return sol


def shift(k, n, h, x, y, r, i):
    s = n*h
    for _ in range(abs(i)):
        if i > 0:
            x, r = y, 4*k*s*y-r
            y = s*r-x
        else:
            y, r = x, 4*k*s*x-r
            x = s*r-y
    return x, y, r


def all_es(p):
    # Sorted solutions: first X in (p/4,3p/4]; divisor <= pX gives Y <= Z.
    assert prime(p) and p % 4 == 1
    for X in range(1+p//4, 1+3*p//4):
        E = 4*X-p
        B = p*X
        for d in divisors(X, 2):
            for T in (d, p*d):  # X < p, so p^2 cannot divide T <= B
                if T > B or (B+T) % E:
                    continue
                Y = (B+T)//E
                Z, rem = divmod(B+B*B//T, E)
                assert not rem and Y <= Z
                if X <= Y:
                    check(p, X, Y, Z)
                    yield X, Y, Z


def bank(p, k, n, h, x, y, r):
    assert x+y == n*h*r and 4*k*x*y == p*h+r*r and gcd(h, r) == 1
    F, G = 4*k*n*r*x-p, 4*k*n*r*y-p
    return k*n*r*x*y, h*F*G


def inverse_gcd(p, W, H):
    assert H % 3 == 0
    L = (3*p+1)//4
    q = gcd(W, L)
    assert q % 3 == 2
    C, D = (1+q)//3, L//q
    check(p, C*D, C*D*q, p*L)
    return q


def corners():
    p, k, n, h = 753001, 11, 1, 1191
    for x, y, r in [(10, 2044937, 1717), (13, 1570916, 1319)]:
        W, H = bank(p, k, n, h, x, y, r)
        assert inverse_gcd(p, W, H) == 11
    print('753001: both banks expose 11')


def lone():
    p, k, n, h = 58921, 617, 2, 127
    base = (4, 758, 3)
    assert reduced(p, k, n, h) == [base]
    W0, H0 = bank(p, k, n, h, *base)
    assert {q for q, _ in factors(W0*H0)} == {2, 3, 127, 311, 379, 617, 11165543}
    near = 1
    for i in range(-3, 4):
        x, y, r = shift(k, n, h, *base, i)
        W, H = bank(p, k, n, h, x, y, r)
        if abs(i) <= 1:
            near *= W*H
        if abs(i) == 3:
            assert inverse_gcd(p, W, H) == (59 if i < 0 else 107)
        else:
            assert H % 3 or gcd(W, (3*p+1)//4) == 1
    # A direct cross, using opposite ends at the SAME position.
    x, y, r = shift(k, n, h, *base, -30)
    assert (x % 737, y % 737) == (407, 402) and x % 11 == y % 67 == 0
    e = (-p) % (4*11*67)
    assert e == 39 and 11+67 == 2*e and p+e == 4*20*11*67
    check(p, 20*11*67, p*40*11, p*40*67)
    # Test the barrier only after constructing the two transfers.
    all_count = 0
    touched = set()
    for X, Y, Z in all_es(p):
        all_count += 1
        for q, _ in factors(gcd(near, X*Y*Z)):
            assert pow(q, (p-1)//2, p) == 1
        touched.update(q for q, _ in factors(gcd(W0*H0, X*Y*Z)))
    assert touched == {2, 3}
    print(f'58921: {all_count} sorted ES triples; base intersection {sorted(touched)}; no near nonresidue')


def product():
    p, k, n, h, x, y, r = 261601, 89, 2, 151, 146, 760, 3
    assert reduced(p, k, n, h) == [(x, y, r)]
    t = 4*k*n*r
    F, G = t*x-p, t*y-p
    for z, f in ((x, F), (y, G)):
        X = k*n*r*z
        ds = {d % f for d in divisors(X)}
        assert all((-d) % f not in ds and (-p*d) % f not in ds for d in ds)
    assert F*G == p*p+4*k*n*n*r**4
    # Start with the factors of the two failed slots, not a successful ES label.
    switches = set()
    for a in divisors(F):
        for b in divisors(G):
            if (a-b) % t:
                continue
            X, Y = (p+F//a*b)//t, (p+G//b*a)//t
            d = gcd(r, X)
            if d == 1:
                continue
            assert d == 3 and not Y % d and not (X+Y) % (n*r*d*d)
            v, w = sorted((X//d, Y//d))
            H = (X+Y)//(n*r*d*d)
            assert 4*k*v*w == p*H+1 and v+w == n*d*d*H
            check(p, k*n*d*d*v, k*n*d*d*w, p*k*v*w)
            switches.add((v, w, H))
    assert switches == {(41, 9517, 531)}
    print(f'261601: reduced singleton and switched (x,y,h) {sorted(switches)}')


if __name__ == '__main__':
    corners()
    lone()
    product()
