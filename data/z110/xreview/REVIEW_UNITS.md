# REVIEW_UNITS — independent hostile audit of `notes/z110/UNITS.md`

Reviewer: RUNITS (Claude; other lab than the author, Astra). Date: 15 Dec 2026, 21:02–21:10 UTC. One scoped audit.
Reviewed pin: `6224c10b2d234250209679dd952ef1d51caf7e55` (`campaign/z110-units`; parent `8167c131b`, one file, +138 lines, no scripts or data).
Dependencies read at the pins in `UNITS.ready`: `5a54c535f:notes/z110/HOLZER.md` §1, `03abc1e43:notes/z110/BRAUER.md` §7; on main `notes/z83/IE1_DECIDER.md` §10, `notes/z79/IE1_BASE.md` §4, `notes/z84/IE1_ALGO.md` §4, §4.1; archived Smith 1993 §§5–6.
No other reviewer's report was read.

## Verdict

**ACCEPT-WITH-FIXES.** I found no mathematical error and no MUST fix in §§1–5. All fixes are SHOULD (exposition, pins, labelling).

**Flag for the director and the user.** The note establishes, if it stands, `U ⊢ FLT_l` for every fixed regular odd prime `l`, in particular `IE₁ ⊢ FLT₃`. That is an affirmative answer to Smith 1993 Question 5.5 as posed, and to Question 5.6 for regular exponents (already in `IE₁`). This is a weak-arithmetic decision of a published open question, not an ES result. Treat it as **CLAIMED** until a second cross-lab audit and a check of the post-1993 literature; the note itself makes no priority claim and checked no later literature, and neither did I (no external actions).

## Coverage

| Item | What I did | Kind |
|---|---|---|
| §1 determinant `D(I)`, small vectors (1), small-index ideals, unit balancing, rigidity (2), pair balancing | re-derived every step line by line | independent proof audit |
| §2 coprime products, primary units | re-derived; re-proved unramifiedness at λ from the displayed polynomial | independent proof audit |
| §3 first case (`l=3` mod 9; `l≥5` four-term relation) | re-derived, all cases of `r` enumerated | independent proof audit |
| §4 one descent step, identity `B_1+ζB_{−1}=(1+ζ)B_0`, bound (4) | re-derived, including the constant `(2^(l+1))^d/l²` | independent proof audit |
| §5 rule application | checked the formula class, base, step, endpoint and box uniformity against the exact rule `IR` of `IE1_DECIDER` §10 | independent proof audit |
| `HOLZER` §1 box principle | re-read the proof; checked it applies to arbitrary invertible `M` over `K` in an arbitrary signed U-model | applicability, plus a read-through of the proof |
| `BRAUER` §7 integral closure | re-derived `E` is a field and `B` is the integral closure by a shorter route (reduce coordinates mod δ, the difference is in `B`) | independent |
| `IE1_ALGO` §4, §4.1; `IE1_BASE` §4 | read the statements used (fixed-rank Gram LLL, Bézout and division are theorems of `U`); not re-audited | statement check only |
| Ordinary cyclotomic facts | `D/RUNITS-scratch/chk.py`, exact integer arithmetic in `ℤ[λ]`, not committed | independent computation |

Computation (independent engine, about 1 s): for `l=3,5,7`, over units `±ζ^a ∏(1+ζ^j)^{e_j}` with `|e_j|≤10` (`l=5`, 210 units) and `|e_j|≤4` (`l=7`, 1134 units), "congruent to `c^l` mod `λ^l` for some `c∈{1..l−1}`" coincides with "is an `l`-th power", 0 mismatches; `N(1+ζ)=1`; `C(l,k)λ^k` has λ-valuation exactly `l` at `k=1` and more than `l` for `2≤k≤l−1`. This tests only the ordinary inputs of §2, not the base change.

Not covered: later literature and priority; the HOLZER and BRAUER review reports; a fresh audit of the z84 LLL loop and of `IE1_BASE` §4; anything outside the pin.

## What I checked and found correct

1. **Setting.** A signed U-model `R` is a discretely ordered Bézout domain, an integer part of `K`, with `R^×=±1` and `R/mR=ℤ/m` for ordinary `m`. `B=O⊗R` is free of rank `d` over `R`, is the integral closure of `R` in the field `E`, hence Prüfer. The `d` embeddings restrict to the ordinary ones, so the embedding matrix of the integral basis is ordinary and bounded elements have ordinary coordinates.
2. **`D(I)`.** A basis exists (finitely generated torsion-free over Bézout, rank `d` because `N(x)∈xB`). Multiplicativity holds locally over `R_m` because `B_m` is semilocal Prüfer, hence Bézout, and globally because `R^×=±1`.
3. **(1) and its lower bound.** The matrix has determinant an ordinary constant times `D(I)`; `HOLZER` §1 applies for arbitrary positive `t_σ∈K`. The lower bound uses `D(xI⁻¹)≥1`.
4. **Surjectivity of `Cl(O)→Pic(B)`.** `J=xI⁻¹` has `D(J)≤C^d`, an ordinary integer `m`, `mB⊆J`, and `B/mB=O/mO`.
5. **Unit balancing.** With targets `t^(1/h)`, `xB=J₀B` for one of finitely many ordinary ideals, and `u=x^h/δ`. The constants do not depend on `t` or on the model.
6. **(2).** Injectivity on classes by balancing the generator to an ordinary one and comparing modulo an ordinary `m`; both directions for units mod `k`-th powers. `|N(ε)|=1` gives product-one targets.
7. **§2.** `(b_j,t)^l=b_jB` checked at each maximal ideal of `B` (valuation rings). Primary units reduce to `O` through (2) and `B/λ^lB=O/λ^lO`; the ordinary Kummer argument is correct, and `L` is totally complex so there is no condition at infinity.
8. **§3.** Coprimality by normality; `λB∩R=lR`; pairwise comaximality of the factors; `u/ū` is bounded, ordinary, a root of unity and `≡1 mod λ`; the relation forces `r=1`; `3x≡0 mod l` is impossible for `l≥5`.
9. **§4.** Exactly one `B_j` vanishes mod λ; the `B_j` are pairwise comaximal and nonzero; `|N(w_0)|≤|N(z)|/l`; `η` is primary because `λ^l | w_0^l`; the new tuple satisfies every clause of (3). I get (4) with the stated constant. `H'≤T` follows from (4) and `T≥(2^(l+1))^d` without extracting roots in `R` (if `H'>T` then `H'^l>T²`). The indices `0,1,−1` are distinct for `l=3` too.
10. **§5.** The state formula is bounded existential with open matrix: coordinates in the fixed ring table, `ε` with its inverse, a compressed Bézout row, residue certificates at λ, `z≠0`, `|N(z)|+j≤D`, `H≤T`. The box is one ordinary polynomial in `D+T`, uniform over models, since every constant of §1 depends only on the fixed field data. Base and step are sentences true in every U-model, hence theorems of `U` by completeness; the step applies to any box state, normalised or not, and is vacuous for `j>D`. Instantiating the conclusion at `j=D` contradicts `z≠0`. Only the trivial inclusion `U⊆IE₁` is needed for the extension to `IE₁`, `IE₂`; conservation is not used.

## Attempts to break it

* **Unit balancing against known models.** For a real quadratic field it says units are multiplicatively dense up to a bounded factor in every U-model, so nonstandard U-models have nonstandard Pell solutions. This is consistent: `∃x,y≤3t+3 (x²−2y²=±1 ∧ x≥t)` has an open-arithmetic base and step, so it is a theorem of `U` by one rule application. Shepherdson-type IOpen models without such units are not U-models. No contradiction.
* **Non-well-founded descent.** The descent is not run externally; the counter is the positive element `|N(z)|` of `R` and the rule is applied once. I looked for a dependence of the box on `j` or on the previous state and found none.
* **Height drift.** A norm bound on `z` alone would not bound the state; `H` is controlled by (4) and is invariant under the rotations and unit multiplications used.
* **Orientation.** `x^l+y^l=εz^l` is kept on the same side throughout; `ε'=(1+ζ)u_0/u_1`; signs in `η≡−(w_1/w_{−1})^l` use `l` odd. Correct.
* **Scope.** Fixed ordinary `L`, `l`, `k`, `d` throughout; nothing uniform in a varying field, as the note says. No ES statement, no priority claim, F1–F4 table present.

## Issues (all SHOULD)

1. **Label the decision.** State explicitly that the result answers Smith Q5.5 affirmatively as posed and Q5.6 for regular exponents, mark it CLAIMED pending a second audit and a literature check, and keep it out of STATUS as an answered open question until the user has seen it. The STATUS delta in §0 omits the FLT statement; either add it with that caveat or say why it is omitted.
2. **Pin the dependencies.** `HOLZER.md` and `BRAUER.md` do not exist in the tree of the reviewed commit (its parent is the base). Cite `5a54c535f…` §1 and `03abc1e43…` §7, or the integration commit, in the Inputs paragraph.
3. **§3 wording.** (a) "it is `1 mod λ`" needs one line: conjugation fixes `λB` and acts trivially on `B/λB=𝔽_l`, so `ū≡u`. (b) The last sentence ("impossible since cubing is not needed here") is garbled; say `3x≡0 mod l` with `l≥5` gives `l|x`. (c) "with `w` a unit modulo λ" is not needed for the displayed congruence.
4. **§5 formula.** Write the invariant once in full: parameters `(D,T,` initial state and its certificates`)`; open guard including `T≥(2^(l+1))^d`; the level clause as `|N(z)|+j≤D`; signed coding as in `IE1_DECIDER` §10; bounds as terms in `D,T`. Say that the step is proved for every box state and that the first case and `l=3` first case use no rule. I verified each of these can be supplied.
5. **§1 small gaps.** Say that the lower bounds in (1) use `D(xI⁻¹)≥1` with `I⁻¹` finitely generated; that rigidity for a fractional ordinary ideal first scales by an ordinary integer; and that "ordinary constants" depend on `L`, the chosen integral basis and `h` only.
6. **Triage.** BARRIER-BROAD is a loose fit: this is a positive theorem of `U` that constrains countermodels, not an exclusion of a proof class. It matches the usage in HOLZER and BRAUER; the director should decide the class at export.
7. **Cosmetic.** The file has no trailing newline. `git diff --check` is clean.

## Residual risk

The whole note rests on one imported tool, the box principle of `HOLZER` §1 in every U-model, which in turn rests on fixed-rank Gram LLL in `U` (z84). I read both and found no fault, but I did not re-audit z84. For `l=3` only rank 2 is needed. A second independent audit should re-derive §1 and §5 without reading this report.
