# Hostile cross-lab review of `notes/z93/GLUE.md` R3c (§16) and the §15 updates

**Reviewer:** Claude Opus. **Date:** 2026-12-12 UTC.

**Assigned range:** exactly `5feb282c6..46f1f0154`. It contains three commits:

| commit | content |
|---|---|
| `828d04a9b` | §15 updates after my R3b review |
| `5c64de51c` | §16 to §16.1 |
| `46f1f0154` | §16.2 |

I read the note with `git show 46f1f0154:notes/z93/GLUE.md` and reviewed no uncommitted state.

## Verdict

**ACCEPT.** The following are PROVED (elementary Fourier analysis, divisor bound, Möbius, the convergent dictionary):
* (37), the untruncated lower bound;
* (38), the pointwise multiplicity bound;
* (39), the frequency bound;
* (40), the dictionary version;
* (41), the truncated signed band law.

The sufficiency of the question (42) for the central (29) is correct. The "Loss" paragraph correctly explains why
neither §1 nor termwise Weil reaches it.

**One recommended wording fix (W1):** §16.1 writes "**even** ordinary digits"; it must read **even-index**. There are no
other required fixes. §16 is method/barrier only: no λ statement and no STATUS change. No ES claim, no CLAIMED event,
no ALERT.

## 1. §15 updates (my R3b O1–O4): VERIFIED

* **O1:** "equivalently, Minkowski II with λ₁λ₂≍1". ✓
* **O2:** the Weil constant depends only on the number of poles (≤ 8), with the eight frequencies summed absolutely. ✓
* **O3:** the parameter order "σ, then ε, then d, then M; all fixed before p→∞". ✓
* **O4:** the net is for each given K and H, and is independent of E and G. ✓

## 2. Untruncated lower bound (37)

**Statement.** For a probability μ on [1, p−1] with ‖μ̂‖₁ ≤ p^(θ+o(1)) and fixed θ < 1/2:

    E_μ r(p/a) ≥ (3/π²)(1−2θ)² L² − o(L²),   L = log p.

**(38), even-index vs even.**
* A pair (k, l) with a ≡ −l/k gives n = (ak+l)/p and n/k above a/p, with error ≤ 1/(Hk²).
* With j = (n, k), the reduced form n′/k′ satisfies |a/p − n′/k′| ≤ 1/(H j² k′²) < 1/(2k′²) for H ≥ 3. By Legendre it
  is an **upper (odd-index) convergent**, so the next digit is **even-indexed**.
* The error formula gives 1/((c+2)k′²) ≤ 1/(H j² k′²), i.e. H ≤ (c+2)/j².
* Given the convergent and j, (k, l) = (jk′, jl′) is unique.
* So Σ over H ≥ 3 and disjoint dyadic K of D_{K,H}(a) ≤ Σ_{even-index c} Σ_j (c+2)/j² = ζ(2)·Σ(c+2).
* Since r(p/a) = 1 + Σ_{even-index} c − [s odd] and there are O(L) digits, this is ≤ ζ(2)(r + O(L)). ✓
* No truncation is used. "Even" here is **index parity**; the note says "even-*indexed*" correctly in this proof.

**Replay of (38).**
* *Setup.* p = 10007, 300 random a. I took the brute-force sum over all k of ⌊p/(kl)⌋ − 2, with l = (−ak mod p) and
  3kl ≤ p, i.e. the number of admissible thresholds H.
* *Results.* No violations of LHS ≤ (π²/6)·Σ_{even-index}(c+2); the maximum LHS/RHS was 0.955.
* *Side check.* Σ_{even-index} c ≤ r(p/a) + 1 held in every case.

**(39).**
* The inner l-sum is ≪ min(p/(HK), p/|hk̄|_p).
* Writing kv = h + np (centred h, |v| ≤ V), there are O(1 + KV/p) values of n. Each nonzero h + np = O(p²) has p^(o(1))
  divisors.
* Dyadic V then gives p^(o(1))(K + p/(HK)) after the log. ✓

**Zero and nonzero modes.**
* Zero mode: H⁻¹·Σ_{k∈[K,2K)} 1/k + O(K/p) = (log 2)/H + ….
* Nonzero modes: ≪ p^(θ−1+o(1))(K + p/(HK)). This is o(1/H) exactly when K ≥ p^(θ+ε) and HK ≤ p^(1−θ−ε). ✓

**Summation over the triangle.** ∫_{(θ+ε)L}^{(1−θ−ε)L} ((1−θ−ε)L − u) du = (1/2)(1 − 2θ − 2ε)² L². Dividing by ζ(2)
gives (3/π²)(1−2θ)² L². ✓

**Replay of the means.**
* *Uniform μ (θ = 0).* Mean r = 49.1 at p = 100003 and 68.6 at p = 1000003, against (3/π²)L² = 40.3 and 58.0.
* *Uniform on [1, p^.75] (‖μ̂‖₁ ≈ p^(1/4); bound (3/π²)(1/2)²L² = 10.1 and 14.5).* Mean r = 23.6 and 36.0.
* The direction and order are consistent. The excess over the bound is the lower-order and slack terms.

**Scope.** The statement is about the expectation, not λ, not truncated moments, and not exceptional-set removal. The
note says so, and also that the uniform measure has typical cost L log L with mean ≍ L². ✓

## 3. The dictionary version (40)

**Unnormalised Fourier ℓ¹ of the D-sum.** For each k the map h ↦ hk̄ is a permutation, so this ℓ¹ is
Σ_k O(p log p) = O(pK log p). ✓

**Per dictionary function.**
* Exceptional frequencies (≤ C) cost (39).
* The rest cost (C/√p)·pK log p = O(K√p log p).
* After weighting by Σ|c_i| ≤ p^(θ+o(1)): p^(θ−1+o(1))(K√p + p/(HK)) = o(1/H) exactly on the triangle
  K ≥ p^(θ+ε), HK ≤ p^(1/2−θ−ε).
* The zero mode is Σ c_i f̂_i(0) = total mass = 1.

**Constant.** The triangle integral gives (1/2)(1/2 − 2θ)², so the bound is (3/π²)(1/2 − 2θ)² L², valid for θ < 1/4. ✓

**Examples.**
* Additive characters: one exceptional frequency.
* Products with rational additive phases having a nonzero simple pole: all Fourier coefficients are ≪ p^(−1/2) by
  Weil.
* Kloosterman traces of linear argument with nonzero slope: the Fourier transform has modulus ≍ p^(−1/2) off zero.

All are valid. The disclaimer about "trace functions" generally is appropriate.

## 4. Truncated signed band law (41)

**Score versus truncated cost.**
* The score of an even-index digit with preceding denominator k and l = pn − ak is #{3 ≤ H ≤ ⌊L⌋ : kl ≤ p/H}.
* Since p/(kl) = α′ + k_prev/k ∈ (c, c+2), the score is min(⌊L⌋, ⌊p/(kl)⌋) − 2.
* So S⁎ differs from Σ min(c, ⌊L⌋) on the band by O(1) per digit, i.e. O(L) pointwise. ✓

**Bijection.** For H ≥ 3, primitive pairs in D_{K,H} correspond exactly to score contributions. This is the
upper-convergent argument, using (k, n) = (k, l) because k < p. ✓

**Möbius inversion.** Over j | (k, l):
* The congruence a ≡ −l′/k′ is unchanged.
* The k′ range becomes [K/j, 2K/j), with cap p/(Hj²).
* The nonzero-frequency cost is p^(o(1))(K/j + p/(HKj)), so summing over j costs a logarithm.
* The zero mode is Σ_j μ(j)·[(log 2)/(Hj²) + O(1/(HjK) + K/(jp))] = (6/π²)(log 2)/H + power-saving error.
* Subintervals (end blocks) work with their logarithmic width. ✓

**Total.** Summing H ≤ L (log L) and the dyadic K in [p^x, p^y] ((y−x)L/log 2 blocks of log 2 each) gives
(6/π²)(y−x)·L log L.
* For a signed μ of mass 1 the same argument applies: only linearity and |μ̂| or dictionary bounds are used.
* The band conditions θ < x < y < 1−θ (Fourier) and θ < x < y < 1/2−θ (dictionary) are exactly the triangle
  conditions. ✓

**Consequences.**
* *The signed-minorant statement.* Here S⁎ ≥ 0, μ⁺ is bounded and supported where S⁎ = o(L log L), and the μ⁻ part is
  nonpositive. So Σ μS⁎ ≤ o(L log L), contradicting (41). The scope exclusions (unbounded positive mass; cancellation
  inside the shifted products) are stated. ✓
* *Bearing on deep endpoints.* Protecting the band up to p^(1/2−δ) at o(L log L) mean cost needs Fourier exponent
  θ ≥ 1/2 − δ, or dictionary exponent ≥ min(1/4, 1/2 − δ), since otherwise a band (θ, ·) of positive width survives.
  This is correct and correctly scoped: it excludes only the absolute-coefficient route through (34).

## 5. §16.2: question (42) and its sufficiency

**G⁺.** For the claim "every hit of G before translation gives a hit of G⁺", G⁺ must contain G_int + [1, N].
* Then |G⁺|/p ≤ |G| + N·#intervals/p = |G| + O(p^(δ + 1 − 2δ − 1)) = |G| + O(p^(−δ)). ✓
* (Optional O1: write G⁺ = G_int + [1, N] explicitly.)

**Sufficiency.**
* *One-sided bound on Z_w.* Write each nonnegative model weight w (bounded by an absolute constant) by layer cake as
  ∫ 1[w_j ≥ λ] dλ.
  * Superlevel sets J with |J| ≥ B^(1−ρ) satisfy, by (42), E_{a∈S} |J|⁻¹·Σ_J g(a+j) ≤ O(B^(−ρ)).
  * Smaller sets cost ≤ |J|/B ≤ B^(−ρ) trivially.
  * Hence E_{a∈S} Z_w(a) ≪ B^(−ρ) for every S with |S| ≥ p/B^3.5. This is a one-sided bound.
* *Exceptional set.* Taking S = {Z_w > B^(−ρ/2)} shows |S| < p/B^3.5 for large p.
* *Union over the net.* O(B^3.2) models give an exceptional proportion O(B^(−.3)).
* *Assembly.* In the §15.2 upper-cover assembly only an **upper** bound on the centred term is needed. The
  non-exceptional a cost p·B^(−ρ/2); the exceptional a cost O(p·B^(−.3)), since W ≤ 1.
* *Conclusion.* Central (29) follows with 2d < σρ/2, and also 2d < .3σ, which is implied since ρ < 1/10. ✓
* No eighth moment and no two-sided bound are needed, as claimed.

**Loss.** §1 mixing gives error p^(−c)·√(|G⁺|/|S|) ≈ p^(−c)·B^1.75·|G|^(1/2). Even an operator saving B^(−1/2) leaves
B^1.25 against the required B^(−ρ). Termwise Weil is excluded by (36)/(41). Correct. The note explicitly calls (42) a
question that may be stronger than needed.

## 6. Recommended / optional changes

* **W1 (recommended, precision).** In §16.1 the definition of S⁎ reads "sum over **even** ordinary digits c of a/p".
  Change it to "**even-index** ordinary digits". The parity of c is irrelevant; the dictionary is by upper convergents
  (odd index, hence the next digit is even-indexed).
  * Older uses of "even digit" in §2 (line 38) and §5 ("a rare large even digit") are clear from context, but could be
    unified for consistency (optional).
  * This is a wording issue only. All proofs use the index convention.
* **O1.** In §16.2, define G⁺ = {b + t : b/p ∈ G, 1 ≤ t ≤ N} explicitly.
* **O2.** In (37)/(41), state that the o(1) in ‖μ̂‖₁ ≤ p^(θ+o(1)) is uniform in the summation range. It is absorbed
  because all errors are power savings on the triangle shrunk by ε.
* **O3.** In the "Bearing" paragraph, add "for mean, not pointwise, protection". The text implies this already.

## 7. Not checked

* Effectivity.
* Exact constants (Weil for packets; divisor bound).
* Whether any G satisfies (42).
* Literature priority (the L² mean of HJ length is classical in spirit; no novelty claim is made).
* Lean.

## 8. Promotion

* §16 is NULL/BARRIER-SCOPED (method) and needs no STATUS change.
* FRONTIER §6/§7 could record two things:
  * (41) as the barrier: termwise-absolute Fourier and dictionary budgets cannot protect deep endpoints in mean;
  * (42) as an alternative sufficient one-sided distribution target next to §15.4's revised moment.
