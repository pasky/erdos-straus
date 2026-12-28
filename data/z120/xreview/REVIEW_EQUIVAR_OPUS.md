> Independent Opus 5.5 review of the z120 pin `4e3cc6b04` (2026-12-28 UTC). Line numbers and verdicts refer to that pin.

# Review of z120 `notes/z120/EQUIVAR.md`: imaginary-twist descent (§§9–13), odd-twist readings (§§1–8)

**Reviewer:** independent cross-lab reviewer (Opus) of Astra-authored work. I only inspected files; I made no edits, commits or messages.
**Pin:** `4e3cc6b047020fe0d9c099e9e07c006f458b6d96`, file `notes/z120/EQUIVAR.md` (495 lines) and `scripts/z120_equivar.py`.
**Interfaces read:** `REGULATOR.md` §§2–5, 10–14 at the pin. Its §§10–14 text is unchanged since `08b16ed24`. I also read the cached `paper7.tex` lines 140–200 and 425–460 (the number-field BSD statement and its normalizations) and `387.md`.
**Coverage:** all of §§9–13 line by line. §§1–6 and §8: proofs checked. §7: spot-checked only.

## Overall verdict

The note does not claim ES and does not claim positivity at every prime. I found **no fatal errors**. The second pass (§§9–13) is mathematically sound as written, relative to REGULATOR and to the VII leading-coefficient theorem, and its normalizations match the cited manuscript text. My main objection is about **framing**, and it is local, not fatal. Under the stated BSD inputs, every success of test (10) implies μ<(1+c)A and rational rank 2. That is exactly what makes REGULATOR's test (28) succeed eventually. So §§9–13 add no new lever on the B2 supply step. The "lower tail" in the discriminant D is degenerate: on marked fields the normalized value is the constant μ/A. The "4/3" gain is a gain in the normalizer, not in the μ threshold. The triage and the §0, §9 and §13 wording should say this plainly.

| Item | Verdict |
|---|---|
| §3 odd-orbit identification theorem and its sharpness | **ACCEPT** |
| §4 calibrated deletion decoder (all-odd, one-orbit, sampled) | **ACCEPT** (a cosmetic heading fix) |
| §4 common instrument | **ACCEPT-WITH-FIXES** (cosmetic: the title oversells; scope is otherwise honest) |
| §5 GRH count of test levels | **ACCEPT** (exponent bookkeeping checked; explicit formula used as an interface) |
| §6 trade theorem; certified complete-window control | **ACCEPT**; replay reproduced |
| §7 simultaneous complete windows | **UNCHECKED in analytic detail** (spot-checks pass) |
| §9 ramification floor (6), determinant split (7) | **ACCEPT** |
| §10 supply at the floor, full lattice (9) | **ACCEPT** |
| §11 third-derivative test (10) (CONDITIONAL on VII) | **ACCEPT** as a conditional implication; normalization checked |
| §12 sparsity law, gluing price, count (11), (12)–(13), 4/3 variant | **ACCEPT-WITH-FIXES** (framing and triage) |
| §13 certified illustration | **ACCEPT**; replay reproduced |

## Replays and independent controls

1. **Author script.** I ran `(ulimit -v 1800000; timeout 600 uv run --offline --no-project python -B scripts/z120_equivar.py)` and it passed. Output matches the note:
   - §6 table: packet 0 gives 0;0 and packet 1 gives 12106512; 24326032.
   - §4 calibration: the relations are exactly `(−1,−1,1,0),(1,1,−1,0)`; the traces 444 and −622 and w = 315, 723 are confirmed.
   - §13: the `imaginary mark` row; the F4 first-q list `7,3,7,19,7,11,7,3,23,3,7,23,11,3` and 3 at 3361.
   - I read the code. Primality is proved by trial division or Lucas certificates (no probable-prime steps).
   - The §13 checks I confirmed:
     - `(−D)³ ≥ m¹⁰k²` is exactly M≥3A, since M≥3A ⇔ |D| ≥ k^{2/3}m^{10/3}.
     - The cube bounds encode −a/b ∈ (1.5K², 4K²).
     - Euler's criterion covers every prime of 6Δ, and Δ factors as k=887·1129, N=6·661·d, bad=4·41·c.
     - `4D=b³C(a/b,1)` agrees with bC = 2¹⁰3²D at b = 2304.
   - One engine only, as the note says.
2. **Independent brute-force control of the §3 theorem** (my own script, scratch only). For C₂×C_m with m ∈ {5,9,15,21,25,27,45} and n up to 5, 4, 4, 3, 3, 3, 3 respectively, I enumerated all multisets of letters and grouped them by zero flags and exact orbit norms. Among about 6·10⁷ hit/miss pairs in the same group, none had per-orbit mean |log ratio| < log φ on every active orbit. **0 violations.** The cases include prime-power m (9, 25, 27), which exercise the sign-gluing step.
3. **Normalization sanity for §11's factor 8.** For 37a1 with P=(0,0), I computed lim h_x(2ⁿP)/4ⁿ ≈ 0.05110, which is the Cremona/BSD regulator. So the BSD pairing over ℚ is B=(H(P+Q)−H(P)−H(Q))/2 with H the x-height limit, matching REGULATOR §14. VII (paper7:153–191) says the pairing is "summed over K". Over F that is 2B, so R_F = det(2B) = 8·det_B in rank 3. Ω_K carries |D_K|^{−1/2} and 2dxdy at complex places, and the denominator is #A(K)_tors·#A^∨(K)_tors = T_F². All of this matches §11.

## §§9–13 in detail

**§9, floor (6).** The key point is that Z=R′−σR′ reduces to the origin at every ramified prime ℓ. The reason is that σ is inertia there and acts trivially on the residue field. This holds for *differences*, not for arbitrary anti-points, which can reduce to 2-torsion; §10 itself uses this for U. The ramified ℓ are odd and good, because D≡1 (8) and the split condition gives (D,Δ)=1. Each contributes ≥ log ℓ under the weight n_λ/[F:ℚ]=1, so the finite part is ≥ log|D|.
- At split bad primes the diagonal condition puts Z₁ = R′₁−R′₂ in E₀.
- I rechecked the complex duplication bound: the norm is ≥13/16 and ≥3·4^{−1/3} in the two cases, so ≥1/2 in the limit and ≥1/4 after perturbation. That gives H(Z) ≥ 4M − (log 4)/3. The stated M−1 bound is weaker than what is proved (M−1/4 would do); this is cosmetic.
- Torsion-freeness, ker π₋|_Λ = Γ, and (7) via the orthogonal σ-eigenspaces are correct.

**§10.**
- C(a,b)/b³ is the y-discriminant. The congruences b=2⁸3²b₀, a≡b₀≡1 (24) give D ≡ 1 (24).
- Local splitting at ℓ ≥ 5 dividing Δ: the repeated root mod ℓ is rational, and at least (ℓ−3)/2 classes survive.
- Squarefree sieve: there are at most 4 projective roots mod ℓ², because disc(4x³+b₂x²+2b₄x+b₆) = 16Δ, so the roots are simple at ℓ∤2Δ. Hence the 5/ℓ² bound, and 5·Σ_{odd j≥5} j^{−2} ≈ 0.61 < 1.
- The primitive planar lattice count O(1+area/det) is valid by the stated λ₂-bounded argument. The tail requirement K³Z^{3/2} ≪ K²Z²m^{−.2} holds since Z ≥ m¹³ and K ≤ m.
- U ∈ Λ: it has a pole at 2 and 3, and the y-partial 2⁵3√D/b² is a unit at the other bad primes. Its finite height is log b, and (8) follows.
- The full-lattice claim (9) holds: the resultant is ≪ m⁵⁶, so H(Z)/4 ≥ M−4.67 log m−O(1) ≥ .60M, using M ≥ 13 log m.

**§11.**
- Sign: w(E/F)=χ_D(−N_E)=−1 because the conductor primes split and D<0.
- Rank cases: the marked case gives (2,1) or (1,2). The rational sign +1 case forces (2,1).
- Kernel of localization is Λ, so the image is |E(F)/Λ| = I_F T_F, and g_b ≥ I_F T_F.
- S_b = |Sha[b]| ≤ #Sha, so the inequality direction is right: LHS ≥ det Λ.
- Wrong split: (3/4)(M−1)² > 1.1·A·B_D, since M≥3A.
- Right split: det Λ = hμH(v₀).
- "Less localization": the wrong split costs ≥ .27M² > 1.1A(M+O(1)), since M/A ≥ 26.

All correct relative to VII and R Theorem F.

**§12.**
- Sparsity law: the trace reduction mod 2E(ℚ), the degree-two quotient f_T and the identity 2(R′−S)=R′−σR′ are all correct. Sharpness at η=0 follows from §10.
- Gluing price μ ≥ 3A/2 − O(1): checked the coset-mod-2Γ argument, the bound H(T) ≥ 2A−O(1) (only classes 0 and 2 at k, correction ≤ ord_ℓ k), and the parity rounding giving parallel part ≤ h.
- Count (11):
  - The local congruences hold: g² | a, j | a+kb, g⁴j² | C, (D, L)=1, and q is an integer because D is squarefree.
  - In the per-prime lattice bullets, the discriminant at j-primes is 16k⁵, F₀/N² is odd at 2, and C/4 is odd at 2 for poles. The derivative of F₀/4 is the x-partial mod 2, using 4|t and 2|m.
  - The sector geometry works in the uv-coordinates with Φ = K²bC/L² = K²Dq².
  - The q-range is q ≪ K^ηX^{η/2} ≤ X^{1/4} ≤ √X/K, using K ≪ X^{1/4} from M≥3A and k ≤ K.
  - For η=.47 at X ≥ m⁶⁰ it still closes.
- (12)–(13): the per-dyad count Y₀²/K₀ = m^{1/3}k₀^{−4/3} is m^{−.008} at k₀=m^{.256}. The d₀ | (m+s₀)/k filter is correct, and so is 2‖(s₀−t) from s₀≡−m (16).
- I found no averaging leak. Everything is at a prescribed p; counts run over D and fibres only, and the note does not infer existence from a count.

## Findings and required fixes

**F1 (local, framing; the main point). §0 Result, §9 intro, §12 "one-third improvement", §13 "Remaining step".**
- *Domination by (28).* Under VII, success of (10) in either normalization, including B_D=(4/3)M, forces rational rank 2 and μ<(1+c)A. That already gives eventual success of R (28); §12 "What this does not buy" half-says this. So the imaginary-twist route is a *strictly stronger hypothesis* than R (28), not an alternative supply mechanism.
- *No lower tail in D on marked fields.* With the H(U) normalization the infimum is exactly μ/A, independent of D. The only D-dependence anywhere is the factor H(v₀)/B_D ≥ 1. "Lower tail of normalized leading values" therefore reduces to (i) R's fibre-level μ problem and (ii) a rank-one-twist existence question. It is not a distributional problem over D.
- *What the 4/3 gain is.* It raises the normalizer B_D, not the μ threshold. Off the exceptional set, the M−1 test is *vacuous*: LHS ≥ H(v₀)/(M−1) > (4/3)M/(M−1) > 1.1. The 4/3 version can pass only when H(v₀) < 1.467M. Fields with such pure anti-points are again in the √X-sparse set counted by (11), so the set of possible successes is not enlarged; (13) already says the success bound persists.

*Required fix:* state these three facts in §0 and §13. Change the §§9–13 triage from "TARGET variant" to METHOD-CX/NULL (a reformulation of R (28) under stronger inputs). If a FRONTIER line is wanted, it goes in §6.

**F2 (local, labels).** §0 says "PROVED rel. `REGULATOR.md`…". REGULATOR is itself `Review: none`, with cross-review owed per OPERATIONS. The second-pass label must say that it inherits an unreviewed dependency: Theorem F, (10), (19), Theorem G and the §14 descent. I treated these only as interfaces.

**F3 (local, minor). §9, "For small fixed δ, μ ≥ A".** R §12 states only f ≥ 0, which gives μ ≥ A − o(1). The stated claim needs R §4's f ≥ α−o(1), extended to τ ≤ δ by continuity; cite it, or weaken to μ ≥ A−o(1). The only use is in (13) ("H(v₀) ≤ (1+c)(M−1) since μ≥A"), where an o(1) is harmless.

**F4 (cosmetic). §6 construction.** "Packet 1 replaces all g_ε by g_ε+t" should say that *both* members ±g_ε are shifted by t, as the script does. Otherwise the inverse pairs break and χ(U)>0 fails.

**F5 (cosmetic). §4 heading "One common instrument, fixed before the input".** B, S and θ are fixed in advance, but the b_j depend on the exponents e_ℓ, i.e. on the factorization. Scope says this; the heading should too. Related: as §8 admits, the §4 readings (2) are finite products of explicitly known local factors at primes of N, so they encode the factorization rather than reduce it. "Punctured observable" is accurate; there is no global content.

**F6 (cosmetic).** In (6), M−1 can be M−1/4. In §4's one-orbit decoder, a lone letter (−,0) (the class t itself) hits with ‖C‖₁=2n. The exact-recovery branch covers this, but a sentence would help.

## Group-ring obstruction (§6): substance

Checked:
- Proper quotients of the cyclic group G≅C_{2m} with m squarefree contain t or some C_{r_i}. The bit-toggle bijection is valid, and the h_i kill every nonfaithful odd value.
- Faithful values 1±ζ_m are units because Φ_m(1)=Φ_{2m}(1)=1 with s ≥ 2.
- U = 1+(D′₁−D′₀)V is integral with an integral inverse. It is self-adjoint and positive because of the inverse pairs.
- Moment agreement: only terms with trivial odd part survive, and an odd main coefficient with multiplicity ≤ L is excluded by kB+O(L) with B=L+1.
- Matched letters have the same order, so the ideals (1+[g]) agree in ℤ[G] via odd coprime powers.

The claim "the image lattice and its metric agree while the hit differs" is correct and well scoped.

## Scope of the 387 reliance

The analytic claims of §§11–12 depend on VII Theorem `thm:bsd`. As stated there it includes finiteness of Sha (cited to "FullSha"), order = rank, and the leading-coefficient formula. `387.md` lists a NumberFieldBSD comparator; I verified nothing about Lean, and the note claims nothing either. The note's conditions (rank equality over ℚ and F, finite Sha, number-field formula) match VII's content exactly. No VIII equivariant claim is needed for §11, and §4's "global meaning" needs no 387 input (modularity over ℚ), as stated. The manuscript readings in §2 (VI, VII, VIII line ranges) are labelled Assessment; I did not verify them.

## Residual uncertainty and skipped parts

- **§7:** skipped in analytic detail. That covers the dimension-J fundamental lemma, the `z111/STEER.md` §4 clean-subsequence input, the last-prime switch and the Brun–Titchmarsh removals. Spot-checks passed: forced offsets are exactly the q_i via (3/q_i)=1; v₂=2 and v₃=1 for squarefreeness; W ≤ P^{δ/4} for small α.
- **§5:** the GRH explicit-formula error per character is taken as an interface. The exponent bookkeeping D₀√Q·L = Q·L^{−ε/4} and the cutoff z > 64n+1 hold.
- **REGULATOR internals:** Theorems A, F, G and the §14 descent were used as interfaces only.
- **Not done:** no Lean build, no numerical L-value or Selmer computation, and no independent second engine for the certified rows beyond the brute-force §3 control.
