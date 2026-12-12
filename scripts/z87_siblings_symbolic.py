"""One-sided symbolic path finder for fixed CRT data. Not a closure test."""
from collections import deque
from functools import lru_cache
from math import gcd
from z87_siblings_repair import q, L, G, F, prime, variant


def search(p, M, debt, min_d, limit):
    primes = [r for r in range(2, q) if prime(r)]+[q, *G, *F]
    def neg(z):
        return sum(z % r == 0 and z % (r*r) != 0 for r in (q, *G, *F)) % 2 == 1

    @lru_cache(maxsize=16384)
    def ds(n, exponent=1):
        out = [1]
        for r in primes:
            if n == 1:
                break
            if n % r:
                continue
            k = 0
            while n % r == 0:
                n //= r
                k += exponent
            if len(out)*(k+1) > 20000:
                return []
            out = [d*r**j for j in range(k+1) for d in out]
        assert n == 1
        return out

    def face(y):
        if y % 4 != 3:
            return
        for i, x in enumerate(((p+y)//4, (y+1)//4, (p*y+1)//4)):
            B = x*p if i < 2 else x
            for r in ds(gcd(M//4, x), 2):
                for j in range(3 if i < 2 else 1):
                    if (r*p**j+B) % y == 0:
                        return i, r, j

    seen = {}
    pop = deque([(q, 0, 0, [])])
    while pop and len(seen) < limit:
        y, record, k, path = pop.popleft()
        if (y, k) in seen and seen[y, k] <= record:
            continue
        seen[y, k] = record
        if hit := face(y):
            return 'face', path, y, hit
        if len(path) >= 10:
            continue
        for a in ds(gcd(p+y, M)):
            if not neg(a*y):
                continue
            f = -((p+y)//a) % y or y
            if f == 1 and a*y > record:
                return 'word', path, y, a
            n = k+1 if a*y <= record else 0
            if n > debt or f == 1:
                continue
            for d in ds(gcd(f, M//a)):
                if d >= min_d and (not neg(d) or (neg(y) and d == f)):
                    pop.append((a*d, max(record, a*y), n, path+[(a, d)]))
            if len(pop) > 150000:
                return


if __name__ == '__main__':
    p, M = variant()
    M //= L  # Do not use the planted external hit.
    for omit in (61, F[0]*F[1]*F[2]):
        print(omit, search(p, M//omit, 1, 2, 20000), flush=True)
