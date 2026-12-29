# Hostile cross-lab audit B of the z128 master export (Claude Opus 5.5)

Target: `a9bbb80c2` (export commit; master diff `752b47eba..a9bbb80c2` of `STATUS.md`, `WAVES.md`, `FRONTIER.md`,
`OPERATIONS.md`), checked against `notes/z128/*.md` §0 blocks and cited sections at that pin. Author of the export: Astra
(director). Reviewer: Claude Opus, the other lab. Reading and `git show` only; no computation, no reproof of inputs.

## Verdict: ACCEPT-WITH-MINOR-FIXES

There is no serious problem. Nothing claims ES, a large-prime ES or a disproof; "ES remains open" appears in every master
file. Every changed claim has a label and a pointer, and every one I checked matches its note's §0 in label, inputs and
scope. The triage follows the notes:
* four RECORDs: SMALL, OVERFLOW, REMAINDER §§1–3 and WILD;
* one narrow REFUTATION: SCARCITY §§1–2;
* BARRIER-SCOPED entries in FRONTIER §6: SCARCITY §§3–4, CROSSPAY §6 and CUBE §6;
* NULL lines in WAVES only: REVERSE, SWAP, ORBIT, CORNERS, RETUNE, DEFECT, WILD2 and SHARE.

The counts match the pin:
* 15 notes = 13 Astra lanes + director SCARCITY and SWAP;
* 70 review files in `data/z128/xreview/`, matching WAVES `R`. This audit and any other export audit will add to that
  count.

The caps hold: STATUS is exactly 250 lines, and the z128 WAVES entry has 9 lines.

## Priority items

**SCARCITY.**
* §§1–2 support FRONTIER §7, STATUS §4 and WAVES `−` as worded: a power-saving exceptional set, any p-free `x≤Cp` with
  `ω(x)≥c log X/log log X`, both types, and the polylog divisor bound outside `O(X/log^A X)`.
* The refuted object is correctly called a target or question, not a theorem. The BANK supply and the LEAST records are
  explicitly kept.
* FRONTIER §6 and WAVES give the §3 primorial minimum `F/2^{ω(F)}` up to log powers correctly: Type II states (3), `F|x`
  planted, `p≡1 (4)`, almost all.
* The §4 one-step, not-multi-step scope is preserved.

**SWAP.**
* FRONTIER §7 and WAVES match §§0–1:
  * one move;
  * Dirichlet GRH (Lean-checked, unrefereed);
  * Mordell/hard primes;
  * the gain comes from shrinking k and is only the generic `<k/2`;
  * the new credit `≥W>p^.07` exceeds the old `p^c` ceiling;
  * the old Type I primary is polylogarithmic.
* Triage NULL with a FRONTIER §7 target rewording is proportionate. The new §7 target correctly replaces the refuted
  BANK §8 item.

## Required fixes (by location)

1. **`STATUS.md` §1B (negative CF length row) and `FRONTIER.md` ≈l.611, WILD record.** The text says "Opus-reviewed", but:
   * WILD §0 says reviews A–E covered §2.1, the in-note proof of the metrical CF inputs that the record uses, only at
     outline or sketch level;
   * the expanded §2.1 is "not re-reviewed";
   * WAVES `R` says "Supplementary WILD §2.1 audit pending".

   Add "§2.1 metrical-CF proof: cross-review owed (supplementary audit pending)" to both rows, or hold the coefficient
   until that audit lands. A STATUS-only reader must not see an unqualified "Opus-reviewed" here (AGENTS §3 gate).
2. **`STATUS.md` §0, last clause of the almost-all paragraph.** "Separately, §1B gives shifts ≤p^{1/(4√e)+ε} with
   polylog-sized root primes … (OVERFLOW)" drops every cap qualifier, so as written it says almost nothing. It also loses
   z127 LEAST's simultaneous polylog log-cap. OVERFLOW's own delta asked to keep the cap sentence. Restore the qualifiers,
   e.g.: "…at that shift polylog log-cap (z127 LEAST), and with ≤N root primes ≤(log p)^C a log-cap ≤(2θ+ε)log p/N+O((log₂p)^C),
   subpower as N→∞ (z128 OVERFLOW); no cap-only gain."
3. **`FRONTIER.md` §6, SCARCITY entry (z116 REMDESC line).** Change "shares any one of its three **levels** with any mark"
   to "three **labels**": k, m and W are labels, and only k is the level. This matches the note's §4 and WAVES.
4. **`FRONTIER.md` §6 CUBE clause and `WAVES.md` z128 `−` line.** The note's §6 says that outside `P^{.830+o(1)}` inputs the
   nonzero static wings admit **no completion at all** at the indicated denominator. FRONTIER's "exclude even changing the
   ratio" and WAVES' "even changing the ratio can fail at the transposed cut" understate this and are vague. Reword as
   "admit no completion on all but `P^{.830+o(1)}` inputs per dyad".
5. **`STATUS.md` §4, new first bullet.** Replace "The supply and both §1 records stand" with "BANK §8's supply and both z127
   LEAST records stand". Add "(a FRONTIER §7 question, not a claimed theorem)" so the entry is not read as a retracted
   result.
6. **`OPERATIONS.md` z128 block.** "authorized pushing main through z127 (`752b47eba` …), then z128" can be read as
   authorizing a push of z128. Disambiguate to "…, and the z128 wave", unless the user really authorized that push.

## Optional, minor

* FRONTIER §7, CORNERS: write "exact winding three", as in the note.
* STATUS §1D, REMAINDER: the input list omits the bounded-dimension fundamental lemma, which the note uses for roughness.
* FRONTIER §5 cap row (l.1263): the rewrite deleted the z85 §§1–3 remark that projecting away small conductors saves a
  power on the synchronized supply but not the final exponent cost. It also deleted the z120 review-file pointer. Restore
  them if they are still wanted.

## Not checked

* Proofs of any note or input; no reproofs.
* Review files beyond the §0 coverage summaries; I did not verify their pins.
* STATUS and FRONTIER outside the changed passages, beyond spot checks.
* `paper/README.md` and README.
* Priority and onsets.
* The "Export review pending" placeholder, ignored as instructed.
