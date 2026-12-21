"""Remove the finite exceptional interval in HPARITY §3. Stdout summary; --pairs for detail."""
from collections import Counter
from functools import lru_cache
from itertools import combinations
from math import isqrt, lcm
import sys

from sympy import factorint, invert

from z116_hparity_flips import (LINES, ONE, P, closure, factors, fraction,
                               integral, key, parts, resplits)


BASE = 165
BOUND = 1_400_000


def prime_quartets():
    n = 8*BOUND+1
    table = bytearray(b'\x01')*(n+1)
    for i in range(2, isqrt(n)+1):
        if table[i]:
            table[i*i::i] = bytes(1+(n-i*i)//i)
    return [m for m in range(1, BOUND+1) if all(table[t*m+1] for t in (2, 4, 6, 8))]


def den(*polys):
    return lcm(*(x.q for f in polys for x in f.all_coeffs()))


def sign_bound(f):
    # Strictly beyond the bound the leading monomial dominates all others.
    return int(sum(abs(a) for a in f.all_coeffs()[1:])/abs(f.LC()))+1


def exc_bound(f, g):
    # Non-polynomial f/g can only be integral below this bound.
    a, r = f.div(g)
    assert not r.is_zero
    v = r*den(a)
    return max(map(sign_bound, (v, g+v, g-v)))


def lifts(alpha, beta, c, Q):
    if Q == ONE:
        yield ONE
        return
    r = (-invert(c, alpha)*beta) % alpha
    L = den(r, (c*r+beta).exquo(alpha))
    assert integral(r*L) and integral(((c*r+beta)*L).exquo(alpha))
    top = alpha.degree()
    assert top >= Q.degree() and all(v >= 0 for v in alpha.all_coeffs())
    mag = lambda f: sum(abs(f.nth(j))*BASE**j for j in range(top+1))
    lead = alpha.LC()*BASE**top
    lo = int(L*mag(r)/lead)
    hi = int(L*(mag(r)+mag(Q))/lead)
    for k in range(-lo, hi+1):
        d = (L*r+k*alpha).quo_ground(L)
        if not d.is_zero:
            yield d


def enc(f):
    return str(f.as_expr()).replace(' ', '')


def audit(V, quartets, verbose=False):
    totals = Counter()
    resultants = {i: set() for i in (2, 4, 6, 8)}
    # Different entry polynomials never agree at integers m>=2.
    pool = {f for z in V for f in z}
    for f in pool:
        assert min(f.all_coeffs()) >= 0
    for a, b in combinations(pool, 2):
        assert all((a-b).eval(m) != 0 for m in range(2, sign_bound(a-b)+1))

    def inputs(H):
        assert H <= BOUND
        totals['max-H'] = max(H, totals['max-H'])
        for m in quartets:
            if m > H:
                break
            yield m

    @lru_cache(None)
    def verify(alpha, beta):
        F = Q = ONE
        for f in factors(beta):
            if f in LINES:
                v = abs(int(alpha.resultant(f)))
                assert v and max(factorint(v), default=1) < 2*BASE+1
                resultants[int(f.LC())].add(v)
                F *= f
            else:
                Q *= f
        assert Q.degree() <= alpha.degree()
        if alpha.degree() > 0:
            for m in inputs(exc_bound(beta, alpha)):
                assert beta.eval(m) % alpha.eval(m)
        else:
            assert Q == ONE and alpha == 2*ONE
        symbolic = set(resplits(alpha, beta))
        for c, cp in parts(F**2):
            for d in lifts(alpha, beta, c, Q):
                totals['lifts'] += 1
                dp, r = (Q**2).div(d)
                if not r.is_zero:
                    H = exc_bound(Q**2, d)
                elif not ((beta+c*d) % alpha).is_zero:
                    H = exc_bound(beta+c*d, alpha)
                elif not ((beta+cp*dp) % alpha).is_zero:
                    H = exc_bound(beta+cp*dp, alpha)
                else:
                    # Polynomial case. If the normalized scalar is positive,
                    # this is covered by certify() in the main replay. Negative
                    # scalars times normalized factors are negative at m>0.
                    assert d.eval(0) != 0 and Q**2 == d*dp
                    assert all(min(q.all_coeffs()) >= 0 for q in factors(Q))
                    if d.eval(0) > 0:
                        assert d.degree() <= Q.degree()
                    if d.eval(0) == 1:
                        assert ((beta+c*d).exquo(alpha), (beta+cp*dp).exquo(alpha)) in symbolic
                    totals['polynomial'] += 1
                    continue
                for m in inputs(H):
                    totals['finite'] += 1
                    a, b, q, z = alpha.eval(m), beta.eval(m), Q.eval(m), d.eval(m)
                    if z.q != 1 or not 1 <= z <= q or q*q % z:
                        continue
                    y, z2 = b+c.eval(m)*z, b+cp.eval(m)*q*q//z
                    if y % a or z2 % a:
                        continue
                    assert (y//a, z2//a) in {(u.eval(m), v.eval(m)) for u, v in symbolic}
                    totals['aliases'] += 1
        return F, Q, symbolic

    for t, z in enumerate(V):
        for i, j in combinations(range(4), 2):
            alpha, beta = fraction(z[i], z[j])
            F, Q, symbolic = verify(alpha, beta)
            rest = tuple(a for k, a in enumerate(z) if k not in (i, j))
            hits = sorted((enc(alpha*y-beta), V.index(key((*rest, y, b)))) for y, b in symbolic)
            if verbose:
                print(t, i, j, 'alpha beta F Q', *map(enc, (alpha, beta, F, Q)), 'delta/target', hits)
            totals['pairs'] += 1
    for coeff, values in resultants.items():
        print('resultants for', coeff, sorted(values))
    return totals


if __name__ == '__main__':
    quartets = prime_quartets()
    assert quartets[0] == BASE
    print('quartets', len(quartets), 'first/last m', quartets[0], quartets[-1])
    V, _, _ = closure([(P,)*4], True)
    counts = audit(V, quartets, '--pairs' in sys.argv)
    print(sorted(counts.items()))
