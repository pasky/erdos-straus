# Opus 5.5 hostile cross-lab consistency review of the z122 master export (`6a02b6808`)

Reviewer: Claude Opus 5.5 (side agent z122-rexport), cross-lab on a GPT-6.3 Astra-authored wave and Astra/director export.
Object: `git diff b417d43b5..6a02b6808 -- STATUS.md WAVES.md FRONTIER.md OPERATIONS.md` (24 insertions, 7 deletions). The
diff `b417d43b5..6a02b6808` touches no files other than these four masters, `notes/z122/`, `data/z122/` and four
`scripts/z122_*.py`. There are no errata to older notes.

**Verdict: ACCEPT-WITH-FIXES.** There is no CLAIMED proof or disproof of ES, and no major flaw. Nothing in the export
promotes a loan to a supplied object, or a planted-marker drop count to progress toward 1. STATUS correctly gets no §1/§2
delta. All 20 lanes appear in both WAVES and FRONTIER. The caps hold. Three items are required before the export is
final. F1 is a framing and base-text omission that a reviewer explicitly asked to be applied at export. F2 is a label
slip: conditional sections are cited under "PROVED". F3 omits a conditional method counterexample, and the FRONTIER
wording makes that result look open. F4 is bookkeeping.

## 1. Scope and exclusions

Read: AGENTS.md, OPERATIONS.md (z121–z122 parts), the full diff, and the §0 blocks of all 20 notes in `notes/z122/`
(Result/Label/Scope/Review/Triage, every round). For the claims the export quotes most strongly, I checked the theorem
statements and hypotheses in these sections:
* WILD2 §§6–11: the formulas for the owners, s, t, R_A and R_B; J=⌊b/(100j)⌋; the terminal costs; and Burgess vs GRH.
* LOAN §§1–4 and §§6–10: the theorem, the descent arithmetic and the "no supply" clause.
* THREE §§8 and 12: the corollary's three cases, r≤7, and the retained midpoint.
* LIFT §§6 and 8: Theorem D, the sharpness example and Theorem F.
* ORDER §§7–9: the L=0 theorem, Z=1 and ★, and the 1249 survivor.
* MINIMUM §§7 and 9–10: the threshold, Γ_min≤8q₀−5, and payment by a balanced optimizer.
* FREEDOM §2: the bridge theorem and the restricted-endpoint corollary.
* WILD §3 (statement) and §10.2 (the least-nonresidue hypothesis).
* RIGID, ROUND and WILD3 §0, for their conditional sections.

I grepped all 44 reports in `data/z122/xreview/` for verdicts and export/triage/STATUS instructions. I read in full the
export-relevant parts of `REVIEW_FREEDOM_OPUS.md` (§§2.1, 5), `REVIEW_FREEDOM_OPUSP.md`, `REVIEW_LIFT_OPUSP.md`,
`REVIEW_LOAN_OPUS.md` and `REVIEW_PHASE_OPUS.md`. I confirmed that every cited file and section number exists.

**Not done:** no proof was re-verified beyond reading the cited theorem statements. There was no audit of analytic
inputs (GRH/ERH, Burgess, Bourgain–Garaev, sieve constants), no replay of scripts or examples, no new experiments, no
priority search, and no redo of the 44 specialist audits. I did not read the local strategy screen
(`.pi/side-agents/campaign-z122/RPLAN.json`, uncommitted) or check the quota figures.

## 2. Required fixes

**F1 (FRONTIER §7 base text and WAVES; substance and form).** `FREEDOM.md` §2's **Corollary (restricted endpoint)** is
not exported. It says: from a signed start with `r<4q`, product-divisor resets with rebounds pay at some
`m≤√p/(48q)` **iff** a Type II packet `R=1` exists in that range. At large hard p the same holds through the hub, with
range `√p/(144ℓ)`. So within that range, reachability is never the obstruction, and small-diagonal reset descent is
*equivalent* to classical small-diagonal Type II existence. `REVIEW_FREEDOM_OPUS.md` §§2.1 and 5 explicitly asked the
export to rewrite the FRONTIER §7 item "Finish a defect descent at fixed p" in this sense. That item is the first one in
§7 and is still framed as a live descent programme. The export only appended "Prefer an exit outside the schedule" and
the WILD2 text. Its base sentence about landing "at a trapped start (REM §§7–7.1)" also stands unrevised, although both
REM plants are escaped by one uphill rebound (FREEDOM §2). AGENTS §4 says superseded base text must be rewritten.
WAVES says only "escapes both REM plants with one rebound". Required:
* rewrite the §7 item so that its small-diagonal part reads as the existence of a Type II packet at a small signed
  diagonal (FREEDOM §2 Corollary, with the exact ranges). State that the REM traps bind only monotone or low-budget
  paths;
* add the equivalence to the WAVES `+` FREEDOM §2 clause.

Optionally, the orchestrator could add a FRONTIER §4 screen ("reset-path obstructions at small diagonals: test the idea
against direct small-diagonal Type II existence, FREEDOM §2"), as the reviewer suggested. It is the orchestrator's call
whether this counts as BARRIER-BROAD.

**F2 (labels: conditional sections cited as PROVED).** The new FRONTIER line "Scheduled exits and pooling" says
"PROVED rel. each §0" and then cites `RIGID.md` §§1–7 and `ROUND.md` §§5–7,9–11. The WAVES `−` line cites "RIGID
§§1–7" and "ROUND §§5–7" under the header "PROVED … unless noted". But `RIGID.md` §7 is **CONDITIONAL on Hu Thm 1.1 via
rational truncated Vojta** (RIGID §0), and the final paragraph of `ROUND.md` §7 is **CONDITIONAL** on the same (ROUND
§0). Required: cite RIGID §§1–6 (the pooled-bank statement quoted is §§1–5) and ROUND §§5–6 plus the unconditional part
of §7. Alternatively, append "(§7 CONDITIONAL on truncated Vojta via Hu)" in both files.

**F3 (omission that also misleads by contrast).** `WILD.md` §§3–6 is not exported anywhere. The result is CONDITIONAL on
quantitative Hardy–Littlewood prime tuples: at infinitely many p≡1 (840), all minimum-product mixed cycles come from one
chordless alternating cycle of arbitrary even length ≥4. Every eligible vertex level of every minimizer, and every
l≡3 (4) up to k, misses all three slots, even with arbitrary resplitting. This is WILD's main R1 result (triage
METHOD-CX). FRONTIER's new clause ends `WILD2.md` §§1–4 with "not a minimum-cycle result". That suggests the minimum
version is untested, but WILD §§3–6 gives it conditionally, for minimum *product* (not minimum length). Required: add a
clause next to the WILD2 §§1–4 clause in the FRONTIER §6 "Return at cost one" line. Suggested wording: "`WILD.md` §§3–6
(CONDITIONAL on quantitative prime tuples): even all minimum-product mixed cycles, at every eligible vertex and level,
can miss; not minimum length". Also add WILD §§3–6 to the WAVES `−` line.

**F4 (WAVES `R` line).** Replace "Export consistency review pending" with a pointer to this report and its verdict, and
list the fixes applied. The PHASE and WILD3 fixes were "not re-reviewed" (their §0). Say so in the R line, or leave that
in the notes.

## 3. Recommended (non-blocking)

1. **WAVES header.** It names only Dirichlet GRH, but `WILD3.md` §3's supply uses Lean-checked **Dedekind ERH**
   (`notes/z99/LIT_UPDATE.md` §1, unrefereed). Name it, or say "GRH-type inputs as in each §0".
2. **`WILD` §10.2.** The note itself says Ankeny under Dirichlet GRH suffices. Writing "CONDITIONAL on §10.2's
   least-nonresidue bound" alone undersells this: add "(implied by Dirichlet GRH via Ankeny)".
3. **New FRONTIER §6 line "Scheduled exits and pooling".** The BACK, DUAL, EVEN, FAN, FLOOR and FUSION reviews each
   asked to *merge* into the existing REM/PIVOT "Defect resets" line, as AGENTS §3 requires for the same root cause. A
   separate line is defensible given the length of that line, but say why, or merge it.
4. **Scope in the same line.** "At relative density one" grammatically attaches only to FAN. BACK's scope is "outside
   ≪X/(log X)² integers p∈[X,2X]", so state it. FUSION §§8–9 is a count: "outside O(X^.981) inputs", not a pointwise
   exclusion. "(3)" is BACK's local equation number; write "aggregate factor budget".
5. **LOAN §§1–4 clause** ("cheaper even returns need actual complementary coverage"). This is too vague to carry the
   barrier. Suggested wording: "at a minimum odd return the cheaper-even marked graph is parity-trivial, so every
   single-stretch target reverses all unmarked occurrences (§1); per-tape coverage does not give simultaneous coverage
   (§2); the §4 two-loan example is not minimal and already has ★."
6. **SHEETS.** In WAVES, "primary-dominant case pays" should carry the note's EVIDENCE caveat. Strict dominance was never
   witnessed, and every |B|≤|A| case seen was already on MINIMUM §8's paid line. In FRONTIER, "SHEETS §2 … CERTIFIED"
   should add "infinitude CONDITIONAL on Schinzel H".
7. **FRONTIER §7 "Force a loan" item.** Add review pointers (`REVIEW_LOAN_OPUSC.md`, `REVIEW_THREE_OPUSC.md`), as the
   neighbouring items do. In the WILD2 text add the owner sign condition χ(u)=−1 next to `4uv≡1 mod p`. Also note that Θ
   is the length of the *designed* chain (J=⌊log₂p/(100 log₃p)⌋); the note's §0 says ≫.
8. **WAVES FREEDOM R2.** Optionally add "multiplicity weaker than Liu II Thm 9.2 / z75" (`REVIEW_FREEDOM_OPUSP.md` P2).
   The header's "No priority claim" already covers priority.
9. **OPERATIONS/WAVES.** The "Independent Opus 5.5 strategy screen" has no committed artefact (it is local `RPLAN`).
   This follows the z121 precedent, but the R line should say it is local.

## 4. Checks that passed

* **Lane coverage.** All 20 lanes appear in WAVES and in FRONTIER §6/§7: BACK, DUAL, EVEN, FAN, FLOOR, FREEDOM, FUSION,
  LIFT, LOAN, MINIMUM, ORDER, PHASE, RESCUE, RIGID, ROUND, SHEETS, THREE, WILD, WILD2 and WILD3. PHASE is merged into the
  BUDGET line, as its review required. LIFT credits Liu I and FREEDOM is not HEADLINE, both as their priority audits
  required.
* **Statements against sources.**
  * WILD2 §7: the formulas for the reduced numerators, s and t as ceilings, factors >exp((log p)^.1), planted gcds and
    divergent final costs. The "subpower first terminal cost rel. GRH, much weaker than §6" matches §§8 and 11.
  * LOAN §§7–10: synchronization, then descent, with Type II at degree three and no supply. The §5 count is CONDITIONAL
    via Extension S.
  * THREE §12: one loan in one of the three listed shapes gives a cheaper symmetric return through the same midpoint
    (Type II at r=3).
  * LIFT: §6 shows rank ≤2 rounds and gives rank-three sharpness rel. GRH; §8 reduces to a pair or singleton on the full
    list.
  * ORDER §8: L=0 with Z=1 gives ★.
  * MINIMUM: Γ≤3 pays, and balanced optimizers pay; the threshold misses at 41/55 (EVIDENCE).
  * RESCUE R2: unbounded rank at selected pivots.
  * FAN, BACK, EVEN, RIGID and FUSION: scoped no-gos; "None rules out alternative schedules or fresh factors" is present.
* **No overclaims.** No ES or eventual-ES claim and no priority claim. "Θ(log log p) drops" is not presented as progress.
  The FRONTIER §7 question explicitly asks to control the *remaining* numerator. Loans are always "need/force", never
  "supplied".
* **Caps.**
  * STATUS: 249 lines (≤250); no §1 or §2 change; only the "last wave" and "Paused after z122" edits.
  * WAVES z122: 10 lines plus the heading (≤12).
  * FRONTIER §6: one physical line per item. The lines are very long, but that follows existing practice.
* **OPERATIONS.**
  * The pause is restated with the explicit-resume condition and the authorization is quoted.
  * The quota figures are within the user's limits (29%/7% against 50%/30%).
  * The z121 block is moved under its own heading, consistent with z120.
  * The four committed lane scripts match `scripts/z122_*.py`, and the 44 reports match `data/z122/xreview/`.
* **Citations.** Every cited note and section number exists (checked mechanically). No master quotes a result that z122
  refutes or downgrades, so no immediate error propagation is owed.

## S1. Recheck of the corrected export (`ebbadee91`)

Scope: `git diff 6a02b6808..ebbadee91 -- FRONTIER.md WAVES.md`, read against §§2–3 above and the cited note sections
already read for the main review. This is a rapid recheck, not a re-audit: no new experiments, no proof checks and no
other files.

**Verdict: ACCEPT.** F1–F4 are fixed, and no new error was introduced.

* **F1.** The FRONTIER §7 item "Finish a defect descent" is rewritten in place. It now states FREEDOM §2's iff with both
  ranges: `m≤√p/(48q)`, and `√p/(144ℓ)` via the hub. The REM traps are rescoped to specified rows and monotone resets,
  each escaped by one uphill rebound using its planted witness. The superseded "trapped start" sentence is gone. WAVES
  states the equivalence. ✓
* **F2.** RIGID is now cited as §§1–6 and ROUND as §§5–6 (plus §§9–11) in both files, so the conditional §7 material is
  no longer cited under PROVED. ✓
* **F3.** WILD §§3–6 is added to the FRONTIER "Return at cost one" line and to the WAVES `−` line. Both state the
  condition (quantitative prime tuples) and the minimum-product, not minimum-length, scope. ✓ Nit: `k` is WILD's local
  `4^m h−1` and is undefined in FRONTIER; "through the cycle's product level" would avoid that.
* **F4.** The R line cites this report and marks the strategy screen as local. ✓
* **Recommendations applied:**
  * Dedekind ERH is named, and the hypothesis is shown to follow from Dirichlet GRH via Ankeny.
  * The new line is merged into "Defect resets".
  * The BACK and FUSION scopes are explicit.
  * The LOAN §§1–4 clause matches §1 items 1–2.
  * The SHEETS Schinzel dependence and the EVIDENCE caveat are present.
  * The WILD2 clause now has χₚ(u)=−1 and says "designed chain".
  * Review pointers are added, and the Liu II/z75 comparison is included.
* **Caps.** The WAVES z122 entry is still 10 lines, STATUS is 249 lines, and FRONTIER §6 still has one line per item.
