# z105 export consistency review (Claude Opus)

**Scope.** This review compares the master-file diff

```
git diff 3f99ec6bc 61b54355b -- STATUS.md WAVES.md FRONTIER.md OPERATIONS.md
```

against its sources at `61b54355b`:
- `notes/z105/CLOSURE.md` (§0 and §§1–28);
- `data/z105/xreview/PRIORITY.md`;
- the eight `REVIEW_CLOSURE_*` audits.

It is a consistency audit only: no reproof, and no origination. STOP was absent at the start and the end.

## Verdict

**ACCEPT-WITH-FIXES.**
- No master statement is wrong, mislabelled or overclaimed.
- Relative and conditional scopes are kept apart.
- There is no novelty or unprovability inference.
- Gate and caps are respected: STATUS is 237 lines; the WAVES entry has 6 lines (one per marker); FRONTIER edits are in place and tagged.

Required: one STATUS pointer and one note-side §0 field (below).

## 1. Logical precision of the local-minimum equivalence

**STATUS §2 item 4** ("in the signed presentation `U` is axiomatized over discretely ordered rings by existence of unit-step local minima
on nonempty integer boxes for all polynomials of state degree ≤5 (each fixed dimension)") matches CLOSURE §24 (L5):
- each axiom is for one fixed dimension;
- the guard is `b_i≥0`;
- the minimum is over coordinate unit moves inside the box;
- "degree ≤5" counts state variables only;
- the signed coefficients and the bounds are **number parameters** (ring elements).

"For all polynomials" is correct under that reading. *Optional:* add "with ring-element coefficients and bounds" to rule out reading
it as fixed integer polynomials.

**The two alternatives** ("a model with this property and ¬ES, or one polynomial family whose every such local minimum yields ES by the
specified readings in every discretely ordered ring") are exactly the two sides of §25:
- `U ⊬ ES` iff there is a model of `U` with a bad input;
- `U ⊢ ES` iff there is one code with no bad minimum in any `DOR`.

"Neither is known" is correct.

**FRONTIER z83 bullet.**
- "One unnested theorem-rule application suffices per bounded open search provable in U" matches §§19–20 (R5/OPUS2): one `IR` whose
  premises are provable over `DOR`, followed by first-order reasoning. *Optional:* say "with `DOR`-provable premises" explicitly, as in
  Jeřábek's `[T,R]` terminology cited in PRIORITY.
- "Equivalently, for ES, seek one … energy of state degree ≤5 whose every coordinate-unit local minimum returns a triple by the §25
  readings over every such ring" is the `U ⊢ ES` side.
- "The reverse target is a bad minimum per code, not necessarily in a common ring" is correct, and is exactly the quantifier point
  raised in R5.

**WAVES z105 lines 1–2.**
- Line 1 (§§19–23): "single deterministic local descent with affine updates and product tests; polynomial bounds in numerical values,
  not bit lengths".
- Line 2 (§§24–25): "two separately convex quartics with a binary selector suffice; no global polynomial minimization assumed".

Both are faithful to the note.

## 2. Adversary screen (§§26–28)

**WAVES line 3 and FRONTIER** ("trapping regions forcing two narrow readings can refute individual codes; one predictable denominator
alone does not force the other two"):
- §26 gives a **sufficient** falsifier per code: a density-one prime set on a progression.
- §28 is the sharpness example.
- "No uniform adversary" correctly blocks any reading of these as showing that all codes fail. ✔
- Labels: rel. z83 `U_TRAP` §5, semialgebraic preparation, compactness and fixed-progression PNT (CRT in §28). ✔ These match §0 and R7.

## 3. Lattice scope: relative versus conditional

**WAVES line 4** distinguishes the two kinds of result correctly:
- §§1–5, 11 and 16–18 are PROVED relative to the specified upper-algebra hypotheses, z84 Gram-LLL and the Brauer inputs.
- The lower-rank repairs (§§6–10, 12–15) and the **application** of the §§16–18 obstruction to those repairs are CONDITIONAL.

This matches CLOSURE §0 ("the abstract obstruction is independent; application to the proposed repairs is CONDITIONAL on their twist
geometry").

**FRONTIER z84 line.**
- "Their inclusion in this inventory are CONDITIONAL" expresses the same thing. ✔
- *Optional:* the sentence summarizes only the rank-eight/sixteen tests, though it cites §§1–5 and 11. Adding "(rank four for untwisted
  spheres, §§1–5; determinant nine for Hamilton-similar twists, §11)" would align it with WAVES.
- *Optional:* its label omits Chebotarev, which §0 lists for the §17 field-list extension.

No master turns a CONDITIONAL repair into a proved model. Both say "no separation for `U` or `IE₁`" or the equivalent. ✔

## 4. Novelty and unprovability

* **WAVES `→`** ("No priority claim: PRIORITY.md compares Jeřábek and Buss–Krajíček in richer languages") and **FRONTIER** ("precedents
  PRIORITY.md") are consistent with PRIORITY.md. That file calls Jeřábek Thm 5.10 / Cor 5.11 a *particularly close precedent* for
  unnesting and declines any novelty conclusion.
* **Required (F1).** The new STATUS §2 item-4 sentence carries **no** precedent pointer. STATUS is the file read in isolation, and
  "Equivalent target (z105, PROVED …)" could be read as a new structural theorem. Append something like "(no novelty claim; precedents
  in `data/z105/xreview/PRIORITY.md`)".
* No master infers `IE₁ ⊬ ES`, `U ⊬ ES`, or anything about ordinary ES. ✔

## 5. Gate and bookkeeping

* **Required (F2, note-side).** CLOSURE §0 still says `STATUS delta: none`, while its Triage says "§§19–25 TARGET" and the export did
  edit STATUS §2 item 4. Under AGENTS §2, set the note's STATUS delta to the adopted sentence (or "item 4 reformulation, applied in
  export") so the note and the master agree.
* **TARGET gate.** This is a reformulation of the existing logic target, not a new item, and the six-item cap is unaffected.
  - Reviews: two independent hostile reviews of §§19–23 (R5, R5_OPUS2), and one each on §§24–25 (R6) and §§26–28 (R7).
  - The priority check exists.
* **Bookkeeping.** "Eight Opus hostile reports" matches the eight `REVIEW_CLOSURE_*` files. OPERATIONS' "none owed for promoted math" is
  consistent. The FRONTIER and STATUS headers now read z105.
* **Citations.** `notes/z105/CLOSURE.md`, `data/z105/xreview/PRIORITY.md` and `data/z105/xreview/EXPORT_OPUS.md` (this file) resolve.
  The z83 `IE1_DECIDER` §10 and `U_TRAP` §5 pointers are as used in the note.
