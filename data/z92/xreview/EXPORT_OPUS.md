# z92 export consistency audit (Opus, cross-lab)

Result: The z92 export proposal agrees with the notes and the twelve Opus lane reviews. It contains no headline and no STATUS §1/§2 change. Before applying it, make two small wording fixes and update the R line.
Label: Assessment (consistency audit; a few decisive finite replays were repeated, see §4)
Scope: Proposal `campaign-z86/z92-export.diff` (untracked, sha256 `7f8860f8…5864`) checked against HEAD `addb94643dbe` `notes/z92/{COVER,ADVERSE}.md` and `data/z92/xreview/REVIEW_*`. This is not a new full mathematical review.
Review: this file
Triage: n/a   STATUS delta: none beyond the proposal

## 1. Verdict

**ACCEPT WITH REQUIRED FIXES (wording only).** `git apply --check` is clean at addb94643. Gate compliance:

* **No headline.** STATUS changes only the wave number and the line "z87–92 changed no headline". This is correct: the COVER triage is METHOD-CX, the ADVERSE triage is NULL and neither has a STATUS delta. STATUS stays at 235 lines.
* **Triage routing matches AGENTS §3.**
  * COVER §2 (METHOD-CX) becomes one FRONTIER §6 dead-end clause, merged into an existing line.
  * Everything else goes to the WAVES entry only. The WAVES entry has 7 lines, within the cap of 12.
* **Reviews applied.**
  * Every required fix from all 12 reports is present in HEAD, including the last-round items:
    * ADVERSE R2c: §16 is CERTIFIED and the §0 Review line cites R2c.
    * ADVERSE R2b: §14 at 3361 is CERTIFIED "all branches and inputs", and §13 states two engines and 20513 primes.
    * COVER R1a: the §1 example is CERTIFIED and the BRIDGE §17 / CAP_TO_ZERO §6 / PAYMENT A priority is in the §3 Interpretation.
    * COVER R2: the Review field is complete.
  * The §0 labels match the per-section labels.
  * The R-line count "six Opus hostile reviews per Astra lane" is correct (6 + 6).
* **OPERATIONS.** "Owed (z92): none owed for promoted math" is consistent, because nothing reaches the gated STATUS §1.

## 2. Required changes

**R1. WAVES z92, first `+` line: the 977209, k=31 example is degenerate.** At this pair X=(p+31)/4=244310≡−1 (mod 31), so X itself is a direct Type I hit. COVER §6 says so explicitly: "X≡−1 in the first row already gives a direct hit, so it is only a comparison of budgets". As exported, "a joint budget forces a hit at 977209, k=31 … independent line budgets fail there" suggests the joint budget did non-trivial work.

Replace it with **1083289, k=31**, where:
* X≡14 (mod 31), not −1;
* the cross-level surplus is 5 (CERTIFIED, same two engines);
* the §5 table also shows no unit-overflowing orientation, so "independent line budgets fail there" (§5 EVIDENCE) holds too.

Suggested text: "CERTIFIED (Python + independent Opus checks): a joint cross-level budget forces a hit at 1083289, k=31, where no single line overflows (§5, EVIDENCE, one engine)". Alternatively, keep 977209 and add "(a level where X≡−1 already hits directly; a budget comparison only)".

**R2. FRONTIER §6 z92 clause: state the actual limit of the strip (COVER §3).** The clause says "arbitrarily long strips … no upper height bound on p". It omits that COVER §3 (PROVED rel. Mertens) makes the simultaneous near-full projection impossible on a positive proportion of rows once log K≥(√log 3+ε)√log p. In the construction itself, log p≥(2/log 3−o(1))log²T. So the strip is only of length exp(O(√log p)) relative to its own p. It is not a power-length or p-scale coverage counterexample.

Append to the clause: "Necessarily log T≪√log p: by §3 (PROVED rel. Mertens) near-full projection fails on a positive proportion of rows beyond that range." This is the "actual limit" point. Without it, a reader of FRONTIER alone could read the dead end as covering power-sized strips. A matching half-clause in the WAVES `−` line is optional.

**R3. WAVES z92 `R` line: replace "Export consistency pending."** Use: "Export consistency audit `data/z92/xreview/EXPORT_OPUS.md` (ACCEPT with wording fixes, applied)", or say which fixes were not applied.

## 3. Checked consistent, no change required

* **FRONTIER clause, strip projection vs note §2.**
  * Quantifiers:
    * fixed least nonresidue q (Thm T threshold not computed);
    * a fixed cutoff K depending on the profile;
    * every k with K≤k≤T, k≡3 (4).
  * Both the X and the Y box generate all units and project onto all units mod every h|k with h≤k^{1−δ(k)}, δ=3η→0⁺. The case h=k is excluded, as R1a asked.
  * The clause understates the misses: the note also excludes the pX box, f hits of both types and words with a letter ≤T. Understating is harmless.
  * The note's caveats "per-row probability, existence row by row" and "boxes ≥k^{1−δ}" are correctly not over-quoted.
  * The inputs (Dickson, Dirichlet, `Z66_UCOVER` Thm T, ET 1.9) match the §0 label.
* **WAVES `−` COVER line.**
  * "outside the strip even U₇ can hold" is the §2 Realization: r≡−1 (8u), u=T+1.
  * The §8 statement is CERTIFIED by two exact resultant engines. "No rational lift from the greedy indefinite frame at 2521" correctly restricts to rational directions and this one frame.
* **WAVES §§9–11 sign/depth line.**
  * Theorem §11 (p≡1 (8)): ε=+1 exactly at one-odd depth 1; ε=−1 at one-odd depth ≥2 and on all-even triples; triples with all three entries divisible by p are marked +1 by convention.
  * Then R₄ = W⁻ − 3ΣL₂(u), i.e. the one-odd contribution at depth ≥2 is subtracted. WAVES states this correctly.
  * "The count alone gives no strict inequality" matches the Assessment: W⁻ contains the sought solutions.
  * The (658,14946,131876031) exit is labelled EVIDENCE, as in the note. It comes from two one-odd triples at depths 2 and 1.
* **WAVES ADVERSE `+` line.**
  * §10: at most one unordered triple per type for each signed sum, signed and positive combined.
  * §12: three square pair products with abc≤p² give Type II. By the §12 volume-screen identity, abc≤p² is exactly Y+Z<p/4, i.e. small Type II supply. "Not guaranteed" is correct: the bound fails at 577 for primes 1 mod 24, and 𝔐 has EVIDENCE only up to 10⁷.
  * Optional: the cited range "§§6–12" spans §7 (rel. GEOM_LATTICE Thm 3(b), Dirichlet), but the two claims quoted are §10 and §12. Citing "§§10,12" would be cleaner.
* **Both scopes at 3361.**
  1. ADVERSE §9 (CERTIFIED, two engines): the maximum over **all** finite T⊆A with T⊆T+T is the whole grid C=(p²−1)/4. It has 208 classes, p is a unit square there, and (T+T)∩(−T)=∅.
  2. §8/§16: 15 ordinary triples exist (none recurrent on its own grid), plus mixed Pell lifts.

  WAVES "208 classes, with no zero-sum triple despite ordinary solutions" keeps both scopes: no crossing inside the core, while ES(3361) holds. It is not an obstruction to ES.
  * Optional note hygiene, not a master edit: the R1b-era sentence in ADVERSE §8 ("No claim about the full saturated core at 3361 … 1500-atom working cap") is now resolved by §9. A "(resolved in §9)" pointer would remove an apparent internal contradiction.
* **§17.**
  * (17) is sufficient only and forces c≤27. The strategy is dead on primes ≡1 mod 8∏_{3≤ℓ≤27}ℓ.
  * The §17 Scope paragraph keeps the escapes open: well-centred orbits, and a first root much larger than √b.
  * The WAVES phrase "not necessary for all orbits" is accurate but awkward. Optional rewording: "a sufficient bound only; it holds only for c≤27".
* **Novelty and priority.** The WAVES line says "No external priority claim". The FRONTIER clause makes no novelty claim. Optional: following R1a, mention "decorates the z86 WILD §4 sterile profile; single-row unconditional analogue `notes/z90/BRIDGE.md` §17", or merge the clause into the adjacent z86 WILD §4 line, as R1a recommended. The SUMPROD_EXPAND line is also an acceptable merge target.
* **Errata.** No z92 result corrects or downgrades anything quoted in a master file, so no immediate erratum is owed.

## 4. Independent replays (all bounded, ≤90 s)

* **Fraction identities, exact:**
  * the 2521 exit (658,14946,131876031) and both source 2/p triples (2488227;1316,30252) and (1265;388234,4058810);
  * 876481 → (219121,66801875896,1536443145608);
  * 2473 → (620,229989,4599780);
  * 29401 → (7670,176406,338258505).
* **X mod k** at the four §6 rows: 977209 gives 30≡−1 (the R1 issue); 1083289 gives 14; 83449 gives 9; 8813281 gives 1.
* **`scripts/z92_cover_joint.py`** reproduces every §6/§7 table entry, and the positive surplus on 8 of 14 (★) zeros.
* **§11 sign rule and conservation formula,** with my own brute-force engine:
  * 2/p and 4/p triples enumerated directly at p=17,41,73,89,97,113,137;
  * the mark ε computed from its definition: zero mismatches with the depth rule;
  * W⁻−R₄ equals the ordered one-odd depth ≥2 count, which equals 3ΣL₂(u) at all seven primes (36,60,30,96,60,108,72).
  * Caveat: u must range over **all** odd u>p/2, not just (p/2,3p/2], since the odd slot can be the largest denominator. The note's statement is correct as written.
* **`scripts/z92_adverse_circle.py`** (21.7 s): 1529 roots, 10655 classes, 52240 sums, 38 rounds, a core of 208 classes, C=2824080.

## 5. Not checked

* The mathematics of COVER §§2–3, §§5–9 and ADVERSE §§6–7, §§11–17 beyond consistency; these rely on the 12 lane reviews.
* The C++ engines, the CF-unit computation in ADVERSE §16, the §8 resultant engine and the 10⁷ pressure scan.
* External priority.
* The text of the OPERATIONS block beyond the changed "Owed" sentence. It was copied verbatim from z91 and is not re-audited.
