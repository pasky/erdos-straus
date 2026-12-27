"""FLOW §17: arithmetic check of the full marked list, not a graph or mask simulation."""
from math import gcd, isqrt, lcm
from z114_eisen_theta import solutions, splits


def divisors(n):
    for i in range(1, isqrt(n) + 1):
        if n % i == 0:
            yield i
            if i*i != n:
                yield n//i


def marked(p):
    return {h for h in range(1, isqrt(p)+1) if 2*(2*h-1)*(p//(4*h)+1) < p}


def pairs(p, marks):
    cross, same = set(), set()
    for h in marks:
        for l in marks:
            if any((q+1) % (4*lcm(h, l)) == 0 for q in divisors(p+4*h*l)):
                cross.add((h, l))
            for t in divisors(h+l):
                v, rem = divmod(p*t+h+l, 4*h*l)
                if not rem and (v*gcd(h, l)) % t == 0:
                    assert v >= 2
                    same.add((h, l))
    return cross, same


def tapes(p, marks):
    cross, same = set(), set()
    for a, b, d, D in solutions(p):
        for k, m in splits(D):
            u, w, s, r = k*a, k*b, m*b, m*a
            assert min(u, s) in marks and min(w, r) in marks
            if u in marks:
                if r in marks:
                    cross.add((u, r))
                if w in marks:
                    assert d*m >= 2
                    same.add((u, w))
    return cross, same


if __name__ == '__main__':
    print('p marked crossed same nearest-max')
    for p in (13, 17, 37, 97, 193, 241, 409, 577, 1621, 3361, 7681, 31081):
        assert p % 4 == 1 and all(p % i for i in range(2, isqrt(p)+1))
        marks = marked(p)
        cross, same = pairs(p, marks)
        assert (cross, same) == tapes(p, marks)
        print(p, len(marks), len(cross), len(same), min(map(max, cross | same)))
