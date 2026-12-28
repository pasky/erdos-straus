# z124 master export — independent hostile cross-lab consistency review (Opus 5.5 on Astra/director export)

Object: `git diff 903e8d724..86d1b0bea -- STATUS.md WAVES.md FRONTIER.md OPERATIONS.md` (STATUS unchanged; WAVES +10, FRONTIER
three lines rewritten in §§6–7, OPERATIONS pause header). Audited against the final notes `notes/z124/{TILT,DELETE,PATCH,PERIOD,GRADE,OFFAXIS,SPLIT,WILD}.md`
at `86d1b0bea` (§0 blocks, theorem hypotheses and bodies, not just titles) and the scopes and final verdicts of the 14 reports
in `data/z124/xreview/`. Also `AGENTS.md`, `OPERATIONS.md`, `STATUS.md` header/§§0–3, and the local board
`.pi/side-agents/campaign-z124/BOARD.md` (main repo).

## Verdict

**ACCEPT-WITH-FIXES.** No CLAIMED proof or disproof of ES, no ES or eventual-ES claim, no priority claim and no major flaw.
The triage and the decision to leave STATUS §§1–4 unchanged are correct. The FRONTIER rewrites are in place, with no
top-of-file wave blocks. Two of the master-file sentences overstate a scope (R2, R3). One STATUS consistency bump
was missed (R1). R4 and R5 are bookkeeping.

## What I checked, and how

* **Lane coverage.** All eight author lanes on the board (TILT, DELETE, PATCH, PERIOD, GRADE, OFFAXIS, SPLIT, WILD) appear in
  WAVES z124. Every final note blob at `86d1b0bea` is identical to the pin of its last ACCEPT verdict: DELETE `460f5c4b0`
  (both reviews' S1), GRADE `c514b6513`, OFFAXIS `50fba4e3b` (both), PATCH `cd56b58f1` (OPUSB final), PERIOD `798b001a1`
  (OPUSC S1), SPLIT `b2e11dd88`, TILT `2584dedd3` (S1) and WILD `2465835c1`. Checked by `git diff <pin> 86d1b0bea -- notes/z124/<N>.md`,
  which is empty for all eight.
* **Triage → destination.** TILT and WILD are NULL, so they go to WAVES only ✓. DELETE, PATCH, PERIOD, GRADE, OFFAXIS and SPLIT
  are BARRIER-SCOPED (PATCH and PERIOD also METHOD-CX), so each gets FRONTIER §6 text merged into the existing z120 “Return
  at cost one” and z123 “Midpoint, tilt and turn selection” lines ✓. No HEADLINE, RECORD, REFUTATION or TARGET, and every
  §0 has `STATUS delta: none` ✓. The §7 item “Break symmetry at a minimum (z123)” is rewritten in place as “Choose an
  asymmetric exit (z124)”, as AGENTS §4 requires ✓.
* **Caps.** WAVES z124 has 8 lines plus its heading (cap 12) ✓. STATUS stays at 250 lines ✓. FRONTIER §6 keeps one line per
  root cause, merged ✓.
* **Statement audit by hand** (numbers spot-checked by direct arithmetic in a scratch shell; nothing committed):
  * TILT: `f_i ≤ √p/sin(π/(L+2))` with `L=4ν` gives the WAVES `√p csc(π/(4ν+2))` ✓. The splice integers `(a+c)/2` and `p+ac`
    are (7) ✓. The “content shrinks lose both tests” is (11) ✓, with the gap stated.
  * PATCH: at `L=p^(1/28−δ)`, (1) gives `p^(2/5)·p^(14/5·(1/28−δ))=p^(1/2−14δ/5)`, which is `o(h(−4p))` by Siegel ✓, so
    “almost every” holds at growing `p≡1 (8)`. The mate of `(155,52,67)` is `(59,44,163)` ✓. The 7681 retained turn checks:
    `q=591 | 2p+4`, `w=26` ✓.
  * DELETE: hypotheses are II₁ absent, a shortest approach to a negative (nonportal) midpoint of `L(M)=3`, and both tapes losing
    two switches. Both masters carry these, except “negative/nonportal”; see O1. The 3361 refit `(1,290,29),(841,10,29)`
    passes EISEN (7) and is not reachable by a whole-triple replacement on the old partner ✓. The 7681 witness
    `4·17·113−114/38=7681` ✓.
  * PERIOD: the exceptional-list count is `O(K³)` values of `vp+w`, times divisor choices, with `K≤p^(1/10)/16` above
    `D≥p^(9/20)`. That is `O_ε(p^(3/10+ε))` ✓. The 2521 payment `(2,29,1,11)` ✓. The §§7–8 scope in FRONTIER (“exact splices
    of the specified single silent legs”) matches the note's Remaining gap ✓.
  * GRADE: prices `≍√p·d/p^.465=p^.035 d`, gap `≍√p·p^.45·d²/p^.93=p^.020 d²` ✓. “Approaching the excluded rational
    center −I, not between ordinary cells” matches note §1 Scope and §3 (terminal cells ordinary; M itself has limit −I) ✓.
    The lane brief aimed at ordinary cuts. The export correctly reports that the obstruction lives only at exceptional
    first-lift cells.
  * OFFAXIS: `N=Ks²` gives 95922 at 733 ✓, and both packets there satisfy (1) ✓. At 16101961 the r=1 packet satisfies (1),
    and the three Type I denominators sum to 4/p with exactly one p-multiple ✓. “At most two reduced orbits per trace, one
    common h” is §3 ✓. Joint injectivity with disjoint Type I/II images is §4 ✓. FRONTIER keeps “one trace need not pay
    even after switching orbits” ✓.
  * SPLIT: “nonempty return in the union iff some layout has `k | p+4`” is §2 ✓. That return is then II₁ (note F4). The
    tilt breaking the restriction at 3361/4201/12601 is §3 ✓.
  * WILD: the parametrization is NULL, not coverage ✓.
* **Winding one / Type II / II₁ / subpower.** FRONTIER §7 says based winding one at O is full Type II and symmetric
  winding one is II₁ (THREE §8). This is consistent with STATUS §1B (line 85), which keeps “a proper Type II subfamily
  missing at 3361”. PATCH's “subpower symmetric cost” is `3≤L_M≤p^ε` on a 1−o(1) fraction of negative centers, via
  FREEFORM §12 + Duke (ineffective). That matches STATUS §1B and z123 WAVES ✓. GRADE's “global odd minimum cannot visit
  these cells” uses only the p^ε odd-winding bound ✓. No master sentence turns the subpower bound into bounded winding or
  winding one ✓. FRONTIER §7 drops the old caveat “no uniformity as ε shrinks”. That caveat still lives in STATUS §1B, so
  this is acceptable (O4).
* **Asymmetric vs symmetric prices and controls (DELETE/PATCH).** At 193, 3361 and 7681, `r_sym=3` and `r=1` (PATCH §4,
  both reviews independently confirmed the II₁ misses). The masters keep three things separate, correctly: global odd,
  symmetric, and specified-center minima; the fact that the 3361 exit **refits** the partner (DELETE §5); and the fact that
  the swap and dyadic-mate folds at 7681 are *different minima*, not a path operation (PATCH §4 last sentence) ✓. Labels:
  7681 C=1 list CERTIFIED (two engines + reviewer enumerations) ✓; PATCH §4 EVIDENCE (single-engine shortest-pair and
  private-I) ✓.
* **PERIOD exception list.** “Unlisted” is a property of `(p,D)` alone, given by (1). The masters correctly say “unlisted
  D≥11” *or* the TWIST head test, incomparable. The `p^(3/10)` count is for `D≥p^(9/20)` only. The 2521 example (both coarse
  tests miss, sharper inequality at 11) is reported as in note §4 ✓. The masters claim no practical coverage ✓.
* **OFFAXIS trace scope.** The masters say “per trace N” on the c=1 linked-root channel and “inject into trace labels N”.
  This matches §§3–4. They do not claim that the whole group has one conjugacy class per trace, or that traces are field
  invariants ✓. See O3 for the prime-only caveat.
* **Decision not to update STATUS.** STATUS §§1–4 content: correct. Nothing reaches HEADLINE, RECORD or REFUTATION. No
  STATUS-quoted item changes label. No new broad barrier changes §0 “where everything ends”. **But** see R1.
* **OPERATIONS.** The pause header moves to z124, and the z123 paragraph is demoted to `### z123` ✓. The authorization
  quote and the user's soft-cap remark match BOARD.md ✓. Quota (42/10 → 46/11, under the 50/30 caps) ✓. “Do not resume
  until the user explicitly says to” is kept ✓.
* **Citations.** All new `notes/z124/*.md`, `notes/z115/MINWIND.md`, `notes/z122/THREE.md`, `notes/z123/FREEFORM.md` and
  `scripts/z124_patch.py` exist. Bare note names follow the folder convention of the surrounding bullet ✓. One ambiguous
  pointer (R5).

## Required fixes

* **R1 (STATUS consistency).** STATUS line 3 still says “Last wave included: **z123**”, and line 26 “Paused after z123”.
  OPERATIONS now says paused after z124. Every previous export bumped both lines: z122 `6a02b6808`, z123 `cb95c942f`. Bump
  both to z124. No other STATUS change.
* **R2 (scope inflation at 7681).** WAVES `−` (DELETE line) says “one shortest word at a specified center resists even
  arbitrary two-run changes”. FRONTIER §7 says “resists even arbitrary signed two-run changes”. PATCH defines a *change* as
  one that keeps `D₀F′` symmetric (§1), and §4 checks only that: “no change of one or two arbitrary signed powers keeps
  `D₀F` symmetric”. Without that qualifier, a reader takes “two-run change” to include asymmetric edits with a refitted
  partner, which were not tested. Insert “symmetry-preserving” in both places, e.g. “resists every symmetry-preserving
  change of two arbitrary signed runs”.
* **R3 (prime class of SPLIT).** WAVES z124 begins “For primes p≡1 (4) unless specified”. SPLIT §§1–5 require
  `p≡1 (8)` (layouts `d|P, d≡2 (4)`), and §5 uses `p≡1 (840)`. Neither the WAVES SPLIT clauses nor the FRONTIER SPLIT
  sentence says so. Add “(p≡1 (8))” in both. Optionally note there that a return in the plain union is already II₁ (note
  F4).
* **R4 (review bookkeeping).** WAVES z124 `R` says “Export audit pending”. Replace it with this report and its outcome,
  e.g. “`REVIEW_EXPORT_OPUS.md` on `86d1b0bea`: ACCEPT-WITH-FIXES; STATUS wave bump, 7681 symmetric-change scope, SPLIT
  prime class, DELETE pointer.” If an S1 delta check is done, add it too. Make the OPERATIONS z124 paragraph's “and export
  audit” consistent with that.
* **R5 (ambiguous citation).** FRONTIER §7 says “the first deletion itself cannot be universal (§6)”. In FRONTIER, “§6”
  reads as FRONTIER §6. Write “`DELETE.md` §6”.

## Optional

* **O1.** FRONTIER DELETE: “through a fixed **negative (nonportal)** midpoint”, as in the Theorem hypotheses of DELETE §2.
* **O2.** FRONTIER GRADE: add “large p≡1 (8)”, and say “cells” rather than “cuts” (WAVES and the note say cells).
* **O3.** FRONTIER/WAVES OFFAXIS: say “at primes p≡1 (4)”. The note's F3 control has **three** orbits at the composite 2465.
  Also say that the orbit switch is in the signed period group, not a directed path (note §0 Scope).
* **O4.** FRONTIER §7: “symmetric one is exactly II₁, a proper subfamily (3361)”. “only II₁” can be misread. Optionally add
  a pointer to STATUS §1B for the p^ε bound's non-uniformity as ε→0.
* **O5.** Stale §0 Review lines. DELETE says “Subsequent edits not independently reviewed”. PATCH says “neither review covers
  the resulting edits”. OFFAXIS says “Not a fresh review of … these edits”. In fact both DELETE reviews, PATCH OPUSB and both
  OFFAXIS reviews end with a final ACCEPT on exactly the exported blob. This understates coverage rather than overstating
  it, so it is harmless, but WAVES R points readers to these lines.
* **O6.** FRONTIER §7 could name two concrete next tests from this wave that are now absent there. TILT §5's middle-depth
  descent at `s=s′=2r−1`. GRADE §1: prescribing one exact exterior exponent s already costs `≍p^.035 d` at these cells.
* **O7.** WAVES: for PATCH write “growing p≡1 (8)”. For PERIOD add “with multiplier divisible by D” and “at each
  sufficiently large p” for the `p^(3/10)` count.

## Exact scope and exclusions of this review

What I did:
* Read the four master-file diffs in full.
* Read all eight final notes in full: §0, theorem statements, and the hypotheses in the bodies.
* Read the verdict, scope and S1 sections of the 14 specialist reports.
* Checked the review pins against the exported blobs.
* Spot-checked a few cited numbers by direct integer arithmetic (733, 16101961, 7681 turn and witness, 3361 refit, 2521)
  and the PATCH, PERIOD and GRADE exponent arithmetic by hand.

What I did not do:
* Re-audit any proof (EISEN, MINWIND, THREE, HALF, FREEFORM, TWIST, ORBIT inputs, or the new §§ proofs). I relied on the
  specialist reports for those.
* Run new experiments, or replay `scripts/z124_patch.py` or the DELETE/TILT inline checks (the director reports replays).
* Check external priority.
* Review FRONTIER text outside the three changed lines, or STATUS beyond its header, §0 campaign line, §1B lines 84–85
  and §§2–3.

## S1. Delta recheck `86d1b0bea..e25bff083` (final verdict on `e25bff083`)

**Final verdict on `e25bff083`: ACCEPT.** The review above was of `86d1b0bea` (ACCEPT-WITH-FIXES). The delta touches only
`STATUS.md`, `WAVES.md`, `FRONTIER.md`, `OPERATIONS.md` and this file, which is unchanged from my `298e9b83a`. All eight lane note
blobs are byte-identical to `86d1b0bea` (`git diff --stat 86d1b0bea e25bff083 -- notes/` is empty).

* **R1** ✓. STATUS now says “Last wave included: **z124**” and “Paused after z124”. No other STATUS change; still 250 lines.
* **R2** ✓. Both the WAVES DELETE `−` line and FRONTIER §7 say “symmetry-preserving” two-run changes at 7681.
* **R3** ✓. Both WAVES SPLIT clauses and the FRONTIER SPLIT sentence now carry p≡1 (8). The WAVES `+` clause narrows to `SPLIT`
  §§3–4. This is acceptable: §5 is the p≡1 (840) Type I exit profile, which the note itself calls a refinement of known window
  analysis.
* **R4** ✓. The WAVES R line names this report on `86d1b0bea` and the corrections made. It also states that the S1 supplements
  supersede the pre-fix review lines in the notes, which covers my O5. OPERATIONS records the audit and its verdict. WAVES z124
  is still 8 lines plus heading.
* **R5** ✓. The pointer now reads “`DELETE.md` §6”.
* **Optional items, applied correctly:**
  * O1: DELETE says “negative nonportal” in WAVES and FRONTIER.
  * O2: GRADE says “large primes 1 mod 8”, and “cells”.
  * O3: OFFAXIS says “at primes p≡1 (4)”, and “signed” in FRONTIER and WAVES.
  * O4: FRONTIER §7 says “exactly II₁, a proper subfamily missing at 3361”, with the GEOM_LATTICE pointer.
  * O6, partly: §7 now poses the TILT §5 middle-depth question as an open question, not a claim.
  * O7: PATCH says “growing”; PERIOD says “multiplier divisible by D” and “at each sufficiently large prime”.
* No new claim, label or priority wording was introduced, and nothing in the delta conflicts with the notes as audited above.
