# REVIEW_EXPORT_OPUSB — independent hostile Opus audit of the z133 master export

Target: `8ee2b4c5e` (diff `64dabdfcc..8ee2b4c5e` of `STATUS.md`, `WAVES.md`, `FRONTIER.md`, `OPERATIONS.md`), checked against the §0 blocks and selected sections of `notes/z133/*` at that pin. I only read the files and ran `git show`; I did no computation. Reviewer: Claude Opus 5.5 (cross-lab to the Astra export).

## Verdict: ACCEPT-WITH-FIXES (minor; nothing serious)

No changed passage claims ES, ES for large primes or an exceptional-set improvement. "ES open" is kept in STATUS, OPERATIONS and WAVES. The two new records are scoped and labelled as in their sources:

* **STATUS §1A, m/p density.** `UNIFORM.md` §§0,5–6 say the following, and the row matches:
  * ρ≪L³/m for 4≤m≤L⁵ and ρ≪m^−.35 beyond.
  * Thm U carries its inputs: internal 3/4, BV, BT, PNT, Shiu; ineffective.
  * The ε/1−ε dichotomy holds at constant multiples of m^{1/3}.
  * It is independent of GLN, and the (SEL_m) route is separate and CONDITIONAL.
  * There are four scoped Opus reviews.
* **STATUS §1D, joint record.** It matches `BYPASS.md` §0 (§§6–8):
  * κ<1/4 and λ<1/3 hold jointly without (G).
  * Prescribed endpoints additionally use (G) and Page–Landau.
  * Neither exponent is improved separately.

The FRONTIER §7 descent bullets match the sources' quantities and conditionality. I checked:
* STABLE: Θ(log w) drops, factor exp(L^.93), final debt above p^{.99a}, §§10–13 G∈{x,x/Q}.
* HOP §7: p^.0377, y^.525.
* BACKBANK: .5005, §17A/B.
* BEND: exp(10^−25(w/log w)²) at p^.04.
* PINCH: 115/43 thresholds and the λ range.
* GRAFT: L^N moves, ℓ^100 = w^100.
* SEED, COLLISION (L^−1.183, L^−.49146), REFRESH, FALL/DASH (ℓ^5, ℓ^{13/4}), ONETAG, COST, TENSOR/DIRECT, RESTART and CUSP §8.

WAVES quantities also match: 12 lines, 59 notes and 219 reports at the pin. STATUS is exactly 250 lines and within its caps. The FRONTIER §6 entries keep "selected/constructed primes", "in the specified charts" and "Dickson where stated". The THAW/TWODIC/TRANSFER block correctly says it does not use GLN.

## Required fixes (by location)

1. **FRONTIER §6, the (z59) Single-eigensystem line, z133 clause** ("§§3–4 exclude small-multiplicity one-sided charges on **all** its squarefree inputs …, not just on primes"). This inverts the scope. `SIGNATURE.md` §0 and §3 "Limit" exclude only charges required to hold on squarefree inputs n≡1 mod M (in §4, fixed rational ternary menus). They explicitly do **not** exclude a prime-only decoder. Replace with: "§§3–4 exclude small-multiplicity one-sided charging required on squarefree inputs `n≡1 mod M` (§4's fixed rational ternary menus); a prime-only decoder is not excluded."
2. **FRONTIER §6, the (z132) Activated shifts line, z133 SKEW clause.** It says "Type II with `Q|x` at a direct level … needs `3m≥44Q+169`". The source result is about a Type II **payment**, and cheap Type II lifts with Q|x do exist (SKEW §§1–3). Insert "payment": "a Type II payment with `Q|x` …". In the same sentence, "absent from all Type II slots and all slots through `p^(7/6−ε)`" should read "absent from every slot of a Type II payment and from all payment denominators `≤p^(7/6−ε)` of either type" (SKEW §0, §§8–9).

## Minor (recommended)

3. **FRONTIER §7 "Two distinct relaxations", BACKBANK sentence.** "From `Y=L^17719`" does not appear in the source. BACKBANK §14 has `Y=W^1.885`, `W=M^.94` and `L^17000<Y<L^18000`, so Y≈M^1.7719 with M∈[L^10000,L^{10000/.995}). Write "from `Y∈(L^17000,L^18000)`".
4. **FRONTIER §3, SIGNED/Mixed-ψ z133 clause.** "`8·840·N|M`" should be "`840N|M`", as in SIGNATURE §5 and its proposed text. The current condition is a special case, so it is not false, only inconsistent with the source.
5. **FRONTIER §7 "Other sufficient tests for three", SYNCH.** "CONDITIONAL on §0 incl. adapted BEND" sits beside BEND's own "PROVED rel. … adaptations". Prefer "PROVED rel. §0 incl. BEND's adaptations, given (1)"; the real conditionality is the existence of (1).
6. **FRONTIER §6 z108 line, LEVEL clause.** Add the source scope "at `a=.5−δ`, almost all selected levels" to "blocks small debt". Also, "allow neither exact payment class" would be clearer as "do not force either exact payment class".
7. *(optional)* **STATUS §1A.** UNIFORM §0 notes that fixes after its four reviews were not separately re-audited. "four scoped Opus reviews" is acceptable as it stands; you may add "post-review fixes not re-audited".

## Not checked

* No reproof of any input (HN (EFF)/TTL3, Thm U, Hughes adaptations, GLN, BYPASS §3 sketch).
* No check of the paper TeX or the external Sutherland/GLN snapshot.
* No check of the OPERATIONS usage figures.
* No reading of the review reports' contents beyond the counts and §0 Review lines.
* CONTRARY, PERIOD, HECKE, EXIT, LIFT, CROSS and the other §6/§7 items were checked only against their §0 statements.
* Sections outside the diff were not reviewed.
* No provider errors occurred.
