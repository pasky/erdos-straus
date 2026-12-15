# REVIEW_QUAD2 — second independent hostile audit of `notes/z110/QUAD.md`

**Current pin: `6b4eaf5c74fc97118429c9f15b13c6cf11269acd` (§§0–9). Verdict: ACCEPT; no mathematical error found; no
required fixes outstanding.** Coverage of this report is cumulative: round 1 covered
`b7ef80100653fe63ff8df67a9ba9fcbff01671cf` §§0–8 in full; round 2 covered the full delta to
`20d55a6db10bf2255ae765f1823499429367b81b` (§7 window, Chang input, §9); round 3 covers the delta
`20d55a6db10bf2255ae765f1823499429367b81b..6b4eaf5c74fc97118429c9f15b13c6cf11269acd`. Each delta touches only
`notes/z110/QUAD.md`; ancestry verified and `git diff --check` clean at every pin.
Reviewer: Claude (Opus-family), cross-lab to the Astra investigator. No other review of QUAD was read in any round.

## Round 3 — clarification pin `6b4eaf5c7` (21:16–21:17 UTC, 15 Dec 2026)

**Coverage line.** Independent hand check of the whole delta from `20d55a6db` (one commit, 3 lines changed: §0 Review
line, one sentence of the tower-lemma statement, the Chang paragraph of §8). Nothing else in the note changed, so
rounds 1–2 stand for the rest. **Verdict at `6b4eaf5c74fc97118429c9f15b13c6cf11269acd`: ACCEPT.**

* **R1 resolved.** §8 now takes `q=2N∏_{3≤p≤√log N}p` as the modulus throughout. Checked again on the new text:
  `2N|q`, so `ℓ≡−1 (q)` gives `ℓ≡−1 (2N)`; `(−1,q)=1`; `log q=log N+O(√log N)`, so `q=N^{1+o(1)}` and
  `q^{12/5+o(1)}≤N^{49/20}` for large N; `max_{p|q}log p≤max(log 2,½ log log N)=o(log q)`, which is Chang's stated
  hypothesis; `log rad(q)=θ(√log N)≍√log N` (Chebyshev suffices), so the printed `log log rad(q)` of Theorem 10 is
  positive and growing; `ℓ≥q−1≥2N−1>M`. The stated reason for padding is accurate. The §0 "exact prime input"
  sentence and the §9 power-class corollary are unaffected.
* **R2 resolved** ("author's preprint" stated). **R3 resolved** ("Recall that `Ê(ℚ)={±1}`"). **R4 resolved**, with one
  caveat: the Review line now says "both through §9 at `20d55a6db`". I can vouch only for this report; I have not read
  the other one. After this round this report covers `6b4eaf5c7`, and the line may say so.
* **Residual, all non-blocking and unchanged:** priority and the Smith attribution unchecked; the tower lemma may follow
  from known weak-Leopoldt results (no priority claimed); STATUS §2 versus §1 placement; §1's ES link unaudited; internal
  inputs z79 §4, z84 §4, z83 §10 checked at statement level only; the proofs inside Chang's paper, its journal version,
  Wilmers' original and Lean are not covered.

## Round 2 — recheck at `20d55a6db` (21:05–21:11 UTC, 15 Dec 2026)

**What changed and what I checked**
* **§7 widened window** (`ℓ≡−1 (2N)`, `ℓ≤N^{49/20}`, no lower bound). Correct.
  * `M<N/3`: f is a genuine degree-2 rational function when `v²≠1` (numerator and denominator coprime since `1−v²≠0`),
    so fibres have size ≤2 and N inputs cannot land in ≤M values. Correct.
  * `M≥N/3`: with the unchanged `D=A=⌊√N⌋`, `B=⌊D/5⌋`, `C=⌊DN/(10M)⌋` and `M≤2N^{29/20}` I re-derived `C≫N^{1/20}`,
    `ABC>2D²` once `C≥11`, `AB≤N/5<M`, `A+BN<ℓ` (as `ℓ≥N²/3−1`), `A+BN+2CM≤A+2DN/5<DN`. The rest of the Stepanov
    argument does not depend on the window. The onset is now very large (`N^{1/20}≳220`); nothing effective is claimed.
  * Numerics (own script, `RQUAD2-scratch/s7b.py`): for `N=2,…,128`, **all** 188 primes `ℓ≡−1 (2N)`, `ℓ≤N^{49/20}`,
    all `w`: no exception. Below the lemma's range, so suggestive only.
* **§8 prime input: Chang Corollary 11 replaces GRH.** I read the archived source directly (lines 118–164, 3140–3340).
  * Statement as printed: "Assume q satisfies that log p = o(log q) for any p|q. If (a,q)=1, then there is a prime
    P≡a (mod q) such that P<q^{12/5+o(1)}." For `q=2N=2^{r+1}`, `a=−1` the hypothesis holds literally, and
    `(2N)^{12/5+o(1)}≤N^{49/20}` for large N. No squarefreeness is assumed; a possible Siegel zero is handled inside the
    proof (Heath-Brown case split), so there is no exceptional-zero caveat. `ℓ≥2N−1>M`. The deduction in §8 is correct.
  * **R1 (recommended fix, not blocking).** The corollary is derived from Theorem 10, whose printed region contains the
    factor `log log q′` with `q′=rad(q)`. At `q′=2` this is negative, so Theorem 10 *as printed* is vacuous for pure
    powers of 2. This looks like a misprint for `log log q` (Theorem 5 (0.3), Corollary 9 (8.2) and (8.5) all have
    `log log q`), and with (8.5) the proof does go through at `P=2`, but only with the borderline saving
    `x^{−cη}=(log q)^{−c}`. The note's fallback modulus `q̃=2N·∏_{3≤p≤√log N}p` avoids both points: `rad(q̃)→∞`,
    `log P≍log log q̃`, and Theorem 10 then gives `θ log q̃≥(log q̃)^{c}`. I checked the fallback: `(−1,q̃)=1`,
    `q̃=N^{1+o(1)}`, `ℓ≡−1 (q̃)` implies `ℓ≡−1 (2N)`, `ℓ<N^{12/5+o(1)}≤N^{49/20}`, `ℓ≥q̃−1>M`. **Make the padded modulus
    the primary route and say why** (one sentence); keep the direct `q=2N` reading as the remark.
  * R2 (minor). The archived file is the author's preprint PDF. Cite the journal version as well (J. Anal. Math., 2014,
    from my memory; not verifiable offline) or say "preprint". The internal audit cited in §8 was written for a different
    application (moduli with `log P≍log log q`); it supports the padded route, not the pure power of 2.
* **§9 nonstandard prime in IE₁.** Correct. `D=gcd(P−1,H!)≤H!` lies in the PA cut C; every ordinary prime divides `H!`
  in C; the largest prime divisor of D in C is prime in the model and divides `P−1`, so is ordinary; hence all prime
  divisors of `P−1` are bounded by it; §8 with M their product gives a divisor whose least divisor >1 (by `LE₁`) is a
  prime outside the set. The prime divides a because it is odd and prime in a Bézout domain. Wilmers' theorem is used as
  reported by D'Aquino 1997 (local OCR line 286: "any nonstandard model of IE₁ has a nonstandard initial segment which
  is a model of PA"); the original was not seen, and the note says "as reported". Fine.
* **§9 power-class version.** Correct. With exponents reduced below N the valuation argument still gives
  `v_q(s_r/s_{r+1}²)∈{0,1}`, so the tower relations, irreducibility, balance, dyadic triviality and §§6–7 apply to any
  window prime not dividing `P−1`.
* **§0 and scope edits.** Round-1 C1 is resolved (GRH removed; "b infinite" and "a infinite" now carry separate
  dependencies). Round-1 C2 is resolved (z79 §4, z84 §4, z83 §10 named in the label; "in IE₁ the transfer is
  unnecessary" added). The new §8 scope sentence (a U-consequence for each fixed M by completeness, not claimed `∀E₁`)
  is accurate. The tower-lemma hypothesis is now stated precisely; "In particular `Ê(ℚ)={±1}`" is a remark, not a
  consequence (R3, wording).
* R4. §0 "second review through §8" can now read "through §9 at `20d55a6db`".

**Still open from round 1 (unchanged, non-blocking):** priority and the Smith attribution unchecked (C3); the tower
lemma may follow from known weak-Leopoldt results, no priority claimed (C4); STATUS §2 versus §1 placement (C5); §1's
ES link unaudited (C6). My round-1 side remark on a wider Stepanov range is superseded by the author's own widening.

**Coverage, round 2.** Independent: the whole delta by hand; Chang's statement and its derivation chain read in the
archived source; Wilmers as reported in the local D'Aquino OCR; §7 numerics by my own script. Not covered: the proofs
inside Chang's paper, the published version of Chang, Wilmers' original, Lean, literature for priority.

---

# Round 1 — audit at `b7ef80100653fe63ff8df67a9ba9fcbff01671cf` (§§0–8)

Reviewed pin: `b7ef80100653fe63ff8df67a9ba9fcbff01671cf` (`notes/z110/QUAD.md`, 235 lines, §§0–8; the only path changed
since base `8167c131b`; ancestry verified; `git diff --check` clean; no scripts or data in the diff).
Audit window 20:51–21:02 UTC, 15 Dec 2026. Inputs opened: the pinned note; statements of
`notes/z83/IE1_DECIDER.md` §10, `notes/z84/IE1_ALGO.md` §4, `notes/z79/IE1_BASE.md` §4; the Smith OCR lines 260–268, 560;
`STATUS.md` grep for the GRH label convention.

## Verdict (round 1)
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

## Required fixes (round 1; both resolved at `20d55a6db`)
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
