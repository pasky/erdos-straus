"""Exact checks for notes/z120/TOWER.md §§2,5,8–15. No external input."""

from fractions import Fraction
from functools import lru_cache
from math import gcd, isqrt, lcm


def prime(n):
    return n >= 2 and all(n % t for t in range(2, isqrt(n) + 1))


def replay(p, q, m, b, step, u, v):
    """Reconstruct two integer triples, re-extract labels, and extrapolate."""
    assert prime(p) and p % 8 == 1 and q % 4 == 3 and gcd(q, p) == 1
    assert v % u == 0 and u * u % v == 0 and step in (0, 1)
    base = u * u // v
    values = []
    for i, t, d in ((1 + m, b, u), (1 + 2 * m, 2 * b - step, v), (1, step, base)):
        if i > 1:
            assert 0 < t < i
            assert -4 * d % q not in (p % q, p * p % q)
        n = p**i
        x = (n + q) // 4
        assert 4 * x == n + q and x * x % d == 0
        assert (n * p**t + 4 * d) % q == 0
        a = gcd(x, d)
        g, B, C = a * a // d, x // a, d // a
        A, remainder = divmod(p**t * B + C, q)
        assert remainder == 0
        X, Y, Z = row = x, p ** (i - t) * g * A * C, n * g * A * B
        assert min(row) == X and X < Y and X < Z
        assert gcd(*row) == g and gcd(p, A * B * C * g) == 1
        assert sum(Fraction(1, k) for k in row) == Fraction(4, n)
        recovered = gcd(X, Y) ** 2 // gcd(*row)
        assert recovered == d and gcd(X, Y) ** 2 == g * d
        values.append(g)
    if p == 193:
        assert values == [2, 26, 26] and ((p + q) // 4) ** 2 % v
    else:
        assert len(set(values)) == 3
    print('join', p, 'gcds', values, 'output', row)


def all_at(h, p):
    """Positive denominators in increasing order; no assumed valuation pattern."""
    assert prime(p) and p > h
    for x in range(p // h + 1, 3 * p // h + 1):
        n, a = p * x, h * x - p
        for y in range(max(x, n // a + 1), 2 * n // a + 1):
            z, r = divmod(n * y, a * y - n)
            if r == 0 and z >= y:
                yield x, y, z


def strict(p):
    """Exhaustive at 97 and 193 only. Counts by (q,d,r), not by triples."""
    assert p in (97, 193) and prime(p)
    possible = []
    for q in range(3, p, 4):
        x = (p + q) // 4
        hits = {p % q, p * p % q}
        powers = set()
        u = 1
        while u not in powers:
            powers.add(u)
            u = u * p % q
        for d in range(1, x * x + 1):
            if x * x % d or -4 * d % q not in hits:
                continue
            for r in range(2, x * x // d + 1):
                if x * x % (d * r) or r % q not in powers:
                    continue
                if -4 * d * r % q in hits or -4 * d * r * r % q in hits:
                    continue
                possible.append((q, d, r))
                assert x * x % (d * r * r)
    print('strict before last test', p, possible)


def divisors(n):
    for t in range(1, isqrt(n) + 1):
        if not n % t:
            yield t
            if t * t != n:
                yield n // t


def order(p, m):
    assert gcd(p, m) == 1
    a, o = p % m, 1
    while a != 1:
        a, o = a * p % m, o + 1
    return o


def root_price(n):
    k, t = 1, 2
    while t * t <= n:
        power = 0
        while n % t == 0:
            power += 1
            n //= t
        k *= t ** ((power + 1) // 2)
        t += 1
    return k * n


def nested_extra(p):
    """Strict ordered pairs of charges; first anchor q<p, with an overspend."""
    assert p % 8 == 1 and prime(p)
    joins = []
    for q in range(3, p, 4):
        x = (p + q) // 4
        hits = {p % q, p * p % q}
        powers = None
        for first in divisors(x * x):
            if -4 * first % q in hits:
                continue
            for r in divisors(first):
                second = first * r
                if not x * x % second or -4 * second % q in hits:
                    continue
                if -4 * (first // r) % q not in hits:
                    continue
                if powers is None:
                    powers = {pow(p, j, q) for j in range(order(p, q))}
                if r % q not in powers:
                    continue
                low = 4 * root_price(first)
                high = 4 * root_price(second)
                o = order(p, low)
                if not (p + q) % gcd(high, pow(p, 2 * o, high) - 1):
                    joins.append((q, first, second, low, high, o))
    return joins


@lru_cache(maxsize=2048)
def divisors_square(n):
    """For odd n supported on primes <= 500."""
    out = [1]
    for t in range(3, 501, 2):
        if n == 1:
            break
        k = 0
        while n % t == 0:
            n //= t
            k += 1
        if k:
            out = [d * t**i for d in out for i in range(2 * k + 1)]
    assert n == 1
    return out


def triangle_search(p, qmax=200, nmax=15, hmax=160, *, quotient=False):
    """Read only high-window common divisors; do not generate base triples."""
    pool = lcm(*range(1, 501, 2))
    qs = [31] if quotient else range(3, min(qmax, p), 4)
    logs = {}
    for q in qs:
        u, table = p % q, {}
        while u not in table:
            table[u] = len(table) + 1
            u = u * p % q
        logs[q] = table
    for n in range(2, nmax + 1):
        for h in range(1, hmax + 1):
            a, b = 1 + n * h, 1 + (n + 1) * h
            c = a + b - 1
            left = gcd(pool, pow(p, c - a, pool) - 1)
            right = gcd(pool, pow(p, c - b, pool) - 1)
            z1, z2 = pow(p, a, left), pow(p, b, right)
            for q in qs:
                l, r = gcd(left, z1 + q), gcd(right, z2 + q)
                base2 = ((p + q) // 4) ** 2
                if not base2 % (l * l) or not base2 % (r * r):
                    continue

                def sides(bank, e):
                    shift = (-4 if quotient else -2) * pow(p, -e, q)
                    for d in divisors_square(bank):
                        t = logs[q].get(d * shift % q, e)
                        if t < e and base2 % d:
                            yield d, t

                for u, i in sides(l, a):
                    for v, j in sides(r, b):
                        w = lcm(u, v)
                        if quotient:
                            k = logs[q][-2 * w * pow(p, -c, q) % q]
                            if k < c and (1 + i + j - k) % 6 <= 2:
                                return (n, h, q, u, v, w, i, j, k)
                            continue
                        for t in (0, 1):
                            k = i + j - t
                            if 0 < k < c and (w + pow(p, c + k, q)) % q == 0:
                                return (n, h, q, u, v, w, i, j, k)
    return None


def triple(p, h, q, e, b, d):
    """Rebuild each triple, including at the base, and check independently."""
    assert 0 < e <= 5000 and 0 <= b <= e
    n = p**e
    x, rem = divmod(n + q, h)
    assert rem == 0 and d > 0 and x * x % d == 0
    k = gcd(x, d)
    g, B, C = k * k // d, x // k, d // k
    A, rem = divmod(p**b * B + C, q)
    assert rem == 0 and gcd(p, A * B * C * g) == 1
    y, z = p ** (e - b) * g * A * C, n * g * A * B
    assert n * (x * y + x * z + y * z) == h * x * y * z
    assert gcd(x, y, z) == g and gcd(x, y) ** 2 == g * d
    assert x < min(y, z)
    if h in (1, 2):
        assert y % 2 == 1
    return x, y, z


def check_triangle(p):
    assert 17 <= p <= 4000 and prime(p) and p % 8 == 1
    witness = triangle_search(p)
    assert witness is not None
    n, h, q, u, v, w, i, j, k = witness
    a, b = 1 + n * h, 1 + (n + 1) * h
    assert i + j - k in (0, 1) and w == lcm(u, v)
    for num, e, t, d in ((2, a, i, u), (2, b, j, v), (1, a + b - 1, k, w)):
        assert 0 < t < e and ((p + q) // 4) ** 2 % d and d % 2
        triple(p, num, q, e, t, d)
    base = triple(p, 4, q, 1, i + j - k, gcd(u, v))
    print('triangle', p, witness, '->', base)


def phases(p, q, h, left, right):
    """Verify fixed-prime hypotheses for unbounded foreign valuations."""
    assert prime(p) and prime(q) and (p + q) % h == 0
    assert p % 8 == 1 and q % 4 == 3
    period = 2 * order(p, q) * order(p, (p + q) ** 2)
    for ell in (left, right):
        assert prime(ell) and ell > p + q and ell % 4 == 3
        assert order(ell, q) == q - 1 and order(p, ell) == ell - 1
        assert pow(p, ell - 1, ell * ell) != 1
        m = ell * ((ell - 1) // 2)
        assert gcd(period, m) == 1
        period *= m
    odd = (p + q) // h
    odd //= odd & -odd
    marks = {-h * d % q for d in divisors(odd * odd)}
    t = order(p, q)
    assert t == q - 1
    return [j for j in range(t) if pow(p, j, q) in marks]


def quotient_check():
    p, q = 155569, 31
    assert prime(p) and p % 840 == 169 and order(p, q) == 30
    assert pow(p, 18, q) == 2 and order(2, q) == 5
    witness = triangle_search(p, quotient=True)
    n, h, offset, u, v, w, i, j, k = witness
    assert q == offset and w == lcm(u, v)
    a, b = 1 + n * h, 1 + (n + 1) * h
    assert a + b - 1 < 1000
    for num, e, t, d in ((4, a, i, u), (4, b, j, v), (2, a+b-1, k, w)):
        assert 0 < t < e and ((p + q) // 4) ** 2 % d and d % 2
        triple(p, num, q, e, t, d)
    theta = (1 + i + j - k) % 30
    assert (theta - 18) % 30 == 1
    base = triple(p, 4, q, 1, 0, gcd(u, v))
    print('quotient', p, witness, 'phase', theta, '->', base)
    x8 = (p + q) // 8
    residues = {-8 * d % q for d in divisors(x8**2)}
    assert residues.isdisjoint([1, p % q, (p * p) % q])
    odd = x8 // (x8 & -x8)
    marks = {-8 * d % q for d in divisors(odd**2)}
    print('odd phases', [j for j in range(30) if pow(p, j, q) in marks])


def changed_offsets():
    """Forward search for (13) at a small array, not the analytic construction."""
    p, q, r, s = 193, 7, 13, 53
    assert all(map(prime, (p, q, r, s))) and (p + q) // 4 == 50
    pool = lcm(*range(1, 501, 2))
    left, right, centre = q * r, q * s, q * r * s

    def logs(m):
        return {pow(p, i, m): i for i in range(1, order(p, m) + 1)}

    ta, tb, tc = map(logs, (left, right, centre))
    letters = [ell for ell in range(9, 501, 14) if prime(ell) and (p + q) % ell]
    for a in range(2, 112, 2):
        bank = gcd(pool, pow(p, a, pool) + left)
        aux = [ell for ell in letters if bank % ell == 0]
        if not aux:
            continue
        shared = gcd(pool, pow(p, a - 1, pool) - r)
        for b in range(2, 112, 2):
            if a == b:
                continue
            c = a + b - 1
            ma = gcd(bank, pow(p, b - 1, bank) - s)
            mb = gcd(shared, pow(p, b, shared) + right)
            if gcd(ma, mb) == 1:
                continue
            for u0 in divisors_square(ma):
                if 50**2 % u0 == 0:
                    continue
                for ell in aux:
                    if (ma * mb * p * q * r * s) % ell == 0:
                        continue
                    for d in (1, 2):
                        u = ell**d * u0
                        i = ta.get(-2 * u * pow(p, -a, left) % left, a)
                        if i >= a:
                            continue
                        for v in divisors_square(mb):
                            if gcd(u0, v) == 1 or 50**2 % v == 0:
                                continue
                            j = tb.get(-2 * v * pow(p, -b, right) % right, b)
                            if j >= b:
                                continue
                            w = lcm(u0, v)
                            k = tc.get(-w * pow(p, -c, centre) % centre, c)
                            if k >= c:
                                continue
                            phase = (1 + i + j - k) % order(p, q)
                            if phase not in (0, 1, 2):
                                continue
                            for h, off, e, idx, charge in ((2, left, a, i, u),
                                                          (2, right, b, j, v),
                                                          (1, centre, c, k, w)):
                                assert 0 < idx < e and 50**2 % charge
                                triple(p, h, off, e, idx, charge)
                            out = 2**d * gcd(u0, v)
                            if phase == 0:
                                assert not 50**2 % out
                                out, phase = 50**2 // out, 2
                            base = triple(p, 4, q, 1, phase - 1, out)
                            print('changed offsets', (a, b, c, ell, d, u, v, w, i, j, k), '->', base)
                            return
    raise AssertionError('no changed-offset join')


def frozen_pair():
    """Finite block hypotheses only; never construct the enormous CRT powers."""
    p, Q, r, s = 1777, 27, 983153, 12846257
    assert all(map(prime, (p, r, s))) and p % 24 == 1
    assert r % 8 == s % 8 == 1 and r != s
    assert all(pow(p, (z - 1) // 2, z) == 1 for z in (r, s))
    common = lcm(*[(p + q) // 4 for q in (3, 27)])
    assert common % 2 and gcd(common, Q) == 1
    assert (r * Q + p**2) % common == (s - p) % common == 0
    assert gcd(r - 1, s - 1) == 16 and (r - 1) * (s - 1) % 3
    period = 2 * 18 * (r - 1) * (s - 1) * order(p, common)
    for q, u, v in ((0, 5483, 31723), (3, 6599, 9403), (27, 10499, 5683)):
        f, g = (-q * s, r * (Q // q)) if q else (-Q * r, s)
        for ell in (u, v):
            assert prime(ell) and ell > p + Q and gcd(ell, Q * r * s) == 1
            o = order(p, ell)
            assert o % 4 == 2 and pow(p, o, ell**2) != 1
            m = o // 2
            assert gcd(period, m * ell) == 1
            period *= m * ell
            assert pow(f, m, ell) == 1 and pow(g, m, ell) == ell - 1
            signs = tuple(pow(ell, (z - 1) // 2, z) for z in (r, s))
            if ell == u:
                assert signs == (r - 1, s - 1) and ell % 3 == 2
                assert pow(ell, 6, Q) != 1
                for z in (r, s):
                    for d in divisors(z - 1):
                        if prime(d):
                            assert pow(ell, (z - 1) // d, z) != 1
            else:
                assert signs == ((r - 1, 1) if q else (1, s - 1)) and ell % 3 == 1
    for q in (3, 27):
        for j in (1, 2):
            ds = [d for d in divisors(((p + q) // 4)**2) if (-4*d - p**j) % q == 0]
            print('frozen control', q, j, len(ds), triple(p, 4, q, 1, j-1, min(ds)) if ds else '-')


def second_pass():
    for lo, hi in ((16, 64), (13, 169), (208, 10816)):
        o = order(409, lo)
        print('order trap', lo, hi, o, gcd(hi, pow(409, 2 * o, hi) - 1))
    for e, d in ((1, 1), (3, 16), (5, 256)):
        x = triple(409, 4, 7, e, 0, d)[0]
        print('dyadic exponent, 2-part', e, x & -x)
    for p in (17, 89, 97, 193, 409, 2521, 3361):
        joins = nested_extra(p)
        print('extra', p, len(joins), 'dyadic',
              [r for r in joins if (p + r[0]) % (r[4] & -r[4])])
    for p in (97, 193, 241, 2521, 3361):
        check_triangle(p)
    for params in ((241, 7, 8, 383, 647), (241, 7, 4, 383, 647),
                   (2521, 11, 4, 2543, 2659), (3361, 11, 4, 3467, 3659)):
        print('phases', params, phases(*params))


if __name__ == '__main__':
    replay(409, 7, 1, 1, 0, 2, 4)
    replay(2521, 55, 88, 9, 0, 2576, 414736)
    replay(3361, 599, 60, 9, 1, 990, 17820)
    replay(193, 15, 12, 2, 1, 1352, 17576)
    for p in (97, 193):
        strict(p)
    for p in (131, 241):
        assert not list(all_at(8, p))
    p = 2689
    assert min(k for k in range(2, p) if pow(k, (p - 1) // 2, p) == p - 1) == 13
    assert min(gcd(*row) for row in all_at(4, p)
               if sum(k % p == 0 for k in row) == 1) == 17
    # Liu II §6.6; now solve at a power of 17 rather than 17 times a new square.
    assert pow(-6, 8, 17) == 16
    assert not any(gcd(*row) == 6 and sum(k % 17 == 0 for k in row) == 1
                   for row in all_at(4, 17))
    for e in (3, 5, 7, 9, 11):
        n = 17**e
        found = False
        for q in range((-n) % 24, 20000, 24):
            if q >= n or not prime(q) or q == 17:
                continue
            for c in range(1, 501):
                b, r = divmod(n + q, 24 * c)
                if r or gcd(b, c) > 1:
                    continue
                a, r = divmod(n * b + c, q)
                if r:
                    continue
                row = 6 * b * c, 6 * a * c, n * 6 * a * b
                assert gcd(*row) == 6 and gcd(17, a * b * c) == 1
                assert sum(Fraction(1, k) for k in row) == Fraction(4, n)
                print('gcd 6 at 17^', e, 'q,A,B,C', (q, a, b, c))
                found = True
                break
            if found:
                break
        if found:
            break
    assert found
    second_pass()
    quotient_check()
    changed_offsets()
    frozen_pair()
    print('controls OK')
