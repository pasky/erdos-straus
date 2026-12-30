"""One fixed all-slot trap. Integer arithmetic; see notes/z134/CLASP.md §5."""

from math import gcd, isqrt

P, Q, M = 1354779721, 33391, 33811


def factors(n):
    r = 2
    while r * r <= n:
        if n % r == 0:
            j = 0
            while n % r == 0:
                n //= r
                j += 1
            yield r, j
        r = 3 if r == 2 else r + 2
    if n > 1:
        yield n, 1


def divisors(n, power=1):
    ds = [1]
    for r, j in factors(n):
        ds += [d * r**i for i in range(1, power * j + 1) for d in ds]
    return ds


def negative(z):
    return pow(z, P // 2, P) == P - 1


def activation():
    for n in (P, Q, M):
        assert n > 1 and list(factors(n)) == [(n, 1)]
    assert P % 840 == 1 and 5 * P + 1 == 6 * Q * M
    active = []
    for a in range(1, 6):
        for b in range(1, 5 // a + 1):
            if gcd(a, b) == 1 and any(negative(r) for r, _ in factors(a * P + b)):
                active.append((a, b))
    assert active == [(5, 1)]
    candidates = sorted(z for z in divisors(5 * P + 1) if negative(z) and z % 4 == 3)
    assert candidates == [Q, M]
    for z in candidates:
        for w in ((z + 1) // 4, (z + P) // 4):
            for a in divisors(w):
                assert not any((P * a + b) % z == 0 for b in divisors(w // a))
    assert 4 * 12 * 5531 * 5103 - 12 - 5531 == P


def least_slot(q):
    count = 0
    for n in range(P // (4 * q) + 1, (2 * P) // (3 * q) + 1):
        x = q * n
        k = 4 * x - P
        assert n < q
        for d in divisors(n, 2):
            for t in (d, d * q, d * q * q):
                assert (t + x) % k and (4 * t + 1) % k
        count += 1
    return count


def type_ii(q):
    count = 0
    for e in range(3, P // q + 1, 4):
        x = (P + e) // 4
        assert all((t + x) % (q * e) for t in divisors(x, 2))
        count += 1
    return count


def type_i(q):
    count = 0
    for positive in (True, False):
        budget = 2 * P * (1 if positive else 5) // (3 * q)
        for s in range(1, budget + 1):
            for u in range(1, budget // s + 1):
                if positive:
                    c = u
                    a = 5 * c + s * q
                else:
                    a = u
                    if (a + s * q) % 5:
                        continue
                    c = (a + s * q) // 5
                for d in range(P // (4 * a * c) + 1, 2 * P // (3 * a * c) + 1):
                    f = 4 * a * c * d - P
                    e, rem = divmod(4 * d * a * a + 1, f)
                    count += 1
                    if not rem:
                        b = c * e - a
                        assert b < a or b % q
    return count


def filtered_pairs(q, r, upper):
    # All d,u with du <= upper, d*u^2 = r (mod q).
    root = isqrt(upper)
    for u in range(1, root + 1):
        if u % q:
            first = (r * pow(u * u, -1, q)) % q
            for d in range(first, upper // u + 1, q):
                yield d, u
    assert q % 4 == 3
    for d in range(1, root + 1):
        if d % q == 0:
            continue
        y = (r * pow(d, -1, q)) % q
        x = pow(y, (q + 1) // 4, q)
        if x * x % q == y:
            for z in (x, q - x):
                first = root + 1 + (z - root - 1) % q
                for u in range(first, upper // d + 1, q):
                    yield d, u


def moduli(q):
    for d, c in filtered_pairs(q, -pow(100, -1, q), 2 * P // 3):
        for a in range(P // (4 * c * d) + 1, 2 * P // (3 * c * d) + 1):
            f = 4 * a * c * d - P
            e, rem = divmod(4 * d * a * a + 1, f)
            if not rem:
                assert c * e - a < a
    for d, a in filtered_pairs(q, pow(20, -1, q), P // 2):
        for b in range(P // (4 * a * d) + 1, P // (2 * a * d) + 1):
            e = 4 * a * b * d - P
            c, rem = divmod(a + b, e)
            if not rem:
                assert (4 * a * c * d - 1) % q


def minimum(q, m):
    g = (m + 9) // 20
    x = 6 * q * g
    k = 4 * x - P
    assert 5 * k == 54 * q + 1 and 0 < k < P
    assert (P + 4 * g * (18 * q)**2) % k == 0
    for f in divisors(x):
        for a in divisors(x // f):
            for y in (1, 2):
                if gcd(x // (a * f), y) == 1:
                    for t in (1, P):
                        assert (t + 4 * f * (a * y)**2) % k


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Assertions required')
    activation()
    for q, m in ((Q, M), (M, Q)):
        minimum(q, m)
        moduli(q)
        print(q, least_slot(q), type_ii(q), type_i(q))
