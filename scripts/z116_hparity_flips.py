"""Symbolic closure of the unrestricted four-term two-flip component.

One parameter m with p=8m+1. The proof in HPARITY §3 explains why the
polynomial computation controls *all* flips at an individual large prime.
"""
from collections import Counter
from functools import lru_cache
from itertools import combinations
from math import gcd

from sympy import Poly, QQ, symbols

M = symbols('m')
ONE = Poly(1, M, domain=QQ)
X = Poly(M, M, domain=QQ)
P = 8*X+1
LINES = {i*X+1 for i in (2, 4, 6, 8)}


def integral(f):
    return all(c.q == 1 for c in f.all_coeffs())


@lru_cache(None)
def factors(f):
    assert f.eval(0) == 1 and integral(f)
    content, powers = f.factor_list()
    assert content == 1 and all(g.eval(0) == 1 and g.LC() > 0 and integral(g)
                                for g, _ in powers)
    return tuple(g for g, e in powers for _ in range(e))


@lru_cache(None)
def parts(f, count=2):
    """All ordered factorizations into count factors, all with constant 1."""
    out = {(ONE,)*count}
    for q in factors(f):
        out = {t[:i]+(t[i]*q,)+t[i+1:] for t in out for i in range(count)}
    return out


def key(z):
    return tuple(sorted(z, key=lambda a: tuple(a.all_coeffs())))


def fraction(a, b):
    alpha, beta = a+b, a*b
    g = alpha.gcd(beta)
    g = g.quo_ground(g.eval(0))
    alpha, beta = alpha.exquo(g), beta.exquo(g)
    assert integral(alpha) and integral(beta)
    assert alpha.eval(0) == 2 and beta.eval(0) == 1
    assert alpha.gcd(beta).degree() == 0
    return alpha, beta


def resplits(alpha, beta):
    """Symbolic choices with constant terms 1; ordered, including the input."""
    for r, s in parts(beta**2):
        a, t = (beta+r).div(alpha)
        b, u = (beta+s).div(alpha)
        if t.is_zero and u.is_zero:
            assert a.eval(0) == b.eval(0) == 1 and a.LC() > 0 and b.LC() > 0
            assert alpha*a*b == beta*(a+b)
            yield a, b


def certify(alpha, beta, degrees, scalars):
    F = Q = ONE
    for f in factors(beta):
        if f in LINES:
            F *= f
        else:
            Q *= f
    assert alpha.degree() >= Q.degree()
    degrees[alpha.degree(), Q.degree()] += 1
    if Q == ONE:
        return
    # d divides Q^2. In the orientation d<=Q it is eventually one of finitely
    # many polynomials. Test all scalar multiples of their normalized shapes.
    for c, _ in parts(F**2):
        for f, _ in parts(Q**2):
            if f.degree() > Q.degree():
                continue
            g, b = (c*f) % alpha, beta % alpha
            assert not g.is_zero and not b.is_zero
            q = -b.LC()/g.LC()
            if q <= 0 or q == 1 or not (b+g*q).is_zero:
                continue
            scalars[str(q)] += 1
            # Either Q(m) is prime to a prime in the reduced rational scalar
            # (since m is a multiple of 15), or d is a nonintegral constant.
            assert gcd(q.p*q.q, 15) > 1 or (f == ONE and q.q != 1)


def closure(seed, audit=False):
    states = sorted({key(z) for z in seed}, key=str)
    seen = set(states)
    degrees, scalars = Counter(), Counter()
    for z in states:
        assert len(states) <= 100
        for f in z:
            factors(f)
        for i, j in combinations(range(4), 2):
            alpha, beta = fraction(z[i], z[j])
            if audit:
                certify(alpha, beta, degrees, scalars)
            rest = [a for k, a in enumerate(z) if k not in (i, j)]
            possible = {key((a, b, *rest)) for a, b in resplits(alpha, beta)}
            assert z in possible
            for w in sorted(possible, key=str):
                if w not in seen:
                    seen.add(w)
                    states.append(w)
    return states, degrees, scalars


if __name__ == '__main__':
    V, counts, exc = closure([(P,)*4], True)
    print('states', len(V), 'pairs', sum(counts.values()))
    print('degrees', sorted(counts.items()))
    print('excluded scalars', sorted(exc.items()))
    u, h, w = 2*X+1, 4*X+1, 6*X+1
    for a, b, d in ((P*h, P*h, h), (u, w*P, u*w)):
        assert key((a, b, d, d)) in V
        print('nodes containing', a.as_expr(), b.as_expr(),
              sum(any(key((z[i], z[j])) == key((a, b))
                      for i, j in combinations(range(4), 2)) for z in V))
    for i, z in enumerate(V):
        print(i, *(str(f.as_expr()).replace(' ', '') for f in z))
