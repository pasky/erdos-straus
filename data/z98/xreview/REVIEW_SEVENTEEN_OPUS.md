# Opus hostile review — SEVENTEEN (R1a), assigned commit cb33228ec

Reviewer: Claude Opus (cross-lab; author Astra). Files: `notes/z98/SEVENTEEN.md`, `scripts/z98_seventeen.py` read with
`git show cb33228ec:…`. Dependencies read at the same hash: `notes/z93/CRITICAL.md` §§8–13 (esp. §9 and §10's example),
`notes/z88/EXTRACT.md` §14 (U=3 test), `notes/z84/GEOM_LATTICE.md` §2 Thm 1 (II), FRONTIER lines on 5 at 17
(z79/z80 depth figures) and on Vaughan (FRONTIER l.74). STOP was absent throughout.

## Verdict

| item | verdict |
|---|---|
| §1 two Gaussian tests, decoder, "both miss ⇔ V, M primitive two-square norms" | **Correct.** Restates `CRITICAL.md` §9 (credited) and `EXTRACT.md` §14; nothing new to promote. |
| §2 no polynomial simultaneous representation; unit-orbit at 2521 | **Correct** (elementary; replayed). |
| §3 orbit theorem (power-sized II₁ payment for a proportion → 1 of primitive orbit points) | **Correct as a proof sketch rel. standard inputs.** No mathematical error found. Label must name its inputs (R1). |
| §4 scope / screens / examples | **Correct and adequately scoped.** Examples replayed. |
| Triage NULL, STATUS delta none | **Agree.** WAVES line only; no STATUS/FRONTIER promotion warranted. |

No ES claim, no CLAIMED item; nothing to ALERT.

## 1. §1 — the two tests and the decoder

* Arithmetic: p≡5 (17) gives 17 | p+12 and 17 | 3p+2, M=3V−2, p=17V−12. Hard primes lie in the six Mordell classes mod 840, all ≡1 mod 24, so V≡5 mod 8 and M≡5 mod 8 (both odd), 3∤V (V≡2 mod 3), 3∤M (M≡1 mod 3).
* Test 1: a prime r≡3 (4) of V is 7 or 11 mod 12; r or 17r is ≡11 mod 12 and divides p+12. With (e,f,b)=(3,(D+1)/12,1): pf+1≡−12f+1=−D≡0 mod D. ✓.
* Test 2: r∈{7,11,19,23} mod 24 → 17r or r lands in {23,19,19,23}; a 19-class divisor is replaced by its complement in 3p+2 (≡5·19≡23 mod 24, hence ≥23, so e≥1). (e,f,b)=((D+1)/24,3,2). ✓.
* Decoder: 4efbd=d(D+1)=pf+b+d; triple (ebd, pebf, pedf) is `GEOM_LATTICE` Thm 1 (II) and its (II.b⇒II.a) direction works for any integer n. ✓.
* Equivalence: any D≡−1 mod 12 (resp. 24) has a prime factor ≡3 (4), necessarily in V (resp. M) since 17≡1 (4); so "both tests miss (all divisors)" ⇔ V, M have only primes ≡1 (4) ⇔ (oddness) primitive representations. ✓. This is exactly `CRITICAL.md` §9's "simultaneous primitive Gaussian norms V, M=3V−2"; SEVENTEEN credits it. The z79/z80 depth figures (P 16, Q odd 39) match FRONTIER/STATUS.
* **Replay A** (independent, divisor enumeration, not the note's script): all 73 530 integers n<3·10⁷, n≡1 (24), n≡5 (17) (primes and composites): "no D≡11 (12) | n+12 and no D≡23 (24) | 3n+2" ⇔ "V, M have only primes ≡1 (4)"; 0 mismatches; every first available D gives an exact Fraction triple.

## 2. §2 — polynomial obstruction and the unit orbit

* Leading-coefficient argument: degree 2d coefficient gives Y²+B²=3(X²+A²) over ℚ, non-trivial; 3-adic descent kills it. ✓. Scope sentence ("only simultaneous polynomial representations") is accurate.
* Orbit: multiplying y+x√3 by u≡1 mod 840ab, N(u)=1, preserves (1) with a,b fixed; x′≡x mod a, y′≡y mod b keep primitivity; V′≡V mod 840 gives n≡2521≡1 mod 840 and ≡5 mod 17; coordinates strictly increase. **Replay B:** (2+√3)^k≡1 mod 64 680 first at k=840; three iterates checked exactly (last n has 2 886 digits). ✓.
* 2522=2·13·97, 10085=5·2017 with 13, 97, 2017 prime ✓.

## 3. §3 — the orbit theorem

**Algebra and local conditions.** O=ℤ[i]+ℤ[i]j is an order of (−1,3)_ℚ, ramified exactly at {2,3} (Hilbert symbols −1 at 2, 3; +1 at ∞), division (|β|²=3|γ|² has no rational solution), indefinite. nrd(β+γj)=|β|²−3|γ|² ✓; nrd(1+j)=−2 so V=|γ|², M=|β|²=3V−2 ✓. **Replay C:** with γ_t=(3+2i)/(4+i), β_t=i(2+i)/(4+i): |γ_t|²=13/17, |β_t|²=5/17, n=1; g_t=Z(1+j)⁻¹ has coordinates (3γ−β)/2, (β−γ)/2 with denominators exactly {17}, so g_t∈O_ℓ for every ℓ≠17 (including ramified 2, 3 and all of 5, 7), nrd g_t=1, and g_t(1+j) recovers (β_t,γ_t) ✓ (β_t−γ_t=−4/(4+i), as claimed). Local primitivity at primes of J (including possible 5, 13 | J) and at 17 (γ≡β≡1 mod 17^L) ✓. Minor: g≡1 mod 17^L actually gives n≡5 mod 17^{L+1} (harmless).

**Strong approximation / finite quotients.** SL₁(B) is simply connected and non-compact at ∞, so Γ=O¹ is dense in ∏O_ℓ¹; the J,L class is a coset g₀Γ(N), and for ℓ∤N (ℓ≥11, O_ℓ≅M₂(ℤ_ℓ)) reduction is onto SL₂(F_ℓ), jointly over coprime moduli (CRT). Right multiplication by 1+j (unit at odd ℓ) bijects onto norm −2 elements. **Replay D:** for ℓ∈{7,11,13,19,23,29,31,43}, #{(β,γ) mod ℓ: |β|²−3|γ|²=−2}=ℓ³−ℓ; bad (γ=0 or β=0) ≤2(ℓ+1); for r≡3 (4) and v, 3v−2 ≢0 the fibre has exactly (r+1)² points ✓.

**Counting uniformity.** The smoothing argument is standard (Duke–Rudnick–Sarnak / Eskin–McMullen style) and correctly set up: Γ(Nℓ) normal in Γ so the injectivity radius at the translate equals that at e (uniform in ℓ); mass-one bumps have L² norm ≍ε^{−3/2} with *unnormalized* Haar, independent of level; the Frobenius ball is bi-K-invariant so only spherical vectors contribute; ‖g‖²=2cosh t gives t=2log R+O(1), ball volume ≍R². Error ≪ εR²/[Γ:Γ(Nℓ)] + ε^{−3}R^{2−2c}(log R) ⇒ O(R^{2−η}) uniformly in the level, as claimed. Requires a level-uniform spectral gap for all principal congruence subgroups of the cocompact lattice; for this arithmetic quaternion lattice that is known (Jacquet–Langlands transfer + Selberg 3/16 / Gelbart–Jacquet; equivalently property (τ) for SL₁(B)) and passes to O¹ by containment, as the note says. The only G-trivial vectors in L²(Γ′\G) are constants (connected quotient), so no extra 1-dimensional automorphic characters of B¹(𝔸) interfere. ✓ — but these inputs need precise citations (R1).

**Primitivity sieve.** Bad density 2(ℓ±1)/(ℓ³−ℓ)=O(ℓ^{−2}) ✓; ℓ≤T at fixed level gives a product bounded below (each factor <1 for ℓ≥11) ✓; T<ℓ≤R^κ: O(ℓ) bad classes × R^{2−η}, total R^{2+2κ−η}=o(R²) for 2κ<η ✓; ℓ>R^κ: ℓ²|V or ℓ²|M with V, M ≍ ‖Z‖² ≪R² (positive: γ=0 or 3V=2 impossible), and r₂(V)r₂(M)≪R^ε quadruples per value, total ≪R^{2−κ+ε} ✓.

**Moments.** Disjointness for fixed r (h²≢h′² since h,h′<√r) ✓; CRT independence at r≠r′ ✓; nonvanishing of (12−4h²)/17, (2−12h²)/17 mod r from the size margins ✓; w_r=(r+1)/(r(r−1))>1/r ✓. Error bookkeeping: R^{2.25κ} pairs × R^{4κ} classes (first moment) and R^{4.5κ}×R^{8κ}=R^{12.5κ}≤R^{13κ} (second), so O(R^{13κ−η})=o(1) under 14κ<η ✓. Chebyshev with Var≤μ+o(1)+o(μ) ✓. μ≫log R: BV applies (distinct moduli 4h≤4Y^{1/4}, error O(Y/log²Y) per dyad, o(1) after weighting over O(log R) dyads); each dyad contributes ≥ about 1/128 ✓. Size bookkeeping h≥R^{κ/8}, r≥R^κ, f≥R^{3κ/4}/4, n≪R² ⇒ δ=κ/20 ✓; infinitely many distinct n since each n has finitely many orbit representatives ✓. Decoder (e,f,b)=(1,(r+1)/(4h),h): nf+h≡h(1−4hf)=−hr≡0 mod r ✓.

**Context (not an error; optional mention).** The bare qualitative consequence "orbit-almost-all points have *some* ES solution" already follows from Vaughan's exceptional-set bound (FRONTIER l.74) plus Cauchy–Schwarz against Σ(r₂(V)r₂(M))²≪X log^C X. The content of §3 is therefore the explicit power-sized II₁ band and the equidistribution of the orbit-weighted n modulo primes r≤R^{2κ} — i.e. that the two Gaussian misses impose no local obstruction on II₁. The note's own scope (no unweighted-n proportion, no fixed-p statement, no least-prime bound) is already accurate; NULL is the right triage.

**Evidence replay F/G (EVIDENCE only, not a test of the asymptotics).** For n≥10⁹, n≡1 (840), n≡5 (17), band h∈[4,12], prime r∈[200,2·10⁴), r≡−1 (4h): hit rate 124/300=0.41 on the Gaussian-miss subset vs 372/1000=0.37 on the whole progression; Poisson prediction from μ≈0.49 is ≈0.39. No visible anticorrelation, consistent with §3.

## 4. Script and examples

`scripts/z98_seventeen.py` (bounded, 0.2 s) reproduces (h,r,f)=(4,47,3), (9,251,7), (3,4127,344) at 2521, 6180049, 45361 with exact Fraction checks. It certifies the Gaussian-miss condition only via existence of primitive representations (sound by §1). **Replay E** independently factors V, M (all primes ≡1 mod 4), primality of p and r, r+1=4hf, r | p+4h², exact triple; and 45361+12=213²+2², 45361+4=211·215 ✓. 6180049 is `CRITICAL.md` §10's example ✓.

## 5. Required / optional changes

* **R1 (required for the PROVED label).** Replace "PROVED (rel. §3 inputs; unreviewed)" by an explicit dependency list: strong approximation for SL₁(B); a level-uniform spectral gap for congruence subgroups of O¹ (cite JL + Selberg/Gelbart–Jacquet or property (τ), with the constant used); a smoothed lattice-point count (cite DRS/EM or Gorodnik–Nevo for the scheme); Bombieri–Vinogradov. State that §3 is a proof sketch at that level. Update `Review:` to point to this file.
* O1. Note n≡5 mod 17^{L+1} (stronger than stated).
* O2. Optionally add the Vaughan remark above so readers do not read §3 as the first "almost all" ES statement on this set.
* O3. Script could assert the two test misses directly (divisor scan) rather than via primitive representations; cosmetic.

## 6. Not checked

Precise numerical value of the gap and of η, κ, δ; full write-up of the smoothing lemma beyond the sketch's structure; no sampling of actual Γ-orbit points (only finite-quotient counts and integer analogues); no Lean; no external literature search beyond repository priority (CRITICAL §9, EXTRACT §14, GEOM_LATTICE §2, Vaughan in FRONTIER).

## 7. Replay (all <5 s; `ulimit -v 2000000; timeout 89 uv run --offline --no-project python -B rep17.py`)

Output: `A … n tested 73530 mismatches 0` / `B unit exponent k = 840 mod 64680; 3 iterates ok` / `C … denominators {17}` / `D … ok` / `E examples ok` / `F 124/300` / `G 372/1000`.

```python
"""Independent Opus replay for SEVENTEEN (cb33228ec). Bounded loops."""
from fractions import Fraction as Fr
from math import gcd, isqrt
import sys, time
t0 = time.time()

def factor(n):
    f = {}; d = 2
    while d * d <= n:
        while n % d == 0: f[d] = f.get(d, 0) + 1; n //= d
        d += 1 if d == 2 else 2
    if n > 1: f[n] = f.get(n, 0) + 1
    return f

def isprime(n): return n > 1 and factor(n) == {n: 1}

def divisors(n):
    ds = [1]
    for q, e in factor(n).items():
        ds = [d * q**k for d in ds for k in range(e + 1)]
    return ds

def triple_ok(n, e, f, b, D):
    num = n * f + b
    assert num % D == 0
    d = num // D
    T = (e*b*d, n*e*b*f, n*e*d*f)
    return sum(Fr(1, x) for x in T) == Fr(4, n), T

# (A) Sec.1 equivalence on all n<=N with n=1 mod 24, n=5 mod 17 (integers, not only primes)
N = 3 * 10**7
cnt = mism = 0
for n in range(1, N):
    if n % 24 != 1 or n % 17 != 5: continue
    V = (n + 12) // 17; M = 3*V - 2
    assert 17*M == 3*n + 2
    t1 = [D for D in divisors(n + 12) if D % 12 == 11]
    t2 = [D for D in divisors(3*n + 2) if D % 24 == 23]
    for D in t1[:1]:
        ok, _ = triple_ok(n, 3, (D+1)//12, 1, D); assert ok
    for D in t2[:1]:
        ok, _ = triple_ok(n, (D+1)//24, 3, 2, D); assert ok
    both_miss = not t1 and not t2
    gauss = all(q % 4 == 1 for q in factor(V)) and all(q % 4 == 1 for q in factor(M))
    cnt += 1; mism += (both_miss != gauss)
print("A sec1 equivalence: n tested", cnt, "mismatches", mism, f"{time.time()-t0:.1f}s")

# (B) Sec.2 orbit at 2521: unit (2+sqrt3)^k = 1 mod 840ab, iterates
x, a, y, b = 10, 7, 18, 11
assert x*x + a*a == 149 and y*y + b*b == 445 and 17*149 - 12 == 2521
mod = 840 * a * b
s, t, k = 2, 1, 1
while (s % mod, t % mod) != (1, 0):
    s, t = (2*s + 3*t) % mod, (s + 2*t) % mod; k += 1
S, T = 1, 0
for _ in range(k): S, T = 2*S + 3*T, S + 2*T
yy, xx = y, x
prev = 2521
for it in range(1, 4):
    yy, xx = yy*S + 3*xx*T, yy*T + xx*S
    V = xx*xx + a*a; M = yy*yy + b*b
    n = 17*V - 12
    assert M == 3*V - 2 and gcd(xx, a) == 1 and gcd(yy, b) == 1
    assert n % 840 == 1 and n % 17 == 5 and n > prev
    prev = n
print("B unit exponent k =", k, "mod", mod, "; 3 iterates ok, n digits", len(str(n)))

# (C) Sec.3 target g at primes of J: Gaussian rationals as (re, im) Fractions
def gm(u, v): return (u[0]*v[0] - u[1]*v[1], u[0]*v[1] + u[1]*v[0])
def gdiv(u, v):
    nv = v[0]**2 + v[1]**2
    return gm(u, (Fr(v[0], nv), Fr(-v[1], nv)))
def nrm(u): return u[0]**2 + u[1]**2
w = (4, 1)
gam = gdiv((3, 2), w); bet = gdiv(gm((0, 1), (2, 1)), w)
assert nrm(gam) == Fr(13, 17) and nrm(bet) == Fr(5, 17)
assert nrm(bet) - 3*nrm(gam) == -2 and 17*nrm(gam) - 12 == 1
# Z(j-1) = (3gam - bet) + (bet - gam) j ; g = Z(j-1)/2
c0 = tuple((3*g_ - b_) / 2 for g_, b_ in zip(gam, bet))
c1 = tuple((b_ - g_) / 2 for g_, b_ in zip(gam, bet))
dens = {q.denominator for q in c0 + c1}
assert all(dd % 2 and dd % 3 and dd % 5 and dd % 7 for dd in dens)
assert nrm(c0) - 3*nrm(c1) == 1
# recompute Z = g(1+j): (c0 + c1 j)(1 + j) = c0 + 3 c1 + (c0 + c1) j
assert tuple(u + 3*v for u, v in zip(c0, c1)) == bet and tuple(u + v for u, v in zip(c0, c1)) == gam
print("C target g integral away from 17, nrd 1; denominators", dens)

# (D) local counts in O/l: Z=(x0,x1,x2,x3), nrd = x0^2+x1^2-3x2^2-3x3^2
def sq_counts(l):
    c = [0]*l
    for u in range(l):
        for v in range(l): c[(u*u + v*v) % l] += 1
    return c
for l in (7, 11, 13, 19, 23, 29, 31, 43):
    c = sq_counts(l)
    # pairs (beta,gamma) with |beta|^2 - 3|gamma|^2 = -2
    tot = sum(c[(3*v - 2) % l] * c[v] for v in range(l))
    assert tot == l**3 - l, (l, tot)
    bad = c[(-2) % l] + c[(2 * pow(3, -1, l)) % l]   # gamma=0 or beta=0
    assert bad <= 2*(l + 1)
    if l % 4 == 3:
        for v in range(1, l):
            if (3*v - 2) % l: assert c[v] * c[(3*v - 2) % l] == (l + 1)**2
print("D local counts: |SL2|=l^3-l, bad<=2(l+1), (r+1)^2 fibre ok")

# (E) payment decoder for the three examples, and h=1 projection at 45361
for p, h, r, f in ((2521, 4, 47, 3), (6180049, 9, 251, 7), (45361, 3, 4127, 344)):
    assert isprime(p) and isprime(r) and (p + 4*h*h) % r == 0 and r + 1 == 4*h*f
    ok, T = triple_ok(p, 1, f, h, r); assert ok
    V = (p + 12)//17; M = 3*V - 2
    assert all(q % 4 == 1 for q in factor(V)) and all(q % 4 == 1 for q in factor(M))
assert 45361 + 12 == 213**2 + 2**2 and 45361 + 4 == 211 * 215
assert 2522 == 2*13*97 and 4*2521 + 1 == 5*2017 and all(map(isprime, (13, 97, 2017)))
print("E examples ok", f"{time.time()-t0:.1f}s")

# (F) EVIDENCE only: banded II_1 hit rate on n=1 mod 840, 5 mod 17, V,M Gaussian, n in [1e9, 1e9+W]
lo = 10**9; hits = tot = 0
hl, hh, rl, rh = 4, 12, 200, 20000
pr = [q for q in range(rl, rh) if isprime(q)]
n = lo + ((1 - lo) % 840)
while n % 17 != 5: n += 840
while tot < 300 and time.time() - t0 < 70:
    V = (n + 12)//17; M = 3*V - 2
    if all(q % 4 == 1 for q in factor(V)) and all(q % 4 == 1 for q in factor(M)):
        tot += 1
        if any((n + 4*h*h) % q == 0 for h in range(hl, hh+1) for q in pr if q % (4*h) == 4*h - 1):
            hits += 1
    n += 840*17
print("F evidence: band h in [%d,%d], prime r in [%d,%d): %d/%d hit" % (hl, hh, rl, rh, hits, tot), f"{time.time()-t0:.1f}s")
# (G) control: same band on all n in the progression (no Gaussian condition)
n = lo + ((1 - lo) % 840)
while n % 17 != 5: n += 840
ch = ct = 0
while ct < 1000:
    ct += 1
    if any((n + 4*h*h) % q == 0 for h in range(hl, hh+1) for q in pr if q % (4*h) == 4*h - 1): ch += 1
    n += 840*17
print("G control all n in progression: %d/%d hit" % (ch, ct), f"{time.time()-t0:.1f}s")
```
