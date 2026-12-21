"""Check explicit splice matrices, prior to using the geometry of the overlay."""

from z115_minwind_k4 import check, k4


def mul(*args):
    a, b, c, d = (1, 0, 0, 1)
    for e, f, g, h in args:
        a, b, c, d = a*e+b*g, a*f+b*h, c*e+d*g, c*f+d*h
    return a, b, c, d


def inv(x):
    a, b, c, d = x
    return d, -b, -c, a


def F(i):
    return 1, 0, 2*i, 1


def G(i):
    return 1, -2*i, 0, 1


def splice(first, second, wrapped):
    u, v, w, t = first
    U, V, W, T = second
    p = k4(*first)
    assert p == k4(*second)
    q = 4*u*v-1
    A, B = (4*v*w-1)*t-v, w*q-u
    C, D = V*(4*W*T-1)-T, (4*V*W-1)*U-W
    d, e = (p, 0, 0, 1), (1, 0, 0, p)
    if wrapped:
        assert q == 4*W*T-1 and (U-u) % q == 0
        k = (U-u)//q
        r = (1+4*k*v)*C-v
        x, y = F(r), mul(G(-u), F(-v))
        xx, yy = G(U), mul(F(-C), G(-k))
        mat = (1-4*k*C, -2*u, 2*C, -q)
        assert 0 < k < D
    else:
        assert U == u and w*t % u == 0
        r = (p-1)//(4*u)
        x, y = F(r), G(-u)
        xx, yy = G(U), F(-r)
        mat = (1, -2*u, 2*r, 1)
        assert 0 < r < C
    assert 0 < r < A
    assert mul(inv(y), d, x) == mat == mul(inv(yy), e, xx)
    a, b, c, h = mat
    assert a*c*b*h < 0 and a*h-b*c == p
    X, Y = mul(F(A), G(B)), mul(G(-u), F(-v), G(-w), F(-t))
    XX, YY = mul(G(U), F(V), G(W), F(T)), mul(F(-C), G(-D))
    assert mul(d, X) == mul(Y, e) and mul(e, XX) == mul(YY, d)
    o, og = mul(x, inv(xx), XX), mul(y, inv(yy), YY)
    z, zg = mul(xx, inv(x), X), mul(yy, inv(y), Y)
    assert mul(d, o) == mul(og, d) and mul(e, z) == mul(zg, e)
    S = (0, -1, 1, 0)
    for m in (o, mul(S, z, inv(S))):
        a, b, c, h = m
        assert b < 0 and c < 0 and b % 2 == 0 and c % (2*p) == 0
        for f in (a, h):
            assert (1-f) % (2*b) == 0 and (1-f) % (2*(c//p)) == 0
    return p, mat, o, z


def main():
    for word in [(1, 1, 1, 1), (1, 1, 1, 2), (2, 1, 1, 10), (2, 4, 1, 22),
                 (14, 1, 1, 406), (1, 1, 10, 29)]:
        print('early', word, *splice(word, word, False))
    print('wrapped', *splice((3, 1, 2, 25), (25, 2, 1, 3), True))
    check(1889, 'II', 3, 172, 1, 1)
    check(1889, 'II', 25, 19, 4, 1)


if __name__ == '__main__':
    main()
