"""Full unpaid-shell switching, then independent small-T record protection.

Usage: scripts/z102_record_jump.py /path/to/compiled/z102_record_all
See notes/z102/RECORD.md §§7–9. No assumed absence of either ES type.
"""
from fractions import Fraction
from math import gcd
from subprocess import check_output
import sys

from sympy import divisors, isprime


def shell(p, t):
    n = p*p + 4*t
    return [j for j in divisors(n) if j % 4 == 3 and j*j <= n]


def exits(p, j):
    x = (p+j)//4
    assert x < p and j == 4*x-p
    return [(kind, int(r)) for r in divisors(x*x)
            for kind, a in [('I', p), ('II', 1)] if (r+a*x) % j == 0]


def blockers(p, t, j, d):
    x = (p+j)//4
    y = (p*x+t)//j
    assert j*y == p*x+t and x % d == y % d == 0 and d in (1, t)
    assert pow(t, p//2, p) == p-1 and x*y % t == 0 and t < p
    for s in range(1, t if d == 1 else 2*t):
        if pow(s, p//2, p) != p-1:
            continue
        for k in shell(p, s):
            u = (p+k)//4
            v = (p*u+s)//k
            for e in divisors(gcd(u, v)):
                if v*d <= y*e and s*e*x*y < t*d*u*v:
                    yield s, k, e


def path(engine, p):
    assert isprime(p)
    old_gap, old_y = 4, 0
    for row in check_output([engine, str(p)], text=True).splitlines():
        x, y, d, n = map(int, row.split())
        assert 0 < x < y and pow(x*y, p//2, p) == p-1 and d % p
        assert 4*d*x*y-p*(x+y) == n > 0
        gap = Fraction(n, x*y)
        assert gap <= old_gap and y > old_y
        old_gap, old_y = gap, y
        yield d*n, 4*d*x-p, d, (p*d*x*y % n == 0)


def audit(engine, p):
    rows = list(path(engine, p))
    unpaid = {t for t, j, d, paid in rows if not paid}
    common = unpaid & {t for t, j, d, paid in rows if paid}
    pairs = [(t, j) for t in sorted(unpaid) for j in shell(p, t)]
    print(p, 'rows/paid/shells/labels', len(rows), sum(row[-1] for row in rows),
          len(unpaid), len(pairs), 'common', sorted(common))
    hits = []
    for t, j in pairs:
        slots = exits(p, j)
        if slots:
            print('T j exits', t, j, slots)
            hits.append((t, j))
    print('source indices', [i for i, (t, j, d, paid) in enumerate(rows, 1)
                             if not paid and any(T == t for T, _ in hits)])
    if p == 242617369:
        assert common == {642, 146}
        for t, j in [(146, 2087391), (642, 13430207)]:
            assert (t, j, t, True) in rows
            for d in (1, t):
                b = list(blockers(p, t, j, d))
                print('T j d blocker-count', t, j, d, len(b))
                assert bool(b) == (d == 1)


if __name__ == '__main__':
    for prime in (2521, 5209, 242617369):
        audit(sys.argv[1], prime)
