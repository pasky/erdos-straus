"""Exact point tests of the rotation overlap identities; no interval scan."""
from fractions import Fraction
from math import gcd, isqrt
from pathlib import Path


HARD = {1, 121, 169, 289, 361, 529}


def factors(m):
    assert m > 0
    i = 2
    while i*i <= m:
        if m % i == 0:
            j = 0
            while m % i == 0:
                m //= i
                j += 1
            yield i, j
        i += 1
    if m > 1:
        yield m, 1


def divisors_square(w):
    ds = [1]
    for i, j in factors(w):
        ds = [d*i**k for d in ds for k in range(2*j+1)]
    return ds


def chi(p, n):
    return pow(n, p//2, p)


def roots(p, ell):
    # Tonelli-Shanks with the prescribed least nonresidue.
    a, n = p-1, 0
    while a % 2 == 0:
        a //= 2
        n += 1
    g, z, y = pow(ell, a, p), pow(-5, (a+1)//2, p), pow(-5, a, p)
    while y != 1:
        i = next(i for i in range(1, n) if pow(y, 2**i, p) == 1)
        t = pow(g, 2**(n-i-1), p)
        z, g, n = z*t % p, t*t % p, i
        y = y*g % p
    u = ell*z % p
    assert (u*u+5*ell**2) % p == 0
    return sorted(a for a in (u, p-u) if a % ell)


def labels(p):
    assert p % 840 in HARD and list(factors(p)) == [(p, 1)]
    ell = next(a for a in range(2, p) if chi(p, a) == p-1)
    forms = []
    qs = {ell}
    for u in roots(p, ell):
        for b in (-3, -1, 1, 3):
            value = 2*ell + b*u
            assert chi(p, value) == p-1
            forms.append((b, value))
            qs.update(q for q, _ in factors(abs(value)) if chi(p, q) == p-1)
    return ell, forms, sorted(qs)


def rows(p, q, stop=0):
    # Two short progressions of z99 RECORDS §4. For very long progressions
    # it is faster to test the actual divisors instead. Avoid double hits.
    a = 4*q
    k = pow(-p, -1, a)
    for idx, w in enumerate(range(p//a+1, 2*p//a+1)):
        if stop and idx >= stop:
            break
        s = a*w-p
        if w > 500*s:
            for r in divisors_square(w):
                if (a*r+1) % s == 0:
                    yield w, r
        else:
            for r in range((k*s-1)//a, w+1, s):
                if w*w % r == 0:
                    yield w, r
            for v in range(s-p*w % s, w, s):
                if w*w % v == 0:
                    yield w, w*w//v


def check(p, ell, forms, q0, w0, r0):
    x, rho, sigma = q0*w0, q0*r0, q0*(w0*w0//r0)
    s = 4*x-p
    assert 0 < s < p and rho*sigma == x*x and (4*rho+1) % s == 0
    assert chi(p, rho) == chi(p, sigma) == p-1
    t = (4*rho+1)//s
    c = t*w0-r0
    assert w0*c % r0 == 0
    assert Fraction(1, x)+Fraction(r0, x*c)+Fraction(1, p*q0*c) == Fraction(4, p)
    for b, value in forms:
        q = gcd(value, rho, sigma)
        h = value//q
        w, r, v = x//q, rho//q, sigma//q
        c = t*w-r
        assert (p*p+4*q*v) % s == 0 and w*w == r*v
        d = 4+5*b*b
        b2 = 16*d*ell**2
        def f(a, y):
            return (a-2*ell*y)**2 + 5*(b*ell*y)**2
        m, rem = divmod(h*h*s-16*ell*h*w+b2*w*c, p)
        assert rem == 0 and m > 0 and (m+h*h) % (4*w) == 0
        z, zp = m*s-b2*w*r, m*c-h*h*r
        assert p*z == f(h*s, 4*w) and p*zp == w*f(h, 4*c)
        assert f(h*b2*w*r, 4*w*m) % z == 0
        B = isqrt(b2)
        assert B*B == b2 and p <= (6*B*abs(h)*(abs(h)+B*w)*r)**2
        if 4*max(abs(h), B*w)**2 <= p:
            assert p*m*m <= (6*B*abs(h)*(abs(h)+B*w)*r)**2


def adverse(p):
    ell, forms, qs = labels(p)
    hits = []
    for q in qs:
        for w, r in rows(p, q):
            check(p, ell, forms, q, w, r)
            hits.append((q, w, 4*q*w-p, r, w*w//r))
    print('p', p, 'Q', qs, 'hits (q,W,s,r,v)', hits)
    assert hits and all(row[0] != ell for row in hits)


def unpaid():
    p, q, w, v = 120121, 101, 324, 96
    ell, forms, qs = labels(p)
    assert q in qs and (-3, -278053) in forms and -278053 == -2753*q
    assert next(rows(p, q), None) is None
    s = 4*q*w-p
    assert 0 < v <= w < s and (p*p+4*q*v) % s == 0 and chi(p, v) == 1
    g = gcd(w*w, v)
    e, r = v//g, w*w//g
    t, rem = divmod(4*q*r+e, s)
    assert not rem and (e, r, t) == (2, 2187, 82)
    c = w*t-r
    h = -2753
    m, rem = divmod(h*h*e*s-16*ell*h*e*w+16*49*ell**2*w*c, p)
    assert not rem and (m+e*h*h) % (4*w) == 0
    assert c == 24381 and m == 19976542
    assert all((q*w+a) % s for a in divisors_square(q*w))
    assert all((p+4*a) % s for a in divisors_square((s+1)//4))
    assert ((p+3)//4) % 59 == 0 and ((p+3)//4+59) % 3 == 0
    print('unpaid', p, q, w, v, 'deficit', e, 'M_e', m)

    # The reciprocal trial t+1 happens to work here but not in general.
    assert t+1 == 83 and ((p+83)//4)**2 % 1323 == 0
    assert ((p+83)//4+1323) % 83 == 0
    p = 196081
    ell, forms, qs = labels(p)
    for q, w, v in [(13, 3839, 22), (37, 1368, 384)]:
        s = 4*q*w-p
        g = gcd(w*w, v)
        t, rem = divmod(4*q*(w*w//g)+2, s)
        assert q in qs and q != ell and not rem and v == 2*g <= w
        assert (p*p+4*q*v) % s == 0 and t % 8 == 2
        tests = {s, t+1, t//2+2}
        if q == 37:
            c = w*t-w*w//g
            assert c == 299421
            tests.update(d for n in (s, t+1, t//2+2, c+2)
                         for d in divisors_square(n) if d < p and d % 4 == 3 and n % d == 0)
        for i in tests:
            x = (p+i)//4
            assert i % 4 == 3 and 0 < i < p
            assert all((x+a) % i for a in divisors_square(x))
            assert all((p+4*a) % i for a in divisors_square((i+1)//4))
        assert next(rows(p, q), None) is not None
        print('exchange misses', p, q, w, v, sorted(tests))


def transfer_control():
    p, q, w, v = 41018041, 71, 154458, 24
    ell, forms, qs = labels(p)
    assert ell == 47 and (-1, -14079939) in forms and 14079939 % q == 0
    assert q in qs and chi(p, v) == 1 and v <= w
    s = 4*q*w-p
    g = gcd(w*w, v)
    e, r = v//g, w*w//g
    t, rem = divmod(4*q*r+e, s)
    c = t*w-r
    assert not rem and (p*p+4*q*v) % s == 0
    assert (s, e, r, t, c) == (2848031, 2, 1988106147, 198250, 28633192353)
    assert 4*q*next(rows(p, q))[0]-p == 79
    all_short = set()
    for u in range(p//(4*q)+1, 2*p//(4*q)+1):
        offset = 4*q*u-p
        for y in range(offset-p*u % offset, u+1, offset):
            if y == 2*gcd(y, u*u):
                all_short.add((u, y))
    assert all_short == {(w, v)}
    def offsets(power, bound):
        ds = [1]
        for value in (s, c):
            for a, j in factors(value):
                # Any power >= bit_length(p) is too large, even at 2.
                end = j*power+1 if power else p.bit_length()
                ds = [d*a**k for d in ds for k in range(end) if d*a**k < p]
        return {d*m for m in range(1, bound+1) for d in ds if d*m % 4 == 3 and d*m < p}

    legal = offsets(1, 1)
    bounded = offsets(1, 19)
    unlimited = offsets(None, 1)
    trials = set()
    for f in bounded | unlimited:
        x = (p+f)//4
        # All e=2 trials, even allowing v>W: r must be odd and divide W².
        for label in qs:
            if x % label:
                continue
            budget = (x//label)**2
            for divisor in divisors_square(x//label):
                if divisor % 2 and (4*label*divisor+2) % f == 0:
                    trials.add((label, f, 2*budget//divisor))
        assert all((x+b) % f and (4*b+1) % f for b in divisors_square(x))
        assert all((p+4*b) % f for b in divisors_square((f+1)//4))
        if f <= 19:
            y = (p*f+1)//4
            assert all((y+b) % f for b in divisors_square(y))
    assert trials == {(q, s, v)}
    assert 1215 in offsets(2, 15)
    x, b = (p+1215)//4, 374239182116
    assert x*x % b == 0 and (4*b+1) % 1215 == 0
    print('sC misses', p, q, sorted(legal), 'multiplier <=19', len(bounded),
          'unlimited powers without multiplier', len(unlimited), 'e=2 closure', sorted(trials))


def screens():
    for name in ('star_prime_zeros', 'gstar_zeros', 'r8_zeros_1e10'):
        path = Path('data/z58/screens') / (name+'.txt')
        panel = [int(s.split()[0]) for s in path.read_text().splitlines() if s and not s.startswith('#')]
        hard = [p for p in panel if p % 840 in HARD]
        for p in hard:
            ell, forms, qs = labels(p)
            q, w, r = next((q, w, r) for q in qs for w, r in rows(p, q, 20000))
            check(p, ell, forms, q, w, r)
        print(name, 'paid on hard subset', len(hard), 'of', len(panel))


if __name__ == '__main__':
    screens()
    unpaid()
    transfer_control()
    for prime in (3072001, 21079081, 718966609):
        adverse(prime)
