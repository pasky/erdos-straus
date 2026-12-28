# REVIEW_EXPORT_OPUS — z123 final master export at `cb95c942f`

Reviewer: Claude Opus (cross-lab, hostile consistency review of an Astra-authored wave and its director export).
Object: `git diff d9d8e4c6e..cb95c942f -- STATUS.md WAVES.md FRONTIER.md OPERATIONS.md`, checked against the final
notes in `notes/z123/` (all 16 §0 blocks: Result, Label, Scope, Review, Triage, STATUS delta, screens) and the stated
scopes of the 40 reports in `data/z123/xreview/`.

## 0. Verdict

**ACCEPT-WITH-FIXES.** Three required fixes (R1–R3), none of which changes the mathematics, and six optional ones.
No CLAIMED proof of ES, no major flaw, no unsupported ES or priority claim. ES remains open, and the export says so
everywhere.

Required fixes:

* **R1 (FRONTIER §6, z115 "Minimum winding" line, `FRONTIER.md` l. 1581: stale superseded record).** That line still
  reads "some based paired-positive return has odd `ν≪p^{1/23}`; `≫p^{18/23}` prefix-free g-words … (z120 RECORD,
  `notes/z120/UNWIND.md` …; supersedes z116 `WINDSEMI` §19)". STATUS §1B now says z123 supersedes exactly this. AGENTS
  §4 requires rewriting superseded base text in place, and §5 requires every master quote to follow. Replace that
  clause by, e.g.: "For each such prime and each fixed ε>0 some based paired-positive return has odd `ν≪_ε p^ε`, and
  for large p `≫p^{19/23}` prefix-free g-words share one such odd winding (z123 RECORD, `notes/z123/FREEFORM.md`
  §§6–11, PROVED rel. its §0 incl. `REDUCE.md` §§7–9, `STRIP.md` §§1–5, z114–116 geometry, Bourgain–Gamburd and the
  replayed z120 UNWIND pressure check for multiplicity; ineffective, not uniform in ε; supersedes z120 UNWIND
  `1/23`, `18/23` and z116 WINDSEMI §19)". The z116 line (l. 1585, "see `MINWIND` above") then remains correct. This is
  the only remaining master-file quote of `1/23` (`git grep` over STATUS, FRONTIER, README, paper/README, OPERATIONS).
* **R2 (winding one, Type II, II₁: wording and citation, three places).** The relation in the sources is:
  * based paired-positive winding one at O ⟺ full ET Type II (`notes/z115/MINWIND.md` §1, EISEN);
  * a **Fricke-symmetric** odd return of winding one ⟺ `II₁`, Type II with multiplier one (`notes/z122/THREE.md` §8,
    "For r=1 this is exactly II₁"; REDUCE §0 R1 delta "Symmetric cost one is exactly II₁");
  * `II₁` ⊊ Type II, and `II₁` has zeros where Type II holds (3361: Type II tuples `(5,34,1,5),(1,29,10,29)` per TWIST §4;
    `II₁` census `notes/z84/GEOM_LATTICE.md` §§7,12, 231 zeros among primes 1 mod 4 to 10⁹);
  * the subpower bounds (`ν≪_ε p^ε` globally, `r_M≪_{ε,κ}p^ε` symmetrically through M) say nothing about cost one. At
    `II₁` zeros the symmetric minimum is ≥3, so the symmetric bound **cannot** be pushed to 1 at every prime even when ES
    holds.

  The export compresses the second point as "symmetric cost one would give only II₁" (STATUS l. 85), "a symmetric
  return of that cost is only II₁" (FRONTIER §7, "Break symmetry") and "Fricke-symmetric winding one is only II₁"
  (WAVES z123 `+` line 1). "Only" reads as though the payoff were weaker than Type II. In fact a symmetric cost-one
  return would give `II₁` ⊂ Type II and hence ES(p). The obstruction is availability, not strength. Reword, e.g.
  "symmetric winding one is exactly `II₁` (`notes/z122/THREE.md` §8), a proper subfamily of Type II with zeros such as
  3361, where Type II holds". STATUS currently cites `notes/z123/VERIFY.md` §§3–4 for this. VERIFY uses the 3361 `II₁`
  miss but proves neither the equivalence nor the census, so cite THREE §8 and GEOM_LATTICE §§7,12 instead or as well.
  The rewording fits in the existing STATUS line (cap 250 lines exactly, unchanged).
* **R3 (WAVES z123 `R` line).** It still says "Export review pending". Record this review
  (`data/z123/xreview/REVIEW_EXPORT_OPUS.md`, verdict, fixes applied), as z122 did. OPERATIONS already lists an
  "export review", which is consistent once R3 is applied.

Optional:

* **O1 (STATUS l. 85).** The length clause cites `EXIT.md` §§6–10, but §9 is the label barrier. §§6–8,10 is the
  precise source of `L=2√p+O_ε(p^ε)`. Optionally add "at large `p≡1 (4)`" and "even with both tape lengths even".
* **O2 (FRONTIER §6, z120 "Return at cost one" line).** The z123 block (CORRIDOR, TRANSPORT, CROSSING) is inserted
  between the z122 LOAN sentence and the z122 WILD2/WILD sentences. The z122 sentences now need a re-tag "(z122
  `notes/z122/`)", which is present but awkward. Move the z123 block to the end of the line to keep chronology.
* **O3 (STATUS l. 85).** `REVIEW_FREEFORM_OPUS{E,F}.md` is not a clickable path. Write both paths out, or point to
  `notes/z123/FREEFORM.md` §0, which lists the review pins.
* **O4 (FRONTIER §7, "Break symmetry").** "Check against the actual Type I example on a different approach after changing
  midpoint (`SEAM.md` §4)" overstates the geometry. SEAM §0 says the different shortest pair at the new center passes
  the SWITCH §2 private-I test "signed axes, not a directed traversal". Use that wording.
* **O5 (EXIT §0 review line).** The final §10 text (CONDITIONAL → PROVED rel., re-pins, "(before `σ₀,ρ₀`, FREEFORM §7
  step 3)") was set in the director integration commit `1e1bd3931`, after Opus D S1 (`5b280c2bd`, on `5a76b0bf0`). I
  checked `git diff 5a76b0bf0 cb95c942f -- notes/z123/EXIT.md`:
  * the changes are exactly S1's two conditions and its optional insertion;
  * REDUCE is pinned at `394e505e6`, a descendant of the required `01f93cf9c`; STRIP is pinned at `c7b12967e`;
  * the upgrade is made in the same integration in which FREEFORM is PROVED rel. (`79e23c78d`).

  The R line could note that this text was checked here rather than by a lane reviewer.
* **O6 (WAVES).** EXIT §§1–5 (opposite-portal rigidity, the Type I test (9) at a supplied center; NULL) and TOUCH §6 /
  SEAM §3 are not mentioned. This is acceptable under the NULL triage. The WAVES entry has one spare line (11/12) if
  wanted.

## 1. Scope and exclusions of this review

Done:

* read AGENTS.md, the OPERATIONS.md pause and review sections, and the full export diff;
* read every z123 §0 (Result, Label, Scope, Review, Triage, STATUS delta, screens);
* read FREEFORM §§0, 6–13 in full and EXIT §§0, 6–10 in full;
* spot-read the sources behind each master-file sentence: COST §3, CROSSING §§0, 5, 7, TWIST §§0, 4–5, VERIFY §§0, 3–4,
  REDUCE §§0–2, SEAM, HALF, CURL and TRANSPORT §0 and section headings, THREE §8, and GEOM_LATTICE §0 and §7;
* read FREEFORM P (§§3–5), the verdict and S1 parts of FREEFORM E, F and H, and EXIT D with its S1;
* `git grep` for stale quotes (`1/23`, `18/23`, UNWIND, MINWIND, II₁, winding) in all master files;
* checked commit ancestry of the dependency pins and the cap counts.

Excluded:

* no new experiments, replays or Lean;
* no re-audit of the 40 specialist reports or of any proof beyond reading the cited statements against the
  master-file sentences;
* in particular, the §§7–10 compactness and order-of-constants chain of FREEFORM is accepted on the strength of Opus E
  (full chain, S1 on final `79e23c78d`) and Opus F (full chain, S1 on `3b026cbb4`). Only E saw the final `74733553e`
  constant-order change. This is still ≥1 cross-lab review of the final text, as AGENTS §3 requires for an internal
  RECORD;
* no external priority search (FREEFORM P found the quantity to be repository-defined; the export makes no priority
  claim);
* no check of `.pi/side-agents/campaign-z123/` controls or of quota figures.

## 2. Substance: the record row and its dependencies

**STATUS §1B row (l. 84–85) against `notes/z123/FREEFORM.md` §0, §11.**

| export clause | source | check |
|---|---|---|
| at every prime `p≡1 (4)`, each fixed ε, `ν≪_ε p^ε` | FREEFORM §0 R2, §6 Thm part 1, small p via EISEN §8 | ✓ |
| for large p `≫p^(19/23)` prefix-free g words at one common such odd winding | §11 Multiplicity: strict `δ>19/23` from replayed UNWIND §4, `4ξ<δ−19/23` | ✓ |
| supersedes z120 `1/23`, `18/23` | `(p/A)^{1/4}` loss removed (§0) | ✓, but see R1 for FRONTIER l. 1581 |
| ineffective, no uniformity as ε→0, not bounded winding, Type II or ES | §0 Label, §11 "Remaining gap" | ✓ |
| symmetric `ν≪_{ε,κ}p^ε` at each negative midpoint with `min(U,K)≤p^(1/2−κ)` | §0, §11 Supplies (constants uniform in the midpoint range) | ✓ |
| inputs "z114–116 geometry, Bourgain–Gamburd, z120 UNWIND (pressure for multiplicity)" plus REDUCE §§7–9, STRIP §§1–5 in the heading | §0 Label | ✓ (THREE §8 and, for `r_sym` only, Pollack/CAP_DOWN are omitted; STATUS does not state `r_sym`, so OK) |
| `L=2√p+O_ε(p^ε)` for odd O returns, not requiring symmetry, also Selberg | EXIT §10 (PROVED rel. FREEFORM §§6–11, §§6–7, Selberg gap) | ✓ (O1) |

**Dependency ordering.** The chain is: STRIP §§1–5 (`c7b12967e`) and REDUCE §§7–9 (`01f93cf9c`; EXIT pins the descendant
`394e505e6`) are reviewed inputs; FREEFORM §§6–11 is PROVED rel. those at `79e23c78d`; FREEFORM §§12–13 are rel. §6
(+ Duke for density, Opus H S1 ACCEPT on `79e23c78d`); EXIT §10 is rel. the FREEFORM argument on the four-sheet cover
(Opus D S1 ACCEPT). The RECORD promotion in STATUS cites only what this chain supports. The REDUCE §§11–14 taper is a
separate, unused alternative and is correctly not cited as an input. The phase-band order correction (`23be3f5bf`) and
the constant order (`74733553e`) both precede the final pins. ✓

**Conditional → relative upgrades.** FREEFORM R2 "CLAIMED pending audit" → PROVED rel. at `79e23c78d`, after E and F
full-chain ACCEPTs, with E supplement ACCEPT on that commit. EXIT §10 CONDITIONAL → PROVED rel. in the same
integration, meeting Opus D S1's timing condition. FREEFORM §12 "same claim status as §6" → PROVED rel. §6. All are
correctly reflected; no master file still says CONDITIONAL or CLAIMED for these. ✓

**STATUS supersession.** Exactly one row replaced: the z120 odd-winding row is gone, the z123 row is in its place, and
no second row exists for the quantity. ✓ The FRONTIER quote of the old row was not replaced (R1).

**Winding one, Type II, II₁ and the subpower bound.** The mathematics in the export is correct: winding one is Type II;
the subpower bounds do not imply winding one; symmetric minima are ≥3 at `II₁` zeros. Only the wording of the second
fact is defective (R2). FREEFORM's F4 screen ("symmetric global odd minimum >1 e.g. at 193 and 3361") and REDUCE's
delta ("exactly II₁, false at 13, 37, 97, 3361") agree. WAVES `+` line 1 and FRONTIER §7 keep the three minima apart,
as they should: global odd, symmetric odd, and through a specified midpoint. ✓

## 3. FRONTIER §6/§7 sentences against sources

* z56 line, COST §3: the continuity lemma and the consequence (finite rational-function menus with fixed tape lengths
  fail on a progression `1 mod M` at large primes, any fixed winding parity). "Not a lower bound for individual
  primes" matches the §0 scope. ✓
* z120 line, CORRIDOR §§1–4: "at most four cheaper donors determine all marks". The nontrivial case is minimum >1, and
  "at such a minimum" refers back to LOAN's degree >1. ✓ TRANSPORT §§1–3/§§4–7 ✓.
* CROSSING §§1–8: "need not synchronize, even at degree three (CERTIFIED 1801 …; not asserted minimal)". ✓ This is
  consistent with z122 LOAN §§7–10, which synchronizes the *exceptional* class (CROSSING §7 reproves that class).
* New z123 line:
  * VERIFY iff ✓; 37 tie-free (two engines, §4) ✓; TOUCH/CORRIDOR exact-touch scope ✓;
  * REDUCE "§1 (2)" (stated in §1, proved in §2) ✓; ORBIT §5 (rel. Linnik for the power) ✓;
  * TWIST §5 (3361, D=2 signed word, no even multiplier, two engines) and §8 ✓;
  * EXIT §9 (almost all, saving `X^{−1/1000}`) ✓; CURL §§8–9 ✓.

  "No obstruction to arbitrary turns" is the correct scope.
* §7 "Break symmetry at a minimum" replaces the z122 "Force a loan" item. This is justified: VERIFY §§1–4 shows that the
  THREE §12 one-half loan on a shortest approach is equivalent to a word tie plus Type II, so it cannot bypass Type II.
  The opposite-loan half of the old item is now covered by the CROSSING and TRANSPORT lines in §6. HALF §§5–6 (López
  at 3361 only) ✓, ORBIT §§1–3 ✓, SEAM §4 (O4).

## 4. Form and caps

* STATUS has 250 lines (cap). The new §1B item is 2 lines (cap 6).
* WAVES z123 has 11 lines (cap 12). It covers all 16 lanes: CORRIDOR, COST, CROSSING, CURL, EXIT, FREEFORM, HALF, ORBIT,
  RAMIFY, REDUCE, SEAM, STRIP, TOUCH, TRANSPORT, TWIST and VERIFY.
* FRONTIER §6 has one new line plus two in-place extensions. Do not stack wave blocks.
* OPERATIONS: the pause block is correct (paused after z123; the authorization quote, quota, 13+3 authors, 40 reports
  matching the 40 files, four z123 scripts plus the z120 pressure script, ES open, no publication). The z122 block is
  demoted under a subheading.
* Triage per §0 is honoured:
  * one RECORD (FREEFORM R2, with EXIT §10 as a clause);
  * the BARRIER-SCOPED/METHOD-CX items go to FRONTIER §6;
  * NULL items go to WAVES only;
  * no lane proposed any other STATUS delta.
* EXIT's proposed "almost all primes, no exterior turn" clause was routed to FRONTIER §6 rather than STATUS, which is
  acceptable under the gate.
* Citations resolve to existing notes and sections. The STATUS brace path is the exception (O3).
* There is no ES, eventual-ES or priority claim. Labels are on every new claim.

## S1 recheck — `59d81bd2a`

**Scope.** I read `git diff cb95c942f..59d81bd2a -- FRONTIER.md STATUS.md WAVES.md` and checked R1–R3 and the optional
items against the §0 findings above. I also ran `git grep` for `1/23` and "only II₁" in all master files. I ran no new
experiments and re-audited nothing.

* **R1 fixed.** The FRONTIER §6 z115 "Minimum winding" line now states:
  * `ν≪_ε p^ε` and `≫p^(19/23)` at a common odd `ν₀≪_ε p^ε`;
  * z123 RECORD, citing FREEFORM §§6–11, REDUCE §§7–9 and STRIP §§1–5;
  * PROVED rel. §0 inputs, ineffective and not uniform in ε;
  * that it supersedes z120 UNWIND/FLOW and z116 WINDSEMI §19.

  The z116 pointer "see `MINWIND` above" stays correct. The remaining `1/23` occurrences are in supersession context
  (STATUS l. 84, WAVES z123) or in the dated z120 WAVES snapshot. Neither is a stale current claim.
* **R2 fixed in all three places.** STATUS, FRONTIER §7 and WAVES z123 `+1` now say that symmetric winding one is
  exactly II₁. They cite THREE §8 and call it a proper Type II subfamily that misses at 3361, where Type II holds. The
  census is cited as GEOM_LATTICE §§7,12, with VERIFY §3 retained as the 3361 illustration. This matches the sources.
* **R3 fixed.** The WAVES R line records this review on `cb95c942f`, including the EXIT §10 upgrade (O5), its verdict and
  the corrections.
* **Optional fixes:**
  * O1 applied: EXIT §§6–8,10, "at large primes 1 mod 4", and both tape lengths even.
  * O2 applied: the z123 block was moved to the end of the z120 line. Its CORRIDOR wording, "at a global minimum odd
    return of degree >1", matches CORRIDOR §0, which places no restriction by symmetry or cell.
  * O3 applied: reviews are now pointed to via FREEFORM §0.
  * O4 applied: the SEAM §4 wording now reads "signed axes, not a directed traversal".
  * O6 not applied; that is acceptable.
* **Caps.** STATUS has 250 lines, the z123 §1B item has 2 lines, and the WAVES z123 entry has 11 lines. No new claims,
  labels or ES/priority statements were introduced.

**S1 verdict on `59d81bd2a`: ACCEPT.**
