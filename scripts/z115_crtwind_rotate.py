"""Exercise the two determinant-p rotation chains on split and nonsplit slices."""

from collections import Counter
from math import isqrt


def prime_table(N):
    a = bytearray(b'1')*(N+1)
    a[0:2] = b'00'
    for i in range(2, isqrt(N)+1):
        if a[i] == 49:
            a[i*i::i] = b'0'*((N-i*i)//i+1)
    return [i for i in range(2, N+1) if a[i] == 49]


def check(p, q, A, second):
    x, w, y = A
    assert x*y-w*w == p and x > 0 and x%4 == 3
    if second:
        assert y%8 == 6 and w%2
        T, z = 4*x+y, 2*w
        labels = (x, y//2, T//2+z, T//2-z)
    else:
        assert y%4 == 3 and not w%2
        T = x+y
        labels = (x, y, T//2+w, T//2-w)
    assert all(n%4 == 3 and n >= q for n in labels)
    return T, labels


def terminal(p, q, A, second=False):
    u, v = (4, 1) if second else (2, 2)
    trace = check(p, q, A, second)[0]
    norm = trace*trace-(16 if second else 4)*p
    assert norm > 0
    limit = 0
    while norm%5 == 0:
        limit += 1
        norm //= 5
    seen = set()
    while True:
        T, labels = check(p, q, A, second)
        assert T == trace and A not in seen and len(seen) <= limit
        hit = [i for i, n in enumerate(labels) if not n%5]
        if hit:
            i = hit[0]
            assert labels[i] >= 5*q
            if second and i >= 2:
                x, w, y = A
                if i == 3:
                    w = -w
                F = 2*labels[i]
                T1, _ = check(p, q, (x, w-x, x+y-2*w), False)
                assert 3*T == F+2*T1+4*x and T1 >= 6*q
            assert (3*T >= 26*q if second else T >= 6*q)
            return A, len(seen), i
        seen.add(A)
        # Bilinear evaluations on columns (1,v), (-u,1), not entry updates.
        cols = ((1, v), (-u, 1))
        x, w, y = A
        def entry(i, j):
            a, b = cols[i]
            c, d = cols[j]
            z, r = divmod(x*a*c+w*(a*d+b*c)+y*b*d, 5)
            assert not r
            return z
        A = (entry(0, 0), entry(0, 1), entry(1, 1))
        a, b = ((4*x-y, 4*w) if second else (x-y, 2*w))
        U, V, Y = A
        r, s = ((4*U-Y, 4*V) if second else (U-Y, 2*V))
        assert (5*r, 5*s) == (-3*a+4*b, -4*a-3*b)


def rotate(p, q, A, second=False):
    return terminal(p, q, A, second)[1:]


def panel(N):
    primes = prime_table(N)
    neg = [q for q in primes if q%4 == 3]
    split, other, equal = 0, 0, []
    tables = Counter(), Counter()
    for p in primes:
        if p < 41 or p%8 != 1:
            continue
        if p%5 in (2, 3):
            k = 3 if p%5 == 2 else 7
            assert (p+k)%20 == 0 and 21%k == 0
            other += 1
            continue
        split += 1
        q = next(q for q in neg if pow(p, q//2, q) == q-1)
        v = next(v for v in range(1, q, 2) if (p+v*v)%q == 0)
        y = (p+v*v)//q
        tables[0][rotate(p, q, (q, v-q, q+y-2*v))] += 1
        tables[1][rotate(p, q, (q, v, y), True)] += 1
        assert 41*q*q <= 9*p
        if 41*q*q == 9*p:
            equal.append((p, q, v))
    print('primes 1 mod 8 in [41,', N, ']: split / nonsplit at 5:', split, other)
    print('equality (p,q,v)', equal)
    for i, table in enumerate(tables, 1):
        print('R', i, '((steps, first label index from 0), count)', sorted(table.items()))


if __name__ == '__main__':
    panel(1000000)
