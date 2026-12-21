"""§6: exact small slack fibres and a simultaneous conductor floor at hard primes."""
from itertools import permutations
from math import gcd, isqrt

from z115_crtwind_switch import divs, factors
from z116_hparity_real import PANEL


def triples(p, s):
    # X is least. For X > (1+s)*p the normalized sum is < 4.
    for X in range(p//4+1, (1+s)*p+1):
        k = 4*X-p
        D = p*p*(X*X+p*k*s)
        for h in divs(D):
            if h*h > D:
                continue
            Y, r = divmod(h+p*X, k)
            Z, t = divmod(D//h+p*X, k)
            if r or t or Y < X:
                continue
            assert X <= Y <= Z
            assert 4*X*Y*Z == p*(X*Y+Y*Z+Z*X) + p**3*s
            yield X, Y, Z


def check(p, s):
    out = set(triples(p, s))
    contacts = set()
    for triple in out:
        for X, Y, Z in permutations(triple):
            if X % p or (Y % p and not Z % p):
                continue
            C = X//p
            x = 4*C-1
            h = p if not Y % p and Z % p else 1
            d, r = divmod(x*Y-p*C, p*h)
            e, t = divmod(h*(x*Z-p*C), p)
            assert r == t == 0 and min(d, e) > 0
            assert d*e == C*C+x*s == (C+2*s)**2-s*(4*s+1)
            g = gcd(d, e, C+2*s)
            for T in (X, Y, Z):
                assert (T+2*p*s) % g == 0
                if T % p == 0:
                    assert (T//p+2*s) % g == 0
            if s and s*(4*s+1) == p*g*g:
                contacts.add((X, Y, Z, d, e, g))
    print('fibre', p, s, len(out), sorted(t for t in out if len(set(t)) < 3))
    if contacts:
        print('conductor one', sorted(contacts))
    return out


def pell(p):
    # First positive Pell solution by the ordinary convergents of sqrt(p).
    a = w = isqrt(p)
    u, v = 0, 1
    x, X, y, Y = 1, a, 0, 1
    i = 0
    while X*X-p*Y*Y != 1:
        u = a*v-u
        v, r = divmod(p-u*u, v)
        assert not r and v > 0
        a = (w+u)//v
        x, X, y, Y = X, a*X+x, Y, a*Y+y
        i += 1
    return i, X


def floor_bound(p):
    assert p % 8 == 1 and list(factors(p)) == [(p, 1)]
    i, X = pell(p)
    # 729*p^7*f^6 > X^2 for every contact in §6, including Type I.
    L, R = 0, X+1
    while L+1 < R:
        m = (L+R)//2
        if 729*p**7*m**6 <= X*X:
            L = m
        else:
            R = m
    print('floor', p, i, X, R)


if __name__ == '__main__':
    check(17, 4)
    marks, slack = check(193, 0), check(193, 1)
    component = {(193,)*3}
    while True:
        slots = set().union(*component)
        new = {t for t in slack if slots.intersection(t)}
        if component == new:
            break
        component = new
    assert not any(slots.intersection(t) for t in marks)
    print('shared slots', sorted(component))
    for p in PANEL:
        floor_bound(p)
