# z100 export consistency audit (Opus)

**Target:** the immutable `z100-export.diff` (main checkout `.pi/side-agents/campaign-z86/`, 71 lines; it touches the FRONTIER,
OPERATIONS, STATUS and WAVES headers and lines) against base `6394a5593fcff7abbebca65ae763d0c107fbafd7`. The base includes the
reviewed z99 export. **Sources:** `notes/z100/MULTIPLE.md` and `notes/z100/UNFOLD.md` at 6394a5593, plus the four reports
`REVIEW_MULTIPLE_OPUS.md` (with its R1a fix), `REVIEW_MULTIPLE_R1A2_OPUS.md` (with the 358665195 addendum),
`REVIEW_UNFOLD_ASTRA.md` (with the citation erratum and R1b check) and `REVIEW_UNFOLD_R2_ASTRA.md` (with the a91ca6b6f
addendum). This is a scoped consistency check only, not a new math review.

## Verdict: CONSISTENT. No required fixes.

Every changed master-file claim matches its source note in label, scope and numbers. The required fixes from all four reports
have been applied in the notes. Nothing reaches STATUS §1–§4, and both notes give "STATUS delta: none". No CLAIMED-level content.

## Line-by-line checks

| diff item | source | check |
|---|---|---|
| FRONTIER header "through z100"; STATUS "Last wave included: z100", "z86–100" | WAVES z100 | ✓ The dates agree (2026-12-13 UTC). STATUS is 237 lines (cap 250). |
| FRONTIER §6 (the new line is in §6, lines 1377–1553): CERTIFIED nulls at 2521/3361 for all odd prime powers m, "does not exclude other multipliers or descent rules" | MULTIPLE §0, §§1–3 | ✓ "Neither scaled throughout by m" means the same as the note's "neither divisible throughout by m". The midpoint after scaling by m is the definition of T in (1). The CERTIFIED label is warranted by the R1a2 addendum (two engines, a reviewed reduction, a definitional brute force at small m) after the orientation fix at 358665195. |
| WAVES `+` MULTIPLE §§5–8: finitely many matches per p on fixed odd support; ≫_p H²/log⁴H unmatchable rows at fixed hard primes, and as many matched rows given ES(p); a reverse construction | MULTIPLE §§5–7, R1a2 verdict table | ✓ §5 is bounded per (T, split) in terms of \|S\|, which gives finiteness per p. §7's negative needs p≡1 (3), p≡1 (4) and p∉{5,7,13}. Hard primes are ≡1 (24) mod-840 classes, so "fixed hard primes" is correct (R1a2 l.20, 77). The positive count is stated as conditional on ES(p) and as reverse coding. The dependency list (ESS, sieve, Mertens, GTZ) matches the note §0. §8 is elementary and is not mentioned, which is harmless. |
| WAVES `−` MULTIPLE: nulls; double-ordering bug; missed match at 241 recovered | MULTIPLE §3 correction paragraph, R1a §2 | ✓ |
| WAVES `−` UNFOLD: generic-line II1/I4 exclusions do not carry to all seven ET families (level-one exceptions at 11, 13, 17); x(2) is prior | UNFOLD §§2–3a, Astra R1 §1 | ✓ x(2), x(6) at 11, x(2) at 13 and x(3) at 17 are II2 hits but lie in K_s. The priority (`NONCONG_LIFTS.md` §5) is stated. See optional O1 on the label. |
| WAVES UNFOLD EVIDENCE: 147/445 cross-positive windows (p≤600) lack a same-k hit; Pell size test rejects 1053/1125 through 20000, not almost-all | UNFOLD §7, Astra R2 §§2–3 | ✓ The almost-all, height, set-size and z94 claims are withdrawn in the note, and WAVES does not restate them. Astra independently re-counted (72 pass). |
| WAVES `→`, `R` | — | ✓ Both match the reviews on file: two Opus reports for MULTIPLE (author lane Astra) and two Astra reports for UNFOLD (author Opus), so cross-lab. "Export consistency pending" is left for the director. |
| OPERATIONS "Owed (z100): none owed for promoted math" | — | ✓ The only promoted item (FRONTIER §6 line) has cross-lab review plus the fix addendum. The rest of the paragraph is unchanged z99 text. |
| WAVES cap | — | ✓ The entry is 5 lines (cap 12). |

**Post-review note edits.** I checked these here, by diff only.
* `45f6faaef` (MULTIPLE) applies exactly the non-blocking R1a2 items 1–5: odd S, the fibre step, the hard-prime properties used,
  the converse coprimality, and the §0 EVIDENCE→CERTIFIED line. It also updates the Review line.
* `6394a5593` (UNFOLD) applies all three items of the Astra a91ca6b6f addendum: "no cross-merge identity was found", the
  local-pair scope of the CRT signs, and "not claimed sharp".
* Neither commit adds math.

## Bounded replays (≤9 s each, `ulimit -v 2000000`)

* `scripts/z100_multiple.py 13 17 241 2521 3361`: 13 mixed 2; 17 mixed 3; 241 mixed 2 and common 4; **2521 and 3361 zero in both
  branches**. The 9 and 15 triples match the note.
* `scripts/z100_unfold_pellsize.py 20000`: 1125 primes, 72 pass, so 1053 fail. ✓
* `scripts/z100_unfold_cross.py 600`: 445 and 147, first (37, 11). ✓

## Optional (non-blocking)

* **O1.** The WAVES UNFOLD `−` line says "PROVED (§§2–3a, elementary)". The note labels §3a **CERTIFIED** (explicit hand-checked
  II2 hits). The labels could be aligned, for example "PROVED/CERTIFIED (§§2–3a, elementary, explicit II2 hits)". Not misleading:
  explicit witnesses prove the non-carry.
* **O2.** The R line's "(later interrupted work excluded)" is opaque. It could also say that the post-review scope edits in
  45f6faaef and 6394a5593 apply the reviewers' items, as checked here.
* **O3.** FRONTIER §6 records only the §§1–3 nulls. Optionally add half a sentence on §§5–8 to the same line, for example "fixed
  odd support gives finitely many matches; moving primes give as many unmatchable as matched rows". This is METHOD-CX of the same
  root cause, so it should not be a separate line. Keeping it separate from the z93 DIRECT chord line (FRONTIER l.1546) is fine:
  the note distinguishes them (§1).

## Not checked

* No full math re-review of MULTIPLE or UNFOLD.
* No replay of `z100_unfold_cover/onepoint/ratio/pq`.
* No priority search.
* No check of the unchanged z99 text that is carried along in the OPERATIONS paragraph.
