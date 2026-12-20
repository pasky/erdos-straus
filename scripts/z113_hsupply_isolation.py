"""Certify isolation in the union of ALL odd positive-price pivot orbits (§13)."""

from collections import Counter
from math import gcd, isqrt

from z113_hsupply_slots import factor


P = 101641
ROOT = (16, 335, 128, 1, 27, 13)


def centers(p):
    # p/4 < b = a F J d < p. No bounds on other variables needed.
    divisors = [[] for _ in range(p)]
    for i in range(1, p):
        for n in range(i, p, i):
            divisors[n].append(i)
    for b in range(p // 4 + 1, p):
        k = 4 * b - p
        for d in divisors[b]:
            if not d % 2:
                continue
            for a in divisors[b // d]:
                n = b // (d * a)
                for J in divisors[n]:
                    t, rem = divmod(4 * a * a * J + d, k)
                    if rem or t % p == 0 or gcd(t, J) != 1:
                        continue
                    F = n // J
                    c = F * t * d - a
                    if c < a or gcd(a, c) != 1 or c % p == 0:
                        continue
                    assert t % 2 and 4 * a * c * J == p * t + d
                    assert gcd(a * c * F * J * t * d, p) == gcd(a * c, F * t) == 1
                    yield a, c, J, F, t, d


def v2(n):
    return (n & -n).bit_length() - 1


def key(n):
    """The v2 and the odd squarefree kernel, via trial division."""
    v = v2(n)
    u = n >> v
    for q, e in factor(u).items():
        u //= q ** (e - e % 2)
    return v, u


def invariants(row):
    a, c, J, F, t, d = row
    slots = [v2(x) for x in (a*F*J, c*F*J, a*c*J)]
    labels = [key(x) for x in (a, c, F)]
    return slots, labels


def main():
    assert factor(P) == {P: 1}
    rows = list(centers(P))
    assert len(set(rows)) == len(rows)
    print('centers, paying:', len(rows), sum(min(v[-2:]) == 1 for v in rows))
    rows.remove(ROOT)
    slots, labels = invariants(ROOT)
    assert len(set(labels)) == 3 and min(ROOT[-2:]) > 1
    print('isolated slot valuations, label keys:', slots, labels)
    powers, hits = Counter(), Counter()
    for row in rows:
        other, keys = invariants(row)
        assert set(slots).isdisjoint(other)
        match = len(set(labels).intersection(keys))
        assert match < 2
        for x in ROOT[:2] + (ROOT[3],):
            for y in row[:2] + (row[3],):
                assert (key(x) == key(y)) == (v2(x) == v2(y) and isqrt(x*y)**2 == x*y)
        powers.update(other)
        hits[match] += 1
    print('other slot valuations:', sorted(powers.items()))
    print('number of common keys:', sorted(hits.items()))


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('run without -O')
    main()
