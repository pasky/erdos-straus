# Hostile cross-lab review of `notes/z93/GLUE.md` R3b (§15) and the §14 edits

**Reviewer:** Claude Opus. **Date:** 2026-12-12 UTC.

**Assigned range:** exactly `2d605144d..5feb282c6`. It contains three commits:

| commit | content |
|---|---|
| `f85081ad2` | §14 margins; records my R3 review |
| `00158b79e` | §15.1–15.3 |
| `5feb282c6` | §15.4, exponent tracking |

I read the note with `git show 5feb282c6:notes/z93/GLUE.md` and reviewed no uncommitted state.

## Verdict

**ACCEPT.**
* **PROVED**, relative to the dependencies stated in the note (§1 signed expansion, (30)/§14, finite-field Weil,
  Selberg approximation), plus finite Haar volume and an elementary SL₂(ℝ) computation:
  * the central theorem (32) at asymmetric depths;
  * the net (33);
  * the eighth moment (34);
  * the total-cost corollary (35);
  * the ℓ¹ lower bound (36).
* **The revised order criterion** (a 2r-th moment B^(−3−κ) on the net sequences suffices for the central (29)) is a
  correct **conditional** reduction.

I found no errors and have no required fixes; there are four optional clarifications (§6). There is **no STATUS numeric
change**: the §0 delta is unchanged from R2c and only Scope mentions §15. (35) is weaker than (11), as the note says.
No ES claim, no CLAIMED event, no ALERT.

## 1. §14 edits (my R3 O1–O5): VERIFIED

* **O1, the third-derivative variant.** The note now uses ratio ≤ 16 for fixed r, since v′ ≤ v and k ∈ [vr, 2vr). This
  is sharper than my suggested 16(M+1)², and correct.
* **O2, the margin.** The .045δ-against-.05δ margin is stated explicitly.
* **O3, scales.** "L<v/2 is empty, and L∈[v/2,v) permits only endpoints since the minimum interior denominator is
  2v+v′" is correct (re-verified in my R3 follow-up).
* **O4.** "p^(16ε) ≪ B^.16 by ε<σ/100" is stated.
* **O5.** "2d<3σ/(2r)" is stated.

## 2. The net (33)

**The three tests are O(1).** After g_K, the W/W⁺/W⁺⁺ boxes lie in a fixed disc, since the enlargement p^(−2ε) rescales
to ≤ p^(−ε).
* If two independent primitive points lie in the disc, then λ₂ = O(1), and Minkowski (λ₁λ₂ ≍ 1) gives λ₁ ≫ 1. So the
  disc contains O(1) lattice points.
* Otherwise all points are collinear, giving at most two primitive points. ✓

**The box D.** D: |a−1| < ρ/B, |b| < ρ/B², |c| < ρ, with ρ = p^(−4ε).
* *Volume.* Haar volume ≍ ρ³/B³. ✓
* *Conjugation.* Write g = I + [[α, b],[c, δ′]], with α, δ′ = O(ρ/B). Then

      U_j g U_j⁻¹ = [[1+α+bj, b], [c − j(α+bj) + δ′j, 1 − jb + δ′]].

  The entries are O(ρ/B), O(ρ/B²), O(ρ) and O(ρ/B) for j ≤ B. ✓
* *D⁻¹D.* It stays in a box of the same anisotropic shape: the cross terms b₁c₂ = O(ρ²/B²). ✓

**Injectivity at marked centres.**
* A mark of U_{j₀}Λ has norm in [p^(−ε), O(p^ε)]. With the reduced completion, the basis has norm O(p^ε) and its
  inverse also O(p^ε) (det 1).
* A stabiliser I + O(ρ) becomes an integer matrix I + O(p^(2ε)ρ) = I + o(1), hence I. ✓

**Counting and sandwiching.**
* Disjoint translates DΛ_i number ≤ vol(SL₂(ℝ)/SL₂(ℤ))/vol(D) = O(B³ρ⁻³) = O(B³p^(12ε)) ≤ O(B^3.12).
* By maximality every marked Λ lies in some D⁻¹DΛ_i.
* For each j, U_jΛ = (I+O(ρ))·U_jΛ_i. Vectors of norm O(p^ε) move by O(p^(−3ε)) = o(p^(−2ε)), and primitivity is
  preserved. Hence W(U_jΛ) ≤ W⁺(U_jΛ_i) ≤ W⁺⁺(U_jΛ). ✓
* The family does not depend on G or E. ✓

## 3. Eighth moment (34) and assembly of (32)

**Diagonal tuples.** Tuples with no singleton shift have at most 4 distinct values, so there are O(B⁴) of them. After
the B⁻⁸ normalisation they contribute B⁻⁴. ✓

**Off-diagonal tuples.**
* Expand h = 1_G − β (on b) in additive characters, with no constant term, then compose with inversion (0 ↦ 0, which is
  consistent with the Fourier identity at b = 0).
* A singleton shift j* contributes a nonzero simple pole n/(a+j*) that cannot cancel. Complete Weil for rational
  phases with ≤ 8 poles gives O(p^(−1/2)) per frequency tuple; the O(1) pole values of a are handled separately.
* The total is ‖ĥ‖₁⁸·p^(−1/2).

**Fourier ℓ¹ ≪_M T_G log p.**
* Below T_G²: Cauchy with Parseval gives O(T_G).
* Dyadic blocks J ≤ |n| < 2J above: average ‖τ_h h − h‖² over h ≤ ⌈2p/J⌉. Each translate changes O_M(h·T_G²) points,
  and the mean of |1 − e_p(nh)|² is ≫ 1 on the block. So the block's ℓ² mass² is O(T_G²/J), and Cauchy gives
  ℓ¹ = O(T_G) per block. ✓
* Result: p^(−1/2+8θ+o(1)) ≪ B⁻⁴ ⟺ 4σ < 1/2 − 8θ, which is the hypothesis. ✓

**Assembly.**
* E max over the net of |Z_w| ≤ (B^3.2·B⁻⁴)^(1/8) = B^(−.1).
* The shift and undo on 1_E cost ≤ B·(number of cylinders of E) ≤ B·p^(1−2δ).
* (33) applies pointwise to the nonnegative summands 1_G·W.
* The centred term is p·B^(−.1).
* The β term: β·Σ_{a/p∈E} W⁺⁺(Λ_a), plus the shift-back cost, with β = |G| + O_M(p^(2θ−1)).
* The enlarged test (k ∈ [K/2, 3K], |l| ≤ 2p/(KH), both signs) is bounded by the first-orientation (30) argument with
  absolute enlargements. The enlarged k range is ⊂ [K/2, 3K] because p^(1/2−2ε) ≪ K, and l = 0 is impossible.
* So (32) holds with absolute constant, given 2d < .1σ. ✓

**Replays (p = 1000003, M = 3).**
* *‖μ̂‖₁ for μ uniform on the digit set through T.* The ratio ‖μ̂‖₁/T was 8.6–10.5:

  | T | ‖μ̂‖₁ | ‖μ̂‖₁/T |
  |---|---|---|
  | 8 | 68.7 | 8.6 |
  | 30 | 299 | 10.0 |
  | 100 | 1051 | 10.5 |
  | 300 | 2960 | 9.9 |

  The growth is linear in T, consistent with both the O(T log p/|G|) upper bound and (36).
* *Empirical eighth moment at T = 30, all-ones weights.* E|Z|⁸·B⁴ for B = 4 … 64:

  | B | 4 | 8 | 16 | 32 | 64 |
  |---|---|---|---|---|---|
  | E\|Z\|⁸·B⁴ | 0.051 | 0.030 | 0.019 | 0.014 | 0.010 |

  This is consistent with (34)'s diagonal-dominated B⁻⁴. The termwise Weil budget itself is not testable at this size.

## 4. Total-cost corollary (35)

**The protected digits.** E protects digits with k < T_E (prefix of a). G protects those with l < T_G (prefix of a⁻¹,
by the §2 argument). The unprotected region is k ≥ T_E, l ≥ T_G, kl ≤ p/H. Its log-width is
log(p/(T_E·T_G)) = (1/2 + δ − θ)·log p, which gives the coefficient (6/π²)(1/2 + δ − θ). It tends to 7/16 as δ → 0 and
θ → 1/16. ✓

**Noncentral ranges (Z = p^(1/2−ε)).**
* *Multiplicity.* At most one per dyadic piece for H ≥ 3: |kl′ − k′l| < 2p/H < p. H = 2 is absorbed into O(log p).
* *Cell cover.* Cells of length p^ε cost relatively 1 + O(H·p^(−ε)), using k ≤ Z.
* *Exterior and endpoint rationals.* Separation from an endpoint of denominator ≤ C_M·T₁ gives k ≤ C_M·T₁/H. So there
  are O_M(1) candidates, each with 1/k² ≍_M |C|.
* *Interior.* The unimodular basis gives coprime points in a triangle of area |C|t²/2. Möbius up to t/T₁ gives
  (6/π²)|C|t²/2 + O_M((t/T₁) log(2t/T₁)). Partial summation then yields (6/π²)|C| log(Z/T₁) + O_M(T₁⁻²). ✓
* *Applying (1).* (1) is applied at s = ε/2 to the cell unions and W₂, with the sign imposed (χ(a⁻¹) = χ(a)). The errors
  are a power saving provided 2d < c(ε/2). This gives H⁻¹((6/π²) log(Z/T₁) + O_M(1)) per signed point. ✓

**Central range.** Both coordinates ≥ Z, so K ≤ p/(HZ) ≤ p^(1/2+ε). (32) over O(ε log p + 1) dyadic scales costs
O(ε log p/H) with an absolute constant, which becomes ≤ ξ log p log₂ p for small ε.

**Order of choices.** σ < δ/4 with 4σ < 1/2 − 8θ; then ε (≤ σ/100, small in terms of ξ); then d; then M. This is
consistent with the note.

**Truncation and Markov** proceed as in §13.2. ✓

**Scope.** (35) ≈ .266·log p log₂ p at the 7/16 limit, against (11) ≈ .161. This is not a λ improvement, and (32) at
asymmetric depths does not give (29) at symmetric depths. Stated correctly.

## 5. The ℓ¹ barrier (36) and the revised order criterion

**(36).**
* *Avoided interval.* For k ≤ R, if {ka/p} ∈ (1 − 1/((D+3)k), 1), then n/k with n = ⌈ka/p⌉ lies above a/p within
  1/((D+3)k²). Its reduced form n′/k′ (k′ ≤ k) satisfies Legendre, so it is an odd (upper) convergent. The next digit
  is even-indexed and > D+2 > D, with preceding denominator ≤ R. Contradiction. ✓
* *Fourier step.* A Selberg minorant of degree ⌈4(D+3)k⌉ has mean ≫ 1/((D+3)k) and coefficients O(1/((D+3)k)), giving
  Σ_{j ≤ N_k}|μ̂(jk)| ≫ 1.
* *Summation.* Summing k ≤ R: indices jk ≤ p^(1+o(1)), with divisor multiplicity p^(o(1)), and reduction mod p costs
  p^(o(1)). So Σ|μ̂| ≥ R·p^(−o(1)). ✓
* *Reading.* With R = T_G and D = M, the termwise budget p^(−1/2)·‖μ̂‖₁⁸ < 1 forces θ < 1/16. This is a limit of the
  method, correctly not claimed as a limit for (32). My replay confirms ‖μ̂‖₁ ≍ T.

**Revised order criterion.**
* Take ε < min(σ/100, κσ/30), so 12ε ≤ 0.4κσ and the net has O(B^(3+κ/2)) members.
* The centred error is then (B^(3+κ/2)·B^(−3−κ))^(1/(2r)) = B^(−κ/(4r)), absorbed with 2d < σκ/(4r).
* The β part uses (30) and W⁺⁺ with absolute constants. So central (29), and with §13.3 the conditional
  λ = o(log p log₂ p), follows.
* The caveat that the moment must hold for a G whose rarity is compatible with these inequalities (no free choice
  after fixing G) is correctly flagged.
* This strictly weakens the demand of (31) (B⁻²⁴ → B^(−3−κ)) by using (33) instead of exact trajectories. ✓

## 6. Optional clarifications

* **O1.** In §15.1, cite Minkowski's second theorem (λ₁λ₂ ≍ 1 in covolume one) for "the shortest-vector lower bound".
  This makes the O(1) count transparent.
* **O2.** In (34), state that the Weil constant depends only on the number of poles (≤ 8), and that the eight
  frequencies are summed absolutely. This is what makes ‖ĥ‖₁⁸ the budget.
* **O3.** In §15.3, record the explicit order of parameter choices (σ, then ε, then d, then M) next to (35), as in the
  §14 edits.
* **O4.** In the revised criterion, say explicitly that the model sequences are the (33) net *for the given K and H*.
  The net depends on K and H through the test box, but not on E or G.

## 7. Not checked

* Effectivity.
* Explicit Haar-volume constants.
* Exact Weil constants.
* Whether any deep G satisfies the revised moment (open).
* Literature priority.
* Lean.

## 8. Promotion

* **§15:** NULL/method. No STATUS change; this is consistent with the unchanged §0 delta.
* The revised criterion (2r-th moment ≪ B^(−3−κ) on the net for one family G at each symmetric depth) should replace
  (31) as the FRONTIER §7 target, together with (36) as the barrier for the termwise Weil route.
