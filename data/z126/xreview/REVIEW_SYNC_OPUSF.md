# Hostile review F: z126 SYNC §6 at `6e07f0643` (Opus 5.5, cross-lab on Astra work)

**Verdict: ACCEPT-WITH-FIXES** for the mathematics of the new §6 ("A common table of actual turns"). I found no error in
the main deductions. The fixes concern the missing §0 entries, scope wording, one implicit sheet condition, the order of
choices and notation.

**Triage: NULL, or at most one METHOD-CX line in FRONTIER §6. Not HEADLINE. STATUS delta: none** (§5 below). If the
director promotes it anyway, a fallback clause is given there.

This is **not** a CLAIMED proof of ES or of any family. It says nothing about winding one, Type II, the minimum, or any ES
window, and the note says so. I raised no alert because I found no major flaw and no service issue.

What §6 does: it **answers** Opus C's deflation of §5. The new returns have pairwise different turn supports, so they are
no longer rearrangements of one edge multiset. What it does not do: give label or anchor diversity in the FREEFORM §11
sense, which needs edge-disjoint middles. It also gives no control at the minimum.

## 0. Coverage

* **Read in full:**
  * `git show 6e07f0643:notes/z126/SYNC.md`;
  * `git diff bd3e7ac86..6e07f0643 -- notes/z126/SYNC.md`. The only change is the new §6, 33 lines.
* **No lane scripts or data.** The range also contains BYPASS, TRACE, `scripts/z126_trace_fresh.py` and other review
  files. They come from other lanes and were not reviewed.
* **Inputs read for this review:**
  * CONTROL §§1, 3 (forced steps, crossing supply, row-line realization) and 4 (arm (6), ordinary clearance, order of
    choices);
  * SWITCH §1;
  * THREE §8, the midpoint and star-on-cells paragraphs;
  * FREEFORM §4 ("Different endpoints") and §12 ((14), "Generic negative midpoints"), and the §11 supply sentence;
  * SKEW §1 (the Schreier graph of `Θ\F`);
  * Opus C's SYNC review (`REVIEW_SYNC_OPUSC.md`);
  * STATUS, the odd-winding row.
* **§§1–5 were used as context only.** I relied on reviews A, B and C for them and did not re-audit them.
* **Not checked:**
  * the proof of FREEFORM (14), the hierarchy internals and what "stage-zero ordinary" means beyond FREEFORM §12's
    sufficient description;
  * Duke;
  * the CONTROL §4 ordinary-clearance proof as an independent proof. I read it and replayed the arm geometry
    numerically, but not the lattice/no-rational-limit compactness. CONTROL §0 itself says that step was reviewed only by
    comparison with FREEFORM §13;
  * EISEN §13 σ, and star on the character cover beyond the algebra;
  * any instance of the asymptotic construction. It is ineffective; no feasible p tests ordinariness.

## 1. Line-by-line check of §6

### 1.1 Definitions

* **Row line of a cell.** `N=Y⁻¹DX` with `D≡diag(0,1)` mod p, so `N` mod p is `(Y⁻¹e₂)·(X₂₁,X₂₂)`. This has rank one, and
  its row space is the bottom row of X. Consequences:
  * Left multiplication by anything invertible mod p leaves the row line unchanged. So the "up to a left shear-group
    element" ambiguity later is harmless.
  * f letters multiply on the right, and g letters act on the left. ✓
  * It is a downstairs invariant: under `X→γX` with `γ∈Θ`, `γ₂₁≡0`, the row scales by `γ₂₂`. ✓
* **What this means.** The row line is exactly the downstairs f label, i.e. a vertex of the right Schreier graph of
  `Θ\F` (SKEW §1; FREEFORM §4 "Different endpoints"; `[F:Θ]=p+1`). So `T_f` is **the set of Schreier vertices at which
  the f walk changes letter**. The note should say this (F3). It makes clear that W is a set of downstairs f
  quadrangles, and that the rows `[0:1],[1:0]` (projected portals) cannot be turns by SWITCH §1.
* **Context-independence.** A turn's row depends only on the cell at which the f tape changes letter. That is the
  f quadrangle occupied between the two f letters, and g letters do not change it. Hence the turn record of a fixed loop
  at M is the same in every context, except possibly at its two seams, which are at M. This is the key point that makes
  the bookkeeping exact. ✓

### 1.2 Many ordinary cells with distinct row lines (the priority item)

* **Arithmetic of C₀.** `y≡p x⁻¹ (mod d)`, with exactly one even representative in `(0,2d)` (d odd). `xy−p` is odd, so z
  is odd. `det C₀=p`. Explicitly `S⁻¹C₀=[d,x;−y,−z]`, which is I mod 2. Its diagonal product is
  `−dz=p−xy≡1 (mod 4)` since `4|xy`, so `d≡−z (mod 4)` and a common sign makes both 1 mod 4. ✓ Replayed on every cell
  (§3).
* **Count.** Exactly φ(d)/2 even x, via `x↦d−x`. The sum over odd `d∈[c√p,2c√p]` is `≍c²p`. Replay gives
  `cells/p≈0.31c²`. ✓
* **Distinct lines.** With `d,d′≤2c√p`, `0<x<d`, `0<x′<d′` we get `|dx′−d′x|<max(dx′,d′x)≤4c²p<p`. So collinearity mod p
  forces `dx′=d′x`, and primitivity then forces equality.
  * The note writes "`d,x≪c√p`". It should state the explicit bound used (F5).
  * Replay: 0 collisions for 4c²∈{0.0036,…,0.81}, but **1,323 / 15,499** collisions at c=1, 1.5 (p=100049). The
    hypothesis is operative, not decorative.
* **Arm (6) without prescription.** Here T ranges over `[1/(4c²),1/c²]`, which is bounded but large. CONTROL's
  construction uses only (a,b,T), not an itinerary.
  * I checked that `g=C₀f` identically: `df+x=−d T/(h+it)` gives `g=b+h+it=2l−ω+it`. ✓
  * Undoing S on the g side: `SQ=Q` and `S F S⁻¹=F`. The local relative matrix is
    `S⁻¹γ_g⁻¹C₀γ_f=(S⁻¹γ_g⁻¹S)(S⁻¹C₀)B^j`, so the row line is `[d:x]B^j`. ✓
  * The "initial" chart pair from the row-line realization need not intersect. Only the endpoint pair does, and that is
    what is used. ✓
* **Replay of the geometry** (§3). On 400 cells each at p=100049 and p=1000033 (c=0.03, 0.05; L=40; ω=2−√3):
  * the f endpoint lies in a pure `B^j` translate of Q;
  * the g word is `B^(−l)` followed by an A-letter, with at most 5 letters;
  * both local points are interior, with clearance ≥0.038;
  * `|2j−(a+T/h)|≤3.2`;
  * the local relative matrix has det p, is ≡I mod 2, has diagonals with a common sign mod 4, and maps the f point to
    the g point;
  * the realization `X∈F` with bottom row on the line gives `Y=DXN⁻¹` integral, det 1, `Y∈F`, `Y⁻¹DX=N`.

  0 failures.
* **Stress test of the order of choices.** With L=4 and c=0.1 (T≈25–100, so T not ≫ L), **125/306 and 162/400 cells
  failed**: the f point is not in a pure `B^j` tile, or no t in the window is clear. This is not a counterexample. CONTROL
  fixes L before T₀, and SYNC takes c after T₀. It does show that the §6 sentence "Take c small after fixing the §1
  hierarchy so that `T≥T₀(δ)`" carries real weight and should spell out the order `ω,L → J_*,θ,r₀ → T₀ → c≤1/(2√T₀)`
  (F5).
* **Ordinariness.** CONTROL §4's no-vertical-row argument is a compactness argument over sequences with T→∞, and
  `a∈(0,1)`, `b∈(0,2)` enter only through translations. So "all endpoints with `T≥T₀` are ordinary" is uniform in a,b,
  and bounded T in `[T₀,4T₀]` is covered.
  * The witnesses lie in the arm compacts already included in `J_*` in §1 (Im f ≍ L, g by bad approximation). ✓
  * The bad-approximation step `|w+v(2l−ω)|≫1/|v|` against `O(1/√T)` with `v=o(√T)` checks. ✓
  * This inherits CONTROL §4's review status (see §0). It is **not** independently verified here.
* **Pigeonhole on j.** `j≪T≪1/c²`, so there are `O_c(1)` classes. Replay: 49–52 classes at c=0.05, largest about 1/16 of
  the sample. Right multiplication by a fixed `B^j` is a bijection of ℙ¹, so distinctness survives. ✓
* **Internal priority (not external).** FREEFORM §4/§11 already give ordinary strong-anchor cells with distinct f
  labels, `≫(p/U²)^δ` per midpoint with `δ>19/23`. The "f label = row line" principle is FREEFORM §4 and SKEW §1. As far as
  I can see, the new ingredient here is a family covering a **positive proportion** of all p+1 labels, by running the
  CONTROL arm at the scale `d≍c√p`. Cite both (O1).

### 1.3 Private turns and the independent list

* **Mark.** This is the first f switch at or after reaching N. It exists, because the trailing L contains both letters on
  f. Between N and the mark the f tape reads one pure power of length `O(p^δ)`. Inverting it gives at most `2·O(p^δ)`
  rows at N for each mark, and rows at N are injective in N. ✓
  * Pigeonhole on (two lengths, two switch counts) costs `p^(4δ)`, leaving `p^(1−5δ)`. ✓
* **Records.** These are the f turns inside `V_N` and inside `V_N*`, with M star-fixed since M is symmetric. Each has
  size `O(p^δ)`.
  * Edges: on any subcollection the number of edges is at most `Σ|record|`, because marks are distinct, so each record
    entry hits at most one mark. Hence the average degree is `O(p^δ)` hereditarily.
  * Greedy minimum-degree deletion gives an independent list of size `≥n/(2D+1)`, here `p^(1−6δ)`. ✓
* **Deletions.**
  * The seam row is that of M: one row. The O endpoint row is `[0:1]`, which cannot be a turn anyway.
  * Turns on `P_i,H_i` and their stars: `|I|·O(p^(2δ))`.
  * By the divisor bound, `|I|≤c√p·p^(o(1))`.
  * Survival needs `1/2+2δ<1−6δ`, i.e. δ<1/16 ✓, and then `6δ<ρ` ✓.
  * H_i has `O(p^δ)` loops `B_l` of `O(p^δ)` switches each, so `O(p^(2δ))` ✓. Only switches are counted, not the long
    runs ✓.
  * The exterior pieces are fixed before the loops, so W is independent of (i,k). ✓
* **Exactness.** The turns of `(P_iZ′)(P_kZ′)*` lie in exactly these places:
  * internal turns of `P_i`, of the blocks, of the starred blocks, and of `P_k*`;
  * seams, all of which are at M.

  So `T_f∩W=S₀`: the marks of S₀ occur in their forward blocks; no other W row occurs, by independence (including the
  spare's record) and the deletions. ✓ The empty set (all spares) is included. `binom(⌊p^(1−ρ)⌋,⌊p^η⌋)` requires
  `η<1−ρ`, which holds since `η,ρ<1/2`. ✓

### 1.4 Assembly, parity, portals

* **Switch count.** The blocks have equal tape lengths and switch counts, and every boundary letter is fixed by L. So the
  switch total is independent of S₀, and ν depends only on (i,k). ✓
  * `ν≪p^(δ)+p^(η+δ)≪p^ε`, since `δ<ε−η`. ✓
* **Parity, an implicit condition.** §5's parity proof needs `P_iZ′` and `P_kZ′` to end on **one character sheet**. Here
  that holds because every `V_N` is `L·(fixed lift → fixed lift)·L`, so all blocks have the same character effect and Z′
  does too. The note supplies "a fixed choice of start and end lifts at M", but the Assembly paragraph never draws the
  conclusion. Then `γ_ik=(X_iX_k⁻¹)γ_kk`, where `X_iX_k⁻¹=P_iP_k⁻¹` has trivial character and `χ(γ_kk)=−1` (THREE §8).
  So ν is odd for every (i,k) and every S₀ (F6). ✓
* **No internal O or E.** §5's run-length arguments use only that the non-exterior runs total `o(√p)`. The new pieces
  total `p^η·O(p^δ)=o(√p)` ✓, and L on both block ends blocks run mergers ✓.
  * The (14) connectors are arbitrary directed paths and might in principle pass through a portal. The run-length
    argument excludes that anyway, because an internal O forces `4rt>p`. No avoidance property of (14) is used. The note
    could say this explicitly (F6).
* **Symmetry and the H variant.** At i=k the return is symmetric by construction. In the H variant, W is the same and
  there is one winding for all (i,k,S₀). That winding may differ from the P-variant's `ν_ik`, which is what "not
  necessarily the same winding" must mean (F4).
* **"Limit" paragraph.** Discarding two identical spare loops keeps the end sheet (χ²=1), so parity is kept. The switch
  count drops by a multiple of 8, consistent with equal sheets. The statement is correct but unexplained (F8).

## 2. Substance: what §6 adds, and what it does not

1. **It fixes the specific deflation.** For fixed ends, distinct S₀ give returns with different sets of turn quadrangles,
   hence different edge supports. A cut or flow cochain no longer evaluates them all identically.
2. **Most of the support is still shared.** All returns at fixed (i,k) share the exterior pieces and the hub M, and
   contain `≥p^η−|S₀|` copies of one spare loop. Two returns differ only in `|S₀ΔS₀′|` blocks of size `O(p^δ)`. There are
   no disjoint middles and no new anchors in the FREEFORM §11 sense. The note says this.
3. **No targeting.** W is whatever survives the construction. A preassigned row, such as a SWITCH label u that would
   matter at the minimum, need not be in W. The note says this too ("No freedom to prescribe where the test set lies";
   "Limit").
4. **The mechanism is soft.** Once (14) and a positive proportion of ordinary labels are available, exact control within
   a sparse table is bookkeeping: hereditary sparsity plus deletion. The real input is the ordinary-cell family of §1.2.
   That is a modest supply lemma, whose ordinariness rests on CONTROL §4 relative to FREEFORM.
5. **No relevance to the ES bottleneck.** Every choice sits at subpower winding on replaceable loops. None of it bears on
   the minimum, where the ET content lives (SWITCH §§1–2, CORNERS §§2–3). The note's own "Limit" makes exactly this
   point.

**Applications tested.**
* As a falsifier for support hypotheses away from the minimum, it works. Any proposed obstruction of the form "first
  returns at a fixed odd subpower winding, with prescribed small-window ends and no portals, must (or cannot) turn in a
  given set of f quadrangles" is refuted inside W, for sets of size ≤p^η.
* As a positive tool towards a window it does nothing: it gives no divisor witness, no ET row and no minimum.

## 3. Replay

**Setup.** One process, `ulimit -v 1000000`, `timeout 90`, about 36 MB RSS, well under 90 s, scratch in
`mktemp -d /tmp/z126syncF.XXXXXX`, not committed. The script is summarized here rather than committed, as instructed.

* **Primes.** p=100049 and p=1000033, both 1 mod 4.
* **All cells**, for c∈{0.03, 0.05, 0.1, 0.2, 0.45, 0.6, 1.0, 1.5}: y unique and even, z odd, `det C₀=p`, `S⁻¹C₀`≡I mod
  2 with diagonals of common sign mod 4. Every cell passes.
* **Row lines.** No collision when 4c²<1. Collisions occur at c=1 and c=1.5: 1,323 and 15,499 at p=100049, 13,640 and
  155,546 at p=1000033.
* **Geometry of CONTROL (6)**, on samples of ≤400 cells, with ω=2−√3, l chosen so that `3≤2l−b<5`, and t scanned over 41
  points of `[L/T,2L/T]`:
  * f and g are reduced to Q by the Γ(2) side algorithm, keeping the tile matrices;
  * I checked that `g=C₀f` holds, that `γ_f=B^j`, and the form and length of the g word;
  * I checked the clearances of both local points, the local relative matrix (det, mod 2/4, maps point to point), its
    row line `[d:x]B^j`, and the realization `X∈F`, `Y=DXN⁻¹∈F`, `Y⁻¹DX=N`.
* **Geometry results.**
  * L=40 with c=0.03 and 0.05: **0 failures** in 23, 82, 273 and 400 cells. `|2j−(a+T/h)|≤3.21`. Number of j classes:
    22–99.
  * L=4 with c=0.1 and 0.2: 40–47% of cells failed (non-pure f tile or no clear t), because T is not ≫ L. This bears on
    the order of choices only.
* **Not replayed:** ordinariness (marked-lattice clearance), (14), and the assembly itself (asymptotic; infeasible).

## 4. Falsifiers and stress points tried

| attack | outcome |
|---|---|
| left-factor ambiguity changes the row | no: row space is left-invariant mod p |
| need 4c²<1? | yes, operative (collisions at c≥1); satisfied since c is small |
| j varies with the cell, so `B^j` merges lines | handled by pigeonhole (O_c(1) classes) |
| arm at bounded T fails | only if T is not ≫ L; the order of choices excludes it (make it explicit) |
| W row hit at a seam, at the O endpoint, in an exterior piece or star, or in the spare | all deleted or excluded |
| W row hit in a starred selected block | excluded: records include stars |
| sheet drift between `P_iZ′` and `P_kZ′` | excluded by fixed lifts, but not stated in the Assembly |
| (14) connector passes a portal | excluded by run lengths (4rt>p), independently of (14) |
| deletion count beats the table | no: needs δ<1/16 and 6δ<ρ, both imposed |
| g words not distinct | distinct f word ⇒ distinct g word (`F=D⁻¹ o(G) D`); equal lengths ⇒ prefix-free |

## 5. Labels, scope, STATUS gate

* **Label.** PROVED rel. the §1 inputs is correct:
  * CONTROL §§1, 3–4, including the §3 row-line realization and the §4 arm and ordinary clearance;
  * FREEFORM §§6–12 with (14), and Duke for M;
  * THREE §8 and SWITCH §§1–2;
  * EISEN as cited;
  * the divisor bound and the elementary totient sum.

  It is ineffective and internal only. §6 does **not** use §5's class-number/Siegel loop R, though Duke via §1 remains
  ineffective. The §0 label should say which inputs §6 uses (F1).
* **Scope.** As written, it is precise about the repeated hub, the non-prescribable table, "not ET rows" and "not at the
  minimum". It should add that this answers the §5 multiset deflation but gives no edge-disjointness or anchor diversity
  (F4).
* **STATUS gate.** Would a strong number theorist who reads only STATUS be misled, or miss something important, without
  §6? **No.**
  * The result is a support-flexibility lemma at subpower winding. It changes no record, target or barrier listed in
    STATUS.
  * Next to the existing clause "≫p^(19/23) prefix-free g words", a clause with `binom(p^(1−ρ),p^η)` would make the
    misreading Opus C warned about worse.
  * Recommendation: NULL (WAVES line). Optionally a FRONTIER §6 METHOD-CX line, merged with the §5 line Opus C
    proposed: "Away from the minimum, multiplicity and turn support of first returns are free: at prescribed
    small-window ends and one odd ν≪p^ε, every ≤p^η-subset of a fixed table of ⌊p^(1−ρ)⌋ f labels is exactly the
    in-table turn set (`notes/z126/SYNC.md` §§5–6). Hypotheses must concern the minimum or count disjoint supports."
* **Director's note on the existing STATUS row.** The odd-winding row's "≫p^(19/23) prefix-free g words at one common
  such odd winding" is numerically dominated by trivial counts: SPLICE §8, and SYNC §5 with 2^(p^η). Its real content is
  distinct anchor labels with edge-disjoint middles (FREEFORM §11). I recommend saying so in the row. This is a wording
  clarification, not a refutation.
* **Fallback clause, only if the director promotes regardless.** Rough wording: "even with prescribed small-window ends,
  one odd ν≪p^ε (depending on the ends) admits first returns avoiding both internal portals whose f turns realize
  exactly any ≤p^η-subset of a fixed table of ⌊p^(1−ρ)⌋ downstairs f labels (`notes/z126/SYNC.md` §6, rel. §0 incl.
  Duke; repeated hub, table not prescribable, no disjoint middles, not at the minimum; cross-review owed)."

## 6. Required fixes (by location)

* **F1 (§0).** Add a §6 Result/Label/Scope/Review/Triage, as in §5 of this review:
  * the label lists the §6 inputs (CONTROL §3 realization and §4 (6)/clearance, (14), Duke via M, divisor bound) and
    states that §6 does not need §5's Siegel loop;
  * Review cites this file;
  * remove the stale "Review of §5 owed" and "§5 candidate HEADLINE" (Opus C F1);
  * Triage: NULL, STATUS delta: none.
* **F2 (§6 intro).** "Here we replace that part of the proof" reads as if §5 were withdrawn. Say instead: "§5 stands as
  stated; §6 is a separate theorem obtained by replacing the block string Z".
* **F3 (§6 definition and Theorem).** Identify projected rows with downstairs f labels, i.e. vertices of the Schreier
  graph of `Θ\F` (SKEW §1, FREEFORM §4), and `T_f` with the set of vertices where the f walk changes letter. Note
  `W⊂ℙ¹(𝔽_p)∖{[0:1],[1:0]}`. In the Theorem, say "a set W of rows (f labels)", not "of projected f turns".
* **F4 (§6 Theorem).**
  * Write `ν≪_{ε,η,ρ}p^ε`, depending on (i,k) but not on S₀. In the H variant there is one ν′ for all (i,k,S₀),
    possibly different from `ν_ik`.
  * Add the consequence: at least that many distinct equal-length, hence prefix-free, g words with pairwise different
    turn supports. This answers Opus C's multiset point, but gives no edge-disjoint middles or anchor diversity.
* **F5 ("Many ordinary cells").**
  * Replace "`d,x≪c√p`" by the explicit `d≤2c√p`, `0<x<d` ⇒ `|dx′−d′x|<4c²p<p`.
  * Display `S⁻¹C₀=[d,x;−y,−z]`.
  * State `T∈[1/(4c²),1/c²]` and the order `ω,L → J_*,θ,r₀ → T₀ → c≤1/(2√T₀)`. My replay shows that the arm fails at
    T≈L, so the order matters.
  * State that the CONTROL §4 clearance is uniform in `a∈(0,1)`, `b∈(0,2)` for `T≥T₀`.
  * Flag the inherited CONTROL §4 review status.
* **F6 (§6 Assembly).**
  * State that every `V_N` has the same character effect (fixed lifts at M). Hence `P_iZ′`, `P_kZ′` end on one sheet,
    and the parity follows from `γ_ik=(X_iX_k⁻¹)γ_kk`.
  * State that the portal exclusion does not use any avoidance property of (14): run lengths suffice.
* **F7 (notation).** Each of these is used for two things:
  * `T_f` against `T=p/d²` and `T₀`;
  * j, the shift, against j, the §1 winding;
  * d, the cell label, against `d=4us−p` in I;
  * c against `c_ε`;
  * z in C₀ against z in M;
  * the block count: `⌊p^η⌋` here, `⌈p^η⌉` in §5.
* **F8 (§6 Limit).** Justify "discarded … without changing winding parity": the end sheet is unchanged (χ²=1), and the
  switch count drops by a multiple of 8.

## 7. Optional

* **O1.** Internal priority: cite FREEFORM §4 "Different endpoints" and §11 as earlier supplies of ordinary cells with
  distinct f labels, and say that the new part is the positive-proportion family at `d≍c√p`.
* **O2.** State the hereditary-sparsity/independent-set step as a lemma. It is reusable.
