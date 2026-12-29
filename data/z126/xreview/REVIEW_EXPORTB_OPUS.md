# z126 export consistency audit (Opus, hostile, quick pass)

Pin audited: `ba805b0c1` (Astra export). Scope: `git diff ba805b0c1^..ba805b0c1` of FRONTIER, WAVES, OPERATIONS,
STATUS and notes/z125/CORNERS.md, checked against the §0 blocks (and SYNC §6 in full) of the notes/z126 sources. I did
not do any new research review, replay or check of proofs. Time-boxed to about 5 minutes.

**Verdict: ACCEPT WITH MINOR FIXES.** No overclaim about ES. No headline or record change. ES is stated as open
throughout. No priority claim. Caps are met: WAVES z126 is 9 lines, and STATUS is 250 lines, exactly at the cap. No proof
claimed and no service error seen.

## Checked consistent
* SYNC §6 vs. WAVES, FRONTIER §7 and the SYNC §0 block: there is one table W of `⌊p^(1−ρ)⌋` projected f turns. Every
  subset of size ≤`p^η` is an exact intersection. The winding is one odd ν≪p^ε per (i,k) with no internal O or E. A ν
  common to all prescriptions needs E allowed. The hub repeats, and §6 claims no control at the minimum, matching §6
  "Limit". FRONTIER's "does not target paying labels" matches the "need not contain any preassigned target" in §6.
* The STATUS odd-θ clarification ("distinct forward anchors, edge-disjoint middle paths … not disjoint terminal legs") is
  a scope **narrowing or clarification**. It is consistent with FREEFORM §11 (capacity-one minimum-cost flow, distinct
  anchor labels). It is not an upgrade, so the gate is fine.
* The CORNERS §4 erratum matches TWINS §1 (the generator's solution `(mu, muK, pmK)` is Type I and off-trace, and (1)
  gives a second one) and UNROLL §3 (unreduced retention fails at 753001). The FRONTIER change "reduced test only" is
  correct.
* TWINS §§2–7: the power-saving exclusion is stated correctly, including "even unreduced". UNROLL R2's ERH dependence is
  correctly labelled CONDITIONAL. SEED, WILD3 (Schinzel H for §6), WILD, WILD2 (`p^(1/4−ε)`, the selected q-plane
  families) and WILD4 all agree with their §0 blocks.
* OPERATIONS: "21 Astra lanes + director SYNC" matches the 22 notes in `notes/z126/`. The pause instruction, the CROSS
  disclosure and the "ES remains open" statement are all present. Every lane has review reports in
  `data/z126/xreview/`.

## Required fixes (minor)
1. **WAVES z126 `R` line**: replace "Export awaiting Opus consistency check" with a pointer to this report.
2. **WAVES z126 SYNC line, and FRONTIER §7 where it says "one odd winding ≪p^ε per end prescription"**: add that the
   §6 construction has ν≫p^η (SYNC §6 says so explicitly). Otherwise "subpower" reads as small. Also state that c
   depends on (ε,η,ρ). FRONTIER says `c_ε` in the first clause and "all three" later; make the two agree.
3. **WAVES TRACE clause** "No slot there pays; an actual supported ratio is still needed": add "at a prescribed p". TRACE
   §10 does produce an R-supported Type II ratio at infinitely many *constructed* p (rel. FHRSS, preprint). The source
   says "No term U_i of (9) is an ES denominator". Use that wording rather than "no slot pays".
4. **WAVES `−` MIN/CONTROL line**: label 4545 and 3537 as composite/formal controls, as FRONTIER does ("the composite
   4545"). As written, the line could be read as a statement about primes.

Optional: the CORNERS erratum could add that factor extraction with the old factor 11 already escapes (UNROLL Result),
so that "retention fails" is not read as "no transfer pays".
