# REVIEW_QUAD2 — second independent hostile audit of `notes/z110/QUAD.md`

Reviewed pin: `b7ef80100653fe63ff8df67a9ba9fcbff01671cf` (`notes/z110/QUAD.md`, 235 lines, §§0–8; the only path changed
since base `8167c131b`; ancestry verified; `git diff --check` clean; no scripts or data in the diff).
Reviewer: Claude (Opus-family), cross-lab to the Astra investigator. Audit window 20:51–21:02 UTC, 15 Dec 2026.
Independence: no other review, `.review` file, or author scratch was read. Inputs opened: the pinned note; statements of
`notes/z83/IE1_DECIDER.md` §10, `notes/z84/IE1_ALGO.md` §4, `notes/z79/IE1_BASE.md` §4; the Smith OCR lines 260–268, 560;
`STATUS.md` grep for the GRH label convention.

## Verdict
**ACCEPT, with two required scoping fixes (C1, C2) and no mathematical error found.** Every step of §§2–8 was
re-derived by hand from the statement, not just read; where the note is terse I reconstructed the missing lines and they
close (list in "Filled-in steps"). This is not a proof of ES and the note does not say it is. It is one reviewer's
paper check in about ten minutes of wall time: no Lean, no literature search, and the three internal inputs were checked for
*applicability of their statements*, not re-proved.

| § | claim | result of audit | confidence |
|---|---|---|---|
| 2 | transfer lemma (ordinary ideal `J`, `|A/J|≡n (h)`) | correct rel. z84 §4 LLL-in-U and Bézout | high |
| 3 | `U ⊢ n|Φ_m(z), (n,m)=1 ⇒ n≡1 (m)`, fixed m | correct | high |
| 4 | all-squares P: `P mod m` has odd order for all ordinary m; b infinite | correct, GRH-free | high |
| 5 | ray lemma (odd order of α modulo ordinary units) | correct | fairly high |
| 6 | tower lemma and its Consequence (no Leopoldt) | correct; no hidden Leopoldt or Galois assumption | fairly high |
| 7 | Stepanov lemma in `𝔽_{ℓ²}` | correct; small-N numerical falsification attempt found nothing | high |
| 8 | divisor of `P−1` coprime to M; a infinite | correct rel. §§2–7, z83 §10, and the GRH prime | high rel. inputs |

## What was attacked, and how
**§6 (main target).** Checked: (i) Kummer map `Ê(F_r) → H¹(G, ℤ₂(1)[X_r])` is injective (units that are `2^j`-th powers in
`F_r` are powers of units; left-exactness of lim), and the displayed cochain is a cocycle with G acting by `χ` times
permutation; (ii) dyadic triviality in `lim_k (O/2^k)^×{2}` is the same as triviality in `∏_{v|2} U_v^{(1)}`, hence
`ε_j` is a local `2^j`-th power and `d_r|D₂` is a coboundary at each level; lim¹ vanishes (finite groups);
(iii) `M_r^{D₂}=0`, so the normalisation is unique and the push-forwards are *equal*, not just cohomologous;
(iv) index set: conjugates of `A_r` are `ζ^i A_r`, restriction is reduction of i (uses `A_{r+1}²=t_rA_r` and compatible
ζ), action is `i ↦ κ(g)+χ(g)i` with κ compatible across levels; (v) cocycle identity for the measure gives
`c_m(gh)=c_m(g)+χ(g)Σ_k C(m,k)κ(g)^{m−k}χ(g)^k c_k(h)`, which reduces to the displayed formula exactly because *all*
lower moments vanish on *all* of G; (vi) `c₀=d₀=0` so `m≥1`; (vii) at odd ℓ: `c_m(φτφ⁻¹)=ℓ^{m+1}c_m(τ)` (computed from
the cocycle rule including `c_m(φ⁻¹)=−χ(φ)^{−(m+1)}c_m(φ)`) against `φτφ⁻¹=τ^ℓ` in tame inertia, so `c_m|I_ℓ=0` since
`m≥1`; (viii) the affine group `ℤ₂⋊ℤ₂×` is pro-2, a proper closed subgroup of a pro-2 group lies in an open index-2
subgroup, and none of `ℚ(i), ℚ(√2), ℚ(√−2)` splits at 2 (∞ allowed to ramify, correctly); so `ρ(G)=ρ(D₂)⊂{0}×ℤ₂×`;
(ix) moments determine a bounded `ℤ₂`-valued measure (Mahler; the note's Lucas argument is also fine).
Stress test tried: the argument never uses that `η_r` are units except through `c₀=0` and dyadic triviality, so it
"proves" the same for arbitrary norm-coherent classes in `F_r^×`-hat with trivial norm to ℚ. I tested this against
norm-coherent families of prime ideals over odd ℓ: Frobenius acts on `lim X_r=ℤ₂` by an affine map with one fixed
point, the only coherent integral divisor measures above ℓ are multiples of its Dirac mass, and these have `c₀≠0`.
No contradiction; the generalisation is consistent, and the role of `m≥1` (`ℓ^{m+1}≠ℓ`) is exactly right.
Consequence paragraph: the sets `C_r` of matching `η` are nonempty (§5, needs `r≥1`), closed, norm-stable (norm commutes
with reduction mod h of `O⊗R`), each element is dyadically trivial; `η₀:=N(η₁)` is dyadically trivial; compactness gives
a coherent sequence; tower lemma gives `1∈C_r`. Correct.

**§5.** Checked rank `d−1` argument for `S/αS=k`; injectivity of `A→k`; extension to L through quadratic steps;
(5.1) by localisation (T is f.g. projective over the possibly non-Noetherian S, so locally free; unit-entry argument is
valid in a local ring); size bound `|σ(d_I)|=O(P^{1/d})` and the *lower* bound on `|σ(α)|` from balance; ordinariness of
`c_I`; generation of D; `B'=λB` and `d'_I=N(λ)d_I`; `β∈F`, `(β)D=` determinant ideal of J', so `N_{L/F}J'=(β)`;
`β≡α mod hS` using invertibility of D; J' prime to h because `|det B'|≡±P` and P is a unit mod h; Artin map kills
relative norms; `Gal(L/F)≅Cl_h{2}`. Correct. The all-squares hypothesis is used only to embed L in k.

**§8.** Checked the `IE₁` proof of the alternative search (needs `LE₁`, i.e. `IE₁≡IU₁`; fine with parameters), that the
transferred sentence is `∀E₁` for fixed (M,N) with witnesses `≤b`, the valuation argument (`v_q(ρ)∈{0,1}` from the
exponent ranges), irreducibility of `X^N+a_r` from primality of P, `N(α_r)=P`, balance, the relative norm identity,
`α_r≡1 mod 2^k`, the passage to residue fields above ℓ, `ℓ∤P−1`, and the GRH estimate (main term `N^{5/4}` against error
`N^{9/8}log²N`). Also the final deduction for Smith's `a` (a divisor of `ab` coprime to the ordinary `a` divides b by
Bézout). Correct.

**§7.** Re-derived `f(u)=(u−v)/(u(1−vu))`, `f^M=1`, degree-`≤2t` multipliers of `Δ^t`, the count `D(A+D)` of conditions,
the Vandermonde bound `AB−1` at `v` and the need for `AB≤M`, the degree bound and all listed inequalities for
`M≍N^{5/4}`. The threshold "sufficiently large" is real (`ABC>2D²` needs roughly `N^{1/4}>200`) and is not quantified;
harmless. *Numerical falsification attempt* (independent code, scratch only, `RQUAD2-scratch/s7.py`): for
`N=4,…,64` and up to three primes `ℓ≡−1 (2N)` in `[N^{9/4},2N^{9/4}]` each (13 primes), every `w∈𝔽_ℓ×` has a root with
`1−x` zero or of even order (0 exceptions among all w). This is evidence at sizes below the lemma's range, not coverage.

**§§2–4.** Checked positivity of the norm via the real closure, `N(a)≥n`, the Gram–Schmidt sandwich, ordinariness of
`S_j`, the Smith-normal-form lift, sign via the commutant, the free action of `ζ_m`, and the Frobenius argument in §4.
Cross-check with Smith p. 429: he records `3|a` and `a≡0,3 (5)`; §4 gives `P≡1 (5)`, i.e. `5|a`, which is stronger and
consistent. The §2 "sign variant" is unused; I only checked it for plausibility.

## Required fixes
* **C1 (label and STATUS-delta scoping).** Only §8 (the coprime divisor; `a` infinite) depends on GRH. §§2–7, the
  fixed-order theorem, and "b infinite" do not. The §0 label and the STATUS delta currently attach GRH to "both are
  infinite". Split them, and use the campaign's wording from `STATUS.md` ("rel. Lean-checked Dirichlet GRH, unrefereed;
  deduction not formalised", `notes/z84/LIT_SCOUT.md` §2) rather than bare "Dirichlet GRH". The exact hypothesis used is
  weaker and should be stated: for infinitely many r there is a prime `ℓ≡−1 (2^{r+1})` in `[2^{9r/4},2^{1+9r/4}]`.
* **C2 (internal inputs must be named in the label).** In U the result rests on three results with internal review only:
  z84 §4 (existence of an LLL basis in fixed rank, used in §§2–8), z79 §4 (Bézout by a rule application), z83 §10
  (`∀E₁` conservation, used for the §8 search). Their statements fit the uses made of them; I did not re-audit their
  proofs. "PROVED rel. the inputs below" should say that these are internal. For models of `IE₁` (Smith's own setting)
  conservation is not needed; only z84 §4 remains internal. Worth one sentence.

## Non-blocking concerns
* **C3 (priority and the Smith attribution).** The OCR matches the note's description of Smith's setting (`q=ab+1`,
  `Pow(2,b)`, "at least one of a, b must be infinite … both?"), and the note's reading of Q5.3 as a statement about
  `m−1=2^r s` is an interpretation, flagged as such. The original PDF and all later literature are unchecked, so
  "answers Smith's question" stays *priority unchecked* until a literature pass; AGENTS §3 asks for that before RECORD.
* **C4 (novelty of the tower lemma).** It is a weak-Leopoldt-type statement, and the Galois closure of the tower
  contains the cyclotomic `ℤ₂`-extension, where such vanishing is classical. It may be a corollary of known Iwasawa
  theory. The note claims no priority and invokes no Leopoldt theorem; both statements are accurate. Keep it so.
* **C5 (placement).** The delta proposes STATUS §2 (targets). A theorem belongs in §1 if promoted. Orchestrator's call.
* **C6 (§1 is not audited here).** The sentence that an all-squares prime in a U-model would refute `IE₁ ⊢ ES` leans on
  z108/z109; it is context, not used in §§2–8, and I did not check it.

## Filled-in steps (no error, but the note should say them)
1. §5: `T/J≅S/αS` *as S-modules* because the extension of `F→k` to L restricts to the canonical `S→S/αS`.
2. §5: J' is prime to h (needed for the Artin map), and `Gal(L/F)≅Cl_h{2}` is what turns "trivial Artin symbol" into
   "odd order".
3. §6: the displayed moment recursion holds only because the lower moments vanish identically on G; say so.
4. §6 Consequence: `η₀=N(η₁)` inherits dyadic triviality because norms commute with completion.
5. §8: the `IE₁` step is `LE₁` with the parameter b; the transferred sentence is `∀E₁` for each fixed (M,N).

## Reviewer's side remark (original, unverified, needs its own review if used)
The §7 count seems to need only `AB≤M`, `ABC>D(A+D)`, `A+BN+2CM<DN`, `A≤N`. With `A=D`, `B≈D/4`, `C≈9` these look
satisfiable whenever `M<cN²`, i.e. for any prime `ℓ≡−1 (2N)` up to about `cN³`, not just in the `N^{9/4}` window. If
that is right, §8 needs a Linnik exponent below 3 for moduli `2^k`, which is in the range of the unconditional
prime-power-modulus theorems (Gallagher 1972, already used in STATUS under "rel. Gallagher"), and GRH could be dropped.
I did not verify the literature statement or redo the inequalities with care. This is a lead, not a finding.

## Coverage statement
Independent: all of §§2–8 by hand; §7 numerics by my own script. Statement-level only: z83 §10, z84 §4, z79 §4.
Not covered: §1's ES link, the unused sign variant in depth, Smith's original PDF, any literature after 1993, Lean.
