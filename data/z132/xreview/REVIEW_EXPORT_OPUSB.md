# REVIEW_EXPORT_OPUSB — hostile audit of the z132 master export

Reviewer: Claude Opus 5.5 (independent, cross-lab to the Astra export). Pin: `cf9ef8672`; diff `471e59584..cf9ef8672 -- STATUS.md WAVES.md FRONTIER.md OPERATIONS.md`. Sources were read at the same pin. I used only `git show`/`git diff` and reading: no computation, no re-proofs. AGENTS.md and OPERATIONS.md apply.

## Verdict

**ACCEPT-WITH-FIXES.** Nothing serious: no claim of ES, no claim for all large primes, no upgrade of labels and no STATUS §1 row. "ES open" appears in STATUS, OPERATIONS and WAVES. The STATUS delta (header and campaign state only) is proportionate, since every note's §0 says "STATUS delta: none". The changed STATUS is still 250 lines, at its cap. The WAVES entry has 10 lines. "18 Astra notes, 97 Opus reports" matches `notes/z132/` and `data/z132/xreview/` before this file.

The priority items are mostly stated faithfully:
* HINGE §5: almost all p≡1 (4), the chain (9), retention of `prt` on the last move only, "built on ★".
* HINGE §6: the equivalence with the short ★ test (15), with parity "t even or 4|A". This is the same as "bt even" because g is squarefree.
* EIGHTH §5 with HINGE §1: hk′≤v, two forms, none at full credit, `P^{73/75+o(1)}` exceptions.
* EIGHTH §§1–4: y≫p^{1/8}, sharp under H.
* LAST and ISLAND: they concern sharing a denominator, not credit.

The fixes below concern missing scope caveats, mainly the earlier elementary coverage of PUSH/SHOULDER and one missing conditional label.

## Required fixes

1. **FRONTIER §7, "Three strict moves", the "Prepending one move" sentence (PUSH/SHOULDER).**
   * **Problem:** the sentence omits PUSH §0/§4. z127 WILD §§2–2.1 already pays the entire `m|5p+1, m≡11 (20)` branch at p≡4 (5). At p≡1 (5) it pays all of it except a residual of relative density zero (all primes of `(5p+1)/6` ≡1 (5)). SHOULDER's extension to `p^.156` has the same issue: WILD's argument does not depend on the size of m. As written, a reader may take the conditional four drops as progress on primes that are not otherwise paid.
   * **Fix:** add, e.g., "(this branch is classically paid by z127 WILD §§2–2.1 off a relative-density-zero residual at p≡1 (5), PUSH §4; no claim that the chain reaches the residual)".
2. **WAVES z132, the PUSH/SHOULDER line.** Add the same clause for the §§1–3 branch.
   * The line says "PUSH §§5–6's separate long towers … lie wholly within elementary ES coverage". This should say §§5.2–5.3.
   * PUSH §5.1 is a pointwise criterion. §6 is the reserved classical exit and the residual floor, not a tower.
3. **FRONTIER §6, the z131/z132 "Reusing an arrival" bullet, sentence "Even the moving paid level in FIVE §5 uses engineered prime values and credit".** This sentence sits under the header "(z132 …, PROVED rel. each §0)". FIVE §§3–5 prime supply is **CONDITIONAL on Schinzel H** (FIVE §0 Label). Insert "(CONDITIONAL on Schinzel H)".
4. **Same bullet, ISLAND clause "even on PUSH's populations with long credit chains".** Make it precise and add the coverage caveat. Suggested: "even where `(log p)^{log 2−o(1)}` such triples are linked by whole-credit transfers on PUSH §5's populations, which are already ES-paid (PUSH §§5.2–3)". The H-entry application also uses GRH+MESH, and the full tail is conditional on THREE (ISLAND §0).
5. **Same bullet, the EIGHTH §5 / HINGE §1 sentence.** Add the hypothesis `p≡1 (4)` (EIGHTH §5 states it). Also add "at a direct level `0<k<p`".

## Minor (recommended)

* **FRONTIER §6, "Activated shifts" (OPEN).** Add "soluble (★ elsewhere; OPEN §0)", as is already said for FORCE.
* **WAVES z132, line 2.** "HUB's second drop … use Dirichlet GRH and Hughes" could read as if HUB's first drop were GRH-free. HUB §§1–4 already use GRH; Hughes enters through §5. KIT's §§1–6 dichotomy inherits Hughes through CUT §3 (KIT §0). Suggest "HUB (GRH; Hughes for the second drop), CUT's and KIT's diffuse branches …".
* **FRONTIER §7, "Any fixed length" / WAVES →.** The (MT) sufficiency implication is stated in SMOOTH §8 as a sketch relative to the same inputs. Say "sketch" where (MT) is offered as an alternative.
* **FRONTIER §7, the rewritten bullet.** The rewrite drops the z130 TWIST pointer (prescribed next residue on BIT's original Ω at the weaker drop factor) and the COSINE/HARMONIC collision pointers. TAIL (10) replaces the latter adequately. Dropping TWIST is acceptable if it is intended, but keeping a short pointer costs one clause.
* **OPERATIONS z132 paragraph.** "Started Codex/Claude 63/33, 72/37 at export" is garbled. Suggest "Weekly Codex/Claude 63/33 at start, 72/37 at export".

## Checked and found consistent

* **HINGE §5 vs FRONTIER §7 "Actual endpoint" and WAVES:**
  * "almost all primes 1 mod 4", with no rate claimed;
  * the arrows `(1,2rc)→(rt,2r)→(rt,1)`, `2c|t`;
  * retention only on the last move;
  * the ★ provenance is stated;
  * BV label, no GRH.
* **HINGE §6 vs FRONTIER:**
  * hypotheses: shift price and debt ≤p^.06, unpaid, unrestricted minimum;
  * the payment is Type II, retains the second slot, and its credit is divisible by both the old credit and the old debt;
  * the equivalence with (15) is pointwise at sufficiently large p≡1 (4).

  The closing question ("release a slot or credit") is correctly labelled Assessment.
* **EIGHTH §5 and HINGE §1 vs FRONTIER §6:** the bound hk′≤v (EIGHTH: k′≤v/h), the exception count 73/75 at Z=P^.06, "none at full credit" (v<3h), and the two forms in HINGE §1.
* **FIVE/EIGHTH residual retention, y≫p^{1/8}:** sharp under H, scoped to the residual inverse-five branch.
* **LAST §§5–10:** bounded multiples on the constructed family; sieve supply at sketch level; the three-triple components with minima 2,4,8; Mordell class and condition (1); power exceptions.
* **HUB:** counts and factors (`H/b>4L^.47`, `b/c>L^.09/2`, ≥`X L^−.13`).
* **CUT:** the dichotomy at `Y=L^1000`.
* **KIT:** §§1–6 cover small quotients; §7 is conditional also on Dedekind ERH.
* **TAIL:** γ>4log2−2 for the modified construction; (10) open; §§7–8 savings do not sum over all shifts.
* **SMOOTH/QUADRATIC:** (Q), (A) and (B) open; terminal scale ≍X.
* **RIVER:** §5 has only b as a new low; §6 is an elementary rule limit.
* **SEAM, FORCE, OPEN, STAR:** scopes and Dickson/H/GRH/Hughes labels as in their §0s.
* **Credit:** Hughes arXiv:2612.15815v1 is credited throughout as proof internals, as adapted and unrefereed. External Lean checks are attributed (z84, z99).

## Not checked

* Proofs of any note or input.
* Correctness of the per-note review coverage claims beyond their consistency with §0.
* Quota figures in OPERATIONS.
* Unchanged FRONTIER passages.
* Priority.
* Lines of STATUS other than the two changed ones.
* Numerical replays. None were run, by instruction.
