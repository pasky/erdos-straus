"""Finite point tests of actual Q minima, with all ties. No interval scan."""
from math import gcd
from z102_rotate import chi, divisors_square, labels, rows


def extrema(p):
    ell, forms, qs = labels(p)
    minimum, ties, near = p, [], []
    for q in qs:
        a = 4*q
        k = pow(-p, -1, a)
        for w in range(p//a+1, 2*p//a+1):
            s = a*w-p
            v0 = s-p*w % s
            r0 = (k*s-1)//a
            for arm, d in (('v', v0), ('r', r0)):
                if d > w or d > minimum:
                    continue
                if d < minimum:
                    minimum, ties = d, []
                assert (p*p+a*d if arm == 'v' else a*d+1) % s == 0
                ties.append((q, w, s, arm, d//gcd(d, w*w)))
            if p == 41018041:
                for v in range(v0, w+1, s):
                    if v == 2*gcd(v, w*w):
                        near.append((v, q, w, s))
    if p == 41018041:
        print('all short e=2', sorted(near))
        assert min(near)[0] == 24 and sum(v == 24 for v, *_ in near) == 1
    assert ties and chi(p, minimum) == 1
    print(p, 'ell', ell, 'minimum', minimum, 'ties (q,W,s,arm,e)', ties)
    return minimum, ties


def first_direct(p):
    for f in range(3, p, 4):
        x = (p+f)//4
        if (any((x+d) % f == 0 for d in divisors_square(x)) or
                any((p+4*d) % f == 0 for d in divisors_square((f+1)//4))):
            return f


if __name__ == '__main__':
    for p in (9601, 92401, 238681, 3072001, 41018041, 718966609):
        d, ties = extrema(p)
        print('first direct', first_direct(p))
        q = ties[0][0]
        print('paid at minimizing label', next(rows(p, q), None))
