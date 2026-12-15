# REVIEW_QUAD — cross-lab hostile review of the z110 QUAD programme

Reviewer: Claude (Opus-family; other lab than the Astra author). Role: dedicated independent hostile reviewer, not author.
Base: `8167c131b`. Report updated at each meaningful pin; newest coverage first.

## Coverage table

| # | author pin (full SHA) | scope reviewed | verdict |
|---|---|---|---|
| 1 | `b237acdd2933ad49fb4c5a09360f1e2a79fa0bc8` | `notes/z110/QUAD.md` §§0–4 (whole diff; no scripts or data) | **ACCEPT-WITH-MINOR-FIXES** (m1–m5 below; none affects correctness) |

Ancestry of pin 1 from `8167c131b`: verified (`git merge-base --is-ancestor`). Diff `8167c131b..b237acdd2` touches only
`notes/z110/QUAD.md` (+86 lines). `git diff --check`: clean.

## Pin 1 — what is claimed

* **§2 Lemma.** R ⊨ U (signed, discretely ordered), A a fixed ordinary order of rank d in a totally imaginary number field F,
  n>0, a unital homomorphism A → R/nR. Then for each ordinary h≥2 coprime to n there is a nonzero ordinary ideal J ⊆ A with
  `|A/J| ≡ n (h)`.
* **§3 Theorem.** For each fixed ordinary m≥3, U proves: `n>0, (m,n)=1, n | Φ_m(z) ⇒ n≡1 (m)`. Hence for fixed ordinary r≥1,
  `x^{2^r} ≡ −1 (n)`, n odd ⇒ `n≡1 (2^{r+1})` in U, IE₁⁻, IE₁, IΔ₀ (Smith NDJFL 1993 Q5.3 as read locally; p. 430).
* **§4 Corollary.** In a U-model, an odd prime P at which every unit is a square is infinite and `P mod m` has odd order in
  `(ℤ/m)^×` for every ordinary m≥2.
* Not claimed: ES, IE₁-provability of ES either way, nonresidue existence, any statement with varying m, priority.

## Pin 1 — verification (independent, mathematical; no same-engine dependence)

I reconstructed a proof of the §3 theorem **blind**, from the 20:06 `QUAD.live` one-paragraph outline only, before reading
the pin or the earlier reviewer comments; my reconstruction agreed with the pinned route. I then read §§1–4 line by line
trying to break each step. Step ledger (all ✓ unless noted):

1. *K ∩ Q̄ = ℚ for K = Frac(R).* Bézout (in U: `notes/z79/IE1_BASE.md` §4 proves it by a parameter-free loop whose base and
   step are IOpen theorems, so the theorem rule applies; I re-read that proof) ⇒ GCD domain ⇒ integrally closed. An element
   algebraic over ℚ has an ordinary multiple integral over ℤ, hence in R; the Cauchy root bound holds in any ordered
   field; an element of a discretely ordered ring bounded by an ordinary integer is ordinary. ✓
2. *Ordinary irreducibles stay irreducible over K; K⊗F is a field.* Coefficients of a monic K-factor are symmetric functions
   of roots algebraic over ℚ, so lie in K ∩ Q̄ = ℚ. ✓
3. *Norm positivity.* The real closure of K contains ℝ ∩ Q̄; a defining polynomial with no real root splits there into d/2
   definite quadratics; the norm is a product of sums of two squares and is nonzero on a field. ✓ (Only place "totally
   imaginary" is used.)
4. *Lattice.* With an integral basis starting with 1, the kernel L of `R⊗A → R/nR` has the displayed basis `B₀`, `det B₀ = n`;
   L is an ideal, so multiplication by a ∈ L factors as `B₀Y`, Y over R; `N(a) = n·det Y`, `det Y ∈ R` positive hence ≥ 1.
   `N(a) ≤ C‖a‖^d` because N is a fixed integral form of degree d. ✓
5. *LLL in U at fixed rank d* (`notes/z84/IE1_ALGO.md` §4). I re-checked that this is a legitimate use of the rule on
   theorems: state "size-reduced `B₀U`, terminal or `∏D_i ≤ M − s`", bound on U from `h_i² = D_i/D_{i−1} ≤ M` and Cramer
   (depends only on the input), integer drop of the potential at a failed Lovász test. Base and step are universally closed
   theorems; nothing in them depends on d being 4. The determinant n may be nonstandard; only the **rank** must be ordinary. ✓
6. *Balance.* `g₁ = ‖b₁‖ ≥ (n/C)^{1/d}`, `g_{i+1}² ≥ g_i²/2`, `∏g_i = n` ⇒ every `g_i`, hence (size reduction) every column,
   is `≍ n^{1/d}` with ordinary constants. Inequalities are polynomial after raising to the d-th power, valid in the real
   closure. ✓
7. *S_j ordinary.* `S_j = B⁻¹T_jB`; cofactors of B are `≤ ∏` of d−1 column lengths (Hadamard) `= O(n^{(d−1)/d})`, `det B = ±n`,
   entries of `T_jB` are `O(n^{1/d})`. So entries of `S_j` are elements of R bounded by an ordinary integer. ✓
8. *Lift.* The solution set of the ordinary integer system `T_jX = XS_j` over a torsion-free ring is the R-span of an
   ordinary ℤ-basis of integer solutions (Smith normal form; the kernel is pure). `R/hR = ℤ/h` by division. So B' ordinary,
   `B' ≡ B (h)`, `det B' ≡ ±n (h)` is a unit mod h, so `det B' ≠ 0`. ✓
9. *Sign.* `B'B⁻¹` commutes with all `T_j`, hence is multiplication by a nonzero element of `K⊗F`, with positive determinant
   by step 3. So `|det B'| ≡ n (h)`. `J = B'ℤ^d` is `T_j`-stable, i.e. an ideal, of index `|det B'|`. ✓
10. *§3.* `∏_{j=1}^{m−1}(1−ζ^j) = m`, m invertible in A/J ⇒ ⟨ζ⟩ acts freely off 0 ⇒ `|A/J| ≡ 1 (m)`. The universal sentence is
    true in every model of U, hence provable. Dyadic specialization `m = 2^{r+1}`, r≥1. ✓
11. *§4.* All units square ⇒ `k = R/P` quadratically closed of characteristic 0 (P infinite: ordinary odd primes have
    nonsquares). H = odd part of `(ℤ/m)^×`; `F = ℚ(ζ_m)^H` is an abelian 2-extension (quadratic tower, embeds in k) and
    totally imaginary (−1 ∉ H, Galois). A = `ℤ[ζ_m]^H`, h = m, (P,m)=1. Each composition factor `A/𝔭 = 𝔽_Q`, `(Q,m)=1`;
    Frobenius fixes the image of `∏_{j∈H}(X−ζ^j) ∈ A[X]`, the image w of ζ has exact order m, so `Q mod m ∈ H`; multiply. ✓
    Smith's `P = 1+ab`: all ordinary `2^r | b` since a is odd. ✓

**Numerical sanity (independent code, reviewer scratch only, not committed; mechanics in ℤ, not a test of the nonstandard
statement).** Exact-rational LLL on L for m ∈ {5,7,8,9,12,15,16,20,24}, 20 moduli each (1–3 prime factors, up to ~2¹⁴⁴):
`det B = ±n`, `S = B⁻¹TB` integral with `max|S_ij| ≤ 3` in all 180 cases, column lengths in `[0.87, 1.68]·n^{1/d}`;
200 random nonzero elements per m have positive norm. Consistent with steps 6–7 and 3.

**Smith (1993) text check** (`data/z66/ie1/smith1993_NDJFL_quadres_fulltext.md`). Line 560 is Question 5.3: "Does IE₁ (or
IΔ₀) prove that if m ≡ 5 mod 8 then −1 has no fourth root modulo m? More generally, if m = 2 r s with s odd and r finite,
then −1 has no 2 r-th root modulo m?"; line 268 (p. 430): "In ℕ we can prove that if m ≡ 9 mod 16, then −1 has no eighth root
in ℤ/mℤ … we do not even know if IE₁ proves that b > 3" (OCR). The first sentence of Q5.3 and the p. 430 case are exactly the
r = 2, 3 instances of §3. The "more generally" clause as OCR'd (`m = 2^r s`) cannot be intended literally (for r≥2 it is
trivial modulo 4; for r=1 it is false at m=2 and m=10); the reading `m − 1 = 2^r s` matches both examples. The note states its
generalization for `2^r ∥ n−1` explicitly as a non-verbatim reading. That is the correct handling. Limits: the original PDF
was not consulted (OCR only; "b > 3" on p. 430 may itself be an OCR artefact); **no literature after 1993 was or could be
checked offline**. The phrase "answers the explicit fourth-root question" is acceptable only together with the note's
"No claim about subsequent literature" — keep both in any export; no priority claim.

## Pin 1 — attempted falsifications that failed

* Composite n, n = 1, small n, n ordinary: the lemma's proof is uniform; the theorem is the classical one in ℕ.
* Non-maximal orders / non-invertible J in §2–§4: only the index `|det B'|` and a composition series are used. Fine.
* (m,n)>1: hypothesis is necessary (Φ_p(1) = p) and is used exactly at "det B' is a unit mod h" and "m invertible in A/J".
* Hidden induction under a non-E₁ hypothesis: none. All of §2 is semantic in an arbitrary model of U plus one prior
  U-theorem (LLL); §4's all-squares hypothesis is used only algebraically in the fixed model.
* Hidden nonstandard rank: none; d, m, h, A are ordinary throughout. The proof does **not** extend to m or h nonstandard
  (step 7 is where it would die); the note says so.

## Pin 1 — required / suggested fixes

* m1 (§2 Lemma statement) "unital map" → "unital ring homomorphism"; the kernel being an ideal is used.
* m2 (§2) say explicitly `B = B₀U`, `U ∈ GL_d(R)`, so B is an R-basis of L (needed for `S_j` over R).
* m3 (§2, optional) record that without "totally imaginary" the same proof gives `|A/J| ≡ ±n (h)`.
* m4 (§0) Triage `BARRIER-SCOPED` is a misfit: this is a positive theorem of U/IE₁ and a necessary condition on all-squares
  U-models (STATUS §2 item 4 context), not a no-go for a construction. Director's call; any STATUS mention must carry
  "Smith Q5.3 as read from local OCR; later literature unchecked; no priority claim".
* m5 (§4) state `(P,m)=1` (P infinite prime) and "0 included" for quadratic closure. Cosmetic.

## Verdict on pin 1

**ACCEPT-WITH-MINOR-FIXES.** The label "PROVED rel. z79 Bézout, z84 fixed-rank LLL and ordinary cyclotomic theory" is
justified for §§2–4 as scoped. This is one cross-lab review; it is not external refereeing. It does not bear on ES, on
`IE₁ ⊢ ES`, or on existence of nonresidues, and the note does not say it does.
