# Hostile review C2: z126 SYNC §6 at `6e07f0643` (Opus 5.5, cross-lab on Astra work)

**Verdict: ACCEPT-WITH-FIXES.** I find **no decisive gap** in §6, relative to its inputs.

**Triage:** NULL, or at most one FRONTIER §6 METHOD-CX line. **STATUS delta: none.** The scope reasons are in §4 below.

This is not a CLAIMED proof of ES or of any family.

Independence: I did not read other reviews of `6e07f0643`. My own earlier review C (`REVIEW_SYNC_OPUSC.md`, on
`bd3e7ac86`) raised the edge-multiset objection that §6 answers.

## 0. Coverage

* **Read.**
  * `git diff bd3e7ac86 6e07f0643 -- notes/z126/SYNC.md`: only §6 was appended, and **§0 is unchanged**.
  * The full §6.
  * CONTROL §§3–5 at `6e07f0643` (the crossing realization, the arm (6), the ordinary-clearance paragraph, and the §5 pool).
  * For background from review C: SWITCH §§1–2, THREE §8, FREEFORM §§11–13 and SPLICE §8.
* **No lane scripts or data** in this commit. The other files in the range (BYPASS, TRACE, UNROLL and their reviews) were
  not reviewed.
* **Not checked.**
  * FREEFORM (14), Duke, and the hierarchy internals.
  * The CONTROL §4 geometry beyond reading it. In particular I did not re-derive the g-tile itinerary or `2k=a+T/h+O(1)`.
  * Any instance of the asymptotic construction itself. It is ineffective.

## 1. Line-by-line check

**Row lines are cell invariants.** Write `N=Y⁻¹DX`. Modulo p, `DX≡[0;r]` with `r` the bottom row of X. Hence
`N≡(Y⁻¹e₂)⊗r`, which has rank one with row line `[r]`.
* The row line is independent of the path and of the lift.
* Only f letters change it.
* A turn's row depends only on the f prefix, so it does not depend on retiming. ✓

The consequence is used throughout and is correct: **turns inside a loop based at M are determined by the loop alone**, and
any seam at M has the row of M.

**Many ordinary cells with distinct row lines.** I checked the construction step by step.
* `C₀=[y,z;d,x]` has determinant `xy−zd=p`.
* z is odd because xy is even and p is odd.
* There are exactly `φ(d)/2` even x, since d is odd. There is exactly one even y in `(0,2d)`, and `y=0` would force d to
  divide p.
* The count of cells is `≍c²p`.
* `S⁻¹C₀=[d,x;−y,−z]` is I mod 2. Since `−dz=p−xy≡1 (4)` (xy≡0 mod 4), the two diagonals agree mod 4. ✓
* Distinctness: two primitive positive pairs with `d,x<2c√p` and `4c²<1` give `|dx′−d′x|<p`, so equal lines mod p means
  equal pairs. ✓
* `2j=a+T/h+O(1)` with `a<1` and `T≤1/c²` leaves `O_c(1)` values of j, and pigeonholing over them keeps `≫p` cells. Right
  multiplication by `B^j` is a bijection on lines. Left shear factors do not affect the line. ✓

**Realization and clearance.** The note uses an *intermediate* of CONTROL §4's proof: the endpoint cells and their ordinary
clearance, without the prescription that the theorem there is about. The use is legitimate for three reasons:
1. The endpoint tiles intersect by (6) for any real a, b and T.
2. CONTROL §3's row-line argument makes any integral determinant-p matrix that is I mod 2, with diagonals 1 mod 4, an actual
   chart pair.
3. The clearance argument is **uniform in a,b**. It uses only `b+h=2l−ω`, bad approximation of ω, and `T≥T₀`. The witness
   compact depends on L, ω and the range of h, not on a or b.

Here T is *bounded* (`T∈[1/(4c²),1/c²]`). The limit "T→∞" is therefore replaced by choosing c small after the hierarchy,
which the note does correctly. The joint `J_*` of §1 already includes the CONTROL §4 arm compacts. This step deserves an
explicit sentence (G2). It is an extraction from a proof that no review has separately audited in this form.

**Marks.** The run from N to the first f switch is a single pure power of length `O(p^δ)`, so each mark comes from `O(p^δ)`
cells N. ✓
* The mark exists inside the block because the trailing L contains both f letters.
* If the first switch falls at the internal (14)/L seam, the mark is `row(M)` and is deleted. The note does not say this,
  but its deletion rule covers it (G7).
* After pigeonholing on two lengths and two switch counts, `≫p^(1−5δ)` loops remain.

**Independence.** Each record (the forward loop and its star, both based at M) has `O(p^δ)` rows. Each row is the mark of at
most one loop, so out-degree is `O(p^δ)` in every induced subgraph. Greedy deletion (Caro–Wei) gives `≫p^(1−6δ)` loops. ✓
* A mark that lies in L's own turns would be adjacent to every loop, and is excluded automatically.

**Deletions.** I checked the count and its coverage.
* The fixed pieces have `O(p^(2δ))` turns per i, and `|I|≤p^(1/2+o(1))` by the divisor bound.
* The stars of fixed pieces start at M, so their rows are fixed.
* Seams at M contribute `row(M)`.
* The total is `p^(1/2+2δ+o(1))`, which is below `p^(1−6δ)` because `δ<1/16`.
* `p^(1−6δ)≥p^(1−ρ)` because `δ<ρ/10`. ✓

**Assembly.** `T_f∩W=S₀` holds because every f turn of the return lies in one of three places:
* a fixed piece or its star, which is deleted;
* a seam at M, which is deleted;
* a forward or starred block record, which contains only its own mark by independence. ✓

Length, switch count, boundary letters and sheet are identical for every block, because the start and end lifts are fixed
and L is on both sides. So ν depends only on (i,k). Parity follows from `γ_ik=(X_iX_k⁻¹)γ_kk` (review C). Portal exclusion
needs only the `O(p^(η+δ))=o(√p)` letter bound. ✓

**Replay** (one process, under 2 GB, under 90 s, `mktemp -d` scratch, not committed). At `p=1000033`, `c=0.2`:
* 12,107 cells `(d,x,y)`, against the scale `c²p=40001` (the constant is about 0.3, as expected).
* For every cell: determinant p, I mod 2, matching diagonal classes mod 4 after sign, and **distinct lines (d:x) mod p**.
  Zero failures.
* For 20 random cells, an explicit shear-group X with bottom row on the line, and `Y=DXN⁻¹` integral in Γ(2) with
  determinant 1. 20 of 20 realized.

This checks the arithmetic of the realization, not the geometry of the tile overlap or the clearance.

## 2. Stress points (no failure)

* A mark equal to a turn in L, or to `row(M)`. Both are handled.
* A selected loop whose *star* record contains another selected mark. Its edge is excluded by independence.
* The spare's mark lying in W. It is excluded by construction.
* The H-variant pieces `Q_l`. These are fixed pieces whose turns are deleted.
* Different i inside the same W. Deletion runs over all of I.
* `S₀=∅`. This is the all-spare return.

## 3. Form and scope fixes

* **G1 (§0, required).** §0 still presents §5 as the extension. It carries the "§5 candidate HEADLINE", the `2^(p^η)`
  STATUS clause, the Siegel label and "Review of §5 owed".
  * Add a §6 Result/Label/Scope.
  * §6's label is PROVED rel. the §1 inputs (Duke via M), the CONTROL §4 endpoint *construction* (G2), the totient
    estimate and the divisor bound. It needs **no Siegel**.
  * Set Triage and STATUS delta per §4 below.
  * Review C's F1–F6 are still open: two §0 blocks, prefix-freeness, the "logarithmic" wording, and the parity identity.
* **G2 (§6, "Many ordinary cells").** State that CONTROL §4's endpoint and clearance are used outside its theorem. Say
  that the clearance is uniform in a,b because only `b+h=2l−ω` and `T≥T₀` enter. Say that T is bounded here and that c is
  fixed after the hierarchy.
* **G3 (§6 Assembly, last sentence).** "with the same W but not necessarily the same winding" reads as contradicting the
  Theorem's "ν can be made the same across all i,k". Say which winding is meant.
* **G4 (§6 Theorem).** Add the lower bound `ν≫p^η`, or more precisely `ν≍p^(η+O(δ))` (each block has at least one switch
  per tape). The common winding is reached by padding to m blocks, so the selection budget is paid for linearly in winding.
  Without this, "at one winding" can be misread as cheap selection.
* **G5 (§6 Scope / Limit).**
  * `T_f` is a set of f-tape row lines only. It does not control g turns, powers, letters between turns, ET rows or
    divisor witnesses.
  * W is uncontrolled, has density about `p^(−ρ)` in `ℙ¹(𝔽_p)`, and is not shown to meet any Type I/II label.
  * Everything goes through one hub M, with no disjointness.

  Most of this is already in the Limit paragraph. Repeat the W and ν points in §0 Scope.
* **G6.** Keep §5, but say that §6 is the substantive extension and that §5's count is a rearrangement count.
* **G7 (marks).** Note the seam case, where the mark is `row(M)` and is deleted.

## 4. STATUS gate: should §6 enter STATUS?

No. These reasons are about scope, not correctness:

1. **It does not touch the bottleneck.** STATUS and FRONTIER locate the difficulty in selection at the *minimum* odd
   winding, and §6's Limit concedes the point: the flexibility is built from replaceable padding loops at a hub, and the
   winding grows like `p^(η+O(δ))` with the selection budget. A strong number theorist reading STATUS already learns that
   subpower odd windings are abundant and flexible (row 84–85, line 26 Assessment). They would miss nothing about ES.
2. **The table is not aimed.** W is whatever survives the deletions. A projected turn is one coordinate of SWITCH (a row
   line), not an ET row with divisor witnesses, and nothing places any Type II/I label in W. "Arbitrary subsets of turns at
   one winding" placed in STATUS would invite the misreading that turns needed for winding one can be selected.
3. **It is not a record.** No quantity in STATUS improves. The `p^(19/23)` clause measures distinct anchors and
   edge-disjoint middles; §6 has neither (one hub, no disjointness).
4. **It does have value as a method counterexample.** At a fixed subpower odd winding with prescribed small-window ends and
   no internal portals, the presence or absence of each turn in a near-linear table is independently controllable. So no
   argument that uses only (winding value, ends, first-return property) and counts or pigeonholes projected-turn sets can
   force a turn from such a table. This fits as **one FRONTIER §6 line**, merged with the SWITCH §§5–6 retained-turn
   lines if they share the root cause, triage METHOD-CX. The orchestrator decides.

**Recommendation:** STATUS delta none. A WAVES line, plus optionally the FRONTIER §6 line in point 4.
