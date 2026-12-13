"""Finite obstruction tests for notes/z102/RECORD.md. No census, stdlib only."""
from fractions import Fraction
from math import gcd, isqrt, prod


def prime(n):
    return n >= 2 and all(n % i for i in range(2, isqrt(n) + 1))


def divisors(factors):
    ds = [1]
    for r in sorted(set(factors)):
        assert prime(r)
        ds = [d * r**k for d in ds for k in range(factors.count(r) + 1)]
    return sorted(ds)


def opposite_pairs(x, j):
    # Full Type II at x=(p+j)/4, via r | x², r = -x mod j.
    return [r for r in range(j - x % j, x*x + 1, j) if x*x % r == 0]


def small(p):
    # z99 RECORDS §2 first-eligible-y bound; exact sort with ties.
    assert prime(p)
    signs = [pow(i, p//2, p) for i in range(p)]
    rows = []
    for d in range(1, p//2 + 2):
        for x in range(p//(4*d) + 1, p//(2*d) + 2):
            j = 4*d*x - p
            y = max(x, p*x//j + 1)
            while signs[x] + signs[y % p] != p:
                y += 1
            n = j*y - p*x
            rows.append((y, Fraction(n, x*y), x, d, n, j))
    best = 4
    records = []
    for y, gap, x, d, n, j in sorted(rows):
        if gap <= best:
            best = gap
            records.append((y*y*gap, x, y, d, n, j))
            assert n//gcd(x, y) > 3 or p*d*x*y % n == 0
    print(p, len(records), 'min y²G:', min(records))
    if p == 2521:
        assert len(records) == 23
        assert all(not opposite_pairs(x*d, j) for _, x, y, d, n, j in records)
        assert [(d*n, j) for _, x, y, d, n, j in records if p*d*x*y % n == 0] == [(76, 1583)]*2
        assert [j for j in range(3, isqrt(p*p + 44)+1, 4) if (p*p+44) % j == 0] == [3, 15]
    else:
        assert len(records) == 27 and min(records)[0] == Fraction(39, 8)


def masked():
    p = 42401209
    assert p % 840 == 529 and prime(p)
    assert [a for a in range(1, 24) if pow(a, p//2, p) == p-1] == [13, 23]
    slots = {}
    for t, factors in [(13, [17, 47, 2250140831867]), (23, [3, 3, 3, 66587500913399])]:
        N = p*p + 4*t
        assert prod(factors) == N
        for j in divisors(factors):
            if j*j > N or j % 4 != 3:
                continue
            X, Y = (p+j)//4, (p+N//j)//4
            assert 4*X*Y - p*(X+Y) == t and pow(X*Y, p//2, p) == p-1
            xf = {3: [7, 1514329], 27: [19, 23, 127, 191],
                  47: [2, 3, 1766719], 799: [2, 11, 151, 3191]}[j]
            assert prod(xf) == X
            ds = divisors(xf*2)
            assert all((r + X) % j for r in ds)
            assert any((r + p*X) % j == 0 for r in ds) == (j == 27)
            assert (X*Y % t == 0) == (j == 27)
            assert gcd(X, Y) == (23 if j == 27 else 1)
            print('T j X Y', t, j, X, Y)
            slots[j] = X, Y
    assert set(slots) == {3, 27, 47, 799}
    X, Y = slots[27]
    for d, j in [(1, 47), (23, 799)]:
        U, V = slots[j]
        assert d*V < Y and 13*X*Y < 23*d*U*V
        print('lift', d, 'blocked by', j)


def examples():
    for p, q in [(83449, 13), (66529, 13), (2521, 11)]:
        assert prime(p) and next(i for i in range(2, p) if pow(i, p//2, p) == p-1) == q
    assert (83449**2 + 52) % 10931 == (83449 + 10931) % 52 == 0
    p = 66529
    X, Y, U, V = 18335, 179094, 18404, 172767
    assert X == 965*19 and Y == 9426*19 and 9426*6 <= p
    assert pow(19, p//2, p) == p-1
    assert 4*X*Y - p*(X+Y) == 19 and 4*X-p == 6811
    assert 4*U*V - p*(U+V) == 13 and 4*U-p == 7087
    assert V < Y and 13*X*Y < 19*U*V
    assert (2521**2 + 4*68) % 31 == 0 and 638*2//29 in opposite_pairs(638, 31)


if __name__ == '__main__':
    examples()
    small(1129)
    small(2521)
    masked()
