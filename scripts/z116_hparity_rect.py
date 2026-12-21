"""Rank-one four-term expansions of 4/p. Only the normalized nonconstant ones."""
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations
from math import gcd

from z115_crtwind_switch import divs, exits, factors
from z116_hparity_real import PANEL


def rectangles(p):
    # A<=B chooses one of each row-swap pair. x=hAC, k=4x-p.
    for x in range(p//4+1, (p+1)//2+1):
        k = 4*x-p
        for C in divs(x):
            L = 4*x//C
            for R in divs(L, 2):
                D, rem = divmod(R+C, k)
                if rem or gcd(C, D) != 1:
                    continue
                v = gcd(L, R)
                A, T = R//v, L//v
                assert v % A == 0
                U = v//A
                B = T*C*D-A
                if B < A or U*T % 4:
                    continue
                assert U*A*B == C+p*D and gcd(A, B) == gcd(A*B, C*D) == 1
                yield A, B, C, D, U, T


def terms(p, e):
    A, B, C, D, U, T = e
    h = U*T//4
    return h*A*C, h*B*C, h*A*p*D, h*B*p*D


def merges(p, e):
    A, B, C, D, U, T = e
    z = terms(p, e)
    assert sum(Fraction(1, x) for x in z) == Fraction(4, p)
    assert (pow(A*B, p//2, p) == p-1) == (U % 4 == 0 or T % 4 == 0) == any(
        x % 2 == 0 for x in z)
    flags = {(0, 1): D == 1 and U % 4 == 0, (2, 3): C == 1 and U % 4 == 0,
             (0, 2): B == 1 and T % 4 == 0, (1, 3): A == 1 and T % 4 == 0}
    for i, j in combinations(range(4), 2):
        m, rem = divmod(z[i]*z[j], z[i]+z[j])
        assert (not rem) == flags.get((i, j), False)
        if not rem:
            others = [x for t, x in enumerate(z) if t not in (i, j)]
            yield ('U' if j-i == 1 else 'T'), tuple(sorted([m] + others))


def contacts(p, e, extra):
    A, B, C, D, U, T = e
    yield 'AB', A, B
    yield 'CD', C, D
    if extra:
        z = terms(p, e)
        for x in z:
            yield 'term', x
        for x, y in combinations(z, 2):
            yield 'pair', Fraction(1, x) + Fraction(1, y)


def component(p, states, extra):
    table = defaultdict(list)
    for e in states:
        for key in contacts(p, e, extra):
            table[key].append(e)
    src = 1, 1, 1, 1, p+1, 2
    seen = {src}
    front = [src]
    for e in front:
        for key in contacts(p, e, extra):
            for f in table.pop(key, ()):
                if f not in seen:
                    front.append(f)
                    seen.add(f)
    return seen


def run(p):
    assert p % 8 == 1 and list(factors(p)) == [(p, 1)]
    seq = list(rectangles(p))
    states = set(seq)
    assert len(seq) == len(states)
    assert sum(e[0] == e[1] for e in states) == 1
    S = {e: list(merges(p, e)) for e in states}
    hits = {e for e in S if S[e]}
    cnt = Counter((kind, triple) for e in S for kind, triple in S[e])
    expected = Counter()
    for triple in exits(p):
        expected['U', triple] = 1
        if sum(x % p == 0 for x in triple) == 2:
            expected['T', triple] = 2
    assert cnt == expected
    base = component(p, states, False)
    assert base == {e for e in states if e[2:4] == (1, 1)}
    assert bool(hits & base) == any(d % 4 == 3 for d in divs((p+1)//2))
    big = component(p, states, True)
    if p == 73:
        assert not (hits & big)
        for e in sorted(big):
            print('odd component', *e, 'terms', *terms(p, e))
    counts = [sum(e[i] % 4 == 0 for e in states) for i in (-2, -1)]
    counts.append(sum(e[-1] % 4 == e[-2] % 4 == 2 for e in states))
    print(p, len(states), *counts, len(hits), len(base), len(hits & base),
          len(big), len(hits & big))


if __name__ == '__main__':
    for p in sorted(PANEL + (1321, 14281)):
        run(p)
