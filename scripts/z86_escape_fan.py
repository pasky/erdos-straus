"""Finite-core checks for unbounded dyadic fans (z86 ESCAPE §§2-3)."""
from collections import deque
from fractions import Fraction
from math import gcd

from z86_escape import PANEL, check, div, prove


def seeds(p):
    assert p % 24 == 1
    x = (p+3)//4
    y = (p*x+2)//3
    z = (p*x*y+1)//2
    w = z*p*x*y
    assert sum(Fraction(1, i) for i in (x, y, z, w)) == Fraction(4, p)
    return [p, x, y, z, w]


def exit_at(p, x):
    if x > 2*p**4:
        return None
    a, b = 4*x-p, p*x
    g = gcd(a, b)
    a, b = a//g, b//g
    for d in div(b*b):
        if d > b:
            break
        if (d+b) % a == 0:
            return check(p, (x, (d+b)//a, (b+b*b//d)//a))
    return None


def fan(p, starts):
    cap = p**7
    prev = dict.fromkeys(starts)
    todo = deque(starts)
    max_t = 0
    while todo:
        x = todo.popleft()
        hit = exit_at(p, x)
        if hit:
            path = [x]
            while prev[path[-1]]:
                path.append(prev[path[-1]])
            return 'hit', path[::-1], hit
        # If x -> y with y <= p*cap then m < 4*y/p <= 4*cap.
        for t in range(1, (4*cap).bit_length()):
            m = 1+(1 << t)
            for a, b in [(m*p*x, 4*x-p), (p*x, 4*x-m*p)]:
                if b <= 0 or a % b:
                    continue
                y = a//b
                if y in prev or y > cap*gcd(y, p):
                    continue
                assert 4*x*y == p*(y+m*x) or 4*x*y == p*(x+m*y)
                todo.append(y)
                prev[y] = x
                max_t = max(max_t, t)
    return 'closed', len(prev), 'largest discovery exponent', max_t


if __name__ == '__main__':
    for p in PANEL:
        prove(p)
        starts = seeds(p) if p % 24 == 1 else [p]
        print(p, 'joint' if len(starts) > 1 else 'p-only', fan(p, starts), flush=True)
