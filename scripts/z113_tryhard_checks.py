#!/usr/bin/env python3
"""z113 TRYHARD: finite sanity checks of two statements quoted in notes/z113/TRYHARD.md.

(1) K10 identities for every Type I solution (general d):  Q e = 1 + d(2a)^2,  Q' e = 1 + d(2b)^2,  T e = 1 + d(a-b)^2,
    with pe + 1 = 4abd, a + b = e c, Q = 4acd - p, Q' = 4bcd - p, T = d e c^2 - p.
(2) K2 (Lehmer rank): for coprime u, v >= 1 and n in a list, every prime l not dividing 2n*u*v that divides
    Lambda_n(u,v) = prod_{0<k<n/2,(k,n)=1} 4(u sin^2(pi k/n) + v cos^2(pi k/n))  has  l == (uv/l) (mod n).
    Lambda_n is computed exactly as the resultant-free product over a splitting prime field is avoided: we use the
    integer recurrence for (alpha^n - beta^n)/(alpha - beta) with alpha,beta = sqrt(u) +- sqrt(v) and Moebius inversion.
"""
import sys
from math import gcd
from fractions import Fraction
sys.path.insert(0, 'scripts')
from z113_tryhard_lib import is_prime, factor, divisors, all_solutions, classify, legendre


def check_k10(pmax):
    n = 0
    for p in range(5, pmax, 4):
        if not is_prime(p):
            continue
        for s in all_solutions(p):
            if classify(p, s) != 'I':
                continue
            x, y, z = sorted(s, key=lambda t: (t % p == 0, t))      # x,y prime to p; z = p*abd
            abd = z // p
            g = gcd(x, y)                                           # x = acd, y = bcd, g = cd
            a, b = x // g, y // g
            d = abd // (a * b)
            c = g // d
            assert a * b * d == abd and c * d == g and p * (a + b) + c == 4 * a * b * c * d, (p, s)
            e = (a + b) // c
            assert e * c == a + b and p * e + 1 == 4 * a * b * d
            Q, Q2, T = 4 * a * c * d - p, 4 * b * c * d - p, d * e * c * c - p
            assert Q * e == 1 + d * (2 * a) ** 2 and Q2 * e == 1 + d * (2 * b) ** 2 and T * e == 1 + d * (a - b) ** 2
            n += 1
    return n


def lehmer_U(u, v, n):
    """integer value of (alpha^n - beta^n)/(alpha - beta) (n odd) or /(alpha^2 - beta^2) (n even),
    alpha,beta = sqrt(u) +- sqrt(v): work in Z[su, sv]/(su^2=u, sv^2=v) with basis 1, su, sv, su*sv."""
    def mul(A, B):
        a0, a1, a2, a3 = A
        b0, b1, b2, b3 = B
        return (a0 * b0 + a1 * b1 * u + a2 * b2 * v + a3 * b3 * u * v,
                a0 * b1 + a1 * b0 + (a2 * b3 + a3 * b2) * v,
                a0 * b2 + a2 * b0 + (a1 * b3 + a3 * b1) * u,
                a0 * b3 + a3 * b0 + a1 * b2 + a2 * b1)
    al, P = (0, 1, 1, 0), (1, 0, 0, 0)
    for _ in range(n):
        P = mul(P, al)
    # alpha^n = c0 + c1 su + c2 sv + c3 su sv ; beta^n has c2 -> -c2, c3 -> -c3
    c0, c1, c2, c3 = P
    if n % 2:            # alpha^n - beta^n = 2 c2 sv (c3 = 0); divide by 2 sv
        assert c3 == 0 and c0 == 0
        return c2
    assert c1 == 0 and c2 == 0   # alpha^n - beta^n = 2 c3 su sv ; alpha^2 - beta^2 = 4 su sv
    assert c3 % 2 == 0
    return c3 // 2


def mobius(n):
    f = factor(n)
    return 0 if any(e > 1 for e in f.values()) else (-1) ** len(f)


def lam(u, v, n):
    """n-th primitive part  prod_{d|n} U_d^{mu(n/d)}  (n >= 3) = Lambda_n(u,v)."""
    num, den = 1, 1
    for d in divisors(n):
        m = mobius(n // d)
        if m == 0 or d <= 2:
            if d <= 2 and m:
                pass      # U_1 = U_2 = 1 in the Lehmer normalisation
            continue
        val = lehmer_U(u, v, d)
        if m == 1:
            num *= val
        else:
            den *= val
    assert num % den == 0
    return abs(num // den)


def check_k2():
    tested = 0
    for n in (5, 7, 8, 9, 11, 12, 15, 16, 20):
        for u in range(1, 14):
            for v in range(1, 14):
                if gcd(u, v) != 1 or u == v:
                    continue
                L = lam(u, v, n)
                for l in factor(L):          # L < 2^63 here: n <= 20, u,v <= 13
                    if (2 * n * u * v) % l == 0:
                        continue
                    assert (l - legendre(u * v, l)) % n == 0, (n, u, v, l)
                    tested += 1
    return tested


def check_egz(r):
    """EGZ forcing (note K8): every multiset of r-2 quadratic nonresidues mod a prime r == 3 (4) has a sub-multiset
    with product -1; returns (ok, a multiset of r-3 nonresidues without such a sub-product or None)."""
    from itertools import combinations_with_replacement, combinations

    def has(ms):
        for k in range(1, len(ms) + 1):
            for sub in set(combinations(ms, k)):
                p = 1
                for a in sub:
                    p = p * a % r
                if p == r - 1:
                    return True
        return False
    qnr = [a for a in range(1, r) if pow(a, (r - 1) // 2, r) == r - 1]
    ok = all(has(ms) for ms in combinations_with_replacement(qnr, r - 2))
    bad = next((ms for ms in combinations_with_replacement(qnr, r - 3) if not has(ms)), None) if r > 3 else None
    return ok, bad


if __name__ == '__main__':
    print('K10 identities verified on', check_k10(int(sys.argv[1]) if len(sys.argv) > 1 else 400), 'Type I solutions')
    print('K2 congruence l == (uv/l) mod n verified on', check_k2(), 'prime factors')
    # the instance used in K2: u = A^2, v = p B^2, n = q (least nonresidue): Lambda == (p/q) mod q
    for p, q in ((2521, 11), (3361, 11), (66529, 13), (87481, 29)):
        L = lam(1, p, q)
        small = []
        for l in range(2 * q - 1, 2 * 10**6, 2 * q):          # candidates l == -1 (mod 2q) only, bounded search
            if L % l == 0 and is_prime(l):
                small.append((l, legendre(l, p)))
        print('p=%d q=%d: Lambda_q(1,p) mod q = %d (q-1 means -1); prime factors l == -1 (mod q), l < 2e6: %s' % (
            p, q, L % q, small))
    for r in (3, 7, 11):
        ok, bad = check_egz(r)
        print('EGZ forcing mod %d: every multiset of %d nonresidues has a sub-product -1: %s ; sharpness witness of size %d: %s' % (
            r, r - 2, ok, r - 3, bad))
