"""EISEN §5ff: exact free-group theta winding and positive balanced tests."""
from collections import Counter
from math import gcd, isqrt
from z114_eisen_raney import jacobi

I = 1, 0, 0, 1
A = 1, 0, 2, 1
B = 1, -2, 0, 1


def mul(m, n):
    a, b, c, d = m
    e, f, g, h = n
    return a*e+b*g, a*f+b*h, c*e+d*g, c*f+d*h


def inv(m):
    a, b, c, d = m
    return d, -b, -c, a


def phi(m):
    """Dedekind-Rademacher Phi by left T, S recursion."""
    a, b, c, d = m
    r = 0
    while c:
        k, a = divmod(a, c)
        b -= k*d
        r += k + (3 if a else 0)
        a, b, c, d = -c, -d, a, b
    return r + b//d


def syllables(m):
    a, b, c, d = m
    assert a*d-b*c == 1 and not (b % 2 or c % 2) and a % 4 == 1
    while c:
        if abs(a) < abs(c):
            k = (c+a)//(2*a)
            c -= 2*k*a
            d -= 2*k*b
            yield 'a', k
        else:
            k = (-a+c)//(2*c)
            a += 2*k*c
            b += 2*k*d
            yield 'b', k
    assert a == d == 1
    if b:
        yield 'b', -b//2


def winding(m, p):
    a, b, c, d = m
    assert c % p == 0
    n = a, p*b, c//p, d
    u, v = tuple(syllables(m)), tuple(syllables(n))
    e = sum(k for _, k in u)-sum(k for _, k in v)
    t, r = divmod(phi(m)-phi(n)+2*e, 12)
    assert r == 0 and jacobi(d, p) == 1-2*(t % 2)
    return t, u, v


def schreier(p):
    # Cosets by projective bottom row; only used at primes.
    reps = {0: I}
    q = [I]
    content, seen = 0, set()
    for m in q:
        for g in (A, B):
            n = mul(m, g)
            _, _, c, d = n
            j = c*pow(d, -1, p) % p if d % p else p
            if j not in reps:
                reps[j] = n
                q.append(n)
            else:
                t, *_ = winding(mul(n, inv(reps[j])), p)
                content = gcd(content, t)
                seen.add(t)
    assert len(q) == p+1 and content == 1
    return content, max(map(abs, seen)), bool({-1, 1} & seen)


def splits(n):
    for x in range(1, isqrt(n)+1):
        if n % x == 0 and gcd(x, n//x) == 1:
            yield x, n//x
            if x*x != n:
                yield n//x, x


def solutions(n):
    # n=4Dab-(a+b)/d, a<=b implies (4Da-1)a<=n+a.
    for D in range(1, (n+2)//4+1):
        a = 1
        while 4*D*a*a <= n+2*a:
            w = 4*D*a
            for b in range(max(a, n//w+1), (n+a)//(w-1)+1):
                d, r = divmod(a+b, w*b-n)
                if r == 0:
                    yield a, b, d, D
                    if a != b:
                        yield b, a, d, D
            a += 1


def balanced(n):
    totals = Counter()
    words = set()
    for a, b, d, D in solutions(n):
        totals[4] += 1
        totals[8] += D % 2 == 0
        for m, k in splits(D):
            x = (1-4*d*D*a, -2*d*m, -2*n*d*k, 1-4*d*D*b)
            assert x not in words
            words.add(x)
            if n % 4 == 1:
                t, f, g = winding(x, n)
                assert t == 1
                assert f == (('a', k*b), ('b', d*m), ('a', k*a))
                assert g == (('b', -m*a), ('a', -d*k), ('b', -m*b))
    return totals[4], totals[8], len(words)


def main():
    print('level : ordered 4-II, 8-II tuples and positive pairs ; winding gcd, max, ±1 seen on basis')
    for p in (11, 17, 41, 73, 105, 131, 193, 241, 409, 577, 625, 1201, 2521, 3361, 4545, 5569, 9601):
        extra = ()
        if p % 4 == 1 and all(p % i for i in range(2, isqrt(p)+1)):
            extra = schreier(p)
        print(p, ':', *balanced(p), ';', *extra)


if __name__ == '__main__':
    main()
