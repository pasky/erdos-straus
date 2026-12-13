# z95 export consistency audit (Opus, scoped)

**Audited:** the immutable `campaign-z86/z95-export.diff` (63 lines; FRONTIER, OPERATIONS, STATUS and WAVES), applied to
`4493d713f68f77222b8d7d37ffc4c5b75b79eed8`. `git apply --check -p0` is clean, and the preimage blob hashes match HEAD
(`0f21b18e4`, `d8268cc5f`, `6f135b30c`, `07091c6ff`).
**Sources:** `notes/z95/INTERIOR.md` and `notes/z95/HOROCYCLE.md` at 4493d713f, and the seven reports
`data/z95/xreview/REVIEW_{INTERIOR,INTERIOR_R1B,INTERIOR_R1C,INTERIOR_R2,HOROCYCLE,HOROCYCLE_R1B,HOROCYCLE_R1C}_OPUS.md`.
**Scope:** consistency only, with no mathematical re-review. HOROCYCLE was retired INCOMPLETE at R1c. I had no access to
its uncommitted draft and did not consider it. The `R` phrase "Export consistency pending" is left to the director.

## Verdict
**CONSISTENT. No required fixes.** No promotion is made, and both notes keep Triage NULL and STATUS delta none, as the
export says. Every WAVES claim matches the note sections it cites and the labels that the reviews support. The optional
items below are wording only.

## Header and master edits
* FRONTIER: the header is changed to "through z95" and nothing else. This follows the z94 export (`cfe5c9790`), which
  also changed only the header. Neither note has a required FRONTIER entry.
* STATUS: the lines "Last wave included: z95 (2026-12-13 UTC)" and "z86–95" are updated. No row changes, and STATUS stays
  at 237 lines after the patch, within the cap of 250.
* OPERATIONS: "Owed (z95): none owed for promoted math … `WAVES.md` z95 R" is correct, since nothing was promoted.
* After the patch, no stale `z94`/`z86–94` strings remain in STATUS, FRONTIER, OPERATIONS, README or paper/README.
* The date is consistent with the last z95 commits (2026-12-13, about 13:17 UTC). The WAVES entry is 6 lines, within
  the cap of 12.

## WAVES z95 line by line
1. **`+` PROVED (INTERIOR §§2,5–7, rel. EGZ for the weight test), threshold 3(1−1/m).** This matches §5 (W>3(1−1/m)
   ⇒ ES(p), with the minimal-anchor proof and V₀ handled by §2's EGZ compression) and REVIEW_INTERIOR_OPUS ("PROVED rel.
   EGZ"). "Under §2's split and chain hypotheses" matches "In §2 let m=|A_s|". The Vieta classification of labels
   D|p²−4 (§7 completeness, including the degenerate case D≡7 mod 8) matches REVIEW_INTERIOR_R1B, which calls it
   "PROVED (elementary)". EGZ is correctly scoped to the weight test only.
2. **`+` CERTIFIED (§§7–8), 40 shifts and 29761.** 24+16=40 misses, and the payment at n=5, a=17. The engines named
   (Lucas/divisor for the author, Miller–Rabin/rho for Opus R1B §4; trial division for the author, an independent sweep
   for Opus R1C §3) match the note. I replayed both scripts as a bounded check. `z95_interior_ap.py` printed 24 and 16
   missed H and the stated U, W, h, D, Q. `z95_interior_support.py` printed 22 ordered hits at 29761≡361 (840), and
   gcd(D,p²−4)=1 holds for all 22. "Every Type II label" is justified because the X range is exhaustive (§8, and R1C,
   which widened it to (p/4,p)).
3. **`+` PROVED (HOROCYCLE §§1–5, rel. §0 inputs).** The proper-subpattern main term is (H9), for m≥m₀(δ) and 0≤r<2m,
   and REVIEW_HOROCYCLE_R1B lists it as proved. "Does not establish (H11)" matches §5 and the R1C verdict ("no
   accidental implication for the untwisted (H11)").
4. **`−` Assessment (INTERIOR §10).** This matches the §10 conclusion ("baseline, not a strict inequality"). Strictness
   is equivalent to a negative word (R2 N3, now in the note).
5. **`→` no length, ES or target change.** Correct. Neither note has a STATUS delta.
6. **`R`.** The seven Opus reports exist. HOROCYCLE §0 reads "Incomplete lane. Only the finished reductions through R1c
   are included", which matches. I took the "provider block" wording from the director and could not check it against
   the notes.

**Edits made after review (4493d713f).** I checked these. INTERIOR §10 applies R2's N1 (p≡1 mod 8 at the display), N2
(boundary words (1,2,p+2) and (1,p+2,2) excluded, positive sign) and N3 (equivalence with a negative word). The §0
Result, Label and Review lines now match R1c and R2. HOROCYCLE changes only its §0 Scope and Review lines; R1C's
"accepted as scoped" is accurate. Neither change adds new mathematics.

## Optional (wording only)
* O1. In line 4, "No general source of the required factors" really comes from INTERIOR §§4,7–8 (remaining supply, the
  gap, the 29761 kill), not from §10. The pointer could read `INTERIOR` §§4,7–8,10.
* O2. Line 3 puts a non-implication under a `+` PROVED tag. Starting it with "But" would make it read less like a proved
  result.
* O3. In line 5, "ES result at all primes" could be read as "no ES result at all". "ES for all primes" would be clearer.
* O4. Like z94's R line, the R line could say the seven Opus reports are "on Astra work", so that the cross-lab rule is
  visible.
* O5. The reviewers proposed optional FRONTIER items that were not adopted: a one-clause mention in §7 item 14
  (HOROCYCLE R0) and a §6 METHOD-CX line for the INTERIOR §8 kill (R1C). Leaving them out is consistent with the NULL
  triage. Adopting either is the director's call.

**Not checked:** mathematical correctness beyond the two replays, and anything outside the diff and the two notes.
