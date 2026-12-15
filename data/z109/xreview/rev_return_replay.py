# Independent replay (Opus reviewer, z109) of the elementary/finite parts of notes/z109/RETURN.md @ 02301bb80.
# Checks: (a) §6 cyclotomic identity and expansion; (b) §6 example 1 rows satisfy (1) at both orders and
# the factor-theorem shape (2); (c) §6 example 2 congruence construction (modular, large j); (d) §5 odd-power
# test vs sympy factorisation on a small grid; (e) §5 discriminant/resultant gcd claim on small cases;
# (f) small-size empirical probe of AB | gcd(N1, N2^2) for power-close changed two-pole pairs (evidence only).
import sys
from math import gcd
from sympy import symbols, Poly, cyclotomic_poly, factor_list, isprime, discriminant, resultant, div, Rational

Z, X = symbols('Z X')
ok = True
def check(c, msg):
    global ok
    if not c:
        ok = False
        print("FAIL:", msg)

# (a)
f = Poly(Z**6 - Z**3 + 1, Z)
g = Poly((Z**2 - Z + 1) * (Z**4 - Z**3 + Z**2 - Z + 1), Z)
check(f == Poly(cyclotomic_poly(18, Z), Z), "f=Phi18")
check(g == Poly(cyclotomic_poly(6, Z) * cyclotomic_poly(10, Z), Z), "g=Phi6Phi10")
prod = Poly(1 + Z, Z) * f * g
q, r = div(Poly(1 + Z**45, Z), prod)
check(r.is_zero, "(1+Z)fg | 1+Z^45")
# f/g = 1 + 2/Z + O(1/Z^2): f - g = 2Z^5 + lower
check((f - g).degree() == 5 and (f - g).LC() == 2, "f/g expansion")

def row_ok(h, p, j, k, A, B):
    N = 1 + k * p**j
    return (gcd(A, B) == 1 and N % (h * A * B) == 0 and (A + B) % k == 0
            and (k * A * B * (A + B)) % p != 0)

# (b) example 1: h=4, p=7,11,19, j odd, s=45r, r odd
for p in (7, 11, 19):
    for j in (1, 3, 5):
        check(row_ok(4, p, j, 1, 1, 1), f"ex1 first row p={p} j={j}")
    for rr in (1, 3, 5):
        Zv = p**rr
        fa, ga = int(f.eval(Zv)), int(g.eval(Zv))
        c = gcd(fa, ga)
        A2, B2 = fa // c, ga // c
        check(row_ok(4, p, 45 * rr, 1, A2, B2), f"ex1 second row p={p} r={rr}")
        # (2): F(X)=f(p^r X), G(X)=g(p^r X) divide 1+p^s X^45 with constant term 1
        F = Poly(f.as_expr().subs(Z, Zv * X), X); G = Poly(g.as_expr().subs(Z, Zv * X), X)
        U2 = Poly(1 + p**(45 * rr) * X**45, X)
        check(div(U2, F * G)[1].is_zero and F.eval(0) == 1 and G.eval(0) == 1, "ex1 (2) shape")
        # defect order p^{-r}
        dv = abs(Rational(fa, ga) - 1)
        check(Rational(1, p**rr) < dv < Rational(3, p**rr), "ex1 defect ~2p^-r")

# (c) example 2: L=3^45, B prime, B = -f(3)/g(3) mod L, prime to 210; p = 1 mod lcm(840,L), 3p=-1 mod 4B
L = 3**45
f3, g3 = int(f.eval(3)), int(g.eval(3))
c0 = (-f3 * pow(g3, -1, L)) % L
B = None
t = 0
while True:
    cand = c0 + t * L
    if cand > 1 and gcd(cand, 210) == 1 and isprime(cand):
        B = cand; break
    t += 1
check(B % 3 == 2, "B = -1 mod 3")
from sympy.ntheory.modular import crt
Mod1 = 840 * L // gcd(840, L)
# p = 1 mod Mod1, p = -inv(3) mod B ; mod 4 already compatible (p=1 mod 4 gives 3p=3=-1 mod 4)
res = crt([Mod1, B], [1, (-pow(3, -1, B)) % B])
base, mod = int(res[0]), int(res[1])
p = None
for i in range(1, 200000):
    cand = base + i * mod
    if cand > B + 1 and isprime(cand):
        p = cand; break
check(p is not None, "found p")
check((3 * p + 1) % (4 * B) == 0 and p % 840 == 1 and p % L == 1, "p congruences")
# orders: B prime so ord_{4B}(p) | lcm(2, B-1); use j,r = 1 + e*lcm(2,B-1)
e0 = 2 * (B - 1) // gcd(2, B - 1)
for (jj, rr) in ((1, 1), (1 + e0, 1 + 3 * e0), (1 + 7 * e0, 1 + e0)):
    check((1 + 3 * pow(p, jj, 4 * B)) % (4 * B) == 0, "4B | 1+3p^j")
    check((1 + 3 * pow(p, rr, 4 * B)) % (4 * B) == 0, "4B | 1+Z")
    Zm = (3 * pow(p, rr, L)) % L
    check((f.eval(Zm) + B * g.eval(Zm)) % L == 0, "L | f(Z)+B g(Z)")
    Zp = 3 * pow(p, rr, p) % p  # = 0
    check((f.eval(Zp) + B * g.eval(Zp)) % p != 0 and (B * f.eval(Zp) * g.eval(Zp)) % p != 0, "p-unit entries/sum")
    check((1 + 3 * pow(p, jj, 8)) % 8 != 0, "8 does not divide 1+3p^j")
# literal check at r=j=1 including reduction (gcd) and (1)
Zv = 3 * p
fa, ga = int(f.eval(Zv)), B * int(g.eval(Zv))
c = gcd(fa, ga)
check(row_ok(4, p, 45, L, fa // c, ga // c), "ex2 second row literal at r=1")
check(row_ok(4, p, 1, 3, 1, B), "ex2 first row literal at j=1")

# (d) odd-power test: 1+K X^D, K odd>0, reducible over Q iff some odd prime q|D with K a q-th power
from sympy import perfect_power, primefactors
def is_qth_power(K, q):
    r = round(K ** (1.0 / q))
    return any((r + d) ** q == K for d in (-1, 0, 1) if r + d > 0)
cnt = 0
for D in range(1, 25):
    for K in range(1, 260, 2):
        fl = factor_list(1 + K * X**D)[1]
        red = len(fl) > 1 or fl[0][1] > 1
        pred = any(is_qth_power(K, q) for q in primefactors(D) if q % 2 == 1)
        check(red == pred, f"odd-power test D={D} K={K}")
        cnt += 1

# (e) disc(1+K X^D) = +-D^D K^(D-1)
for D in range(1, 9):
    for K in (3, 5, 27, 49):
        dsc = discriminant(1 + K * X**D, X)
        check(abs(dsc) == D**D * K**(D - 1), f"disc D={D} K={K}")

# (f) evidence probe: h=4, small p, all two-pole rows (1) with k <= KMAX at orders j<=JMAX;
# for pairs j<s<=3j with v != w and |v-w| < p^{-delta j}, test AB | gcd(N1, N2^2).
from sympy import divisors
def rows(h, p, j, KMAX):
    out = []
    for k in range(1, KMAX + 1):
        if k % p == 0: continue
        N = 1 + k * p**j
        if N % h: continue
        M = N // h
        for A in divisors(M):
            for B in divisors(M // A):
                if gcd(A, B) == 1 and (A + B) % k == 0 and (A * B * (A + B)) % p:
                    out.append((k, A, B, N))
    return out
print("example 2: B =", B, "p =", p)
probe = 0; viol = []
delta = 0.5
for pp in (7, 11):
    JMAX = 9 if pp == 7 else 7
    R = {j: rows(4, pp, j, 6) for j in range(1, JMAX + 1)}
    for j in R:
        for s in R:
            if not (j < s <= 3 * j): continue
            for (k1, A, B, N1) in R[j]:
                v = A / B
                if not (0.05 < v < 20): continue
                for (k2, A2, B2, N2) in R[s]:
                    w = A2 / B2
                    if A * B2 == A2 * B: continue
                    if j >= 3 and abs(v - w) < pp ** (-delta * j):
                        probe += 1
                        if gcd(N1, N2 * N2) % (A * B):
                            viol.append((pp, j, s, k1, A, B, k2, A2, B2))
print("probe pairs:", probe, "AB|gcd(N1,N2^2) small-size exceptions (asymptotic claim, evidence only):", len(viol), viol[:5])
print("odd-power grid cases:", cnt)
print("ALL CHECKS OK" if ok else "SOME CHECKS FAILED")
