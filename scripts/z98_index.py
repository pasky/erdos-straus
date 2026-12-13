"""Inverse rows at a fixed prime: peel rows with a route to a diagonal."""
from math import gcd


def graph(p, rule):
    neg = {i for i in range(1, p) if pow(i, p//2, p) == p-1}
    vertices = {}
    for x in sorted(neg):
        y = pow(x, -1, p)
        if x >= y:
            continue
        g = (x*y-1)//p
        d = gcd(g, x+1)
        h = g//d
        if h == 1:
            continue
        if rule == 'crt':
            marks = {(-(x+1)//d * pow(p, -1, h)) % h}
        elif rule == 'ends':
            marks = {1, h-1, x % h, -x % h}
        else:
            assert rule == 'all'
            marks = range(1, h)
        targets = set()
        for i in marks:
            b, a = divmod(p*i*d, x)
            assert a == x*(y*i % h)//h and b == y*i//h
            assert (a in neg) != (b in neg) and 0 < a < x and 0 < b < y
            m = a if a in neg else b
            targets.add(min(m, pow(m, -1, p)))
        vertices[x] = targets
    return vertices


def core(vertices):
    while True:
        keep = {x:v for x,v in vertices.items() if v <= vertices.keys()}
        if len(keep) == len(vertices):
            return keep
        vertices = keep


def egypt(k, p):
    # Complete sorted-denominator test for tiny controls only.
    for x in range(p//k+1, 3*p//k+1):
        n, d = k*x-p, p*x
        for y in range(max(x, d//n+1), 2*d//n+1):
            z, r = divmod(d*y, n*y-d)
            if not r and z >= y:
                return (x, y, z)
    return None


if __name__ == '__main__':
    for p in (11, 17, 131, 241):
        print('control', p, egypt(4, p), egypt(8, p))
    for p in (17, 41, 73, 193, 241, 409, 577, 2521, 3361):
        print('all', p, len(core(graph(p, 'all'))))
    for p in (73, 193, 409, 577, 2521, 3361, 5569, 21841):
        print(p, *(len(core(graph(p,rule))) for rule in ('crt','ends')))
