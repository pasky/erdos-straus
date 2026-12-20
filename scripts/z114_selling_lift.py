"""Recover actual cyclic neighbours for the plane moves, using integer arithmetic only."""
from math import gcd, isqrt
from pathlib import Path


def egcd(a, b):
    if not b:
        return abs(a), (1 if a > 0 else -1), 0
    g, x, y = egcd(b, a % b)
    return g, y, x - a // b * y


def dot(x, y):
    return sum(a*b for a, b in zip(x, y))


def add(x, y, k=1):
    return [a+k*b for a, b in zip(x, y)]


def times(x, k):
    return [v*k for v in x]


def inner(G, x, y):
    return dot(x, [dot(row, y) for row in G])


def determinant(x, y, w):
    return sum(x[i]*(y[i-2]*w[i-1]-w[i-2]*y[i-1]) for i in range(3))


def reduced(G, n):
    h, k, l = n
    g, a, b = egcd(h, k)
    if g:
        one, c, d = egcd(g, l)
        assert one == 1
        x = [k//g, -h//g, 0]
        y = [l*a, l*b, -g]
        w = [a*c, b*c, d]
    else:
        x, y, w = [1, 0, 0], [0, 1, 0], [0, 0, l]
    assert [dot(n, v) for v in (x, y, w)] == [0, 0, 1]
    while True:
        A, B, C = inner(G, x, x), inner(G, y, y), inner(G, x, y)
        if A > B:
            x, y = y, x
        elif 2*abs(C) > A:
            y = add(y, x, -((C+A//2)//A))
        else:
            break
    assert abs(determinant(x, y, w)) == 1
    return x, y, w, A, B, C


def unkey(k):
    _, text = k.split(':')
    a, b, c, u, v, w = map(int, text.replace(';', ',').split(','))
    return [[a, -w, -v], [-w, b, -u], [-v, -u, c]]


def lift(p, q, G, n, mark):
    a, b, k, f, g, c = mark
    target = [[a, -k, f], [-k, b, g], [f, g, c]]
    x, y, w, A, B, C = reduced(G, n)
    assert A*B-C*C == q == a*b-k*k
    Fx, Fy = inner(G, x, w), inner(G, y, w)
    F = add(times(x, B*Fx-C*Fy), y, A*Fy-C*Fx)
    assert determinant(*target) == determinant(*G) == p
    for z in range(1, isqrt(q)+1):
        bound = isqrt(A*a*z*z//q)
        for j in range(-bound, bound+1):
            v = A*a*z*z - q*j*j
            s = isqrt(v)
            if s*s != v:
                continue
            for u in (-s, s):
                if (u-C*j) % A:
                    continue
                i = (u-C*j)//A
                col1 = add(times(x, i), y, j)
                for orient in (1, -1):
                    y1 = orient*(-C*i-B*j)-k*i
                    y2 = orient*(A*i+C*j)-k*j
                    if y1 % a or y2 % a:
                        continue
                    col2 = add(times(x, y1//a), y, y2//a)
                    V = add(times(col1, b*f+k*g), col2, k*f+a*g)
                    V = add(V, F, -z)
                    if any(d % q for d in V):
                        continue
                    col3 = add(times(w, z), [d//q for d in V])
                    cols = [col1, col2, col3]
                    assert abs(determinant(*cols)) == z**3
                    assert gcd(z, *sum(cols, [])) == 1
                    for t in range(3):
                        for r in range(3):
                            assert inner(G, cols[t], cols[r]) == z*z*target[t][r]
                        assert dot(n, cols[t]) == (z if t == 2 else 0)
                    # z times the inverse map is integral too: elementary divisors 1,z,z².
                    minors = [X[i]*Y[j]-X[j]*Y[i] for X in cols for Y in cols
                              for i in range(3) for j in range(3)]
                    assert gcd(*minors) == z
                    return z, cols
    raise AssertionError((p, q, G, n, mark))


def support(p, key):
    G = unkey(key)
    assert determinant(*G) == p
    (a, w, v), (_, b, u), (_, _, c) = G
    x, y, z = (isqrt(j) for j in (a, b, c))
    out = set()
    for i in range(-x, x+1):
        for j in range(-y, y+1):
            for k in range(-z, z+1):
                if gcd(i, j, k) != 1:
                    continue
                q = ((b*c-u*u)*i*i+(a*c-v*v)*j*j+(a*b-w*w)*k*k
                     + 2*((u*v-c*w)*i*j+(w*u-b*v)*i*k+(w*v-a*u)*j*k))
                if q < p:
                    out.add(q)
    return out


def main():
    print('p src q z numerator_columns dst')
    for line in Path('data/z114/selling/planes.txt').read_text().splitlines():
        kind, p, rest = line.split(' ', 2)
        if kind != 'move':
            continue
        src, q, *items, dst = rest.split()
        p, q = int(p), int(q)
        ns = list(map(int, items))
        z, cols = lift(p, q, unkey(src), ns[:3], ns[3:])
        print(p, src, q, z, ';'.join(','.join(map(str, col)) for col in cols), dst)
    # A specific lower-price class need not be reachable by the q<p rule.
    src, dst = '39:9,84,104;35,3,1', '2:3,55,406;0,1,1'
    left, right = support(66529, src), support(66529, dst)
    assert left and right and not (left & right)
    print('disjoint', 66529, src, len(left), dst, len(right))


if __name__ == '__main__':
    main()
