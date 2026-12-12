# z89 export — Opus scoped cross-lab consistency review

**Assigned object:** `campaign-z86/z89-export.diff`, sha256
`f6c5320d9b6215c0a6d44fc528791b00279a2bcdc7183f74dbc6d141ead7416e` (verified), 71 lines. It proposes edits to the
masters `FRONTIER.md`, `OPERATIONS.md`, `STATUS.md` and `WAVES.md` against base **`f00cbdc7d`**. I checked the diff
without applying it: `git apply -p0 --check` succeeds on f00cbdc7d. The masters are unchanged between the wave base
6c5c782cd and f00cbdc7d.

**Author:** Astra director. **Reviewer:** Claude Opus. No descendants were spawned and no merges were made.

**Compared against:**
* the notes `notes/z89/PROOF.md` and `notes/z89/OBSTRUCT.md` at f00cbdc7d;
* the six prior cross-lab reviews in `data/z89/xreview/`:
  * PROOF: `REVIEW_PROOF_ASTRA.md`, `REVIEW_PROOF_R2_ASTRA.md`, `REVIEW_PROOF_FINAL_ASTRA.md`;
  * OBSTRUCT: `REVIEW_OBSTRUCT_OPUS.md`, `REVIEW_OBSTRUCT_R2_OPUS.md`, `REVIEW_OBSTRUCT_FINAL_OPUS.md`;
* the fix commits b82e62676 (PROOF, final Astra fixes) and f00cbdc7d (OBSTRUCT, final Opus fixes).

**Verdict: ACCEPT the export as consistent.** Nothing in the diff overstates a note. There is no ES claim and nothing at
the CLAIMED level. Required changes:
* one bookkeeping item: the `R` line must cite this report;
* two recommended wording clarifications in WAVES.

## 1. Final PROOF fixes (b82e62676 vs `REVIEW_PROOF_FINAL_ASTRA.md`): all applied
| Astra R3 item | status in note |
|---|---|
| §1 line 52: "scripted" before the I1_8 emptiness at p≡5 (8) | applied ("the scripted m ≡ 7 I1_8 subclass") |
| delete §9.1 "These are the only words…" | applied ("a particular choice, not all automatic seeds") |
| §11.2: existence of e₀ by CRT/Dirichlet | applied |
| §11 verdict: "not unconstrained"; (ℓ/e₀)=…=(ℓ/p)=−1, not forced to be ≡ −1 | applied |
| §12: degree is p−1; delete the finite-evaluation impossibility (P(2p+1) recovers the coefficients) | applied, with the correction labelled |
| §12: recast the lattice, Heegner and descent dismissals as "no method found" | applied |
| §0 Label/Review: independent replays, R3 cited | applied |
| suggested FRONTIER wording "8/69 words including m=1, none good (45 good elsewhere)" | used in the diff |

The R1 and R2 required fixes were verified as applied by the later Astra reports (§0.1 and §0.2 of the note). I
re-read §§1, 9 and 11 and found no regression.

**Residue, optional.** The note's own §12 "FRONTIER §6 candidate" still contains the clause "transfers swapping only
letters with prime factors in {2} ∪ {primes < q} cannot exit". It lacks the scope p≡1 (8) / positive-character swaps
that Astra R3 asked for *if the clause is retained*. The export does **not** retain it, so the master is fine. Fixing the
note's candidate text is optional.

## 2. Final OBSTRUCT fixes (f00cbdc7d vs `REVIEW_OBSTRUCT_FINAL_OPUS.md`): all applied
* **Required:** the §0 Review line cites the final report. Done.
* **Optional items, all done:**
  * §0 Label now says "rel. `GEOM_LATTICE` Thms 1, 3(b)";
  * bullet 4 has the non-empty-gap reason ρ²/(4ed) ≤ ρ/(4d) < 2ρd;
  * the replay paragraph now says the script checks only the two windows, and the other bounds were Opus-checked;
  * the disproof paragraph names the two exclusions and the t-gap.
* **Not taken, optional:** the remark that the proofs need only p≡1 (4). The stated p≡1 (24) scope is narrower and safe.

The R1 required §0 fix (the referent of "three §4 traps") and the R2 Review-line update are present at f00cbdc7d.

## 3. Line-by-line master check
**STATUS.md.** The only edits are the "Last wave included: z89" line and "Waves z87–89 changed no headline result…".
* This is correct: both notes have `STATUS delta: none`, and their triages are METHOD-CX/NULL and NULL.
* Line count is unchanged (235 ≤ 250).

**FRONTIER.md.**
* The header now reads "through z89".
* One z89 sentence is merged into the existing §6 descent/trap line (z84 EGYPT_DESCENT, z85, z86 ESCAPE, z87, z88). That
  is the right merge target by root cause, as proposed in PROOF §12 and following AGENTS §3 for METHOD-CX.
* The sentence matches PROOF §9.3 and Astra R3 on every point:
  * the prime 322030801;
  * words up to outer reversal, including m=1;
  * seeds with outer letter 1;
  * edges are a common outer letter or a common middle letter;
  * 8 of 69 words reached, 0 good, and 45 good words unreached;
  * "Not the z86 fan graph" (the R2 fix).
* The label "CERTIFIED via lane + independent Astra replay" is correct.
* OBSTRUCT is not in FRONTIER. This is consistent with its NULL triage. The final Opus review allowed "at most" a §6
  one-liner, so adding one is optional.

**WAVES.md z89.** The entry has 5 lines, within the cap of 12, and has all four parts.
* `+` **mark lemma, OBSTRUCT §§4, 6–8.** The bullet matches §7's Corollary:
  * the bound v/t ≪ qL(q), with L(q) = log(3q)(log log(9q))²;
  * t has positive character and is coprime to q.

  Q ≡ 3 (4) and χ(Q) = −1 follow from p ≡ 1 (4) and qQ ≡ 4v (mod p). "The defect can be removed at a changed level, not
  necessarily paid there" is §6's scope.
* `+` **projection theorem, OBSTRUCT §11.** The bullet matches §11:
  * the labels: PROVED rel. GEOM_LATTICE Thms 1, 3(b) and reciprocity, plus EVIDENCE at 200041;
  * at 200041 the hidden triple is the unique invisible one among 82 triples (final Opus replay);
  * "this does not force any triple".
* `−` **PROOF §§9, 11.** The bullet matches §9.3 and §11.4: 8 of 69 words, and 859 failures among 4519 hard primes below
  2·10⁶. Astra R2 replayed the census independently. The bullet also keeps the scope "not a full failure".
* `→` "The all-seed alternative permits an empty solution set" is correct (§11, "Why this is not ES").
* `R` Three Astra reports on PROOF and three Opus reports on OBSTRUCT: the counts are correct.

**OPERATIONS.md.** "Owed (z88)" becomes "Owed (z89): none owed for promoted math". This is correct: nothing was promoted
to STATUS, and every lane has a final cross-lab review. The rest of the paragraph is unchanged.

**Grep sweep.** After the diff, no stale "Last wave z88" or "through z88" remains in README.md, STATUS.md, OPERATIONS.md
or paper/README.md.

## 4. Required and recommended changes
**Required (bookkeeping).** In the WAVES `R` line, replace "Export consistency check pending." with a pointer to this
report, `data/z89/xreview/EXPORT_OPUS.md` (ACCEPT).

**Recommended wording (no change of claim):**
1. **WAVES `+` bullet 1:** "q the least positive nonresidue `3 (4)`" can be misread as "the least nonresidue ℓ, which
   happens to be 3 (4)". OBSTRUCT §4 means the least nonresidue *among integers ≡ 3 (4)*, possibly composite (q = 3ℓ),
   with q ≤ 3ℓ. Suggested: "q the least positive nonresidue ≡3 (4) (not necessarily the least nonresidue)". The `−`
   bullet's "least prime nonresidue `e₀≡3 (4)`" has the same issue. Since e₀ is the least *prime* e ≡ 3 (4) with
   (p/e) = −1, write "the least prime e₀≡3 (4) with (p/e₀)=−1".
2. **WAVES `+` bullet 2:** "`4x−p>2√(pd)`" uses an undefined d. Either write `>2√p` (as in the OBSTRUCT §0 Result; d ≥ 1),
   or "`>2√(pd)`, d as in §11".

**Optional.** The scope of PROOF §12's in-note FRONTIER candidate (§1 above).

## 5. Replays (mine, this review)
I re-ran the lane scripts. These are not independent engines, but they confirm that the numbers quoted in the masters
match the committed code:
* `z89_proof_transfer.py --m1 322030801 13784401 3361` gives (K, reached, good reached):
  * (69, 8, 0) with 45 good unreached;
  * (64, 19, 6);
  * (24, 24, 4).
* `z89_proof_e0.py 840 2000000` gives 4519 hard primes, 3660 fire and 859 fail. The first failures are as stated.
* `-m scripts.z89_obstruct_projection` gives windows and seeds as in §11: x has negative divisors {71, 719}, and the
  first seeds are (None, 23, 11).

Small independent checks (my own code, `/tmp/exz89.py`, not committed):
* **200041.** I checked the triple exactly with Fraction:
  * the residue 121 mod 840;
  * the parametrisation (e,b,t,d) = (71,719,34616,1);
  * (k,H) = (4155,35335), with kH = 4eb²+1 and k² > 4pd.
* **WAVES bullet 1, sign and level part.** For every prime p≡1 (24) below 3·10⁵ and every positive-character
  t < 60 coprime to q, I took the least positive-character w ≡ −p/(4t) (mod q). Then:
  * q | p+4v with v = tw;
  * Q ≡ 3 (4), and χ(q) = χ(Q) = −1;
  * the maximum of w/q was 5.74.

  This is consistent with the claim but is not a check of the asymptotic lemma.

## 6. Not checked
* I did not re-derive the mathematics of the §7 mark lemma, §§9–11 or PROOF §§9–11. For these I rely on the six cited
  hostile reviews, and I spot-checked the statements against the note text.
* No external priority audit, no Lean check, and no new census.
* No other master file beyond those in the diff and the grep sweep of §3.
