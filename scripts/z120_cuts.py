"""Exact replay of CUTS examples; not a search for ES-failing primes."""

from fractions import Fraction as F
from math import gcd, isqrt
from pathlib import Path


I = 1, 0, 0, 1


def mul(M, N):
    a, b, c, d = M
    e, f, g, h = N
    return a*e+b*g, a*f+b*h, c*e+d*g, c*f+d*h


def word(p, exps):
    """B first. Check exact width, closure and first-column winding."""
    assert min(exps) > 0 and not len(exps) % 2
    mats = []
    for i, t in enumerate(exps):
        assert p % t.denominator == 0
        mats.append((1, 0, 2*t, 1) if i % 2 else (1, -2*t, 0, 1))
    for j in range(len(mats)):
        M = I
        turns = 0
        for N in mats[j:]+mats[:j]:
            prev = M[2]
            M = mul(M, N)
            turns += prev <= 0 < M[2]
            assert all(p % u.denominator == 0 for u in M)
        assert M == I and turns == 1
    interior = I
    for N in mats[1:-1]:
        interior = mul(interior, N)
    return interior


def denoms(p, exps):
    assert len(exps) == 6
    d = tuple(p*t*u for t, u in zip(exps, exps[1:]+exps[:1]))
    assert d[3:] == d[:3] and sum(1/F(z) for z in d[:3]) == F(4, p)
    return sorted(d[:3])


def check8(p, i, k, j, u, v, ell, s, r):
    X = (F(i, p), F(p*k), F(j, p), F(u), F(v), F(ell, p), F(s), F(r))
    interior = word(p, X)
    d, e = (4*u*v-1)//p, (4*r*s-1)//p
    z, t, w = v-d*j, d*ell-u, e*ell-r
    h = 4*i*j*k-i-j
    assert 4*k*z == e-d and e*i-s == z > 0
    assert 4*r*s == p*e+1 and 4*u*v == p*d+1 and r*i == u*j+z*ell
    Ds = (F(t), -F(h, p), F(w), F(z), F(-t), F(h, p), F(-w), F(-z))
    rows = {0: ((p*u*v, v*ell, F(u*v*ell, t)), v*ell**2 % t),
            2: ((p*r*s, s*ell, F(r*s*ell, w)), s*ell**2 % w),
            3: ((p*r*s, r*i, F(r*s*i, z)), r*i*i % z),
            5: ((p*i*k, p*j*k, F(p*i*j*k, h)), p*i*j*k % h)}
    hits = []
    for q, D in enumerate(Ds):
        a, b, c, f, g, *tail = X[q-2:]+X[:q-2]
        assert D == b+f-4*b*c*f
        if D > 0:
            contracted = (a+c*f/D, D, g+b*c/D, *tail)
            triple = denoms(p, contracted)
            expected, rem = rows[q]
            assert sorted(expected) == triple
            assert all(z.denominator == 1 for z in triple) == (rem == 0)
            if not rem:
                hits.append(q)
    assert 5 not in hits
    return interior, hits


def factors(n):
    while n % 2 == 0:
        yield 2
        n //= 2
    q = 3
    while q*q <= n:
        while n % q == 0:
            yield q
            n //= q
        q += 2
    if n > 1:
        yield n


def divisors(n):
    for a in range(1, isqrt(n)+1):
        if n % a == 0:
            yield a
            if a*a != n:
                yield n//a


def donor(p, t, r):
    b, ell, z = (4*t**3+1)//3, (t+1)//3, t*t
    x = (p+b)//4
    assert p % 4 == 1 and t % 3 == 2 and r > t and (r-t) % b == x % r == 0
    i, j, k = x//r, x-z*ell, (r-t)//b
    e = 3+4*k*z
    interior, hits = check8(p, i, k, j, 1, 3*j+z, ell, e*i-z, r)
    if t == 2 and p % 8 == 1:
        assert not hits
    return interior


def output(p, r, b, V, kind):
    x = (p+b)//4
    i = x//r
    assert x % V == 0
    if kind == 'I':
        assert (4*r*V+1) % b == 0
        s = (p*V+i)//b
        assert s*b == p*V+i and r*s % V == 0
        W = (F(i, p), r*s//V, V, F(x//V, p), s, r)
    else:
        assert (i+V) % b == 0
        w = (i+V)//b
        assert r*w % V == 0
        W = (F(i, p), p*(r*w//V), F(V, p), x//V, w, r)
    return W


def verify(p, W, x, kind):
    vals = denoms(p, W)
    assert x in vals and all(z.denominator == 1 for z in vals)
    assert sum(z % p == 0 for z in vals) == len(kind)
    return tuple(map(int, vals))


def splice(p, t, r, b, V, kind):
    W = output(p, r, b, V, kind)
    assert word(p, W) == donor(p, t, r)
    return verify(p, W, (p+b)//4, kind)


def panel():
    star = [int(x) for x in Path('data/z58/screens/star_prime_zeros.txt').read_text().splitlines() if x.isdigit()]
    for p in (13, 73, 193, 241, 2521, 3361, 66529, 4545, 1358281, 9526441, *star):
        assert p == 4545 or list(factors(p)) == [p]
        x = (p+11)//4
        rs = sorted(r for r in divisors(x) if r > 2 and r % 11 == 2)
        pairs = []
        for r in rs:
            donor(p, 2, r)
            for s in rs:
                if r > s or x % (r*s):
                    continue
                types = ['I', 'II'] if p % 11 == 1 else ['I']
                pairs.append((r, s, [splice(p, 2, r, 11, r*s, k) for k in types]))
        print('panel', p, rs, pairs)
    assert list(factors(8707)) == [8707]
    assert gcd(13, 79) == 1 and 9526441 == 12*13*79*773-11
    assert 1358281 == 12*13*8707-11


def split():
    # Compare every split in (3) on a short range to an unrestricted divisor
    # ratio test for the fixed x. The much larger polynomial theorem is analytic.
    words = misses = hits = 0
    for K in range(1, 200000, 22):
        p = 12*K-11
        rs = [r for r in divisors(K) if r % 11 == 2]
        if not rs or list(factors(p)) != [p]:
            continue
        x = 3*K
        visible = sorted(q % 11 for q in factors(K) if q % 11 != 1)
        residues = {d % 11 for d in divisors(x)}
        miss = not any((-d) % 11 in residues for d in residues)
        assert miss == (visible == [2, 6])
        misses += miss
        hits += not miss
        for X in rs:
            words += 1
            donor(p, 2, X)
            V = next((d for d in divisors(x) if d % 11 == 4), None)
            assert (V is None) == miss
            if V:
                for kind in ('I', 'II'):
                    splice(p, 2, X, 11, V, kind)
    print('split: words, prime misses, prime hits at x', words, misses, hits)


def matpow(M, k):
    assert k >= 0
    T = I
    while k:
        if k % 2:
            T = mul(T, M)
        M = mul(M, M)
        k //= 2
    return T


def A(t):
    return 1, 0, 2*t, 1


def B(t):
    return 1, -2*t, 0, 1


def prod(*args):
    M = I
    for N in args:
        M = mul(M, N)
    return M


def fan(p, j, r, V, kind):
    m = (p-1)//4
    s = (p+1)//2-r
    assert 1 <= s <= 2*m and 1 <= j < 2*m
    T = prod(B(F(1, p)), A(p))
    U = prod(A(s), matpow(T, j))
    Z = prod(matpow(T, 2*m-1-j), B(F(m+1, p)), A(1), B(m), A(2*m-s))
    assert prod(U, Z) == I
    K = 1, 0, 1, -1
    H = tuple((-1)**j*t for t in (1, 0, -p, -1))
    assert prod(K, U, H) == prod(A(r), B(F(j, p)))
    W = output(p, r, 4*r*j-p, V, kind)
    assert word(p, W) == prod(H, Z, K)
    return verify(p, W, r*j, kind)


def ray():
    p = 3655849
    assert list(factors(p)) == [p] and p % 840 == 169
    a, b, c, d = 977, 978, 85, 22
    x = a*c*d
    assert 23*(p-2*x+1)**2 == 22*(p+1)
    assert fan(p, c, a*d, a, 'I') == tuple(sorted((p*a*b*d, x, b*c*d)))
    print('half equality', p, x)
    # Both sides of the ray recipe, including a non-unit rational slope.
    for u, v in ((1, 1), (2, 5), (7, 4)):
        for sign in (-1, 1):
            m = 4*u*v
            a, b = u*m-(sign < 0), v*m-(sign > 0)
            q, e = 4*a*b, a+b
            assert gcd(e, q) == 1
            p = -pow(e, -1, q) % q
            while list(factors(p)) != [p] or p < q:
                p += q
            d = (p*e+1)//q
            assert sign*(4*v*a*d-(u+v)*p) > 0
            assert sum(F(1, z) for z in (a*d, b*d, p*a*b*d)) == F(4, p)


def toggle(p, u, f, w, g):
    # f and g give the B-run lengths in the middle f and scaled inverse g blocks.
    def switch(runs):
        parts = [1]
        for k, n in enumerate(runs):
            if k:
                parts[-1] += 1
            parts += [1]*(n-1)
        return parts

    def check(u, f, w, g):
        seq = [F(u)]
        for v in f:
            seq += [F(v), F(1)]
        seq[-1] = F(w)
        for j in g:
            seq += [F(j, p), F(p)]
        seq.pop()
        M = I
        nu = 0
        for k, t in enumerate(seq):
            nxt = prod(M, B(t) if k % 2 else A(t))
            nu += M[2] <= 0 < nxt[2]
            M = nxt
        assert min(seq) > 0 and M == I and 2*nu == len(f)+len(g)-1
        return nu, seq

    new = ((p+1)//2-u, switch(f), (p+1)//2-w, switch(g))
    assert switch(new[1]) == f and switch(new[3]) == g
    v0, _ = check(u, f, w, g)
    v1, seq = check(*new)
    assert 2*(v0+v1) == sum(f)+sum(g) and (v0-v1) % 2 == 0
    print('toggle', p, v0, v1, new if v1 == 1 else 'no change')
    if v1 == 1:
        return denoms(p, seq)
    return None


def u7_bridge():
    u, w, d = 43, 145, 332
    S = 2*u+w
    V = u*w
    r = d*V
    p = 8*r-S
    assert p == 16559929 and p % 840 == 169 and list(factors(p)) == [p]
    assert u*u % S == p % S == 1 and w**4*d % S == S-1
    f = 8*d*u-1
    q = 8*d*((V+2)//S)-1
    assert f > q and f % 8 == q % 8 == 7
    assert p == f*w-2*u == q*S-16*d
    assert (-p)%f == 2*u and (f+1) % (2*u) == 0
    assert (-p)%q == 16*d and (q+1) % (16*d) and 2*(q+1) % (16*d) == 0
    assert not any((y+1) % S == 0 for y in divisors(2*r))
    print('U7 link', p, f, q, S, 'no j=1 at x', 2*r)
    for kind in ('I', 'II'):
        print(kind, fan(p, 2, r, V, kind))

    p, S, r = 5620566841, 479, 702570915
    assert list(factors(p)) == [p] and list(factors(S)) == [S]
    assert p == 8*r-S and p % 840 == p % S == 1
    assert not any((y+1) % S == 0 for y in divisors(2*r))
    for u, w, d in ((9, 461, 169335), (213, 53, 62235)):
        assert S == 2*u+w and r == d*u*w and (u*w+2) % S
        f = 8*d*u-1
        assert (-p)%f == 2*u and (f+1) % (2*u) == 0
    for V in (9*53, 213*461):
        assert r % V == (V+2) % S == 0
        for kind in ('I', 'II'):
            print('cross', p, V, kind, fan(p, 2, r, V, kind))


def main():
    assert check8(241, 1, 16, 1, 57, 37, 2, 161, 61)[1] == []
    assert check8(13, 1, 1, 1, 2, 5, 1, 9, 4)[1] == [0, 3]
    for t in (2, 5, 8, 11, 14):
        b = (4*t**3+1)//3
        r, s = t+b, t+2*b
        for c in range(1, 2000):
            p = 4*r*s*c-b
            if list(factors(p)) == [p]:
                donor(p, t, s)
                print('varying t', t, p, splice(p, t, r, b, r*s, 'I'))
                break
        else:
            raise AssertionError(t)
    panel()
    split()
    ray()
    u7_bridge()
    for p, j, r, V, kind in ((193, 1, 50, 5, 'I'), (66529, 1, 16637, 131, 'I'),
                              (2521, 2, 318, 159, 'II'), (3361, 1, 841, 29, 'I')):
        print('fan', p, j, r, V, kind, fan(p, j, r, V, kind))
    # Test even beyond all j=1 cuts of the donor, allowing 1 <= r < p.
    p = 2521
    for r in range(p//4+1, p):
        b = 4*r-p
        for V in divisors(r):
            assert (4*r*V+1) % b and (1+V) % b
    print('j=1 complete miss', p)
    p = 3361
    assert toggle(p, 1647, [1]*5, 1676, [1]*169+[2]+[1]*24) == [850, 25*p, 170*p]
    for p in (13, 17, 241):
        m = (p-1)//4
        assert toggle(p, 1, [m], 2*m, [1]*(2*m-1)+[m+1]) is None


if __name__ == '__main__':
    main()
