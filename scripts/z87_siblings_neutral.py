"""Check two neutral-return challenges, SIBLINGS §10. Exact Lucas checks via z85."""
from math import gcd, isqrt
from z86_escape_rank import first, chi, prove, state, stop


def neutral(p, Y, a, g):
    z = a*g
    assert state(p, Y, a)[1] == g and chi(p, g) < 0
    assert gcd(z, Y) == 1 and (p+Y) % z == 0 and (p+z) % Y == 0
    D = (p+z)//Y
    assert D % 2 == 1
    print('neutral', a, g, 'D', D)
    return D


def replay(p, d):
    prove(p)
    q = first(p)
    assert q == 29
    R = -p % q
    h = -((p+R)//q) % R
    Y = q*h
    g = state(p, Y, R)[1]
    assert g == 59
    A = isqrt(p)//(4*Y)
    D = neutral(p, Y, R, g)
    assert all(D % i for i in range(2, q))
    C = (p+Y)//(R*g)
    assert C % d == 0
    s = state(p, Y, R*d)[1]
    X = d*s
    E = neutral(p, Y, R*d, s)
    b = R*X*g
    assert b <= A
    v = pow(g, -1, Y)
    assert state(p, Y, b)[1] == v
    print('q,R,h,X,b,A,v', q, R, h, X, b, A, v)
    if d == 19:
        assert (b*v) % 4 == 0
        assert chi(p, v) > 0 and 1 < state(p, b*v, Y)[0] < state(p, Y, b)[0]
    else:
        assert E % 3 == 0 and R*d*q <= A and g == v
        K = g*v
        for i in range(2):
            assert b*K**i <= A
            neutral(p, Y, b*K**i, v)
            neutral(p, Y, R*K**(i+1), g)
            assert (p+Y) % (R*X*K**(i+1)) == 0
        # Escape along the second sibling instead of iterating the neutral pair.
        cap, f = state(p, Y, R*d)
        z = R*d*f
        t, tdef = state(p, z, 3)
        assert t < cap and chi(p, tdef) > 0 and 3*tdef == 17211
        hit = stop(p, 3*tdef)
        assert hit[0] == 'window'
        print(hit)


if __name__ == '__main__':
    replay(1756045059051925849, 19)
    replay(20782308727712123273926729, 23)
