"""Descending ranks on failed orientations, z86 ESCAPE R2. Run from repo root."""
from collections import deque
from functools import lru_cache
from math import isqrt

from z86_escape import PANEL, CLOSED, first, chi, div, word, prove, factor
from z86_escape_fan import exit_at

NEAR = [40013**2-840, 40013**2+840]
STRESS = [322030801, *CLOSED, *NEAR, 13784401, 27720001, 2521, 21841]


@lru_cache(maxsize=16384)
def stop(p, y):
    if y % 4 == 3:
        for face, x in [('window', (p+y)//4), ('static', p*((y+1)//4)),
                        ('dual', p*((p*y+1)//4))]:
            hit = exit_at(p, x)
            if hit:
                return face, y, hit
    return None


def state(p, y, a):
    b, rem = divmod(p+y, a)
    assert not rem and 1 <= y < p and chi(p, a*y) == -1
    t = b//y+1
    f = t*y-b
    assert 1 <= f <= y and p == t*y*a-f*a-y
    return t, f


def run(p, seed, rank, mode):
    queue = deque([(seed, rank, [])])
    best = {seed: rank}
    count = 0
    while queue:
        y, bound, path = queue.popleft()
        count += 1
        if mode != 'words' and (s := stop(p, y)):
            return count, path, s
        for a in div(p+y):
            if a >= p or chi(p, a*y) > 0:
                continue
            t, f = state(p, y, a)
            if t >= bound:
                continue
            if f == 1:
                return count, path, ('word', y, a, t, word(p, y, a, t))
            if t <= 1:
                continue
            for d in div(f):
                if mode == 'whole' and d != f:
                    continue
                if mode == 'proper' and d == 1:
                    continue
                z = a*d
                if z >= p or chi(p, d) < 0 or best.get(z, 0) >= t:
                    continue
                queue.append((z, t, path+[(y, a, t, f, d)]))
                best[z] = t
    return count, 'closed'


def repair(p):
    y, a = first(p), 1
    path = []
    while True:
        t, f = state(p, y, a)
        if f == 1:
            return path, ('word', y, a, t, word(p, y, a, t))
        if t == 1:
            return path, ('floor', y, a, t, f)
        r = next((r for r in div(y) if chi(p, r) == chi(p, f)), None)
        if r is None or a*f >= p:
            return path, ('blocked', y, a, t, f, r)
        u, _ = state(p, a*f, y//r)
        assert u == (r*(a*t-1))//(a*f)+1
        if u >= t:
            return path, ('rank', y, a, t, f, r)
        path.append((y, a, t, f, r))
        y, a = a*f, y//r


def square(p):
    y = first(p)
    path = []
    while 10*y < p:
        u = isqrt(p//y+2)+1
        z = u*u*y-p
        assert 2*y < z < p and chi(p, z) < 0
        assert state(p, z, 1)[0] < state(p, y, 1)[0]
        assert not stop(p, z)
        assert all(state(p, z, a)[1] > 1 for a in div(u*u) if chi(p, a) > 0)
        path.append((u, z))
        y = z
    return path


if __name__ == '__main__':
    for p in dict.fromkeys(PANEL+STRESS):
        prove(p)
        if p == 13784401:
            fs = factor(p+65*31)
            assert all(chi(p, r) == 1 for r in fs)
            print(p, 'fourth-row obstruction', fs)
        q = first(p)
        for m in ['whole', 'proper', 'all', 'words']:
            print(p, m, run(p, q, p+2, m), flush=True)
        if p in STRESS:
            print(p, 'repair', repair(p))
            path = square(p)
            print(p, 'square', path, run(p, path[0][1], state(p, q, 1)[0], 'all'), flush=True)
