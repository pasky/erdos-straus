"""Primitive cofactor-sharing diagnostics for JOINT §6, not an ES census."""
from collections import defaultdict
from itertools import product
from math import gcd
from sympy import divisors


def check(p, T, interior=False):
    assert p > T
    M = (p-1)//4
    left, right = defaultdict(list), defaultdict(list)
    rows = {}
    for i, j in product(range(1, T+1), repeat=2):
        if gcd(i, j) != 1 or (interior and (M % i == 0 or M % j == 0)):
            continue
        N = p*i+j
        for k in divisors(N):
            f = N//k
            for mode, B, m, base in [(1, i, j, p), (2, j, i, 1)]:
                if (k+base) % (4*m):
                    continue
                L = (k+base)//(4*m)
                h = (4*f*L-1)//p if mode == 1 else 4*f*L-p
                assert 4*f*L == (p*h+1 if mode == 1 else p+h)
                assert B == m*h-f and h > 0 and h % 4 == 3
                assert 4*B*L == k*h+base-p-1
                assert gcd(B, m) == 1 and (k+base) % (4*m*B) == 4*m*(L % B)
                key = mode, k, h
                assert key not in rows
                rows[key] = (N, B, m, L, L % B == 0)
                left[k].append(key)
                right[f].append(key)
                if mode == 2 and L % B == 0:
                    e = L//B
                    assert k*h == p+4*e*B*B and (h*m-B) == f
    def multi(groups):
        return {key for ks in groups.values() if len({rows[z][0] for z in ks}) > 1 for key in ks}
    def stat(keys):
        return (len(keys), sum(rows[key][-1] for key in keys))
    same, cross, twins = set(), set(), set()
    for f, keys in right.items():
        for a in keys:
            mode, k, h = a
            for b in keys:
                if a == b:
                    continue
                if mode == b[0]:
                    assert h < 2*T
                    same.add(a)
                elif k == b[1]:
                    assert rows[a][0] == rows[b][0]
                    assert rows[a][-1] == (M % rows[a][1] == 0)
                    twins.add(a)
                else:
                    assert f <= T*T
                    cross.add(a)
    l, r = multi(left), multi(right)
    assert r == same | cross
    assert all(k < T*T for mode, k, h in l)
    if p >= T**4:
        assert not l & r
    print(p, T, 'offM' if interior else 'all', *(stat(keys) for keys in (rows, l, r, same, cross, twins, l & r)))


if __name__ == '__main__':
    print('p T (primitive, paid): all left right sameRight crossRight sameProduct both')
    for p in (1201, 3361, 83449, 1724209, 8813281, 183783601):
        check(p, 40)
        check(p, 40, True)
