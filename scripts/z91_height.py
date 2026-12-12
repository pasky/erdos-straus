"""Finite stress of the simultaneous-squarefree step. No ES census."""
from pathlib import Path
from math import gcd, isqrt
from sympy import divisors, factorint, jacobi_symbol


def screen(name):
    path = Path('data/z58/screens') / (name + '.txt')
    return [int(s.split()[0]) for s in path.read_text().splitlines() if s and not s.startswith('#')]


def witness(n, t, k, typ):
    reps = {}
    for a in divisors(k):
        if (-a) % t in reps:
            b = reps[(-a) % t]
            g = gcd(a, b)
            a, b = a//g, b//g
            h, c = k//(a*b), (a+b)//t
            assert k == a*b*h and a+b == c*t
            if typ == 'II':
                x, y, z = k, n*h*c*a, n*h*c*b
            else:
                x, y, z = a*h*c, b*h*c, n*k
            assert 4*x*y*z == n*(y*z+x*z+x*y)
            return True
        reps[a % t] = a
    return False


def run(n, cap):
    assert n % 4 == 1
    e = next((e for e in range(3, 500, 8) if jacobi_symbol(e, n) == -1), None)
    if e is None:
        return None
    rows = []
    for r in range(1, min(cap, isqrt((n-1)//e))+1, 2):
        if gcd(r, n) != 1:
            continue
        t = e*r*r
        a, b = (n+t)//4, (n*t+1)//4
        assert jacobi_symbol(a, n) == -1 and gcd(a*b, t) == 1
        sf = all(d == 1 for k in (a, b) for d in factorint(k).values())
        hit = witness(n, t, a, 'II') or witness(n, t, b, 'I')
        rows.append((r, sf, hit))
    return e, rows


def panel(name, ns, bound):
    totals = [0]*5
    print(name, 'r<=', bound)
    for n in ns:
        out = run(n, bound)
        if out is None:
            continue
        e, rows = out
        sf = [r for r, s, h in rows if s]
        hits = [r for r, s, h in rows if h]
        sh = [r for r, s, h in rows if s and h]
        stat = (1, len(rows), len(sf), len(hits), len(sh))
        totals = [x+y for x, y in zip(totals, stat)]
        if len(ns) <= 38:
            print('n', n, 'e', e, 'levels', len(rows), 'sf', len(sf), 'hits', hits, 'sf_hits', sh)
    print('inputs, seeds, levels, sf, hits, sf_hits', len(ns), *totals)


if __name__ == '__main__':
    panel('F1', [m*m for m in range(3, 102, 2)], 9)
    panel('F2', screen('r8_zeros_1e10'), 19)
    panel('F3', screen('composite_zeros_le8e6'), 19)
    panel('F4', screen('star_prime_zeros'), 2001)
    panel('F4 extra', screen('gstar_zeros'), 19)
    panel('controls', [241, 3361, 5101441], 19)
