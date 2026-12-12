# z94 export consistency audit (Opus)

Scope: scoped consistency audit of the proposed z94 master-file export only (`campaign-z86/z94-export.diff`, immutable,
63 lines) against base `f50f8d3a20c57dc8a27e0fc2372a0a9ead0fe6d1`. No full mathematical re-review. Reviewer: Claude Opus.

**Verdict: ACCEPT WITH ONE SMALL FIX (R1).** The export is consistent with the notes and their reviews. All three
lanes are triage NULL with STATUS delta none, and the export promotes nothing. No CLAIMED item.

## 1. Mechanical checks
* `git apply -p0 --check` succeeds at the base. Word-level diff: the only edits outside WAVES are the token changes
  z93→z94 in the FRONTIER header, the OPERATIONS `Owed (z94)` line (including "`WAVES.md` z94 R"), the STATUS "Last wave
  included" line, and the STATUS campaign line "z86–94". Everything else in OPERATIONS is unchanged.
* STATUS has 237 lines (cap 250). The WAVES z94 entry has 6 lines (cap 12) and uses `+ − → R` as the legend requires.
* No z94 item enters STATUS §1–§4 or FRONTIER §3/§4/§6. This matches every note's `Triage: NULL` and `STATUS delta: none`.
  The OPERATIONS line "none owed for promoted math" is therefore correct.
* Review pointers: every reviewed commit cited in the §0 lines is an ancestor of the base, and so is every report
  commit (8e1dcb128, e1e41c3f3, 128d077b8, 290d51193, c2f2f2e0d, b07e21cf5, f49b60060, 01d5322a9, 17d703085, 587475fd9).
  The hashes in the report headers match the §0 citations. After the last review, the note changes are limited to
  requested fixes:
  * SIMULTANEOUS: C1 (negative Pell supply made CONDITIONAL), `z<8e²t³`, the `g≤tm (a≥0)` remark, and §8 relabelled
    CERTIFIED with the Opus replay;
  * STANDARD: the review line, the §9 sentence added to §0 (R2 O4), and `e≡−p≡7 mod 8` (R2 O3);
  * UNORTHODOX: the Astra fixes.
* R line: `data/z94/xreview/` holds six Opus reports on Astra work (SIMULTANEOUS ×3, STANDARD ×3) and one Astra report on
  Opus work (UNORTHODOX). This matches "Six … and one …". Every report's verdict is ACCEPT, apart from UNORTHODOX
  "ACCEPT with minor fixes", whose fixes are applied.

## 2. WAVES claims against the notes
| WAVES item | source | finding |
|---|---|---|
| (p/11)=−1 exception: two individual Type II tests sharing the factor 55 | SIMULTANEOUS §3, Scope paragraph; relative to HEIGHT §10, as listed in §0 | matches. An exception is automatically ≡1 mod 24, so the omitted §1 hypothesis costs nothing |
| §5: a prime j suffices for Type II | §5 Overlap lemma ("a prime j, or j=1, forces an actual exit") | matches. The lemma applies only to a given tuple, and the WAVES line claims no supply |
| §7: one exchange pays only if `z<8e²t³` in the stated translation range | §7 Proposition (0≤a<d, one exchange); R1C verified the strict form | matches. The CONDITIONAL supply in §7 is not quoted, correctly |
| STANDARD theorem: at most `p^{2+o(1)}` primes `Q>100p²`, deletion, none for `Q>9p⁸/m`, no source | §2 Theorem and the remark after the proof (`B≤3p⁴`; two-Q case `Q≤2B`); §0 Scope | matches. **See R1 about the cited range and label** |
| CERTIFIED: no reduced pairs at 3361 or 76441 | SIMULTANEOUS §6; R1B §4 table (independent replay) | matches. The note also lists 409, 577 and 1621; the WAVES selection is fine |
| CERTIFIED: all 27 endpoints fail at 11929129, two implementations sharing SymPy | STANDARD §6; R1B §3 | matches (Q=2·3·497047, so Q² has 27 divisors) |
| UNORTHODOX: Assessment NULL, overclaims withdrawn | UNORTHODOX §0, §2 | matches |
| PROVED, STANDARD §8: inputs, q=73 or q≥83, soluble hard primes, arbitrarily many square-defect negative-content pairs, content-constrained rounding | STANDARD §8 Counterattack and the "genuine nearest rounding" part; §0 R2a line; R2 §3 | matches. "Arbitrarily many" means "for each L, infinitely many p" in the note. That is an acceptable compression |
| → no supply, no standard-conjecture implication, targets unchanged | STANDARD §0 Scope, SIMULTANEOUS §0 Scope, UNORTHODOX §0 | matches |

## 3. Findings
* **R1 (required, wording).** The WAVES line cites `notes/z94/STANDARD.md` §§1–3 with the label "elementary". However,
  STANDARD §3 is a corollary relative to Dirichlet GRH, as stated in the §0 label. The claim quoted in WAVES is exactly
  §2. Fix: cite "§2, elementary", or write "§§1–2, elementary (§3 rel. Dirichlet GRH)".
* **O1 (optional).** FRONTIER contains no z94 text, but its header now reads "inline (zNN) updates through z94". z94 is
  the first wave with no FRONTIER mention (z86–z93 each have at least one). There are two options:
  * accept the header as an "as-of" marker;
  * add the single merged FRONTIER §6 line suggested, as "at most", in STANDARD R1/R1B/R2 and SIMULTANEOUS R1B/R1C, for
    example "sign-filtered best-pair descent misses on sterile soluble primes; paired-conic overlap empty at 3361/76441;
    split integral defects ⇔ rigid Type II, empty at 3361 (z94 STANDARD §§8–9, SIMULTANEOUS §§5–8)".

  The brief says "all NULL, no promotion", so the first option is compliant. This is not a consistency error.
* **O2 (optional).** In the SIMULTANEOUS `+` line, "§§1–7" also covers §2's CERTIFIED lists and §7's CONDITIONAL supply.
  The items actually quoted are in §§3, 5 and 7, so citing those sections would be tighter.
* The STATUS campaign line still describes only z93. Since z94 has no STATUS content, this is acceptable.

## 4. Not checked
* No mathematics was re-derived, and no scripts or certificates were replayed. I relied on the seven review reports.
* I did not audit the full STATUS/FRONTIER text beyond the diff hunks.
* The final `R` wording ("Export consistency pending") is left to the director.
