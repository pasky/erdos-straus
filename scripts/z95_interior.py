"""Finite pressure checks for notes/z95/INTERIOR.md. Pure integer arithmetic."""
from fractions import Fraction
from itertools import combinations_with_replacement
from math import isqrt, prod


def prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n) + 1))


def divs(factors):
    s = {1}
    for x in factors:
        s |= {x * d for d in s}
    return s


def check_terminal():
    # Real residue modulo 9. Each letter in N is 3 mod 4.
    # Two searches: multiply a subset directly; or start with F and
    # divide by its selected letters, multiply by those from V.
    def avoids(left, right):
        for start in [1, 8]:
            reached = {(start, 0)}
            for i, x in enumerate(left + right):
                y = pow(x, -1, 9) if start == 8 and i < len(left) else x
                reached |= {(a*y % 9, 1-k) for a, k in reached}
            if (8, 1) in reached:
                return False
        return True

    def words(n):
        return list(combinations_with_replacement((2, 4, 5, 7), n))

    for n in (6, 7):
        trials = [(a, b) for i in range(n+1) for a in words(i) for b in words(n-i)]
        miss = [(a, b) for a, b in trials if avoids(a, b)]
        print(n, 'letters:', len(trials), 'lists;', len(miss), 'avoid;', miss[:1])
        assert bool(miss) == (n == 6)


def example():
    h, d = 27, 647
    left = (7, 7, 23, 31)
    right = (7, 7, 67, 167)
    aux = (5, 11, 373, 17291)
    assert all(map(prime, left + right + aux))
    F, V, M = map(prod, (left, right, aux))
    p = F*V - 4*h
    assert F == 2*d*h-1 and M == d*V-2 and p*d+2 == F*M
    assert prime(p) and p % 840 == 529
    print('charge two', p, F, V, M)
    for row in left, right:
        assert all(x % 4 == 3 and x % 9 not in (1, 8) for x in row)
        assert not any(t % 4 == 3 and t % 9 in (1, 8) for t in divs(row))
    for row, mod in [(left + right, 4*h), (left + aux, 8*d), (left + right, 36)]:
        ds = sorted(x for x in divs(row) if (x + 1) % mod == 0)
        print('target -1 mod', mod, ds)
        if mod != 36:
            assert not ds
        else:
            assert ds
            for D in ds:
                Q = F * V // D
                X = (p+Q)//4
                Y = p*(X+h)//Q
                Z = p*(X+X*X//h)//Q
                assert Fraction(4, p) == sum(Fraction(1, x) for x in (X, Y, Z))
                print(D, Q, X, Y, Z)


if __name__ == '__main__':
    check_terminal()
    example()
