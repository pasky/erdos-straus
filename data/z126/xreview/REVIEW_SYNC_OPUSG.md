# Hostile review G: z126 SYNC §6 at `6e07f0643` (Opus 5.5, cross-lab on Astra work)

**Verdict: ACCEPT-WITH-FIXES** for the mathematics of §6, relative to its inputs. **Triage: NULL** (a structural supply
lemma at the odd-winding relaxation). **STATUS delta: none.** I recommend **against** the candidate promotion: see §5.

I found no mathematical error in §6. The exactness claim `T_f∩W=S₀` holds. I checked leakage through seams, retiming,
stars and the fixed exterior pieces. Both portal exclusions and the common winding per `(i,k)` carry over from §5.
Odd parity at `i≠k` in the P-version inherits the §5 sheet argument, which the director is revising (F4). The H-version
does not depend on it. This is **not** a CLAIMED proof of ES, of any family or of winding one. The note says so (§4,
§6 "Limit"). The form needs fixing: §0 says nothing about §6 (F1), and §6 itself has no label line (F3).

## 0. Coverage

* **Read in full:** `git show 6e07f0643:notes/z126/SYNC.md`. In `bd3e7ac86..6e07f0643`, the only lane change to SYNC is
  `6e07f0643` (+33 lines, the new §6). The diff has no SYNC scripts or data. The other files in the range (BYPASS, TRACE,
  `z126_trace_fresh.py` and the xreviews) are from other lanes and were not reviewed.
* **Inputs read for this review:**
  * CONTROL §§1, 3, 4 (conventions; crossing realization; the arm (6), its tile claims and "ordinary clearance");
  * FREEFORM §11 (multiplicity paragraph), plus the section list;
  * SWITCH §§1–2 (turn labels and the portal lemma);
  * SPLICE §8 (prefix-freeness);
  * prior review C (`REVIEW_SYNC_OPUSC.md`), the edge-multiset objection that §6 answers;
  * the STATUS odd-winding row (line 84).
* **Checked by hand, line by line:** every step of §6 (§§1–3 below), plus the §2 projected-E bound (1) and the §5 portal
  arguments as §6 reuses them.
* **Replayed:** the elementary arithmetic (§4).
* **Not checked:**
  * FREEFORM (14), Duke, and the §12 hierarchy internals;
  * CONTROL §4 tile geometry. I re-derived only the row-lattice clearance computation and its uniformity in `(a,b)`;
  * EISEN (5) and the §5 sheet/parity argument, beyond the structural sanity check in F4;
  * the star convention (it transposes relative matrices), taken from §1;
  * any numerical instance of the asymptotic construction. It is ineffective and infeasible at testable p.

## 1. "Many ordinary cells with different f projections"

* **`C₀` arithmetic ✓.**
  * y: `y ≡ p x⁻¹ (mod d)` has two lifts in `(0,2d)` and, d being odd, exactly one is even.
  * `xy−p` is odd, so z is odd. `det C₀ = xy−dz = p`.
  * `S⁻¹C₀=[d,x;−y,−z]` is I mod 2. Its diagonal product is `−dz = p−xy ≡ 1 (4)` because `4|xy`, so both diagonals are
    1 mod 4 after a common sign.
  * There are exactly `φ(d)/2` even x, since `x↦d−x` swaps parity.
* **Consistency with CONTROL (4).** `g = C₀f` gives `(df+x)(dg−y) = −p`, i.e. `g = b−T/(f+a)`. Undoing only the left
  S is the CONTROL §3 rule for odd i, j, the same case as the I arms (`d` odd, `x,y` even).
* **Use of CONTROL (6) at bare matrices.** I agree that the construction "through and including ordinary clearance" uses
  only `(a,b,T)`. CONTROL §4 itself says it does not assume that the bare prescription tiles intersect.
  * l: `b<2` gives `l∈{2,3}`.
  * k: `2k = a+T/h+O(1)` with `a<1` and `T ≤ 1/c²`, so `k = O_c(1)` and positive for `T ≥ T₀`.
  * *Clearance re-derived:* `V₂ = −(√T/h)(w+v(b+h)) + O(V₁)` and `b+h = 2l−ω`.
    * A bounded row with `V₁ = o(1)` forces `‖vω‖ = O(1/√T)` with `v = o(√T)`. This contradicts bad approximability.
    * The argument is uniform in `(a,b)` and needs only `T ≥ T₀`.
    * With `T ∈ [1/(4c²), 1/c²]`, choosing c small after the §1 hierarchy is legitimate and puts these endpoints in the
      same `J_*`.
  * *Dependency:* this is a new use of CONTROL §4 beyond its prescriptions. The CONTROL reviews checked the §4 clearance
    only by comparison with FREEFORM §13, not as an independent proof (CONTROL §0). §6 must say so (F3).
* **Distinct row lines ✓.**
  * The row line of `S⁻¹C₀` is `[d:x]`. For two cells, `|dx′−d′x| < 4c²p < p`, and the pairs are primitive and positive,
    so distinct pairs give distinct lines.
  * Right multiplication by a fixed `B^j` is a bijection of `ℙ¹(𝔽_p)`, and so is any fixed chart change.
  * Left factors (shear group, S, sign, or a Θ-change of lift `X→γX` with `p|γ₂₁`) preserve the row line.
  * *Robustness:* the column lines `[y:d]` are also distinct (`(y,d)=1`, `|yd′−y′d| < 8c²p`). So even a transposed
    convention would not break the step.
* **Pigeonhole on j ✓:** `O_c(1)` values.

## 2. "Private turns" and the independent table

* **Row-line calculus ✓.**
  * `N = Y⁻¹DX` is rank one mod p, with row space spanned by the bottom row of X.
  * f letters act on the right; g letters act by left multiplication by `Y⁻¹` and leave the row line unchanged.
  * This agrees with SWITCH §1 (a turn is the incoming bottom row `[c:d]`, with `cd ≢ 0`). Projected O is `[0:1]` and
    projected E is `[1:0]`, matching the §2 tests `W₂₁≡0`, `W₂₂≡0`.
  * `T_f` depends on the f word alone, so it is retiming-invariant ✓.
* **Mark injectivity ✓.**
  * From N to the first f switch there is one pure power `P^r` (`P∈{A,B}`, `0 ≤ r ≤ |V_N| = O(p^δ)`), so each mark
    comes from `O(p^δ)` rows of N.
  * The mark exists strictly inside the block, because the final L has both letters on f.
* **Pigeonhole and independence ✓.**
  * Pigeonholing four quantities, each `O(p^δ)`, costs `p^(4δ)`. That leaves `≫ p^(1−5δ)` loops.
  * Records have `O(p^δ)` entries. Marks are distinct, so each record entry matches at most one other loop's mark.
  * The "contains" digraph therefore has out-degree `O(p^δ)` on every induced subcollection. Min-degree greedy gives an
    independent set of size `≫ p^(1−6δ)`. The deletions afterwards preserve independence.
* **Deletions ✓.**
  * `|I| = Σ_{d≤c√p} τ((p+d)/4) ≤ p^(1/2+o(1))`.
  * Each fixed piece (`P_i`, `H_i` and their stars) has `O(p^(2δ))` turns.
  * Every seam row is `row(M)`: forward seams, the `P_i|Z` and `Z|Z*` junctions, star seams (since `M=Mᵀ`), and `Z*|P_k*`.
    That is one row.
  * Need `1/2+2δ < 1−6δ` (δ<1/16 ✓) and `p^(1−ρ)+1 ≪ p^(1−6δ)` (δ<ρ/10 ✓).
* **Exactness `T_f ∩ W = S₀` ✓.** Let me list every source of turns on `(P_iZ)(P_kZ)*`:
  1. turns inside `P_i` and inside `P_k*`. Their initial relative matrices are O and M, fixed independently of Z. Deleted;
  2. seam turns: `row(M)`. Deleted;
  3. turns inside a forward block `V`: `row(M)·(prefix of V_f)`;
  4. turns inside a starred block `V*`: `row(M)·(prefix of V*_f)`. `V*` is a loop at `Mᵀ=M`, and its f word is the
     reversed g word of V.

  Items 3–4 are exactly the record of V, so independence excludes every foreign W mark. The spare is itself in the
  independent list and is not in W, so its copies add no W mark. Each selected mark occurs in its forward block.
  * *Retiming:* none of this needs simultaneity at seams. The f prefix at the f-position of a seam has row `row(M)`
    whatever the interleaving. The relative matrix in the chosen timing only certifies this.
* **Winding, ends, portals ✓.**
  * The block switch counts, end letters and sheet effect are common to all blocks. "Fixed start and end lifts" and L at
    both ends give one Z/2 effect per block.
  * With m fixed, the total is independent of `S₀`. `ν ≪ p^(η+δ) ≤ p^ε`.
  * The new pieces have `O(p^(η+δ)) = o(√p)` letters. So the §5 O-exclusion (no long non-exterior A-run) and the
    E-exclusion (long B-runs only on the protected second runs, by (1), and by starring the whole return for the final
    arm) apply verbatim.
  * The H-version keeps §3's protected Q-runs. The Z blocks add only short runs.

## 3. Stress points that I tried and could not break

* **A W mark in a reversed spare.** Covered: records include stars.
* **A mark equal to a seam row.** Only `row(M)`, and it is deleted.
* **Retimed portal through a block.** The new pieces are `o(√p)`, and the §5/§3 run-length arguments are tape-local.
* **The same row appearing as both an A→B and a B→A turn.** `T_f` is a set of rows, so this is harmless.
* **The `S₀ = ∅` and `|S₀| < m` cases.** These are filled by the spare.
* **Choice order.** `P_i`, `H_i` and the §3 loops are fixed before the table. W is chosen once, after deleting over all i.
  So W is uniform in `(i,k)`.
* **Condition `ρ<1/2`.** It is needed only so that `p^η ≤ |W|` (since `η < 1/2 < 1−ρ`). It is otherwise harmless.

## 4. Replays (elementary parts only)

* **Setup:** `mktemp -d` scratch, `ulimit -v 1000000`, `timeout 90`, `uv run --offline --no-project python`, one process,
  under 10 s.
* **C₀ conditions and row/column lines:** p ∈ {100049, 999953, 1000033} and c ∈ {0.1, 0.2, 0.24}.
  * All `C₀` conditions hold.
  * The row lines and the column lines are all distinct: for example 17516 of 17516 at `p=1000033`, `c=0.24`.
  * The cell count is `0.297–0.307·c²p`, consistent with `(3/π²)c²p`.
* **Projected-E bound (1):** at `p=100049`, for all 256 pairs in I with `d ≤ 0.3√p`.
  * The least v with `4uv≡1` satisfies `v ≥ (s+p)/d`.
  * The worst margin over the main terms is `0.9167·p/d = (1−1/12)p/d` at `d=3`, matching §2.
  * `(A^uB^v)₂₂ = 1−4uv` was checked.
* **Not replayed:** anything asymptotic.

## 5. Triage and significance (challenge)

* **What §6 does deliver.** It meets Opus C's objection in a weak sense: different `S₀` give different block multisets
  and different turn supports, not mere reorderings.
* **Why that is still not a headline:**
  * all returns share `P_i`, the hub M, the L's and up to `p^η` spare copies;
  * the table W is produced by the construction, not prescribable;
  * a projected turn is one SWITCH coordinate, not an ET-test row;
  * the combinatorics is a generic bounded-degree independent-set selection on top of an elementary `≫p` supply of cells.
* **The STATUS test.** A number theorist who read only STATUS would miss nothing about ES without §6. It leaves the
  winding exponent, winding one, Type II and every window unchanged.
* **Recommendation:**
  * NULL, with a WAVES line only. Optionally add one FRONTIER §7 sentence ("first-return supply, even exact turn-set
    selection at one odd winding, is not the obstruction; minimality is").
  * **STATUS delta: none.** If the director still wants a clause, it needs a second cross-lab review. It must also be
    scoped as "projected f turns; repeated hub; not edge-disjoint; no ET row" and must not touch the 19/23 clause.
* **Consistency hazard (for the export).**
  * STATUS line 84 says "`≫p^(19/23)` prefix-free g words at one common such odd winding". Read literally, this is
    trivially exceeded by SYNC §5/§6 (`2^(p^η)` and binomial counts at one odd ν for fixed ends). SPLICE §8 already makes
    prefix-freeness automatic at fixed winding.
  * The content of FREEFORM §11 is **distinct anchor labels with edge-disjoint middles**.
  * When SYNC is exported, the row should say so, and §6 must not be presented as superseding it.
* **Priority:** no priority claim is made or warranted. §6 should repeat "no priority claim" (F10).

## 6. Required fixes by location

* **F1 (§0, major form).** §0 never mentions §6. Add Result, Label, Scope, "Review: §6 internal hostile G (this file);
  second review owed if promotion is sought", and Triage NULL / STATUS delta none for §6.
  * Scope must include: W is uniform in `(i,k)` but not prescribable; ν is per `(i,k)` without E-visits, or common with
    E-visits allowed; projected f turns only; repeated hub; no edge-disjointness; no ET row; ineffective.
* **F2 (§6 ¶1).** "Here we replace that part of the proof" is wrong. §5's theorem and proof stand. §6 is a separate,
  stronger-support theorem. Say: "§5's count is a rearrangement count (Opus C); §6 gives genuinely different turn sets."
* **F3 (§6, label).** Add a label line: PROVED rel. the §1 inputs (FREEFORM (14), the Duke step for M) and CONTROL §4
  (6) plus ordinary clearance, **applied at bare matrices `(a,b,T)` with `T∈[1/(4c²),1/c²]`**. This extension rests on
  the uniformity in `(a,b)` of a clearance argument that was reviewed only by comparison. Also cite THREE §8, SWITCH §§1–2
  and §5's portal/parity arguments. Siegel is not used by §6.
* **F4 (§6 Assembly / Theorem).** State that oddness at `i≠k` in the first version is the §5 sheet argument, now being
  revised as `γ_ik γ_kk⁻¹ = X_i X_k⁻¹`, and that the H-version's oddness is by switch-count equality alone.
  * Sanity check: χ is a groupoid character. With `β = α·(α⁻¹β)` and `χ_M(α⁻¹β) = 1`, the return `αβ* = α(α⁻¹β)*α*`
    has `χ(αα*)` provided star preserves trivial sheet effect, which is what §5 asserts.
* **F5 (wording).**
  * "include the cut before the next f letter if it is a switch": say "the cut at N itself, if the f letters before and
    after N differ".
  * "counting an endpoint if necessary": say what this means, or delete it.
  * "with the same W but not necessarily the same winding": say "same W; its winding is common to all `(i,k)` but may
    differ from the per-`(i,k)` winding of the first version".
* **F6 (§6, records/seams).** Say explicitly that `M=Mᵀ` is what makes `V_N*` a loop at M and every star seam row
  `row(M)`. Also say that the records and the seam rows are functions of the f word alone, hence retiming-invariant.
* **F7 (Theorem constants).** Write `ν ≪_{ε,η,ρ} p^ε`. Make p₀ and the constant of I depend on `(ε,η,ρ)`, as already
  stated for I. Note that `ρ<1/2` is used only for `p^η ≤ |W|`.
* **F8 (§6 Limit).** Make "a pair of identical spare loops can be discarded" precise. Removing one Z-copy (its forward
  and starred occurrence) already keeps odd winding at `i=k` by THREE §8. Removing two copies from one half keeps parity
  since the change is `s/2` with s/2 even. Say which is meant.
* **F9 (STATUS export, not SYNC).** See §5: reword the 19/23 clause as edge-disjoint middles if SYNC is exported at all.
* **F10.** Add "No priority claim" to §6, or to the §0 §6-block.
