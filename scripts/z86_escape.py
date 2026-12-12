"""Retain failed reverse divisibilities (z86 ESCAPE §1). Run from repo root."""
from collections import deque
from fractions import Fraction
from functools import lru_cache
from pathlib import Path

from z85_descent import factor, prove


HARD = [322030801] + list(map(int, Path(
    'data/z84/egypt_descent/hard_primes_18.txt').read_text().split())) + [
    183783601, 2238327841, 4367159449, 113035442521, 3153419441929,
    3189177846574333650961]
BARREN = [1321, 6121, 12241, 14281, 17041, 19801, 27361, 43321, 61561,
          72481, 92041, 101641, 104161, 160441]
CLOSED = [229849, 3354649, 4681609]
PANEL = HARD + BARREN + CLOSED + [193, 66529, 1590284203561, 6955940568721]


@lru_cache(maxsize=16384)
def div(n):
    ds = [1]
    for r, k in factor(n).items():
        ds = [d*r**j for j in range(k+1) for d in ds]
    return sorted(ds)


def chi(p, x):
    assert x % p
    return 1 if pow(x, (p-1)//2, p) == 1 else -1


def first(p):
    return next(i for i in range(2, p) if chi(p, i) < 0)


def check(p, xyz):
    assert min(xyz) > 0 and sum(Fraction(1, x) for x in xyz) == Fraction(4, p)
    return xyz


def word(p, u, v, t):
    assert p == t*u*v-u-v
    if t % 4 == 0:
        return check(p, (u*v*t//4, p*v*t//4, p*u*t//4))
    for a, b in ((u, v), (v, u)):
        if a % 4 == 0:
            d = a//4
            return check(p, (d*(t*b-1), p*t*d, p*t*d*(t*b-1)))
        if (t*b-1) % 4 == 0:
            m = (t*b-1)//4
            return check(p, (m*a, m*a*(t*a-1), p*m*(t*a-1)))
    raise AssertionError('missing slot')


def carry(p, x):
    if chi(p, x) > 0:
        return False
    a, b = -p % x, -pow(p, -1, x) % x
    h = (a*b-1)//x
    return not h or ((p+a)//x % h == 0 and chi(p, h) > 0)


def explore(p, roots):
    todo = deque(roots)
    prev = dict.fromkeys(roots)
    while todo:
        y = todo.popleft()
        for a in div(p+y):
            if a >= p or chi(p, a*y) > 0:
                continue
            b = (p+y)//a
            f = -b % y or y
            z = a*f
            if f == 1:
                path = [y]
                while prev[path[-1]]:
                    path.append(prev[path[-1]])
                return ('hit', path[::-1], a, b, word(p, a, y, (b+1)//y))
            if z < p and z not in prev and chi(p, f) > 0:
                assert (p+z) % y == 0 and chi(p, z*y) < 0
                todo.append(z)
                prev[z] = y
    return ('closed', len(prev), 'carry stops', [x for x in prev if carry(p, x)])


if __name__ == '__main__':
    for p in PANEL:
        prove(p)
        q = first(p)
        d = div(p-1)
        from_q = explore(p, [q])
        from_d = explore(p, d)
        print(p, 'q', q, from_q, 'p-1', from_d, flush=True)
        if from_q[0] == from_d[0] == 'closed':
            print('joint', p, explore(p, [q]+d))
