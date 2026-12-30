"""Finite illustration in notes/z133/BYPASS.md §7, not an asymptotic test."""

from math import gcd, isqrt


P, F, G = 5_806_081, 23, 31


def prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n) + 1))


def divisors(n):
    return (d for d in range(1, n + 1) if n % d == 0)


def et_hits(p, limit):
    # z78 WILD_ES §6. Ordered pairs/triples include both orientations.
    for k in range(1, (limit + 1) // 4 + 1):
        m = 4 * k
        for a in divisors(k):
            b = k // a
            if m <= limit:
                for f in divisors(4 * a * a * b + 1):
                    if (p + f) % m == 0:
                        yield m, 'I1', (a, b, f)
                for e in divisors(a + b):
                    if (p * e + 1) % m == 0:
                        yield m, 'I4', (a, b, e)
                    if (p + e) % m == 0:
                        yield m, 'II1', (a, b, e)
            for c in divisors(b):
                d = b // c
                if (p + 4 * a * a * d) % (m - 1) == 0:
                    yield m - 1, 'II2', (a, c, d)
                # Relabel (a,c,d) as the three variables of each even row.
                if m > limit or gcd(4 * a * c, d) != 1:
                    continue
                if (p + d) % (4 * a * c) == 0:
                    if (a * p + c) % d == 0:
                        yield m, 'I2', (a, c, d)
                    if (p * p + 4 * a * a * c) % d == 0:
                        yield m, 'I3', (a, c, d)
                if (p + 4 * a * a * c + d) % m == 0:
                    yield m, 'II3', (a, c, d)


def negative(n):
    return pow(n, (P - 1) // 2, P) == P - 1


def short_hj(a):
    """Return the ceiling word of P/a if it terminates within three steps."""
    n, d = P, a
    word = []
    for _ in range(3):
        digit = -(-n // d)
        word.append(digit)
        n, d = d, digit * d - n
        if d == 0:
            return word
    return None


def main():
    if not all(map(prime, (P, F, G))) or P % 840 != 1 or P <= 2 * G**2:
        raise ValueError('prime or size condition')
    if F % 24 != 23 or G % 8 != 7 or (3 * P + 2) % F or (P + 2) % G:
        raise ValueError('endpoint congruences')
    print(f'p={P} f={F} g={G}: primes, size and congruences OK')

    hits = sorted(et_hits(P, G))
    if hits[0][0] != F or (F, 'II2', (2, 3, 1)) not in hits:
        raise ValueError(hits)
    if (G, 'II2', (2, 1, 4)) not in hits:
        raise ValueError('missing forced g hit')
    print('ET through g:', hits)

    for n in range(2, G):
        for u in divisors(n + 1):
            if (P + u) % n == 0 and negative(n):
                raise ValueError(('D', n, u))
    for x in range(1, G):
        for y in range(1, G):
            n = x * y
            if n > 1 and gcd(x, y) == 1 and (P + x + y) % n == 0 and negative(n):
                raise ValueError(('P', x, y))
    print('Negative D/P hits below g: none')

    # Independently enumerate the two minima directly from their definitions.
    heights, integers = [], []
    for u in range(1, G + 1):
        for v in range(1, G + 1):
            if gcd(u, v) != 1:
                continue
            a = u * pow(v, -1, P) % P
            word = short_hj(a) if negative(a) else None
            if word:
                heights.append((max(u, v), u, v))
                if v == 1 and len(word) == 3 and min(word) >= 2:
                    integers.append((a, word))
    if min(heights)[0] != G or min(integers) != (G, [187293, 16, 2]):
        raise ValueError((heights, integers))
    print('J witnesses (height,U,V):', heights)
    print('A_min and word:', min(integers))
    print(f'H_ES={hits[0][0]} J={min(heights)[0]} A_min={min(integers)[0]}')


if __name__ == '__main__':
    main()
