"""Check the two SHEETS four-marker traps and the Schinzel H specializations.

Use only integer or rational arithmetic. A prime certificate in the tables is
just a factor proposal; verify it by trial division (largest root < 3e7).
"""
from fractions import Fraction as F
from functools import cache
from math import gcd, isqrt, prod


@cache
def prime(n):
    return n == 2 or (n > 2 and n % 2 and all(n % d for d in range(3, isqrt(n) + 1, 2)))


def divisors(n):
    ds = [1]
    d = 2
    while d * d <= n:
        if n % d == 0:
            powers = [1]
            while n % d == 0:
                powers.append(d * powers[-1])
                n //= d
            ds = [a*b for a in ds for b in powers]
        d += 1
    return ds if n == 1 else ds + [a*n for a in ds]


# X,S,Y: proposed prime factors of the variable parts. 0 = constant,
# None = g*a*c. Names b/c are markers, B/C their direct labels.
DATA = [
    (2, 10241401, 17, 351, 303, 880, 2, 1, (7, 1, 62), {
        '3': (2560351, 0, 1097293), '15': (11329, 0, 19202627),
        'k': (75307, 0, 47017), 'h': (643, 0, 22817239),
        'l': (20123, 613, None), 'B': (22817239, 333491, 12002917),
        'C': (25676447, 1524767, 78893), 'a': (2579177, 281, 11341899781),
        'b': (413233, 18401, 13343899), 'c': (498859, 2011, 32526511),
    }),
    (1, 1236499489, 29, 75, 99, 64, 1, 1, (19, 173, 701), {
        '3': (309124873, 0, 71336509), '15': (3360053, 0, 14673649),
        'k': (10659479, 0, 1027357), 'h': (309124897, 0, 1055288357),
        'l': (318220961, 1021, None), 'B': (1055288357, 375901, 5860281781),
        'C': (1055146231, 6121, 831789926850731),
        'a': (4724087, 6833, 10783345717), 'c': (89939, 18841897, 63813517003),
    }),
]


def miss(ds):
    return all(-d not in ds for d in ds)


def check(g, p0, q, k, h, j, db, dc, win, table):
    def letters(p):
        a, b, c = F(p+k, 4*g*q), F(p*h+1, 4*g*q), F(j*p+q, k)
        return {'3': 3, '15': 15, 'k': k, 'h': h, 'l': F(j*p+j*k+q, q*k),
                'B': 4*g*db*b-p, 'C': 4*g*dc*c-p, 'a': a, 'b': b, 'c': c}

    def sides(p, name):
        f = letters(p)[name]
        return (F(p+f, 4), F(1+f, 4), F(1+p*f, 4))

    def integer(x):
        assert int(x) == x
        return int(x)

    L = {name: integer(f) for name, f in letters(p0).items()}
    a, b, c = (L[i] for i in 'abc')
    assert p0 % 840 in (1, 121, 169, 289, 361, 529)
    assert prime(p0) and all(prime(x) for x in (q, a, b, c))
    assert all(pow(x, (p0-1)//2, p0) == 1 for x in range(1, q))
    assert all(pow(x, (p0-1)//2, p0) == p0-1 for x in (q, a, b, c))
    t, u, v = win
    assert (u+v) % t == 0 and (p0+t) % (4*u*v) == 0
    assert set(table) == {s for s in L if L[s] % 4 == 3}
    assert (k*h-1) % (4*g*q) == 0
    assert (4*g*a*c-1) == p0*L['l']
    if g == 2:
        assert sides(p0, 'B')[1] % 19 == 0 and pow(19, (p0-1)//2, p0) == p0-1
    # All source/launch pairs, with first-lift inequalities for p0 and at infinity.
    for tag, X, Y in [('q', 'k', 'h'), ('a', 'k', 'l'), ('b', 'B', 'h'), ('c', 'C', 'l')]:
        z = q if tag == 'q' else L[tag]
        slope_z = 0 if tag == 'q' else letters(1)[tag]-letters(0)[tag]
        for name, face in ((X, 0), (Y, 2)):
            assert sides(p0, name)[face] % (g*z) == 0
            assert L[name] % (24 if g == 2 else 4) == (15 if g == 2 else 3)
            period = 24 if g == 2 else 4
            assert 0 < L[name] < period*z
            assert 0 <= letters(1)[name]-letters(0)[name] <= period*slope_z
    # The divisibility and sign pins, then the cofactor and fixed-label pins.
    M = 24 * 840 * (4*g*q*k) * (4*u*v) * prod(range(1, q+1)) * (3*15*k*h)
    polys = {('p', 0): lambda p: p}
    factors = {}
    for name in table:
        f = L[name]
        assert f % 4 == 3 and gcd(f, p0) == 1
        for i, R in enumerate(table[name]):
            N = integer(sides(p0, name)[i])
            if R is None:
                assert N == g*a*c
                fixed, tails = g, [a, c]
            elif R == 0:
                assert i == 1 and name in ('3', '15', 'k', 'h')
                fixed, tails = N, []
            else:
                assert prime(R) and N % R == 0
                fixed, tails = N//R, [R]
                polys[name, i] = lambda p, name=name, i=i, A=fixed: F(sides(p, name)[i], A)
                M *= fixed
            factors[name, i] = fixed
            ds = set(divisors(fixed))
            for r in tails + ([p0] if i != 2 else []):
                ds |= {r*d for d in ds}
            assert not ({d % f for d in ds} & {-d % f for d in ds}), (name, i)
    for tag in 'abc':
        polys[tag, -1] = lambda p, tag=tag: letters(p)[tag]
    # Verify integer coefficients, positive leading coefficient, irreducibility,
    # no fixed prime divisor. Coefficients in t where p=p0+Mt.
    seen = set()
    for (name, i), poly in polys.items():
        w, up, dn = (poly(p0+d*M) for d in (0, 1, -1))
        v, u = F(up-dn, 2), F(up+dn-2*w, 2)
        w, v, u = map(integer, (w, v, u))
        assert prime(w) and (u > 0 or u == 0 and v > 0)
        if u:
            disc = v*v-4*u*w
            assert disc < 0 or isqrt(disc)**2 != disc
        assert gcd(gcd(u, v), w) == 1, (name, i, w)
        seen.add((w, v, u))
        if name in ('3', '15', 'k', 'h'):
            assert u % L[name] == v % L[name] == 0
    degree = sum(1+bool(u) for w, v, u in seen)
    assert min(w for w, v, u in seen) > degree
    # Formal cancellation at a moving label would have to survive specialization
    # to its rational root. Test all divisors evaluated at that root.
    for name in table.keys() - {'3', '15', 'k', 'h'}:
        z = -F(letters(0)[name], letters(1)[name]-letters(0)[name])
        assert letters(z)[name] == 0
        for i in range(3):
            N = sides(z, name)[i]
            A = factors[name, i]
            tails = [letters(z)[j] for j in 'ac'] if table[name][i] is None else [N/A]
            assert prod(tails)*A == N and N
            ds = set(divisors(A))
            for r in tails + ([z] if i != 2 else []):
                ds |= {r*d for d in ds}
            assert miss(ds), (name, i, z, A, ds & {-d for d in ds})
    print(p0, (a, b, c), len(table), len(seen), degree, 'OK')


if __name__ == '__main__':
    for data in DATA:
        check(*data)
