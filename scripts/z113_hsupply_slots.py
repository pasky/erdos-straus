"""Finite certificate for an unbounded rectangle component. See HSUPPLY §6."""

from collections import Counter
from math import gcd, isqrt
from typing import NamedTuple


p = 66529
P = (p - 1) // 4


def factor(n):
    out = Counter()
    r = 2
    while r * r <= n:
        while n % r == 0:
            out[r] += 1
            n //= r
        r = 3 if r == 2 else r + 2
    if n > 1:
        out[n] += 1
    return out


def square_divisors(factors):
    values = [1]
    for r, e in factors.items():
        block = values[:]
        for _ in range(2 * e):
            block = [r * d for d in block]
            values.extend(block)
    return values


def coprime_pairs(x):
    """All ordered coprime u,v with uv dividing x², by assigning prime powers."""
    pairs = [(1, 1)]
    for r, e in factor(x).items():
        old = pairs[:]
        for i in range(1, 2 * e + 1):
            f = r**i
            pairs.extend((f * u, v) for u, v in old)
            pairs.extend((u, f * v) for u, v in old)
    return pairs


class Walk(NamedTuple):
    # z0 is a minimum, z1 the smaller of its neighbors, T*z[j] - C = z[j-1]+z[j+1].
    z0: int
    z1: int
    T: int
    C: int

    def neighbors(self, limit):
        """All vertices up to limit with both neighbors, allowing repetitions."""
        x, y, T, C = self
        z = T * x - C - y
        assert T > 2 and x <= y <= z and x < z
        if x > limit:
            return
        yield x, y, z
        for b in (y, z):
            a = x
            while b <= limit:
                c = T * b - C - a
                assert c > b
                yield b, a, c
                a, b = b, c

    def residues(self, modulus):
        x, y, T, C = self
        x0, y0 = x % modulus, y % modulus
        x, y = x0, y0
        seen = set()
        for _ in range(modulus * modulus):
            seen.add(x)
            x, y = y, (T * y - C - x) % modulus
            if (x, y) == (x0, y0):
                return seen
        raise AssertionError('invertible recurrence did not return')


def rectangles():
    bound = (P + 1 + isqrt(2 * (P + 1)**2 - 1)) // 2
    for s in range(1, bound + 1):
        k, x = 4 * s - 1, P + s
        for M in square_divisors(factor(4 * s) + factor(x)):
            t, rem = divmod(x + M, k)
            if rem or t < s:
                continue
            N, rem = divmod((x + t)**2, M)
            if rem:
                continue
            assert N > 1 and M == 4 * s * t - s - t - P
            T, C = 4 * N - 2, N + 2 * P
            if T * s - C >= 2 * t:
                yield Walk(s, t, T, C)


def doubles():
    for x in range(P + 1, 2 * p // 3 + 1):
        k = 4 * x - p
        for u, v in coprime_pairs(x):
            if u > v:
                continue
            F, rem = divmod(u + v, k)
            if rem or v > 2 * x * F:
                continue
            D = x * x * F * F // (u * v)
            y, z = D * u // F, D * v // F
            assert y * z == D * x * x and y + z == D * k
            T = 16 * D - 2
            # Compare x-P with a rectangle slot, so use the shifted recurrence.
            w = Walk(x - P, 4 * y - x - P, T, 4 * D * p - (T - 2) * P)
            yield w, D, (x, u, v, F)


def separate(left, right, cap):
    """Prove all left/right slot sets disjoint; no height cutoff on indices."""
    pending = {(i, j) for i in range(len(left)) for j in range(len(right))}
    for m in range(2, cap + 1):
        a = {i: left[i].residues(m) for i in {i for i, _ in pending}}
        b = {j: right[j].residues(m) for j in {j for _, j in pending}}
        pending = {(i, j) for i, j in pending if a[i] & b[j]}
        if not pending:
            return m
    raise AssertionError(f'not separated: {sorted(pending)[:5]}')


def solutions():
    for x in range(P + 1, 3 * p // 4 + 1):
        k, n = 4 * x - p, p * x
        for d in square_divisors(factor(x) + Counter({p: 1})):
            if d <= n and (n + d) % k == 0 and (n + n * n // d) % k == 0:
                y, z = (n + d) // k, (n + n * n // d) // k
                if x <= y:
                    assert 4 * x * y * z == p * (x * y + x * z + y * z)
                    yield x, y, z


def main():
    assert factor(p) == {p: 1}
    all_rect = list(rectangles())
    # Small witnesses prove inclusions only. The modular cut proves completeness.
    slots = [{s for s, _, _ in w.neighbors(p)} for w in all_rect]
    reached = {1}
    while True:
        new = reached.union(*(v for v in slots if v & reached))
        if new == reached:
            break
        reached = new
    inside = [w for w, v in zip(all_rect, slots) if v & reached]
    outside = [w for w, v in zip(all_rect, slots) if not v & reached]
    print('rectangle walks, inside, outside:', len(all_rect), len(inside), len(outside))
    print('cut last modulus:', separate(inside, outside, 820))
    Ns = {(w.T + 2) // 4 for w in inside}
    assert all(w.z0 % 2 == w.z1 % 2 == 1 for w in inside)
    assert all(N % 4 == 2 for N in Ns)
    print('N:', *sorted(Ns))

    double_rows = list(doubles())
    print('doubled walks:', len(double_rows))
    print('cut to x-P last modulus:', separate(inside, [w for w, _, _ in double_rows], 287))
    ys, basic = set(), set()
    for w, D, (x, a, c, F) in double_rows:
        if x % (a * c) == 0:
            J = x // (a * c)
            basic.update((J * (a + F)**2, J * (c + F)**2))
        for s, s1, s2 in w.neighbors(4 * D * D - P):
            for b in (s1, s2):
                Y, rem = divmod(2 * P + s + b, 4 * (P + s))
                if rem == 0:
                    ys.add(Y)
    print('doubled integral Y, basic N overlaps:', len(ys), sorted(basic & Ns))
    triples = list(solutions())
    den = {d for triple in triples for d in triple}
    forbidden = ys | {d - P for d in den} | {d // p for d in den if d % p == 0}
    assert not any(s in forbidden for w in inside for s, _, _ in w.neighbors(max(forbidden)))
    print('sorted ES triples, denominators:', len(triples), len(den))
    print('all retained-slot exclusions verified')
    for J, c in ((2, 1706), (128, 26)):
        assert 4 * J * 5 * c == p + 5 + c
        assert tuple(sorted((5 * J * c, p * J * c, p * J * 5))) in triples
    print('ray escape verified')


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('run without -O')
    main()
