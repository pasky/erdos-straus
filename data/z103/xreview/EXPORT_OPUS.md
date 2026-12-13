# z103 export consistency audit (Claude Opus)

Reviewer: Claude Opus 5.5. This is a consistency audit only: no reproof, no replay, no origination.

**Assigned diff:** `git diff 8fd4431c0 ed90fbc64 -- FRONTIER.md WAVES.md OPERATIONS.md STATUS.md`.

**Compared against:**
* `git show ed90fbc64:notes/z103/FOURIER.md`, in particular §0 and §§11, 14–17;
* the six review files in `ed90fbc64:data/z103/xreview/`;
* the cited review blobs via `git show`;
* FRONTIER §4 item 14, for the II₁ census quoted in the note.

STOP was absent at the start and at the end.

## 0. Verdict

**CONSISTENT. No required fixes to the master files.**
* Scopes, labels, gate placement and links agree with the note and its audits.
* This includes the **corrected R3a**: the withdrawn O1 equivalence appears nowhere in the masters.
* It also includes the R3b-accepted §§16–17.

There is one recommended fix to the note's §0 Review line, for link accuracy (E1). There are two optional wording items.

## 1. Gate and placement

* **Triage.** The note's §0 says Triage METHOD-CX and STATUS delta none.
* **STATUS.** Only the "Last wave included" line changes. No STATUS row is added. That is right for METHOD-CX and passes the AGENTS §3 test. STATUS has 237 lines (≤250).
* **FRONTIER.**
  * The header is bumped to z103.
  * One clause is merged into the existing §6 dead-end line `(z84, BUDGET_MULTI …)` (§6 starts at line 1377).
  * That is an acceptable root-cause merge, because note §3 explicitly works with BUDGET_MULTI's paid subgroups and §11 extends the same occupancy/subgroup theme.
  * No new §6 line and no §3/§4 barrier entry is added. Correct: the note has no BARRIER-BROAD triage.
* **WAVES.** The z103 entry has 7 lines (cap 12), in the `+ / − / → / R` format, newest first.
* **OPERATIONS.** "Owed (z103): none owed for promoted math", pointing to WAVES z103 R. The rest of the paragraph is unchanged. Consistent: every section has a cross-lab Opus review.

## 2. Line-by-line comparison with the note

| master text | source | check |
|---|---|---|
| WAVES `+` §§1–6: isolated projective rows strengthen the z99 Gram bound and separate at 8089; any b: hitting subbox on 20b axes passes all strengthened tests on ≤b axes; PROVED, finite Fourier + Dirichlet for families | §§1–3, §0 Label; R1 review | ✓ (§2 example and §3 theorem; leakage = isolated rows) |
| WAVES `+` §§7–10: genuine separations at two programmed hard primes, one needing simultaneous translations at even projective size; both have simpler complementary hits; §10 certificate reduces to single-window signed energy | §§7–10, §0 Result, §13; R2, R2b reviews | ✓ (§8 shortcut / tied divisor; even-D family detected by (7) per §11; §13 energy) |
| WAVES `−` §§11–13: after all proper tests pass, any hit is a coprime complementary pair detected by odd Sylow-2 fibre occupancy; strict joint gain on whole windows needs II₁; absent at 3361 CERTIFIED (Python and independent Opus); subboxes and local gains not excluded | §11 ("Completeness relative to proper tests", "Whole windows cannot …"), §0 Label; R2c | ✓ including the I-box exclusion by positive label and the "subboxes not excluded" scope |
| WAVES `+` §§14–15: char-two trace detects strict subbox hits as a polynomial; CERTIFIED its four global XOR totals vanish together at 2521 despite hits (Python and independent Opus counts) | §14 Detector, §15; R3a with erratum | ✓ "detects strict subbox hits" matches the **corrected** §14 statement (equivalence with opposite columns in a proper block, **not** with proper PSD infeasibility, cf. 8089/59). "Four totals" = A and I, each with and without restriction to prime t. The Opus independence claim covers the lists and (9), not (10), as §15 states |
| WAVES `−` §§16–17: same coprime split colliding on reciprocal A and I levels forces the classical p+1 line; off it the stated common-factor Frobenius test needs ≥3 distinct hits, ≥1 per level; supply absent at 3361 | §16 (11) and converse, §17 "Price" and "Adverse check"; R3b | ✓ (R3b brute-forced (11) and the Frobenius minimum; ACCEPT) |
| WAVES `→`: no argument forces a nonzero coefficient at each prime; ES open | §17 Decision | ✓ |
| WAVES `R`: six Opus hostile reviews through §17; R3a optional equivalence withdrawn in R3b; this audit | xreview dir (R1, R2, R2b, R2c, R3a, R3b = 6 files); R3a erratum (commit 2562b49af) | ✓ |
| FRONTIER §6 clause: 20b-axis subboxes pass joint odd-character Gram tests with isolated-row corrections on all ≤b-axis blocks; if all proper tests pass on a hit, it is a coprime complementary pair detected by Sylow-2 fibre occupancy; whole-window strict improvements require II₁ (absent at 3361, CERTIFIED §11, Python + independent Opus) | §§1–3, 11 | ✓ (the "PROVED rel. Dirichlet" label covers the family realisations; §11 is elementary) |
| II₁ census context ("other 26 recorded Mordell II₁ zeros through 10¹¹") | note §11 vs FRONTIER line 401 / GEOM_LATTICE §7.2 (27 on 𝔐 through 10¹¹ incl. 3361) | ✓ consistent |

**No overclaim found.**
* Every master statement keeps the note's qualifiers: programmed examples, "stated relaxations", "whole windows alone", "stated common-factor test", "no universal forcing".
* There is no STATUS headline.
* There is no CLAIMED.

## 3. Corrected R3a: specific check

* The in-tree `ed90fbc64:data/z103/xreview/REVIEW_FOURIER_R3A_OPUS.md` carries the erratum. Its O1 ("proper tests fail iff some strict subbox hits") is withdrawn, citing R3b §0 and note §14. This was added by 2562b49af.
* The masters never state the withdrawn equivalence.
* Note §14 states the correct version and the 8089/59 counterexample.
* **However**, the note's §0 Review line cites R3a as `b208e2299:REVIEW_FOURIER_R3A_OPUS.md`. That blob is the **pre-erratum** text: `git diff` of the two blobs shows exactly the O1 erratum hunk.

## 4. Links

* The masters cite only `notes/z103/FOURIER.md` (§§1–3, 11, 14–17) and `data/z103/xreview/REVIEW_*`. All exist at ed90fbc64. `data/z103/xreview/EXPORT_OPUS.md` is this file.
* The note's §0 Review hashes (`70ac7b4b0`, `dd184a045`, `65b0d3a8d`, `de7b285f5`, `b208e2299`, `828651a79`) all resolve. Their blobs are byte-identical to the in-tree files except R3a (§3).
* Five of the six are side-branch commits, not ancestors of ed90fbc64. They were cherry-picked to the campaign branch under other hashes (38b4fb0fa, 5fd41ad0d, 66cf619d6, 93ab0ba2e, 312d1cdbe). They stay reachable only while those side branches exist.

## 5. Fixes

**Recommended (note §0 only; masters unaffected):**
* **E1.** Cite the R3a review as the corrected in-tree file, e.g. `ed90fbc64:data/z103/xreview/REVIEW_FOURIER_R3A_OPUS.md` or the commit 2562b49af, not `b208e2299`. More generally, prefer in-tree paths or the campaign cherry-pick hashes for durability.

**Optional:**
* **E2.** WAVES `−` §§16–17: "(supply absent at 3361 by §15)" would be more exact as "by the §17 adverse check on the §15 lists".
* **E3.** FRONTIER §6 clause: optionally append "§16: a shared coprime split on reciprocal A/I levels forces the p+1 line (u=1 (★) subfamily)", so the R3b-accepted rigidity has a deep-reference pointer. This is not required for a METHOD-CX/NULL item already recorded in WAVES.

No provider, auth or quota error occurred.
