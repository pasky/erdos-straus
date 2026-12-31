"""Exact small controls for notes/z136/AGGREGATE.md, §§1,3; no search cutoff on labels."""

from math import gcd, isqrt


def divisors(n):
    return {v for d in range(1, isqrt(n) + 1) if n % d == 0 for v in (d, n // d)}


def quarter(n):
    value, remainder = divmod(n, 4)
    assert not remainder
    return value


def slots(p, label):
    for budget in (p * quarter(p + label), quarter(p * label + 1), p * quarter(label + 1)):
        assert gcd(budget, label) == 1
        classes = {d % label for d in divisors(budget)}
        assert not any(-d % label in classes for d in classes)
        yield len(classes)


def product_words(p):
    def finish(h, u, v, a):
        k, f = 4 * h, u + p * v
        if f % a:
            return
        for r in range(-p % k, f // (a * (k - 1)) + 1, k):
            if f % (a * r):
                continue
            t = f // (a * r)
            if (t + 1) % k:
                continue
            x, y = (p + r) // 4, (t + 1) // 4
            if gcd(x, y) == h and x * y % p:
                yield u, v, r, t, a

    # Low h: a == F/p mod 4h; the least positive T and R are 4h-1 and -p mod 4h.
    for h in range(1, (p + 1) // 2):
        k = 4 * h
        inv = pow(p, -1, k)
        for u in divisors(h * h):
            for v in divisors(h * h // u):
                if gcd(u, v) != 1:
                    continue
                f = u + p * v
                for a in range((f * inv - 1) % k + 1, f // ((-p % k) * (k - 1)) + 1, k):
                    yield from finish(h, u, v, a)

    # High h: aU <= p/5, V | (ap-U)^2 and 4h | F-ap > 0.
    for a in range(1, p // 5 + 1):
        for u in range(1, p // (5 * a) + 1):
            for v in divisors((a * p - u) ** 2):
                f = u + p * v
                if gcd(u, v) != 1 or f % a or 4 * f < 6 * a * p * p or (f - a * p) % 4:
                    continue
                for h in divisors((f - a * p) // 4):
                    if 2 * h >= p and h % p and h * h % (u * v) == 0 and f >= 6 * a * h * h:
                        yield from finish(h, u, v, a)


if __name__ == '__main__':
    for p, r, t, u, v in [(193, 127, 19, 1, 25), (2521, 611, 347, 9, 841)]:
        assert len(divisors(p)) == 2 and gcd(r, t) == gcd(u, v) == 1
        x, y = quarter(p + r), quarter(t + 1)
        h, residual = gcd(x, y), quarter(r * t - p)
        assert x * y * t % p and h ** 2 == u * v
        assert residual > 0 and h ** 2 % residual != 0
        a, remainder = divmod(u + p * v, r * t)
        assert not remainder
        print(p, 'a =', a, list(slots(p, r)), list(slots(p, t)))
    assert len(divisors(3361)) == 2
    print(3361, sorted(product_words(3361)))
