"""Finite certificates for UNROLL §§3–6. Python integers, no dependencies."""

from math import gcd, isqrt
from typing import NamedTuple


class Walk(NamedTuple):
    x: int  # minimum
    y: int  # smaller neighbor, at index 1
    n: int  # trace label N

    def other(self, p, x, y):
        return (4 * self.n - 2) * x - self.n * p - y

    def at(self, p, i):
        x, y = self.x, self.y
        if i < 0:
            y = self.other(p, x, y)
        for _ in range(abs(i)):
            x, y = y, self.other(p, y, x)
        return x

    def below(self, p, bound):
        x, y = self.x, self.y
        z = self.other(p, x, y)
        assert x <= y <= z and x < z
        if x <= bound:
            yield x, x + y, x + z
        for b in (y, z):
            a = x
            while b <= bound:
                c = self.other(p, b, a)
                assert b < c
                yield b, b + a, b + c
                a, b = b, c

    def classes(self, p, m):
        u, v = self.x % m, self.y % m
        x, y = u, v
        t, c = (4 * self.n - 2) % m, self.n * p % m
        first, sums = set(), set()
        for _ in range(m * m):
            first.add(x)
            sums.add((x + y) % m)
            x, y = y, (t * y - c - x) % m
            if x == u and y == v:
                return first, sums
        raise AssertionError('no period')

    def ratios(self, p):
        x, y = self.x, self.y
        slots = (x, x + y, x + self.other(p, x, y))
        return {u * pow(v, -1, p) % p for i, u in enumerate(slots)
                for j, v in enumerate(slots) if i != j}


def prime(p):
    return p > 1 and all(p % j for j in range(2, isqrt(p) + 1))


def lists(p):
    # Enumerate unordered coprime a,b with ab | (2X)^2. If either is even,
    # put the 2-power on a only. If both are odd, require a <= b.
    lp = [0] * p
    for i in range(2, p):
        if not lp[i]:
            lp[i::i] = [i] * ((p - 1) // i)
    for x in range(p // 4 + 1, p):
        t = x
        pairs = [(1, 1)]
        e = 2
        while t % 2 == 0:
            e += 2
            t //= 2
        pairs.extend((1 << j, 1) for j in range(1, e + 1))
        while t > 1:
            q = lp[t]
            old = pairs.copy()
            w = 1
            while t % q == 0:
                w *= q * q
                t //= q
            while w > 1:
                for a, b in old:
                    pairs.append((a * w, b))
                    pairs.append((a, b * w))
                w //= q
        f = 4 * x - p
        for a, b in pairs:
            if a % 2 and a > b:
                continue
            if (a + b) % f:
                continue
            h = (a + b) // f
            if max(a, b) > 2 * h * x:
                continue
            j, rem = divmod(4 * x * x, a * b)
            assert not rem and gcd(a, b) == 1
            n = j * h * h
            s, t = sorted((j * h * a, j * h * b))
            assert 2 * x <= s and s * t == 4 * n * x * x and s + t == n * f
            yield Walk(x, s - x, n), (a, b, h)


def separate(p, left, right, cap=500):
    # Targets 0,1,2,3 compare X:X, X:S, S:X, S:S. Target 4 compares S/N:S'/N'.
    pending = {(i, j, k) for i in range(len(left)) for j in range(len(right))
               for k in range(5)}
    ratios = [w.ratios(p) for w in right]
    for w in left:
        a = w.ratios(p)
        assert all(w.n != v.n and a.isdisjoint(b) for v, b in zip(right, ratios))
    for m in range(2, cap + 1):
        first = {i: left[i].classes(p, m) for i in {i for i, _, _ in pending}}
        second = {j: right[j].classes(p, m) for j in {j for _, j, _ in pending}}
        new = set()
        for i, j, k in pending:
            if k < 4:
                hit = not first[i][k // 2].isdisjoint(second[j][k % 2])
            else:
                a, b = left[i].n, right[j].n
                g = gcd(a, b)
                hit = not {s * (b // g) % m for s in first[i][1]}.isdisjoint(
                    t * (a // g) % m for t in second[j][1])
            if hit:
                new.add((i, j, k))
        pending = new
        if not pending:
            return m
    raise AssertionError('unseparated walks')


def no_payment(p, w):
    sites = []
    for x, s, t in w.below(p, 2 * p * p):
        sites.append(x)
        assert s % (4 * x) or t % (4 * x)
        for u in (s, t):
            assert (p * (u + p * w.n)) % (4 * u)
    # Separate direct (MINWIND) convention, not the slot pair test.
    for f in range(3, 2 * p + 1, 4):
        if w.n % f == 0:
            d = w.n**2 - (p + f) * (w.n // f)
            assert d < 0 or isqrt(d)**2 != d
    print(w, 'checked', sorted(sites))


def unramified(p, w, q, order, index):
    assert gcd(q, p * w.n * (w.n - 1)) == 1
    assert w.at(p, index) % q == w.at(p, index + 1) % q == 0
    a, b, c, d = 1, 0, 0, 1
    for i in range(1, order + 1):
        a, b, c, d = c, d, (4 * w.n - 2) * c - a, (4 * w.n - 2) * d - b
        assert (i == order) == ((a % q, b % q, c % q, d % q) == (1, 0, 0, 1))
    assert any(x % (q * q) for x in (a - 1, b, c, d - 1))


def corners():
    p = 753001
    assert prime(p)
    rows = list(lists(p))
    table = dict(rows)
    assert len(rows) == len(table) and all(w.n % p for w in table)
    print('all walks', len(rows))
    joint = [Walk(188617, 97230419, 15603291), Walk(188870, 57455530, 15603291),
             Walk(188870, 57370104, 2786531506)]
    base = [Walk(648351, 1036453, 2)]
    for left in (joint, base):
        for w in left:
            print('split', table[w])
            no_payment(p, w)
        print('last separating modulus', separate(p, left, [v for v in table if v not in left]))
    fresh = [q for q in range(8, 20) if prime(q)
             and all(0 not in w.classes(p, q)[0] for w in joint[:2])
             and 0 in joint[-1].classes(p, q)[0]]
    assert fresh == [19]
    w = joint[-1]
    assert all(w.at(p, i) % 19 for i in range(-7, 8))
    unramified(p, w, 19, 20, -9)
    z = w.at(p, -8)
    assert z % 38 == 0 and w.x % 2 == 0
    m = (p + 7) // 4
    assert (-p) % 76 == 7 and m == 76 * 2477
    assert (1 + 76) % 7 == (1 + 19 * p) % 7 == 0
    print('new factor', z, 'divisible by 38')


def small():
    p = 2521
    assert prime(p)
    table = dict(lists(p))
    original = Walk(646, 39786, 1862)
    alt = Walk(646, 27098, 9792)
    assert table[original] == (152, 289, 7) and table[alt] == (17, 361, 6)
    assert [w for w in table if w.n == original.n] == [original]
    banned = (7, 29, 43, 53, 163)
    for q in banned:
        assert prime(q) and 0 not in original.classes(p, q)[0]
    # At any paid primitive ratio AB divides (p+h)/4 or (ph+1)/4.
    # Exhaust both tests instead via all sorted integral triples.
    count = 0
    for x in range(p // 4 + 1, 3 * p // 4 + 1):
        f = 4 * x - p
        divs = [d for d in range(1, x + 1) if x % d == 0]
        for d in {i * j * e for i in divs for j in divs for e in (1, p, p * p)}:
            if d > p * x or (p * x + d) % f:
                continue
            y = (p * x + d) // f
            z = (p * x + (p * x)**2 // d) // f
            if y < x:
                continue
            assert 4 * x * y * z == p * (x * y + x * z + y * z)
            pair = (y, z) if y % p == z % p == 0 else (x, y if y % p else z)
            a, b = pair
            prod = a * b // gcd(a, b)**2
            assert any(prod % q == 0 for q in banned)
            count += 1
    assert count == 9
    # R2: two universal starts, and the tie in the second component.
    start = Walk(2173, 3445, 2)
    t = (p + 3) // 4
    right = Walk(t, t * (2 * t - 1), 2 * t * t)
    tie = Walk((p + 1) // 2, (p + 1) // 2, p + 1)
    assert table[start] == (3362, 2809, 1)
    assert table[right] == (2, 1, 1) and table[tie] == (p + 1, 1, 1)
    print('2521: last separating modulus', separate(p, [start],
                                                     [v for v in table if v != start], 1200))
    no_payment(p, start)
    for w, i in ((start, 54), (right, 30), (tie, 26)):
        x, y = w.at(p, i), w.at(p, i + 1)
        assert gcd(x, y) % 159 == 0 and (x + y) % 318 == 0
    assert p + 23 == 4 * 2 * 2 * 159 and (2 + 159) == 23 * 7
    unramified(p, alt, 29, 28, -3)
    assert alt.at(p, -2) == 23024739718 and alt.at(p, -2) % 58 == 0
    assert p + 31 == 4 * 11 * 2 * 29 and 15 * p + 1 == 4 * 326 * 29
    print('2521: obstructed primitive pairs', count)

    p = 20521
    assert prime(p)
    w = Walk(5148, 1489950, 15486262)
    assert dict(lists(p))[w] == (59488, 81, 839)
    for q in (29, 59):
        assert prime(q) and (w.n - 1) % q == 0
        assert all(w.at(p, i) % q for i in (-1, 0, 1))
    assert all(w.at(p, i) % (29 * 59) == 0 for i in (187, 188))
    x, r = 26, 9
    for i in range(129):
        if i % 2:
            r = 4 * 22 * 839 * x - r
        else:
            x = 839 * r - x
    assert 22 * x * r == w.at(p, 129) and x % 29 == r % 59 == 0
    assert p + 11 == 4 * 3 * 29 * 59 and 29 + 59 == 11 * 8
    print('20521: adjacent factors at 187,188 checked')


if __name__ == '__main__':
    small()
    corners()
