"""Exact nearest-shell test at the small split primes (not a full II_1 search)."""
from pathlib import Path
from math import isqrt, log


def shells(n):
    bound = int(log(n)**2)
    for r in range(3, bound + 1, 4):
        if any(r % d == 0 for d in range(3, isqrt(r)+1, 2)):
            continue
        if pow(n, (r-1)//2, r) != r-1:
            continue
        B = pow(-n, (r+1)//4, r)
        if B % 2:
            B = r-B
        assert 0 < B < r and B % 2 == (n+B*B) % r == 0
        f = max(1, (r+B)//(2*B))
        k = 2*f*B-r
        assert abs(k) <= B and k % 4 == 1
        if k == 1:
            b = B//2
            D = f*((n+B*B)//r)-b
            x, y, z = b*D, n*b*f, n*D*f
            assert D > 0 and 4*x*y*z == n*(x*y+y*z+z*x)
        yield (abs(k), k, r, B, f)


def inputs(name):
    path = Path('data/z58/screens') / (name+'.txt')
    return [int(s.split()[0]) for s in path.read_text().splitlines() if s and not s.startswith('#')]


for name in ['star_prime_zeros', 'gstar_zeros', 'r8_zeros_1e10', 'composite_zeros_le8e6']:
    rows = [list(shells(n)) for n in inputs(name)]
    print(name, len(rows), sum(bool(r) for r in rows), sum(bool(r) and min(r)[0] == 1 for r in rows))
for n in [241, 3361, 11119687681, 3153419441929, 3189177846574333650961]:
    rows = list(shells(n))
    print(n, len(rows), min(rows, default=None))
