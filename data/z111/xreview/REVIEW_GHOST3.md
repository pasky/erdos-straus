# REVIEW_GHOST3 — focused cross-lab hostile audit of `notes/z111/GHOST.md` §§8–12, §§16–17

Reviewer: GHOST3 (Claude). Author lane: GHOST (Astra). Internal review only; not externally refereed.
ES remains OPEN; nothing here is a statement about ES in ℕ or a decision of `IE₁ ⊢ ES`. None of the models is a model of U.

Assigned scope: geometric invariant maintenance of models 2 and 3 — uniform jets, coalescing/conjugate marks
(§16.1–16.2), separated pullbacks / protection / no-mixing (§12), the Galois-orbit version, the §11 frame/cover
transition and the dovetailing of §13 as far as it feeds §§9.1 and 11. The lemmas of §§1–7 (model 1) are **assumed**;
only their use is checked. §13.1–13.2 and §15 were read for shared inputs only. Models 4 (§§18–22) and 5 (§§23–29) are
**not** covered. No other review was read.

## Pins reviewed

| pin | author SHA | result for §§8–12, §§16–17 |
|---|---|---|
| R4 | `3ba5e7d5f8d5009eec80530c9e873c6ff5b4a52b` | no blocking defect; text repairs C1–C10 requested |
| R5 | `2d5ce1b0e091f43a1fdb07ca12dd07b457188aea` | §§8–17 byte-identical to R4 (only §0 `Review:` line); verdict carried |
| R5a | `a395c3d3be3560f693f7a9859b15c28fe668b8df` | C1–C7, C9, C10 closed, new text checked; **ACCEPT** for the assigned passages |
| main | `579f2e656eb8349e4399ba7ae8554b6cc10cc8fe` | §§8–12 and §§16–17 byte-identical to R5a; **ACCEPT** carried |
| main′ | `fa0f5710d5d817259ff666ce82740f4f50361bcd` | §§1–17 byte-identical to 579f2e656 except the §0 label line; **ACCEPT** carried |
| **final** (`GHOST.done`) | `fb0006bbcb3179caeffc7ea1675966a129fcbb49` | only §7 changed vs fa0f5710d (G10 lead, AXIS pointer); §§8–12, §§16–17 byte-identical to R5a; **ACCEPT**, no open request |

Earlier pins (`d775e5227`, `268587f9b`, `dc0ddc1c1`, `3320c4dcd`, `c4d752e26`) were not reviewed separately; §§8–12 and
§§16–17 were read in their R4 form and then by delta.

**Final verdict (author SHA `fb0006bbcb3179caeffc7ea1675966a129fcbb49`): ACCEPT for §§8–12 and §§16–17.** As far as
these passages go it is safe to promote model 3 with the label "PROVED rel. named inputs, internal review"; promotion
also needs §§1–5 (lemma proofs), §13 and §15 from the reports that cover them. Outstanding issues from this report:
none. Not covered: models 4–5, §29's Farey paragraph, the §7 G10 addendum, and items N1, N2, N4–N6 below. Details and
limitations are in the final entry of the log.

Coverage type: independent re-derivation by hand of each listed step (no shared engine; the proof is noncomputational).
One numerical replay of a shared input (local Hilbert symbols, below) — a sanity test, not a proof.
The chronological log follows (copied from the live review file).

## 02:41 UTC — first pass on pin R4 3ba5e7d5f8d5009eec80530c9e873c6ff5b4a52b

**Blocking findings: none found.** I re-derived every step listed under "Verified" below; none failed. The requests C1–C9
are text repairs (places where the note asserts a step whose proof needs one more sentence); I checked that each of them
*can* be closed with the inputs already in the note. None changes a statement.

**Promotion (assigned passages only):** §§8–12 and §§16–17 do not block promoting model 3 as "PROVED rel. the named
inputs, internal review". This is conditional on (i) the §§1–5 lemmas (§1.2, §2.1, §4.3) as stated, (ii) §13.1–13.2 and
the §15 U-status, which I only read for shared inputs, (iii) C5 (name the extra ordinary inputs). Not verified items are
N1–N6 at the end; please do not quote this report as covering them.

### Verified (independently re-derived, not taken from the text)
* §8.1 with rational marks and with `k_p`-marks (§16.1): `R∩ℚ=ℤ`, `D=ℚR`, residues, Bézout transfer, the R-row test
  (shift by `λ(g,−f)`, `λ∈ℚ` approximating finitely many local targets), lattice correction `C` (local lattices
  `e_p(T)⁻¹ℤ_p^r`, equal to `ℤ_p^r` for almost all p, local determinant 1).
* §8.2: `Pic D=0` (H¹ of the uniquely divisible `Dbar^×/ℚbar^×` vanishes, Hilbert 90), normalized roots of units have
  value 1 at all marks (the root is itself a geometric unit of a finite level, so the mark condition applies to it
  directly; in model 3 this is the "identical values" condition), (2) via Hochschild–Serre and the section `e_*`.
* §9 consequences: "separated pullbacks for the product ⇒ gcd pulls back as gcd" (each later component lies in exactly one
  `π*C_k`). §9.1 DVR lemma incl. the uniformity argument (the `e_*`-expansion is a ring identity at a finite level with
  denominator nonzero at `e_*`, hence valid for every index sharing that level's mark, even if it separates later); the
  geometric version of §16.1 (localization of the Prüfer `Dbar`; orders of `ℚbar`-functions bounded by those of the norm).
* §9.2: jets and order bound for a pulled-back bundle (the divisibility `c | a₀` in the completed local ring, and that the
  completed transition map carries it to every later mark); separated pullbacks in polynomial/Laurent charts and on the
  §11 torsor (see C3, C4 for the two sentences missing).
* §10.1: (3) is well defined under separation (`∩𝔪_b=∏𝔪_b`), disjoint principal exceptionals, smooth, Nagata ⇒
  geometrically factorial, units old, π₁ old, finite elements (terms with a negative exponent have a coefficient vanishing
  at a centre, hence zero or infinite by old finiteness; scales negligible), marks and paths.
* §10.2: uniform stable tangent images (N=1 jets factor the tangent map through `ℚ^r` with surjection from every later
  mark); new jets at unselected and selected lifts (error `𝔪_b^{N+2}/t_b ⊂ t_b^{N+1}C`; independence of
  `dt_c`, `dσ′_l−σ′_l(v)·Σdt_{c′}`, `Σ_{c′|b′}dt_{c′}` at every later lift); exceptional multiplicity
  `min(ord b_ν+ν_a)` with split variables (distinct tangent degrees for different `ν_a`, distinct Laurent monomials in the
  disjoint products for equal `ν_a`); the order bound independent of the number of split variables; separated pullbacks
  on exceptionals from `ord_{E_c}h=ord_{E_b}h` (this forces every strict component to have zero coefficient on `E_c`).
* §10.2/§10.3 cohomology: (A) under (3) (residue of the pure torus part along `E_a` is a nonzero combination of the
  independent characters on `E_a`; old and mixed parts have zero residue and die on advancing; Gysin with principal
  `E_a`); `H²(Wbar)` generation by `(P,t)`; `(P,t)` extends and is trivial at marks.
* §11.1–11.2: vanishing of the `H²(D,M)` obstruction, pointing over `e_*`, descent datum of V in split coordinates and
  that `z=1` is a rational (model 3: `k_p`-) point at every mark, the `n`-th root tower as a ℚ-form, real path
  `z=exp(A/2)`, lifting on B by connectedness of `S(ℝ)`, factoriality and unit inventory, jets/order through the torus
  power maps, recovery of (A) and of the punctured condition, applicability of §4.3 to `B×V_n→Q` (geometric generic
  fibre is the connected cover `S×T→J` composed with `[n]`, defined over `ℚbar`).
* §12: protection (order frozen ⇔ the local equation stays smooth), no-mixing at (3) (a smooth germ is the only
  component of a protected h through a centre), §12.1, §12.2 incl. the side assignment and the cofinite side (see C9),
  the three divisorial coprimalities on a tail, valuation redistribution; §12.3 both exits.
* §13 diagonal, as needed for §9.1/§11 input: with the rule in C2 the induction closes.
* §16.2: `k_p`-rationality of the selected mark (equivariance under `Gal(ℚbar/k_p)`), `k_p`-stable tangent images,
  Galois-invariance of every product used for division; the order on the descended (3) (largest-coefficient test inside
  one Z-degree, distinct magnitudes across Z-degrees, norm argument for the terms); injectivity by genericity.
* §16.3: permutation-module description (independence at the union uses `P≠0` in `H¹(Wbar_j)` at every level), orbit
  products `(P,T_O)`, evaluation as restriction of one rational class; `k_p`-points of B from `H¹(ℚ_p,S)=1`.
* §17: S/J/E partition (J finite, the class of `*` is S or E), X-line with algebraic marks, `F(X)−a∈T·D`,
  `F′(X)` a unit mod T, Newton lift to `T^{k_max}`, arithmetic quotient via `Y+zδ` (the second-order term dies at J
  because `e_p(z)=0`), `s|b^{k+1}`, `c₁|b^l`, the four local unimodularity checks, CRT. Sanity case
  `h=P−1,b=2,G=X²,a=2` is consistent (J={2}, root in `ℚ(√17)⊂k_2`, conjugate centre carries no index).

### Requested text repairs (non-blocking; each closable with inputs already present)
* **C1 (§10.2 "Induct", §16.2 "To extend to the next level").** State the base level `j₀` of the upward induction: it must
  be ≥ the level and the order-stabilization level of every function whose initial form is avoided (operation list +
  protected list). Avoidance is then imposed **once** at `j₀`; at `j>j₀` it follows from `in_j(f)(v_j)=in_{j₀}(f)(dπ v_j)`
  (stable order). Also say that `v_j(p)` is a function of the index through the partition by marks at the level `j′(j)≥j`
  of the N=1 jet test (not through the level-`j` mark); this is what makes the stable image "fixed on the part".
* **C2 (§13, "advance far enough for the finite protected list, including its separated pullbacks").** Say in which
  presentation: the transit level `n_{k+1}` must exceed the separated-pullback threshold of each currently protected h in
  **both** `𝒫_k` and `𝒫_{k+1}` (both towers exist before the diagonal level is chosen). Then
  `L_k→(𝒫_k,n_{k+1})→(𝒫_{k+1},n_{k+1})=L_{k+1}` is a level change above threshold followed by one operation at a fixed
  level, and disjointness of component sets propagates by induction on k. Without the second threshold the step
  "(𝒫_{k+1},n′)→(𝒫_{k+1},n_{k+1})" is not covered.
* **C3 (§9.2, "Thereafter no residual polynomial acquires a vertical divisor").** Factors that become visible only after a
  later field extension have new coefficients not covered by "the old condition on the product of the coefficients". Add:
  content is multiplicative on the geometrically factorial level (Gauss), so a factor of a primitive polynomial that stays
  primitive stays primitive.
* **C4 (§9.2 torsor paragraph, §11.2).** "After division by this content the list does not vanish identically on any
  fibre" controls h, not yet its individual horizontal components; use factoriality of the geometric level of `B×V`
  (each component is cut out by a prime factor of the normalized h, which then also does not vanish on a fibre). The
  §4.2 non-factorial version does not give this; say that models 2–3 use only the factorial one.
* **C5 (inputs).** Used in §§10–11,16 but not in the §0/§8/§15 lists: Künneth with finite coefficients for
  `Xbar×𝔾_m^k` and 𝔸¹-invariance (both by comparison), semi-purity `H^i_Z=0, i<2·codim`, Nagata's criterion/Gauss lemma,
  Rosenlicht's unit lemma, density of `k_p`-points in `ℚ_p`-points of a smooth `k_p`-variety, local constancy of Brauer
  evaluation on `ℚ_p`-points (§16.3; or finish the direct symbol computation, which at `t=0` needs `u≠0` or one more
  Steinberg step). Model 3 no longer uses the global Hasse principle at p-adic marks — only `H¹(ℚ_p,S)=1`; the STATUS
  delta wording "Hasse inputs" should say "Kneser–Bruhat–Tits local triviality" for model 3.
* **C6 (§16.2 order).** Define `Z_O:=∏_{O′|O} Z_{O′}^{n(O′,O)}`, `n(O′,O)=#{b∈O′ over a}` (independent of `a∈O` by
  transitivity), and say that complex conjugation of `L(i)/L` acts on the centres through the fixed `ℚbar⊂L(i)`.
* **C7 (§17).** Say explicitly `e_q(z₀)=1` for `q∉J` (all J-variables are 1 there), and that `T^{k_max}/z₀∈D` is taken
  before the rational rescaling.
* **C8 (§12.3).** The auxiliary free variable is not needed: (3) is a deformation to the normal cone, so `Γ×𝔾_m^k` is
  always a nonempty strict part. Harmless; remove or keep.
* **C9 (§12.2).** The finitely many p that agree with `e_*` on `h,a,b` but at which `e_*(a)` is a non-unit must go to V;
  U stays cofinite and contains `*`. True, but only implicit in "putting it on U only when…".

### Not verified by me (do not cite this report for these)
* **N1** proofs of §1.2 (Kempf), §2.1, §4.3 — assumed. Their hypotheses at the §11 call site (Bézout D, finite=ℚ,
  retraction `e_*`, `π₁(Dbar)=1`, `e_*` in the order component, adapted R-basis by §8.1) are all present.
* **N2** §13.1–13.2 beyond the generation statement and the local symbols; the decoder ES ⇒ (G); §15's U-theorem status.
* **N3** that **every** request class is actually scheduled in the ω²-dovetail (I checked the mechanism, not a list).
* **N4** real-closed transfer of the semialgebraic path/trivialization statements (taken as standard).
* **N5** §14/§17 "elliptic window still fails" for model 3 (needed for the "not U" scope sentence, not for the theorem).
* **N6** model 4 (§§18–22) entirely.

**02:41 replay (shared input of §13.2/§16.3, reviewer scratch `RGHOST3-scratch/hilb.py`, exhaustive-random, not a proof):**
987 884 integer instances of `P+d=4tu, gcd(d,t)=1, d odd, d | r²+t`, **arbitrary signs** (no positivity), P a p-adic unit
square (`P≡1 mod 8` at 2), `p∈{2,…,13}`: `(−t,−Pd)_p=+1` in all. Consistent with the local claim of §16.3 that the
p-adic marks need integrality only, not positivity.

## 02:44 UTC — addendum to first pass (still R4 3ba5e7d5f); no new blocking item
* **Consistency stress test passed (unit group vs. finiteness, §1.1/§8.2/§11.2).** "Finite elements = ℚ" forces
  `D^×=ℚ^×` at every stage (a unit or its inverse is bounded). At a Bézout base `Pic D=0`, so for a ℚ-rational
  character `χ≠1` of `J=H°` the line `L_χ` on `Spec D` would be trivial and `D[Q]` (hence `D[B×V_n]`) would contain a
  nonconstant rational unit of weight χ — contradicting §11.2's finiteness claim. I checked that this cannot happen:
  §1.2 + the maximal choice of w in §2 give `X*(J)^{Gal(ℚbar/ℚ)}=0` (take the eigen-line `T·ev₁` in a finite-dimensional
  piece of `ℚ[G]_χ` and its `χ⁻¹` partner; their primitive D-generators `ω,ω′` satisfy `gω=c′·Z₀ev₁χ(h)^{±1}`,
  `c′c″` finite non-infinitesimal; `c′` finite non-infinitesimal gives a bounded tensor not fixed by `Stab(w)`,
  otherwise ω or ω′ is a nonzero bounded null-cone vector). So the central torus T of §11.1 is ℚ-anisotropic and the
  split coordinates `z` are only *geometric* units; rational unit group stays `ℚ^×`. **Reviewer-originated remark**
  (derived from the author's §1.2/§2, not an independent result): worth one sentence in §11.1, because "split torus
  bundle" + "`Pic D=0`" otherwise reads as if `z∈D^×` could occur.
* **C10 (§9 "polynomials with rational coefficients", §11.2 jets).** The torus parameters `z_i−1` are `ℚbar`-parameters
  permuted by Galois at a rational mark. In model 2 either state the jet test over `ℚbar` from the start (as §16.1 does)
  or note that a Galois-stable `ℚbar`-parameter set can be replaced by a rational one (linear change mod `𝔪²`). Nit.
* C5 detail corrected: the direct symbol computation of §16.3 at `t=0` is complete via the §10.3 factorization when
  `u` also vanishes; only the *name* of the local-constancy input (if that route is kept) is missing.

## 02:46 UTC — pin R5 2d5ce1b0e091f43a1fdb07ca12dd07b457188aea
Checked `diff` of lines 1–561 (§§0–17) R4→R5: the only change is the `Review:` line of §0. **§§8–12 and §§16–17 are
byte-identical to R4, so the first-pass verdict and C1–C10 carry over unchanged to R5.** New §§23–29 (model 5) are outside
my assignment and **not covered** here, including any reuse of §§9–12/16–17 there under changed hypotheses (no rational
anchor `e_*`, "temporary K-points"): my verification of §§9–12,16–17 used the fixed rational `e_*` (normalization of unit
roots, vanishing of the `H²(D,M)` obstruction via (2), eventual equality) and must not be quoted for model 5.
Note on the §0 `Review:` line: please describe `REVIEW_GHOST3.md` as "§§8–12, §§16–17 only; model-1 lemmas assumed; §13,
§15 not audited" — "jet/protection bookkeeping" is narrower than what I checked but "coverage per report" must not be
read as covering §13/§15.

## 02:51 UTC — pin R5a a395c3d3be3560f693f7a9859b15c28fe668b8df (delta 2d5ce1b0e..a395c3d3b, lines 1–565 = §§0–17)
Checked every hunk in my range (old lines 5–15, 268, 280, 337, 353, 377, 413, 429, 452, 513, 521, 551); no other line of
§§8–17 changed.
* C1 (§10.2 base level `j₀`, avoidance once, partition through `j′(j)`): **closed**, text correct.
* C2 (§13 transit level above thresholds in both `𝒫_k`, `𝒫_{k+1}`; newly protected h starts at first level with
  protection in force): **closed**, matches the induction I checked.
* C3/C4 (§9.2 Gauss content; individual factor cannot vanish on a fibre where the product does not; "also factors first
  visible at a later level"): **closed** for models 2–3. The added sentence on the non-factorial §18 variant is model 4:
  not audited by me.
* C5 (inputs, §8 list; STATUS delta now says Kneser–Bruhat–Tits): **closed**. Note model 2 still uses the global Hasse
  step at its rational marks (§11.1); the delta sentence is for model 3, where only local triviality is used — consistent.
* C6 (§16.2 `Z_O=∏Z_{O′}^{n(O′,O)}`, conjugation through the chosen `ℚbar`): **closed**.
* C7 (§17 `e_q(z₀)=1`, `T^{k_max}/z₀∈D` before rescaling): **closed**.
* C9 (§12.2 finite exceptions assigned to V): **closed**.
* C10 (§9 jets over `ℚbar`; stable tangent image at a rational mark is defined over ℚ): **closed**; I rechecked that
  nothing in model 2 needs rational jet coefficients (DVR lemma, (3) and the order bound are insensitive; rational tangent
  vectors come from the ℚ-rational stable image).
* New §16.2 paragraph ("For clarity about the uniformity…"): checked. The linear-system formulation over `k_p` is right
  (rank/consistency invariant under scalar extension), and it correctly claims only a finite exceptional set **per
  level**, not one for the tower; "each later centre has exactly one parent in the older selected set" is what the
  product substitution needs.
* New §11.2 sentence on rational units/characters: correct as a corollary of the finite-elements assertion. For the
  record it is not circular: `X*(J)^{Gal}=0` also follows directly from §1.2 and the maximal choice of w (my 02:44 note).
* C8 not changed (harmless).

**Status at R5a for §§8–12, §§16–17: ACCEPT (assigned passages), no open request from me.** Unverified list N1–N6
unchanged. Model 4 under "§18's changed invariant" and model 5 are explicitly outside this verdict.

## 03:06 UTC — stable main pin 579f2e656eb8349e4399ba7ae8554b6cc10cc8fe (delta a395c3d3b..579f2e656)
Hunks: §0 label line, §7 (G10 lead), §15 (sanity replay sentence), §23, §29. Byte comparison of the section ranges:
**§§8–12 identical to R5a; §§16–17 identical to R5a.** Verdict for the assigned passages unchanged:
**ACCEPT at 579f2e656 (§§8–12, §§16–17), no open request.** The new §29 "Comparison of the tests" paragraph (Farey /
`Th(n)` for all five constructions) and the §15 replay line are outside my coverage and not checked.

## 03:08 UTC — stable pin fa0f5710d5d817259ff666ce82740f4f50361bcd (delta 579f2e656..fa0f5710d)
Hunks: §0 label line and §§23–27 only. Byte comparison: **§§1–7, §§8–12, §§13–15, §§16–17 identical to 579f2e656.**
**ACCEPT carried to fa0f5710d for §§8–12, §§16–17; no open request.** (§§23–27 changes not covered.)

## 03:16 UTC — leads check (no pin change)
`GHOST.leads` 03:15 "G10 addendum (unreviewed potential lemma)" about n-th-power structure of Pell units in any U end
extension of a nonstandard true B: **unpinned and outside my coverage** (it concerns U / model-5 territory, not
§§8–12,16–17). Flag for the director: if it is to be kept it must reach the note (§7 or §28) and a reviewer covering
§§23–29; I have not checked it.

## 03:18 UTC — lead-preservation pin fb0006bbcb3179caeffc7ea1675966a129fcbb49 (delta fa0f5710d..fb0006bbc)
One hunk, §7 only (AXIS pointer + "G10 addendum"). Byte comparison: **§§8–12, §§13–15, §§16–17 identical to fa0f5710d.**
**ACCEPT carried to fb0006bbc for §§8–12, §§16–17; no open request.**

*Outside my assigned coverage — light read only, at the author's request; do not count as a review of the lead.* The G10
addendum is correctly labelled "lead, not for promotion". The algebra after the two window calls is consistent as
written: `V=x+y′H√2 ⇒ V²≡x²≡1 (mod H)`; `V/θ` and its inverse bounded by a B-element ⇒ both coordinates in B by
initiality ⇒ a scalar power of ε; `γ/β_n^n` bounded by an ordinary constant ⇒ `a_n` even ordinary; combining gives
`ε^{2m}≡1 (mod Y_{l!})`, `m=r−a_n−n·r(β_n)`, so `Y_{l!} | Y_{2m}` and `l! | 2m` (trivial if `m=0`), hence `n | 2(r−a_n)`
because `n | l!`; r does not depend on n. What I did **not** check and what the lead rests on: (i) the exact form of
supplied-unit PW used at `d=2H²` (window ratio = the supplied unit, integrality of the returned pair) and that it is
available in "a U end extension" for an infinite scalar H; (ii) the constant-window step for the n-th root at `d=2`;
(iii) transfer of strong divisibility of the scalar ordinates to negative/signed indices. No effect on models 1–5.

## 03:29 UTC — FINAL (after GHOST.done), final author SHA fb0006bbcb3179caeffc7ea1675966a129fcbb49
`GHOST.done` names fb0006bbc; solver worktree HEAD is the same commit, clean. Scoped diff since 0421c518 is
`notes/z111/GHOST.md` only; `git diff --check` clean. Direct byte comparison fb0006bbc vs R5a: §§8–12 identical,
§§16–17 identical (the text I accepted at 02:51).

**Final verdict, assigned passages (§§8–12, §§16–17; models 2 and 3 invariant maintenance): ACCEPT. No open request.**
* *Is it safe to promote model 3 as far as these passages go?* **Yes** — I found no gap in the uniform jets, the
  separated-pullback/protection/no-mixing bookkeeping, the Galois-orbit (3), the `k_p`-marks, the §11 frame/cover
  transition or the §13 diagonal as it feeds §§9.1/11, and the §17 DL⁺ construction, using only the named ordinary inputs
  and the statements of §§1–7. The label must stay "PROVED rel. named inputs, internal review".
* *What this does not cover* (promotion of model 3 also needs these from the reports that own them): proofs of §1.2,
  §2.1, §4.3 (I assumed them; I did re-trace §2.1's finiteness argument and (1) while checking their use, and found no
  problem, but did not audit §1.2's Kempf step); §13.1–13.2 beyond the `H²(Wbar)` generation statement and the local
  symbols; the decoder ES ⇒ (G); §15's U-theorem status of DL⁺; §14/§17 "elliptic window fails" (the "not U" sentence);
  real-closed transfer of the semialgebraic path statements (N1–N6, with N3 now checked: the dovetailed request classes —
  pairs, floors, (Sep), (3a), (4), protection, Gram — match the clauses of the theorem).
* Models 4 and 5, the §29 Farey/`Th(n)` paragraph and the §7 G10 addendum: **not reviewed** (light read of G10 only).
* Coverage type: hand re-derivation, single reviewer, ~70 minutes on a dense text; one numerical sanity replay
  (`RGHOST3-scratch/hilb.py`, not in the repo, not a proof). No same-engine dependence. Residual risk is that of any
  unrefereed long argument; nothing here is external review.
* Leads inventory (`GHOST.leads` G1–G10 incl. the 03:15 addendum): all present in §6/§7 or §§15–29 of the final note;
  I found no lead relevant to §§8–12,16–17 that is missing, and no missed result in my scope.
* `GHOST.done` describes this report correctly ("accepts assigned §§8–12 and §§16–17; model 1 assumed; §§13,15 outside").
