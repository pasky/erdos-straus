"""Finite arithmetic checks for notes/z108/ENERGY.md. No energy or DOR simulation."""

from math import comb, factorial, gcd, isqrt


def mod_pell(c, r, modulus):
    x, y = 1, 0
    for _ in range(r):
        x, y = (c*x + (c*c-1)*y) % modulus, (x + c*y) % modulus
    return x, y


def test_power():
    checks = 0
    for m in (9, 25, 27, 49, 81, 125):
        for b in range(1, m):
            if gcd(m, b) != 1:
                continue
            c = m + ((b*b+1)*pow(2*b, -1, m)) % m
            for k in range(18):
                x, y = mod_pell(c, k, m*(c-1))
                assert (x % (c-1), y % (c-1)) == (1, k % (c-1))
                assert (x + (b-c)*y) % m == pow(b, k, m)
                checks += 1
    # Verify the wrong-power congruences, not the height insertion.
    for v in range(4, 9):
        m = 3**v
        c = m + (5*pow(4, -1, m)) % m
        w = next(w for w in range(m) if pow(2, 5+2*(c-1)*w, m) == m-1)
        assert w > 0
    print('Pell reductions:', checks, 'wrong-power moduli:', 5)


def choose(a, h):
    base = 1 << (a+1)
    return (base+1)**a // (base**h) % base


def split(p):
    h = (p-1)//3
    b = comb(2*h, h)
    if p < 300:
        assert b == choose(2*h, h)
    for trace in ((-b) % p, (-b) % p-p):
        q = 4*p-trace**2
        if q <= 0:
            continue
        v = isqrt(q//3)
        if q == 3*v*v:
            z = trace * pow(v, -1, p) % p
            assert (z*z+3) % p == 0
            return z
    raise AssertionError(p)


def test_root():
    for i in range(1, 10):
        t = i**(i+3)
        assert t**i // comb(t, i) == factorial(i)
    roots = {p: split(p) for p in range(7, 5000, 6)
             if all(p % a for a in range(2, isqrt(p)+1))}
    lifts = joins = exits = 0
    # Include powers needing nontrivial lifts and pairs of inert factors.
    for x in [*range(7, 10000, 6), 7**6, 13**4 * 19**2, 5*11]:
        z, d = 0, 1
        for s in range(2, 90):
            e = gcd(x, factorial(s))
            if d*d % e == 0:
                a = (-(z*z+3)//d)*pow(2*z, -1, d) % d
                z = (z + d*a) % e
                lifts += e != d
            else:
                assert x % s == 0 and e == s*d and gcd(s, d) == 1
                if s % 3 == 2:
                    n, u = 4*x-3, (s+1)//3
                    y, w = u*n*x//s, u*n*x
                    assert 4*x*y*w == n*(x*y + x*w + y*w)
                    exits += 1
                    break
                z += d * ((roots[s]-z)*pow(d, -1, s) % s)
                joins += 1
            assert 0 <= z < e and (z*z+3) % e == 0
            d = e
        else:
            assert all(x % a for a in range(2, 90, 3))
    print('Jacobi traces:', len(roots), 'lifts:', lifts, 'joins:', joins, 'exits:', exits)


if __name__ == '__main__':
    test_power()
    test_root()
