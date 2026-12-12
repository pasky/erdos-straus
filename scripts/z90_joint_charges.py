"""Check alias and collision formulas in a fixed cost box, not an ES census."""
from itertools import combinations
from math import gcd, isqrt, lcm


def divisors(n):
    for i in range(1, isqrt(n)+1):
        if n % i == 0:
            yield i
            if i*i != n:
                yield n//i


def check(p, R):
    total = misses = ordinary = tops = topmiss = aliases = 0
    low = lowmiss = collisions = 0
    eq = None
    for r in range(1, R+1):
        n = 4*r+1
        K = sorted(k for k in divisors(n) if k % 4 == 3)
        X = {k: (p+k)//4 for k in K}
        L = {k: gcd(X[k], r) for k in K}
        B = {k: r//L[k] for k in K}
        miss = all(L[k] % B[k] for k in K)
        for k in K:
            total += 1
            misses += miss
            ordinary += B[k] == 1
            tops += B[k]**6 <= 8*r
            topmiss += miss and B[k]**6 <= 8*r
            h = n//k
            Y = (p*h+1)//4
            assert gcd(r, Y) == L[k]
            if Y*Y % r == 0:
                partner = Y*Y//r
                assert partner != r and (4*partner+1) % h == 0
            for c in divisors(L[k]):
                aliases += 1
                t, d, a = (p*h+1)//(4*c), X[k]//c, r//c
                assert d*h-t == a and 4*c*t == p*h+1 and a*Y == r*t
                assert (c*t*t % a == 0) == (L[k] % B[k] == 0)
        if miss:
            assert sum(B[k]**6 <= 8*r for k in K) <= 1
        for k, f in combinations(K, 2):
            x = gcd(k, f)
            z, y, w = k//x, f//x, n//(f*k//x)
            D, b = gcd(L[k], L[f]), lcm(B[k], B[f])
            l, j = (y-z)//(4*D), (x*w*z*z-1)//(4*D)
            assert b*D == r and b == j+x*w*z*l and l*j > 0
            assert (w*p*p-x) % (4*D) == 0 and b**3 > 4*r*x*w*l*l*j
            if miss:
                assert b >= 2 and (b-2)**2 >= 8*D+1
                if (b-2)**2 == 8*D+1 and eq is None:
                    eq = r, k, f
            collisions += 1
            low += b**3 <= 32*r
            lowmiss += miss and b**3 <= 32*r
    print(p, total, aliases, misses, ordinary, tops, topmiss, collisions, low, lowmiss, eq)


if __name__ == '__main__':
    print('p labels aliases missing_labels cost1 top topmiss pairs low lowmiss equality')
    for p in (409, 1201, 2521, 8813281):
        check(p, 20000)
