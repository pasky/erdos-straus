"""Exact small pivot check for VOJTAINV §16 (Python integers only)."""

from math import isqrt


def powers(limit):
    seen = set()
    for base in range(2, isqrt(limit)+1):
        x = base*base
        while x <= limit:
            seen.add(x)
            x *= base
    return seen


def negative_pivots(p):
    assert p % 8 == 1 and all(p % q for q in range(2, isqrt(p)+1))
    for m in range(2, 2*p+2):
        if pow(m, (p-1)//2, p) != p-1:
            continue
        for t in range(1+(-p-1) % m, m+2, m):
            if (m+1) % t == 0:
                yield m, t


if __name__ == '__main__':
    for p in (3361, 59929):
        pp = powers(2*p+2)
        pivots = list(negative_pivots(p))
        sparse = [(m, t) for m, t in pivots if m in pp or m+1 in pp]
        print(f'{p=}: {len(pivots)} pairs; {sparse=}')
        if p == 59929:
            assert (59, 15) in pivots and not sparse
