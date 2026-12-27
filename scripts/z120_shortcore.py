"""One-engine checks for notes/z120/SHORTCORE.md; no dependency on the sieve."""

from collections import Counter
from itertools import product
from math import gcd, isqrt
from pathlib import Path


def prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n) + 1))


def divisors(n):
    for i in range(1, isqrt(n) + 1):
        if n % i == 0:
            yield i
            if i*i != n:
                yield n // i


def hj(p, y):
    while y:
        a = (p + y - 1) // y
        yield a
        p, y = y, a*y-p


def pos(p, y):
    i = 1
    while y:
        if i % 2:
            yield p // y
        i += 1
        p, y = y, p % y


def check(p, a, b, c, d):
    assert min(a, b, c, d) > 0 and 4*d*a*b*c == a+b+p*c
    x, y, z = d*a*b, p*d*a*c, p*d*b*c
    assert 4*x*y*z == p*(y*z+x*z+x*y)
    return x, y, z


def scores(p, t, u, v, w):
    k = 4*v*w-1
    y = u*k-w
    x = (4*t*u-1)*v-t
    assert x*y*4 == 1 + p*(4*u*v-1)
    assert p == 4*t*y-k and pow(4*y, -1, p) == x
    assert list(hj(p, 2*y)) == [2*t, 2*u, 2*v, 2*w]
    assert list(hj(p, 2*x)) == [2*w, 2*v, 2*u, 2*t]
    assert pow(y, (p-1)//2, p) == p-1
    top = (y+1)**2 - 16*v*v*u*w*(u-1)*(w-1)
    if min(u, w) >= 2:
        assert 0 < top*u*w < (u+w-1)*(y+1)**2
    return y, top, (y+1)**2


def threshold():
    # The sufficient divisibility holds without primality. Exercise both cases.
    count = Counter()
    for t, u, v, w in product(range(1, 21), repeat=4):
        y = 4*u*v*w-u-w
        p = 4*t*y-4*v*w+1
        if p % 24 != 1:
            continue
        loss = 16*v*v*u*w*(u-1)*(w-1)
        if 5*loss > 3*(y+1)**2:
            continue
        x = 4*t*u*v-t-v
        if w*(t+v) % u == 0:
            n, e, k = x*y, 4*u*v-1, u
            mode = 'I'
        else:
            assert t*u % w == 0
            n, e, k = t*y, 4*v*w-1, w
            mode = 'II'
        g = gcd(k, y)
        a, b = y//g, k//g
        c, d = (a+b)//e, n//(a*b)
        if mode == 'I':
            X, Y, Z = d*a*c, d*b*c, p*d*a*b
            assert min(X, Y, Z) > 0 and 4*X*Y*Z == p*(X*Y+Y*Z+Z*X)
        else:
            check(p, a, b, c, d)
        count[mode, 2*loss > (y+1)**2] += 1
    print('2/5 decoder (True below 1/2)', sorted(count.items()))


def planted():
    # A small specialisation of the identity, not of all the large-size hypotheses.
    p, q, j, l = 107194081, 157, 2, 3
    assert prime(p) and prime(q) and p % 840 == 1
    A, C, D = 4*j, (4*j*q+1)//l, q+l
    k = C*D-1
    f = (p+A*D)//k
    B = (f+1)//A
    assert p % q == -4*j*l % q and (D//(4*A)) % 2 == 1
    assert p == f*k-A*D and f == A*B-1
    assert (k, A, B, C, D) == (67039, 8, 200, 419, 160)
    sol = check(p, A, f*C-A, C, D//(4*A))
    print('local data', p, q, 'digits', A, B, C, D, 'solution', *sol)
    for a in sorted(divisors(D//A)):
        if B % a:
            continue
        y = (p+k)//(A*a)
        assert list(hj(p, y)) == [A*a, B//a, C*a, D//a]
        if B//a > max(A*a, C*a, D//a):
            assert max(pos(p, y)) == B//a - 2
        if a % 2 or B % (2*a) or D % (2*a):
            continue
        t, u, v, w = A*a//2, B//(2*a), C*a//2, D//(2*a)
        y, num, den = scores(p, t, u, v, w)
        x = pow(4*y, -1, p)
        g = gcd(x, t)
        assert check(p, t//g, x//g, ((x+t)//g)//f, (x*w)//((t//g)*(x//g))) == sol
        print('scaled K4', t, u, v, w, 'y', y, 'R', f'{num}/{den}')


def star():
    panel = Path(__file__).resolve().parents[1] / 'data/z58/screens/star_prime_zeros.txt'
    values = [int(s) for s in panel.read_text().splitlines() if not s.startswith('#')]
    edges = (193, 2521, 66529)
    for p in (241, 3361, *edges, *values):
        assert p % 8 == 1 and prime(p)
        for k in range(3, p, 4):
            v = -pow(p, -1, k) % k
            w, delta = divmod(k+1, 4*v)
            if delta:
                continue
            u = ((p+4*w)//k+1)//4
            scores(p, 1, u, v, w)
            check(p, 1, (4*u-1)*v-1, v, w)
            if p in values:
                assert v > 1
            print('t=1', p, k, u, v, w)
            assert p not in edges
            break
        else:
            print('t=1', p, 'empty')
            assert p in edges
    assert 4*194*1*41*6 == 4545*42+6  # type I only
    for n in (11, 17, 131, 241):
        for x in range(n//8+1, 3*n//8+1):
            r, s = 8*x-n, n*x
            for y in range(x, 2*s//r+1):
                assert r*y <= s or (s*y) % (r*y-s)
    for n in (9, 25, 49, 121, 625):
        for y in range(2, n, 2):
            if gcd(n, y) == 1:
                w = list(hj(n, y))
                assert len(w) != 4 or any(t % 2 for t in w)


def losing_extreme():
    p = 1036302612409
    t, u, v, w = word = (410579482, 4, 8, 5)
    assert prime(p) and p % 840 == 169
    assert next(j for j in range(2, 44) if pow(j, (p-1)//2, p) == p-1) == 43
    q, _, _ = scores(p, *word)
    k = 4*v*w-1
    f = 4*t*u-1
    x = f*v-t
    h = 4*u*v-1
    assert (q, k, f, x, h) == (631, 159, 6569271711, 52143594206, 127)
    assert p//(2*q+1)+2 < 2*t-1
    # Direct HJ check: records of product <=2q, up to reversal.
    candidates = set()
    for first in range(1, 2*q+1):
        for second in range(1, (2*q)//first+1):
            if gcd(first, second) != 1:
                continue
            y = first*pow(second, -1, p) % p
            a, b = p, y
            fields = []
            for _ in range(4):
                if b == 0:
                    break
                digit = (a+b-1)//b
                if digit % 2:
                    break
                fields.append(digit//2)
                a, b = b, digit*b-a
            if len(fields) == 4 and b == 0:
                candidates.add((first, second, tuple(fields)))
    assert candidates == {(2*q, 1, word), (1, 2*q, word[::-1])}
    # Second proof: all congruences at these costs, including for the progression.
    data = []
    for a in range(1, q+1):
        for b in range(1, q//a+1):
            for c in range(1, q//(a*b)+1):
                s = 4*b*c-1
                for i, (n, j) in enumerate(((a*s-c, s), (a*s, s+4*a*c))):
                    if n <= q and (p+j) % (4*n) == 0:
                        data.append((i, a, b, c))
    assert data == [(0, u, v, w)]
    print('max K4', p, 'short records', sorted(candidates), 'congruences', data)
    for n, r, factors in ((t*q, k, [2, 631, 205289741]),
                          (w*x, f, [2, 5, 11, 31, 76456883]),
                          (x*q, h, [2, 11, 31, 631, 76456883])):
        s = {1}
        for l in factors:
            assert prime(l) and n % l == 0
            n //= l
            s |= {l*a % r for a in s}
        assert n == 1 and not any(-a % r in s for a in s)
        print('miss', r, 'distinct divisor residues', len(s))
    for T, U, V, W in ((1, 125581994, 129, 4), (256256828, 44, 6, 1)):
        scores(p, T, U, V, W)
        if W == 1:
            T, U, V, W = W, V, U, T
        assert T == 1
        print('payment', check(p, 1, (4*U-1)*V-1, V, W))


def moving_remainders(p):
    # All positive II coordinates; no coprimality/normalisation assumption.
    hits = []
    for a in range(1, p + 1):
        for b in range(a, (p+a)//(4*a-1) + 1):
            for e in divisors(a+b):
                d, r0 = divmod(p+e, 4*a*b)
                if r0:
                    continue
                C = (a+b)//e
                check(p, a, b, C, d)
                for A in (a, b):
                    K = 4*A*C*d-1
                    for q in divisors(K):
                        M = K//q
                        if q == 1 or M <= A or (M-A) % C or gcd(q, M) != 1:
                            continue
                        r, E = (M-A)//C, (1+A*q)//C
                        assert E*C == 1+A*q and E+r*q == 4*A*d
                        assert (p-r) % M == (p+A*E) % q == 0
                        hits.append((A, q, E, r))
    print('moving', p, sorted(hits))
    return hits


def algebra():
    # Stress (10)-(12) also at small scales where the size exclusions need not apply.
    count = Counter()
    for q in range(17, 310, 4):
        if not prime(q):
            continue
        for M in range(1, q):
            k = q*M
            div = list(divisors(k+1))
            for f in (8, 24, 40, 56, 72):
                if f >= q:
                    continue
                for C in div:
                    D = (k+1)//C
                    if D < 2:
                        continue
                    for A in div:
                        if (A+C) % M or (f*C-A) % q:
                            continue
                        h, rem = divmod(A*D-f, q)
                        i = (f*C-A)//q
                        assert rem == 0 and A*M == h*C+i
                        if i < 0:
                            count['negative'] += 1
                            t = (k+1)//A
                            assert (-i*t) % C == (C*t+1) % M == 0
                            assert f*C*t == 1+q*(M+i*t)
                            continue
                        if not i or not h:
                            count['boundary'] += 1
                            continue
                        v, rem = divmod(i*D, A)
                        z, rem2 = divmod(A*h-i, M)
                        assert rem == rem2 == 0 and i*h*q == v*A*A-f*i
                        if z <= 0:
                            count['zero' if z == 0 else 'backwards'] += 1
                            if not z:
                                assert A % h == f % h == 0 and f*M == h*(f+1+h*q)
                            continue
                        u = f*h-v*z
                        assert u > 0 and u*A == f*i+z*h and (v*z*z-f*i) % h == 0
                        count['positive'] += 1
                        if v*z*z == f*i:
                            count['singular'] += 1
                            assert ((f+1)*z) % u == 0
    print('algebra (singular included in positive)', sorted(count.items()))


if __name__ == '__main__':
    threshold()
    planted()
    losing_extreme()
    star()
    assert (1, 19, 2, 6) in moving_remainders(3361)
    assert not moving_remainders(241)
    algebra()
