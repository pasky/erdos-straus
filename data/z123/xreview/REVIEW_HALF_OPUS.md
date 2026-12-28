# Hostile cross-lab review of `notes/z123/HALF.md` at 2a56a0ba0 (Opus)

Reviewer: Opus (Claude), reviewing work by an Astra/GPT author. Read through `git show 2a56a0ba0:notes/z123/HALF.md`.
Diff `d9d8e4c6e..2a56a0ba0` touches only that note (102 lines). The commit has no scripts and no data.
Sources read for the cited inputs: EISEN §§5–6, 8, 10; MINWIND §§1, 5–7; SWITCH §1; THREE §§8–10.

**Verdict: ACCEPT-WITH-FIXES.** I found no mathematical error in §§1–4. There is no CLAIMED proof of ES, and nothing
quoted in a master file changes. The fixes are about form: undefined terms, one proof step that is used but not stated,
and wording. Triage NULL is acceptable (see §5). STATUS delta: none, as the note says.

## 1. What was checked by hand, line by line

**§1, paths and cuts.**
* `EAE=B⁻¹`, `EBE=A⁻¹`, `Wᵀ=E(rev W)E` and `rev Y=(EYE)ᵀ` all hold.
* Symmetric words mean `G_orig=Fᵀ`, which is equivalent to `DF` being symmetric. This agrees with THREE §8.
* `DF=(EYE)M(EYE)ᵀ` holds at **every** split `F=X rev Y`. So the claim "symmetric at every split, feasible or not" is
  correct. Congruence keeps the sign of definiteness. Since `det=p>0`, the diagonal sign `(−1)^{#B}` fixes it.
* The winding is `#B-runs`. This follows from EISEN (6), because `(gγ)⁻¹` is F with its letters exchanged, so `n′=n`.
* The half-turn is `SM` with `(SM)²=−pI`. Its fixed point is `−z/a+i√p/|a|`. This point lies inside Q exactly when
  `|z|<|a|` and `|z|<|b|`. Its M-image is `−1/x`, also inside Q.
* The congruence identity `R⁻¹SMR=SRᵀMR` (using `SRᵀS⁻¹=R⁻¹`) holds. `XSMX⁻¹=FSD` is independent of the split.
* The realization is fine: the row line works mod p, the matrices are `≡I` mod 2, and the diagonals are `≡1` mod 4 for
  every product of the lifts.
* A Fricke-fixed cell contains exactly one Fricke centre: two lifts that fix the same lift cell differ by an element of
  Θ that stabilises a tile, so they coincide. Hence `L` is a well-defined function on reduced symmetric matrices. The
  note uses this but does not say it (minor).

**§2, positive transfer.**
* `M=B^hNB^b` and the entry formulas `a=2zh−U`, `c=2zb−K` are correct.
* The top-row identity `x=(K−zy)/(z−Uy)` is correct.
* `z>0` is correct.
* The negative-denominator case is excluded correctly: `dx/dy∝UK−z²=p>0`, and `(z−K)/(U−z)<1` by AM–GM.
* `x>K/z ⟺ UK>z²`; `y<z/U`.
* The bounds `x≤2b` and `y≥1/(2h)` follow from the negative continued-fraction recursion (I re-derived `y`).
* Coprimality is fine.
  * The privacy rule is used only in the necessary direction: a B exit is common if `c≡0`, an A exit if `d≡0`.
    SWITCH §1 states the rule only under "neither c nor d vanishes". I checked it from the cusp-type criterion: the
    A exit is common iff `d≡0` or `c+d≡0`; the B exit iff `c≡0` or `c≡d`.
  * The normalized g tape obeys the same denominator criterion after E.
  * The exchanged equation `DY=(EXE)·pEM⁻¹E` holds.
* (3) is correct.
  * `UK≡U′K′≡p mod 2z` uses `z²≡0 mod 2z` (z even), with K a unit mod 2z.
  * The new powers are `b′=(c+K′)/2z>0` and `h′=(a+U′)/2z>0`.
  * The upper-right entry equals z because the determinant is unchanged.
  * The start and end letters are unchanged because `X₀` and `rev Y₀` are kept.

**§3, deletion.**
* (4) is the upper-right condition, and is correct.
* The congruences `U≡−a′` and `K≡−c′ mod 2z` hold.
* The factorization (5) is correct. Note `gcd(x,2z)=1`, from `x|U` and `gcd(U,z)|p`.
* The shifts are `b−b′=yk` and `h−h′=xk`.
* `xy≡3 mod 4` follows from `a′≡1`, `U≡3 mod 4`.
* (6) agrees with MINWIND (6) under `g=k, C=1, D=xy, x=z/2`. The packet's `y=kD₀r−z/2>0` follows from
  `4Cxy=p+Dr²`.
* **Consistency check:** the deletion pair (old split matrix, new split matrix) is exactly `(M₋,M₊)` of §4, with
  `i=xk`, `j=yk`. So §3 and §4 describe the same object.

**§4, packets and centres.**
* `M₋=B^iM₊B^j` and `M₊=A^jM₋A^i` hold.
* The word reading of (7) is correct: extending by f `B^j` and normalized g `A^i` multiplies by `B^i(·)B^j`.
* The mod-4 choice of the splitting `x,y` is correct, because `r+s≡0 mod 4`.
* Unreduced endpoints:
  * `USMU⁻¹=UVᵀSD` with `UVᵀ∈Θ`, so both centres are Fricke lifts.
  * The product of the two half-turns is `B^jS M₋B^{−j}·SM₊ = −p·B^jA^i`. I verified this in closed form via
    `SB^i=A^iS`.
  * In g coordinates it becomes `B^{−i}A^{−j}`.
  * It is hyperbolic since `ij=k²D₀≥3`.
  * Both centres lie on the axis of a product of two half-turns (standard).
  * The tile containing an axis point lies on the tree axis, so the based reading is a cyclic rotation of `B^jA^i`.
    The winding is 1 by the cyclic formula of EISEN §10.
  * A centre cannot lie on a common slit: otherwise the axis (irrational ends) would cross that slit transversally,
    which contradicts the sign pattern. The note covers only private slits; this case is implicit.
* (8), the distance law.
  * `ν(J₊σσ*J₊*)=ν(J₊J₊*)+ν(σσ*)` by conjugation invariance on based loops. Hence `L(M̄₋)≤L(M̄₊)+1`.
  * Symmetrically with `σ*σ`, `L(M̄₊)≤L(M̄₋)+1`.
  * The reductions have opposite signs (sign is a congruence invariant), so the parities differ and equality holds.
  * The argument only needs the arms to be directed paths between the two reduced cells, which the axis construction
    provides.

**Scope paragraph.** The canonical squarefree C of a C=1 packet stays 1 (MINWIND §7.1, `C=C₀i²`). The ET dictionary is
`(x,y,g,C)↔(a,b,c,d)`, with `C↔D₀` of EISEN. So any self-basing would be `II₁`, which fails at 3361 (MINWIND §0
notation). This is correct, and it is a fair and important negative caveat.

## 2. Independent replay (EVIDENCE, exact integer arithmetic)

The script was `/tmp/half_replay.py`: one process, `ulimit -v 2000000`, `timeout 80`, under a second of real work. It
was not committed, since this review writes only this file.

* **3361 example, exact:**
  * `DF` is symmetric.
  * `N=[5,68;18,917]` and `M=[−67,18;18,−55]`.
  * `b′=5`, and `F′=(865,12,1,9,1)` is symmetric.
  * `M′=[5,18;18,737]`.
  * The reductions over **all** 913 and 889 letter splits each give a single cell: `(−67,18,−55)` and `(5,−2,673)`.
  * The cited split `27|2` (letter 892) **is** the midpoint of F, so the example starts at an actual mixed midpoint.
* **Random symmetric odd returns:** 28 returns at primes 13–113. They were built through the transfer principle from
  random `X₀,Y₀`, then checked directly.
  * `F₂₁=pF₁₂` holds, the parity of the B-run count matches the sign of M, and the reduction is independent of the
    split (over sampled splits).
  * At every B|A adjacency, (2) and the bounds `1<x≤2b`, `1/(2h)≤y<1` hold.
  * All 46 positive transfers (3) are positive and symmetric with the same winding.
  * No deletion (4) occurred in this sample, so the only deletion replayed is 3361.
* **§4 packets:** 620 packets with C=1 at primes 13–593 (`k≤5`, `D₀<60`, `r<40`). Checked: the identities (7), opposite
  signs of the reductions with diagonals `≡1 mod 4`, the half-turn product `=−p·B^jA^i`, and both centres on the
  axis (floating point).
* **Not computed:** no dual-graph construction, so `L(·)` and the distance law (8) are checked by reading only. A
  first, larger run timed out at 300 s with no output (my loop sizes); it was shrunk and not rerun.

## 3. Required fixes, by location

1. **§2, "tie-breaking parameter", "actual mixed midpoint", "the strip" / "reduced strip" (§0, title of §2):** these
   are undefined in the note, and ORBIT is not in the tree at 2a56a0ba0. Define them inline. I read them as "`|z|` of
   the reduced midpoint matrix", "midpoint cut between a B-run on f and an A-run on g", and "`|z|<min(U,K)`".
2. **§1 → §3, "impossible by §1" (a positive F ending in B):** §1 never proves that a positive F with `DF` symmetric
   must start and end in A. The "physical O-return" sentence needs the membership in C of EISEN §6. Add the one-line
   dominance or sign lemma.
   * Example: for `A^hB^b`, `F₁₂<0<F₂₁`, so `F₂₁=pF₁₂` is impossible.
   * In general, mixed ends give `F₁₂,F₂₁` of opposite signs, and B…B ends give `|F₂₁|<|F₁₂|` (cf. THREE §8 dominance).
   * Alternatively, derive the claim from (4) directly with `Y₀` empty: `t=pX₁₂`, `z=X₂₁`, `a=pX₁₁`, which gives `b′<0`.
   * The statement is true; I replayed it with no failures.
3. **§3, "(allow the identity)":** this cannot occur, since `X₀` is nonempty. A deletion from winding one would leave a
   pure A power, which is never symmetric. Delete the phrase, or say that winding one admits no deletion.
4. **§4, "Neither center lies on a private slit":** add "nor on a common slit or a crossing". The axis has irrational
   ends and crosses no common slit transversally. Also state that each Fricke-fixed cell has a unique centre, so `L` is
   well defined on reduced matrices.
5. **Label line:** MINWIND §5 is not used. Cite §§6–7 (and §1 only if intended). EISEN §8 strong connectivity is
   used for `L<∞` and is already included. Mention FLOW §14.3 (the star) through THREE §8.
6. **F2 row, "No transfer at 241":** this is unclear. Say what is not transferred, presumably "no numerator-8
   conclusion at 241".
7. **§0 Result, "change the center … by every positive factor transfer":** the trivial transfer `K′=K`, and possibly
   others, can leave the reduced centre unchanged. Say "move to the symmetric return with diagonals `−U′,−K′` at that
   split". Similarly, "explicit paths in both directions" are explicit words only when both forms are reduced; say so.
8. **Review line:** after this review, set it to "cross-model Opus (`data/z123/xreview/REVIEW_HALF_OPUS.md`),
   ACCEPT-WITH-FIXES; (8) by reading only".

## 4. Stress points and falsifiers

* **Does a deletion lower the reduced-centre cost by one?** Only the winding of that particular return drops. The note
  correctly does **not** claim `L(M̄₋)−L(M̄₊)=1` in a prescribed direction. (8) is unsigned. The note says this
  explicitly. Good.
* **Even descent:** at 3361 the deletion goes from winding 3 to 2, not to 1. The note does not overclaim.
* **Composite control (F3):** primality enters through the realization (transitivity mod p) and privacy. The note
  makes no 4545 claim, which is correct.
* **Odd squares (F1):** there is no odd symmetric return, since χ is trivial. That is consistent.
* **Sharpest claim, every C=1 packet links opposite-sign Fricke cells with `|ΔL|=1`:** proved, given EISEN §§8, 10 and
  MINWIND §6. It has no ES consequence: the scope paragraph shows that rebasing such packets yields at most `II₁`.

## 5. Triage

NULL (candidate-level descent) is acceptable. The scope paragraph ("self-basing of C=1 packets cannot go beyond
`II₁`; fails at 3361") is a scoped no-go. If the orchestrator wants it recorded, it should be **merged** into the
existing MINWIND §7 / THREE §8 line in FRONTIER §6. It should not be a new line, because it has the same root cause
(rigidity at C=1). No STATUS change.

## 6. Coverage summary

* **Checked by hand:** all algebra in §§1–4 and the scope paragraph.
* **Checked by reading:** the geometric steps (directedness, axis itineraries, strong connectivity, (8)).
* **Replayed exactly:** the 3361 example, plus random instances of (2), (3) and (7).
* **Not checked:** any dual-graph or `L` computation; deletions beyond 3361; ORBIT, which is not in the tree.
