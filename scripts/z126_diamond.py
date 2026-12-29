"""Check the DIAMOND finite control; stdin is the output of z126_diamond.c."""
from collections import Counter
from fractions import Fraction as R
from math import gcd, isqrt
import sys


def divisors(n):
    for i in range(1, isqrt(n) + 1):
        if n % i == 0:
            yield i
            if i * i != n:
                yield n // i


def refits(p, A, B, E):
    """Necessary conditions only. Ignore tape assignments and deep seam conditions."""
    def arms(s):
        for i in range(max(0, s - 6), min(s, 6) + 1):
            j = s - i
            a = E[i][j]
            x = E[i - 1][j] if i else p * j
            y = E[i][j - 1] if j else p * i
            if s == 0:
                yield 1, 0, R(0)
                continue
            assert s >= 2  # one-step arms use a separate unbounded-scale test
            F = ([A + 1] + [2] * 5)[:i]
            G = ([B + 1] + [2] * 5)[:j]
            L = F[::2] + G[1::2]
            H = G[::2] + F[1::2]
            g, h = gcd(*L) // 2, gcd(*H) // 2
            for d in divisors(g * h):
                t = R(d, g)
                aa = a * t ** (i % 2 - j % 2)
                xx = x * t ** ((i - 1) % 2 - j % 2)
                yy = y * t ** (i % 2 - (j - 1) % 2)
                assert aa.denominator == xx.denominator == yy.denominator == 1
                cost = sum(L) * t + sum(H) / t + (xx + yy) / aa
                for choice in {xx, yy}:
                    yield int(aa), int(choice), cost

    def edge(a, b):
        return R(a * a + b * b + p, a * b)

    def bridges(m, a, x, c, z):
        if m == 0:
            if a == c and (x + z) % (2 * a) == 0:
                yield 0
        elif m == 1:
            if (c + x) % (2 * a) == (a + z) % (2 * c) == 0:
                yield edge(a, c)
        elif (x - z) % (2 * gcd(a, c)) == 0:
            g = gcd(a, c)
            M = 2 * a * (c // g)
            b0 = (-x + 2 * a * ((x - z) // (2 * g)) * pow(a // g, -1, c // g)) % M
            assert (b0 + x) % (2 * a) == (b0 + z) % (2 * c) == 0
            for n in ((a + c) // 2, p + a * c):
                for b in range(b0 or M, n + 1, M):
                    if n % b == 0:
                        yield edge(a, b) + edge(b, c)

    def one_arm(m, c, z):
        """Return action from 1 through a fresh first arm and m more steps to c."""
        for x in (1, p):
            if m == 0:
                if (x + z) % (2 * c) == 0:
                    yield edge(1, c)
            elif m == 1:
                for a in divisors((c + x) // 2):
                    if a % 2 == 0 and (a + z) % (2 * c) == 0:
                        yield edge(1, a) + edge(a, c)
            else:
                # Straight: b <= (a+c)/2. Mixed: take the smaller of the two
                # alternatives, b <= sqrt(p+ac). In both cases a < p.
                assert c <= p - 4
                for b in range((-z) % (2 * c) or 2 * c, (p + c) // 2 + 1, 2 * c):
                    for a in divisors((b + x) // 2):
                        if a % 2 or a >= p:
                            continue
                        if (a+c) % (2*b) == 0 or (b*b <= p+a*c and (p+a*c) % b == 0):
                            yield edge(1, a) + edge(a, b) + edge(b, c)

    for m in range(3):
        costs = []
        for c, z, right in arms(11 - m):
            for added in one_arm(m, c, z):
                costs.append(added + right)
        for s in range(13 - m):
            if s == 1 or 12 - m - s == 1:
                continue
            for a, x, left in arms(s):
                for c, z, right in arms(12 - m - s):
                    for added in bridges(m, a, x, c, z):
                        costs.append(left + added + right)
        assert set(costs) == {31584}
        print('bridge length, necessary hits, cost:', m, len(costs), costs[0])


def check():
    p = 62_253_361
    assert p % 840 == 121 and set(divisors(p)) == {1, p}
    assert set(divisors(36 * p + 1)) == {1, 47119, 47563, 36 * p + 1}
    assert set(divisors(20 * p + 1)) == {1, 3, 415022407, 20 * p + 1}
    A, B = 2 * 3927 - 1, 2 * 3964 - 1
    L = (A + B) // 6
    assert A * B + L == p and 6 * L == A + B
    E = [[1 + i * A + j * B - i * j * L for j in range(7)] for i in range(7)]
    assert E[6][6] == 1 and E[5][6] == 2 * 3964 and E[6][5] == 2 * 3927
    refits(p, A, B, E)
    raw = set(t for row in E for t in row)
    assert all(0 < t < p for t in raw)
    source = set()

    def mark(x):
        source.update((x % p, -x % p, pow(x, -1, p), -pow(x, -1, p) % p))

    for a in raw:
        for b in raw:
            mark(a * b)
            mark(a * pow(b, -1, p))
    print('distinct labels, projective products/ratios:', len(raw), len(source))
    for i in range(7):
        mark(A - i * L)
        mark(B - i * L)
    mark(L)

    seen, target = set(), set()
    lengths = []
    for line in sys.stdin:
        tag, *nums = line.split()
        a, b, c, D = map(int, nums)
        assert tag in ('I', 'II') and 1 <= a <= b and c > 0 and D > 0 and gcd(a, b) == 1
        assert (a + b) % c == 0
        h = (a + b) // c
        if tag == 'I':
            assert 4 * D * a * b == p * h + 1
            xyz = D * a * c, D * b * c, p * D * a * b
            sub = p
        else:
            assert 4 * D * a * b == p + h
            xyz = D * a * b, p * D * a * c, p * D * b * c
            sub = 1
        x, y, z = xyz
        assert 4 * x * y * z == p * (x * y + y * z + z * x)
        assert (tag, a, b, c, D) not in seen
        seen.add((tag, a, b, c, D))
        for u in (h, 4 * D * a * c - sub, 4 * D * b * c - sub):
            target.add(u % p)
        for k in divisors(D):
            for u in (a, b, c):
                target.add(2 * k * u % p)
            if tag == 'II':
                lengths.append(((k + D // k) * (a + b + c), a, b, c, D, k))
    print('canonical tuples:', Counter(t[0] for t in seen))
    print('least length, a,b,c,D,k:', min(lengths))
    print('source, target, intersection:', len(source), len(target), len(source & target))
    assert not (source & target)
    # Distinct from the mixed second difference -L: opposite middles of each diamond.
    old_size = len(source)
    for i in range(6):
        for j in range(6):
            mark(E[i+1][j] - E[i][j+1])
    print('added flip residues, new intersection:', len(source) - old_size, sorted(source & target))
    assert source & target == {74, pow(74, -1, p)}
    assert min(lengths)[0] > 2 * (3927 + 3964) + 10


if __name__ == '__main__':
    check()
