"""Finite arithmetic replay for COST §§1, 4–5. No graph or minimum search."""

from math import gcd, isqrt


def multiply(word):
    """Doubled run lengths. Matrix and every nonempty proper letter prefix's row."""
    a, b, c, d = 1, 0, 0, 1
    rows = []
    for i, size in enumerate(word):
        assert size > 0 and not size % 2
        for _ in range(size // 2):
            if i % 2:
                b -= 2 * a
                d -= 2 * c
            else:
                a += 2 * b
                c += 2 * d
            rows.append((c, d))
    return (a, b, c, d), rows[:-1]


def check(p, f, g, cost, portals):
    (a, b, c, d), rows = multiply(f)
    right, _ = multiply(g)
    assert p * b == right[2] and (d, c, a) == (right[0], p * right[1], right[3])
    assert len(f) + len(g) - 2 == 4 * cost
    if portals:
        assert all(c % p and d % p for c, d in rows)


def small(p):
    count = 0
    for length in (2, 4, 6, 8):
        for d in range(1, 7):
            h = 1 + length * (2 * d - 1)
            s = h - (2 * d - 1)
            u = [2 * d] + [2] * (length - 1)
            for v, w, a, ai, b, bi, test in (
                (u, u, length, s, length, s, p + 1),
                (u[::-1], u, s, length, length, s, p + length**2),
                (u, u[::-1], length, s, s, length, length**2 * p + 1),
            ):
                if test % h:
                    continue
                check(p, v + [(p * bi + ai) // h], [(p * a + b) // h] + w,
                      length // 2, False)
                count += 1
    return count


def hj(n, d):
    digits = []
    while d:
        a = (n + d - 1) // d
        digits.append(a)
        n, d = d, a * d - n
    return digits


def regular(n, d):
    digits = []
    while d:
        digits.append(n // d)
        n, d = d, n % d
    return digits


def test_cf(p, d):
    count = 0
    for u in range(1, d // 3 + 1, 2):
        if gcd(d, u) != 1:
            continue
        a = regular(d, u)
        if len(a) > 1 and (a[0] % 2 != 1 or a[-1] % 2 != 1 or any(x % 2 for x in a[1:-1])):
            continue
        v = (p - 1) // d
        x = pow(u, -1, d)
        h = d - 2 * u
        f = [1 + x * v] + hj(h, h - u)[::-1] + [2 + (p - 1) // 2]
        g = hj(d, u)[::-1] + [1 + (h // 2) * v, 2]
        check(p, f, g, sum(a) // 4, True)
        count += 1
    return count


def regular_num(a):
    n, d = 1, 0
    for v in reversed(a):
        n, d = v * n + d, n
    return n


def folds():
    for a in ([5, 3], [3, 8, 5], [3, 2, 14, 5]):
        for _ in range(7):
            n = regular_num(a)
            a = a[:-1] + [a[-1] - 1, a[-1] + 1] + a[-2::-1]
            assert regular_num(a) == n**2


if __name__ == '__main__':
    s = t = 0
    for p in range(5, 4000, 4):
        if any(p % u == 0 for u in range(2, isqrt(p) + 1)):
            continue
        s += small(p)
        for d in range(4, min(p, 129), 4):
            if (p - 1) % (2 * d) == d:
                t += test_cf(p, d)
    folds()
    print('§1 pairs:', s, '§4 pairs with internal portal check:', t)
