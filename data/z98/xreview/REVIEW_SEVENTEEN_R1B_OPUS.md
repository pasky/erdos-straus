# Opus hostile supplement — SEVENTEEN R1b (cb33228ec..666175574)

Reviewer: Claude Opus (cross-lab; author Astra). Range: efde9d715 (R1a fixes, §§5–6, `scripts/z98_seventeen_mix.py`) and
666175574 (§§7–8, `scripts/z98_seventeen_arms.py`), read with `git show`. Prior review: `REVIEW_SEVENTEEN_OPUS.md`
(R1a, ba08462ba). Dependencies read: `GEOM_LATTICE.md` §2 Thm 1, `CRITICAL.md` §§9–13 (B2 criterion §13), `z91/HEIGHT.md` §9.
STOP was absent throughout. No ES claim; nothing to ALERT.

## Verdict

| item | verdict |
|---|---|
| R1a fixes (label inputs, n≡5 mod 17^{L+1}, Vaughan remark, c′=1/8) | **Applied correctly.** R1 closed. c′=1/8 is conservative (λ₁≥3/16 ⇒ s≤3/4 ⇒ decay e^{−t/4}). |
| §5 forced direction L=3k−2f, T=k−12f; g\|34; norm-direction filter; coordinate budget | **Correct** (elementary; upper bound rel. the 2-dim Hermite constant). |
| §6 minimum s=281 at p=96769 over all paid content divisors | **Correct; now independently replayed** (second engine, full representation search). Can be CERTIFIED (two engines). |
| §7 gap-three test, lift identity, whole-arm theorem (5-row table) | **Correct** (elementary); independently brute-checked. |
| §8 t=3 relaxed-payment failures at 2521, 68209, 96769; nonprimitive normalization | **Correct** (finite, now two engines). **Scope wording fix required (S1).** |
| §8 prime-source pivot ("refutes a prime-source version") | **Correct at 2521 only. Scope fix required (S2):** at both prime–prime inputs a prime source already exists. |
| §8 cross-gap t=843 and m=2 (t=599) examples | **Correct.** |
| Triage NULL, STATUS delta none | **Agree.** |

## 1. §5 — fixed-prime projections

* LV−TM=[(3k−2f)(p+12)−(k−12f)(3p+2)]/17=2(pf+k) ✓, and the affine proportionality forces (L,T) up to scale ✓. g=gcd(L,T) divides 3T−L=−34f and 12L−2T=34k, so g|34 when (f,k)=1 ✓.
* A≡B mod D in ℤ[i] ⇒ D | |A|²−|B|²=s(a−c)=±2s(pf+k)/g ✓.
* Norm filter: V,M are norms of primes 1 mod 4; for q≡3 (4), q∤g, so q divides at most one of L,T, and parity of v_q(s) forces v_q(L), v_q(T) even ✓. Splitting a representation of sa into norm-V and norm-s|L|/g Gaussian factors is always possible (exponents of π, π̄ in A sum to ≥ v_q(V)) ✓.
* Lower bound: A≠B (else pf+k=0), so D≤|A−B|≤√s(√a+√c) ✓.
* Upper bound: D odd and D|pf+k give D|m(a−c), m=gcd(17,g) ✓; z↦A₀z−B₀z̄ has determinant |A₀|²−|B₀|²=m(a−c)≠0 ✓; with Smith form diag(d₁,d₂), d₁d₂=m(a−c), the preimage of Dℤ[i] has index D²/(gcd(D,d₁)gcd(D,d₂))≤D since Σ min(v_q D, v_q d_i) ≥ v_q D prime-by-prime ✓; shortest vector |z|²≤(2/√3)·index ✓. The note correctly says this presupposes the paid D (tautological as an explanation).

## 2. §6 — the 281 minimum at 96769 (normalizations)

* Reduction to (k,d)=1: a common s=gcd(k,d) cannot contain p (k,d≥p makes 4efkd>pf+k+d) and divides f; the scaled row has the same direction L:T and the same D ✓. In a primitive row (k,f)=1 ✓.
* `rows()` enumeration bounds (w≤√(p/b) ⇒ unique e; else e≤min(√(p/b),(p+2b)/(4b²)), w∈(p/4eb,(p+b)/(4eb−1)]) checked line by line: complete for primitive rows ✓.
* `first_possible` is a necessary test only (2Re(AZ̄)=s(a−c)/D+Dq and the Lagrange identity; s, q norms); it excludes s≤280 for all four directions and the explicit (A,B) at 281 is asserted ✓.
* **Independent replay (Opus engine).** (i) Type II solutions enumerated by a *different* method: x-loop over p/4<x≤3p/4, factor pairs of x² with (mY−x)(mZ−x)=x², m=4x−p, then mapped to (e,f,b,d) as in `GEOM_LATTICE` Thm 1: **22** primitive rows ✓. (ii) LT>0 and norm filter: exactly (1,20,8799), (5,109,80659), (43,4,2063), (71,2200,6872799) ✓. (iii) **Full** search (no necessary-test shortcut): for every norm s≤281 (106 values), all representations of sa and sc with all signs, all pairs, testing D | both coordinates of A−B: first hit at **s=281**, direction (43,4), A=3475+6864i, B=−23344−26144i ✓. No direction hits below 281.

## 3. §7 — gap-three test and whole-arm classification

* R=(p+3)/4 is odd and ≡1 mod 6 for p≡1 (24); r≡2 (3), r|R gives 3/(pR)=1/Y+1/Z with Y=pR(r+1)/(3r), Z=pR(r+1)/3 ✓. Failure ⇒ R an Eisenstein norm ⇒ p+3=C²+3B² ✓.
* Lift: A²+3v²=(p+3)f and k=3f−3v²−u² give A²−u²=pf+k ✓; k>0 ⇔ u²+3v²<3f ✓.
* Whole-arm proof: from D(D+2u)=pf+k with D=4efk−1 one gets (k+2u−1)/f=4ek(D−1+2u)−p=j ✓; j≡−p≡3 (4) ✓; j=3−((u−1)²+3v²)/f ✓; j>−5 since 2√(3f)<5f ✓; j=3 ⇒ u=1,v=0, p+3=16e²fk², impossible mod 8 ✓; j=−1 ⇒ f=1−k−2u≤2√(3f−1) ⇒ f≤11 ✓; p formula 16e²fk²+4ek(2u−2)+1 ✓; converse ✓. Consequence worth stating: u<0 always, i.e. only the **larger** arm can pay whole.
* **Independent check:** (a) j=−1 rows for f<40 → exactly the five listed; (b) brute force over **all integers** n<4·10⁵ in the six Mordell classes, f<60, all v²<f, all u: every whole-arm payment found has (f,k,u,v) in the table, and all five rows occur ✓.
* Stress p=376609792609=448e²−80e+1 at e=28994 ✓; p≡5 (17), V, M, R prime (author's script; trial division). The "other cheap payment" from 43|p+1 is explicit: II.b with b=1, e=(43+1)/4=11, since 43 | p+4·11 ✓ (suggest saying so).

## 4. §8 — relaxed payments, nonprimitive rows, prime sources

* Normalization: every (F,K,D) with D|pF+K, D=4e′FK−1 arises from a primitive row by s=gcd(K,d), s|f, s²|e ✓. Skipping K≥3F is valid (K=3F forces u=v=0 and the primitive row (f,k)=(1,3), i.e. a divisor ≡11 mod 12 of 4R, excluded when R has no divisor 2 mod 3); the note should say why (O2). No K=3F payments occur at the three primes anyway.
* **Independent replay** of the t=3 relaxed test with a v-loop (A²=(p+3)F−3v², then A²−(pF+K) a square) over all payments (6, 80, 46 at 2521, 68209, 96769): **no lift** at any of the three ✓. R=631 (prime), 17053 (prime), 24193=13·1861: all prime factors 1 mod 3 ✓.
* **S1 (required scope wording).** §8 says "still false … even for prime V,M. At each of 2521, 68209 and 96769 …". At **2521, M=445=5·89 is composite** (V=149 prime). The prime–prime inputs are 68209 (V=4013, M=12037) and 96769 (V=5693, M=17077). Rephrase: "(V,M both prime at 68209 and 96769; at 2521 only V)".
* **Prime sources.** The 2521 list 843, 3267, 8067, 158763, 175563, 1241687, 1590123, 12977163, all composite, is reproduced with an independent divisor engine ✓, and the enumeration is complete (t=(A²−pF)/(F−v²) is determined; A²>pF so t>0, so Python's `%` on negatives cannot fire). **But** the same exhaustive search finds **prime sources at both prime–prime inputs**: 152 sources at 68209 (prime examples t=19211, A=493, v=1, F=3, K=6, D=143; also 22651, 44699, …) and 166 at 96769 (t=2711, A=443, v=1, F=2, K=7, D=391, u=52; also 6271, 47543, …), all with t≤2p, each replayed to an exact Type II identity. **S2 (required):** state that the prime-source refutation is a single counterexample at 2521 (M composite, R prime), and that at 68209 and 96769 an m=1 prime source with t≤2p exists. This also answers the "next falsifiable pivot" for m=1 on these two prime–prime inputs: positively, so the proposed test is not sharp there. (None of this is an ES statement; all three primes have other ES solutions.)
* t=843: X=841=29², and by Rav's criterion no two divisors of pX sum to 0 mod 843 (rechecked over all divisor pairs) ✓; the lift A=58, u=29, K=2, D=87, e=11, d=29 satisfies 4eFKd=pF+K+d ✓. m=2, t=599 prime: 109²+599=4·3120, (109²−41²)/4=2550=p+29, D=1275, 116 | 1276 ✓.

## 5. Required / optional

* **S1 (required).** Fix "even for prime V,M" in §8 (2521 has M=5·89).
* **S2 (required).** Scope the prime-source refutation to 2521 and record that prime sources exist at 68209 and 96769 (m=1, t≤2p); revise the "next falsifiable pivot" accordingly.
* **S3 (required, label hygiene).** §0 should label R1b parts explicitly: §5 PROVED elementary (upper bound rel. 2-dim Hermite); §6 CERTIFIED (two engines: author + this replay); §7 whole-arm theorem PROVED elementary; §8 finite tests CERTIFIED (two engines). Update `Review:` to cite this file.
* O1. Say in §7 that only the larger arm (u<0) can pay whole.
* O2. Justify the K<3F skip in §8 (one sentence, as above).
* O3. Name the 43|p+1 payment at the stress prime (II.b, b=1, e=11).

## 6. Not checked

The author scripts' trial-division primality of the 12-digit stress prime and its V, M, R (assumed; they ran in 0.15 s); no search of m=2 sources beyond the given example; no Lean; no literature beyond Rav's criterion and repository priority.

## 7. Replays (all bounded; total <3 s)

Author scripts at 666175574 (from a temp checkout with `-m scripts.…`): `z98_seventeen` 0.13 s, `z98_seventeen_mix` 0.14 s (22 rows, 4 directions, paid at 281), `z98_seventeen_arms` 0.15 s (five-row table, eight composite sources, three empty repartitions, stress paid). All outputs match the note.

Independent replay `(ulimit -v 2000000; timeout 89 uv run --offline --no-project python -B rep17b.py)` (1.8 s); output:

```
1 Type II primitive unordered rows at 96769: 22
2 directions: [(1, 20, 8799), (5, 109, 80659), (43, 4, 2063), (71, 2200, 6872799)]
3 least s per direction (<=281): {(43, 4, 2063): (281, (3475, 6864, -23344, -26144))}
4a j=-1 rows f<40: [(1, 2, -1, 0), (3, 2, -2, 1), (4, 3, -3, 0), (7, 2, -4, 1), (9, 2, -5, 0)]
4b whole-arm rows seen on Mordell-class n<4e5, f<60: (same five)
5 2521 V,M prime: True False (149, 445) R 631 lifts []
5 68209 V,M prime: True True (4013, 12037) R 17053 lifts []
5 96769 V,M prime: True True (5693, 17077) R 24193 {13,1861} lifts []
6 sources at 2521: [843, 3267, 8067, 158763, 175563, 1241687, 1590123, 12977163] any prime: False
7 stress ok; 2521 M = {5: 1, 89: 1}
8 prime sources at prime–prime inputs ok
9 no direct completion at t=843 (Rav) ok
```

Source census across the three inputs (appended snippet, 0.6 s): 2521: 8 sources, 0 prime; 68209: 152 sources, primes include 19211, 22651, 44699, 54799, 74363, 145543; 96769: 166 sources, primes include 2711, 6271, 47543, 65543, 84191, 278891.

```python
"""Independent Opus replay for SEVENTEEN R1b (cb33228ec..666175574). Own engines; bounded loops."""
from math import gcd, isqrt
import time
t0 = time.time()

def factor(n):
    f = {}; d = 2
    while d * d <= n:
        while n % d == 0: f[d] = f.get(d, 0) + 1; n //= d
        d += 1 if d == 2 else 2
    if n > 1: f[n] = f.get(n, 0) + 1
    return f
def isprime(n): return n > 1 and factor(n) == {n: 1}
def divisors_f(fa):
    ds = [1]
    for q, e in fa.items(): ds = [d * q**k for d in ds for k in range(e + 1)]
    return ds
def divisors(n): return divisors_f(factor(n))
def issq(n): return n >= 0 and isqrt(n)**2 == n

# (1) Type II solutions by the x-loop: 4/p = 1/x + 1/(pY) + 1/(pZ), p∤x, Y<=Z.
#     1/Y+1/Z = m/x, m=4x-p  <=>  (mY-x)(mZ-x)=x^2.  Map to primitive (e,f,b,d) as in GEOM_LATTICE Thm 1.
def typeII(p):
    out = set()
    for x in range(p // 4 + 1, 3 * p // 4 + 1):
        m = 4 * x - p
        if x % p == 0 or m <= 0: continue
        fx = factor(x); fx2 = {q: 2 * e for q, e in fx.items()}
        X2 = x * x
        for a in divisors_f(fx2):
            if a * a > X2: continue
            if (a + x) % m or (X2 // a + x) % m: continue
            Y, Z = (a + x) // m, (X2 // a + x) // m
            g = gcd(Y, Z); b, d = Y // g, Z // g
            assert x % (b * d) == 0
            e = x // (b * d); assert g % e == 0; f = g // e
            assert 4 * e * f * b * d == p * f + b + d and gcd(b, d) == 1
            out.add((min(b, d), max(b, d), e, f))
    return out

def payments(p):
    """all (F,K,D,e') with D | pF+K, D = 4e'FK-1 (primitive rows x scalings s, s^2|e)."""
    res = set()
    for b, w, e, f in typeII(p):
        for k, d in ((b, w), (w, b)):
            for s in range(1, isqrt(e) + 1):
                if e % (s * s) == 0:
                    F, K, E = s * f, s * k, e // (s * s)
                    D = 4 * E * F * K - 1
                    assert (p * F + K) % D == 0
                    res.add((F, K, D))
    return res

p = 96769
rows = typeII(p)
print("1 Type II primitive unordered rows at 96769:", len(rows), f"{time.time()-t0:.1f}s")

# (2) norm-compatible directions
def isnorm(n):
    return all(e % 2 == 0 for q, e in factor(n).items() if q % 4 == 3)
V, M = (p + 12) // 17, (3 * p + 2) // 17
assert isprime(p) and isprime(V) and isprime(M)
dirs = []
for b, w, e, f in rows:
    for k in {b, w}:
        L, T = 3 * k - 2 * f, k - 12 * f
        if L * T > 0 and isnorm(abs(L)) and isnorm(abs(T)):
            dirs.append((f, k, 4 * e * f * k - 1, L, T))
print("2 directions:", sorted((f, k, D) for f, k, D, L, T in dirs))

# (3) full representation search for the least s<=281 (all reps, all pairs, all paid D of that direction)
def reps(N):
    out = []
    for x in range(isqrt(N) + 1):
        y2 = N - x * x
        y = isqrt(y2)
        if y * y == y2:
            for sx in ((1, -1) if x else (1,)):
                for sy in ((1, -1) if y else (1,)):
                    out.append((sx * x, sy * y))
    return out
best = {}
for f, k, D, L, T in dirs:
    g = gcd(L, T); a, c = V * abs(L) // g, M * abs(T) // g
    for s in range(1, 282):
        if not isnorm(s): continue
        RA, RB = reps(s * a), reps(s * c)
        hit = None
        for (x1, y1) in RA:
            for (x2, y2) in RB:
                if (x1 - x2) % D == 0 and (y1 - y2) % D == 0:
                    hit = (x1, y1, x2, y2); break
            if hit: break
        if hit:
            best[(f, k, D)] = (s, hit); break
    if time.time() - t0 > 80: raise SystemExit("time")
print("3 least s per direction (<=281):", best, f"{time.time()-t0:.1f}s")

# (4) whole-arm table: (a) the f<=11 algebra, (b) brute over Mordell-class integers n (prime not needed)
tab = sorted((f, 3*f - 3*v*v - u*u, u, v) for f in range(1, 40) for v in range(isqrt(f) + 1)
             for u in range(-isqrt(3*f), isqrt(3*f) + 1)
             if 3*f - 3*v*v - u*u > 0 and (3*f - 3*v*v - u*u) + 2*u - 1 == -f)
print("4a j=-1 rows f<40:", tab)
seen = set()
mord = {1, 121, 169, 289, 361, 529}
for n in range(1, 400000):
    if n % 840 not in mord: continue
    for f in range(1, 60):
        for v in range(isqrt(f - 1) + 1):
            A2 = (n + 3) * f - 3 * v * v
            if not issq(A2): continue
            A = isqrt(A2)
            for u in range(-isqrt(3*f - 3*v*v), isqrt(3*f - 3*v*v) + 1):
                k = 3 * f - 3 * v * v - u * u
                if k <= 0: continue
                D = A - u
                if D > 0 and (D + 1) % (4 * f * k) == 0:
                    assert (n * f + k) % D == 0
                    seen.add((f, k, u, v))
print("4b whole-arm rows seen on Mordell-class n<4e5, f<60:", sorted(seen), f"{time.time()-t0:.1f}s")
assert seen <= set(tab)

# (5) §8 relaxed payment: any paid D, lift search by v-loop (not A-loop)
for q in (2521, 68209, 96769):
    R = (q + 3) // 4
    assert isprime(q) and q % 17 == 5 and q % 840 in mord
    assert all(r % 3 == 1 for r in factor(R))
    Vq, Mq = (q + 12) // 17, (3 * q + 2) // 17
    lifts = []
    for F, K, D in payments(q):
        if K >= 3 * F: continue
        for v in range(isqrt(F - 1) + 1):
            A2 = (q + 3) * F - 3 * v * v
            if issq(A2) and issq(A2 - (q * F + K)): lifts.append((F, K, D, v))
    print("5", q, "V,M prime:", isprime(Vq), isprime(Mq), (Vq, Mq), "R", R, factor(R), "lifts", lifts)

# (6) prime-source pivot at 2521: own divisor engine
q = 2521; src = set()
for F, K, D in payments(q):
    N = q * F + K
    for a in divisors(N):
        b2 = N // a
        if a > b2 or (a + b2) % 2: continue
        A = (a + b2) // 2
        for v in range(isqrt(F - 1) + 1):
            num, den = A * A - q * F, F - v * v
            if num > 0 and num % den == 0 and (num // den) % 4 == 3:
                src.add(num // den)
print("6 sources at 2521:", sorted(src), "any prime:", any(isprime(t) for t in src))
# cross-gap and m=2 examples
assert (2521 + 843) == 4 * 29**2 and 58**2 == 2521 + 843 and 843 - 29**2 == 2 and 2523 == 29 * 87 and 88 % 8 == 0
assert 109**2 + 599 == 4 * (2521 + 599) and 109**2 - 41**2 == 4 * 2550 and 2550 == 2521 + 29 and 2550 % 1275 == 0
assert 1276 % 116 == 0 and isprime(599) and 4 * 29 == 116
# (7) stress prime: other cheap payment via 43 | p+1  (II.b with e=(43+1)/4, b=1)
P = 376609792609
assert (P + 1) % 43 == 0 and (P + 4 * 11) % 43 == 0 and (43 + 1) % (4 * 11) == 0
assert P == 448 * 28994**2 - 80 * 28994 + 1
print("7 stress ok; 2521 M =", factor((3*2521+2)//17), f"{time.time()-t0:.1f}s")
# (8) prime sources DO exist at the two prime–prime inputs (m=1)
for q, t, A, v, F, K, D in ((96769, 2711, 443, 1, 2, 7, 391), (68209, 19211, 493, 1, 3, 6, 143)):
    u2 = t * (F - v * v) - K; u = isqrt(u2)
    assert isprime(t) and t % 4 == 3 and t <= 2 * q and u * u == u2
    assert A * A + t * v * v == (q + t) * F and (A - u) * (A + u) == q * F + K
    assert (q * F + K) % D == 0 and (D + 1) % (4 * F * K) == 0
    e, d = (D + 1) // (4 * F * K), (q * F + K) // D
    assert 4 * e * F * K * d == q * F + K + d
print("8 prime sources at prime–prime inputs ok", f"{time.time()-t0:.1f}s")
# (9) Rav criterion for the 843 cross-gap example
ds = divisors(2521 * 841)
assert not any((a + b) % 843 == 0 for a in ds for b in ds)
print("9 no direct completion at t=843 (Rav) ok")

# --- source census snippet (run after the definitions above) ---
# for q in (2521, 68209, 96769):
#     src = {}
#     for F, K, D in payments(q):
#         N = q*F + K
#         for a in divisors(N):
#             b2 = N//a
#             if a > b2 or (a+b2) % 2: continue
#             A = (a+b2)//2
#             for v in range(isqrt(F-1)+1):
#                 num, den = A*A - q*F, F - v*v
#                 if num > 0 and num % den == 0 and (num//den) % 4 == 3:
#                     src.setdefault(num//den, (A, v, F, K, D))
#     print(q, len(src), sorted(t for t in src if isprime(t))[:6])
```
