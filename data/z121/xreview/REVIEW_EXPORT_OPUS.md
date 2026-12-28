# z121 export: independent cross-model consistency audit (Claude Opus 5.5)

Reviewer: Claude Opus 5.5 side agent `z121-rexport`. Author lanes: GPT-6.3 Astra. Read-only on the reviewed work. Only this
file is written.

**Inputs audited (stage 1, draft).**
* `.pi/side-agents/campaign-z121/export-draft.md` (36 lines: WAVES entry, FRONTIER snippets, OPERATIONS, STATUS).
* `git diff 11bdbc0f9..6206e6926 -- WAVES.md FRONTIER.md STATUS.md OPERATIONS.md AGENTS.md`. This is the PACK refutation
  that is already merged: the FRONTIER §6 "Hardy weights" line, the §7 Hardy-exit edit, the STATUS §4 row and the edit to
  the z120 WAVES line. AGENTS.md and OPERATIONS.md are unchanged in that range.
* The notes and reviews at main `6206e6926`. For REM the note is `git show bb0b29683:notes/z121/REM.md`, and for PIVOT
  `git show 51f0a3fb9:notes/z121/PIVOT.md` (these two carry additions whose separate final reviews are still pending).
* Local `campaign-z121/BOARD.md`, `config.json` and `RPLAN.json`, for the OPERATIONS claims.

**Scope of this audit.** I compared every changed master claim with its source §0 and the cited sections, for scope,
label, overclaim, caps and triage. I did not reprove lane mathematics. Spot checks:
* I re-derived the PIVOT §7 order upper bound (`X_{i+2}>t_i X_i X_{i+1}²`, hence `J=O(log log p)`) by reading.
* I replayed the PIVOT §7 arithmetic instance at `p=7905269689`: primality, `qu=pt+w`, `r=4vw−q`, `p>16max(w,r)²`,
  `χ(q)=−1`, least `v`, and both (7) transitions with `δ=5,13`. All pass.
* I replayed `scripts/z121_bank.py`, `scripts/z121_switch.py` and `z121_pivot.py`@`51f0a3fb9` (`ulimit -v 900000`). All
  exit 0, and their outputs match the notes: the 2521 terminal `(111,14,7,8903)`, 33 labels with dual splits at 15 and 35,
  and the 3361 I/II start lists.
* I diffed REM §3 and §§4–6 between the reviewed pins (`a9ee07be0`, `b774e1d91`) and `bb0b29683`. The changes are notation
  and wording only, plus a `§§2,4,5` dependency label.

## 1. Stage-1 findings on the draft (sent to the director as early fixes)

### Major
* **M1 (attribution error).** The draft inserts REM §3 into the FRONTIER §6 WILD line (z86/z110) right after "Not an
  exclusion of long walks or large seeds." In the current file the next sentence is "CONDITIONAL on Dickson, also any
  finite list of single ES denominators `f(p)`…", which belongs to the earlier results. After the insertion it would read
  as part of z121 REM/ESCAPE. Insert after that sentence instead (before "(z88 …OVERLAP…"), or at the end of the line.
* **M2 (pin prerequisites).** Main `6206e6926` lacks several cited files:
  * `notes/z121/REM.md` and the `51f0a3fb9` version of `notes/z121/PIVOT.md`;
  * `REVIEW_REM_OPUS.md` (branch commit `219ac1d52`) and `REVIEW_REM_OPUS2.md` (`e124c4391`);
  * the pending REM §7 and PIVOT §7 reviews.

  Both §0 Review fields still say "pending". The OPERATIONS draft already claims "separate checks of … REM §§4–6 and §7,
  PIVOT §7". The final pin must contain all of these, with updated §0 Review fields.
* **M3 (wrong pointer).** The FRONTIER §7 target says "Selected starts can be trapped (§6)", but the traps are in REM §7.
  (REM §6 is the forced escape, and FRONTIER §6 is ambiguous.) REM §7.1 also shows that one PIVOT (7) step with `δ=13`,
  from odd `u₀`, can land on a trapped site. That is worth one clause, because the target asks for a reset that does
  better.

### Medium
* **F1.** The Defect-resets PIVOT clause "O(p^.489) starts (2) per (t,v) admit the signed two-atom rule" reads like a
  supply count. Give it as an upper bound against the supply: at most `O(p^.489)` of the `≫p^.48988` UNWIND-signed
  launches admit (1), a fraction `≪p^(−.00088)`; at 2521, none of 24 determinant-five starts (CERTIFIED).
* **F2.** Ineffectivity is omitted in two places:
  * REM §2 is explicitly numerically vacuous (`J≥1` needs `p≥4^(10^5)`).
  * HARDY's isolation is ineffective, at astronomically large scales.

  Add "ineffective" to the WAVES REM line and to the FRONTIER HARDY sentence.
* **F3.** The FRONTIER lines omit where the obstructions live:

  | lane | where (from its note) |
  |---|---|
  | HARDY | infinitely many soluble `p≡1 (840)` |
  | ESCAPE | arbitrarily large ★-soluble `p≡1 (840)` |
  | REM §7 | infinitely many ★-soluble `p≡1 (840)` |
  | SWITCH §6 | arbitrarily large `p≡1 (840)` with ★ |
  | FREE | primes soluble by construction |

  HARDY's "within the stated slack; not all starts" is opaque without the note.
* **F4 (labels).**
  * The WAVES blanket "PROVED … unless noted" also covers BANK §4, BUDGET §3 and PIVOT §5, which are CERTIFIED.
  * The FRONTIER "other descents" sentence is labeled "PROVED rel. each §0" but includes BUDGET §§3–4. There §3 is
    CERTIFIED, §3B is CONDITIONAL on Dickson and §4 is rel. Dirichlet GRH.
* **F5.** FOLD is summarized in FRONTIER only by §5. Its every-large-prime result, §3, is missing: at each large `p≡1 (4)`,
  `≫p^.4899` signed first-excess cells, of which at most `O(p^.474)` allow any one-turn through M.
* **F6.** In the REM §3 snippet, "exclude both Type II diagonals through any prescribed cutoff" is ambiguous. The source
  says: no Type II payment with either terminal diagonal `≤H`, for each H. Only the odd Type II diagonal test is at issue,
  not the other ET periods.
* **F7.** The OPERATIONS draft does not quote the user's authorization or give quota before and after the wave. Earlier
  entries do both; BOARD has Codex 2% and Claude 3% at the start.

### Minor
* The header of the "Hardy weights" line points only to the PACK review, and HARDY is now appended to it. Add
  `REVIEW_HARDY_OPUS.md`.
* BRIDGE triage:
  * BRIDGE's §0 triage says "WAVES line only", while the export puts BRIDGE §§1,4 into FRONTIER §6. That is consistent
    with its BARRIER-SCOPED class; record the choice.
  * "the specified double shortening fails" is jargon for "the short interlacing configuration (2) cannot reach winding
    one".
* WAVES `→`: "neither signs nor arbitrarily long finite chains suffice here" is an Assessment; label it.
* WAVES cites "BANK §§2–5", but the BANK §2 requests may be empty: the §0 makes no nonemptiness assertion, and they are
  empty if the least nonresidue exceeds `(8 log log p)^(2−ε)`.
* The z120 WAVES entry was edited for PACK. That is acceptable under AGENTS §2 "Errors", though the WAVES header calls
  entries dated snapshots.

### Verified consistent (no change needed)
* **No ES overclaim.** Every z121 item is scoped (pointwise supply, method counterexample or scoped barrier). `→` says ES
  is open.
* **REM §§1–6** (WAVES `+`).
  * §2 gives `J≍ε log p` steps at every large `p≡1 (4)`, at fixed (q,z), signed, both B exponents changing, stopping with
    `1<h<J₀`.
  * §6 gives a further strict signed drop changing q, z and all four runs at `χ(7)=1`, which includes all hard primes.
  * §4 gives activation at `p>16r²`.
  * No iteration to 1. Matches §0.
* **PIVOT §7** (WAVES `+`, FRONTIER §7 target).
  * Existence: `J≫log log p` signed drops by REM (12) row 1, `r≪p^.4` rel. Dirichlet GRH.
  * Without GRH: only the final sign, and `r≪p^(.5−.00005)`.
  * Elementary `O(log log p)` upper bound for (7) under `0<r<4w, p>16w²`, so "Θ" is fair as stated.
  * "REM §7 traps selected starts … not this existence theorem" agrees with both notes.
* **SWITCH §4.** "otherwise impossible" is correct: `r≥m`, and `r=m` is the "even unrestricted repetition … insufficient"
  case. The draft drops the extra impossibility range `m<r<2m−1`, which only understates.
* **BRIDGE** `⌈3v/5+1/2⌉` with the sharp leading coefficient, and **PACK §§6–8** (absolute-phase lemma, GRH small-quotient
  reduction): match.
* **ESCAPE §8** pays both types on REM §3's planted family (II with large diagonals). REM §3 is unchanged in substance from
  the version ESCAPE used.
* **Caps and STATUS.**
  * STATUS is 249 lines; the draft's STATUS edits are two in-place replacements, no new rows.
  * The WAVES z121 entry is 10 lines.
  * The new FRONTIER §6 "Defect resets" entry is one line; the other z121 additions merge into existing lines by root
    cause.
  * No note proposes a STATUS delta; the single STATUS gate item (PACK refutation, §4) is already in place with its
    review.
* **OPERATIONS claims.**
  * 12 Astra 6.3 xhigh lanes from `11bdbc0f9` at 01:11 UTC (BOARD).
  * RPLAN plan screen.
  * The PIVOT-audit S2–S3 re-enumeration (1005 hard primes, 174 both-sheet misses, least 3049).
  * Three committed lane scripts, which I replayed as well.

## 2. Final verdict at the export pin `904692e1d`

**Verdict: ACCEPT.** No blocking issues. The masters are consistent with the notes and reviews at this pin, with no ES
overclaim.

**Audited:**
* `git diff 11bdbc0f9..904692e1d -- FRONTIER.md STATUS.md WAVES.md OPERATIONS.md`, re-read in full against the source §0
  blocks and sections at the pin.
* `git diff bb0b29683..904692e1d -- notes/z121/REM.md` and `git diff 51f0a3fb9..904692e1d -- notes/z121/PIVOT.md`. These
  later edits are scope, label and notation fixes from the final reviews:
  * REM §7: the "stationary at r=5" wording, the H-budget exclusion and the thin polylog **Scale** caveat; §7.1's
    predecessor meets `p>16r₀²` only.
  * PIVOT §7: inputs re-labelled (PNT/Bertrand; GRH for all signs, UNWIND §12.2 for the final-sign variant); the example
    upgraded to CERTIFIED with an Opus replay.

  None of them invalidates a master claim. No fresh mathematical replays at this stage, as instructed; the stage-1 replays
  in the header stand.

**Main contains what is intended.** `904692e1d` is on `main` and descends from `6206e6926`. It contains:
* all 12 `notes/z121/*.md` (REM, and PIVOT with §7);
* 16 reports in `data/z121/xreview/`, now including `REVIEW_REM_OPUS{,2,3}.md` and `REVIEW_PIVOT_OPUS2.md` (verdicts
  ACCEPT-WITH-FIXES; R5 retracted in PIVOT_OPUS2);
* `scripts/z121_{bank,pivot,switch}.py`.

The REM and PIVOT §0 Review fields now point to the §7 reviews; there is no remaining "pending". Every relative link cited
in the masters resolves at the pin.

**Early fixes (§1):**

| fix | status at the pin |
|---|---|
| M1 | Fixed. REM §3 now sits after the WILD/z110 "CONDITIONAL on Dickson…" sentence and before z88; attribution is clean. |
| M2 | Fixed (above). |
| M3 | Fixed. The §7 target cites `REM` §§7–7.1, with the δ=13 single-step trap and its weaker `p>16r²` predecessor condition. |
| F1 | Fixed. |
| F2 | Fixed: "no effective onset" in the WAVES REM line, "ineffective" for HARDY. |
| F3 | Fixed: soluble or ★ scopes for HARDY, ESCAPE, REM §7, SWITCH §6 and FREE. |
| F4 | Fixed. The CERTIFIED sections were removed from the WAVES citations (BANK §§3,5; BUDGET §4; PIVOT §§3–4), and the FRONTIER BUDGET labels are explicit (§3 CERTIFIED, §3B Dickson, §4 GRH). |
| F5 | Fixed: FOLD §3's `O(p^.474)` among `≫p^.4899`. |
| F6 | Fixed. |
| F7 | Fixed: user quote, and quota Codex 2→8%, Claude 3→4%. |
| Minors | Fixed: the HARDY review pointer, the BRIDGE wording, `→` labelled Assessment, BANK §2 dropped. |

**Caps:**
* STATUS is 249 lines; the only z121 STATUS edits are the header, the campaign state and the §4 PACK row.
* The WAVES z121 entry is 10 lines.
* FRONTIER §6 gains one new line ("Defect resets"); everything else is merged into existing lines by root cause.
* The FRONTIER §7 item is an Assessment target, not a STATUS §2 target.

The triage classes agree with each note's §0. Note: PIVOT §7's own triage says "WAVES only", but its use in the FRONTIER §7
open problem is appropriate.

**Non-blocking residual remarks:**
* (a) The FRONTIER "Defect resets" REM clause could carry REM §7's new **Scale** caveat: thin families with polylog bottom
  q, not the `q≍p^.49` regime. "Selected" already prevents a typicality reading.
* (b) The STATUS campaign-state paragraph's Assessment still cites z120 only. Correct, because z121 adds no STATUS-level
  item beyond the PACK refutation.
* (c) The z120 WAVES entry carries the PACK update, which is acceptable as error propagation.
