# z113 export — cross-lab consistency and scope audit

**ACCEPT-WITH-FIXES.** Astra reviewing the Opus export, 2026-12-20 UTC. The substantive results survive at the scopes of the source notes. The export overstates isolation at 57241 (two switches actually pay), drops hypotheses on the two-exponent bridge, and has some stale dependencies and review metadata. No ES claim, certificate retraction or new target. Apply the fixes below to the export, not to the underlying mathematics.

**Pins.** `git diff 38be8b453d8f89026c89393bf8846451b1b739d0 a45368656d95934c91138e097069b2e3d301905b -- STATUS.md WAVES.md FRONTIER.md OPERATIONS.md Z60_SIGNED.md notes/z108/GEOM.md notes/z111/` (10 files, +39/−16), and `git show 246f3b0dd58dcbade37ed6e3ae9a532dd1701ad0` separately (included in that diff). Notes, board memo and review reports at the end pin. Offline statement/consistency check only; no new mathematics, engine or Lean rerun, external verification or priority decision.

## Verdicts

* **z112 debt — ACCEPT**, with one dependency clarification below. `data/z112/xreview/REVIEW_{HINGE2,RAW,DRIFT,GAIN2}_OPUS.md` each say ACCEPT, `EXPORT_OPUS.md` ACCEPT-WITH-FIXES. Its two wording fixes are present at `246f3b0dd`: DRIFT §§2,7 versus the Dickson family in §8 (finite local equality `31398620306089,49`, independent replay, not a global minimum); RAW assessment, not an existence argument. The §14 descent is elementary, unlike the §14 growth illustration. The interim running state, reviewer history, `WAVES` z112 R and `OPERATIONS`:51 agree. The last outstanding z112 notice in `FRONTIER`:1581 is cleared **at export**, not at the interim commit. No remaining z112 debt found. The 385 Beal/FLT challenge checks in LIT §2 do not verify the EMW, Gaps or dihedral manuscript inputs.
* **Headers, pause and gates — ACCEPT except STATUS:26 and process count.** `STATUS` 244 lines, §1 items ≤6 (changed item :122–124 uses 3), §2 six slots. `WAVES` z113/z112 use 6/10 nonblank lines excluding headings. `FRONTIER` §6 changes at :1526,1581,1584 each occupy one physical line; first two merge with the existing method, last is a grouped diagnostic. No top wave block. No promoted record, new census certification or external priority claim. `AGENTS.md` §3 and `STATUS` §3 exclude listing the two scoped no-gos in §0; both notes explicitly say STATUS delta none. `D/BOARD.md` supports resumption, assignments and chronology; the board memo records the two output caps, not auth/quota failures. No lane alert found. Director-only quota, billing and clock observations are not independently verifiable here.
* **HSUPPLY — FIX** `WAVES`:15, `FRONTIER`:1526. `notes/z113/HSUPPLY.md` §§1,3,5,8,10–13 and `data/z113/xreview/REVIEW_HSUPPLY.md` agree: uniqueness at the same period for every prime in scope **if paid**, field isolation only outside the exceptional set; Baker–Wüstholz is for shared-slot heights. The weighted supply is not unweighted payment. The general orbit test has preliminary checks and (11), not (10) alone. RAW launches themselves have `t=1`, no Type I escape. At 66529 only the §6 graph is cut (rays escape); at 57241 §13 gives an explicit two-switch path via `(1,5504,13,367,5,3)`; at 101641 isolation is among 140 restricted orbits. Independent reviewer checks cover the §6 component/item 1, §12 finite input, §13 centres and two-switch payment, not a second engine for §6 items 2–3. Report verdict ACCEPT-WITH-MINOR-FIXES; `397248bca..b42229280` closes the last triage fix.
* **COMMON — FIX** `WAVES`:16, `FRONTIER`:1581. `notes/z113/COMMON.md` Thms 13–15 and Lemma 16, `REVIEW_COMMON.md` pins 10–13,19: one-sign bound counts `(A,B,k)`, not delays; `exp(O_p(√log Z))` is an upper bound even on triples. One alphabet for selected supplies, not every choice; new multiplier allowed, delay even. Both `h=4,8`. C extension only in its domain under Dickson; Thm 11 alone uses rational truncated Vojta. §6 Prop. 6 requires prime k and two nontrivial residual pairs for the explicit bound. The deep numerical exclusions were independently exhausted; no shallow, degenerate or composite exclusion. Final review ACCEPT.
* **LIT — ACCEPT with scope/pointer fixes.** `notes/z113/LIT.md` §§1–7, `REVIEW_LIT.md` §§1–2,4–5,7 and `ababf60f3..64ba07ca4` (requested final corrections applied). 386: six challenges × eight checks, not 48 independent kernels. Weak BSD and elliptic RH concern E/ℚ, not full leading terms or higher symmetric powers. ShaAV covers number fields. No B2 transfer **found**. `STATUS`:124 correctly preserves certified 127 through `5·10¹²` and separates external 131/155 below `10¹³/10¹⁵`. `FRONTIER`:50 has the right Zenodo concept and ET type; its abbreviated upper endpoint is a truncation. No full census certification. `STATUS`:192 and `FRONTIER`:903 retain rank zero for FREY, transversality for CHAB, not JETS, and higher-rank log independence; no FLT upgrade. `FRONTIER`:1581 correctly upgrades only GEOM's diverging-delay supply and MIRROR's complete-splitting tail relative to 384, not fixed-delay Vojta or full marks.
* **Old notes — format ACCEPT.** All six edits are only `> **Erratum (z113):**` plus spacing. `notes/z108/GEOM.md`, `notes/z111/{FREY,CHAB,JETS,LANDING}.md` match LIT §3 rows 7,1/1′,2,3,5 respectively; in LANDING §1 the general fixed A also benefits, but finite ordinary points where needed and §2's Selmer-size test remain. `Z60_SIGNED.md` needs the word **nonzero** (row 6), not a claim to have evaluated the six values; no upgrade of line identification. `notes/z111/MIRROR.md` has **no** erratum despite `WAVES`:17.
* **TRYHARD — ACCEPT.** `notes/z113/TRYHARD.md` §§0,3,6; `REVIEW_TRYHARD.md` final pin 12 ACCEPT. Eleven failed attempts, not impossibility results. The cited DEDEKIND/FRIEZE pair most directly credits the word criterion; the note also credits DISPROOF_AVENUES, DIFF_DEEP and Z60_LOPEZT for normal forms. NULL, wave only.
* **Board — ACCEPT count and disposition; FIX diagnostics.** `data/z113/board/memo.md`: 16 proposals plus one tools assessment; none recommended as forcing mechanisms. The missing joint certificate, no new target, single-engine EVIDENCE and `WAVES`:19–20 review routing are consistent. Not every idea was refuted (gemini-3 dormant). Signs depend on curve/level, the rank observation needs positivity, the Dedekind moment is twisted. The cited sink primes, carry cutoff and 26881 collision agree.
* **Propagation — FIX.** `git grep` of the note names, Sha, Dedekind GRH/ERH, BSD and owed across `README.md STATUS.md WAVES.md FRONTIER.md paper/README.md OPERATIONS.md` found the live FREY clause at `FRONTIER`:902 and stale priority wording below. Old `WAVES` z108–111 entries are explicitly dated snapshots; leave them. No corresponding README or paper status change. No need to rewrite the general automorphic disjunction or frozen summaries.

## Required fixes

Literal old → new substrings at `a45368656`; line numbers refer to that pin. Keep each replacement on the same line unless inserting the missing erratum.

### 1. STATUS gate and verification scope

`STATUS.md:26`
```diff
-z113: selected HINGE2 supplies cannot be recycled into a common pair, and RAW's payment test has no forcing supply (`notes/z113/COMMON.md`, `HSUPPLY.md`; BARRIER-SCOPED, cross-lab reviewed); a three-lab board found no surviving mechanism (`data/z113/board/memo.md`).
+z113 found no way to force payment at a prescribed prime (`WAVES.md` z113; `data/z113/board/memo.md`).
```
`STATUS.md:30`
```diff
-weak BSD over ℚ, finiteness of Sha for every abelian variety over a number field and the elliptic-curve RH
+weak BSD and RH for elliptic curves over ℚ and finiteness of Sha for every abelian variety over a number field
-and give no B2 transfer
+but no B2 transfer was found
```

### 2. HSUPPLY: separate the three finite results and the two orbit notions

`WAVES.md:15`
```diff
-§§1–5, rel. RAW and the divisor bound
+§§1–3, rel. RAW and the divisor bound
-at its period at each p, and in its real field outside `Oε(X^{3/4+ε})` primes
+at its period at each prime `p≡1 (4)`, and in its real field except at `O_ε(X^{3/4+ε})` such primes `p≤X`
-the p-centre test (10) decides pivot payment and is exactly Type I/II. CERTIFIED (§§6,12–13): isolated walk components or pivot orbits at 66529, 57241 and 101641. Opus review ACCEPT.
+§10 steps 1–3, (10)–(11), decide pivot payment for `4/p` (Type I/II). CERTIFIED (§§6,12–13, Python with independent Opus checks): component of 1 misses ES slots at 66529; one slot/ray switch fails but two pay from the §12 orbit at 57241; one orbit isolated within §13’s restricted union at 101641. Opus ACCEPT-WITH-MINOR-FIXES, applied.
```
`FRONTIER.md:1526`
```diff
-For doubled launches of z112 RAW §14 under the same share-pivot moves: the §10 p-centre criterion decides full pivot payment and is exactly a RAW §14 launch with `H>p/4` or its Type I mate, i.e. B2 (PROVED, elementary). A paying orbit is alone at its period at each p and in its real field outside `Oε(X^{3/4+ε})` primes
+For prime `p≡1 (4)` the §10 criterion (steps 1–3) decides pivot payment of any positive rational triple for `4/p`: RAW §14 with `H>p/4` or its Type I mate (PROVED, elementary); an unweighted RAW launch has only the Type II exit. A paying doubled-launch reflection orbit is alone at its period at each such p and in its real field except at `O_ε(X^{3/4+ε})` such primes `p≤X`
-CERTIFIED isolated pivot orbits or components at 66529, 57241 and 101641; two unconstrained slot resplits reach any target trivially.
+CERTIFIED (§§6,12–13, Python with independent Opus checks): at 66529 the component of 1 misses ES slots; at 57241 one slot/ray switch cannot pay from the §12 orbit but two can; at 101641 one orbit is isolated under such switches within §13’s dyadically integral, centred `d>0` union only. PROVED (§11): two unconstrained slot resplits reach any target trivially.
```

### 3. COMMON: hypotheses matter at both occurrences

`WAVES.md:16`
```diff
-`≤C_p^{|S|+1}` common triples with sign side on S;
+at fixed prime `p≡1 (8)`, `h=4,8`, `≤C_p^{|S|+1}` common triples `(A,B,k)` with one sign side supported on S;
-orientation or delay. HINGE2's two-exponent bridge needs `k≤4p⁴+1` and fails at deep phase at 241 and 5569 (CERTIFIED).
+orientation or even delay. The nondegenerate prime-k two-exponent bridge (§6 Prop. 6) needs `k≤4p⁴+1` and fails at deep phase at 241 and 5569 (CERTIFIED, Python exhaustive search and independent Opus replay).
```
`FRONTIER.md:1581`
```diff
-The HINGE2 two-exponent bridge needs `k≤4p⁴+1` and fails at deep phase at 241 and 5569 (CERTIFIED bounded search).
+The HINGE2 two-exponent bridge of §6 Prop. 6 with prime k and both residual pairs nontrivial needs `k≤4p⁴+1` and fails at 241 and 5569 when `W≡1 mod hR₀ST₀Z` (in particular at deep phase; CERTIFIED, Python bounded search and independent Opus replay).
```

### 4. Review debt and verification dependencies

`WAVES.md:30`
```diff
-with §13 CONDITIONAL on the unverified EMW inputs
+with the simple-prime illustrations in §§13–14 CONDITIONAL on the unverified EMW inputs
```
`WAVES.md:17`
```diff
-openai/math 386 proves weak BSD over ℚ, finite Sha for abelian varieties over number fields and the elliptic RH (Sutherland: 48/48 Lean checks, unrefereed). No B2 transfer.
+openai/math 386: weak BSD and RH for elliptic curves over ℚ, finite Sha for abelian varieties over number fields (Sutherland: 48/48 Lean checks, unrefereed). No B2 transfer found.
-six Z60_SIGNED L-values PROVED rel. weak BSD; z108 GEOM §11 and z111 MIRROR §16 tails rel. the adopted 384 ERH
+six Z60_SIGNED central L-values PROVED nonzero rel. weak BSD and PARI rank bounds; z108 GEOM §11 diverging-delay supply and z111 MIRROR §16 splitting tail PROVED rel. Lean-checked 384 Dedekind ERH (unrefereed) and LIT §3 inputs
```
`Z60_SIGNED.md:3`
```diff
-are PROVED rel. Lean-checked weak BSD
+are PROVED nonzero rel. Lean-checked weak BSD
```
`notes/z111/MIRROR.md:1` (insert after heading to make the WAVES pointer true)
```diff
-## §0
+## §0
+
+> **Erratum (z113):** Result E’s §16 complete-splitting tail is now PROVED rel. Lean-checked Dedekind ERH (openai/math 384, unrefereed) and the original classical inputs. The two local supplies remain separate, not full marks (`notes/z113/LIT.md` §3 row 8).
```
`FRONTIER.md:902`
```diff
-a fixed rank-zero abelian variety with finite q-primary Sha for some ordinary prime q.
+a fixed rank-zero abelian variety over ℚ (finite Sha now rel. Lean-checked openai/math 386, unrefereed; z113 `notes/z113/LIT.md` §3 row 1).
```

### 5. Board diagnostics

`FRONTIER.md:1584`
```diff
-Sixteen speculative mechanisms all died to quick checks:
+None of 16 proposals survived as a forcing mechanism (one dormant). Diagnostics:
-root number −1 at the (★)-zeros 409, 577, 5569, at 8/131, 8/241 and at 625 for BSD/Selmer pencil routes (an integral hit on the plane pencil forces rank ≥2); Dedekind-sum first moments ≡0;
+examples of root number −1 at the (★)-zeros 409, 577, 5569, at 8/131, 8/241 and at 625 (curve-specific: at 8/131 Frey C=1 gives +1, C=2 gives −1); the board’s rank ≥2 observation for positive integral hits on its plane pencil; the tested χ_p-twisted Dedekind-sum first moment ≡0;
```
`WAVES.md:18`
```diff
-root number −1 at (★)-zeros and 8/131, 8/241
+examples of root number −1 at (★)-zeros and 8/131, 8/241, depending on curve and level
```

### 6. Current priority and process status

`OPERATIONS.md:53`
```diff
-A dynamics expert and literature comparison are needed before promoting the ordinary short-orbit consequence of `notes/z111/PARITY.md` §§9–10 outside the internal record. No literature priority check of the results relating to Smith’s 1993 Q5.3–5.6; no external priority claim.
+`notes/z113/LIT.md` §6 records limited literature comparisons for `notes/z111/PARITY.md` §§9–10 and Smith’s 1993 Q5.3–5.6. No priority claim; a dynamics expert is still needed before promoting the short-orbit consequence outside the internal record.
```
`STATUS.md:192`
```diff
-PROVED rel. inputs in the cited notes; priority unchecked
+PROVED rel. inputs in the cited notes; no priority claim, limited Smith Q5.3–5.6 search in `notes/z113/LIT.md` §6.2
```
`FRONTIER.md:906`
```diff
-Outside dynamics and priority checks owed.
+Limited literature comparison only (z113 `notes/z113/LIT.md` §6.1); outside dynamics review still owed, no priority claim.
```
`OPERATIONS.md:57` (the fourth non-review Opus seat would count the board chair twice; name roles instead; XREVA/B finished by 15:35, LIT first done 15:41 and revised through 16:18 per D controls)
```diff
-4 Opus + 2 Astra + 1 Fable lanes, live cross-lab reviewers (Opus on Astra, Astra on Fable/Opus)
+2 Astra research lanes, 1 Fable control, Opus LIT and two Opus z112 audits, plus cross-lab lane reviewers (Opus on Astra, Astra on Fable/Opus)
-Reviewer-only lanes (XREV, LIT) finished in 15–30 min; budget them shorter than research lanes.
+The two z112 audits finished in about 15–30 min; LIT took about 30 min to first submission and about an hour including revision.
```

## Optional precision

* `FRONTIER.md:50`: `reports ES and an ET Type II solution at every prime below 10¹⁹` → `reports ES for 2≤n≤10¹⁹ and an ET Type II solution at every prime <10¹⁹`; `[255255, 1.8446744065·10¹⁹)` → `[255255, 18446744065119614976)` (LIT §5, exact endpoint). The printed shorter interval is covered, not a greater range.
* `FRONTIER.md:905`: `quartic exclusions under the stated finiteness inputs` → `quartic exclusions still requiring finite E(ℚ) (Sha now rel. Lean-checked 386; z113 notes/z113/LIT.md §3 row 5)`. The current pointer already inherits LANDING’s erratum.
* `WAVES.md:18`: `its normal forms are rediscoveries (DEDEKIND_ES, FRIEZE_ES)` → `its normal forms and word criterion are rediscoveries (credits in TRYHARD §0)`.
