# Opus hostile cross-lab supplement review: z104 COMPLEMENT R2a (bfd511349..2f48e90ca)

Reviewer: Claude Opus (author Astra). Scope:
- `git diff bfd511349 2f48e90ca`: the §0 relabel, the R1c edits, the new §§13–16, and
  `scripts/z104_complement_exact.py`;
- the GRH labelling convention in STATUS.

Priority was given to the written proofs of §§14–15.

**Verdict.** No mathematical error found. §13 (central-divisor price), the §14 theorem (density-zero exact target for
Q ≤ (log X)^{o(1)}, saving δ = .08607…), the §15 bounds (2 and 3/2 log-powers), §15.1 (profile and root-entropy test),
and the §16 examples are all correct as scoped. No required fixes.

- The §12 typo is corrected (QWP ≡ p+2L₀ mod 16 ✓).
- R1c optional edits applied: dimension 3 noted, O(a) values of b noted, §11 label split ✓.
- The proposed triage BARRIER-SCOPED for §§14–15 is appropriate. It is a no-go for the §12 exact-row method class with
  small Q, not a statement about ES.
- No CLAIMED content.

## 1. §13 (exact cost)

* **Identity (11).** (2QK−p)² − 4Q²z² = 4Q²K² − 4QpK + p² − 4Q²z² = p² + 4QΔ, with Δ = QK² − pK − Qz² ✓.
* **Recovery.** K = (d+d′+2p)/(4Q) and z = (d′−d)/(4Q) ✓. The fixed-p count of rows is ≤ Σ_{Q≤log^A p} τ(p²+4Q) = p^{o(1)} ✓.
* **Survivor sum.** Σ_W 2^{ω(W)}/W² converges, giving p^{.975+o(1)} ✓.
* **Window argument.** With window cQ²W/p: Δ < c′QW < 8QW together with Δ ≡ 1 forces Δ = 1 ✓. The formal main term
  is c/(8W·φ(16Q)·log p) ✓. This agrees with my R1c §6 price assessment.

## 2. §14 audit

**Setup.**
* H = [QK, Qz; Qz, QK−p] has det Q·Δ = Q, trace 2QK−p ≤ 3p, and p = A−C ✓.
* The central factorization (A+C−2B)(A+C+2B) = p²+4Q ✓. The interval p ≤ QK ≤ 2p forces both factors to be ≍ p
  (e.g. d/p ≈ .44 in the large example). This is exactly what makes the Ford-type two-population phenomenon available.

**Reduced forms.** First coefficient ≤ √(4Q/3), and the root count of b² ≡ −Q (mod a) is ≤ 4·2^{ω(a)}. Primes ℓ | Q
cannot divide a to the second power, since Q is squarefree ✓. That gives O(√Q·log 2Q) forms ✓.

**(14), orbit count.**
* With R = Q^{−1/4}F^{1/2} ∈ SL₂(ℝ), ‖Rg‖²_F = tr(H)/√Q = 2cosh d(R⁻¹i, gi) ✓.
* Two smoothed centres plus a radius-2 enlargement give a majorant ✓. Periodizing over g₀Γ(M) gives the main term
  V_F/|SL₂(ℤ/M)|. That term is independent of M apart from the index ✓.
* Spectral side: ‖P_M k‖₂² ≤ ‖k‖₁·(level-one multiplicity), which is Q^{O(1)} at R⁻¹i and uniform in M ✓.
  Selberg's λ₁ ≥ 3/16 holds for every congruence group, so the disk multiplier on the orthogonal complement (continuous
  spectrum included) is ≪ (1+r)e^{3r/4}, with e^r ≍ X/√Q. Hence the error is X^{3/4+o(1)} per class, uniform in M ✓.
  This is standard; the uniformity in M, which §15 needs, is correctly argued.

**High tail.**
* Σ_{j≤k} C(Z,j)(b−1)^j ≥ Σ_{j≤k} C(k,j)(b−1)^j = b^k ✓.
* Moduli satisfy y^{bλ} = X^{b/λ} = X^{o(1)} ✓. Brun–Titchmarsh with root counts 1+χ(ℓ) gives the Euler product
  exp((b−1)λ+o(λ)) ✓.
* Net exponent −(b log b − b + 1) ✓, and the sum over Q costs (log X)^γ ✓.
* Uniformity of Σ(1+χ)/ℓ = λ+o(λ) for conductor ≤ 4log^A X: split at exp((log X)^ε), with Siegel–Walfisz above
  (modulus ≤ (log x)^{A/ε}) ✓.

**Low tail.**
* At ℓ | Q: rank-one F, and the null-line proportion is (ℓ−1)/(ℓ²−1) = 1/(ℓ+1) ✓, so the Q-condition costs ≤ 1/Q ✓.
* At ℓ ∤ 2Q:
  - SL₂ is transitive on det-Q forms, since O(F) contains a det −1 element; the orbit has size
    |SL₂|/|SO(F)| = ℓ(ℓ+χ) ✓;
  - the direct count gives (ℓ−1−χ)(ℓ−1) + (1+χ)(2ℓ−1) = ℓ(ℓ+χ) ✓;
  - the per-a count is ℓ−1 or 2ℓ−1 via uv = a²+4Q ✓;
  - so g_ℓ is as stated ✓, and Σg_ℓ = (3−2t)λ + o(λ).
* Bonferroni majorant for ∏(1−e_ℓ) with e_ℓ ∈ {0, 1−t, 1} ⊂ [0,1] at even order ✓. The tail is
  ≤ (e/20)^{100λ} ✓; moduli and classes are X^{o(1)} ✓.
* An actual row with p prime and Z < bλ has weight ≥ t^{bλ}, since ℓ ∤ p for ℓ ≤ y ✓.
* Saving 2 − 2t + b log t, which at t = b/2 gives 2 − b + b log(b/2) > 0 on (1,2), because the derivative log(b/2) is
  negative ✓.
* Balance: b log b − b + 1 = 2 − b + b log(b/2) gives b = 1/log 2, so δ = 1 − (1+log log 2)/log 2 = .086071 ✓ (the
  Erdős–Tenenbaum–Ford constant; optional: cite Ford 2008).

**Least nonresidue reduction.** Positive symbols at the first ⌈2A·λ⌉ odd primes have density 2^{−k} ≤ (log X)^{−1.38A},
by CRT and Brun–Titchmarsh with modulus X^{o(1)} ✓. The k-th odd prime is ≤ λ² ✓. With multipliers ≤ 35, Q stays
(log X)^{o(1)} ✓.

**Scope.** The theorem covers Q ≤ (log X)^{o(1)} (all such Q simultaneously) and γ < 2 log 2 − 1 for polylog ranges. It
does **not** cover the GRH range Q ≍ log²p, and the note says so ✓. Optional: write "log-power saving" instead of
"power saving" in "every γ < 2 log 2−1 works for some power saving".

## 3. §15 audit

**Root costs.**
* A ≡ 0 (mod ℓ) means the first column is isotropic. Each root corresponds to one null line and gives ℓ values of C
  among ℓ(ℓ+1) matrices ✓.
* Hensel lift of the null line: one linear condition per step, since Fe₁ ≢ 0 ✓. B lifts uniquely ✓.
* So the cost is ρ(W)/W ✓.

**Sieve and main term.**
* Deletion density (2+χ)/ℓ: ℓ(1+χ) matrices with A = 0, plus ℓ−1 with A = C, minus an overlap of ≤ 2 ✓.
* With L prime (C = 2L), the extra deletion (1+χ)/ℓ gives 3+2χ ✓.
* ℓ ∤ A is forced for ℓ ≤ y, ℓ ∤ 2QW, because P ≫ X^{.97} is prime ✓.
* Main term X·log(2Q)·ρ(W)/(QW·(log X)^{2+j}) ✓.

**Weights.**
* ρ ≤ 1*χ: split primes give j+1 ≥ 2; inert primes give ≥ 0 ✓.
* Band sums ≪ log(2Q): even the trivial bound on Σχ(d){B/d} suffices ✓.
* Sum over primes W gives ≈ λ = (log X)^{o(1)} ✓. All W gives (log X)^{1+o(1)} ✓.
* A single root gives exp(Σ_{split}1/ℓ) = (log X)^{1/2} ✓.

**Errors.** Moduli are ≤ X^{.02+o(1)} with ≤ X^{.06} classes; summed over W this is X^{.83+o(1)} ✓.

Both bullets follow ✓. The caveat "does not preclude a row for each hard prime with unrestricted Q, W, roots and
composite L" is correct and necessary.

## 4. §15.1 audit

* **Profile (15).** The Z part is the §14 low tail at b = 2−ε (Q harmonic) ✓. The ω(W) part uses the t^{ω(W)} weighted
  Euler product (log X)^{t+o(1)} and saves 1 − t + t log t at t = 1±ε ✓.
* **Prediction test.** Conditional uniformity of B mod W given (A/W mod W, C mod W², residues mod QM):
  - Lifting the first column changes A/W by 2uᵀFv₁, which is surjective because Fv₁ ≢ 0, and leaves B mod W unchanged ✓.
  - The shear v₂ → v₂ + jv₁ fixes A and B mod W, and permutes C mod W², since
    C(j) − C(j′) = (j−j′)(2B+(j+j′)A) and 2B is a unit ✓.
  - The two null lines give the two roots ±b. Equal proportions follow from §15 ✓.
  - Typical ρ(W) = 2^{ω(W)} ≥ (log X)^{(1−ε)log 2}, so a menu of size (log X)^{log 2−η} covers a fraction
    (log X)^{−η+ε log 2} ✓.
  - Errors X^{.92+o(1)} ✓.
* **Scope.** The note's caveats are accurate: the list may not depend on the whole of P or p, M may not be chosen after
  seeing the input, and the argument is residue counting in the majorant, not independence at p.

## 5. Examples and replays (total ≈ 2 s)

* **Author script** (0.17 s) reproduces everything:
  - large hit P = 79766443076872510565357, z = 93113484765311642117945, L = 3568781098100191306122253;
  - misses at 3361, 5569, 9601, 35809 on the positive side;
  - hits at 169369 (Q = 53, P = 3671, z = 1321) and 1099249 (Q = 17, P = 76031, z = 29401);
  - signed control at 35809.
* **Independent sympy check** of the large example:
  - p and P are prime (sympy BPSW, independent of the Lucas certificates); p ≡ 121 (mod 840);
  - Q = 197 ≡ 1 (mod 4) with (Q/p) = −1 and (−Q/P) = 1;
  - 3^48 ≤ P < 3^48+10^6 and P ≡ 5 (mod 8);
  - L/p = .0892 ∈ (1/16, 1/10); Δ = 1; z ≡ 1 (mod 8) and z ≡ 2 (mod 3) = z₀;
  - 4/p equals the triple exactly (Fraction);
  - the fixed-p pivot identity (d+p)² + 4Q = 4QKd holds, with d/p ≈ .44.
  The W ≤ p^{.02} hypothesis holds (p^{.02} ≈ 3.25). The three small examples are also verified exactly, and the least
  nonresidues are 11, 11 and 13 ✓.
* **Stronger independent miss check.** For all odd squarefree Q ≤ 160 with Q ≡ 1 (mod 4) and (Q/p) = −1, I took every
  divisor d ≤ √(p²+4Q) and dropped both z ≡ 1 (mod 8) and primality of K. Even then there is **no** integral row with L
  in (p/16, p/10) at 3361, 5569, 9601 or 35809. The note's misses can be stated in that stronger form (optional).

## 6. Optional edits

1. §14: "power saving" should read "log-power saving". Optionally cite Ford (2008) for δ = .08607.
2. §16: strengthen the small misses as in §5 (no row in the L-interval at all, any z mod 8, any K, Q ≤ 160).
3. §15 bullet (i): "all primes" means W ranging over all primes ≤ p^{.02}. Say so explicitly.

## 7. Not checked

* The spectral inputs were taken as standard and not re-derived in detail: Selberg 3/16 for Γ(M), the radial
  multiplier bound, the L²-norm multiplicity bound, and the area-index normalization. I checked their use and the
  M-uniformity only.
* No literature/priority search beyond recognizing the Ford constant.
* No numerical test of the asymptotic densities in §§14–15.
