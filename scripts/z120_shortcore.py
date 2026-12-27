"""One-engine checks for notes/z120/SHORTCORE.md; no dependency on the sieve."""

from collections import Counter
from itertools import combinations, product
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


def fourth(p, u, w, E):
    D, rem = divmod(u*p+w, E)
    assert rem == 0 and (p+E) % 4 == 0
    Y = (p+E)//4
    X, Z = p*D*Y//w, D*Y//u
    assert min(X, Y, Z) > 0 and 4*X*Y*Z == p*(X*Y+Y*Z+Z*X)
    return X, Y, Z


def improved():
    modes = Counter()
    for t, u, v, w in product(range(1, 21), repeat=4):
        y = 4*u*v*w-u-w
        p = 4*t*y-4*v*w+1
        loss = 16*v*v*u*w*(u-1)*(w-1)
        if p % 24 != 1 or p % 5 == 0 or 14*loss > 9*(y+1)**2:
            continue
        if w*(t+v) % u == 0 or t*u % w == 0:
            continue  # old sufficient divisions
        assert {u, w} == {4, 5} and 5*loss > 3*(y+1)**2
        if p % 5 in (2, 3):
            a, c = (1, 2) if p % 5 == 2 else (2, 1)
            check(p, a, (p*c+a)//15, c, 2)
            modes['15'] += 1
        else:
            fourth(p, u, w, y)
            modes['fourth'] += 1
    print('5/14 beyond old divisions', modes)


def readings(z):
    a, b, c, d = 1, 0, 0, 1
    for i, t in enumerate(z):
        if i % 2:
            b += 2*t*a
            d += 2*t*c
        else:
            a -= 2*t*b
            c -= 2*t*d
    H = (1-sum(1 if t > 0 else -1 for t in z))//2
    assert H % 4 == 3 and c > 0 and c % 2 == 0
    y, j, l = c//2, H+sum(z[::2]), H+sum(z[1::2])
    return a, d, y, j, l, j*((4*l+2)*y-a-d-j)


def slack(z):
    _, _, y, _, _, top = readings(z)
    return 2*(y+1)**2-5*top


def interpolate(z, slots, base):
    # Each active digit has magnitude base + indeterminate. Flat ternary tensor.
    data = []
    for point in product(range(3), repeat=len(slots)):
        w = list(z)
        for i, t in zip(slots, point):
            w[i] *= base+t
        data.append(slack(w))
    return power_coefficients(data)


def power_coefficients(data):
    step = 1
    while step < len(data):
        for i in range(0, len(data), 3*step):
            for k in range(i, i+step):
                b, c = data[k+step]-data[k], data[k+2*step]-data[k]
                assert c % 2 == 0
                data[k+step], data[k+2*step] = 2*b-c//2, c//2-b
        step *= 3
    return data


def continuant(z):
    a, b = 1, 0
    for t in z:
        a, b = 2*t*a-b, a
    return abs(a)


def long_cores():
    cases = []
    for signs in product([-1, 1], repeat=5):
        if sum(signs) % 8 != 3:
            continue
        for k in range(6):
            for slots in combinations(range(5), k):
                coeff = interpolate(signs, slots, 2)
                if min(coeff) <= 0:
                    cases.append((''.join('+' if s > 0 else '-' for s in signs), slots))
    assert sorted(cases) == sorted([('-----', (0, 1)), ('-----', (3, 4)),
                                    ('-++++', (2,)), ('-++++', (4,)),
                                    ('++++-', (0,)), ('++++-', (2,))])
    print('five, zero-based exceptional supports', cases)
    for n in (7, 9, 11):
        bad = []
        for z in product([-1, 1], repeat=n):
            if sum(z) % 8 != 3 or min(z) == 1:
                continue
            _, _, y, j, l, _ = readings(z)
            if (y < (10*l+15)*j or any(
                    s > 0 and continuant(z[:i])*continuant(z[i+1:]) <
                    (10*j if i % 2 else 10*l+15) for i, s in enumerate(z))):
                bad.append((''.join('+' if s > 0 else '-' for s in z),
                            min(interpolate(z, range(n), 1))))
        assert all(m > 0 for s, m in bad)
        print(n, 'mixed comparison exceptions and min coefficients', bad)
    z = [1]*11
    coeff = interpolate(z, range(11), 1)
    excluded = {0} | {3**i for i in range(11)}
    assert min(c for i, c in enumerate(coeff) if i not in excluded) > 0
    interior = [coeff[2*3**i]+coeff[3**i] for i in range(1, 10)]
    ends = min(coeff[2] * i*i+coeff[1]*i for i in range(6))
    cross = coeff[1 + 3**10]
    assert (coeff[0], coeff[1], coeff[2], ends) == (-67, -62, 37, -25)
    assert min(interior) == 360 and cross > 117
    print('eleven', coeff[:3], min(interior), cross)
    for m in range(1, 30):
        A, B = [-1, 1, 1, 1, m], [-1, 1, m, 1, 1]
        assert readings(A) == (8*m-3, -11, 11*m-4, m-1, 1, (m-1)*(57*m-9))
        assert readings(B) == (12*m-7, 9-20*m, 15*m-8, m-1, 1, (m-1)*(97*m-49))
        assert (slack(A) <= 0) == (m >= 5) and (slack(B) <= 0) == (m >= 9)
        for b in range(1, 30):
            q = 8*b-3
            a0, d0, y, j, l, _ = readings([-m, -b, -1, -1, -1])
            assert (a0, 2*d0, y, j, l) == (q, 3*y+m, m*q-2, 1-m, 2-b)
    a0, d0, y, j, l, top = readings([1]*10+[2])
    assert (a0, d0, y, j, l) == (-31, -11, 17, 2, 0)
    assert 81*top == 37*(y+1)**2 and 241 == 4*4*y+a0


def dual_bound():
    for tag in ('A', 'B', 'N'):
        for reverse in (False, True):
            data = []
            for row in product(range(3), repeat=3 if tag == 'N' else 2):
                t = 1+row[-1]
                if tag == 'A':
                    z = [-1, 1, 1, 1, 5+row[0]]
                elif tag == 'B':
                    m = 9+row[0]
                    z = [-1, 1, m, 1, 1]
                else:
                    z = [-2-row[0], -2-row[1], -1, -1, -1]
                a, d, y, j, l, _ = readings(z[::-1] if reverse else z)
                p = 4*y*t+a
                s = (-d) % (4*y)
                x, r = divmod(p*s+1, 4*y)
                k = t+l-(d > 0)
                assert not r and 0 < x < p and 4*k*y+s-p == 4*y*l-a-d
                top = k*((4*j+2)*x+s-p-k)
                if tag == 'B' and not reverse:
                    V = 5*t+1
                    assert (t+1)*(x+1)**2-V*top == 4*t*(t+1)*(16*V*m-41*t-9)
                else:
                    data.append((x+1)**2-5*top)
            if data:
                coeff = power_coefficients(data)
                assert coeff[0] > 0 and min(coeff) >= 0
                print('dual 1/5', tag, reverse, coeff[0], min(coeff))


def floor_pairs():
    # W (5) with no matrix reduction; include both orientations and reverse N at t=0.
    def literal(p, y):
        H, j = 1, 0
        for i in range(1, 2*y):
            v = (-1)**(p*i//(2*y) % 2)
            if i < y:
                j -= v
            H += v if i % 2 else -v
        assert H % 2 == 0
        return H//2, j

    A, B = [-1, 1, 1, 1, 5], [-1, 1, 10, 1, 1]
    N, C = [-19, -21, -1, -1, -1], [1]*10+[2]
    for t, z in ((1, A), (1, A[::-1]), (2, B), (6, B[::-1]), (1, N), (5, N[::-1]),
                 (0, [-1, -1, -1, -20, -11]), (4, C), (3, C[::-1]), (3, [4, 12, 4])):
        a, d, y, j, l, top = readings(z)
        p = 4*y*t+a
        x = pow(4*y, -1, p)
        s = (4*x*y-1)//p
        assert p % 24 == 1 and prime(p) and pow(y, (p-1)//2, p) == p-1
        H = (1-sum(1 if t > 0 else -1 for t in z))//2
        assert literal(p, y) == (H, j)
        k = t+l-(d > 0)
        assert literal(p, x) == (H, k)
        assert s == (-d) % (4*y) and top == j*((4*k+2)*y+s-p-j)
        if p == 8929:
            top2 = k*((4*j+2)*x+s-p-k)
            assert 5*top >= 2*(y+1)**2 and 11*top2 >= 3*(x+1)**2
            assert 121*top < 57*(y+1)**2 and 121*top2 < 57*(x+1)**2
    print('both literal floor readings checked on 10 pairs')


def exit17():
    L = 840*17
    F = [(7, 1, 1), (7, 1, 2), (7, 2, 1), (15, 1, 2), (15, 2, 1),
         (119, 2, 5), (119, 5, 2)]
    A = [(340, 1, 11), (340, 1, 31), (952, 7, 31), (952, 7, 215),
         (4760, 70, 439), (4760, 70, 759)]
    left = {p for p in range(1, L, 24) if p % 17 in (3, 6) and gcd(p, L) == 1}
    assert len(left) == 48
    counts = []
    for m, a, c in F:
        d = (m+1)//(4*a*c)
        assert L % m == 0 and 4*a*c*d == m+1
        hit = {p for p in left if (p*c+a) % m == 0}
        for p in hit:
            check(p, a, (p*c+a)//m, c, d)
        counts.append(len(hit))
        left -= hit
    for m, a, f in A:
        d = m//(4*a)
        assert L % m == 0 and 4*a*d == m and (m*a+1) % f == 0
        hit = {p for p in left if (p+f) % m == 0}
        for p in hit:
            c = (p+f)//m
            b = (a*p+c)//f
            assert 4*a*b*c*d == p*(a+b)+c
        counts.append(len(hit))
        left -= hit
    print('exit17 coverage', counts)
    assert not left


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
    print('fourth recovery', fourth(p, u, w, q))
    maximal(p, q, word)
    for n, r, factors in ((t*q, k, [2, 631, 205289741]),
                          (w*x, f, [2, 5, 11, 31, 76456883]),
                          (x*q, h, [2, 11, 31, 631, 76456883])):
        miss(n, r, factors)
    for T, U, V, W in ((1, 125581994, 129, 4), (256256828, 44, 6, 1)):
        scores(p, T, U, V, W)
        if W == 1:
            T, U, V, W = W, V, U, T
        assert T == 1
        print('payment', check(p, 1, (4*U-1)*V-1, V, W))


def maximal(p, q, word):
    t, u, v, w = word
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


def all_div(n, factors):
    s = {1}
    for l in factors:
        assert prime(l) and n % l == 0
        n //= l
        s |= {l*a for a in s}
    assert n == 1
    return s


def miss(n, r, factors):
    s = {a % r for a in all_div(n, factors)}
    assert not any(-a % r in s for a in s)
    print('miss', r, 'distinct divisor residues', len(s))


def extended_tests(p, word, tf, yf, wf, xf, kf, ff):
    t, u, v, w = word
    assert prime(p)
    y, num, den = scores(p, *word)
    k, f, h = 4*v*w-1, 4*t*u-1, 4*u*v-1
    x = f*v-t
    print('score', num, den)
    miss(t*y, k, tf+yf)
    miss(w*x, f, wf+xf)
    miss(x*y, h, xf+yf)
    hits = []
    for a, c, factors in ((w, u, yf+ff), (t, v, kf+xf)):
        assert gcd(a, c) == 1
        s = all_div(p*c+a, factors)
        for E in sorted(s):
            for i, cost in enumerate((p, 1), 1):
                if (E+cost) % (4*a*c) == 0:
                    hits.append((a, c, E, i))
        print('both shifts', a, c, len(s), 'divisors')
    return hits


def extended_extreme():
    p = 1392553819801
    word = (450373163, 4, 7, 7)
    assert p % 840 == 361 and scores(p, *word)[0] == 773
    maximal(p, 773, word)
    assert not extended_tests(p, word, [17, 1249, 21211], [773], [7],
                              [2, 941, 4201, 6323], [3, 5, 13], [11, 197, 3325321])
    scores(p, 1, 268832784, 54, 6)
    print('payment', check(p, 1, (4*268832784-1)*54-1, 54, 6))


def spend():
    p = 5947949159569
    word = (8, 1099589, 5, 8452)
    assert p % 840 == 529
    hits = extended_tests(p, word, [2, 2, 2], [7, 7, 3793335031], [2, 2, 2113],
                          [7, 743, 33827], [13, 13003], [3, 97, 120917])
    assert hits == [(8, 5, 879171839, 2)]
    for j in range(0, 1000, 7*13*3):
        q, a, c, d = 13, 8, 5, 4226+520*j
        K = a*c*d-1
        M, delta = K//q, 5201+640*j
        F, r = a*a*d % q, -a*a*d % M
        h, i = (a*a*d-F)//q, (F*c-a)//q
        z = (a*h-r*i)//M
        assert q*M == K and (F, i, z, h) == (12, 4, 12, 4*delta)
        assert (i*(d*z*z-F*r*r)) % h == 0 and (K*delta+1) % (4*a*c) == 0
        small = a*a*d % K
        assert (K+1)**2 % small and pow(small, -1, K) % 4 == 2
        if not j:
            assert prime(M) and p % M == r and -p % q == F
            assert gcd((p*c+a)//K, h) == delta
            print('moving payment', check(p, a, (p*c+a)//(K*delta), c, (K*delta+1)//(4*a*c)))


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
    improved()
    long_cores()
    dual_bound()
    floor_pairs()
    exit17()
    planted()
    losing_extreme()
    extended_extreme()
    spend()
    star()
    assert (1, 19, 2, 6) in moving_remainders(3361)
    assert not moving_remainders(241)
    algebra()
