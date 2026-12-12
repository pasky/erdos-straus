# z93 export consistency review (Opus, cross-lab)

Reviewer: Claude Opus (anthropic/claude-opus-5-5), export-consistency scope only, not a full re-review of the mathematics.
Object: the immutable proposed master diff `.pi/side-agents/campaign-z86/z93-export.diff` (main checkout), touching
`STATUS.md`, `FRONTIER.md`, `WAVES.md` and `OPERATIONS.md`, applied at base `8bb488cddac937fd8fd23cd2aadb5369daa3cae0`.
The diff applies cleanly at the base (checked with `patch -p0` on a scratch copy of the four masters).
Sources compared: `notes/z93/{GLUE,CRITICAL,DIRECT}.md` at the base, the 24 reports in `data/z93/xreview/`, `AGENTS.md`
§§2–5 and earlier export diffs z86–z92 for the house conventions.

## Verdict

**ACCEPT WITH FIXES.** Two small required fixes: R1, a stale header, and R2, a label on one WAVES clause. I found no
numerical error, no wrong dependency list for the promoted bounds, and no ES overclaim. The STATUS gate for the λ RECORD
is met.

## 1. λ RECORD (STATUS §1B, FRONTIER §3, WAVES `+` lines 1–2)

* **Coefficients (exact arithmetic replayed).**
  * (11), GLUE §9.3: `6(1+α)θ/π²` with `α↓3/4` and `θ↓1/(4√e)` gives `21/(8π²√e)`. That is 7/8 of z86's `3/(π²√e)`. ✓
  * (12): `6·(7/4)·2/π² = 21/π²`, which is 7/8 of z86's `24/π²`. ✓
  * (18), GLUE §10, at `b=3`: `6(1+2b)/π² = 42/π²`.
  * (21), GLUE §11, at `b↓47/16`: `6·55/8/π² = 165/(4π²)`, a factor of 55/56 below (18). ✓
  * The §11.2 range is consistent: `τ<1/32−(3−b)/2` ⟺ `b>47/16+2τ`, and `47/16=2.9375<2.95`. ✓
  * "Reduces both z86 leading constants by one eighth" (STATUS §0) is correct. It refers to the two p-constants. z86 had no
    explicit q-constant, and GLUE §10 says so.
* **Inputs.**
  * STATUS (11): "ABH, Weil–Estermann, Burgess and Mertens".
  * STATUS (12): "replacing Burgess and Mertens by PNT and Lean-checked Dirichlet GRH (unrefereed; deduction not
    formalized)".
  * Both match GLUE §9.3's closing sentence and §0's STATUS delta. They also satisfy the required item R2 of
    `REVIEW_GLUE_LAMBDA_OPUS2.md`.
  * The q-clause adds Pólya–Vinogradov (§11.3 sieve remainder) and Katz–Deligne (§11.1 (22)) to z86's list. That list
    already contains §10's lower linear sieve and reciprocity. ✓
  * The internal inputs (`WILD` §2 transfer, `Z68_SIGN` Lemma 1) are omitted from STATUS, as in z86. This is acceptable
    (LAMBDA_OPUS2 O1 is optional).
* **Scope.** Each scope in the masters matches GLUE §§9 and 11:
  * "at all large primes", including 3 mod 4;
  * `p≡1 (4)` for the q-clause, which is needed for reciprocity in §10;
  * "uniformly as `q→∞` through odd prime nonresidues";
  * "not λ≤3" and "not the order of growth";
  * neither the Zaremba preprints nor (29), (42) or (46) is used.

  The z86 `≪log(2q)log₂(3q)` clause for *every* odd prime nonresidue is correctly kept and attributed to z86 in STATUS. GLUE
  §§10–11 cover only large q.
* **Non-effectivity and priority.**
  * STATUS keeps "No external priority or effectivity claimed". This fits: §9.3 and §10–11 are limsup-by-contradiction
    arguments with unquantified o(1).
  * "Repository comparison only" appears in STATUS and WAVES.
  * LAMBDA_OPUS2 §3 ran an internal priority grep. External priority was not checked by anyone, and nothing claims it.
* **Review gate (AGENTS §3).** Each promoted bound has two independent cross-lab reviews, all ACCEPT or SOUND with no
  required mathematical fix:
  * (11) and (12): `REVIEW_GLUE_R2_OPUS.md` and `REVIEW_GLUE_LAMBDA_OPUS2.md`;
  * (18): `REVIEW_GLUE_Q_OPUS.md` and `REVIEW_GLUE_Q_OPUS2.md`;
  * (21): `REVIEW_GLUE_R2B_OPUS.md` and `REVIEW_GLUE_21_OPUS2.md`.

  The bookkeeping items those reports raised (the §0 Review line) are applied in GLUE §0.
* **Caps and form.**
  * STATUS: 237 lines after the patch (cap 250). The §1B row is 4 lines (cap 6), and it replaces the z86 row instead of
    adding a second one. ✓
  * WAVES z93 entry: 8 lines (cap 12). ✓
* **Stale duplicates.**
  * I grepped the patched masters, `README.md` and `paper/README.md` for `π²√e`, `24/π²`, `log₂ p log₃ p`, `WILD.md` and
    `λ(p)`. The only remaining z86 constants are in the dated WAVES z86 entry, which is history and acceptable.
  * FRONTIER l.1041 ("the CF-length relaxation (z86 `WILD.md` §§2–3) are theorems") remains true.
  * No stale current-state summary of the old constants survives. **But see R1.**

## 2. Other z93 items in the masters

* **FRONTIER §6, Zaremba bullet.**
  * GLUE §6.2 is quoted correctly: at each large prime q, fixed `A≥10000`, `N=q^A`, `2≤X≤2N`, `N⁸≤D≤N⁹`, `Q_D≤N³`, a cost
    ≫N, "not a lower bound on λ", rel. Dirichlet and reciprocity. This agrees with `REVIEW_GLUE_R1C_OPUS.md` §3. ✓
  * CRITICAL §1 is labelled PROVED for the minors and Assessment for Shkredov Prop.35, with "no theorem refuted". This
    matches CRITICAL §0. ✓
* **FRONTIER §6, DIRECT line.**
  * 5410441 and 1378441 have zero strict-chord collisions, and opposite traces at 3361 have no common level. These are
    CERTIFIED (DIRECT §§8–9, Opus replay).
  * The §10 balance result is PROVED rel. Burgess r=2, the fundamental lemma and Mertens. It is scoped to "all unit
    nonsquare classes, not just ET classes". ✓
  * Spot replay: `scripts/z93_direct_trace.py` gives 15/15 levels at 3361 with no common level. ✓
* **FRONTIER §7, item 14.** The bounds are quoted correctly:
  * (29) is unproved at symmetric depths;
  * (32) is PROVED at depths `p^(1/2−δ)` and `p^θ` with `θ<1/16`;
  * (46) would be sufficient for `o(log p log₂ p)`, not for length three;
  * §16.1 is elementary and limits only termwise budgets.

  GLUE §§15–17 and §0 ("**not** (42) or (46)") agree. ✓
* **WAVES CRITICAL line (§§11–12).**
  * The theorem in §12 is rel. Dirichlet and Siegel–Walfisz. ✓
  * I checked that the §11 three-letter word is indeed *negative*. Write `p=2(ar−1)(M−1)−r` with `h=ar−1≡3 (4)`. Then
    `χ(h)=(p/h)=(−r/h)=−(r/h)=−1`, because `(r/h)=(h/r)(−1)^{(r−1)/2}=(−1/r)(−1)^{(r−1)/2}=1`.
  * Numerically at 9047761, `χ(851)=−1`. ✓
* **OPERATIONS.** The only change is "Owed (z93): none owed …". This is consistent once the director replaces the WAVES R
  clause "Export consistency pending".

## 3. Required fixes

* **R1 (stale header).** `FRONTIER.md` line 1 still reads "inline (zNN) updates through z92". Every export from z86 to z92
  bumped it. Change it to z93.
* **R2 (label).** The WAVES `−` line puts "Signed minors obstruct a printed independence step, not a Zaremba theorem" under
  a `PROVED` lead. CRITICAL §0 labels only the minors as PROVED. Their applicability to Shkredov/Zhang is labelled
  **Assessment**, and FRONTIER §6 correctly writes "Assessment:".

  Suggested wording: "… Signed minors give a small relation in the printed three-convergent ranges (PROVED); Assessment:
  this blocks a printed independence step, not a Zaremba theorem."

## 4. Optional fixes

* **O1.** FRONTIER §3 says of the preprints: "only selected proof steps checked, see §6 z93". "Checked" can read as
  "verified". Suggest "only selected proof steps examined (one step not instantiable as written, CRITICAL §1, Assessment;
  no theorem refuted)".
* **O2.** FRONTIER §3:
  * The `≪log(2q)log₂(3q)` clause for every q comes from z86 `WILD.md` §3. GLUE §§10–11 give it only as q→∞. Add "(z86)",
    as STATUS does.
  * Grammar: "do not use either pointwise Zaremba claim or transfer to length three" → "… and do not transfer …".
* **O3.** FRONTIER §6 Zaremba bullet:
  * Write "PROVED (§6.2" as "PROVED (GLUE §6.2" so it is not read as FRONTIER §6.2.
  * Consider keeping the old root-cause pointers "((J)95, (J)105)".
* **O4.** STATUS §1B:
  * Write "two independent Opus audits per bound listed in §0" as "… in GLUE §0", since STATUS has its own §0.
  * Optionally keep the z86 review pointers (`REVIEW_WILD_LAMBDA_OPUS2.md`, z86 `EXPORT_OPUS.md` §2) for the retained z86
    q-clause.
* **O5.** WAVES:
  * In the `−` line, write "inputs `FRONTIER.md` §§6–7" as "scopes and inputs in `FRONTIER.md` §§6–7". The inputs are
    Dirichlet, reciprocity and elementary estimates; those FRONTIER sections are where the scopes are recorded.
  * In the CRITICAL line, "ineffective" (from Siegel–Walfisz, per CRITICAL §0) could be added. It is harmless for an
    infinitude statement.
* **O6.** FRONTIER DIRECT line:
  * Its "§§6–9" for the certificates could be harmonized with WAVES "§§8–9". The CERTIFIED claims quoted are §8 and §9.
  * The §10 result is at large `p≡1 (8)`; optionally state this.
* **O7.** The STATUS campaign-state line could mention the new explicit large-q coefficient alongside the one-eighth
  reduction.

## 5. Not checked

* No mathematical re-review of GLUE §§1–8 and §§12–17, CRITICAL or DIRECT beyond the label, scope and quote comparisons
  above.
* Of the proofs of (11), (12), (18) and (21), I verified only the coefficient arithmetic and the §11.2 exponent range.
* No replay of the DIRECT §8 chord certificates at 5410441 and 1378441, which need the C++ donor engine. I replayed only
  the §9 trace script.
* No external literature or priority search.
* Theorem numbering in FKM for (22) not checked. R2B already noted that the paper is not in `sources/` and that it audited
  the self-contained sheaf derivation instead.
* Status of the Lean Dirichlet-GRH verification beyond the existing STATUS wording not checked.
* The rest of `FRONTIER.md` was searched only by grep for stale λ, Zaremba and z86/z92 references, not read in full.
* `OPERATIONS.md` checked only for the changed line.
