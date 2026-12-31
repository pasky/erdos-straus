"""Replay the finite illustration in notes/z136/CARRY.md §5, not its asymptotic supply."""

from fractions import Fraction
from math import gcd, isqrt


K = 75252903491035716761291254612665100420455
p = K * 2**896 + 1
a, W, U = 16, 256, 4096
E, t, n = 1281281, 81997823, 4161
cofactors = (61441, 65537)


def divisors(value):
    """All positive divisors by trial division (only used on small static data)."""
    result = [1]
    r = 2
    while r * r <= value:
        previous = result.copy()
        power = 1
        while value % r == 0:
            value //= r
            power *= r
            result.extend(d * power for d in previous)
        r += 1
    if value > 1:
        result.extend(d * value for d in result.copy())
    return result


def check_slot(s, V, u, expected):
    """Check both candidates of the §2 guard, including the p-letter one."""
    m, rem = divmod(p + V, s)
    H, rem_h = divmod(s + u, 4)
    assert rem == rem_h == 0
    x = m * H
    k = 4 * x - p
    assert 0 < k < p and k == u * m + V
    assert max(s, V, H, u) ** 20 <= p and p > 300**5
    A = Fraction(u, p * H), Fraction(V, p * m * H)
    B = Fraction(u, s * m * H), Fraction(4 * V, p * s * m)
    for first, second in (A, B):
        assert Fraction(4, p) - Fraction(1, x) == first + second
        ratio = first / second
        i, j = ratio.numerator, ratio.denominator
        cost = (k // gcd(k, i + j)) ** 2 * (i * j // gcd(i * j, p * x))
        assert cost == first.numerator * second.numerator
    assert tuple(z.numerator for z in A) == expected
    price = expected[0] * expected[1]
    assert price**10 <= p and price < B[0].numerator * B[1].numerator


def check_pair(s, c):
    H = (s + 1) // 4
    m = (p + a * c) // s
    assert s % U == U - 1 and c % W == 1 and gcd(c, H) == 1
    assert H % a == 0 and (s + c) % (4 * a) == 0
    assert m % 4 == 3 and gcd(m, a * c) == 1
    assert Fraction(4, p) == (
        Fraction(1, m * H) + Fraction(1, p * H) + Fraction(c, p * m * (H // a))
    )
    check_slot(s, a * c, 1, (1, c))
    check_slot(s, a * c, c, (c, c))


def static_tests(b, H):
    s = 4 * H - 1
    assert b < 4**12 and s < p
    count = 0
    for r in range(1, 4):
        if r**12 > b:
            break
        residues = {d % s for d in divisors(r * H) if gcd(d, s) == 1}
        for multiplier in (1, p % s):
            assert residues.isdisjoint((-multiplier * d) % s for d in residues)
        count += 1
    return count


def main():
    if not __debug__:
        raise RuntimeError("Run without -O: assertions are part of the replay")
    assert K % 2 == 1 and 0 < K < 2**896  # Proth criterion
    assert pow(11, (p - 1) // 2, p) == p - 1 and p % 840 == 1
    for value in (E, t, *cofactors):
        assert all(value % d for d in range(2, isqrt(value) + 1))
    for value in (t, *cofactors):
        assert pow(-p, (value - 1) // 2, value) == 1
        sign = -1 if value == t else 1
        assert pow(value, (p - 1) // 2, p) == sign % p
        assert value % U == sign % U
    count = 0
    for f in cofactors:
        s = f * t
        check_pair(s, E)
        assert gcd((p + a * E) // s + a, E) == 1
        count += static_tests(E, (s + 1) // 4)
    assert n == 4 * a * E - t
    check_slot(t, a * E, n, (n, 1))
    for incoming, c in ((E, 769), (n, 257)):
        H = U * incoming
        assert H**3 > incoming**4
        check_pair(4 * H - 1, c)
    for b in (E, n, 769, 257):
        H = b
        while H**3 <= b**4:
            count += static_tests(b, H)
            H += b
    assert count == 377
    print(f"CARRY: {p.bit_length()}-bit Proth prime; 9 guarded slots; {count} static tests passed")


if __name__ == "__main__":
    main()
