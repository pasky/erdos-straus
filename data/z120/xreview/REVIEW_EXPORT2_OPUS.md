> Opus 5.5 supplement (2026-12-28 UTC). Consistency review of the revised master-file draft against `4e3cc6b04`, before final corrections. Same reviewer as `REVIEW_EXPORT_OPUS.md`.

# z120 final export: consistency review of the STATUS/FRONTIER/WAVES/OPERATIONS diff

**Compared:** `git diff 4e3cc6b04` → working tree of the main checkout, on the four master files. I checked them against the current `notes/z120/*.md` §0 blocks, their errata and the cited sections.

**Verdict: ACCEPT-WITH-FIXES.** No new STATUS claim overstates its source, and nothing is fatal. Specifically:
- Every almost-all or selected-prime item keeps that scope: LIULIFT, ARTIN, MULTIPLIER and the CUTS ray counts.
- Conditional parts stay conditional: RARETAIL §§5,9 on S3, REGULATOR §§6,14 and §14.1, and EQUIVAR §§9–13.
- The superseded rows are replaced rather than duplicated: z116 §19 in both STATUS §1B and the FRONTIER MINWIND line, and z85 B in both places.
- STATUS is 248 lines and the WAVES entry is 12 lines, so both caps hold.

## What I checked

- **UNWIND/FLOW record row (STATUS §1B, FRONTIER MINWIND line).** The exponents (1/23, 18/23), "based", "ineffective" and the shared pressure input all match UNWIND §§4–5 and FLOW §§7–8,13 plus the FLOW erratum ("pressure upgrade is from UNWIND").
- **SYNTHETIC record row (STATUS §1B, FRONTIER z85 row).** The statement and the GRH removal match SYNTHETIC §10 P and its erratum ("polynomial-shift refinement of z85 B … needs no GRH; this does not remove GRH from A's log₂R clause"). Dropping B's GRH sentence is consistent with that.
- **LIULIFT row (STATUS §1A).** It matches §6 D, the updated §0 STATUS delta and the erratum crediting Liu II Thm 6.2 and Kastoris Thm 1.1. I confirmed in the cached Kastoris text that Thm 1.1 gives the almost-all p≡1 (8) statement.
- **ARTIN row (STATUS §1D).** It matches Theorem P (both `D_b` and `P_b`, including the Type II-only version). Leaving Q out is consistent with the erratum restricting it.
- **CUTS line in FRONTIER.** The broadening from the six hard classes to "p≡1 (24)" is backed by the new CUTS erratum ("the proof of (11) needs only p≡1 (24)"). I confirmed this from the proof itself: it uses only 8 | p−1 and 3 | p−1.
  - Independent check: no violation at any of the 2212 primes p≡1 (24) below 2·10⁵.
  - Equality (23/22) is already attained at the non-hard prime 24793 (x=12320).
  - The p^{1−ξ} sparsity clause matches §§11.1,13.
- **LIULIFT "relative density one among primes 1 mod 8" and "q least".** This matches the new LIULIFT erratum and Theorem I's scope.
- **REGULATOR line in FRONTIER §7.** The O(P^.995) bound matches the erratum's arithmetic: .256+.243+(2/3)(1−.256) = .995.
- **Other FRONTIER §§6–7 wording.** The EQUIVAR line ("imposes more", METHOD-CX), the TOWER re-encoding, RECIPROCITY (19) "in every hard class" and INVERSE (46) all match their errata and triage.

## Necessary fixes

1. **`WAVES.md` z120 first `+` line: triage label.** It says "HEADLINE LIULIFT and ARTIN", but LIULIFT §0 now reads "Triage: RECORD (§6, quantitative interval refinement of unrefereed Liu II; not a new method)". Align the two: either WAVES says "internal RECORDs UNWIND/FLOW, SYNTHETIC, LIULIFT (quantitative refinement); HEADLINE ARTIN", or the note's triage changes. STATUS itself is fine either way.
2. **`STATUS.md:28` (§0 bottom line), SYNTHETIC clause: missing scope caveat.** It says "shift polynomial in Q" without the caveat that the §1B row and FRONTIER carry. Add "(shift need not be ≤2p; Q may exceed p)". Otherwise a reader of §0 alone can take it for a near-ES window.
3. **`STATUS.md:26` Assessment sentence: overbroad wording.** "Neither individual access … nor many paths with the same small odd winding forces a single turn" reads as a general no-go. The sources show non-implication by counterexamples in masked/restricted subgraphs (FLOW §§9–11,17–18, SPLICE §§1,14, UNWIND §7), and WAVES itself says "Not arbitrary paths". Add "as properties alone (scoped counterexamples in restricted graphs); not a barrier to arbitrary paths".

## Optional (cosmetic)

- `STATUS.md:3` dates z120 to 2026-12-28. The wave ran Dec 27 and the reviews Dec 28; "z120 (Dec 27; reviewed Dec 28)" would be clearer.
- The FRONTIER CUTS line could cite the CUTS §0 erratum explicitly for the p≡1 (24) range, since the theorem header in §12 still says 𝔐.

**Skipped:** the review reports themselves (as instructed), proof content beyond the spot checks above, and the process and incident text in OPERATIONS. All cited `data/z120/xreview/REVIEW_*_OPUS.md` files exist.
