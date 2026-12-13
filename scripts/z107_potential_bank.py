"""Finite pressure on the 2/p source bank. Input: compiled scripts/z93_direct_donors.cpp."""
from math import gcd, lcm, isqrt
from subprocess import check_output
import sys


def triples(p, binary):
    assert p % 8 == 1 and p >= 17 and all(p % q for q in range(2, isqrt(p) + 1))
    rows = sorted({tuple(map(int, x.split())) for x in check_output([binary, str(p)]).splitlines()})
    for x, y, z in rows:
        assert 0 < x <= y <= z and 2*x*y*z == p*(x*y + x*z + y*z)
        assert sum(u % 2 for u in (x, y, z)) in (0, 1)
    return rows


def check(p, binary):
    rows = triples(p, binary)
    bad = [v for v in rows if sum(v) % 2]
    goals = [tuple(x//2 for x in v) for v in rows if not sum(v) % 2]
    sources = {lcm(*v): v for v in bad}
    targets = {lcm(*v): v for v in goals}
    bank = lcm(*sources)
    even = {x//2 for v in bad for x in v if x % 2 == 0}
    price, a, b = min((b//gcd(a, b), a, b) for a in sources for b in targets)
    overlap = max(sum(x in even for x in v) for v in goals)
    print(p, 'rows', len(bad), len(goals), 'lcm', len(sources), len(targets), 'price', price,
          'overlap', overlap, 'global', sum(bank % t == 0 for t in targets))
    if price > 1:
        print(' nearest', a, sources[a], b, targets[b])
        _, a, c, b = min((lcm(a, c)//b, a, c, b) for a in sources for c in sources if a < c
                          for b in targets if lcm(a, c) % b == 0)
        print(' pair', a, sources[a], c, sources[c], '->', b, targets[b])


if __name__ == '__main__':
    for n in (73, 193, 409, 577, 2521, 3361, 59929, 120121, 285121, 876481):
        check(n, sys.argv[1])
