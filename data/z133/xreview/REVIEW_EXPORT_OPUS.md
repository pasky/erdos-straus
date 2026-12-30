# REVIEW_EXPORT_OPUS — independent hostile audit of the z133 master export

Reviewer: Claude Opus 5.5 (cross-lab; the export author is Astra). Pin audited: `8ee2b4c5e`, diff `64dabdfcc..8ee2b4c5e` of
`STATUS.md`, `WAVES.md`, `FRONTIER.md` and `OPERATIONS.md`, read against the §0 blocks (and the cited sections where needed)
of the z133 source notes at that pin. Method: `git show` and reading only, with no computation, re-proof or external search.

## Verdict: ACCEPT-WITH-FIXES (minor)

No serious problem. No changed passage claims ES, ES for all large primes, or an exceptional-set improvement. "ES open" is
kept throughout. Partial and whole credit are kept distinct, and so are restricted, exhibited and unrestricted minima,
every-p and engineered families, and PROVED and CONDITIONAL. Each of these matches its source. The fixes below concern
the precision of scope and the AGENTS §3 gate, not correctness.

## What was checked (focus)

* **STABLE** (§§1–4,8–9,10–13, Dirichlet GRH, no Hughes/(Q)). Θ(log w) whole drops by factors `>exp(L^.93)`. Only the
  launch is an unrestricted minimum, and the later lifts are full-credit nonminimal long roots. The last debt `>p^{.99a}`
  (STABLE §8 "Cost to payment"). The join reaches a minimum only over `G∈{x,x/Q}` (three shapes `dv|Q`) on a shorter
  path. All of this matches the source.
* **CUSP §8**. The minimum is taken over `x/G≤X_R p^(10^−12)` only, and the central coefficients are not covered. This
  matches.
* **HOP §7**. The steps are unrestricted minima, but every step is **partial** (credit divides the previous debt `y` and
  exceeds `y^.525`), from `p^.0377` down to polylog. This matches.
* **BACKBANK §§14–17**. The single final whole step uses an exhibited minimizer, after a modified partial path with
  exponents .5005 and .525. §17A is CONDITIONAL incl. CUT/Hughes at `Y/(log Y)^10`, and §17B on a supplied KIT bank plus
  Dedekind ERH/Hecke. `L^17719` is present in the source. This matches, and "not cumulative credit" is correctly stated.
* **RESTART**. The cofactor debts are nonminimal, the intermediate minimum is restricted (`x/G≤X^ξ`), and the polylog
  alternative ends at an unrestricted minimum. This matches, apart from fix 5.
* **ONETAG §§8–9**. "≥`X L^.10` distinct **pairs** (c,e), not distinct c" is reproduced exactly, and the HUB/Hughes
  label is correct.
* **BEND**. Both ratios exceed `exp(10^−25(w/log w)²)` at `p^.04`. Only the exhibited last minimizer covers b. The label
  "internal PRIMITIVE/Hughes adaptations" is correct, and the BEND §0 caveat that the S-range change was not covered by
  the PRIMITIVE reviews is reflected adequately by "as adapted".
* **PINCH**. The dichotomy at 43 (Dedekind ERH) or 115 (fallback §3.1, with 114 in case B) is reported correctly, as are
  the range `10¹² w log w≤λ≤L^.01` and the sparse union of progressions.
* **GRAFT** (`I_b≥ℓ^100`, ℓ=log L=w), **SEED** §§1–5 and §§7–10, **TENSOR/DIRECT** (`n^{−δ}` mass at multiplicity
  `≤n^{1−δ}`), **COLLISION** (exponents present), **REFRESH** (`.009 log w/log log w`), **FALL/DASH** (`13/4` adaptive
  g), **COST** (`>p^{1/8−ε}`), **FREESLOT §5** (almost all primes, CUT *shape*), **CRUX §7** and **LOOP** (5/8
  threshold): all spot-checked against the source §0 blocks and consistent.
* **STATUS §1A UNIFORM row**. `ρ≪L³/m` (4≤m≤L⁵) and `≪m^−.35` beyond match UNIFORM (6). The label "rel. internal
  unrefereed Heegner (EFF)/(B1)–(B5)/TTL3 chain, Drappeau 4.7, MN2–4" is correct, with four Opus reviews (gate met) and
  "independent of GLN". The Thm U sharp-order clause and its "not a threshold constant or profile" caveat match.
  `paper/README.md` agrees.
* **STATUS §1D BYPASS joint record**. Obtaining `κ<1/4, λ<1/3` without (G) via the balanced subsequence matches
  BYPASS §7(b) (line ~222), as do arbitrary signs after the square prefix, (G) only for prescribed pairs, B–D reviews of
  §§6–8, and "neither individual exponent improved". Dropping the older `κ<1/8` (PNT)/(G) clause is justified, because
  the joint result subsumes it.
* **WAVES z133**: 10 body lines (≤12). The counts "59 notes, 219 reports" match `git show` listings of `notes/z133/` and
  `data/z133/xreview/`. **STATUS** is exactly 250 lines (at the cap). **OPERATIONS**: the pause, the authorization quote
  and "no push beyond z127" are consistent.

## Required fixes (by location)

1. **`STATUS.md` §1A, "Sharp order of the m/p density transition" row.** The AGENTS §3 RECORD gate requires priority to be
   addressed. UNIFORM §0 says there was "no … external priority search", and UNIFORM §6 is a selective comparison. Add
   "no priority search (comparison only, UNIFORM §6)" or "novelty unverified", in the style of the neighbouring rows.
2. **`STATUS.md` §1D joint record, "Prescribed endpoints in §7's range".** Write "BYPASS §7's range". STATUS has no §7,
   and FRONTIER §7 is unrelated. Optionally add "priority unchecked".
3. **`FRONTIER.md` §7 "Sustain whole-debt decreases" (the "Two distinct relaxations" bullet) and the `WAVES.md` z133
   STABLE line ("Not yet both properties throughout").** Scope the statement to "at each sufficiently large hard p" and
   cross-reference STAIR. STAIR §§1–4 *does* give strict whole drops at unrestricted minima throughout, down to one, but
   only on engineered primes with large least nonresidue, on selected levels, with the payment planted. Without this
   scoping a reader of §7 alone may think no instance exists.
4. **`FRONTIER.md` §6 automorphic list, "non-quadratic **cusp** components (fixed holomorphic signed-T1 menus without any
   zero Eisenstein vector excluded …)".** As written, this reads as though cusp components were excluded. Reword along
   these lines: "members with nonzero Eisenstein vector are excluded on common hard primes by z133 SIGNATURE §§5–7;
   surviving cusp components (incl. non-quadratic) open".
5. **`FRONTIER.md` §7 RESTART sentence, "links Θ(w) whole drops".** The source says the number of tall steps "can grow
   like log log p", which is a lower bound. Write "≫w" or "growing like w".

Optional: in `WAVES.md`, the PINCH line could add "which branch occurs is unknown" (FRONTIER's "Otherwise" already conveys
it).

## Not checked

* The proofs in the source notes and their inherited inputs (HN/(EFF), Hughes adaptations, KIT Hecke input, GLN/SEL)
  were not checked, by instruction.
* The §§1–5 and other non-focus FRONTIER sections were spot-checked only: §3 SIGNATURE/W1′ edits, §6 z133 additions
  (RELEASE, MATCH, PAIR, DIFFERENCE, PIVOT, ROUTE, SIGNED, CONTRARY, SKEW, LIFT, TWODIC, TRANSFER, THAW, LEVEL, PERIOD,
  HECKE).
* OPERATIONS usage figures and the Sutherland snapshot outcome (6/8 passed) were not verified.
* The paper TeX was not read beyond `paper/README.md`.
* No priority search was done.
* The "Export review pending" placeholder was ignored, as instructed.
