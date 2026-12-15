# z109 export — independent Opus final consistency audit (master-file changes only)

Reviewer: Claude Opus 5.5 (independent; not an author of any z109 note). Base `022a2180d8` (main).
Object: proposed master diff `.pi/side-agents/campaign-z109/export.patch` (143 lines; identical to
`git -C es-z109 diff --unified=0`; diffstat FRONTIER 18, OPERATIONS 8, STATUS 7, WAVES 12 lines; 32+/13−). Sources read at
`1a08a5362285566811698bb08e71a74e585086da`: the eight notes `notes/z109/{RETURN,INVERT,PAIR,PATH,ANCHOR,MODEL,CLOCK,WILD}.md`
(§0 blocks and every section quoted by the patch) and the verdict/MUST sections of the 13
`data/z109/xreview/REVIEW_*_OPUS*.md`. No theorem re-proved, no code run, no incident or held/suspended files read.

## Verdict
**ACCEPT the patch as is, plus this `EXPORT_OPUS.md`** (the WAVES `R` line's anticipated reference is satisfied by this
commit). **No MUST fixes.** A few SHOULD/nits below; none changes a label, scope or the gate outcome.

## Checks performed
* **Labels vs sources.** Every quoted claim carries the note's label: RETURN/INVERT/PAIR geometric parts CONDITIONAL on
  rational truncated Vojta; RETURN §10 square gap and INVERT Pell count PROVED/elementary; PAIR endpoint examples PROVED;
  PATH, ANCHOR R2, MODEL, CLOCK, WILD PROVED rel. their stated inputs; ANCHOR 12049 CERTIFIED with independent Opus lattice
  check. WILD's GRH endpoint variant and §6 EVIDENCE are not quoted (correctly). Checked statements against RETURN §§1,10
  (bounded `s/j`, `limsup j_{n+1}/j_n<∞`, rate >½ rational target), INVERT §1 (`1+M,1+2M,1+4M`; pair at fixed real target),
  PAIR §§0,7, PATH §§3,7 (`Y≍log p`, `≫log Y` distinct bank primes, supplied funding), ANCHOR §5 (existential, both rows
  needed only among the two), MODEL §§1,5,6 (K, both signs at `n≡1 (4)`, `−1` at `3 (4)`), CLOCK §§3,5 (finite-or-all;
  `limsup g_k=1`; equivalence with some-ordinary-cutoff prime-tail proof in IE₁), WILD §1 (`⌊B^.01⌋` primes near `B^.96`,
  minimum exactly B on all-off). All consistent; no overstatement, no "ES proved" drift; ES and IE₁ provability stated open.
* **Review records / MUSTs.** ANCHOR_OPUS2 MUST 1 (existential quantifier) and MUST 2 (POTENTIAL §6 / DONOR §4 overlap) are
  applied in the note and reflected in FRONTIER ("neither donor sufficient among those two", merged into the POTENTIAL/DONOR
  line per SHOULD 4). WILD MUST (priority) applied (§6 "Priority and scope"; FRONTIER "not a record size for A alone").
  MODEL_OPUS2 M1 (triage BARRIER-BROAD, STATUS item-4 clause, FRONTIER §4.18 screen, COMPLEX pointer) and M2 (priority
  paragraph) applied. CLOCK_OPUS2 SHOULD 1 (density quantifier) applied in note §0 and FRONTIER.
* **Post-review integration edits.** Diffed each integrated note against its last reviewed commit. Substantive-looking
  changes are reviewer-sanctioned: MODEL §6 drops the gcd normalization (MODEL_OPUS2 S1, replay C incl. 137 cases with
  `(n,d)>1`; I also checked `X⊥Y` and `A[w]≡2 (8)` vs signature −2); CLOCK §1 Pell-point remark (CLOCK_OPUS S4, verified
  there). INVERT contains only R1 content (§§1–5, base `a5e62a4c6` + editorial); MODEL only R1+R2 content (base
  `4b5acd88e` + editorial). Consistent with OPERATIONS' "only previously committed work … integrated".
* **Gate / placement.** STATUS change is limited to the header, campaign-state line and a §2 item-4 refinement from MODEL
  (two cross-lab reviews; matches MODEL §0 STATUS delta). No §1 row added; no new target added. STATUS = 239 lines ≤ 250.
  MODEL and CLOCK (BARRIER-BROAD) each get a FRONTIER §3 entry and a §4 item-18 checklist line, as AGENTS §3 requires.
  RETURN/INVERT/PAIR (BARRIER-SCOPED/METHOD-CX) merged into the z108 GEOM §6 line; CLOCK §1 merged into ENERGY; PATH into
  RECORDS; ANCHOR into DIRECT/POTENTIAL/DONOR; WILD into the SEEDS/BUDGET line. No new FRONTIER §6 lines.
* **WAVES.** z109 entry has 10 lines (≤12), newest first, `R` line counts 13 reports (matches the 13 `REVIEW_*` files) and
  names the four excluded items. Heading's "blind Type II attack" = WILD (its §6 records the blind pitches).
* **Pause.** OPERATIONS: "PAUSED after z109", one authorized wave exhausted, "No z110, automatic continuation, timers or
  external action"; STATUS campaign-state line agrees. Owed line: "none owed for promoted math" — true for every promoted
  item.

## SHOULD / nits (optional, not blocking)
1. **WAVES CLOCK line** "already suffice for the fixed-cutoff IE₁ prime-tail comparison" is vague and omits the density
   condition (CLOCK_OPUS2 SHOULD 1 asked for the same precision in derived lines). Suggest: "…passing the specified DOR
   divisor tests, or IOpen tests `q∣p+k` with `limsup g_k=1`, is already equivalent to an IE₁ prime-tail proof with some
   ordinary cutoff."
2. **STATUS §2 item 4 z109 clause**: add "no priority claim (prior work in MODEL §0: van der Blij/Milgram, Smith 1993,
   Jeřábek 2010)", since a reader of STATUS alone may take K-in-U as a novelty claim.
3. **WAVES WILD line** "Not a size record for one period" → "Not a size record for A, A′ alone" (as in FRONTIER/WILD §6).
4. **FRONTIER §4 item 18 z109 line**: "an all-squares odd prime in `U`" → "in a `U`-model"; "rel. §3 inputs" → "rel. the
   §3 entry's inputs".
5. **FRONTIER §6 WILD placement** splits the z84 `BUDGET_MULTI` clauses (the "(z84) CONDITIONAL on Dickson…" tail now
   follows a z109 clause); consider moving the z109 clause to the end of that line.
6. **FRONTIER §6 GEOM line** dropped z108's "Existence with bounded delay remains open"; the replacement "No construction of
   synchronized contacts at arbitrary p" is compatible but less specific; consider keeping both.

## Coverage
Master-file diff (all four files, full) against the eight note §0 blocks and every quoted section; MUST/SHOULD sections of
all 13 Opus reports; integration word-diffs for all eight notes. Not covered: re-derivation of the theorems, replays,
the (V) hypothesis, inherited z108/z105/z83 inputs, held or suspended work and incident records (by instruction).
