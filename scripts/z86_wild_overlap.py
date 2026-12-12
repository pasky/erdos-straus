"""Exact local overlap and simultaneous two-term exit checks for z86 WILD R2."""
from functools import lru_cache
from math import gcd, isqrt
from z86_wild import jac, frac, hj, screen


@lru_cache(maxsize=5000)
def divisors(n):
    ds = set()
    for i in range(1, isqrt(n)+1):
        if n % i == 0:
            ds.update((i, n//i))
    return ds


def exits(p, x, y):
    """Can x*y occur as any denominator? p prime, x and y < p."""
    k = 4*x*y-p
    if k <= 0:
        return False
    assert x < p and y < p and gcd(k, p*x*y) == 1
    r = {a*b % k for a in divisors(x) for b in divisors(y)}
    r |= {p*i % k for i in r}
    return any(-a % k in r for a in r)


def inverse_check(p, word, all_anchors):
    n, A = frac(word)
    assert p == n and word == hj(n, A)
    H = frac(word[1:-1])[0]
    assert A * pow(A, -1, p) == p*H+1
    # X_i and Y_i in the note, plus the neighboring terms used in the cut.
    def chain(w):
        c = [0, 1]
        for b in w:
            c.append(b*c[-1]-c[-2])
        assert c[-1] == p
        return c
    left, right = chain(word), chain(word[::-1])[::-1]
    matched, any_exit = 0, False
    for i, b in enumerate(word, start=1):
        s, x, y, t = left[i-1], left[i], right[i], right[i+1]
        assert x*A % p == y and b*x*y-s*y-t*x == p
        if i < len(word):
            assert left[i+1]*y-x*t == p
            if all_anchors:
                any_exit |= exits(p, x, t) or exits(p, left[i+1], y)
        if all_anchors:
            any_exit |= exits(p, x, y)
        if min(x, y) == 1:
            continue
        u, v = pow(s, -1, x), pow(t, -1, y)
        assert p*u*v == H*x*y-x*u-y*v
        if x < y:
            u, v, x, y = v, u, y, x
        # All potentially successful central multiples, plus the next one.
        for d in {1, b//4, b//4+1}:
            k = 4*d*x*y-p
            if k <= 0:
                continue
            assert k*u*v-x*u-y*v == (4*d*u*v-H)*x*y
            assert ((x+y) % k == 0) == ((H-4*d*u*v)*y == u-v)
            if k*u*v < x*y and x*u+y*v <= x*y:
                assert H == 4*d*u*v
            if (x+y) % k == 0:
                assert b == 4*d or (b == 4*d+1 and min(word[i-2], word[i]) == 2)
                if H == 4*d*u*v:
                    assert u == v
                    matched += 1
    assert matched <= 1
    return any_exit


def terminal(p):
    # W = 2,5,2 with exactly one letter beyond each end. X=2l-1 and Y=2r-1.
    rows = []
    for a in sorted(divisors(16*p+1)):
        b = (16*p+1)//a
        if a > b or a % 16 != 7 or b % 16 != 7 or a < 23:
            continue
        word = [(a+9)//16, 2, 5, 2, (b+9)//16]
        n, A = frac(word)
        assert n == p and jac(A, p) == -1
        inverse_check(p, word, False)
        rows.append(word)
    return rows


def scan(p, width=10, threshold=6):
    # sqrt(p)/2 < X < Y <= (1+1/width) sqrt(p)/2.
    lo = isqrt(p)//2+1
    hi = isqrt((1+width)**2*p)//(2*width)
    signs = {x: jac(x, p) for x in range(lo, hi+1)}
    total = middle = checked = any_exit = 0
    labels = {}
    for x in range(lo, hi):
        for y in range(x+1, hi+1):
            if signs[x]*signs[y] != -1 or gcd(x, y) > 1:
                continue
            s = -p*pow(y, -1, x) % x
            if 2*s <= x or (2*s-x)*(2*threshold-3) >= x:
                continue
            t = -p*pow(x, -1, y) % y
            if 2*t <= y or (2*t-y)*(2*threshold-3) >= y:
                continue
            if p+s*y+t*x != 5*x*y:
                continue
            total += 1
            middle += exits(p, x, y)
            for v in (s, x, 5*x-s, t, y, 5*y-t):
                labels.setdefault(v, set()).add((x, y))
            left, right = hj(x, s), hj(y, t)
            assert left[0] == right[0] == 2 and min(left[1], right[1]) >= threshold
            w = left[::-1]+[5]+right
            assert jac(frac(w)[1], p) == -1
            any_exit += inverse_check(p, w, True)
            checked += 1
    pool_tests = pool_hits = 0
    for x in labels:
        for y in labels:
            if x <= y and 4*x*y > p:
                pool_tests += 1
                if exits(p, x, y):
                    pool_hits += 1
                    print('pool hit', p, x, y, sorted(labels[x]), sorted(labels[y]))
                    if p == 322030801 and (x, y) == (8976, 9009):
                        z, a, b = x*y, 18231683184, 13040757476762734026
                        assert 4*z*a*b == p*(a*b+z*b+z*a)
    print('scan', p, width, threshold, 'occurrences', total, 'central exits', middle,
          'any native (incl. adjacent)', any_exit, '/', checked, 'terminal', len(terminal(p)),
          'pool', len(labels), pool_hits, '/', pool_tests, flush=True)


if __name__ == '__main__':
    for p in (3361, 229849, 322030801, 471241, 2031121, 266401, 8089, 260089, 8813281):
        scan(p)
    scan(11119687681, 80, 16)
    for ps in (screen('star_prime_zeros'), screen('gstar_zeros'), screen('r8_zeros_1e10')):
        print('terminal', ps[0], len(ps), sum(bool(terminal(p)) for p in ps))
    # Exhaustive word identity checks, independent of character or mirror success.
    for p in (193, 241, 409, 577, 2521, 3361):
        for a in range(2, p):
            inverse_check(p, hj(p, a), False)
    print('identities OK')
