"""Finite sign/coefficient checks and Hardy score controls for z120 RARETAIL.

The proof uses only core_checks(). The second part is a finite falsifier replay.
No external packages or project imports. All calculations use integers.
"""

from itertools import product
from math import gcd


def continuant(w):
    a, b = 1, 0
    for z in w:
        a, b = 2*z*a - b, a
    return abs(a)


def core(w):
    a, b, c, d = 1, 0, 0, 1
    for pos, z in enumerate(w):
        if pos % 2:
            b += 2*z*a
            d += 2*z*c
        else:
            a -= 2*z*b
            c -= 2*z*d
    assert c == continuant(w) and c % 2 == 0
    h = (1 - sum(1 if z > 0 else -1 for z in w))//2
    j, nu = h + sum(w[::2]), h + sum(w[1::2])
    y = c//2
    return y, h, j, 4*y*nu - a - d


def polynomial(w):
    # Coefficients in all excesses, by exact tensor interpolation. n <= 7.
    assert len(w) <= 7
    coeff = []
    for t in product(range(3), repeat=len(w)):
        y, _, j, e = core([s*(1+x) for s, x in zip(w, t)])
        coeff.append(57*(y+1)**2 - 121*j*(e+2*y-j))
    for i in range(len(w)):
        step = 3**i
        for base in range(0, len(coeff), 3*step):
            for k in range(base, base+step):
                a, b, c = coeff[k], coeff[k+step], coeff[k+2*step]
                assert (a+c) % 2 == 0
                quadratic = (a+c)//2 - b
                coeff[k+step] = b-a-quadratic
                coeff[k+2*step] = quadratic
    assert coeff[0] > 0 and min(coeff) >= 0
    return min(coeff), coeff.count(0), coeff[0]


def core_checks():
    for n in (5, 7, 9, 11):
        count, exceptions = 0, []
        for w in product((1, -1), repeat=n):
            h = (1 - sum(w))//2
            if h % 4 != 3:
                continue
            y, h, j, _ = core(w)
            count += 1
            if n == 5:
                if w == (-1,)*5:
                    assert j == 0  # can only decrease with excesses
                    continue
                print('exact', w, polynomial(w))
                continue
            margins = [114*y - 121*j*(20 - 8*j)]
            for i, z in enumerate(w):
                if z == 1:
                    linear = continuant(w[:i])*continuant(w[i+1:])
                    margins.append(114*linear - 121*(8*j if i % 2 else 20-8*j))
            if min(margins) < 0:
                exceptions.append(w)
        print(n, count, exceptions)
        if n == 7:
            assert set(exceptions) == {(1,)+(-1,)*6, (-1,)*6+(1,)}
            for w in exceptions:
                print('exact', w, polynomial(w))
        elif n == 11:
            assert exceptions == [(1,)*11]
        else:
            assert not exceptions


def j_value(p, y):
    return -sum((-1)**((p*r//(2*y)) % 2) for r in range(1, y))


def symbols(p, y):
    # K(p,2y) by direct definition, H per W §5
    return (1-sum((-1)**((b + p*b//(2*y)) % 2) for b in range(1, 2*y)))//2


def dual_check(p, values):
    # Check (19) directly on all unit labels. Dedekind sums scaled by 4m².
    checked = 0
    miss = None
    for y in values:
        m = -p % (4*y)
        u = (p+m)//(4*y)
        x = pow(4*y, -1, p)
        h, rem = divmod(m*x-u, p)
        assert 1 <= h < m and rem == 0
        assert (4*h*y+1) % m == 0 and x+h == u*((4*h*y+1)//m)

        def ded(a):
            return sum((2*b-m)*(2*(a*b % m)-m) for b in range(1, m))

        # All unit labels are checked here, including positive ones.
        assert 4*m*m*(values[x]-u) == -4*h*m-4*ded(y)+2*ded(2*y)
        checked += 1
        if (u*u*y) % h == 0:
            g = gcd(h, x)
            a, b = x//g, h//g
            e = (4*h*y+1)//m
            c, rem = divmod(a+b, e)
            assert not rem
            d, rem = divmod(x*y, a*b)
            assert not rem and 4*a*b*c*d == p*(a+b)+c
        elif (miss is None or h < miss) and symbols(p, y) % 4 == 3:
            miss = h
    assert p % 24 != 1 or miss is None or miss > 3
    return checked, miss


def controls():
    print('n: negative labels, j positive, passes, peaks; (19) checks, first unpaid negative h')
    for p in (9, 25, 49, 121, 625, 105, 241, 409, 577, 193, 3361, 4545):
        totals = [0]*4
        # Moderate controls only. Use direct sums, not the proof's core formula.
        values = {y: j_value(p, y) for y in range(1, p) if gcd(y, p) == 1}
        for y, j in values.items():
            h = symbols(p, y)
            if h % 4 != 3:
                continue
            totals[0] += 1
            if j <= 0:
                continue
            totals[1] += 1
            x = pow(4*y, -1, p)
            e, rem = divmod(4*y*(x+p*values[x])-p*p-1, p)
            assert not rem
            top, bot = j*(e+2*y-j), (y+1)**2
            if 121*top >= 57*bot:
                assert h == -1 and top <= bot
                totals[2] += 1
                totals[3] += (top == bot)
        print(p, *totals, *dual_check(p, values))


if __name__ == '__main__':
    core_checks()
    controls()
