"""Finite adversary for pooling smaller Type II answers at p=3529."""
from collections import Counter
from math import gcd, isqrt, prod

P = 3529
T = (17, 31, 37, 89, 179, 181, 307, 509)
M = prod(T)


def prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n) + 1))


def donor(q):
    # Existence only: an explicit answer, no completeness needed.
    for k in range(-q % 4, (q + 4) // 3 + 1, 4):
        x = (q + k) // 4
        if gcd(x, M) != 1:
            continue
        for a in range(1, isqrt(x) + 1):
            if x % a:
                continue
            for b in range(a + (-a - a) % k, x // a + 1, k):
                if x % (a * b):
                    continue
                c = (a + b) // k
                d = x // (a * b)
                if gcd(c, M) == 1:
                    return a, b, c, d
    raise AssertionError(q)


def targets(p):
    # In a sorted triple e=4x-p>0, 4x<=3p; hence x<p.
    for x in range(p // 4 + 1, 3 * p // 4 + 1):
        e = 4*x - p
        for i in range(1, x + 1):
            if x*x % i:
                continue
            for d in {i, x*x // i}:
                for w in (d, p*d, p*p*d):
                    y, rem = divmod(w + p*x, e)
                    if rem or y < x:
                        continue
                    z, rem = divmod((p*x)**2 // w + p*x, e)
                    if not rem and y <= z:
                        yield x, y, z


def main():
    assert all(map(prime, (*T, P)))
    donors = Counter()
    for q in range(3, P, 2):
        if isqrt(q)**2 == q:
            continue
        a, b, c, d = donor(q)
        assert min(a, b, c, d) > 0 and 4*a*b*c*d == a+b+q*c
        assert gcd(a*b*c*d, M) == 1
        donors['prime' if prime(q) else 'composite'] += 1
    print('Donors:', donors)
    triples = list(targets(P))
    assert len(triples) == len(set(triples)) > 0
    costs = Counter()
    for x, y, z in sorted(triples):
        assert 4*x*y*z == P*(x*y + x*z + y*z)
        hit = tuple(t for t in T if x*y*z % t == 0)
        assert hit
        costs[hit] += 1
        print((x, y, z), hit)
    print('Triples:', len(triples), costs)


if __name__ == '__main__':
    main()
