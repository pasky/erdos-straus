"""Exact local root involutions and the square-class screen (no GRH input)."""
from collections import Counter, defaultdict
from math import gcd, isqrt

from z114_windmill_anchor import divisors
from z114_windmill_pencils import states


def sf(n):
    return n // max(i*i for i in divisors(n) if n%(i*i) == 0)


def roots(p, t, left):
    C = (t + (1 if left else p))//4
    assert gcd(C*p, t) == 1
    S = {}
    for g in divisors(C*C):
        other = C*C//g
        for b in range(1, (t+1)//2):
            if (p+4*g*b*b)%t:
                continue
            r = g*b*pow(C, -1, t)%t
            S[g, b] = other, min(r, t-r)
            u = (p+4*g*b*b)//t
            Y = (u + (p if left else 1))//4
            assert u%4 == 3 and Y*Y%g == 0
            assert (C*C%(g*b*b) == 0) == (Y*Y%(g*b*b) == 0)
    assert all(S[w] == v and sf(v[0]) == sf(w[0]) for v, w in S.items())
    fixed = [v for v in S if v == S[v]]
    if left:
        prime_power = len({d for d in divisors(t) if len(divisors(d)) == 2}) == 1
        assert len(fixed)%2 == (prime_power and pow(t, p//2, p) == p-1)
    else:
        assert not fixed
    return len(S), {sf(g) for g, _ in S}, len(fixed)%2


def exits(p):
    # Ordered D flags by M=(p+k)/4; D | M² and k | M+D.
    charges = Counter()
    by_root = defaultdict(set)
    for M in range(p//4+1, (p+1)//3+1):
        k = 4*M-p
        for D in divisors(M*M):
            if (M+D)%k:
                continue
            G = sf(D)
            w = isqrt(D//G)
            charges[G] += 1
            r = min(w%k, -w%k)
            x, rem = divmod(p+4*G*r*r, k)
            assert not rem and (x+1)%(4*G) == 0 and 0 < 2*r < min(x, k)
            by_root[G, k, r].add(w)
    fixed = []
    for (G, k, r), lifts in by_root.items():
        N = (p+k)//(4*G)
        prime_power = sum(len(divisors(j)) == 2 for j in divisors(k)) == 1
        for w in lifts:
            assert N%w == 0 and N//w in lifts and w*w != N
            edge = ((p+4*G*w*w)//k, k, w)
            mark = crt_turn(p, G, edge, 1) == edge
            assert mark == (prime_power and w//k == (N//w)//k)
            if mark and w*w < N:
                fixed.append((k, G, w, N//w))
        if k*k > p:
            assert len(lifts) == 2 and r in lifts
    print('  CRT K-fixed pairs (k,G,W,V)', sorted(fixed))
    return charges


def first_turn(p, x):
    # Least nonzero representative on each side. Check EVERY x-root,
    # not only the fixed ones. Return counts of nonexits and lost lifts.
    C = (x+1)//4
    nonexit = lost = 0
    for g in divisors(C*C):
        for b in range(1, (x+1)//2):
            if (p+4*g*b*b)%x or C*C%(g*b*b) == 0:
                continue
            nonexit += 1
            k = (p+4*g*b*b)//x
            M = (p+k)//4
            assert k%p and M*M%g == 0
            gg = M*M//g
            r = pow(b, -1, k)
            bb = min(r, k-r)
            assert (4*gg*bb*bb+p)%k == 0
            xx = (4*gg*bb*bb+p)//k
            assert M*M%(gg*bb*bb) and x*xx >= (p+k-1)**2
            lost += xx > isqrt(p)
    return nonexit, lost


def fixed_exits(p):
    # All labels, not just prime powers, and every positive lift.
    direct, turned = [], []
    for b in range(1, isqrt((p+4)//3)+1):
        for x in divisors(p+b*b):
            if x%4 != 3:
                continue
            t = (p+b*b)//x
            k, C = t+b*b, (x+1)//4
            if k > (p+4)//3:
                continue
            assert x*k == p+4*C*b*b and p+k-1 > 2*x
            if C%(b*b) == 0:
                direct.append((x, b, t))
                continue
            for bb in range(1, isqrt(C)+1):
                if C%(bb*bb) == 0 and b*bb%k in (1, k-1):
                    assert (t*bb*bb+1)%k == 0
                    turned.append((x, b, t, bb))
    print('  all S-fixed: direct (x,b,t)', sorted(direct),
          'first K from nonexit (x,b,t,b2)', sorted(turned))


def class_check(p):
    # G=1: ordinary Gauss reduction in parallel with doubly short roots.
    forms = 0
    for a in range(1, isqrt(4*p//3)+1):
        for d in range(a//2+1):
            c, rem = divmod(p+d*d, a)
            if rem == 0 and a <= c:
                forms += 1 if d == 0 or 2*d == a or a == c else 2
    unordered = []
    for w in range(1, (p-1)//4+1):
        n = p+4*w*w
        for x in range(2*w+1 if w%2 else 2*w+3, isqrt(n)+1, 4):
            k, rem = divmod(n, x)
            if rem == 0:
                assert k%4 == 3 and k > x
                unordered.append((x, k, w))
    assert forms == 4*len(unordered)
    print('  G=1 h', forms, 'unordered roots', unordered)


def crt_turn(p, G, edge, side):
    x, k, w = edge
    t = edge[side]
    h, r = divmod(w, t)
    prime = max(d for d in divisors(t) if len(divisors(d)) == 2)
    other = t
    while other%prime == 0:
        other //= prime
    power = t//other
    z = (r - 2*r*other*pow(other, -1, power))%t
    if (2*z > t) ^ (2*r > t) ^ bool(side):
        z = t-z
    v = h*t+z
    if side and 4*G*w*v == p+k and (w+v)%k == 0:
        assert (x+1)%(4*G*w) == 0
        return edge
    j, rem = divmod(p+4*G*v*v, t)
    assert rem == 0 and j%4 == 3
    return (j, k, v) if side else (x, j, v)


def crt_orbit(p, G, start):
    path, seen = [start], {start}
    for e in path:
        for side in (0, 1):
            v = crt_turn(p, G, e, side)
            assert crt_turn(p, G, v, side) == e
            if v not in seen:
                assert len(seen) < 3
                path.append(v)
                seen.add(v)
    fixed = [[e for e in path if crt_turn(p, G, e, side) == e] for side in (0, 1)]
    print('CRT', p, G, path, 'fixed X,K', fixed)


def panel(p):
    odd, charge, chamber = [], set(), set()
    initial = lost = 0
    for t in range(3, isqrt(p)+1, 4):
        roots(p, t, False)
        n, m = first_turn(p, t)
        initial += n
        lost += m
        size, sf_row, mark = roots(p, t, True)
        if mark:
            odd.append((t, size))
            charge.add(sf((t+1)//4))
            chamber |= sf_row
    print('p', p, 'odd rows (x,size)', odd)
    E = exits(p)
    assert E == Counter(x[3] for x in states(p) if x[0] == 0 for _ in range(2))
    print('  nonexit centred lifts', initial, 'outside after K', lost)
    print('  G sources', sorted(charge), 'any in odd rows', sorted(chamber))
    print('  G exits', sorted(E), 'source overlap', sorted(charge & E.keys()),
          'row overlap', sorted(chamber & E.keys()))
    fixed_exits(p)
    if p <= 577:
        class_check(p)


if __name__ == '__main__':
    for prime in (73, 193, 241, 409, 577, 2521, 3001, 3361, 5569, 9601, 21841):
        panel(prime)
    crt_orbit(73, 2, (7, 15, 2))
    crt_orbit(2521, 11, (43, 75, 4))
    crt_orbit(241, 2, (7, 39, 2))
