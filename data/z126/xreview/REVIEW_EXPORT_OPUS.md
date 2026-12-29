# z126 export consistency audit (Opus, hostile, quick)

Pin audited: `ba805b0c1` (diff `ba805b0c1^..ba805b0c1` of FRONTIER, WAVES, OPERATIONS, STATUS, notes/z125/CORNERS.md).
Scope of this audit: master-file passages against the §0 blocks and cited sections of the notes in `notes/z126/`. It is not a research review: I did not re-audit any proofs or replay any code, and the time limit was about 5 minutes.

**Verdict: ACCEPT-WITH-FIXES.** There is no ES claim, no headline or record change, and no new priority claim. Caps hold:
* STATUS is 250 lines, with one row clarified.
* The WAVES z126 entry is 9 lines.
* FRONTIER §6 additions are merged into the existing blocks.

## Required fixes
* **R1, FRONTIER §7 "Choose an asymmetric exit": overclaim, and the open question was lost.**
  * The new sentence "The paired exclusions at a middle-split minimum (`TILT.md` §5) do not imply an earlier join" has no source.
  * The only source, `notes/z126/CONTROL.md` §7 ("What remains"), says only that re-testing the two first switches at winding three "is not an argument for an earlier successful join". It then poses the question openly: can the (12)-admissible interiors and the TILT (11) shrink misses coexist at that sum minimum without a Type I exit? "Neither a uniform contradiction nor a paying row is proved."
  * Rephrase as a pointer-backed Assessment and keep that open question.
  * Also cite `CONTROL.md` §7 (12) for `λ>√p/(ν+1)`. It is currently attributed to `MIN.md` §§1–3, which supplies only the residue matching.
* **R2, FRONTIER §6 (midpoint block, z126 sentence) and the WAVES z126 `−` line: 3537 is composite (3³·131).** CONTROL §0 lists it under "F3 composites". The adjacent text calls 4545 "composite", so 3537 currently reads as a prime. Write "the composite 3537".

## Recommended (minor)
* **M1. FRONTIER B1, WILD3 entry.** Add the note §0 scope limits:
  * L is fixed above an unspecified threshold;
  * there is no obstruction specific to growing-nonresidue data;
  * strengthened induction hypotheses are covered only if the constructed replies meet them.
* **M2. FRONTIER lattice descent, z126 WILD2.** Add the selected `q|9p+1, q≡11 (36)` and the §1 decoder (including nonprimitive variants). Also add "forces ≥ log-many bounded-index steps, not failure of logarithmic walks" (WILD2 §0 scope). As written, the bold "**any** paying frame" reads broader than the note.
* **M3. FRONTIER COST3 clause.** After "not globally minimal", add "unrestricted odd minimum one on the examples" (COST3 §0).
* **M4. WAVES TIES/DIAMOND bullet.** Change "forces a decrease" to "forces a decrease of the corner product" (DIAMOND R2).

## Checked and consistent
* **STATUS z123 clarification.** "Distinct forward anchors, edge-disjoint middles, not disjoint terminal legs" is supported by `notes/z123/FREEFORM.md` §11 ("distinct attachments and edge-disjoint middles") and by the SYNC §0 STATUS delta.
* **"Last wave included" and campaign state** are updated correctly.
* **WILD3 (BARRIER-BROAD)** has both required parts:
  * a B1 entry in FRONTIER §3 matching the note's proposed export;
  * a §4 checklist line.
* **The other FRONTIER §6 sentences match their notes' §0 scopes:** TWINS, UNROLL, SEED, TRACE, MIN, COST3, DIAMOND/BYPASS, STARS, CORE, SKEW, WILD, SYZYGY, MIX and WILD4. The labels are PROVED rel. §0, with CERTIFIED parts marked.
* **"reduced test only" and the CORNERS §4 erratum** are supported by TWINS §1 (generator controls, §1/§81) and UNROLL §3. The erratum is in the permitted format.
* **WAVES** covers all 22 z126 notes. The R line discloses that the CROSS lane was interrupted, the MIX repairs and lifted holds, and that the export consistency check was pending.
* **OPERATIONS** is consistent with CROSS §0: the pause and resume condition, the quotas, and the "Request blocked" disclosure.
* **Review-coverage claims:** none overstates the notes' §0 Review lines.
