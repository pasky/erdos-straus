"""Finite witnesses and one scale check for notes/z117/MACH386.md (stdlib only)."""

from itertools import product
from math import gcd, isqrt, prod
from pathlib import Path


def prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n) + 1))


def trace(n, t, s):
    N = 1 + t * n
    assert (s + N + 1) % (t*t) == 0 and gcd(s, N) == 1
    assert 0 < s <= N and s*s > 4*N
    D = (s*s - 4*N) // (t*t)
    assert isqrt(D)**2 < D
    if prime(n):
        assert pow(D, (n-1)//2, n) == 1
    return D


def orbits():
    path = Path(__file__).resolve().parents[1] / 'data/z58/screens/star_prime_zeros.txt'
    controls = [int(x) for x in path.read_text().splitlines() if x and x[0].isdigit()]
    traces = [26, 282, 614, 118, 266, 154, 138, 314, 394, 634, 1194, 1322,
              2298, 3386, 4266, 5274, 5274, 9162, 11882]
    for n, s in zip([9, 4545, 131, 241, 3361] + controls, traces, strict=True):
        trace(n, 8 if n in (131, 241) else 4, s)
    print(len(traces), 'quadratic controls')
    for n, rows in [(577, [(4, 1994), (12, 274), (56, 2182)]),
                    (4545, [(4, 2602), (4, 1658), (4, 1226)])]:
        ds = [trace(n, t, s) for t, s in rows]
        root = isqrt(prod(ds))
        assert root**2 == prod(ds)
        print(n, 'discriminants', ds, 'root', root)


def cuts(t, left, right, flip):
    def outputs(factors):
        n, rem = divmod(prod(factors)-1, t)
        assert rem == 0 and prime(n)
        assert len(set(factors)) == len(factors) and all(map(prime, factors))
        table = {e: prod(a**k for a, k in zip(factors, e)) % t
                 for e in product(range(2), repeat=len(factors))}
        return n, table

    assert all((a*b % t == 1 if i in flip else a == b)
               for i, (a, b) in enumerate(zip(left, right, strict=True)))
    n, tab = outputs(left)
    m, new = outputs(right)
    assert n % 840 == m % 840
    c = prod(left[i] for i in flip) % t
    assert c != 1 and c*c % t == 1
    for e, v in tab.items():
        flipped = tuple(1-k if i in flip else k for i, k in enumerate(e))
        assert new[flipped] == c*v % t
    assert t-1 not in tab.values() and t-1 in new.values()
    print('level', t, n, m, 'translation', c, 'target bits',
          [e for e, v in new.items() if v == t-1])


def window(X):
    # J=p, h=4: test v=1 by the complementary divisor b=(p+1)/u.
    primes = bytearray(b'\1')*(3*X+1)
    primes[:2] = bytes(2)
    for k in range(2, isqrt(3*X)+1):
        if primes[k]:
            primes[k*k::k] = bytes((3*X-k*k)//k+1)
    total = hits = 0
    for p in range(X+1, 2*X+1):
        if primes[p]:
            total += 1
            hits += any(b % 4 == 3 and primes[p + (p+1)//b]
                        for a in range(1, isqrt(p+1)+1) if (p+1) % a == 0
                        for b in (a, (p+1)//a))
    print('window', X, hits, 'of', total)


if __name__ == '__main__':
    window(100000)
    orbits()
    cuts(116, (3, 19, 11, 113, 167), (3, 19, 211, 541, 9371), {2, 3, 4})
    cuts(16, (67, 467, 29, 557), (283, 443, 29, 557), {0, 1})
