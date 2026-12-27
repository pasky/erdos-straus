"""Finite checks for z120/EQUIVAR. Standard library only, no probable-prime decisions."""

from collections import Counter
from fractions import Fraction
from itertools import product
from math import gcd, isqrt, prod
from pathlib import Path


# For n >= 10^10 each row gives distinct factors of n-1. Strip them
# with multiplicity; recurse on the remaining prime, if any. Two
# branching nodes in the last certificate need these side branches.
BRANCH = {21738728785210049: [[2, 35291, 9624766577]],
          37341385047497: [[2, 467, 6763, 1477897]]}
PACKETS = [
    ([16879, 4133, 33211, 9973, 24239, 31253, 6379, 26561,
      41897, 22003, 5167, 2441, 36307, 25579], 363449123,
     [[2, 3, 5, 7], [2, 3, 29, 233], [2, 3, 11, 31, 2150209], [2, 17],
      [2, 3, 263, 2017, 1879429], [2, 11677, 3761], [2, 5, 17, 23, 43],
      [2, 3, 13, 127, 511457, 443153]]),
    ([15287, 10163, 9677, 11471, 7927, 25931, 11491, 52067,
      16879, 4133, 5167, 2441, 36307, 25579], 2145013069,
     [[2, 3, 5, 7, 11, 13, 409, 46716433], [2, 11, 29, 116539, 131381],
      [2, 26267, 13565659, 165463169], [2, 277, 5569], [2, 859, 18088387]]),
]


def prime(n, cert=()):
    assert n >= 2
    if n < 10**10:
        assert not cert and all(n % d for d in range(2, isqrt(n) + 1))
        return
    small = cert[0]
    h = n - 1
    for f in small:
        prime(f, BRANCH.get(f, ()))
        assert h % f == 0
        while h % f == 0:
            h //= f
    if h > 1:
        prime(h, cert[1:])
    else:
        assert len(cert) == 1
    # Lucas: a different witness per prime divisor suffices.
    for r in small + ([h] if h > 1 else []):
        assert any(pow(a, n - 1, n) == 1 and gcd(pow(a, (n - 1)//r, n) - 1, n) == 1
                   for a in range(2, 200))


def factors(n):
    out = []
    d = 2
    while d*d <= n:
        while not n % d:
            out.append(d)
            n //= d
        d += 1
    return out + ([n] if n > 1 else [])


def histogram(primes, q):
    out = Counter({1: 1})
    for r in primes:
        assert gcd(r, q) == 1
        out += Counter({r*a % q: v for a, v in out.items()})
    assert out.total() == 1 << len(primes)
    return out


def opposition(out, q):
    cross = sum(v*out[-a % q] for a, v in out.items())
    norm1 = sum(max(v - out[-a % q], 0) for a, v in out.items())
    assert (cross > 0) == (norm1 < out.total())
    return cross, norm1


def split(p, q, a, b):
    x = (p+q)//4
    assert 4*x == p+q and (a+b) % q == 0 and p*x % (a*b) == 0
    y, z = [p*x // d * ((a+b)//q) for d in (a, b)]
    assert sum(Fraction(1, d) for d in (x, y, z)) == Fraction(4, p)


def trade():
    q, m = 1787, 893
    prime(q)
    assert all(pow(2, 2*m//d, q) != 1 for d in (2, 19, 47)) and m == 19*47
    logs = {pow(2, i, q): i for i in range(2*m)}
    a, b = 470, 570
    assert 2*m//gcd(2*m, a) == 19 and 2*m//gcd(2*m, b) == 47
    projected = []
    for bit, (L, r, cert) in enumerate(PACKETS):
        for ell in L+[r]:
            prime(ell)
        assert len(set(L+[3, r])) == 16
        basis = [a+b, m+2*a+b, m+a+2*b, 2*a+2*b, a+b, m+a, m+b]
        expected = [(s*c + bit*m*(i<4)) % (2*m)
                    for i, c in enumerate(basis) for s in (1, -1)]
        assert [logs[u % q] for u in L] == expected
        p = 12*prod(L)*r-q
        prime(p, cert)
        assert p % 840 == 1 and p % q == 1536 and r % q == 128
        assert pow(p, m, q) == q-1
        print('trade', bit, p)
        for whole in (False, True):
            letters = L+[3, r]+([p] if whole else [])
            H = histogram(letters, q)
            cross, norm = opposition(H, q)
            print('px' if whole else 'x', 'classes', len(H), 'cross', cross, 'signed l1', norm)
            assert (cross > 0) == bool(bit)
            for d in (2, 19, 47):
                c = Counter(logs[u % q] % (2*m//d) for u in letters)
                if bit:
                    assert c == projected.pop(0)
                else:
                    projected.append(c)
                hist = Counter()
                for g, count in H.items():
                    hist[logs[g] % (2*m//d)] += count
                if d != 2:
                    assert all(v == hist[(i+m) % (2*m//d)] for i, v in hist.items())
        if bit:
            split(p, q, L[0], L[8])
    assert not projected


def calibration():
    p, q, r, s = 188943058921, 227, 70001, 224929
    prime(p, [[2, 3, 5, 7, 11, 37, 552659]])
    for t in (q, 113, r, s):
        prime(t)
    assert p % 840 == 1 and p+q == 12*r*s and pow(p, 113, q) == q-1
    assert pow(2, 113, q) == q-1 and pow(2, 2, q) != 1
    assert [pow(2, i, q) for i in [46, 110, 43]] == [a % q for a in [3, r, s]]
    rels = [v for v in product([-1, 0, 1], repeat=4)
            if prod(pow(l, i, q) for l, i in zip([3, r, s, p], v)) % q == q-1]
    assert rels == [(-1, -1, 1, 0), (1, 1, -1, 0)]
    split(p, q, 3*r, s)
    for ell, b, a, w in [(r, 1, 444, 315), (s, 2, -622, 723)]:
        assert (4+27*b*b) % ell and ell > (64*3)**2
        chi = [-1]*ell
        chi[0] = 0
        for x in range(1, ell):
            chi[x*x % ell] = 1
        assert a == -sum(chi[(x*x*x+x+b) % ell] for x in range(ell))
        assert a*a >= ell-1 and 2*abs(w*abs(a)-2*ell) <= abs(a)
    print('calibration', p, q, rels)


def twist_marks():
    # Pinned positive word and an imaginary quadratic anti-mark.
    p, k, t = 290967906978841, 1001423, 4
    u, v, w = 331, 332, 661
    m = 2*p
    N = m+t
    prime(p, [[2, 3, 5, 7, 13, 83, 321029069]])
    prime(w)
    assert p % 840 == 1 and k % 2 and k**125 >= m**32
    s0 = 2*(u+v)
    assert 8*k*s0**3 >= 27*m and k*s0**3 <= 8*m and (100*t)**3*k <= m
    assert s0-t == 2*w and p == 4*k*u*v*w-u-v
    assert gcd(k, 2*u*v*w) == gcd(2*w, 4*k*u*v-1) == 1
    assert gcd(v-u, 4*k*v*(w+u)-1) == 1
    assert sum(Fraction(1, a*k*w) for a in (u*v, p*v, p*u)) == Fraction(4, p)
    bad = -16 + 27*k*m*m + 18*k*m*t - k*t*t + k*k*m*t**3
    c = 55832574110239098775421373249407161
    d = 146731168421
    prime(c, [[2, 3, 5, 7, 173, 347, 49429], [2, 499, 4733],
              [2, 5, 11, 83], [2, 3, 7, 49075339]])
    prime(d, [[2, 5, 7336558421]])
    assert k == 887*1129 and N == 6*w*d and bad == 4*41*c
    for f in (887, 1129, 41):
        prime(f)
    a, b = -3217999284738181905479, 2304
    assert a % 24 == 1 and gcd(a, b) == 1
    assert (3*b)**3*(k*k*m)**2 < (-2*a)**3 < (8*b)**3*(k*k*m)**2
    D = -32262614806291423858870041340073110529373801738076523849483900951
    prime(-D, [[2, 5, 11, 21738728785210049], [2, 5, 7, 13, 53, 4257193],
               [2, 13, 37341385047497], [2, 3, 7, 35593, 154769, 1625167]])
    x = Fraction(a, b)
    assert 4*D == b**3*((k*t*x-k*k*m)**2+4*x*(x+k)**2)
    assert D % 24 == 1 and (-D)**3 >= m**10*k**2  # M >= 3A
    for ell in (887, 1129, w, d, 41, c):
        assert pow(D, (ell-1)//2, ell) == 1
    print('imaginary mark', p, k, D)


def controls():
    for p, r, hit in [(128521, 10711, 1), (2521, 211, 0)]:
        prime(p)
        prime(r)
        assert p == 12*r-11 and p % 840 == 1
        assert r % 11 == (-3 if hit else -9) % 11
        for N in ([3, r], [3, r, p]):
            assert bool(opposition(histogram(N, 11), 11)[0]) == hit
        if hit:
            split(p, 11, 3, r)
    # Coprime strict boxes only at composite controls. At 8/p test all
    # possible smallest denominators and include p as an extra letter.
    for n, h in [(121, 4), (625, 4), (4545, 4), (11, 8), (17, 8), (131, 8), (241, 8)]:
        for x in range(n//h+1, 3*n//h+1):
            q = h*x-n
            if gcd(x, n) > 1:
                continue
            letters = factors(x) + ([] if n == 4545 else [n])
            assert not opposition(histogram(letters, q), q)[0]
    zeros = Path('data/z58/screens/star_prime_zeros.txt').read_text().splitlines()
    for p in [int(s) for s in zeros if s and s[0] != '#']+[3361]:
        prime(p)
        for q in range(3, p, 4):
            if factors(q) != [q]:
                continue
            x = (p+q)//4
            if opposition(histogram(factors(x), q), q)[0]:
                print('first prime q, II', p, q)
                break
        else:
            raise AssertionError(p)


if __name__ == '__main__':
    assert __debug__
    trade()
    calibration()
    twist_marks()
    controls()
