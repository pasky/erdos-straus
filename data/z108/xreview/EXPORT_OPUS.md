# z108 export consistency review (Opus) — `ae1476bbd` on campaign/z108

Reviewer: Claude Opus 5.5, final consistency audit only (not a reproof). Target: `git show ae1476bbd -- STATUS.md FRONTIER.md WAVES.md OPERATIONS.md`, compared with the §0 blocks and the cited sections of `ae1476bbd:notes/z108/*.md` and the inventory of `ae1476bbd:data/z108/xreview/`. No replays (none needed). No STOP file present.

## Verdict
**ACCEPT WITH FIXES.** Three MUST items, all wording-only. No promoted item overstates ES; "ES open" is kept everywhere; no CLAIMED item. The export matches the notes on the three STATUS promotions (Hu's conditional count §1B, least denominator §1D, interval PID §1E) and on the §2 item 5 abc alternative, apart from the items below.

## MUST
1. **STATUS §1B "Upper side" breaks the 6-line cap and drops Hu's deduction from the hypothesis.** At `ae1476bbd` the item spans STATUS lines 75–81, which is 7 lines; AGENTS §3 caps it at 6. The new row reads "CONDITIONAL on rational-point truncated Vojta". However `HU.md` §0 says "The deduction is Hu's (external) and informal; we saw no formalization of it", and FIBRE's label is "CONDITIONAL on OAI26 Thm A … and on Hu §§3–6". FRONTIER §7 item 1 and WAVES both say "and Hu's unrefereed deduction", but STATUS does not.
   *Fix:* move the Hu sentence into its own bullet, e.g. `* **Conditional upper side (z108):** CONDITIONAL on rational-point truncated Vojta (Hu Thm 2.1 = OAI26 Thm A over ℚ) **and Hu's unrefereed, unformalized deduction** (two internal audits `notes/z108/HU.md`, `FIBRE.md`, Astra PASS): … ≪ n^ε … (`notes/z108/REFINE.md` §2). No lower bound.` This makes the bullet a separate conditional quantity rather than a second row for the unconditional exponent. Alternatively, keep it in place, add the clause, and compress lines 79–80 so the item is ≤6 lines.
2. **GEOM §11 is labelled "PROVED rel. … Kummer-field GRH" in FRONTIER §6 and WAVES.** The note's §11 Sharpness theorem is "relative to Dedekind GRH for the Kummer fields". That hypothesis is not the Lean-checked Dirichlet GRH that STATUS §0 accepts as an upgrade. The Dedekind ERH Lean report (STATUS z99 literature line) has never been vetted as an upgrade. Under the repo's label conventions the clause is therefore conditional.
   *Fix (both files):* "CONDITIONAL on Dedekind GRH for the §11 Kummer fields (plus Chebotarev, BT, Mertens): any diverging delay budget admits blocks even at 8/131 and 8/241."
3. **The STATUS §1D least-denominator row is missing its priority status.** AGENTS §3 requires a checked priority for a RECORD, or else a mark. `STANDARD.md` §0 says "no claim of external priority", and the reviewer's addendum says "no numerical or priority check". The row says neither.
   *Fix:* append "external priority unchecked (cross-lab Opus review `REVIEW_STANDARD_OPUS.md`, analytic only)".

## SHOULD / optional
* FRONTIER §6, the z99 line, z108 RECORD clause: "PROVED rel. Burgess, explicit integer abc, PNT and Dirichlet". RECORD §0 makes the full terminal corollary rely also on Dirichlet GRH (§4, line 101). Add "(whole z102 terminal portion also rel. Lean-checked Dirichlet GRH)".
* The FRONTIER §6 POWER line should add "for sufficiently large p". By POWER §2 the bound crosses p only at `log p≈4.13·10⁵`. Also "admissible" slots there is "actual" slots in the note. WAVES calls the same hypothesis "gaps inequality" and FRONTIER calls it "family-385 simple-part bound". Use one name, e.g. "Gaps `I:gap` (family 385, unverified manuscript)".
* WAVES cites NUMERATOR as §§1–6,9 and FRONTIER cites §§1–6,8–9; align them. ADD §10 (Theorem E, X^{θ+o(1)} count rel. Dirichlet GRH) is cited in both places but not summarised. That is harmless, but the citation could drop §10.
* STATUS §1E merged PID row: the old z73 row's pointer `LOGIC_PID_DIRICHLET_AUDIT.md` was dropped. Keep it in the "PROVED rel." list.
* OPERATIONS: "the harness's automatic retry was interrupted" is a little loose. `ALERT-TRAP.archive` says one automatic retry attempt started and then "Aborted after 1 retry attempt". Suggested wording: "one automatic retry attempt began and was aborted; no manual retry".

## Checked and consistent
* Caps: STATUS is 238 lines (≤250). The z108 WAVES entry has 11 lines (≤12). New FRONTIER §6 entries are one line each.
* WAVES R line: the count of 22 `REVIEW_*.md` reports is correct (ADD, COMPLEX ×3, DONOR, ENERGY ×2, FAMILY/FIBRE/HU Astra, GEOM, NEWS, NORM, NUMERATOR, ORBIT, POWER, RECORD ×2, REFINE, SEEDS ×2, STANDARD). OPERATIONS "none owed" is consistent with the note Review lines.
* STATUS §1D vs STANDARD §6 Thm 2 and §10: the exponent `1+.05/max(B,2)−o(1)`, one predetermined S of ≤(log log X)^B primes, the γ range, and the ineffectivity via Siegel–Walfisz all match. "ET" enters via the z80 sparse-set transfer.
* STATUS §1E vs COMPLEX §9 clauses 1–2 and (GT): one PID, primitive classes, intervals with b infinite, and the genus test all match the note. The "B+F+N" axioms are spelled out as in the note's STATUS delta.
* §2 item 5, FRONTIER item 9 and WAVES vs NEWS §2: `B^1000500`, depth `<E₂(24091)=2^(2^24091)` at (17,{1,5}), and the z99 EffectiveABC naming all match.
* REFINE: "D|gcd(x,y)" is a valid subset of the note's L=1 class (for odd D the two are equal). The HJ-length count in FRONTIER §7 matches REFINE §3. The Lean split check exists (`scripts/z108_refine.lean`).
* GEOM: the rate-2/3 elementary equivalence and the Vojta-conditional fixed-delay equivalence match note §1. DONOR (99 donors at 3361), SEEDS (`X/(log X)^{R(M+1)+3/2}`, g=7), NORM, ENERGY (b=2 modulus convention), COMPLEX §§1–3 and ADD/NUMERATOR "iff divisible by 4" all match their §0 blocks.
* FAMILY is NULL and correctly appears only in WAVES and the FRONTIER literature pointer. The TRAP draft is excluded (worktree 0024 locked, archive present).
