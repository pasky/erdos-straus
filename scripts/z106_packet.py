"""Finite adverse tests for notes/z106/PACKET.md; no claims of range coverage."""
from math import isqrt


def all_b(p):
    # kx=py+1, 0<k<p, 4y | k+p => y<p/2. Includes x>=p.
    for y in range(1, (p + 1) // 2):
        for k in range(-p % (4*y), p, 4*y):
            x, r = divmod(p*y + 1, k)
            if not r:
                d = (p+k)//(4*y)
                assert x > y and 4*d*x*y == p*(x+y)+1
                yield x, y


def partial(p, D=2):
    # With the t congruence and balance, without imposing the scale or twins.
    for x in range(2, p):
        k = pow(x, -1, p)
        y = k*x//p
        if 10*x < 13*y and (p+k) % (4*D) == 0 and y % (4*D*D) == D:
            if pow(x*y, (p-1)//2, p) == p-1:
                assert k*x == p*y+1
                yield x, y, k


def divisors(n):
    for i in range(1, isqrt(n)+1):
        if n % i == 0:
            yield i
            if i*i < n:
                yield n//i


def exit_at(p, z, kind):
    n = (p*z + 1 if kind == 'I' else p + z) // 4
    assert z % 4 == 3 and z % p
    return next(((u, v) for u in divisors(n) for v in divisors(n//u)
                 if u <= v and (u+v) % z == 0), None)


def signed_places(p, row, D):
    x, y, k = row
    t = y//D
    primes = [l for l in divisors(t) if l > 1 and
              all(l % i for i in range(2, isqrt(l)+1))]
    if not 1 <= len(primes) <= 4 or any(t % (l*l) == 0 for l in primes):
        return []
    if not all(pow(k, (l-1)//2, l) == pow(-p, (l-1)//2, l) for l in primes):
        return []
    return primes


def higher(p, D):
    lifts = {}
    eligible = 0
    places = set()
    count = moves = unlimited = 0
    first = None
    for row in partial(p, D):
        ls = signed_places(p, row, D)
        if len(ls) < 2:
            continue
        eligible += 1
        if first is None:
            first = (row, ls)
        x, y, k = row
        labels = list(divisors(p*y + 1))
        for l in ls:
            places.add(l)
            for j in range(-p % (4*D*l), p, 4*D*l):
                if j not in lifts:
                    lifts[j] = exit_at(p, j, 'II')
            if (p+k) % l == 0:
                continue
            count += 1
            for a in labels:
                if (a+p) % (4*D*l):
                    continue
                unlimited += 1
                if a < p and all((a+p) % r == 0 for r in ls if (p+k) % r == 0):
                    if signed_places(p, ((p*y+1)//a, y, a), D):
                        moves += 1
    print(p, D, eligible, len(places), len(lifts), sum(bool(e) for e in lifts.values()),
          count, moves, unlimited, first)
    if (p, D) in ((29761, 4), (66529, 6)):
        for l in sorted(places):
            hits = []
            E = D*l
            for K in range(-p % (4*E), p, 4*E):
                X = (p+K)//4
                C = X//E
                for s in divisors(X*X):
                    if (p*p + 4*s) % K == 0:
                        Y = (p*X+s)//K
                        assert K*Y-p*X == s and (X*Y) % s == 0
                        hits.append((K, s, C*C % s == 0))
            print('I lifts (p, D, prime; K, s, stripped)', p, D, l, hits)


def check(p):
    assert p % 8 == 1 and all(p % i for i in range(2, isqrt(p)+1))
    b = list(all_b(p))
    cut = list(partial(p))
    assert not any((p+k) % (4*y) == 0 for x, y, k in cut)
    exits = [sum(exit_at(p, x+y, kind) is not None for x,y,k in cut)
             for kind in ('I', 'II')]
    signed = shifted = 0
    for x, y, k in cut:
        primes = signed_places(p, (x, y, k), 2)
        if not primes:
            continue
        signed += 1
        shifted += any(exit_at(p, -p % (8*l), 'II') for l in primes)
    print(p, len(b), sum(10*x < 13*y for x,y in b), len(cut), *exits,
          signed, shifted, cut[:1])


if __name__ == '__main__':
    print('p all_B balanced_B partial I_at_sum II_at_sum signed shifted first_partial')
    for p in (1129, 1801, 2521, 29761, 3361, 409, 577, 5569, 9601, 83449, 102001):
        check(p)
    print('p D rows primes lifts hit_lifts unpaid moves unrestricted first')
    for p, D in ((29761, 2), (29761, 4), (66529, 6), (83449, 2), (102001, 2)):
        higher(p, D)
