#!/usr/bin/env python3
"""z113 TRYHARD K6/K11: the finite set S(n) = {(x,y,z) in N^3 : x*y*z - x - y = n} of length-three HJ words
[x,z,y] with continuant n, split by 2-adic type (n == 1 mod 4):
  O : x,y,z all odd                      (contains the unique x=y point (1,1,n+2); |O| is odd)
  A : x or y == 0 mod 4                  -> ES by the a=1 ('Type A') line
  B : not A, z == 0 mod 4                -> ES by the (★) line
  C : {x,y} == {2,1} mod 4, z == 2 mod 4 -> only 4/n = 1/. + 2/. + 1/.   (not an ES triple)
  D : {x,y} == {2,3} mod 4, z odd
Searches for a universal congruence among the half-counts (A,B,C,D are x<->y symmetric, so even).
usage: z113_tryhard_words.py PMAX
"""
import sys
from itertools import product
sys.path.insert(0, 'scripts')
from z113_tryhard_lib import divisors, hard_primes


def S(n):
    """all (x,y,z) with x <= y."""
    out = []
    x = 1
    while x * x - 2 * x <= n:            # x <= y, z >= 1  =>  x*x*z - 2x <= n  => x^2 - 2x <= n
        N = n + x
        for w in divisors(N):
            if (w + 1) % x == 0:
                y, z = N // w, (w + 1) // x
                if y >= x:
                    out.append((x, y, z))
        x += 1
    return out


def jacobi(a, n):
    a %= n
    r = 1
    while a:
        while a % 2 == 0:
            a //= 2
            if n % 8 in (3, 5):
                r = -r
        a, n = n, a
        if a % 4 == 3 and n % 4 == 3:
            r = -r
        a %= n
    return r if n == 1 else 0


def sign_check(n, x, y, z):
    """for x even, w = x*z - 1 is an odd divisor of n + x; verify the predicted value of (n/w):
    -1 on A and B (a letter divisible by 4), +1 on C, chi_{-4}(z) on D.  Returns the type-D sign or None."""
    if x % 2:
        x, y = y, x
    if x % 2:
        return None
    w = x * z - 1
    assert (n + x) % w == 0
    j = jacobi(n, w)
    t = typ(x, y, z)
    if x % 4 == 0 or z % 4 == 0:
        assert j == -1, (n, x, y, z)
    elif t == 'C':
        assert j == 1, (n, x, y, z)
    else:
        assert t == 'D' and j == (1 if z % 4 == 1 else -1), (n, x, y, z)
        return j
    return None


def typ(x, y, z):
    if x % 2 and y % 2:
        return 'O'
    if x % 4 == 0 or y % 4 == 0:
        return 'A'
    if z % 4 == 0:
        return 'B'
    return 'C' if z % 2 == 0 else 'D'


if __name__ == '__main__':
    PMAX = int(sys.argv[1])
    rows = []
    for p in hard_primes(100, PMAX):
        pts = S(p)
        for (x, y, z) in pts:
            assert x * y * z - x - y == p
        cnt = {k: 0 for k in 'OABCD'}
        d3 = 0
        for t in pts:
            cnt[typ(*t)] += 1              # unordered (x<=y) counts; O contains exactly one x=y point
            if sign_check(p, *t) == -1:
                d3 += 1
        cnt['D3'] = d3                     # type D points with z == 3 mod 4: nonresidue divisor in the wrong class
        rows.append((p, cnt))
    print('hard primes in (100,%d): %d' % (PMAX, len(rows)))
    print('first rows (p, unordered counts):')
    for p, c in rows[:12]:
        print('  ', p, c)
    noAB = [p for p, c in rows if c['A'] + c['B'] == 0]
    print('primes with A = B = 0 (no letter divisible by 4):', noAB)
    star = [p for p, t in ((p, S(p)) for p, c in rows) if not any(z % 4 == 0 for (x, y, z) in t)]
    print('primes with no point having 4 | z ((★) fails):', star)
    print('primes with A = 0 (a=1 line fails):', [p for p, c in rows if c['A'] == 0])
    print('sign identities (n/w) = -1 on A,B; +1 on C; chi_{-4}(z) on D verified on every point with an even letter')
    tot = {k: sum(c[k] for p, c in rows) for k in ('O', 'A', 'B', 'C', 'D', 'D3')}
    print('totals over all primes:', tot)
    sq = []
    for m in range(11, 400, 2):
        t = S(m * m)
        sq.append(sum(1 for (x, y, z) in t if typ(x, y, z) in 'AB' or sign_check(m * m, x, y, z) == -1))
    print('odd squares m^2, 11 <= m < 400: points of type A, B or D3:', sum(sq))
    # universal congruences  sum_k e_k * count_k == r (mod M) over unordered counts
    keys = 'OABCD'
    found = []
    for M in (2, 3, 4):
        for e in product(range(M), repeat=5):
            if not any(e):
                continue
            vals = {sum(ei * c[k] for ei, k in zip(e, keys)) % M for p, c in rows}
            if len(vals) == 1:
                found.append((M, e, vals.pop()))
    print('universal congruences sum e_k*count_k = r (mod M), keys OABCD, M in {2,3,4}:', found)
