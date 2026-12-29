# Hostile review H of `notes/z126/SYNC.md` §6 (and its §5 interface) at `6e07f0643`

Reviewer: Opus 5.5 (Claude, cross-lab; the author is Astra). Read only:
`git show 6e07f0643:notes/z126/SYNC.md` (whole note, with emphasis on new §6 and the §5 machinery it reuses) and
`git diff bd3e7ac86..6e07f0643 -- notes/z126/SYNC.md`. Context read: CONTROL §§1,3–5, FREEFORM §§11–13 incl. (14),
SWITCH §§1–2, SPLICE §8, STATUS odd-winding row, FRONTIER z115/FREEFORM entry, and the verdict/fix list of
`REVIEW_SYNC_OPUSC.md`. No other diff paths at this commit concern SYNC; there are no new SYNC scripts or data.

## Verdict

* **Mathematics of §6: ACCEPT-WITH-FIXES**, PROVED rel. the cited inputs. I found no gap in the deductions specific to §6
  (cell supply, private marks, independent set, deletions, assembly). The fixes are about scope, form and one
  contradictory sentence.
* **Triage of §6: NULL, at most a scoped FRONTIER §6 line. Not HEADLINE/RECORD. No STATUS §1 clause.** It does not improve
  any quantity in the listed odd-winding row (exponent ε, or the FREEFORM 19/23 count of distinct anchors with
  edge-disjoint middles). It measures a new quantity, "turn-set diversity at a fixed odd winding off the minimum". That
  quantity is cheap once (14) and an ordinary-cell supply are available, and the note's own Limit paragraph says it
  carries no ES content. A reader of STATUS alone would miss nothing important without it. Adding it as a "record" could
  mislead, because exponential counts at fixed winding look like progress but here are not.
* **§5 alone:** I agree with the director and Opus C. Every one of the 2^m returns has the same edge multiset, so §5
  gives no promotion. §6 does answer C's objection: distinct turn sets force distinct sets of visited cells. But the gain
  is in diversity, not in strength.
* No CLAIMED proof of ES, no major flaw, no service issue.

## 1. §6 line by line

**Turn projection.** For `N=Y⁻¹D_pX` we have `N≡(Y⁻¹e₂)·(bottom row of X)` mod p. So the row line is a function of the
cell. f letters right-multiply it and g letters (left multiplication of N) fix it. This is correct and independent of
retiming. Replayed on 2000 random words in `A^±,B^±` at p=1000033: det N=p, and every nonzero row of N mod p lies on the
line of X's bottom row. The definition agrees with SWITCH §1, where `[c:d]` is the bottom row of the incoming chart and
turns exclude projected portals. Star transposes the cell. M is symmetric, so the turns of starred blocks are
determined by the block alone (column lines of its cells at g switches). The note's "record" correctly includes them.

**Cell supply (`C₀=[y,z;d,x]`).**
* *Hand check.* y is unique: d is odd, x is invertible mod d, and y≢0 mod d since 1<d<p. z=(xy−p)/d is odd because
  4|xy. `S⁻¹C₀=[d,x;−y,−z]` is I mod 2 and has det p. Its diagonal product is −dz=p−xy≡1 (4), so after one sign both
  diagonals are 1 mod 4. The rows are proportional mod p, so the row line is [d:x]. Two primitive pairs give
  `|dx′−d′x|<4c²p<p`, so their row lines are distinct. Right multiplication by `B^j` is a bijection of ℙ¹, so
  distinctness survives the shift. If the other S convention (right S) were needed, the row map would again be a
  bijection, so the argument is robust. There are exactly φ(d)/2 even x, via x↦d−x.
* *Replay* (one process, `ulimit -v 1e6`, <90 s, scratch from `mktemp -d`). Primes 100049, 400009 and 1000033, each at
  c=0.2 and 0.45. All of the following held: uniqueness of y, oddness of z, the mod-2 and mod-4 congruences, the
  determinant, proportional rows, the count equal to φ(d)/2 for every d, and **zero** row-line collisions. This was
  1,188 to 61,529 cells per case, n/p≈0.012 at c=0.2 and ≈0.062 at c=0.45, consistent with ≫_c p.
* *Interface with CONTROL §4.* Here T=p/d² ∈ [1/(4c²),1/c²] is **bounded**, whereas CONTROL's (5) regime is d≤c_ε√p.
  This is still inside CONTROL's "T≥T₀" statement. Its ordinary-clearance proof is by contradiction along sequences
  with T→∞ and is uniform in (a,b), so it covers every T≥T₀, not only T→∞. One requirement is only implicit in the note:
  "Im f ≍ L" needs t=L/T≪h, i.e. T≫L. That holds because the hierarchy fixes L before T₀ and c≤1/(2√T₀). (A
  bounded-T reading with L large would give Im f≈T²/L instead, so this order matters.) Two further facts hold: the
  right factor at the overlap is exactly `B^k`, so the row map is the single bijection for the kept j; and S preserves
  Q and normalizes Γ(2). I did **not** re-audit CONTROL §4's compactness and clearance, or the claim that its endpoints
  are stage-zero ordinary compact cells for (14). §6 inherits that status, which is itself reviewed by comparison only
  (CONTROL §0).

**Private turns.** Between N and the first later f switch, the f tape reads one pure power of length O(p^δ). So a mark
r determines row(N) among the 2·O(p^δ)+1 values `r·A^(−k), r·B^(−k)`, and by distinctness N among the kept cells. The
pigeonhole over (two lengths, two switch counts) costs O(p^{4δ}). The mark lies strictly inside the block: L has an f
switch strictly inside it, so the mark never falls at a seam.

**Independence.** Each record has O(p^δ) rows and each row is the mark of at most one loop, so the number of edges is
at most n·O(p^δ) and the average degree is O(p^δ) on every subfamily. Greedy deletion (Caro–Wei/Turán) then gives
≫p^{1−6δ}. Correct.

**Deletions.** I enumerated every f turn of `(P_iZ)(P_kZ)*`:
1. turns on P_i;
2. the seams at M (P_i|Z, block|block, Z|Z*, Z*|P_k*), all with row(M);
3. turns inside forward blocks (their records);
4. turns inside starred blocks (their star records);
5. turns on P_k*;
6. the endpoints O.

Items 1, 2, 5 and 6 are covered by the deletions "for any i". Items 3 and 4 are covered by independence, which applies
to the spare as well. So `T_f∩W=S₀` exactly. Whether a seam is a switch depends only on the end letters fixed by L, so
the seams do not depend on S₀. For the count, |I|≤p^{1/2+o(1)}, and 1/2+2δ<1−6δ ⇔ δ<1/16. Taking 6δ<ρ (here δ<ρ/10)
leaves |W|=⌊p^{1−ρ}⌋ plus one spare. Correct. The restriction ρ<1/2 is unnecessary but harmless.

**Winding and parity (§5 interface).** The same Z goes into both halves. As group elements,
`γ_ik γ_kk⁻¹ = X_iX_k⁻¹ = P_i P_k⁻¹`, with Z cancelling. So the parity is independent of S₀. It is odd at k=i by
THREE §8, because the midpoint sign is fixed by the mod-4 normalization and does not depend on the sheet. For k≠i it
is odd because P_i and P_k end on the same lift. Switch totals are independent of S₀: each block has fixed internal
counts, the seams are fixed by L, and the number of blocks is fixed. So each (i,k) has one ν. Its size is
ν≪p^{η+δ}+p^δ≪p^ε by δ<ε−η, or p^{2δ}+p^{η+δ} in the H version.

The portal exclusion of §5 needs only three things: the new pieces total o(√p) letters (they total O(p^{η+δ})), each
block starts and ends in the letters of L, and each block contains both letters on each tape. All three hold, so the
claimed interface ("uses only the o(√p) bound and boundary/sheet conditions") is accurate. I checked the §5 O and E
exclusion arguments only at the level of this interface. I did not re-audit SWITCH's portal lemma or §2 (1).

**Dependence on Siegel.** §6 replaces §5's loop R, the only use of the class-number formula and Siegel. It uses §§1–3
(M via FREEFORM §12's Duke step) and §5's parity and portal arguments only. **So §6 does not need the class number or
Siegel**, and the label should say so.

## 2. Substance: what §6 is and is not

* *Content.* For a fixed set W of size p^{1−ρ} in ℙ¹(𝔽_p), every subset of size ≤p^η is cut out exactly by `T_f∩W`, at
  one odd ν≪p^ε, portal-free, with prescribed small-window ends. All the realizing returns share the skeleton
  (P_i, P_k, M, L, the spare). They differ only in which ≤p^η short loops at M are inserted. They are pairwise far from
  edge-disjoint, and none is claimed or expected to be minimal. The note's Limit even exhibits a deletable pair of
  spare loops.
* *Novelty is soft.* Given (14) and ≫p ordinary cells with distinct rows, one gets ≥binom(p^{1−5δ},p^η) returns with
  pairwise distinct visited-cell sets at a common odd winding just by pigeonholing loop costs. Exactness via an
  independent set and the deletions is a routine strengthening. The only substantive new input is the explicit
  bounded-T supply of ordinary cells from the CONTROL arms, and that is a supply lemma.
* *Relevance to ES.* SWITCH tests I and II need **pairs of consecutive** turns with matched labels and cores. These
  involve the g tape and the minimum. §6 controls neither adjacency nor labels nor minimality, and W is not
  prescribable. The theorem therefore shows that "turn-set richness at a fixed small odd winding" is free off the
  minimum. That makes it a scoped screen against strategies that try to force ES from such richness, which fits a
  FRONTIER §6 line ("multiplicity and diversity at a common odd winding is cheap off-minimum, even portal-free with
  prescribed ends; SYNC §§5–6"). It is not a STATUS record.
* *Comparison with FREEFORM §11.* §11's ≫p^{19/23} come from distinct forward anchors with edge-disjoint middles from a
  min-cost-flow argument. §6 has one hub and shared exterior legs, so it neither improves nor subsumes §11. **Side
  finding about STATUS (director's call, not a SYNC fix).** The STATUS row and FRONTIER entry phrase §11's multiplicity
  as "≫p^(19/23) prefix-free g words at one common odd winding". Read literally, that is beaten trivially: SPLICE §8
  makes prefix-freeness automatic, SYNC §5 already gives 2^{p^η} such words with prescribed ends, and concatenation at
  O inflates the count without any portal restriction. A reader of STATUS alone is mildly misled about what 19/23
  measures. I recommend rewording it to "≫p^(19/23) paths with distinct anchors (prefix-free g words) and edge-disjoint
  middles".
* *Comparison with SPLICE §8.* Prefix-freeness at equal winding is automatic there. §6 rightly no longer leans on it.

## 3. Required fixes, by location

1. **§0 (all blocks).** Add a §6 Result/Label/Scope.
   * Label: PROVED rel. CONTROL §§1,**3**,4–5 (the §6 realization cites CONTROL §3), FREEFORM (14) and the §12 Duke step
     for M, THREE §8, SWITCH §§1–2 and EISEN as listed. State explicitly that the class-number formula and Siegel are
     **not** used in §6.
   * Scope: one hub, shared exterior legs and spare, not edge-disjoint, not minimal, W not prescribable, `T_f` outside W
     uncontrolled, no labels or adjacency of turns.
   * Remove "Review of §5 owed" and fold this review in.
   * Triage: §6 NULL (optionally a FRONTIER §6 screen line). Replace the candidate STATUS clause with "none". No external
     priority claim; the note already says none.
2. **§6 Assembly, last sentence.** "with the same W but not necessarily the same winding" reads as contradicting the
   Theorem's common ν across all i,k. Write: "with the same W; the common winding ν (now the same for all i,k) may
   differ from the portal-free one".
3. **§6 intro.** Cite `data/z126/xreview/REVIEW_SYNC_OPUSC.md` for the edge-multiset point. State that the improvement
   over §5 is that distinct S₀ give distinct visited-cell sets, and nothing stronger.
4. **§6 cell supply.** Say explicitly that T∈[1/(4c²),1/c²] is bounded and that CONTROL §4 is used for all T≥T₀ in the
   order L, then T₀, then c≤1/(2√T₀) (needed so that t=L/T≪h). Also add the one-line hand check that the right factor
   is exactly `B^j`, so the row map is a single bijection.
5. **§6 Private turns.** Replace "(include the cut before the next f letter if it is a switch)" with a precise rule:
   "the first f-tape cut at or after the f position of N where the adjacent f letters differ". Note that it lies
   strictly inside the block.
6. **§6 Deletions.** Replace "Here and only here 'anywhere' means among the turns" with the explicit list of turn
   locations (items 1–6 in §1 above).
7. **Theorem (minor).** ρ<1/2 can be dropped. "Different turn sets" could become "returns with pairwise different
   `T_f∩W`".

## 4. Coverage

* **Checked by hand:** every §6 deduction listed in §1, the parity identity, the constant hierarchy (δ<ε/3, ε−η, ρ/10,
  1/16, all used), and the turn-location enumeration.
* **Replayed:** the cell-supply algebra and row-line distinctness at 3 primes × 2 values of c, the exact φ(d)/2 count,
  the row-line lemma on 2000 random words, and an |I| sanity count. The script was inline Python in a `mktemp -d`
  scratch directory and is not committed. It contains no asymptotic test, and none is possible since the constants are
  ineffective.
* **Not checked:** FREEFORM (14) and §12 (Duke); CONTROL §4 compactness, ordinary clearance and the "stage-zero ordinary
  compact" status of its endpoints; THREE §8; SWITCH portal lemma; EISEN (5); §§1–3 beyond their §6 interface; the
  §5 E-exclusion beyond its interface.
