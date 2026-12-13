# Opus scoped consistency audit — z98 export

**Assigned object:** the immutable `z98-export.diff` (main checkout `.pi/side-agents/campaign-z86/`, sha256
`7a54a88c…5f7f19`), against base `3437be60b`. It applies cleanly with `git apply --check -p0`. It touches `STATUS.md`,
`WAVES.md`, `FRONTIER.md` and `OPERATIONS.md`.
**Sources compared:** `notes/z98/INDEX.md` and `notes/z98/SEVENTEEN.md` at `3437be60b`, all nine reports in
`data/z98/xreview/REVIEW_*_OPUS.md`, and the director commits `d482a84ee` (INDEX close-out) and `3437be60b` (SEVENTEEN
§§16–17 scope and the erratum in the R2B report).
**Reviewer:** Claude Opus. This is a consistency audit only, not a mathematical re-review. Notes and scripts were authored
by Astra.

## Verdict

* **No overclaim of ES or of any relaxation.** STATUS changes only the wave counter (`z97→z98`, `z86–97→z86–98`). This
  agrees with `STATUS delta: none` in both notes and with every review verdict ("Triage NULL/METHOD-CX, STATUS none:
  agree").
* **FRONTIER §6 line: correct.** It matches INDEX §§9–11, the R1c review §§2,4 and that review's Q3 suggestion.
* **OPERATIONS: correct.** Only `z97→z98` changes; the rest of the line is byte-identical.
* **WAVES: one required wording fix (R1) and one recommended addition (R2).** Every other WAVES clause matches its
  source and its review.
* **Director fixes: correctly applied.** SEVENTEEN §§16–17 now carry the R2B S1 scope, and O1 is applied. The R2B
  erratum is mathematically correct. INDEX coverage ends exactly at reviewed R2a.

## 1. Required

**R1 (WAVES z98, SEVENTEEN `−` line).** The clause "Assessment (§§15–19): no uniform descent to denominator one" has two
problems.
* It drops the scope correction that the director just applied.
* It files §§15–18, which are PROVED (Dirichlet supply; §§16–17 only under `2f′b′>ef`), under an Assessment label.

Read alone, the clause can be taken as a proved or assessed non-existence of a descent. The note claims less (§0, §17
last paragraph, §19 Decision):
* exact cancellation cannot finish when `2f′b′>ef`, which is automatic from the e=f=1 supply starts;
* the case `ef≥2f′b′` is open;
* no forcing rule is known.

This is the only master-file trace of §§15–19. Suggested replacement:

> PROVED (§§15–17, elementary; supply rel. Dirichlet): starts exist at every hard prime, and exact column cancellation
> cannot finish when `2f′b′>ef` (automatic from e=f=1 starts); `ef≥2f′b′` open. Assessment (§19): no forcing descent
> rule found.

## 2. Recommended

**R2 (WAVES omits SEVENTEEN's own §0 headline).** The §0 Result of SEVENTEEN is still the R1a orbit theorem: on
primitive quaternion orbits, a proportion tending to one has power-sized II₁ payments. It is labelled "PROVED (proof
sketch rel. strong approximation, JL+Selberg 3/16 spectral gap, …, Bombieri–Vinogradov)". The R1a review (verdict
table) says "WAVES line only". The z98 WAVES entry does not mention it. Two remedies:
* add half a line, e.g. "PROVED (§3 proof sketch rel. …): power-sized II₁ payments on a proportion →1 of quaternion
  orbit points (integers, not primes)"; or
* rewrite SEVENTEEN §0 Result so that it summarizes the final content and the retire decision.

Either removes the mismatch between the note header and the wave log. The entry stays within the 12-line cap
(currently 6 lines).

## 3. Optional

* **O1 (WAVES INDEX `+`).** "A positive interior determinant suffices for λ≤3" is true (§§1,3). Per R1a S1, however,
  det L>0 ⇔ empty remainder, which asks at least as much as λ≤3, so this is a reformulation. Consider "(equivalent to
  empty remainder; at least as strong as λ≤3)".
* **O2 (INDEX §0 Review line).** It lists "O1–3, S1, P1–2 and Q1 addressed" but not the R2 review's R1. That item was
  addressed by `d482a84ee` (the §13 "restatement" wording).
* **O3 (labels lag the replays; underclaims, harmless).** These items carry "single-engine EVIDENCE" labels although
  each was independently replayed:
  * INDEX §2, replayed in R1a;
  * INDEX §8 (529489, 1714729), replayed in R1b;
  * INDEX §13 controls, replayed in R2;
  * SEVENTEEN §§14,19, replayed in R2B.
* **O4 (WAVES SEVENTEEN `+`).** Could state "p in the six Mordell classes, any e,f≥1" for §10. It could also cite the
  blind shortest-column rate 0/140 (R2 review §5) next to "known target during design".

## 4. What was checked (claim by claim)

**Headers.**
* FRONTIER header: "through z98".
* STATUS: "Last wave included: z98" and "(`WAVES.md`, z86–98)".
* OPERATIONS: "Owed (z98): none owed for promoted math". This is consistent: everything promoted is reviewed.
  Apart from `z97→z98`, the line is identical (checked mechanically).
* STATUS is 237 lines with no new rows.

**WAVES `+` INDEX.** Checked against INDEX §§1,3,7,13 and reviews R1a §4, R1b §5 and R2 §5.
* §3: det>0 ⇔ empty remainder ⇒ boundary nonempty ⇔ λ≤3 (§1). PROVED elementary.
* §7 "both signs": the q in §7 is the least nonresidue, the row is unpaid (h≥2) and the offset is ℓ=F≠0. This is
  eventual only, with an unstated threshold, rel. Burgess–Vinogradov and P–V. All of this is reflected in the line.
* §13 k=p−2 start: verified exactly at 1201, 2521, 3361 and 285121.
* §13 consequences: wrong sign ⇒ Iz<k and p≤k²+k³/12 (unconditional for wrong-sign splits), and "not iterative".
  Matches the note and the R2 review.

**WAVES `−` INDEX / FRONTIER §6 line.**
* 2521: q=11 is the least nonresidue (2521≡1 mod 8 and mod 3,5,7; 2521≡2 mod 11).
* The 48 second marks are all H−1 for G/D=49. Offset counts are 4,8,12,12,8,4, with 0 paying.
* 285121: two E=5 witnesses (16,4514,6,755) and (171,419,2,295). Free Type II: 0 hits. Type I squared slot: 0 hits
  among 826405, 807706, 810246 and 808797 candidates.
* "Neither prime is an ES failure": 2521 pays at a=4 (Type II at 55). 285121 pays by the §12 mod-15 exit and the §13
  k=3 triple.
* I re-ran the author scripts `z98_index_defect.py` and `z98_index_rays.py` (<5 s each). Their output matches the
  note, the R1c table and the FRONTIER line.
* The CERTIFIED upgrade in `d482a84ee` is justified by the R1c independent engine and its positive controls.

**WAVES `+` SEVENTEEN.** Checked against §§10–12 and reviews R1c and R2.
* §10 (1)⇔(3) is PROVED rel. ideal theory for orders at p∤conductor. It is verified, including 43 212 numeric
  instances in R1c.
* 3361 rows r=1679=23·73 and 1661=11·151: both composite.
* 89→1 at r′=1661: replayed in the R2 review and disclosed as developed with the target known.

**WAVES `−` SEVENTEEN.** The §13 unit-orbit misses at (2521, Z=3) and (3361, Z=9) are CERTIFIED in R2 (orbit by λ powers
and sign only). This matches "entire indicated unit orbit". For the Assessment clause see R1.

**WAVES R line.** There are exactly nine reports, all Opus on Astra work. "INDEX only through R2a, interrupted R2b
excluded" is true:
* the `0778bd397..3437be60b` diff to INDEX is only `d482a84ee` (labels, Review line, the R2-R1 wording);
* no `scripts/z98_index*` change after `0778bd397`;
* §§1–13 are covered by R1a (§§1–5), R1b (§§6–8), R1c (§§9–11) and R2 (§§12–13).

**Director fixes to SEVENTEEN (`3437be60b`).**
* §0, §16 Proposition, §16 chain corollary, §17 Theorem and its closing paragraph, and the §19 Decision now carry
  `2f′b′>ef`, as R2B S1 requires. The §0 wording is essentially R2B's suggestion.
* `2f′b′>ef ⇔ v>2efe′` holds for integers, since v=4e′f′b′−1.
* The new residual-window sentence `−2efe′<t<−2efe′+2efe′/v` is exactly the sign-failure set. It has no integer point
  when v>2efe′.
* The chain corollary requires the hypothesis on *both* moves. This is correct and safer than R2B's phrasing, because
  f′≥3 from the first move itself uses §16 on that move.
* O1 (b′≥2 used) is applied in the §16 proof.

**R2B erratum.**
* "4eb−n=1 impossible": n=pZ² ≡0,1 mod 4.
* Replacement source: p=2521, Z≡3 mod 22, a=e=1, b=(pZ²+11)/4, f=(b+1)/11. Verified exactly for Z=3, 25, 47 and 465:
  integral, (15) holds, 4b−n=11 and f is unbounded.
* The erratum is marked as a director erratum, as AGENTS requires.

## 5. Not checked

* No mathematical re-review of the proofs. Review verdicts were taken as given.
* The independent replays were not rerun; only the author's INDEX scripts were.
* The unreviewed INDEX R2b draft in `RUN/z98-index-1803/` was not inspected.
* Priority was not checked, and FRONTIER passages outside the diff hunks were not read.
* No Lean.
