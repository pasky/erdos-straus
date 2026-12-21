"""Local 5-rotation descent. The packet census is a check, not an input."""
from collections import Counter

from z115_crtwind_flow import attach, reduce_class, tokens, twists
from z115_crtwind_rotate import prime_table, terminal
from z115_crtwind_switch import factors


def candidate(p, A, a, b, j):
    # Primitive vector e=(a,b), completion f=(c,d), then basis e,jf.
    x, w, y = A
    c, d = (0, 1) if a == 1 else (-b, 0)
    assert a*d-b*c == 1
    m, rem = divmod(a*a*x+2*a*b*w+b*b*y, j)
    z = a*c*x+(a*d+b*c)*w+b*d*y
    assert not rem and m%4 == 3 and j in (1, 2, 5, 10)
    assert m*j*(c*c*x+2*c*d*w+d*d*y)-z*z == p
    v = z%m
    if not v%2:
        v = m-v
    assert 0 < v < m and not (p+v*v)%m
    return m, v


def axes(p, A, i):
    vectors = ((1, 0, 1), (0, 1, 2))
    return [candidate(p, A, a, b, j*(5 if i == k else 1))
            for k, (a, b, j) in enumerate(vectors)]


def first(p, A):
    B, count, i = terminal(p, 3, A)
    vectors = ((1, 0, 1), (0, 1, 1), (1, 1, 2), (1, -1, 2))
    options = []
    for k in (i, i^1):
        a, b, j = vectors[k]
        options.append(candidate(p, B, a, b, j*(5 if i == k else 1)))
    assert 6*min(options)[0] <= A[0]+A[2]
    return options, count


def step(p, M, v):
    y = (p+v*v)//M
    if 3*v >= M:
        options, count = first(p, (M, v-M, M+y-2*v))
        case = 'R1'
    else:
        B, count, i = terminal(p, 3, (M, v, y), True)
        if i < 2:
            options = axes(p, B, i)
            case = 'R2-axis'
        else:
            x, w, z = B
            if i == 3:
                w = -w
            options, more = first(p, (x, w-x, x+z-2*w))
            count += more
            options.append(candidate(p, (x, w, z), 2, 1, 10))
            options.append(candidate(p, B, 1, 0, 1))
            case = 'R2-diag'
        assert 26*min(options)[0] <= 3*(4*M+y)
    assert 78*M*(M-min(options)[0]) >= 41*M*M-9*p > 0
    return min(options), options, case, count


def packets(p):
    neg = sorted(u for u in tokens(p) if u[0]%4 == 3)
    seen = set()
    for u in neg:
        if u in seen:
            continue
        L = [u]
        seen.add(u)
        for t in L:
            for a in ((t[1], t[0], t[2]), *twists(p, 5, 2 if p%5 == 1 else 1, t)):
                if a not in seen:
                    seen.add(a)
                    L.append(a)
        yield set(L)
    assert seen == set(neg)


def census(N):
    primes = groups = composite = marked = 0
    stages, cases = Counter(), Counter()
    for p in prime_table(N):
        if p%8 != 1 or p%5 not in (1, 4):
            continue
        primes += 1
        for packet in packets(p):
            groups += 1
            u = min(packet)
            m = u[0]
            assert 41*m*m <= 9*p
            composite += list(factors(m)) != [(m, 1)]
            marked += any(attach(p, u).marks(p))
            for t in sorted(packet):
                M, _, v = t
                k = rotations = 0
                while 41*M*M > 9*p:
                    (M, v), options, case, count = step(p, M, v)
                    assert all(reduce_class(p, x, r) in packet for x, r in options)
                    cases[case] += 1
                    k += 1
                    rotations += count
                h = (p+v*v)//(2*M)
                assert (M, h, v) in packet and m <= M
                row = attach(p, (M, h, v))
                assert row.d > row.s
                stages[k, rotations] += 1
            if p in (41, 3361, 13049, 28921, 58321):
                print(p, 'size', len(packet), 'least token', u,
                      'least row marks', len(list(attach(p, u).marks(p))))
    print('through', N, 'primes, packets, composite minima, first row marked',
          primes, groups, composite, marked)
    print('starts', sum(stages.values()), 'cases', sorted(cases.items()))
    print('((stages, rotations), count)', sorted(stages.items()))


if __name__ == '__main__':
    census(100000)
