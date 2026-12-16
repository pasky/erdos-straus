# z112 master export — independent internal consistency audit

**ACCEPT** (2026-12-16 UTC). No actionable discrepancy in the reviewed export. Separate Astra instance, same model; cross-lab review of all four notes and this export remains owed. This is a scope and provenance check, not another proof audit, computational replay, verification of external manuscripts or priority search.

* Base: `7e7ac7940fccbc9326b6551a3c7fa43d60b9ed31`.
* Math assembly: `8f22384596b204a708af4fff95eaf675762fdf52` (`campaign/z112`).
* Reviewed `export.diff` SHA256: `66a84f6be56c9febcc195ec6c9d7a967cceb7f6d066f75e466039282e7629cb7`. Both pins agree with `export.ready`. I regenerated the four-path `git diff --no-color --no-prefix --full-index` against base for `FRONTIER.md OPERATIONS.md STATUS.md WAVES.md`; SHA256 and byte comparison both match. Both deltas pass `git diff --check`.

## Coverage

I compared the changed master passages to the notes in `notes/z112/` and the corresponding `data/z112/xreview/REVIEW_*.md` reports. Each final report accepts the listed author pin as scoped, including any earlier revisions. I checked ancestry, the reports' identification of the author commits, and equality of the assembled paths against the ledger pins. These account for the complete ten-file math delta: four notes, the two GAIN2/HINGE2 scripts and four reviews.

| Lane | Author | Review |
|---|---|---|
| DRIFT | `3e3e7c4b24c121636931feed500a2056d8b4d9bf` | `020c99042788ad87a8f6fb39962cdc4443f1bc38` |
| GAIN2 | `d63db5934c57ceb8d6ad7a87cce371bf03c82ba3` | `d16985247f3265a8832d7a8d442b82ee2ed58fc3` |
| HINGE2 | `de6f267094aaff12ac290560f0856056577dd70d` | `17b9dd2eddfcb7bde3c86f017f0cb94f65a05e80` |
| RAW | `82e1dd000f33f2c9f589c2142c81c35a82cee46c` | `8e4c4f58feaf2fdc0c3e522f128c71b179e8c0af` |

## Scope checks

* **HINGE2 §§1–11:** B′ gives both full marks on different primitive pairs with common prime multiplier, support and high valuations, not a prescribed power rate. C's equal sums and `ad−bc=k` are separate, at the §6 primes and conditional on Dickson. E's supply chooses m after k and leaves a reciprocal prime power; the nondegenerate deep transfer requires integral factors with E's admissibility conditions. The `8/241` control is not a successful transfer. A and G target four; G has extra sum, overlap and dyadic restrictions. No joint supply is inferred.
* **DRIFT §§2,4–14:** shortening retains (3); the charge equality is local at `t=49` and the reviewer independently checked those rows. EMW's unverified spectral and local inputs cover the §9 moving quadratic and the rate-0.48 moving net with GEOM A's sector, phase and height, not supply. Beal's separate conditional coincidence needs all §12.1 conditions at once. The §§13–14 claims instead assume rational truncated Vojta and the cited transfers: actual primitive p-unit rows (19), fixed p, common k, compact ratios, profinite phase and power contact at both places for the ceiling-free implication. Real contact alone restricts positive limit slopes to rationals below 1/2, not their elimination.
* **RAW §§1–14:** connectivity concerns auxiliary positive root labels, p-unit endpoints with unrestricted intermediates. It does not produce a paid endpoint. The elementary doubled-budget result at `p≡1 (4)` has the stated launch, gcd, divisibility and strict `H>p/4` conditions; the output is at H. No conditional simple-prime illustration is used to establish a payment or force an orbit minimum.
* **GAIN2 §§4–16:** the conditional matrix criterion permits exponents unavailable for payment but needs actual packets and a fixed-margin cost as stated. The elementary grid implications are distinct. The subpower restriction covers just §14's three tests, not §15 variance (programmed examples using Dirichlet/Linnik, not arbitrary prescribed primes). The §14 determinant has an independent CRT norm check. No pointwise conclusion is drawn from expectations or from unverified comparisons.

## Administrative checks

`STATUS.md` has 243 lines and six targets, with no change to §1 or promotion of a scoped result. Its §0 assessment and pause agree with `WAVES.md` (ten nonblank lines excluding heading, including the review caveat). `FRONTIER.md` updates existing §6 entries in place; RAW remains wave-only. Note and review references resolve with this report included. ES remains open; there is no new IE₁ claim, record or priority assertion.

The `OPERATIONS.md` interruption counts and order agree with the ledger, including the 17:10:52 UTC director block, later GAIN2 and RAW blocks after their author commits, and RDRIFT's 17:35 socket event. Delayed detection around 18:55 and the missed 18:39 deadline are explicit, consistent with the closeout brief. No independent access to private incident records was used. The draft keeps the pause and requires fresh authorization.
