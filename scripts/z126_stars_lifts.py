"""Round two of notes/z126/STARS.md: one prime at a time; no depth search."""
from math import gcd

from z126_stars import check_payment, divisors, paired, pays, prime


def state(p, f, g):
    d, x, y, z = 1, 0, 0, -p
    for n in f:
        d, x, y, z = 2*n*d-x, d, 2*n*y-z, y
    for n in g:
        d, x, y, z = 2*n*d-y, 2*n*x-z, d, x
    assert x*y-d*z == p and min(d, x, y, z) > 0
    return d, x, y, z


def other(p, t, shift=16):
    assert (p+shift) % t == 0 and t % 8 == 5
    l = (t+3)//8
    if shift == 1:
        f, g = (2*(p+1)//t,), (l, 1, 1, 1)
    else:
        f, g = ((p*(3*l-1)+2)//t,), (1, 1, 1, l)
    d, x, y, _ = state(p, f, g)
    assert (d, x, y % 8) == (4, t, 5)
    return f, g


def prices(p, e, R, a, d, t, shift=16):
    assert p % 24 == 1 and prime(p) and gcd(p, R) == 1
    assert not any(pays(p, l, c) for l in (3, 7) for c in (1, p))
    assert not any(q % 4 == 3 for q in divisors(p+4))
    assert 4*a*d == p+e*R and (d+1) % R == 0
    W = (d+1)//R
    H, K = other(p, t, shift)
    _, X, Y, _ = state(p, H, K)
    M = (p+e)//4
    good = sorted(u for u in divisors(M) if (u+d) % e == 0)
    assert good and (e != 3 or good == sorted(divisors(M)))
    for u in good:
        s = M//u
        f = (u, (s+a)//e, W)
        g = (s, (u+d)//e)
        assert state(p, f, g) == (2, R, 4*a*W-e, 2*a)
        path = f + ((R+3)//4, 1)
        m, x, y, _ = state(p, path, g)
        assert m == 4 and (x+X) % 8 == (y+Y) % 8 == 0
        F = path + ((x+X)//8,) + H[::-1]
        G = g + ((y+Y)//8,) + K[::-1]
        assert len(F)+len(G) == 14 and paired(p, F, G)
        if W % e == 0:
            j = e*R
            k = (j+4*a*W-e)//4
            assert k % e == 0 and paired(p, f+(k//e, d), g+(k, W//e, a))
    print('p, terminal e, R, all u, J:', p, e, R, good, e*R)
    return good


def cycle(p, e, R, a, d, reps):
    j = e*R
    h = -d % j
    assert h != 1 and pow(h, 3, j) == 1
    H = {1, h, h*h % j}
    assert all(a % b == 0 for b in reps)
    assert next(i for i in range(1, j+1) if pow(p, i, j) in H) == len(reps)
    assert pow(p, len(reps), j) != 1
    for x, y in zip(reps, reps[1:]+reps[:1]):
        assert p*x*pow(y, -1, j) % j in H
    assert not pays(p, j, 1) and pays(p, j, p)


if __name__ == '__main__':
    prices(231961, 3, 53, 5, 11606, 229)
    check_payment(231961, 159, 1, 11606, 1)
    assert prices(1047649, 3, 9, 15407, 17, 5) == [1, 43, 6091, 261913]
    cycle(1047649, 3, 9, 15407, 17, (1, 31, 7))
    check_payment(1047649, 27, 1, 119, 1047649)
    assert prices(3302569, 7, 5, 4149, 199, 5) == [4, 412822]
    cycle(3302569, 7, 5, 4149, 199, (1, 9))
    check_payment(3302569, 35, 9, 199, 3302569)
    for e, R, d in ((3, 33, 131), (7, 77, 153)):
        prices(2521, e, R, 5, d, 13, 1)
        assert not any(pays(2521, e*R, c) for c in (1, 2521))
    for p, j in ((231961, 39), (1047649, 11), (3302569, 11), (2521, 23)):
        assert pays(p, j, 1)
