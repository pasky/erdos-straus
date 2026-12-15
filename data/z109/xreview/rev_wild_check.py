"""Independent reviewer replay for notes/z109/WILD.md (Opus hostile review).

Checks only the deterministic/elementary steps (S2 form facts, S5 small-side
symbol lemma, S3 transfer identity and pair count, S4 exponent arithmetic).
The asymptotic sieve is not testable numerically.
"""
from math import gcd, isqrt, log
from sympy import isprime, jacobi_symbol, divisors


def reduce_form(a, b, c):
    # Gauss reduction of a positive definite form; returns reduced (a,b,c), min = a.
    while True:
        if c < a:
            a, b, c = c, -b, a
        if b > a or b <= -a:
            k = -((a - b) // (2 * a))  # ceil((b-a)/(2a)): b-2ak in (-a, a]
            c = c - b * k + a * k * k
            b = b - 2 * a * k
            continue
        if c < a:
            continue
        return a, b, c


def tuples(p, T):
    """All Type II tuples (e,f,b,d) at p with min(A, A', eU) < T (b,d unordered)."""
    out = set()
    # A < T (and A' < T by symmetry, b<->d): A = 4efb-1 | p+4eb^2
    for e in range(1, T):
        for b in range(1, T):
            if 4 * e * b - 1 >= T:
                break
            N = p + 4 * e * b * b
            for f in range(1, T):
                A = 4 * e * f * b - 1
                if A >= T:
                    break
                if N % A == 0:
                    U = N // A
                    d = (p + U) // (4 * e * b)
                    assert 4 * e * b * d == p + U and (b + d) == f * U
                    out.add((e, f, min(b, d), max(b, d)))
    # eU < T: p+U = 4ebd, U | b+d
    for e in range(1, T):
        for U in range(1, T):
            if e * U >= T:
                break
            if (p + U) % (4 * e):
                continue
            X = (p + U) // (4 * e)
            for b in divisors(X):
                if b * b > X:
                    break
                d = X // b
                if (b + d) % U == 0:
                    out.add((e, (b + d) // U, b, d))
    return out


def check_forms(pmax=400000, T=60):
    nprime = ntup = nsmall = 0
    p = 841
    while p < pmax:
        if isprime(p):
            nprime += 1
            for (e, f, b, d) in tuples(p, T):
                ntup += 1
                assert p * f + b + d == 4 * e * f * b * d
                U = 4 * e * b * d - p
                A, A2 = 4 * e * f * b - 1, 4 * e * f * d - 1
                assert A * U == p + 4 * e * b * b and A * A2 == 1 + 4 * p * e * f * f
                # sign claims
                assert jacobi_symbol(A % p, p) == -1 and jacobi_symbol(A2 % p, p) == -1
                assert jacobi_symbol(e * U % p, p) == -1
                # both forms equivalent, disc -4ep
                F1 = (A, 4 * e * b, e * U)
                F2 = (A2, 4 * e * d, e * U)
                assert F1[1] ** 2 - 4 * F1[0] * F1[2] == -4 * e * p
                r1, r2 = reduce_form(*F1), reduce_form(*F2)
                assert r1[0] == r2[0] and r1[2] == r2[2] and abs(r1[1]) == abs(r2[1])
                mn = r1[0]
                small = min(A, A2, e * U)
                if mn * mn * 3 < e * p:  # minimum below sqrt(ep/3)
                    nsmall += 1
                    assert mn == small, (p, e, f, b, d, mn, small)
                assert mn <= small
        p += 840
    print('S2 forms: primes', nprime, 'tuples', ntup, 'small-min tuples', nsmall, 'OK')


def reduce_check():
    # sanity of the reducer against brute force
    import itertools
    for a in range(1, 30):
        for b in range(-40, 41):
            for c in range(1, 60):
                if b * b - 4 * a * c >= 0:
                    continue
                m = min(a * x * x + b * x * y + c * y * y
                        for x in range(-12, 13) for y in range(-12, 13) if (x, y) != (0, 0))
                assert reduce_form(a, b, c)[0] == m, (a, b, c)
    print('reducer OK')


def symbol_lemma(E=40, Nn=80):
    # S5: no divisor D of V=1+4en^2 has D = -1 mod 4e (hence none -1 mod 4en)
    cnt = 0
    for e in range(1, E):
        for n in range(1, Nn):
            for D in divisors(1 + 4 * e * n * n):
                cnt += 1
                assert (D + 1) % (4 * e) != 0
    print('S5 symbol lemma: divisors checked', cnt, 'OK')


def transfer_pairs(q, cap):
    """Pairs (e,n) with 4en<=cap s.t. some D | 1+4en^2 has qD = -1 mod 4en (direct),
    versus pairs from the quadruple equation 4entw = q(n+t)+w (both orderings)."""
    direct = set()
    for e in range(1, cap):
        for n in range(1, cap):
            m = 4 * e * n
            if m > cap:
                break
            if any((q * D + 1) % m == 0 for D in divisors(1 + m * n)):
                direct.add((e, n))
    quad = set()
    # enumerate t,w: from equation t(4enw - q) = qn + w; bound: all from direct side
    for (e, n) in list(direct):
        pass
    for e in range(1, 2 * q):
        for n in range(1, cap):
            if 4 * e * n > cap:
                break
            for w in range(1, 2 * q):
                k = 4 * e * n * w - q
                if k <= 0:
                    continue
                if (q * n + w) % k == 0:
                    t = (q * n + w) // k
                    if t >= 1:
                        quad.add((e, n))
    return direct, quad


def check_transfer():
    for q in [11, 19, 23, 31, 43, 47, 59, 67, 71, 79, 83]:
        cap = 4 * q * q  # all m
        dset, qset = transfer_pairs(q, cap)
        assert dset == qset, (q, dset ^ qset)
    # growth of the unrestricted pair count (all e,n) via the quadruple equation
    rows = []
    for q in [103, 211, 307, 1009, 2003, 4003]:
        pairs = set()
        for e in range(1, q):
            for w in range(1, q):
                if e * w > q:
                    break
                # n with 4ewn - q > 0 dividing q^2 + 4ew^2
                Nv = q * q + 4 * e * w * w
                for g in divisors(Nv):
                    if (g + q) % (4 * e * w) == 0:
                        n = (g + q) // (4 * e * w)
                        h = Nv // g
                        if (h + q) % (4 * e * w) == 0:
                            t = (h + q) // (4 * e * w)
                            assert 4 * e * n * t * w == q * (n + t) + w
                            pairs.add((e, n))
                            pairs.add((e, t))
        rows.append((q, len(pairs), round(log(len(pairs)) / log(q), 3)))
    print('S3 direct==quadruple pairs for q<=83 (all m<=4q^2): OK; pair counts', rows)


def exponents():
    a0, z = 1.4, 0.7
    I = 1 - a0 + a0 * log(a0)
    J0 = 2 * z - 1 - a0 * log(z)
    print('I(1.4)=%.5f J0=%.5f' % (I, J0))
    print('margins (B-exponents): A/A\' small %.3f; eU high-W %.4f; eU low-W %.4f;'
          ' charts high-W %.4f; charts low-W %.4f; S3 %.3f' % (
              0.01 + 1 - 1.92, 0.05 - I, 0.05 + J0 - 0.96, 0.01 + 1 - I - 0.96,
              0.01 + J0 - 0.96, 0.01 - 0.96 / 3))


if __name__ == '__main__':
    reduce_check()
    symbol_lemma()
    check_transfer()
    exponents()
    check_forms()
