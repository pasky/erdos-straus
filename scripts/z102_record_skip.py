"""Inverse transition and skipped-window tests; pass the §9 C++ engine path."""
from fractions import Fraction
from sys import argv
from math import isqrt

from z102_record_jump import path


def divs(n):
    return sorted(d for a in range(1, isqrt(n)+1) if n % a == 0
                  for d in {a, n//a})


def check(engine, p):
    # W(y−1), the previous record inverse slope.
    front = []
    fresh_paid = []
    for t, j, d, paid in path(engine, p):
        x = (p+j)//(4*d)
        n = t//d
        y = (p*x+n)//j
        w = Fraction(x,n)
        if not front or w > front[-1][1]:
            front.append((y, w))
            if paid:
                fresh_paid.append((x, y))

    def before(y):
        return next((w for a, w in reversed(front) if a < y), 0)

    steps = dict(front)
    cap = int(6*front[-1][1])
    assert cap < p
    counts = [0]*5
    offers = [0]*3
    end = 0
    for z in range(3, cap+1, 4):
        K = (p*z+1)//4
        if z <= 2*before(K):
            end = z
        # All positive p-units y with Z_y=z, without requiring y<p.
        band = []
        for y in divs(K):
            if 4*y <= z:
                continue
            assert pow(-p, -1, 4*y) == z
            w = before(y)
            if not 2*w < z <= 6*w:
                continue
            band.append(y)
            B = K//y
            short = [x for x in divs(B) if x < y and x*(z-w) > w*y
                     and pow(B//x, p//2, p) == p-1]
            offers[0] += len(short)
            offers[1] += sum(x+y >= z for x in short)
            offered = [x for x in short if (x+y)%z == 0]
            offers[2] += len(offered)
            assert bool(offered) == (y in steps)
            if offered:
                assert steps[y] == Fraction(z*max(offered), max(offered)+y)
                counts[2] += 1
            if y < 5*B:
                counts[3] += 1
        if not band:
            continue
        counts[0] += 1
        counts[1] += len(band)
        U = (p+z)//4
        if any((u+v)%z == 0 for u in divs(U) for v in divs(U//u)):
            counts[4] += 1
    assert end >= 3
    for z in range(end+4, 3*end+1, 4):
        y = (p*z+1)//4
        assert 2*before(y) < z <= 6*before(y) and y not in steps
    print(p, 'fresh', len(front), 'end', end, 'cap', cap,
          'levels,budgets,rises,short,II', *counts, 'offers', *offers)
    if p == 1801:
        assert fresh_paid == [(5, 114), (44, 587)]
    if p == 29761:
        assert (p+7)//4 % (2*61) == 0 and (2+61) % 7 == 0
        print(front)
        assert counts[2] == counts[4] == 0


if __name__ == '__main__':
    for prime in (1129, 1801, 2521, 5209, 29761):
        check(argv[1], prime)
