# z107 export consistency review (Claude Opus)

**Scope.** This review compares the master-file diff

```
git diff 5e94e15ec ed31a1a80 -- STATUS.md WAVES.md FRONTIER.md OPERATIONS.md
```

against the sources at `ed31a1a80`:
- the §0 blocks and cited sections of `notes/z107/{LINES,POTENTIAL,FREE}.md`;
- the 15 reports in `data/z107/xreview/`.

It is a consistency audit only: no reproof, and no origination. STOP was absent at the start and the end.

## Verdict

**ACCEPT.** I found no overclaim, wrong label or broken citation. The gate is respected:
- STATUS changes only the wave header, matching every note's "STATUS delta: none";
- the WAVES z107 entry has 7 lines;
- FRONTIER adds §6-style lines only, consistent with the BARRIER-SCOPED, METHOD-CX and NULL triages;
- OPERATIONS records the pause accurately.

The items below are optional.

## 1. Labels and scope, item by item

| master text | source | consistent? |
|---|---|---|
| WAVES `+` LINES §§1–7: index change recovers all Type II b=1 exits across seeds; other nonparallel outputs use `O_ε(Z^{9/10+ε})` classes per dyad; §8 a 5-neighbor at 2521 (EVIDENCE) | LINES §0 Result, Label and Scope | yes. The summability is stated as a class count, not a miss theorem |
| WAVES `−` LINES §6: nonparallel paid square-index turns miss `≍X/(log X)^{3/2}` hard primes (BV, semilinear and Selberg sieves, Mertens); not for arbitrary indices; §9 root lifts give back Type II | LINES §6, §0 Scope (§9: arbitrary root lifts recover all Type II tuples) | yes |
| FRONTIER LINES line (§§4–9): same content; "no infinite-miss theorem for that union"; "recovers exactly Type II, not a way to force it" | LINES §0 Scope | yes. §8 (EVIDENCE) is correctly not claimed |
| WAVES `+` POTENTIAL: donor cancellation reaches a triple outside the marked-word menu and the joint lcm bank; CERTIFIED 59929 single-bank failure, two suffice | POTENTIAL §§2,6; R1 and R3 | yes. "Outside the joint bank" reflects the corrected wording: the output contains 137, which the bank lacks |
| WAVES `−` POTENTIAL §§8–13 and FRONTIER: for each fixed bound on odd parts of *individual assisting* charges, infinitely many hard primes force an already word-soluble level (§12 rule); §13 scale restriction outside a sparse exceptional set, "not at every p"; "not an exclusion of general products with growing odd parts" | POTENTIAL §0 Fourth attack, Extension and Last attack; R4, R5, R6 | yes. The analytic list (PNT/Page, Siegel, Mertens, divisor bound) matches. The R line correctly notes that R4/R5 checked structure and dominant terms |
| WAVES `−` FREE: NULL (wrong character for Type I, prior z84 sign obstruction); EVIDENCE `I_q` hits 99/108 through 40000, "not an exact normalized-level count" | FREE §0, §3; Astra R3 + FIXES | yes. *Optional:* add the search restriction `b≤(p+1)/(2q)` stated in FREE §3 |
| WAVES `→`: no pointwise supply, ordinary counterexample or provability decision | all three notes | yes |
| WAVES `R`: five Opus (LINES), six Opus (POTENTIAL), four Astra (FREE, including rejected drafts and verified fixes) | the 15 files present | yes, and cross-lab throughout. FREE (Claude-authored) is reviewed by Astra; LINES and POTENTIAL (Astra) by Opus |

## 2. Withdrawals and repairs

* **FREE's withdrawals** (the lemma at §0.1 item 6 "no algebraic obstruction", and the checkpoint-2 data for 131 with the wrong
  progression) are internal to a new note. No earlier master quoted them, so no master correction is due. The R line's "rejected
  drafts" covers the Astra REJECT of checkpoint 1.
* **POTENTIAL's repairs** (the 137 "bank, not output" correction; the R4 O2 thin-set placement of 21841; the R5 citation) are applied in
  the note and are reflected correctly in the masters.

## 3. Gate and citations

* All cited paths resolve at `ed31a1a80`: the three notes, the `data/z107/xreview/` files, and this file. No master edits STATUS rows.
* The triages match their destinations:
  - FREE's "NULL + METHOD-CX" becomes a WAVES line only, with no FRONTIER line, as allowed by its triage ("merge there if recorded at
    all");
  - LINES (BARRIER-SCOPED) and POTENTIAL (METHOD-CX) become one FRONTIER line each.
* **OPERATIONS.** It says PAUSED after z107 at user request; no automatic continuation; the main checkout keeps the local pause record
  and RECOVERY; no external actions. This matches the 22:37 UTC directive. "Owed (z107): none owed" is consistent with the review
  inventory.

## 4. Optional precision items

* **O1.** WAVES POTENTIAL `+` cites "§§1–7, elementary". §7 itself is CERTIFIED (21841, same-engine replay); the PROVED content is
  §§1,3–6. Either narrow the citation or add "§7 CERTIFIED".
* **O2.** The FRONTIER POTENTIAL label reads "PROVED (rel. §9 sieve inputs)" for both clauses. The two-donor cancellation (§6) is
  elementary plus Dirichlet, and only the §12 clause needs the sieve inputs.
* **O3.** The FREE `I_q` count: add `b≤(p+1)/(2q)` as above.

None changes a conclusion. Nothing here infers ES, an ES counterexample or a provability result.
