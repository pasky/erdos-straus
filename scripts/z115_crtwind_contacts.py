"""All four doubly short diagonal contacts per negative token, no rank cut.

The broad one-step screen is NOT the full component of the incidence graph.
Brute-force w intervals (not CRT enumeration); independently count marks by
nonnegative shift slots rather than by factoring a potentially large product.
"""
from collections import Counter
from math import isqrt

from z115_crtwind_flow import Chamber, twists
from z115_crtwind_layer import labels, layer
from z115_crtwind_switch import divs, factors, sf


def arms(token):
    x, z, D = token
    y, W = x+2*(z-D), x-D
    return ((x, y, W), (y, x, W), (x, 2*z, D), (y, 2*z, 2*z-D))


def type_I(p, x, t, b):
    K, g, G = t+b*b, (x+1)//4, sf(t)
    a = isqrt(t//G)
    assert 0 < b < min(x, t) and max(x, t) < p and x*t == p+b*b
    assert x%4 == K%4 == 3 and p+K == 4*g*t and t == G*a*a
    # X > w iff 4Gw >= K. Include ALL lifts, even w > K and K > p.
    for w in range((K+4*G-1)//(4*G), g*a*a+1):
        if (1+4*G*w*w)%K:
            continue
        X = (1+4*G*w*w)//K
        assert X > w and ((2*b*w)**2-a*a)%K == 0
        r, s = sorted((w, X-w))
        yield Chamber(True, X, G, r, s, g*a*a-w), w


def type_II(p, x):
    C = (x+1)//4
    for G in divs(C):
        if sf(G) != G:
            continue
        for w in range(1, C//G+1):
            if (p+4*G*w*w)%x:
                continue
            k = (p+4*G*w*w)//x
            if k > w:
                r, s = sorted((w, k-w))
                yield Chamber(False, k, G, r, s, C//G-w), w


def mark(p, c):
    I, t, G, r, s, d = c
    assert 0 < r < s and t == r+s and t%4 == 3 and d >= 0
    assert 4*G*(r*s+t*d) == (p*t+1 if I else p+t)
    for m in range(d//s+1):
        n, rem = divmod(d-m*s, r+m*t)
        if rem == 0:
            return m, n
    return None


def run(p):
    assert list(factors(p)) == [(p, 1)]
    L = list(layer(p))
    ports = {a for u in L for a in arms(u)}
    assert len(ports) == 4*len(L)
    XX = {x for x, t, b in ports} | {x for u in L for x in labels(p, u)}
    count, hit = Counter(), Counter()
    first = None
    for x, t, b in sorted(ports):
        K = t+b*b
        for c, w in type_I(p, x, t, b):
            assert c.flag(p, w).k == K
            count['I'] += 1
            point = mark(p, c)
            if point is not None:
                hit['I'] += 1
                if first is None:
                    assert point in {z for z, _, _ in c.marks(p)}
                    first = x, t, b, K, w, c.G, point
    for x in sorted(XX):
        for c, w in type_II(p, x):
            assert c.flag(p, w).x == x
            count['II'] += 1
            if mark(p, c) is not None:
                hit['II'] += 1
    print(p, 'tokens/labels', len(L), len(XX), 'I flags/hit', count['I'], hit['I'],
          'II flags/hit', count['II'], hit['II'], 'first I', first)
    if p == 13148689:
        assert not hit
        # The full graph can enter a second packet by a label collision.
        start = (4283, 1535, 11)
        path = [(3391, 2155, 1211), (5095, 1303, 359),
                (1019, 6515, 359), (4871, 1567, 1455)]
        assert start in L and not set(path).intersection(L)
        assert 10123 in labels(p, start) and 10123 in labels(p, path[0])
        for u, v in zip(path, path[1:]):
            assert v in twists(p, 5, 1, u)
        assert 1567 in labels(p, path[-1])
        c = Chamber(False, 8391, 2, 1, 8390, 195)
        assert c.flag(p, 1).x == 1567 and mark(p, c) == (0, 195)
        print('  after collision at 10123 and three 5-steps:', next(c.marks(p))[:2])
    else:
        assert hit['I']


if __name__ == '__main__':
    print('first I = (x,t,b,K,w,G,(m,n))')
    for p in (3361, 229681, 270001, 610681, 684961, 1952449, 13148689):
        run(p)
