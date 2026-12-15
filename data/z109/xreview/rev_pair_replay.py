"""Independent Opus replay for notes/z109/PAIR.md (commit 63c57536d).

Checks, all exact integer/rational arithmetic (no floats in decisions):
 A. §5 attainments: actual ES rows built from GEOM (3) at real orders j, s=j+m,
    verifying sum 1/u = h, the p-adic sector, A'B' | N2 etc., and the contact
    exponent log|w/v-1| / log P against 1/14 and 1/35.
 B. §4 signed totient gap: for every odd e<=E with few enough divisors, every
    nonzero eps in {0,+-1}^{div e} with sum eps_u phi(u)=0; compute the exact rate
    1/R (R=e/r_min, r_min = least r with b_r != 0 in prod (1+a^r)^{b_r}).
 C. §1 even-order Jacobi obstruction: brute force over small p, even n, k, A, B.
 D. §3 factorization pattern of 1+a^e Z^d (cyclotomic + Aurifeuillean split)
    against SymPy factor_list for small cases.
"""
import math, sys
from fractions import Fraction
from itertools import product
from sympy import factorint, divisors, totient, mobius, symbols, Poly, factor_list

def part_A():
    print('== A: attainments ==')
    for h in (4, 8):
        # p=7, m=6: X = 7^((j-1)/14), j = 1 mod 14, j odd
        for j in (15, 29, 43, 141, 701, 1401):
            p, m = 7, 6
            X = 7 ** ((j - 1) // 14)
            F = lambda x: 343*x**6 + 343*x**5 + 147*x**4 + 49*x**3 + 21*x**2 + 7*x + 1
            check_pair(h, p, j, m, 1, 1, 1, 1, F(X), F(-X), want=Fraction(1, 14))
        # p=23, m=104: s = 0 mod 105, s/105 odd
        for s in (105, 315, 525, 2205, 10605):
            p, m = 23, 104
            j = s - m
            X = 23 ** (s // 105)
            cyc = lambda n: Poly(__import__('sympy').cyclotomic_poly(n, symbols('x')), symbols('x'))
            A2 = int(cyc(30).eval(X) * cyc(14).eval(X)); B2 = int(cyc(42).eval(X) * cyc(6).eval(X))
            check_pair(h, p, j, m, 1, 1, 1, 1, A2, B2, want=Fraction(1, 35))

def vp(n, p):
    n = Fraction(n); c = 0
    num, den = n.numerator, n.denominator
    while num % p == 0: num //= p; c += 1
    while den % p == 0: den //= p; c -= 1
    return c

def row(h, p, i, k, A, B):
    """GEOM (3) row at order i; returns u's after checking all conditions."""
    P = p ** i; N = 1 + k * P
    assert math.gcd(A, B) == 1 and N % (h * A * B) == 0 and (A + B) % k == 0
    assert k % p and (A + B) % p and (A * B) % p
    e = N // (h * A * B); d = (A + B) // k
    u = [Fraction(e * d * B, P), Fraction(e * d * A, P), Fraction(N, h)]
    assert sum(1 / x for x in u) == h
    t = [1 / x for x in u]
    vals = [vp(x, p) for x in t]
    assert sorted(vals) == [0, i, i] and vp(t[0] + t[1], p) == i
    for x in u:  # u in Z[1/p], positive
        den = x.denominator
        while den % p == 0: den //= p
        assert x > 0 and den == 1
    return u, t, P

def check_pair(h, p, j, m, k1, k2, A, B, A2, B2, want):
    s = j + m
    u1, t1, P = row(h, p, j, k1, A, B)
    u2, t2, _ = row(h, p, s, k2, A2, B2)
    assert max(u2) <= p ** s  # height O(p^i): k bounded
    dist = max(abs(a - b) for a, b in zip(t1, t2))
    ratio = abs(Fraction(A2, B2) / Fraction(A, B) - 1)
    lg = lambda q: math.log(q.numerator) - math.log(q.denominator)
    ex_d = -lg(dist) / math.log(P); ex_r = -lg(ratio) / math.log(P)
    # normalized constant ratio * P^want should stay bounded above and below
    c = math.exp(lg(ratio) + float(want) * math.log(P))
    print(f' h={h} p={p} j={j} s={s}: dist exp {ex_d:.5f}, ratio exp {ex_r:.5f} (target {float(want):.5f}), |w/v-1|*P^target = {c:.4f}')

def part_B(E=4000, maxdiv=12, mindiv=0):
    print('== B: signed totient gap ==')
    best = None; tested = 0; skipped = []
    for e in range(1, E + 1, 2):
        ds = divisors(e)
        if len(ds) > maxdiv:
            skipped.append(e); continue
        if len(ds) < mindiv: continue
        ph = [int(totient(u)) for u in ds]
        n = len(ds)
        # b_r = sum_{r|u} eps_u mu(u/r)
        M = [[int(mobius(u // r)) if u % r == 0 else 0 for u in ds] for r in ds]
        # meet in the middle on the balance
        h1 = n // 2
        L = {}
        for eps in product((-1, 0, 1), repeat=h1):
            L.setdefault(sum(a * b for a, b in zip(eps, ph[:h1])), []).append(eps)
        for eps2 in product((-1, 0, 1), repeat=n - h1):
            sm = -sum(a * b for a, b in zip(eps2, ph[h1:]))
            for eps1 in L.get(sm, ()):
                eps = eps1 + eps2
                if not any(eps): continue
                tested += 1
                for idx, r in enumerate(ds):  # ds ascending
                    if sum(M[idx][c] * eps[c] for c in range(n)):
                        R = Fraction(e, r)
                        if best is None or R < best[0]:
                            best = (R, e, dict(zip(ds, eps)))
                        break
                else:
                    raise AssertionError('nonzero eps with all b zero')
    print(f' odd e<={E}, <= {maxdiv} divisors: {tested} balanced patterns; min R = {best[0]} at e={best[1]}')
    print(f'  witness eps: { {u: x for u, x in best[2].items() if x} }')
    print(f'  skipped (too many divisors): {skipped[:12]}{"..." if len(skipped) > 12 else ""} ({len(skipped)})')
    return best

def jac(a, n):
    from sympy import jacobi_symbol
    return jacobi_symbol(a, n)

def part_C():
    print('== C: even order obstruction ==')
    hits = 0; cases = 0
    for h in (4, 8):
        for p in (5, 7, 11, 13, 17, 19, 23):
            for n in (2, 4, 6):
                P = p ** n
                for k in range(1, 60):
                    if k % p == 0: continue
                    N = 1 + k * P
                    if N % h: continue
                    for A in range(1, 80):
                        for B in range(1, 80):
                            if (A + B) % k or math.gcd(A, B) != 1 or (A + B) % p == 0: continue
                            cases += 1
                            if N % (h * A * B) == 0:
                                hits += 1; print('  HIT', h, p, n, k, A, B)
    print(f' scanned {cases} (h,p,n,k,A,B) with k|A+B: {hits} rows at even order')

def part_D():
    print('== D: factorization pattern (Capelli/Aurifeuille) ==')
    Z = symbols('Z')
    def predict(a, e, D):
        # number and degrees of Q-irreducible factors of 1+a^e Z^(eD)
        f = factorint(a); d0 = 1
        for q, v in f.items():
            if v % 2: d0 *= q
        degs = []
        for u in divisors(e):
            ph = int(totient(u))
            if D % 2 == 0 and u % d0 == 0:
                degs += [ph * D // 2] * 2
            else:
                degs.append(ph * D)
        return sorted(degs)
    cases = [(7, 7, 2), (7, 7, 1), (7, 7, 4), (7, 21, 2), (3 * 7 * 7, 3, 2), (11, 11, 2), (15, 15, 2),
             (7 ** 3, 7, 2), (3, 3, 2), (3, 9, 2), (7, 7, 6), (19 * 9, 19, 2), (2 * 7 + 1, 15, 4)]
    for a, e, D in cases:
        d = e * D
        # e must equal gcd(d, valuations of a^e) for the note's normalization
        g = d
        for v in factorint(a ** e).values(): g = math.gcd(g, v)
        if g != e or a % 4 != 3: continue
        _, fl = factor_list(1 + a ** e * Z ** d)
        got = sorted(Poly(f, Z).degree() for f, mult in fl for _ in range(mult))
        pr = predict(a, e, D)
        print(f' a={a} e={e} D={D}: sympy {got} predicted {pr} {"OK" if got == pr else "MISMATCH"}')
        assert got == pr

if __name__ == '__main__':
    if len(sys.argv) > 2 and sys.argv[1] == 'gap':  # gap E maxdiv mindiv
        part_B(*map(int, sys.argv[2:5]))
    else:
        part_A(); part_C(); part_D(); part_B(int(sys.argv[1]) if len(sys.argv) > 1 else 3000)
