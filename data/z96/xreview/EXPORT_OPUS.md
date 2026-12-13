# Opus scoped consistency audit — z96 export diff

**Object:** `.pi/side-agents/campaign-z86/z96-export.diff` in the main checkout (sha256 `6a5a3bfa…f2ad9d`, 71 lines), read
against base `a4d52021fc653d698598da11db133fc43071b4f8`. `git apply --check -p0` applies cleanly at that base. The diff touches
FRONTIER (header and one §6 bullet), OPERATIONS (Owed line), STATUS (header and campaign range only) and WAVES (new z96 entry).
**Sources:** `notes/z96/SIGNS.md` and `notes/z96/CONV.md` at a4d52021; the five reports `data/z96/xreview/REVIEW_{SIGNS,SIGNS_R1B,CONV,CONV_R1B,CONV_R1C}_OPUS.md`.
**Scope:** consistency of masters with notes and reports only. This is not a math re-review. SIGNS is checked only through R1b
(`4b1af484c`). WIDE is excluded.

**Verdict: CONSISTENT, no required fixes.** There is no STATUS promotion: STATUS changes only the wave number and the range
`z86–96`. No ES claim is made.

## Checks

* **Post-review note edits.** `git diff 4b1af484c a4d52021 -- notes/z96/SIGNS.md` changes only §0 labels and the Review
  line, relabels §7 from EVIDENCE to "CERTIFIED (two engines)", cites the replay, and adds "by Vieta jumping" to §8. R1B
  §Verdict row and line 81 explicitly endorse the §7 upgrade. `git diff b21416a2e a4d52021 -- notes/z96/CONV.md` changes §0
  scope, coverage and review text, adds the §7 threshold and nonresidue sentence, and adds the §8 dyadic sentence. These are
  exactly R1C's optional items 1–3. The dyadic sentence is trivially true, since for p>X/2 we have `X^{1−δ}≥p^{1−δ}`. No
  unreviewed mathematics entered either note.
* **WAVES `+` SIGNS.** The statement that conorm similarity requires Type II matches §2. The statement that ratio
  preservation requires a Type I donor matches §7 (II→II) together with §8 (II→I Vieta). Label "rel. signed valuations and
  colour" agrees with §0. The CERTIFIED items check out as follows:
  * 316608 at 3361 matches §3 and the R1a replay (REVIEW_SIGNS_OPUS l.17, 71–72).
  * At 16267729, "both one-sided tests miss" and the (13,59) two-sided exchange match §7 and R1B l.23, 69–74.
* **WAVES `+` CONV.** The §5 criterion is elementary. §7 uses Burgess only for nonemptiness, as R1C §3 notes. "Not exact
  divisibility" matches §7's "Actual gap" (Δ=1 is not forced).
* **WAVES `−` and the FRONTIER §6 bullet.** Each test matches the note and has an independent Opus replay:

  | test | note | independent Opus replay |
  |---|---|---|
  | 3529, eight primes, every ordinary triple met | §2 | REVIEW_CONV l.26–32 |
  | 2521 gaps {23,31,55} | §4 | R1B l.27–28 |
  | 1801, 12 gaps, no q<p | §6 | R1C §2 |
  | almost-all miss of the near-root construction | §8, PROVED, PNT for relative density | R1C §4 |

  The FRONTIER caveats match CONV §2 "Precisely what fails": not well-chosen answers, not new primes, not a larger base.
* **R line.** There are exactly five Opus reports, all on Astra work. "SIGNS incomplete after R1b (reviewed results only)"
  matches SIGNS §0. No WIDE file is present in `notes/z96`. Leaving "Export consistency pending" for the director is as
  instructed.
* **Headers and OPERATIONS.** FRONTIER reads "through z96" and STATUS reads "z96" and "z86–96". The OPERATIONS Owed line
  reads "(z96) none owed for promoted math", which is correct: nothing reached STATUS, and every exported FRONTIER item is
  cross-reviewed. The WAVES entry is 5 lines, within the cap of 12, and sits newest first.
* **Bounded replays at a4d52021.** All four author scripts were run with `ulimit -v 1000000`, each finishing in under 1 minute:
  * `z96_signs.py` reproduces the 3361 line (15/488/420, (2,5), 316608, U,V,m = 16,17,1164, min UV 210, min m 39).
  * `z96_signs_ratio.py` reproduces 98 ordered II options at 16267729 with no one-sided hit, and the (13,59) exchange.
  * `z96_conv.py` reproduces 24 triples meeting T.
  * `z96_conv_shift.py` reproduces the 12 Type I gaps at 1801.

  With exact Fractions I also checked:
  * the 3361 S and P sum to 4/p;
  * both 16267729 exchange triples sum to 4/p, and their negative-slot ratio is preserved;
  * the §8 I→II triple `80·(pab,bd,pad)`, `a=17,b=1,d=50846`, sums to 4/p, with `5439·50846=17p+1`.

## Optional (not required)

1. In the FRONTIER bullet, "Shared-gap transport fails separately at 2521" omits CONV §4's scope, which is one adversarial
   answer per q and not favourable answers. Consider "with adversarial answers, shared-gap transport fails at 2521". The
   WAVES `−` line's leading "adversarial" arguably covers it.
2. Both SIGNS reviews (R1a l.23, R1B l.29) called a FRONTIER §6 line "warranted/suitable". The export follows the note's
   NULL triage and puts SIGNS in WAVES only. This is consistent with AGENTS §3 and is the director's call.
3. AGENTS §3 asks to merge dead ends with the same root cause. The CONV bullet could cross-point to FRONTIER l.1453 (z58
   CONV-II constructions). This is cosmetic.
4. WAVES `+` CONV attaches "rel. Burgess" to §§5,7 jointly. §5 is purely elementary.

## Not checked

* The mathematics beyond spot identities. It is covered by the five reports.
* The rest of FRONTIER/STATUS outside the diff hunks.
* SIGNS work after R1b.
* WIDE.
* Any other checkout.
