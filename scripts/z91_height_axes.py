"""Probe exactly the two proposed simultaneous projection bounds; not an ES census."""
from ast import literal_eval
from math import gcd, isqrt
from pathlib import Path
from sympy import divisors, factorint, isprime


def reps(p, d):
    n = d*p+1
    pairs = []
    for y in range(isqrt(n//d)+1):
        x = isqrt(n-d*y*y)
        if x*x+d*y*y == n:
            pairs.append((x, y))
    return pairs


def test(p):
    k = (p+3)//4
    b = 3*k-2
    if any(q % 3 != 1 for q in factorint(b)):
        return
    assert p % 24 == 1 and all(q % 3 == 1 for q in factorint(k))
    xs, ys = [], []
    for d in (1, 2, 3):
        pts = reps(p, d)
        xs.append(min(x for x, _ in pts))
        ys.append(min(y for _, y in pts))
    rows = [(k+2*d)//3 for d in divisors(p*k*k)]
    cols = [(b+2*e)//3 for e in divisors(b*b) if e < b]
    assert b in rows and k in cols and max(rows) <= 2*p**3
    off = []
    for h in rows:
        for x in cols:
            g = 4*x*h-p*h-x
            u = g//gcd(g, p*x*h)
            if h == b or x == k:
                assert u == 2
            else:
                off.append(u)
    pressure = (1+ys[0]**2+ys[1]**2)*(1+ys[0]**2+ys[2]**2)
    print(p, 'min-x', *xs, 'min-y', *ys, 'aligned axis test', max(xs)**4 <= p,
          'product test', pressure**2 <= p, 'off', len(off), 'off<=2', sum(u <= 2 for u in off))


if __name__ == '__main__':
    line, = [s for s in Path('scripts/z68_u7f_relsearch.py').read_text().splitlines() if s.startswith('allfail=')]
    ns = literal_eval(line.split('=', 1)[1])
    assert len(ns) == 43 and max(ns) <= 10**6
    for n in ns:
        test(n)
    p = 17901241
    k, b = (p+3)//4, (3*p+1)//4
    assert isprime(p) and k == 43*199*523 and b == 37*362863
    assert all(q % 3 == 1 and isprime(q) for q in (43, 199, 523, 37, 362863))
    x, h = (b+2*37)//3, (k+2*43*p)//3
    assert 4*x*h-p*h-x == 2*p*1423 and h % 1423 == 0
    assert (x, h) == (4475335, 514660679)
