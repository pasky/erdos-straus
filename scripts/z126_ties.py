"""Finite stress controls for notes/z126/TIES.md. Pure integer arithmetic."""

from collections import Counter
from itertools import product
from math import gcd, isqrt


def prime(n):
    return n > 1 and all(n % d for d in range(2, isqrt(n) + 1))


def divisors(n):
    for i in range(1, isqrt(n) + 1):
        if n % i == 0:
            yield i
            if i * i != n:
                yield n // i


def windows(p, k):
    """All divisors tested, not a subgroup or just the supplied factors."""
    assert k > 0 and k % 4 == 3 and gcd(k, p) == 1
    S = {v % k for v in divisors((p + k) // 4)}
    return {t for t in (1, p) if any(-t * v % k in S for v in S)}


def chart(p, f, g):
    a, b, c, d = p, 0, 0, 1
    for i, t in enumerate(f):
        if i % 2:
            b, d = b - 2*t*a, d - 2*t*c
        else:
            a, c = a + 2*t*b, c + 2*t*d
    for i, t in enumerate(g):
        if i % 2:
            c, d = c + 2*t*a, d + 2*t*b
        else:
            a, b = a - 2*t*c, b - 2*t*d
    return a, b, c, d


def state(p, f, g):
    d, x, y, z = 1, 0, 0, -p
    for a in f:
        d, x, y, z = 2*a*d-x, d, 2*a*y-z, y
    for b in g:
        d, x, y, z = 2*b*d-y, 2*b*x-z, d, x
    assert d > 0 and x*y-d*z == p
    return d, x, y


def symmetries(f, g):
    return {(x[::e], y[::e]) for x, y in ((f, g), (g, f)) for e in (1, -1)}


def prefixes(T):
    for F, G in T:
        for i, j in product(range(len(F)), range(len(G))):
            f, g = F[:i], G[:j]
            if i+j < 2:
                yield f, g
                continue
            a = gcd(*f[::2], *g[1::2])
            b = gcd(*f[1::2], *g[::2])
            assert a*b > 0
            for t in divisors(a*b):
                yield (tuple(u*a//t if k % 2 else u*t//a for k, u in enumerate(f)),
                       tuple(u*t//a if k % 2 else u*a//t for k, u in enumerate(g)))


def additional(p, A, B, gap):
    """Advance left prefix by gap switches. Right prefix is already reversed."""
    f, g, d, x, y = A
    F, G, D, X, Y = B
    i, j = (len(f)+len(F)) % 2, (len(g)+len(G)) % 2
    if i+j > gap or (i+j-gap) % 2:
        return
    if gap == 0:
        yield f, g
    elif gap == 1:
        if i and (D+x) % (2*d) == 0:
            yield f+((D+x)//(2*d),), g
        if j and (D+y) % (2*d) == 0:
            yield f, g+((D+y)//(2*d),)
    elif not i:
        assert (d+D) % 2 == 0
        n = (d+D)//2
        for q in divisors(n):
            if (q+x) % (2*d) == 0 and (q+X) % (2*D) == 0:
                yield f+((q+x)//(2*d), n//q), g
            if (q+y) % (2*d) == 0 and (q+Y) % (2*D) == 0:
                yield f, g+((q+y)//(2*d), n//q)
    else:
        n = p+d*D
        # Two possibilities for which of the intermediate labels is smaller.
        for a, b, swap in ((x, Y, False), (y, X, True)):
            if (a-b) % (2*gcd(d, D)):
                continue
            for q in range((-a) % (2*d) or (2*d), isqrt(n)+1, 2*d):
                if n % q or (q+b) % (2*D):
                    continue
                q1, q2 = (n//q, q) if swap else (q, n//q)
                if (q1+x) % (2*d) == (q2+y) % (2*d) == 0:
                    yield f+((q1+x)//(2*d),), g+((q2+y)//(2*d),)


def outputs(p, buckets):
    for s in range(13):
        # The operation is symmetric under reversing the output: omitted
        # ordered pairs can only give the reverses of outputs checked here.
        for t in range(s, 13-s):
            gap = (-(s+t)) % 4
            if gap > 2 or s+t == 0:
                continue
            for A, B in product(buckets[s], buckets[t]):
                F, G, D, X, Y = B
                for f, g in additional(p, A, B, gap):
                    d, x, y = state(p, f, g)
                    if d != D or (x+X) % (2*d) or (y+Y) % (2*d):
                        continue
                    U = f+((x+X)//(2*d),)+F[::-1]
                    V = g+((y+Y)//(2*d),)+G[::-1]
                    if min(U+V) > 0:
                        assert chart(p, U, V) == (p, 0, 0, 1)
                        yield gap, U, V


def closed():
    p = 9627601
    assert prime(p) and p % 840 == 361
    pairs = [((16, 49, 1, 1, 133989), (150480, 1, 1, 1, 1, 1, 2, 7, 18)),
             ((3135, 1, 1, 1, 133989), (768, 2, 1, 1, 1, 1, 2, 7, 18)),
             ((3072, 1, 133989), (784, 1, 1, 1, 1, 1, 1, 1, 2, 7, 18))]
    T = {pair for f, g in pairs for pair in symmetries(f, g)}
    assert len(T) == 12
    for f, g in T:
        assert len(f)+len(g) == 14 and chart(p, f, g) == (p, 0, 0, 1)
        assert gcd(*f[::2], *g[1::2]) == 1
    # Verify both actual prefix exchanges fed by the first pair.
    for arms in [(((16, 48), (150480,)), ((3135,), (768, 1))),
                 (((16, 49), (150479,)), ((3071,), (784, 1)))]:
        M, N = (chart(p, *pair) for pair in arms)
        assert M == N and M[1]*M[2] < 0 and M[0]*M[3] > 0
    W = set(prefixes(T))
    buckets = [[] for _ in range(13)]
    for f, g in W:
        buckets[len(f)+len(g)].append((f, g, *state(p, f, g)))
    print('prefixes', len(W), [len(b) for b in buckets])
    found = set()
    hits = Counter()
    for gap, U, V in outputs(p, buckets):
        found.add((U, V))
        hits[gap] += 1
    assert found == T
    print('join records (not distinct pairs)', sorted(hits.items()), 'pairs', len(found))
    labels = {d for b in buckets for _, _, d, _, _ in b}
    offsets = {d for d in labels if d % 4 == 3}
    starts = {f[0] for f, _ in T}
    extra = {4*x*y-p for x, y in product(starts, repeat=2) if 4*x*y > p}
    for k in offsets | extra | {3071, 3055, 6191}:
        assert not windows(p, k), k
    print('labels', len(labels), '3 mod 4', sorted(offsets), 'crossed ends', len(extra))
    # A *different* offset menu, proposed by CONTROL: literal adjacent gaps.
    gaps = set()
    for F, G in T:
        for i, j in product(range(len(F)), range(len(G))):
            d, x, y = state(p, F[:i], G[:j])
            if i:
                gaps.add(abs(d-x))
            if j:
                gaps.add(abs(d-y))
    assert all(gcd(p, k) == 1 for k in gaps)
    gap_hits = {k: windows(p, k) for k in gaps if k % 4 == 3}
    assert {k: t for k, t in gap_hits.items() if t} == {31: {1, p}}
    print('literal adjacent gaps', len(gaps), 'only winning offset 31, both types')
    # Genuine exits on an unrelated shift and retaining a single end.
    assert (p+7) % (4*62) == 0
    assert p+239 == 4*18*133720 and 133720 % 3343 == 0 and (3+3343) % 239 == 0


def controls():
    p = 3529
    assert prime(p) and p % 840 == 169
    assert all(not windows(p, k) for k in (47, 71, 63, 55))
    assert windows(p, 119) == {p}
    for f, g in [((4, 4), (225,)), ((75, 1), (12, 1)), ((224,), (4, 4, 1))]:
        assert chart(p, f, g) == (-71, 118, 8, -63)
        def append(runs, tail, first):
            if len(runs) % 2 == first:
                return runs + tail
            return runs[:-1] + (runs[-1]+tail[0],) + tail[1:]
        F = append(f, (1,)*14+(2, 1, 8, 1, 883), 0)
        G = append(g, (1,)*13+(3, 449, 1), 1)
        assert len(F)+len(G) == 38 and chart(p, F, G) == (p, 0, 0, 1)
    p = 944233
    F, G = (8, 33, 1, 1, 1, 1, 1450), (29536, 1, 1, 1, 1, 2, 163)
    assert prime(p) and chart(p, F, G) == (p, 0, 0, 1) and p in windows(p, 887)
    n = 4545
    f = (1, 3, 7, 1, 1, 10, 1241)
    for F, G in [(f, f[::-1]), ((1, 2, 11, 2, 3, 9, 1147), (1301, 1, 4, 10, 1, 27, 1))]:
        assert chart(n, F, G) == (n, 0, 0, 1)
        assert gcd(n, 2*G[0]-1) > 1
        for i, j in product(range(len(F)), range(len(G))):
            assert gcd(n, state(n, F[:i], G[:j])[0]) == 1
    # For 4M-n=k dividing a+b, M=Dab, necessarily k<=M+1.
    for M in range(n//4+1, (n+1)//3+1):
        for a in divisors(M):
            assert all((a+b) % (4*M-n) for b in divisors(M//a))
    print('3529, 944233 and 4545 controls OK')


def calibration():
    for p, start, count, hits in ((3529, 0, 100, 11), (9627601, 0, 5000, 80),
                                  (9627601, 500000, 2000, 0), (9627601, 1800000, 2000, 0)):
        H = [k for k in range(start+3, start+4*count, 4) if windows(p, k)]
        assert len(H) == hits and (p != 3529 or (H[0], H[6]) == (7, 119))
    def family(u, i):
        return (4*i*u-1)**2+(16*i*u-3)*u
    slice_p = [family(u, i) for b in range(1, 8) for i in range(1, 50)
               if (50-i)*b > 8 for u, rem in [divmod(14*b-2, (50-i)*b-8)]
               if not rem and not u % 4]
    assert len(slice_p) == 6 and sorted(p for p in slice_p if prime(p)) == [528469, 9627601]
    total = miss = 0
    for u, i in product(range(4, 41, 4), range(1, 200)):
        p = family(u, i)
        if prime(p):
            total += 1
            Q = 4*i*u-1
            miss += not any(windows(p, k) for k in (Q, Q+3*u, Q+4*u, Q-u, 2*Q+1+3*u))
    assert (total, miss) == (363, 245)
    print('calibration OK')


if __name__ == '__main__':
    controls()
    calibration()
    closed()
