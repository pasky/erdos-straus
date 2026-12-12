# Hostile cross-lab review of `notes/z93/GLUE.md` R3a (§14) and the §13 updates

**Reviewer:** Claude Opus. **Date:** 2026-12-12 UTC.

**Assigned range:** exactly `0fc051ad8..2d605144d`. It contains three commits:

| commit | content |
|---|---|
| `95199b9be` | §13 updates after my R2c review |
| `cb73c4c67` | §14, local bound (30), both orientations |
| `2d605144d` | §14.1: second moment, trajectory count, hypothesis (31) |

I read the note with `git show 2d605144d:notes/z93/GLUE.md` and reviewed no uncommitted state.

## Verdict

**ACCEPT.**
* **PROVED:**
  * (30) in both orientations, relative to van der Corput's third-derivative test and Erdős–Turán;
  * the weighted second moment of §14.1, relative to the §1 inputs;
  * the trajectory count O(B²¹), which is elementary.
* **Correctly CONDITIONAL:** (31) ⇒ central (29) ⇒ λ = o(log p log₂ p).
* The caution example correctly limits a naive higher-moment promotion.

I found no errors and have no required fixes; there are five optional clarifications (§5). No λ improvement is claimed;
it is still conditional on the unproved (31). No ES claim, no CLAIMED event, no ALERT.

## 1. §13 updates (from R2c O1–O4): VERIFIED

* **O1:** the O(1+log H) bracket is now marked population-dependent; only the leading coefficient transfers. ✓
* **O2:** "again O_r(p) per nonmatching tuple" is now stated in the proof of (26). ✓
* **O3:** the one-line sufficient condition is now stated: (29) only for |log(K/√p)| ≤ ε log p with fixed ε < δ/4, and
  δC(δ) → 0. The added remark about dyadic edges is correct: use the reduction with ε/2 in either orientation, and the
  original orientation if neither coordinate is small. ✓
* **O4:** fixed families of E and G per δ, the same for all K and H. ✓

## 2. Local bound (30): both orientations

**Setup.** 0 < δ < 1/10, ε < δ/100, T = p^(1/2−δ), K ∈ [p^(1/2−ε), p^(1/2+ε)], H ∈ [2, (log p)²].

**W ∈ {0, 1}.** For two independent vectors, |kl′ − k′l| < 2K·p/(HK) ≤ p. Equality is excluded even at H = 2, since
both products are < p. Primitivity ⟺ (k,l) = 1 because k, l < p. ✓
* *Replay 1:* p = 1000003, K = ⌊√p⌋, H = 2, computing W(a) for every a by enumerating (k,l). Max W = 1; 304290 marks
  against the prediction 6p/(π²H) = 303964.
* *Replay 2:* p = 400000009, an inverse scan over b-intervals. Max W = 1.

**Direct orientation, a/p ∈ I ⊂ C.**
* *Cylinder data.* C = P((0,1)) with v = q_n and v′ = q_{n−1}. So T ≤ v ≤ (M+1)T and v/(M+1) ≤ v′ ≤ v. ✓
* *n/k is interior.* n/k = a/p + l/(pk) lies within 1/(HK²) of I. Leaving C past an endpoint e (denominator ≤ 2v)
  would need 1/(2kv) ≤ 1/(HK²), i.e. K < 4v/H, which is false since K/v ≥ p^(δ−ε). It cannot equal an endpoint,
  since k > 2v. ✓
* *Unimodular coordinates.* n/k = P(s/r), k = vr + v′s, so r ∈ (R/2, 2R) with R = K/v.
* *Range of s.* |P′| ≥ 1/(4v²), so the s-range for fixed r has length 4rv²(|I| + 2/(HK²)) = O(Rz + 1/R), with
  z = v²|I| ≥ p^(−δ/40)/2.
* *Number of a per (r,s).* At most 1 + W₀ values of a, where W₀ = p/(HK²) ≥ l/k.
* *Case W₀ ≥ 1.* The count is O(R²zW₀ + RW₀), and R²zW₀ = p|I|/H. RW₀ is smaller by Rz → ∞. ✓
* *Case W₀ < 1: the derivative test.*
  * Compute d³/ds³ of P(s/r) = 6r(v′)²/(vr + v′s)⁴ = 6r(v′)²/k⁴. So λ_j ≍_M jp/(K²R) = j·pv/K³.
  * Over the K range, pv/K³ ∈ [p^(−δ−3ε), p^(−δ+3ε)], so λ_j ∈ [p^(−1.03δ), p^(−.92δ)] for j ≤ p^(δ/20). This is inside
    the claimed [p^(−1.04δ), p^(−.91δ)]. ✓
  * f‴ has constant sign and varies by a factor ≤ 16(M+1)² over s for fixed r, since k ∈ [vr, 2vr]. So the
    third-derivative test applies: N·λ^(1/6) + N^(1/2)·λ^(−1/6) with N = O(R).
  * This gives R·p^(−.152δ) + R·p^(−(δ−ε)/2 + .173δ) ≪ R·p^(−.14δ). ✓
  * Erdős–Turán with J₀ = p^(δ/20) gives R/J₀ + log J₀·R·p^(−.14δ) = O(R·p^(−.05δ)).
* *Comparison.* The main term per r is RzW₀ ≥ R·p^(−δ/40 − 2ε − o(1)) ≥ R·p^(−.045δ − o(1)). Erdős–Turán's error
  O(R·p^(−.05δ)) is therefore o(RzW₀). The margin (.045 against .05) is tight but valid.
* *Sum.* Summing over r gives O(R²zW₀) = O(p|I|/H) with an absolute constant. ✓

**Inverse orientation, a⁻¹/p ∈ I.**
* *Writing b = a⁻¹:* bl + k ≡ 0. If l < T, the prefix bound gives l‖lb/p‖ ≥ 1/(M+2), but l‖lb/p‖ ≤ lk/p < 2p^(ε−δ) → 0.
  So l ≥ T. ✓
* *The fraction n′/l.* n′/l = b/p + k/(pl) lies within 2K/(pL) = o(1/(vL)) of I, because Kv/p ≤ (M+1)p^(ε−δ) → 0.
  * It is reduced: gcd(n′,l) divides k, so it divides (k,l) = 1.
  * It lies in C or at an endpoint.
  * Hence l ≳ v, by the Farey property.
* *I = C.* There are O((L/v)²) candidates, each giving ≤ 1 + 2K/L values of b.
  * L ≤ 2K: O(KL/v²), summed geometrically to O(p/(Hv²)) = O(p|C|/H).
  * L > 2K: L is central, since 2K < L ≤ p/(HK) ≤ p^(1/2+ε). Rerun the derivative test with window 2K/L ≥ p^(−2ε);
    the same exponent bookkeeping gives O(KL/v²). ✓
* *Subinterval I.* The parameter count is O((L/v)²z + L/v).
  * The extra L/v·(1 + 2K/L) = O(K/v) per scale, over O(log p) scales, is negligible because
    KvH log p/(pz) ≤ p^(ε−δ+δ/40+o(1)) → 0.
  * The 2K/(pL) neighbourhood is o(1) in s-units (8Kv/p → 0).
  * For L > 2K the same comparison (.045δ against .05δ) holds. ✓

**Replay 3 (p = 400000009, K = ⌊√p⌋ = 20000, H = 2; 120 random cylinders with digits ≤ 3 through the first denominator
≥ 1500).**
* Direct marks: 1864. Inverse marks (brute force over l for every b): 1955.
* Σ p|C|/H = 3176. The expected count, (6/π²)Σ p|C|/H ≈ 1931, matches both orientations.
* So the bound holds with constant about 0.6 here. This is only a sanity check: R ≈ 7–13 is far from asymptotic.

## 3. §14.1: the weighted second moment, the trajectory list, and (31)

### Second moment: VERIFIED

* *Operator.* After uniform target translation (k ≤ B), Z_w is the image of h = 1_G − β under the weighted measure
  μ_w = B⁻²·Σ w_j·δ[a ↦ (a+j)⁻¹ + k]. The inversion's det = −1 sign is absorbed by reflecting h.
* *Domination.*
  * |μ_w| ≤ μ (the unweighted measure).
  * For ν_w = μ_w*μ̌_w, every convolution power satisfies |ν_w^(m)| ≤ ν^(m) pointwise.
  * Hence ‖ν_w^(m)‖₂ ≤ p^(−5/4).
  * ν_w is positive self-adjoint, so the Plancherel/Schur argument gives ‖π(μ_w)‖ ≤ p^(−1/(8m)) on every nontrivial
    irreducible π.
* *Constants.* Permutation actions preserve the constants and their orthocomplement, and g has mean zero.
* *Smoothing cost.* O((B·p^(−2δ))^(1/2)) = O(p^(−7δ/8)), since σ ≤ δ/4 and there are ≤ T² endpoints. ✓

### Trajectory count O(B²¹): VERIFIED

* *Shear.* Λ_{a+j} = [[1,0],[−j,1]]Λ_a. So a mark at a + j ⟺ there is a primitive (x, y) ∈ Λ_a with
  K/√p ≤ x < 2K/√p and 0 < y − jx ≤ √p/(HK). ✓
* *Size of the first mark.* Its length is in [p^(−ε), O(Bp^ε)]. Complete it to a basis with v₂ reduced. Since
  det = 1, |v₂| ≤ |v₁|/2 + 1/|v₁| = O(Bp^ε).
* *Coordinates of all marks.* Every marked vector, for every j ≤ B, has length O(Bp^ε). By Cramer, its coordinates are
  bounded by O(B²p^(2ε)).
* *Arrangement.* Each (coprime α, β, j) contributes 4 hyperplanes, linear in the 4 basis-matrix entries. This gives
  N = O(B⁵p^(4ε)) hyperplanes in ℝ⁴, which have O(N⁴) faces.
* *Well-definedness.* The trajectory is a function of the face containing M_a. The hyperplane family is independent of
  a, and primitivity ⟺ gcd(α, β) = 1.
* *Total.* O(B²⁰·p^(16ε)) = O(B²¹), using ε < σ/100. ✓
* *Replay note.* I counted distinct trajectory windows at p = 10⁶ for B = 4 up to 128. They saturate at about p
  (916973 already at B = 32). This is not evidence against the lemma: its bound is nontrivial only once B²¹ < p, i.e.
  σ < 1/21, which is far beyond feasible p. It confirms only that the lemma's structural content is genuinely
  asymptotic.

### (31) ⇒ central (29): VERIFIED (conditional)

* E_a max over the list of |Z_w| ≤ (Σ_w E|Z_w|^(2r))^(1/2r) ≤ (B²¹·B⁻²⁴)^(1/2r) = B^(−3/(2r)).
* Shift averaging: E_a 1_E(a/p)·W(a)·g(a) = E_a 1_E(a/p)·Z_{w(a)}(a), up to the cost of moving 1_E. That cost is
  O(B·p^(−2δ)|E|), since there are ≤ |E|T² cylinders.
* With w(a) on the list, the correlation is ≤ p^(−3σ/(2r)) + B·p^(−2δ)|E|.
* The β-part is bounded by (30) with I = C, summed over the cylinders of E: β·O(p|E|/H). This needs K central and
  H in range. ✓
* So (31) ⇒ (29) on the central band, provided 2d < 3σ/(2r). Both |E|, |G| ≥ p^(−d) are needed to absorb the
  correlation.
* The note correctly flags the possible circularity: d is fixed by M, and (31) might itself require large M.
* The remark that (30) alone gives only O(p·min(|E|,|G|)/H) is correct.

### The caution example: VERIFIED

* *Construction.* σ = δ/4, B = p^(δ/4). Take a segment S of p/B¹⁰ inputs. Let the target consist of intervals of
  length p^(2δ) around their inverses.
* *Density.* ≤ p^(1+2δ)/B¹⁰ = p^(1−δ/2), i.e. density B⁻².
* *Moment.* On the interior of S, all-ones weights give Z ≈ 1 − β. So E|Z|^(2r) ≫ B⁻¹⁰ ≫ B⁻²⁴, even after adding a
  macroscopic interval (β ≈ 1/4).
* *No conflict with the second moment.* Its saving p^(−c(σ)) is far weaker than B⁻¹⁰ = p^(−2.5δ).
* The scope sentence ("not a counterexample to (31) for CF sets or for σ very small relative to δ") is accurate.

## 4. Limitations: correctly stated

* (30) bounds degrees of the marked inverse graph, not the joint correlation. The note says so.
* (31) is unproved. Its quantifiers (fixed r, σ ≤ δ/4, M possibly large, d ≪ σ/r) are spelled out.
* No λ improvement is claimed. The §0 Scope line says "reduction to an unproved high moment". ✓

## 5. Optional clarifications

* **O1.** In (30), name the version of the third-derivative test used: f‴ of fixed sign with λ ≤ |f‴| ≤ αλ, here
  α ≤ 16(M+1)². Also state that ET's main and error terms both have absolute constants once p ≫_{M,δ,ε} 1.
* **O2.** Note the tight margin: (30)'s hypothesis |I| ≥ p^(−δ/40)|C| combined with W₀ ≥ p^(−2ε)/(log p)² leaves
  .045δ against ET's .05δ. A slightly larger J₀ in ET would give more room.
* **O3.** In the inverse orientation, say explicitly that scales L < v/2 are empty, and that L ∈ [v/2, v) contributes
  only endpoint denominators.
* **O4.** In §14.1, record that ε < σ/100 is what converts p^(16ε) into B^(0.16), and hence B²⁰ into B²¹.
* **O5.** In "(31) ⇒ (29)", write the needed inequality 2d < 3σ/(2r) explicitly alongside the circularity caveat.

## 6. Replays (bounded, each under 2 s; scratch under /tmp, not committed)

* W ≤ 1 and mark density at p = 1000003, computed for every a.
* The (30) sanity check, both orientations, at p = 400000009 over 120 cylinders (1864 and 1955 against an expected
  1931).
* Trajectory-window saturation at small p. Asymptotic, not a test.
* Not replayable: the derivative-test exponents, (31), and the second-moment exponent.

## 7. Not checked

* Effectivity.
* Exact constants in the arrangement bound and in van der Corput.
* Whether (31) holds for CF sets.
* Literature priority.
* Lean.

## 8. Promotion

* **§14:** NULL/method; no STATUS change.
* (31), or equivalently the central (29), is a well-posed open target. It fits FRONTIER §7 next to (29), with the
  §14.1 caution recorded so that the target is not mis-stated for arbitrary interval unions.
