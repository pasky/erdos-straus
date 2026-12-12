"""Finite joint jump budgets. No selection by testing a phase against 1 or p."""
from itertools import product
from math import gcd, prod
from pathlib import Path


def factor(n):
    out = []
    a = 2
    while a*a <= n:
        if n % a == 0:
            v = 0
            while n % a == 0:
                n //= a
                v += 1
            out.append((a, v))
        a += 1
    if n > 1:
        out.append((n, 1))
    return out


def mu_for(s):
    mu = [(1, 1)]
    for a, _ in factor(s):
        if a != 2:
            mu += [(d*a, -sign) for d, sign in mu]
    return mu


def progression(lo, hi, residue, modulus, mu):
    total = 0
    for a, sign in mu:
        value = residue * pow(a, -1, modulus) % modulus
        total += sign * ((hi//a-value)//modulus - ((lo-1)//a-value)//modulus)
    return total


def full_count(p, k, s, c):
    residue = c+k*((1-c)*k % 4)
    return progression(1, p, residue, 4*k, mu_for(s))


def rounding_formula(x, k, mu, c, interior):
    # Section 7, cross-check both progressions including the small-g correction.
    total = 0
    for g, sign in mu:
        h = c*pow(g, -1, k) % k
        h += k*((g-h)*k % 4)
        q, r = divmod(x//g, k)
        shift = g if g >= k+4 else k+4*interior
        term = 1+q+((4*r-h)*g-shift)//(4*k*g)
        total += sign * (term - (interior and g == h == 1))
    return total


def line(p, k, s, b, units):
    # Here k < p, so every sb | X is < p/2 and the CF clip is inactive.
    assert 2*s*b < p and gcd(s, b) == 1
    mu = mu_for(s)
    lo = (s+b+k-1)//k
    hi = (s+p*b)//k
    # Count t without the phase mod k.
    J = progression(lo, hi, (s+b)*pow(k, -1, 4*b), 4*b, mu)
    C = [0]*k
    for c in units:
        # Hypothetical interior j in [5,p-4], j = 1 mod 4, phase c.
        C[c] = progression(5, p-4, c+k*((1-c)*k % 4), 4*k, mu)
        assert C[c] == rounding_formula((p+k)//4, k, mu, c, True)
        assert full_count(p, k, s, c) == rounding_formula((p+k)//4, k, mu, c, False)
    return J, C


def data(p, k):
    assert 0 < k < p and k % 4 == 3 and gcd(p, k) == 1
    x = (p+k)//4
    fac = factor(x)
    units = [a for a in range(k) if gcd(a, k) == 1]
    rows = {}
    for E in product(*(range(-v, v+1) for _, v in fac)):
        s = prod(a**e for e, (a, v) in zip(E, fac) if e > 0)
        b = prod(a**-e for e, (a, v) in zip(E, fac) if e < 0)
        rows[s, b] = (*line(p, k, s, b, units), E)
    return x, fac, units, rows


def pair(p, k, s, b):
    _, _, units, rows = data(p, k)
    a, c, _ = rows[s, b]
    v, w, _ = rows[b, s]
    cap = max(c[i]+w[pow(i, -1, k)] for i in units)
    print('pair', p, k, s, b, a, v, max(c), max(w), cap)
    assert a == max(c) and v == max(w) and a+v > cap


def bridge(p, k, example=None):
    assert factor(k) == [(k, 1)] and p >= 32*k**3
    x, fac, units, rows = data(p, k)
    if example is not None:
        assert len(fac) == len(example)
        assert prod(a**v for a, (_, v) in zip(example, fac)) % k == x % k
    twists = [i for i in range(1, k) if pow(x, i, k) == x % k]
    total = loose = 0
    caps = [0]*len(twists)
    full = [0]*len(twists)
    for (s, b), (a, c, E) in rows.items():
        total += a
        if example is not None:
            r = -prod(pow(z, e, k) for z, e in zip(example, E)) % k
            loose += c[r]
        for n, i in enumerate(twists):
            phase = -pow(s*pow(b, -1, k), i, k) % k
            caps[n] += c[phase]
            full[n] += full_count(p, k, s, phase)
    assert total == full[0]
    if example is not None:
        print('bridge', p, k, len(rows), len(twists), total, loose, max(caps), total-max(caps))
        odd_min = min(a for a, i in zip(full, twists) if i % 2)
        aut_min = min(a for a, i in zip(full, twists) if gcd(i, k-1) == 1)
        print('    full minima (all, odd, Aut), Aut surplus',
              min(full), odd_min, aut_min, aut_min-max(caps))
        assert loose >= total > max(caps)
    return total-max(caps)


if __name__ == '__main__':
    pair(977209, 11, 305, 3)
    pair(1083289, 31, 265, 14)
    pair(409, 7, 13, 1)
    bridge(977209, 31, (1, 1, 9, 24))
    bridge(1083289, 31, (1, 1, 1, 1, 14))
    bridge(83449, 11, (1, 1, 1, 9))
    bridge(8813281, 11, (1, 8, 7))
    path = Path('data/z58/screens/star_prime_zeros.txt')
    for line_text in path.read_text().splitlines():
        if not line_text.startswith('#'):
            p = int(line_text)
            print('positive bridge', p, [(k, margin) for k in range(3, 70, 4)
                if p >= 32*k**3 and factor(k) == [(k, 1)] and (margin := bridge(p, k)) > 0])
