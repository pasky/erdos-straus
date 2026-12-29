# REVIEW_EXPORT_OPUSB — hostile cross-lab audit of the z129 master export

Reviewer: Claude Opus 5.5 (independent; other lab than the Astra author/director). Pin: `ae98c6f8e` (diff `99168bf2a..ae98c6f8e` on `STATUS.md WAVES.md FRONTIER.md OPERATIONS.md`), notes `notes/z129/*.md` at that pin. Method: `git show` and reading only; no computation, no replays. The placeholder "Export review pending" (WAVES R) is ignored, as instructed.

## Verdict: ACCEPT-WITH-FIXES

There is no serious problem. Nothing is labelled stronger than its note. ES is stated as open everywhere. No CLAIMED or PROVED-ES wording appears. The PROVED labels carry their GRH/BV/ET dependence and "ineffective". The almost-all scope ("in prime probability", "absolute exceptions", "not fixed-p") is kept in STATUS §1D, FRONTIER §3 and WAVES. The fixes are wording and coverage fixes.

**Report count.** There are 48 files in `data/z129/xreview/` at the pin, matching WAVES R "48". Per note: CHARGE 5, SIGN 4, BIT 3, FLAT 3, BRIDGE 5, WILD 4, PIVOTS 4, RELAY 11, FILL 4, PACK 5. Each note's §0 review list matches its files. There are 10 notes, matching OPERATIONS: 5 initial lanes plus director SIGN, then BIT and BRIDGE, then director FILL and PACK. That is 7 lanes plus the director, as in the WAVES heading.

**Gate.** RELAY (11 reviews) and PACK (5) are promoted as RECORD with cross-lab review. FILL (4) is merged under RELAY, as its §0 proposes. CHARGE, SIGN, BIT, FLAT, PIVOTS, WILD and BRIDGE are kept out of STATUS, consistent with their NULL / BARRIER-SCOPED / METHOD-CX triage. STATUS is at 250 lines, exactly the cap. The WAVES entry has 9 content lines, within its cap.

## Checked items (supported unless listed under fixes)
* **STATUS §1D RELAY.** The `(log p)^{3/2+o(1)}` modulus and the `(log p)^{3+o(1)}` valuation height match RELAY §§0, 4, 7. So do the local-liftability definition (nonzero ℓ-adic lifts, zero residues allowed), the maximum rule (at least twice, exactly twice at 2), the `ℓ^{max(1,e)}` height, the interval exception rate, the Type II and both-types scope, and the sharpness inputs (ET, PNT, SCARCITY §2 for §4).
* **STATUS §1D FILL.** The multiplicity `U³/(M²V³W^C)`, the range `M≤U^{3/2}/V^{2+ε}`, the height `U³/V^{4+ε}`, the `O(H/U^A)` rate, the disjoint family and the upper sides `U^{3/2}V, U³V⁵` match FILL §§0–1.
* **STATUS §1D PACK.** The squarefree slots, the support disjointness outside 2 and p, the `>(log p)^K` restriction, the blocking exponent `(log p)^{3+o(1)}` for all solutions, and "weaker than z79" match PACK §0.
* **FRONTIER §7 CHARGE / SIGN / BIT.**
  * "CHARGE §§3–4 removes the SWAP ceiling" matches CHARGE §3 ("No ceiling at all") and §4. So do "selected levels, not over levels", "noncompact" and "§5 partial credit".
  * The SIGN/BIT sufficiency and Type-II necessity of `χ(4bs−1)=−1` match SIGN §1 (1⇔2⇔3) and BIT §1. So do the `≫1/log₂p` density relative to Ω (not all b), the open two-shift test of BIT §3, "single-shift alone insufficient", and "no inheritance (B∤h)".
* **FLAT.** FRONTIER §§6–7 and WAVES match FLAT §0 and §4: the nonidentity square mod 37, the five-step/K4/opposite-divisor exclusions, and the corner theorem's hypotheses `36p+1=DE`, primes 7 mod 12, ratio <8/5. The deletion of the z127 "different refit on a prime corner" Assessment is justified by FLAT §4. The "varying opening divisor" matches FLAT §4 Gap.
* **WILD.** The `ℓ^{1/3−ε}` exponent, T≥3ℓ, the prefix scope "not globally" and the Z66 Thm T root match WILD §§1, 3. So do the §4 price-55 levels with 19 paying, and 3049 / 278=2·139 CERTIFIED by two engines.
* **PIVOTS.** WAVES `+` matches §0: designed lifts, not minima, rel. GRH. The FRONTIER §6 refit `U | C+4gv²` at `gv≤U^.62` matches §5, with GRH needed for the supply only.
* **RELAY §§1–3 and SIGN §5 (WAVES only).** The scope, p≡1 (4), the exception types and "no GRH for supply" match their §0.
* **OPERATIONS.** The pause, the no-push status, the quota readings and the RELAY request block are consistent. "Director replayed z129_flat.py" matches the script at the pin.

## Required fixes (by location)
1. **FRONTIER §7, first z129 bullet.** It begins `* * **Force a second whole-debt move`, a double bullet. Make it a single `* `.
2. **BRIDGE §6 is missing, and WAVES `→` points at a route BRIDGE §6 has screened.**
   * *FRONTIER §6, BRIDGE sentence on the z120 line.* Add: "§6: a common-divisor (gcd) transfer exists iff k has a divisor in `Lev_p(G,d)`, i.e. it exhibits a point of p's own family (B2 at p). For `0<α<1−2η` the tables can be pruned, keeping supply with every such divisor obeying §6 (4). METHOD-CX."
   * *WAVES `→`.* "bypass … with a nontrivial use of the donor gcd" should note that BRIDGE §6 identifies the gcd transfer as the target's tied test. Only a favourable donor chosen with extra information remains open. Otherwise the open-direction line recommends an unscreened B2 re-encoding (FRONTIER §4).
3. **FRONTIER §6, BIT §4 sentence.**
   * "for very large s; not in the small-s regime of §7" is inaccurate. BIT §4 also gives a square-coefficient obstruction already at `s=O(A)` (b fixed, outside Ω). The all-coefficient obstruction needs `s>4ℓ²b³`.
   * "§7" is ambiguous. Say "BIT §§1–3 / the FRONTIER §7 target".
   * Mirror this in WAVES `−` "large multipliers can defeat the favorable bit": add "(square coefficients already at s=O(A))".

## Minor (optional)
* **STATUS §0 Campaign state.**
  * "New almost-all ES result" can be read as a new almost-all ES theorem, which is classical. Use "almost-all result on the local structure of ES triples".
  * The PACK sentence should repeat "at almost all p".
* **STATUS §1D RELAY/PACK rows.** AGENTS §3 lists "priority checked" for RECORD. The notes say external priority is unchecked. Prefer "external priority unchecked" to "no external priority claim". This is consistent with earlier waves, but make it explicit.
* **FRONTIER §6 PIVOTS.** WAVES cites §§4–5, but FRONTIER states only §5. Add §4's fixed-R terminal-face obstruction: almost all eligible R, uniformly in B, unconditional exceptional bound. PIVOTS triage asks for this merge with SCARCITY §4 / TWINS.
* **WAVES `+` PIVOTS.** Add "payments not cumulative" (PIVOTS §0).
* **WAVES R.** The director also ran FILL's 810-lift count and PACK's 42,614 / 3,251 identity checks. Say "replayed z129_flat.py and small local checks", as OPERATIONS does.
* **FRONTIER §6 BRIDGE.** `p≤H^B` uses B, but the note's exponent is b, and B already denotes a donor quantity. Rename it.

## Scope and nonchecks
* I did not rederive any proof or check external inputs (BV, ET, GRH, sieves). I ran no replays.
* I did not verify which lab authored the director notes (SIGN, FILL, PACK). OPERATIONS and the prior pattern say Astra; if not, their Opus reviews are not cross-lab.
* Only spot reads: CHARGE §5, RELAY §§1–3, SIGN §5, PIVOTS §§2–3. The rest of STATUS/FRONTIER outside the diff was not checked. I did not check the substance of the reflowed STATUS rows ("Witness sizes", §3 intro): diff inspection shows rewording only.
* No priority, literature or web check.
