"""OPEN §5: bounded word enumeration and a *simulated* prime-tail closure.

No primality assertion. hZ,hW and their inverses need not be primes here.
"""

from collections import Counter
from math import gcd, prod


def hj(n, d):
    """Stop after seven digits: all lengths above six are out of range."""
    digits = []
    while d and len(digits) < 7:
        digits.append((n + d - 1) // d)
        n, d = d, -n % d
    return tuple(digits)


def K(digits):
    x, y = 1, 0
    for d in digits:
        x, y = d * x - y, x
    return x


def profile(n, reverse):
    """First local variable modulo n, also used with swapped orientation."""
    two = n & -n
    odd = n // two
    value = pow(3, -1, two) if reverse else 3
    return (1 + odd * ((value - 1) * pow(odd, -1, two) % two)) % n


def words(reverse):
    for C in range(1, 1001):
        Z = profile(5 * C, reverse)
        W = profile(5 * C, not reverse)
        for a in range(1, C + 1):
            if C % a:
                continue
            b = C // a
            if gcd(5 * a, b) != 1:
                continue
            for e in (1, 2, 3, 6):
                f = 6 // e
                if gcd(f, a) != 1 or gcd(e, b) != 1:
                    continue
                # (4) fixes z mod a and t mod b; tz=1 mod C.
                r = -pow(f * W, -1, a) % a
                s = -e * Z * pow(5, -1, b) % b
                t = r + a * ((s - r) * pow(a, -1, b) % b)
                z = pow(t, -1, C)
                assert (e * Z + 5 * t) % b == (f * W + z) % a == 0
                i = ((-e * Z - 5 * t) // b) % (5 * a)
                k = ((-f * W - z) // a) % b
                if gcd(i, 5 * a) != 1 or gcd(k, b) != 1:
                    continue
                P, M, T = hj(5 * a, i)[::-1], hj(C, t), hj(b, k)
                if len(P + M + T) <= 4:
                    yield a, b, e, P, M, T


def specialize(row, Z, W):
    a, b, e, P, M, T = row
    U, C, V = K(P), K(M), K(T)
    i, k = K(P[:-1]) if P else 0, K(T[1:]) if T else 0
    t, z = (K(M[1:]), K(M[:-1])) if M else (0, 0)
    A, left = divmod(e * a * Z + i * C + U * t, U * C)
    B, right = divmod((6 // e) * b * W + k * C + V * z, V * C)
    assert left == right == 0
    return P + (A,) + M + (B,) + T


SMALL = [q for q in range(2, 101) if all(q % i for i in range(2, q))]


def parts(x):
    """Split off small primes; one unsplit tail in the model."""
    factors = []
    for q in SMALL:
        while x % q == 0:
            x //= q
            factors.append(q)
    if x > 1:
        factors.append(x)
    return factors


def splits(x, y):
    ds = {1}
    for f in parts(x) + parts(y):
        ds |= {d * f for d in ds}
    return ds


def main():
    rows = sorted(words(False))
    assert rows == sorted(words(True))
    for a, b, e, P, M, T in rows:
        print((a, b, e), P, M, T, 2 + len(P + M + T))
    m = prod(SMALL) ** 8
    W = profile(m, True) + 13 * m
    Z = profile(m, False) + (W + 7) * m
    p = 6 * Z * W - 5
    pool = set()
    for X, Y in ((Z, W), (W, Z)):
        for row in rows:
            w = specialize(row, X, Y)
            for digits in (w, w[::-1]):
                q = K(digits[1:])
                assert K(digits) == p and hj(p, q) == digits
                pool.add(q)
    print('specialized labels', len(pool))

    # Keep every divisor in the model except constants and multiples of ZW.
    todo = [h * q for q in (Z, W) for h in (1, 2, 3, 6)]
    seen, lengths, excluded = set(todo), Counter(), set()
    while todo:
        q = todo.pop()
        w = hj(p, q)
        assert 4 <= len(w) <= 6 and q in pool
        lengths[len(w)] += 1
        arrivals = {K(w[:-1])}
        for j in range(1, len(w)):
            prefix = K(w[:j])
            assert q * prefix == K(w[1:j]) * p + K(w[j+1:])
            arrivals.update(splits(q, prefix))
        for d in arrivals:
            if d in seen or not 1 < d < p:
                continue
            length = len(hj(p, d))
            if length > 6:
                continue
            if d % (Z * W) == 0:
                excluded.add(('ZW', d // (Z * W), length))
            elif all(f <= 100 for f in parts(d)):
                excluded.add(('constant', d, length))
            else:
                todo.append(d)
                seen.add(d)
    print('reached', len(seen), sorted(lengths.items()))
    print('excluded short arrivals (kind, multiplier, length)', sorted(excluded))


if __name__ == '__main__':
    main()
