"""Finite illustrations for notes/z126/SYZYGY.md §1. No asymptotic inputs."""

from fractions import Fraction as F
from math import gcd, isqrt


def prime_powers(n):
    """Return the lists [q, ..., q**v] by trial division."""
    assert 1 <= n < 10**14
    d = 2
    while d * d <= n:
        if n % d == 0:
            powers = []
            while n % d == 0:
                n //= d
                powers.append(d if not powers else powers[-1] * d)
            yield powers
        d += 1 if d == 2 else 2
    if n > 1:
        yield [n]


def splits(n):
    """Ordered coprime x,y with xy | n (both axes, including 1)."""
    pairs = [(1, 1)]
    for powers in prime_powers(n):
        assert len(pairs) * (1 + 2 * len(powers)) < 100_000
        pairs = [(a*x, b*y) for a, b in pairs
                 for x, y in [(1, 1)] + [(q, 1) for q in powers] + [(1, q) for q in powers]]
    return pairs


def row(*slots):
    return tuple(sorted(slots))


def owners(p, u):
    assert all(p % i for i in range(2, isqrt(p) + 1))
    v = pow(4*u, -1, p)
    z = p*u*v
    roots = set()
    for w in (u, v):
        assert pow(w, p // 2, p) == p-1
        x = w * ((p + 4*w-1) // (4*w))
        debt = F(4, p) - F(1, x) - F(1, z)
        assert debt.numerator == 2
        roots.add(row(F(1, x), F(1, z), debt))
    assert len(roots) == 2
    return roots


def neighborhood(p, roots, cap):
    """All rows meeting a root on any denominator or level (including roots)."""
    assert p % 4 == 1 and 1 <= cap < p  # hypotheses of (1a)
    levels = {(F(4, p)-t).numerator for r in roots for t in r}
    denoms = {t.denominator for r in roots for t in r}
    matches = set()
    for j in range(1, cap+1):
        choices = denoms.copy()
        for m in levels:
            if (m+j) % 4 == 0:
                choices.update(((m+j*p)//4, p*((m+j)//4), p*((p*m+j)//4)))
        for z in choices:
            if gcd(j, z) > 1 or 4*z <= j*p:
                continue
            first = F(j, z)
            residual = F(4, p) - first
            m, n = residual.numerator, residual.denominator
            if z not in denoms and m not in levels:
                continue
            for x, y in splits(n):
                for h in range(1, (cap if j == 1 else 1)+1):
                    if (h*x+y) % m:
                        continue
                    g = (n//(x*y)) * ((h*x+y)//m)
                    if gcd(g*y, h) > 1:
                        continue
                    r = row(first, F(1, g*x), F(h, g*y))
                    assert sum(r) == F(4, p)
                    matches.add(r)
    assert roots <= matches
    return sorted(levels), matches - roots


def cost(r):
    return max(t.numerator for t in r)


if __name__ == '__main__':
    for p, u, cap in ((7681, 153, 2), (180289, 7241, 10)):
        roots = owners(p, u)
        levels, others = neighborhood(p, roots, cap)
        print(p, 'levels:', levels, 'extra rows by cost:', sorted(map(cost, others)))
        assert all(cost(r) > 1 for r in others)
        if p == 180289:
            assert p == 4*3*16390 - 1 - 16390  # ★
            assert min(map(cost, others)) == 10
            for r in sorted(others):
                print(' '.join(map(str, r)))
            paid = row(F(1, 133193772203250), F(1, 738779250), F(1, 45075))
            pivot = row(F(2, 90145), F(1, 8126571750), F(1, 133193772203250))
            assert sum(paid) == sum(pivot) == F(4, p)
            assert set(paid) & set(pivot)
            assert (F(4, p) - F(2, 90145)).numerator == 2
            assert any((F(4, p)-t).numerator == 2 for r in others for t in r)
