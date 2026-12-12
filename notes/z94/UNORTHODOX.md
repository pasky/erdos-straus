# z94 UNORTHODOX — independent direct attack on ES at a prescribed prime (Opus lane)

```
Result: round-1 checkpoint (partial). Exact k-form of ES at primes (verified p ≤ 600); two short structural
        lemmas; four candidate unorthodox mechanisms screened, none yet survives its core forcing step.
Label: PROVED (elementary lemmas §1–§2) | Assessment (§3)
Scope: ordinary ES at a fixed prime p ≡ 1 (4). Nothing here proves ES for any infinite family or eventually.
Review: none
Triage: NULL (so far)
STATUS delta: none
```

## 1. Exact k-form (PROVED, elementary; numerically re-checked)
For a prime p ≡ 1 (4) and k ≡ 3 (4) put N_II(k) = (p+k)/4 and N_I(k) = (kp+1)/4. Say Q(N,k) if there are
coprime a,b ≥ 1 with ab | N and k | a+b. Then
* Type II solution of 4/p exists ⟺ ∃k: Q(N_II(k),k);  Type I solution exists ⟺ ∃k: Q(N_I(k),k).
Proof: Type II, x ∤ p: (4x−p)/x = 1/y₁+1/z₁ with gcd(4x−p,x)=1, and m/x = 1/y₁+1/z₁ ⟺ ∃ coprime a,b, ab|x,
m | a+b (g = gcd(y₁,z₁), y₁=ga, z₁=gb). Type I: p∤yz forces p | 4x₁−1, x₁=(kp+1)/4, then the same lemma
for k/x₁. ∎  Check: `scripts/z94_unorthodox_kform.py 600` (brute-force ES types vs k-form, 0 mismatches).
So ES(p) ⟺ "−1 lies in the unitary ratio set {a/b} of N mod k" for one of the two integers attached to k.

**Lemma 1.1 (complementary pairs).** If ab = N (C = 1): in Type I, k | 4a²+1, impossible for k ≡ 3 (4) (a
prime ≡ 3 (4) divides k); in Type II it is k | 4a²+p, i.e. the C = 1 line 4p+1 = (4a−1)(4b−1). So every Type I
certificate needs a third unitary block c = N/(ab) > 1.

**Lemma 1.2 (square x is sterile).** If N_II(k) = s² then (unitary a = α², b = β²) k | α²+β² with
gcd(αβ,k)=1 is impossible since k ≡ 3 (4) has a prime factor ≡ 3 (4). (Elementary; recorded only because
route U-A below was tempted by it.)

## 2. Geometry: why no Pell/unit-orbit mechanism exists (Assessment + elementary facts)
S_p: 4xyz = p·w(xy+yz+zx) is the Cayley 4-nodal cubic (nodes at the 4 coordinate points), with 9 lines, all
over ℚ (e.g. {x=y=0}, {w=x=0}, {x+y=0, 4z=pw}). Every conic lies in a plane through a line; for all three line
types the residual conic is split (difference of squares, e.g. through {x+y=0,4z=pw}:
(2λZ−p)² − Y² = (4λ+1)p²). The affine part S_p∖{w=0} is log Calabi–Yau with a triangle of ℚ-lines as boundary,
so no curve on it meets the boundary in a conjugate pair of real points: no Pell orbit, no infinite group of
integral automorphisms. This is the geometric reason every route lands in a divisor event (B2). (Known in
substance: FRONTIER "M3 homogeneity" row, `GAUSSIAN_PELL_MENU.md`.)

## 3. Candidate mechanisms screened in round 1 (core forcing step and where it breaks)
| route | forcing step | breaks at |
|---|---|---|
| U-A CRT highly-composite x in the consecutive window x=(p+k)/4 | x ≡ 0 mod primorial P ≤ window | k ≍ P ≫ 3^{ω} unitary ratios (M1b/B3) |
| U-B Pell/unit orbits on curves of S_p, archimedean pigeonhole | orbit visits bounded positive arc | §2: no conjugate boundary pairs |
| U-C Thue lattice for (★) | lattice + size ⇒ exact equation | (★) is a split norm XY=4Cp+1; lattices do not find divisors |
| U-D signed all-level identity Σ_t(D_t⁻−D_t⁺)(tp+1) | exact identity, positivity | = (J)101/METAPLECTIC K; t∤4 terms dominate |
| U-E Zolotarev sign of an arithmetic permutation | sign −1 ⇒ even cycle ⇒ certificate | already `BRAINSTORM/bsB_zolotarev_transpose.md` |
| U-F conditional on a standard conjecture (Cramér, H, GRH, abc) | prime/prime-value input | bottleneck is divisibility of one integer, not primality; H gives no uniform bound in p |

## 4. Next (round 2)
Pending steering. Plan if none: leave pure reformulations; try a mechanism that uses p's primality through the
**field structure of ℤ/p beyond the Legendre symbol** (polynomial method on the modular hyperbola
αᾱ ≡ 1 with level r(α) = (αᾱ−1)/p, (★) ⟺ r | α+1, 4 | r for α,ᾱ < p) and test any sharp claim at the 14
(★)-zeros and numerator 8 at 131, 241 first.
