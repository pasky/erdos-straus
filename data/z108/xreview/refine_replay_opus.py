"""Independent replay (Opus reviewer) of the elementary claims in notes/z108/REFINE.md @2fdf63b92.
Exact rationals only. Bounded: small n, small boxes.  Run:
  ulimit -v 2000000; timeout 600 uv run --offline --no-project python data/z108/xreview/refine_replay_opus.py
"""
from fractions import Fraction as F
from math import gcd
from itertools import product
import random

def isprime(q):
    if q < 2: return False
    i = 2
    while i * i <= q:
        if q % i == 0: return False
        i += 1
    return True

# --- §2: integrality of b_i = H x_i T / D  <=>  L | H, identity (2), injectivity, rank-one converse
random.seed(108)
bad = 0; checked = 0; packets = 0
for n in range(2, 25):
    for m in range(1, 9):
        for k in (1, 2, 3):
            for _ in range(25):
                xs = [random.randint(1, 60) for _ in range(k)]
                r = F(m, n) - sum(F(1, x) for x in xs)
                if r <= 0: continue
                D, Z = r.numerator, r.denominator
                packets += 1
                T = m * Z - n * D
                assert T > 0
                g = D
                for x in xs: g = gcd(g, m * x)
                L = D // g
                for H in list(range(1, 25)) + [L, 2 * L, L + 1] + ([3 * L - 1] if L > 1 else []):
                    integ = all((H * x * T) % D == 0 for x in xs)
                    checked += 1
                    if integ != (H % L == 0): bad += 1
                    if integ:
                        bs = [H * x * T // D for x in xs]
                        lhs = F(m, H * n * n)
                        rhs = sum(F(1, H * n * x) for x in xs) + sum(F(1, b) for b in bs)
                        assert lhs == rhs
                        # converse: recover D/Z and ratio HT/D
                        assert F(D, Z) == H * n * sum(F(1, b) for b in bs)
                        assert all(F(b, x) == F(H * T, D) for b, x in zip(bs, xs))
print(f"[S2] packets={packets} (H,packet) checks={checked} integrality<=>L|H failures={bad}")

# --- §1: 3361 example has L=1 at m=4
x, y, z = 870, 100830, F(97469, 3)
assert F(4, 3361) == F(1, x) + F(1, y) + 1 / z
D = z.denominator  # z = Z/D, 1/z = D/Z
print("[S1] 3361 example: 1/z = D/Z with D =", D, "gcd(D,4x,4y) =", gcd(D, gcd(4 * x, 4 * y)), "-> L =", D // gcd(D, gcd(4 * x, 4 * y)))

# --- §1/§2: at m=4,k=2, odd D prime to n: L=1 <=> D | gcd(x,y); linked squarefree => L=1
cnt = 0; viol = 0; linked_sf = 0
for n in range(3, 13, 2):
    for x in range(n // 4 + 1, n + 1):
        for y in range(x, 300):
            r = F(4, n) - F(1, x) - F(1, y)
            if r <= 0: continue
            if y > 4 * n * x: break
            D, Z = r.numerator, r.denominator
            if D % 2 == 0 or gcd(D, n) != 1 or D == 1: continue
            cnt += 1
            L = D // gcd(D, gcd(4 * x, 4 * y))
            if (L == 1) != (gcd(x, y) % D == 0): viol += 1
            sf = all(D % (q * q) for q in range(2, int(D ** 0.5) + 2) if q * q <= D)
            D0 = D
            while gcd(D0, y) > 1: D0 //= gcd(D0, y)
            linked = (D0 == 1)
            if sf and linked:
                linked_sf += 1
                if L != 1: viol += 1
            # valuation repetition: at each prime s | D, v_s(x) = v_s(y)
print(f"[S1] m=4 packets with odd D>1 prime to n (n<13 odd, y<300): {cnt}, violations={viol}, linked squarefree={linked_sf}")

# --- Sharpness family: p = 1 (24), x=(p+3)/4, d prime = 5 (6), d not | px
fam = 0
for p in [q for q in range(25, 3000) if isprime(q) and q % 24 == 1]:
    x = (p + 3) // 4
    assert (p * x) % 3 == 1
    for d in range(5, 120, 6):
        if not isprime(d) or (p * x) % d == 0: continue
        y = (p * x + d) // 3
        assert 3 * y == p * x + d
        Z = p * x * y
        assert gcd(d, Z) == 1
        assert F(4, p) == F(1, x) + F(1, y) + F(d, Z)
        assert d // gcd(d, gcd(4 * x, 4 * y)) == d   # L = d
        assert y % d != 0                              # unlinked
        fam += 1
print(f"[S2 sharp] family packets verified: {fam}")
# p = 1 (12) suffices?  (note states 1 (24))
p = 13; x = (p + 3) // 4; assert (p * x) % 3 == 1; d = 5; y = (p * x + d) // 3
assert F(4, p) == F(1, x) + F(1, y) + F(d, p * x * y)
print("[S2 sharp] p=13 (=1 mod 12, not 1 mod 24) also works: family needs only p=1 (12)")

# --- §3 HJ: A/n = sum 1/(Q_{i-1}Q_i); length-3 <-> tuv-u-v=n
def hj(n, A):
    bs = []; num, den = n, A
    while den:
        b = -(-num // den); bs.append(b); num, den = den, b * den - num
    return bs
hjbad = 0
for n in range(2, 150):
    for A in range(1, n):
        if gcd(A, n) != 1: continue
        bs = hj(n, A)
        Qm, Q = 0, 1; s = F(0); Qs = [1]
        for b in bs:
            Qm, Q = Q, b * Q - Qm; Qs.append(Q)
        s = sum(F(1, Qs[i - 1] * Qs[i]) for i in range(1, len(Qs)))
        if s != F(A, n) or Qs[-1] != n or any(b < 2 for b in bs): hjbad += 1
print(f"[S3] HJ identity failures (n<150): {hjbad}")
# direct count of E(n) vs L3(n)
mism = 0
for n in range(2, 120):
    L3 = sum(1 for A in range(1, n) if gcd(A, n) == 1 and len(hj(n, A)) == 3)
    E = 0
    for t in range(2, n + 1):
        for u in range(2, n + 1):
            if t * u - 1 > 2 * n: break
            # v(tu-1) = n + u
            if (n + u) % (t * u - 1) == 0 and (n + u) // (t * u - 1) >= 2: E += 1
    if E != L3: mism += 1
print(f"[S3] #{{t,u,v>=2: tuv-u-v=n}} == #L3(n) for n<120: mismatches={mism}")

# --- §3 regular CF: alternating sum, no vanishing nonempty subsum, height <= 3 log n, A | n t_1
def cf(A, n):
    out = []; a, b = A, n
    while a:
        q = b // a; out.append(q); a, b = b - q * a, a
    return out  # A/n = [0; out...]
cfbad = 0
for n in range(2, 80):
    for A in range(1, n):
        if gcd(A, n) != 1: continue
        bs = cf(A, n)
        Q = [1]; Qm = 0
        for b in bs:
            Qm, Qn = Q[-1], b * Q[-1] + (Q[-2] if len(Q) > 1 else 0)
            Q.append(Qn)
        terms = [F((-1) ** (i - 1), Q[i - 1] * Q[i]) for i in range(1, len(Q))]
        if sum(terms) != F(A, n): cfbad += 1; continue
        if len(terms) <= 12:
            for mask in range(1, 1 << len(terms)):
                if sum(terms[i] for i in range(len(terms)) if mask >> i & 1) == 0: cfbad += 1
        t = [1 / (tm * F(n, A)) for tm in terms]   # t_i = (-1)^(i-1) A Q_{i-1} Q_i / n
        if sum(1 / ti for ti in t) != 1: cfbad += 1
        for ti in t:
            if max(abs(ti.numerator), ti.denominator) > n ** 3 or n % ti.denominator: cfbad += 1
        if (n * t[0]).denominator != 1 or (n * t[0]).numerator % A: cfbad += 1
print(f"[S3] regular-CF row checks (n<80) failures: {cfbad}")
