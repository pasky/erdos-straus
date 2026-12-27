"""MIXGCD: finite test of all first-shell resplits at a phase-one prime root.

Uses Python integers and Fractions; no prime tables or solution files needed.
"""

from collections import defaultdict
from fractions import Fraction as F
from itertools import permutations
from math import gcd, isqrt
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


if __name__ == '__main__':
    check_small()
    escape()
    try_replacements()
    prime_window_test()
