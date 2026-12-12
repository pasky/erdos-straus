# Export consistency audit (Opus): z87 export diff

**Assigned object:** `campaign-z86/z87-export.diff`, sha256
`6e15f65113901728eabd85deb75c70ab45b6a16e306621416af945d592e8def4` (verified). It proposes master-file edits against
`da9ea0ed9`, which is the HEAD of this worktree. I also audited the correction commit `d9e3d9b8f` (an ancestor of
`da9ea0ed9`). I checked the diff with `git apply --check -p0`, which applies cleanly. I **did not apply it**.
**Rules:** `campaign-z86/REVIEW.md`, AGENTS §§2–5.
**Sources compared:**
* `notes/z87/SIBLINGS.md` and `notes/z87/SWITCH.md` at `da9ea0ed9`;
* the six Opus reports `data/z87/xreview/REVIEW_{SIBLINGS,SWITCH}_{OPUS,R2_OPUS,R2B_OPUS}.md`;
* `notes/z86/ESCAPE.md` §§7–8 (the refuted rule and target);
* `notes/z86/PAYMENT.md` §0 and Theorem C (the input for the SWITCH conditional clause);
* `FOREST_DEEP_ASTRA.md` §2 (the word lemma).

## Verdict

**ACCEPT WITH FIXES.** The diff misstates no label, scope or quantifier relative to the notes and their reviews. The
fixes concern pointer clarity and STATUS/WAVES bookkeeping:

* **E1 (required, text).** In the new FRONTIER SIBLINGS sentence, the "(§7)" in "allowing negative full payment escapes
  this trap (§7)" comes directly after "`ESCAPE` §7", so a reader will take it as ESCAPE §7. The escape is in
  **SIBLINGS** §7 (strict sign repair: 1261 → 31898 → 999, dual face; see also SIBLINGS §4 for K=1 loans). Write
  "(`SIBLINGS` §7)".
* **E2 (required, bookkeeping).** The diff leaves `STATUS.md` untouched. Its header still reads "Last wave included:
  **z86**", and the §0 "Campaign state" bullet (line 26) still describes z86 only. Every earlier export bumps the
  header; z86 did so in `cbfef5f66`, for example. Both notes give "STATUS delta: none", and all six reviews agree that
  nothing belongs in STATUS §1. I agree. Even so, a reader of STATUS alone would wrongly infer that z87 has not been
  triaged. The fix is to bump the header to z87 and add one sentence to the campaign-state bullet, for example: "Wave
  z87 refuted the z86 ranked-sibling search target at the ES-soluble prime 152217035788476481 and proved scoped limits
  on quintic packet returns; no STATUS-level change." This uses 0–1 extra lines, and STATUS is at 235/250.
* **E3 (required when the fixes are applied).** The WAVES z87 `R` line says "Export consistency check pending". Replace
  that with a pointer to this report and its verdict, as was done for z86.

Optional items are O1–O6 in §4.

## 1. Correction `d9e3d9b8f` (ESCAPE erratum and WAVES z86 `→` line)

* The erratum sits directly above the ESCAPE §8 "Gap and next attack (CONJECTURE)" paragraph. Its scope is correct:
  "false … even allowing d=1 and all three face stops", which is stronger than the conjecture's d>1. It says ES holds at
  p, and that the three-step lemma and the 50 controls stand. The ESCAPE §0 block quotes no conjecture, so it needs no
  change.
* `git grep` over README, STATUS, WAVES, FRONTIER, paper/README and OPERATIONS finds no other quote of the
  ranked-sibling target. The only quote was the WAVES z86 `→` line, and the correction fixed it in the same commit as
  the note change, as AGENTS §2 "Errors" requires.
* The diff changes that line from "§7" to "§§7–8". The rule is defined in ESCAPE §7 and the conjecture paragraph is
  under the §8 heading, so this is accurate. It is SIBLINGS R1-O4.
* **Independent replay (my own code, sympy):** `p=152217035788476481` is prime. `p≡361 (840)` is a Mordell class, and
  `p≡1 (24)`. The least nonresidue is 97. `Q` is prime and `p=97Q−82`. The factorizations of `p+y` for
  y=97,1,2,41,82,1261 match the SIBLINGS §1B table exactly. The word `(u,v,t)=(3,2201387,23048656111)` satisfies
  `p=tuv−u−v` with `4|tu−1`. A blind search over small products of `p,t,u,v,tv−1,(tu−1)/4` found an explicit exact
  solution `4/p=1/(v·c)+1/(p·b·c)+1/z` with `b=tv−1`, `c=(tu−1)/4` and integral z, by `Fraction` arithmetic. So "ES
  holds there" is confirmed independently of the lane checker.
* **Lane replay:** `z87_siblings_cert.py` and `z87_siblings_test.py` exit 0. The face divisor counts are
  2187/2187/4725 with no hit, and the run reports `proper (6,'closed')` and `all (8,'closed')`. This agrees with the
  "eight-state invariant" and the "6 and 8 queue removals" in the diff and the note.

## 2. FRONTIER §6 edits

**New SWITCH line** (`§§2–4,7,10–12; PROVED rel. Siegel for curve claims`). I checked each clause against the note.
* "At fixed hard p, rational functions at integer parameters with linked bounded cap, `p∤x` and `x|y` force constant
  x,y." This is §2's Corollary (elementary). Its hypotheses are integral values at infinitely many integers, z>0,
  radical of den(z) dividing y, and bounded valuations. The corollary does not need p hard, so "hard" only narrows the
  statement and is harmless.
* "In §3's integral quintic packets, carrier degree ≤2 forces a trace conic at C=1." This matches the §3 Proposition
  (rel. Siegel). The proposition also says that C must be a fifth power (O1).
* "For either p-letter degree ≤4 is impossible." Here is how the note covers each case:
  * One pole, or two rational poles: excluded at any degree by §3's argument.
  * Two conjugate poles: the degree is even. Degree 2 is excluded by §3, since `C=p^{±1}` is not a fifth power. Degree
    4 is excluded by the §7 local theorem with `e=±1`, h=5.
  * Hence §7's "first possible degree … at least six". The integrality assumptions on `s,K,K/s,y/K` are carried by
    "integral quintic packets". The summary is correct.
* "No rational-map supply of infinitely many §10 core seeds from integral z86 C points." This matches §10 (rel. Siegel),
  including the note's restriction to integral source points with integral images. It is correct.
* "The §11 endpoint cannot beat cap two." I rechecked this by hand:
  * `z=p(k⁴+t)/(4k⁴)` with `p∤k`.
  * Cap ≤1 would require `v_ℓ(k⁴+t)≥4a−2≥2a` at odd `ℓ^a∥k`, and `v₂(k⁴+t)≥4v₂(k)+2`.
  * Either way this gives `k²|t`, which is impossible because `k=s(t+1)−1>t>0`.
* "§12 excludes infinite chains with finitely many traces." This matches §12 (rel. Siegel). The carriers strictly grow
  (`w>s`), so an infinite chain would need infinitely many joined pairs for some fixed `(λ,λ')`. It is correct.
* "Not a fixed-p lower bound on e*." This matches §0 Scope. The z87 R1/R2/R2b promotion lists also included §4
  (no new odd carrier from Vieta words), the §8 even detour, and the §9 size gap. The line cites §4 but does not state
  it, and §8 appears only in WAVES. These are omissions, not misstatements (O2).

**SIBLINGS sentence appended to the EGYPT_DESCENT/ESCAPE line.** It is accurate:
* CERTIFIED;
* d=1 and all three face stops;
* "ES holds there";
* "not a universal win".

The only problem is E1. Optionally it could add the CONDITIONAL infinite family (O3).

**Header** "through z87" is consistent with the rest of the diff.

**Placement.** The SWITCH line sits next to CAP_TO_ZERO/PAYMENT, which is thematically right. The SWITCH note §2 itself
explains why `CAP_TO_ZERO` §3 does not apply, so a separate line rather than a merge is justified.

## 3. WAVES z87 entry and OPERATIONS

Six lines, within the cap of 12.
* **`−` CERTIFIED (SIBLINGS §1B).** "every z86 ranked defect path from q=97, even with d=1 and three face stops" is
  correct (replayed above). "Explicit ES solution elsewhere" is confirmed. "Infinitely many soluble traps CONDITIONAL
  on Schinzel H (Dickson for d>1) via a different pattern (§§2–3)" matches §3: for d>1 the last three forms and
  `(p+1)/2` are dropped, and solubility comes from the 1123 word. `z87_siblings.py` replays with 192 CRT primes, a
  1658-bit modulus, and the four Y defects 31177, 56359, 25693, 53617.
* **`+` PROVED (SIBLINGS §§1A,6–10).**
  * "Exits on the two specified progressions for sufficiently large p" matches §0 Scope ("exact §3 and §7 variant
    progressions") and the R2a verdict.
  * "Stalling §9's contraction test requires a same-sign reciprocal word" is a faithful but nonstandard rendering of
    §9's neutral equation `p=τYz−Y−z`, `χ(Y)=χ(z)=−1`, within the §9 size budget (O4).
  * "CERTIFIED: strict sign repair escapes both explicit traps" matches §7. The second prime, `101704449252224641`, is a
    trap only in d>1 mode, which is consistent with "explicit traps". `z87_siblings_repair.py` and
    `z87_siblings_neutral.py` replay clean.
* **`+` PROVED (SWITCH §8, rel. fixed-AP PNT and BT).**
  * "Positive lower proportion of primes", cap ≥2n → cap two, "disallowed even root", and "prescribed odd cancellation
    as scoped" all match the Corollary and the d-extension.
  * I independently recomputed `(p,s,g)=(12103561,117,71)` and `(110881,29,31)` with `Fraction`. All three rows are
    exact solutions. The reduced z-denominators are `3⁸13⁴` (cap 4), then `2³²·13⁴·2207⁴` (even, disallowed), then
    `41⁴109⁴48073⁴` (squarefree w, cap 2). At 110881 they are `29⁴`, then `2³²·463⁴`, then `3⁴5⁴59⁴971⁴`.
  * "At a fixed seed the dual conic supplies infinitely many packets (rel. Pell, §5)" is correct.
  * "Unboundedly many trace coefficients at every hard p CONDITIONAL on Schinzel H via z86 C" is correct. PAYMENT C is
    for any fixed Mordell-class prime. Its extra inputs (Dirichlet, Pell, Weil) are carried by "via z86 C". This is
    the R1 label fix.
* **`−` PROVED (SWITCH §§2–4,7,10–12).** Consistent with §2 above.
* **`→` and `R`.** The `→` line is fine. For `R`, see E3. "Fixes applied" is true for all required fixes: R1 for both
  lanes, R2-1 for SWITCH, and R2a-R1 for SIBLINGS. Of the optional items, SIBLINGS R2b-O1 (stating `(2/p)=1`) is not
  visibly applied. It is optional and harmless.
* **OPERATIONS.** "Owed (z87): none owed for promoted math" is correct. All six reports have no outstanding required
  fixes, and nothing is promoted to STATUS. The rest of the paragraph is unchanged history.

## 4. Optional changes

* **O1.** FRONTIER SWITCH: write "carrier degree ≤2 forces C to be a fifth power and, at C=1, a trace conic".
* **O2.** FRONTIER SWITCH: add "Vieta words on a trace conic return no new **odd** carrier (§4)". This was the R1
  promotion recommendation. The line already cites §4.
* **O3.** FRONTIER SIBLINGS sentence: add "infinitely many ES-soluble traps of the unamended rule CONDITIONAL on
  Schinzel H (Dickson for d>1), §§2–3".
* **O4.** WAVES `+` SIBLINGS: "same-sign reciprocal word" → "neutral (equal-sign) word `p=τYz−Y−z`", which is the note's
  own term.
* **O5.** WAVES z86 `→` correction: "`SIBLINGS.md` §1" → "§1B". The ESCAPE erratum could make the same change.
* **O6.** FRONTIER SWITCH: write "z86 `PAYMENT` C points", since FRONTIER does not otherwise define "z86 C".

## 5. Coverage and what I did not check

**Replays.** All eight z87 scripts at `da9ea0ed9` exit 0 under `ulimit -v 2500000`: `siblings_cert`, `siblings_test`,
`siblings`, `siblings_repair`, `siblings_neutral`, `switch`, `switch_even`, `switch_reseed`.

**Independent checks:**
* the §1B trap prime's arithmetic, its least nonresidue, the six factorizations, and an explicit ES solution;
* the SWITCH §8 three-row denominators at two primes;
* the §11 cap argument by hand.

**Not checked:**
* I did not re-prove §§2–3, 7, 10, 12 of SWITCH (Siegel/p-adic arguments) or SIBLINGS §§6–10. I relied on the three
  Opus rounds per lane and checked only the statements' quantifiers against the master text.
* The CRT constructions.
* The 85/50 control panels.
* Priority outside the repository.
* Schinzel H, Dickson and Siegel themselves.
* Lean (none claimed).

**No CLAIMED proof or disproof of ES** is involved.
