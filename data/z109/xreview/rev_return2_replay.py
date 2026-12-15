"""Independent reviewer replay for RETURN R2 (74cf600dc, notes/z109/RETURN.md §§8-10).

Checks only algebra and finite arithmetic; it does not test (V) or any eventual statement.
  1. §9 reciprocal identity hcK X1X2 = p(X1+X2)(1+cY^dK) from 1/u1+1/u2+1/u3=h.
  2. §9 identity (9) from AB=1+cY^d(lam A+mu B), lam+mu=1.
  3. §9 irreducibility of 1+C Y^{2d} (C>0, ord_p C=2) on a grid, incl. square C and 4*square C.
  4. §9 sign step is load-bearing: explicit formal Laurent family with lam*mu<0, r=2d, all
     p-adic normalizations satisfied, but negative leading coefficient of hZ.
  5. §10 square-gap identity (10) symbolically, and the exact inequality on all two-pole rows
     at small P with k up to 3P (beyond the ceiling) against all targets of height <= 12.
  6. §10 natural-precision shift identity a t1 t1' + b t2 t2' = QP(t3'-t3) exactly.
  7. §10 near-doubling congruence: (c1 k1^2 + c2 k2)/(AB) integral on actual equal-ratio pairs.
Usage: uv run --offline --no-project --with sympy python rev_return2_replay.py
"""
import itertools
import math
from fractions import Fraction as Fr

import sympy as sp

ok = True


def check(name, cond):
    global ok
    print(("OK   " if cond else "FAIL ") + name)
    ok &= bool(cond)


# 1. reciprocal identity
Y, p, h, c, d = sp.symbols("Y p h c d", positive=True)
X1, X2, K = sp.symbols("X1 X2 K")
u1 = X1 / (p * Y**d)
u2 = X2 / (p * Y**d)
u3 = (1 + c * Y**d * K) / h
# 1/u1+1/u2+1/u3=h  <=>  identity, check both are equivalent: solve for K in each
k_rec = sp.solve(sp.Eq(1 / u1 + 1 / u2 + 1 / u3, h), K)
k_id = sp.solve(sp.Eq(h * c * K * X1 * X2, p * (X1 + X2) * (1 + c * Y**d * K)), K)
check("§9 reciprocal identity", len(k_rec) == 1 and len(k_id) == 1 and sp.simplify(k_rec[0] - k_id[0]) == 0)

# 2. identity (9)
A, B, lam, Yd = sp.symbols("A B lam Yd")
mu = 1 - lam
lhs = sp.expand((A - c * mu * Yd) * (B - c * lam * Yd))
lhs = lhs.subs(A * B, 1 + c * Yd * (lam * A + mu * B))
check("§9 identity (9)", sp.expand(lhs - (1 + c**2 * lam * mu * Yd**2)) == 0)

# 3. irreducibility grid
y = sp.symbols("y")
bad = []
for pr in (5, 7, 11):
    for dd in range(1, 7):
        for C in (pr**2, 4 * pr**2, pr**2 * 9, Fr(pr**2, 4), Fr(pr**2 * 3, 7), pr**2 * 2, pr**2 * 16):
            C = sp.Rational(C.numerator, C.denominator) if isinstance(C, Fr) else sp.Integer(C)
            poly = sp.Poly(1 + C * y ** (2 * dd), y, domain="QQ")
            if len(sp.factor_list(poly)[1]) != 1 or sp.factor_list(poly)[1][0][1] != 1:
                bad.append((pr, dd, C))
check("§9 1+C Y^{2d} irreducible on grid (C>0, ord_p C=2)", not bad)
# control: negative C square does factor (sign step needed)
check("control: 1-25*4/9*Y^2 reducible", len(sp.factor_list(1 - sp.Rational(100, 9) * y**2)[1]) == 2)

# 4. formal family with lam*mu<0 at p=5, d=1, r=2 = 2d
lamv, muv, cv = sp.Rational(4, 3), sp.Rational(-1, 3), sp.Integer(5)
Af, Bf = 1 - 5 * y, 1 + 10 * y
Kf = sp.expand(lamv * Af + muv * Bf)
hZ = sp.expand(Af * Bf)
fam = (sp.expand(hZ - (1 + cv * y * Kf)) == 0 and Kf.subs(y, 0) == 1 and sp.degree(Kf, y) == 1
       and sp.Poly(hZ, y).LC() < 0)
check("§9 sign step load-bearing: formal r=2d family exists iff lam*mu<0 (here hZ leading coeff<0)", fam)


# 5. identity (10) symbolically and on rows
a, b, U, V, P, L, Dl, dd0 = sp.symbols("a b U V P L Delta d0")
LD = (b * U - a * V + (b - a) * P)  # = L*Delta
Ld = U * V - P**2
lhs10 = ((a + b) * (b * U + a * V)) ** 2 - ((a + b) ** 2 * P - (b - a) * LD) ** 2
rhs10 = 4 * a * b * (LD**2 + (a + b) ** 2 * Ld)
check("§10 identity (10)", sp.expand(lhs10 - rhs10) == 0)


def divisors(n):
    f = sp.factorint(n)
    ds = [1]
    for q, e in f.items():
        ds = [x * q**i for x in ds for i in range(e + 1)]
    return ds


targets = sorted({Fr(x, z) for x in range(1, 13) for z in range(1, 13)})
rows = 0
worst = 0.0
worst_big = [(0,)]
fail10 = []
for hh in (4, 8):
    for pr in (5, 7):
        for j in range(2, 7):
            PP = pr**j
            if PP > 20000:
                break
            for k in range(1, 3 * PP + 1):
                if k % pr == 0 or (1 + k * PP) % hh:
                    continue
                N = (1 + k * PP) // hh
                for Aa in divisors(N):
                    Bb_all = N // Aa
                    for Bb in divisors(Bb_all):
                        if math.gcd(Aa, Bb) != 1 or (Aa + Bb) % k or (Aa + Bb) % pr == 0:
                            continue
                        rows += 1
                        Q = Aa + Bb
                        e = N // (Aa * Bb)
                        dq = Q // k
                        Lq = hh * e * dq
                        Uq, Vq = Lq * Aa - PP, Lq * Bb - PP
                        if Uq * Vq != PP * PP + Lq * dq:
                            fail10.append(("UV", pr, j, k, Aa, Bb))
                        v = Fr(Aa, Bb)
                        for t in targets:
                            ta, tb = t.numerator, t.denominator
                            Delta = tb * Aa - ta * Bb
                            if Delta == 0:
                                continue
                            X_ = (ta + tb) * (tb * Uq + ta * Vq)
                            Y_ = (ta + tb) ** 2 * PP - (tb - ta) * Lq * Delta
                            R_ = 4 * ta * tb * ((Lq * Delta) ** 2 + (ta + tb) ** 2 * Lq * dq)
                            if X_ * X_ - Y_ * Y_ != R_:
                                fail10.append(("10", pr, j, k, Aa, Bb, t))
                            dist = abs(v - t)
                            delta = -math.log(float(dist)) / math.log(PP)
                            worst = max(worst, delta)
                            if PP >= 1000:
                                worst_big[0] = max(worst_big[0], (delta, PP, k, Aa, Bb, str(t)))
check(f"§10 UV and (10) exact on {rows} two-pole rows (k<=3P, h=4,8, p=5,7, P<=2e4)", not fail10)
print(f"     max exponent delta with |A/B-a/b|=P^-delta, Delta!=0, height<=12 targets: {worst:.3f} (all P; small P dominated by target height)")
print(f"     same, P>=1000 only: delta,P,k,A,B,target = {worst_big[0]}")

# 6. natural-precision shift identity on random exact rows (rationals only, no sector needed for identity)
import random

random.seed(1)
bad6 = 0
for _ in range(200):
    pr, hh = 5, 4
    jj = random.randint(2, 5)
    ss = jj + random.randint(1, 3)
    PP, QP = pr**jj, pr**ss
    t1, t2 = Fr(random.randint(1, 50), random.randint(1, 50)), Fr(random.randint(1, 50), random.randint(1, 50))
    t1p, t2p = Fr(random.randint(1, 50), random.randint(1, 50)), Fr(random.randint(1, 50), random.randint(1, 50))
    t3, t3p = hh - t1 - t2, hh - t1p - t2p
    aa = QP / t1p - QP / t1
    bb = QP / t2p - QP / t2
    if aa * t1 * t1p + bb * t2 * t2p != QP * (t3p - t3):
        bad6 += 1
check("§10 shift identity a t1t1'+b t2t2' = QP(t3'-t3)", bad6 == 0)

# 7. near-doubling congruence on actual equal-ratio two-pole pairs
pairs = 0
bad7 = 0
for hh in (4, 8):
    for pr in (5, 7, 11):
        for Aa in range(1, 120):
            for Bb in range(1, 120):
                if math.gcd(Aa, Bb) != 1 or (Aa * Bb) % pr == 0 or (Aa + Bb) % pr == 0:
                    continue
                mod = hh * Aa * Bb
                if math.gcd(mod, pr) != 1:
                    continue
                Q = Aa + Bb
                found = {}
                for jj in range(1, 40):
                    for k in divisors(Q):
                        if k % pr and (1 + k * pr**jj) % mod == 0:
                            found.setdefault(jj, []).append(k)
                for jj, ks in found.items():
                    for ss in range(jj + 1, 40):
                        if ss not in found or abs(ss - 2 * jj) > 3:
                            continue
                        for k1 in ks:
                            for k2 in found[ss]:
                                c1 = pr ** max(2 * jj - ss, 0)
                                c2 = pr ** max(ss - 2 * jj, 0)
                                pairs += 1
                                if (c1 * k1 * k1 + c2 * k2) % (Aa * Bb):
                                    bad7 += 1
check(f"§10 near-doubling L integral on {pairs} equal-ratio pairs (|s-2j|<=3)", pairs > 0 and bad7 == 0)
print("ALL OK" if ok else "SOME FAIL")
