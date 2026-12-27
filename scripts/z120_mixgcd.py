"""MIXGCD: first-shell resplits, terminal tests and cross-gcd examples.

Python integers and Fractions; reads the fourteen (★) control inputs.
"""

from collections import defaultdict
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations_with_replacement, permutations, product
from math import gcd, isqrt, prod
from pathlib import Path


def prime(p):
    return p > 1 and all(p % i for i in range(2, isqrt(p) + 1))


def sqdivisors(x):
    ans = [1]
    r = 2
    while r * r <= x:
        if x % r == 0:
            part = ans[:]
            while x % r == 0:
                x //= r
                for _ in range(2):
                    part = [r * f for f in part]
                    ans.extend(part)
        r = 3 if r == 2 else r + 2
    if x > 1:
        ans = [f * q for f in ans for q in (1, x, x * x)]
    return ans


def triples(p, h=4):
    assert prime(p) and p % 2 == 1 and h in (4, 8)
    sol = set()
    for x in range(p // h + 1, (3 * p) // h + 1):
        k, b = h * x - p, p * x
        for f in sqdivisors(x):
            for d in (f, f * p, f * p * p):
                if d > b or (b + d) % k:
                    continue
                y, z = (b + d) // k, (b + b * b // d) // k
                if y >= x:
                    assert y <= z and h * x * y * z == p * (x * y + x * z + y * z)
                    sol.add((x, y, z))
    return sol


def direct(p):
    # Separate enumeration; no factorization.
    sol = set()
    for x in range(p // 4 + 1, (3 * p) // 4 + 1):
        a, b = 4 * x - p, p * x
        for y in range(max(x, b // a + 1), 2 * b // a + 1):
            z, rem = divmod(b * y, a * y - b)
            if rem == 0:
                assert z >= y
                sol.add((x, y, z))
    return sol


def projected(sol, p):
    """All optional second edges, as an upper bound; both orientations."""
    ratios = defaultdict(set)
    for triple in sol:
        for x, d, e in permutations(triple):
            ratios[x].add(F(e, d))
    hits = []
    for triple in sorted(sol):
        for x, d, e in permutations(triple):
            z, t = F(e, d), F(4 * x, p)
            for role, slot, root, forced in (
                ('D', d, -t / z, (0, 1)), ('E', e, -1 / (t * z), (1, -1))
            ):
                seen = set()
                for j in range(3):
                    for h in (-1, 0, 1):
                        if j == 0 and h != 1:
                            continue
                        w = -1 / (root**j * ((1 + z * root) / (1 + z))**h)
                        if w in ratios[slot]:
                            seen.add((j, h))
                assert forced in seen
                for j, h in sorted(seen - {forced}):
                    hits.append((x, d, e, role, j, h))
    return hits


def escape():
    p, s = 2521, 13
    n = p * s * s
    x, f, g = 636, 3, 11
    k = 4 * x - p
    u, l, h = (n + f) // 4, (n + f) // k, s * s * x // f
    c, b = u // g, (n * ((4 * g + 1) // f) + 1) // (4 * g)
    assert (p * p * s * s - 4) % k == 0 and x % (4 * f) == 0
    rows = [(u, g * b * c, n * g * b), (u, h * k * l, p * h * l),
            (s * s * x, x * l, p * h * l)]
    for r in (1, p):
        a, b = ((2, 53 * f) if r == 1 else (4, p * f))
        assert (a + b) % k == 0 and p * x % (a * b) == 0
        rows.append(tuple(s * s * t for t in (x, p * x * ((a + b) // k) // a,
                                              p * x * ((a + b) // k) // b)))
    for row in rows:
        assert sum(F(1, v) for v in row) == F(4, n)
    print('escape at 2521, s=13:', [gcd(*row) for row in rows])


def reps(p, x):
    """All §7 ratios at one candidate, with a square root modulo k."""
    k = 4 * x - p
    for f in sqdivisors(x):
        if f % 4 != 3 or x % f:
            continue
        root = next((r for r in range(1, k) if (p * r * r + f) % k == 0), None)
        if root is None:
            continue
        for a in sqdivisors(x // f):
            if x % (f * a):
                continue
            for b in sqdivisors(x // (f * a)):
                if x % (f * a * b):
                    continue
                for i in range(3):
                    if (p**i * root**2 * b - a) % k == 0:
                        u, v = ((p*a, f*b), (a, f*b), (a, p*f*b))[i]
                        assert p*x % (u*v) == 0 and (u + v) % k == 0
                        yield x, f, a, b, i, root


def try_replacements():
    # All p-free slots at 97, not just the least one.
    sol = triples(97)
    assert sol == direct(97)
    assert not any(list(reps(97, x)) for x in {x for v in sol for x in v if x % 97})
    assert any(182 in v for v in sol) and any((97*r*r+7) % 631 == 0 for r in range(631))
    screen = Path(__file__).resolve().parents[1] / 'data/z58/screens/star_prime_zeros.txt'
    ps = [int(x) for x in screen.read_text().splitlines() if x and not x.startswith('#')]
    for p in ps + [2521, 3361, 66529]:
        hit = next((w for x in range(p//4+1, min(p, p//4+501)) for w in reps(p, x)), None)
        print(f'{p} replacement (X,f,a,b,i,root):', hit)


def prime_window_test():
    # Check actual resplits, not inferred from root existence. Small hard-prime screen only.
    count, record = 0, (0, 0)
    for p in range(17, 1_000_001, 8):
        if p % 840 not in (1, 121, 169, 289, 361, 529) or not prime(p):
            continue
        for k in range(11, p, 12):
            if not prime(k) or pow(k, (p-1)//2, p) != p-1:
                continue
            x = (p+k)//4
            if any((e+x) % k == 0 or (4*e+1) % k == 0 for e in sqdivisors(x)):
                count += 1
                record = max(record, (k, p))
                break
        else:
            raise AssertionError(('prime window miss', p))
    print('prime windows at hard primes through 1 million:', count, 'largest first (k,p)', record)


def check_small():
    for p in (11, 17, 131, 241):
        assert not triples(p, 8)
    for p in (73, 193, 241, 409, 577, 2521, 3361, 5569, 9601, 66529):
        sol = triples(p)
        if p <= 3361:
            assert direct(p) == sol
        hits = projected(sol, p)
        print(f'{p}: {len(sol)} triples; {len(hits)} extra projected contacts')
        if p in (2521, 3361):
            assert not hits
            for i in (1, 2):
                print(f'  {i} p-slots: gcds', sorted({gcd(*v) for v in sol
                                                    if sum(x % p == 0 for x in v) == i}))
        if p == 73:
            print('  first extra', hits[0])


def four_moves():
    p = 97
    sol = triples(p)
    u_cases, z_cases = set(), set()
    for x in {x for triple in sol for x in triple}:
        rem = F(4, p)-F(1, x)
        a, b = rem.numerator, rem.denominator
        if b % (3*p) == 0:
            u_cases.add((x, a))
        if b == x and x % p == 0:
            # 3t-1 = 4D with D odd since D | U^2.
            for t in range(7, b//p+1, 8):
                if (b//p) % t == 0:
                    z_cases.add((x, a, t))
    assert u_cases == {(810, 3143)} and z_cases == {(2716, 111, 7)}
    assert not any((p*r*r+3) % 7 == 0 for r in range(7))
    assert not any((7*p*r*r+1) % 3 == 0 for r in range(3))
    t, s = 23, 4906763
    assert prime(s) and (s % 17, s % 160, s % 631) == (2, 43, 107)
    n, rows = p*s*s, []
    for f, g in ((3, 17), (7, 40)):
        assert (n+f) % (4*g) == 0 and f*t == 4*g+1
        c = (n+f)//(4*g)
        rows.append((g*c, g*c*(t*c-1), n*g*(t*c-1)))
        assert gcd(*rows[-1]) == g
    x, k = 182, 631
    h, l = s*s*x//7, (n+7)//k
    rows.extend([((n+7)//4, h*k*l, p*h*l), (s*s*x, x*l, p*h*l),
                 tuple(s*s*y for y in (28, 182, 35308))])
    assert all(set(r) & set(w) for r, w in zip(rows, rows[1:]))
    for row in rows:
        assert sum(F(1, v) for v in row) == F(4, n)
    print('four-move route at 97, s=4906763:', [gcd(*row) for row in rows])


def other_branch():
    p, s, g, t, a = 74929, 75109, 11, 15, 59
    assert prime(p) and prime(s) and p % 24 == 1 and (p+1) % a == 0
    n = p*s*s
    u, z = (n+3)//4, n*(t*n+1)//4
    assert u % g == 0 and (t*n+1) % a == 0
    d = (t*n+1)//a
    target = (p*t, t*(p+1)//a, p*t*(p+1)//a)
    levels = [(F(4, p)-F(1, x)).numerator for x in target]
    assert all((n+3) % l for l in levels)
    rows = [(u, u*((t*n+1)//(4*g)), z), (z, d, t*n+1), (n*t, d, n*t*d),
            tuple(s*s*x for x in target)]
    for row in rows:
        assert sum(F(1, v) for v in row) == F(4, n)
    assert all(set(r) & set(w) for r, w in zip(rows, rows[1:]))
    print('static approach avoiding U levels at 74929:', levels)


def small_cut_test():
    # All sign multisets through length eight, odd columns in F_2^3, odd part C_3.
    # In a signed test 2 in C_3 is equivalent to 1 by reversing that letter.
    masks = (1, 2, 4, 7)
    total = forced = 0
    for n in range(9):
        for cols in combinations_with_replacement(masks, n):
            bound = min(sum((v & w).bit_count() % 2 for v in cols) for w in masks)
            # Permutations within one repeated mask don't matter either.
            groups = [cols.count(v) for v in masks]
            for counts in product(*(range(g + 1) for g in groups)):
                sums = {(0, 0)}
                for v, g, h in zip(masks, groups, counts):
                    for i in range(g):
                        sums |= {(b ^ v, (a + s * (i < h)) % 3)
                                 for s in (-1, 1) for b, a in sums}
                if (7, 0) not in sums:
                    assert bound < 3
                    break
            else:
                assert bound >= 3
                forced += 1
            total += 1
    print('ternary cut test: multisets, forced', total, forced)


def multi_window_test():
    screen = Path(__file__).resolve().parents[1] / 'data/z58/screens/star_prime_zeros.txt'
    ps = [int(x) for x in screen.read_text().splitlines() if x and not x.startswith('#')]

    ps += [193, 2521, 3361, 66529]
    primes = [q for q in range(2, isqrt(max(ps))+1) if prime(q)]

    def factors(t):
        for q in primes:
            if q*q > t:
                break
            while t % q == 0:
                yield q
                t //= q
        if t > 1:
            yield t

    counts, hits, full = {}, [], 0
    for p in ps:
        assert p % 24 == 1 and prime(p)

        @lru_cache(maxsize=16384)
        def split(q):
            return q >= 5 and pow(-3*p, (q-1)//2, q) == 1

        counts[p] = 0
        for k in range(11, p, 12):
            fs = list(factors(k))
            if not all(map(split, fs)):
                continue
            x = (p+k)//4
            if len(fs) >= 3 and len(set(fs)) == len(fs) and all(q % 12 == 11 for q in fs):
                assert all((e+x) % k and (4*e+1) % k for e in sqdivisors(x))
                counts[p] += 1
            # No squarefreeness, rank test, or residue condition on individual primes now.
            full += 1
            y = prod(q for q in factors(x) if split(q))
            for e in sqdivisors(y):
                assert (e+y) % k  # no Type II return even using all shared powers
                if (p*e+y) % k == 0:
                    hits.append((p, k, F(e, y)))
    print('unrestricted multiple-prime misses (K<p):', sum(counts.values()), counts)
    print('all shared-prime windows and Type I hits:', full, hits)


def lucas(n):
    # Lucas witnesses with the complete factorization of n-1 (trial-division leaves).
    if n <= 10**8:
        assert prime(n)
        return
    g, factors = {
        96768272127362125502727769: (26, [2**3, 3, 11, 17, 3019, 7141953613992111569]),
        7141953613992111569: (3, [2**4, 7756733, 57546405281]),
        57546405281: (3, [2**5, 5, 7, 13, 191, 20693]),
        11217269867763442969732747951: (3, [2, 3**4, 5**2, 3307, 2729223131, 306873160967]),
        2729223131: (2, [2, 5, 272922313]),
        272922313: (5, [2**3, 3, 13, 613, 1427]),
        306873160967: (5, [2, 9923, 15462721]),
        130389509087: (5, [2, 3701, 17615443]),
        6871737810593: (3, [2**5, 31, 6927155051]),
        6927155051: (2, [2, 5**2, 421, 329081]),
        15656277076637: (2, [2**2, 7, 113, 397, 3469, 3593]),
        278104792158157: (5, [2**2, 3, 17, 71, 108377, 177167]),
        215232089: (3, [2**3, 331, 81281]),
        3971026772077: (5, [2**2, 3, 7, 13, 120401, 30203]),
        130064881891615760098957: (5, [2**2, 3, 353, 185553469, 165476002709]),
        185553469: (2, [2**2, 3**2, 19, 271277]),
        165476002709: (2, [2**2, 59, 373, 1879811]),
        13820584643: (2, [2, 229, 2027, 14887]),
        2525883671413: (14, [2**2, 3**2, 17**2, 242780053]),
        242780053: (2, [2**2, 3, 20231671]),
    }[n]
    assert prod(factors) == n-1 and pow(g, n-1, n) == 1
    for f in factors:
        # Strip the only compressed powers in the list. Every remainder is checked.
        for q in (2, 3, 5, 17, f):
            if f > 1 and f % q == 0:
                lucas(q)
                assert gcd(n, pow(g, (n-1)//q, n) - 1) == 1
                while f % q == 0:
                    f //= q
        assert f == 1


def joint_escape():
    p, s = 96768272127362125502727769, 11217269867763442969732747951
    qs = [59, 83, 107]
    bs = [15008891, 10896239, 1341779]
    k = prod(qs)
    x, n = (p+k)//4, p*s*s
    u, h, l = (n+3)//4, s*s*x//3, (n+3)//k
    for t in [p, s, *qs, *bs]:
        lucas(t)
    assert p % 840 in (1, 121, 169, 289, 361, 529)
    for i, b in enumerate(bs):
        assert (k*s*s - 3) % b == 0
        assert all((b + (1 if i == j else -1)) % q == 0 for j, q in enumerate(qs))
    facts = [
        [3, 3, 3, 130389509087, 6871737810593],
        [3, 59167, 8705299, 15656277076637],
        [3, 3911, 7414049, 278104792158157],
        [3, 3, 5, 17, 37, 215232089, 3971026772077],
        [2, 3, 31, 130064881891615760098957],
        [3, 3, 7, 11, 13820584643, 2525883671413],
        [3, 36749, *bs],
    ]
    for g, fs in zip(qs + bs + [k], facts, strict=True):
        assert g % 12 == 11 and pow(g, (p-1)//2, p) == p-1 and u % g == 0
        c, t = u//g, (4*g+1)//3
        b = t*c-1
        launch = (u, g*b*c, n*g*b)
        alt = (u, n*g*((c+1)//3), n*g*c*((c+1)//3))
        for row in (launch, alt):
            assert gcd(*row) == g and sum(F(1, v) for v in row) == F(4, n)
            assert all(v % n == 0 or gcd(v, n) == 1 for v in row)
        assert prod(fs) == (p+g)//4
        ratios = set()
        for q in fs:
            lucas(q)
        for digits in product((-1, 0, 1), repeat=len(fs)+1):
            a = prod(v for v, e in zip([p]+fs, digits) if e == 1)
            b = prod(v for v, e in zip([p]+fs, digits) if e == -1)
            if (a+b) % g == 0:
                ratios.add(F(a, b))
        if g != k:
            assert not ratios
    assert len(ratios) == 8
    for z in ratios:
        a, b = z.numerator, z.denominator
        assert a*b == prod(bs)
        c, f = (a+b)//k, x//(a*b)
        path = [launch, (u, h*k*l, p*h*l), (s*s*x, x*l, p*h*l),
                tuple(s*s*v for v in (x, p*f*a*c, p*f*b*c))]
        for row in path:
            assert sum(F(1, v) for v in row) == F(4, n)
        assert all(set(r) & set(t) for r, t in zip(path, path[1:]))
    print('three-level escape: six singleton misses; joint K, completions, base gcd', k, len(ratios)//2, f)


if __name__ == '__main__':
    check_small()
    escape()
    try_replacements()
    prime_window_test()
    four_moves()
    other_branch()
    small_cut_test()
    multi_window_test()
    joint_escape()
