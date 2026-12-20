# z112 master-file export — z113 cross-lab consistency/scope audit (Claude Opus 5.5, XREVB)

**Overall: ACCEPT-WITH-FIXES (wording only).** Every changed passage of `STATUS.md`, `WAVES.md`, `FRONTIER.md` and
`OPERATIONS.md` agrees with its source note in label, hypotheses and scope. No overclaim, no conditional result
presented as unconditional, no supply asserted where only a transfer/sufficient test is proved. No outright error, so
no `ISSUE-XREVB`. Two small label/wording fixes and the routine post-review updates are listed below. Prior same-model
audit `EXPORT.md` read only after this verdict was formed; I agree with it.

* Diff reviewed: `git diff 7e7ac7940fccbc9326b6551a3c7fa43d60b9ed31 8d6d77ed1ccdd18a012cda43347bdfb4eca50356 --
  STATUS.md WAVES.md FRONTIER.md OPERATIONS.md` (30 insertions, 10 deletions).
* Notes compared at the same SHA: DRIFT and GAIN2 (full reviews `REVIEW_DRIFT_OPUS.md`, `REVIEW_GAIN2_OPUS.md`);
  HINGE2 §0/§§4–11 and RAW §0/§§10,13–14 for quote consistency only (their mathematics is XREVA's assignment).
* Caps: STATUS 243 lines; WAVES z112 entry 10 nonblank lines (cap 12); FRONTIER edits are in place in existing §6
  bullets (POWER, GEOM), with the GEOM §11 attribution correctly re-inserted after the new DRIFT sentence.

## Passage-by-passage

| Passage | Source | Verdict |
|---|---|---|
| STATUS header "Last wave z112"; reviewer sentence "(Astra for Claude work, Opus for Astra work; some past reviews used Fable, z112 used Astra only)" | OPERATIONS, WAVES R | ACCEPT |
| STATUS §0 Campaign state: "Paused after z112"; Assessment "even full marks on two different pairs of labels do not yet give the required common pair at a prescribed prime (… cross-lab review owed)" | HINGE2 B/B′/C scope, DRIFT §12.3 | ACCEPT (labelled Assessment; correct). Now stale: see fix 3. |
| WAVES `+` HINGE2 §§4–5,9 (one prime multiplier, B′ supports/valuations/shape, E one reciprocal prime power, m after k) | HINGE2 §0 B, B′, E | ACCEPT |
| WAVES `+` HINGE2 §§1–3,7,9–11 (unit-orbit test at shallow even delay; E integral projection; G; §6 CONDITIONAL on Dickson) | HINGE2 §0 A, D/E, G, C | ACCEPT |
| WAVES `+` RAW §§1–7 connectivity (rel. ray-class, spin, spectral-gap inputs — classical, not family 385); §§8–12,14 elementary; `H>p/4` payment | RAW §0 | ACCEPT. Extra: brute-force check of the §14 theorem, all `p≡1 (4)` primes `<400`, `x<3p`, all coprime `u,v` with `uv∣x²`, `k∣u+v`, `H>p/4`: 498 launches, all give the stated solution `(H,pJFa,pJFc)` (`scripts/z113_xrevb_raw14.py`). |
| WAVES `+` DRIFT §§2,7–8 | DRIFT §0, §§2,7,8 | ACCEPT-WITH-FIX 1 |
| WAVES `+` CONDITIONAL family-385 (DRIFT §§9–12): `((5−√10)/9−o(1))log n` simple mass; rate 0.48 under §11's phase, sector, height; Beal identical pairs under §12.1's joint conditions | DRIFT §§9–12 | ACCEPT (manuscripts flagged unverified in R line and notes) |
| WAVES `+` CONDITIONAL on (V) (DRIFT §§4–6,13–14): two-place contact without ceiling; real contact ⇒ positive slope rational and <1/2 | DRIFT §13 Thm, §14 (25) | ACCEPT (the slope `log k/(M log p)` is the note's `log k/H`) |
| WAVES `+` GAIN2 §§4–6,13–15 (two-band CONDITIONAL; grid tests PROVED elementary; CERTIFIED §14 example) | GAIN2 §0, §§4–6,14 | ACCEPT |
| WAVES `−` GAIN2 §14 subpower restriction (not §15); Assessment on §§7–12,16; RAW "growth along an orbit need not improve the minimum (§§10,13–14)" | GAIN2 §14, §16; RAW §§10,13–14 | ACCEPT-WITH-FIX 2 |
| WAVES `→`, `R` | HINGE2 §9 (`8/241` one-defect control), review files | ACCEPT |
| FRONTIER POWER bullet: GAIN2 §§4–6 CONDITIONAL, fixed-margin needs `log(px)≫log²(4x−p)`; §§14–15 PROVED rel. divisor bound, Dirichlet, Linnik | GAIN2 §4.2, §14 pressure, §15 | ACCEPT |
| FRONTIER GEOM bullet: DRIFT §§9–11 "GEOM A at rate 0.48 also suffices without Vojta, abc or fullness of the lag terms. No supply at that rate." | DRIFT §11 (GEOM A's L, phase `lcm(1,…,hL)∣j−1`, sector, height are exactly DRIFT §11's hypotheses) | ACCEPT |
| FRONTIER MIRROR/HINGE2 bullet: HINGE2 §§4–6 (different labels; §6 incl. 241 CONDITIONAL on Dickson — HINGE2 Thm C includes 241 explicitly); DRIFT §12 CONDITIONAL; "Neither construction supplies those conditions together"; HINGE2 §§7–11; DRIFT §§13–14 CONDITIONAL on (V); "No such supply. Cross-lab review owed for z112." | HINGE2 §0, §6 Thm C; DRIFT §§12.3,13 | ACCEPT. The replaced old sentence "Neither sufficient supply is known for arbitrary p" is now covered by "No such supply"; acceptable. |
| OPERATIONS: review-assignment clarification; continuity rule; z112 review status; pause after z112; incident narrative | process | ACCEPT (consistent with WAVES R and STATUS §0; no mathematical content) |

## Required fixes (wording; apply at the next export)

1. **WAVES z112, DRIFT line.** "`notes/z112/DRIFT.md` §§2,7–8: PROVED (rel. §0 inputs) …" attaches PROVED to §8, whose
   infinite sharpness family is CONDITIONAL on Dickson (+Dirichlet); only §8's finite control is CERTIFIED. Suggested:
   "§§2,7: PROVED (rel. §0 inputs) odd-prime delay shortening under (3) and a coupled lower-charge test on
   `p+t,pt+1`. §8: CERTIFIED local equality at `p=31398620306089,t=49` (not a global minimum); its strip-sharpness family
   is CONDITIONAL on Dickson."
2. **WAVES z112, `−` line, last sentence.** "Connectivity gives no existence argument, and growth along an orbit need not
   improve the minimum (`RAW.md` §§10,13–14)" has no label while RAW §§13–14 mix elementary orbit examples with
   EMW-CONDITIONAL simple-prime bounds. Suggested: "(Assessment; elementary orbit examples at 1129 and 97, RAW
   §§10,13–14)".
3. **Post-review status (routine).** After this review (and XREVA's for HINGE2/RAW), update "cross-lab review owed" in
   STATUS §0 Campaign state, WAVES z112 `R`, the FRONTIER sentence "Cross-lab review owed for z112." and OPERATIONS
   "z112 review status": DRIFT, GAIN2 and the export now have an independent Opus review (this directory, `*_OPUS.md`).
   STATUS "Paused after z112" is superseded by the user's z113 resumption; fix at the z113 export. The family-385
   manuscript inputs remain unverified; that caveat must stay.

## Optional

* The FRONTIER GEOM and MIRROR bullets are very long single "lines"; if the §6 cap is enforced, the z112 sentences
  are the natural place to compress (e.g. merge the two DRIFT clauses).

Replay of the RAW check: `uv run --offline --no-project python -B scripts/z113_xrevb_raw14.py` (seconds).
