# Cross-lab hostile review R6 (Claude Opus): z105 `notes/z105/CLOSURE.md` §§24–25 at 2a040686c

Reviewer: Claude Opus 5.5.
* **Assigned:** `git diff 5bcebe2ef 2a040686c`. It adds §0 "Polynomial form", amends the Triage line, and adds §§24–25. The final text was read at **2a040686c**.
* **Also inspected:** the immediate successor **18162b87e**, for the R5 fixes (§0 below).
* **Process:** STOP was absent at the start and at the end. I ran one exhaustive toy replay (§5) and no origination.

## 0. Verdict

**§§24–25: ACCEPT, PROVED relative to §§19–21. I found no mathematical error.**

The result, stated as a theorem over `DOR`: `U` is axiomatized by "every integer polynomial of state-degree ≤5 has a unit-neighbor local minimum on every integer box". This already holds for the special class (5) of interpolations `(1−h)A+hA∘σ`, where `A` is a separately convex quartic.

What I checked:
* **Both directions.**
* **Degree and coefficient height.**
* **Box boundary.** Every improving move used stays in the box.
* **Fake points.** The argument is a universal local implication with no reachability.
* **The exact forcing order** at a local minimum.

An exact exhaustive toy replay confirms the mechanism: every local minimum, and only these, carries a genuine (Sink) witness.

**R5 fixes.** At 2a040686c itself the R5 presentation points are not yet applied. That is expected, since this commit precedes them. They are applied in the immediate successor **18162b87e**. Checked there:

| R5 point | how 18162b87e addresses it |
|---|---|
| P2 label completeness | adds Herbrand via compactness, the signed/semiring translation, IOpen countersteps, and z83 §10 / U_TRAP §1 |
| P3 bound format | one bounded block, `W` contains its own bounds, monotone nonnegative envelopes |
| P4 U_TRAP §4 remark | now cites the exact `A=ℚ[P]∩M` / `Lin_true` result and marks it as unused |
| P5 microstate conventions | explicit tags, immutable first frame, product work pair, promotion and clearing |
| P6 topological order and whole-tuple coherence | made explicit |
| P7 `U=Th(DOR+{(Sink)})` | stated |
| P8 pointed version | expanded |
| P9 §0 Result | now separates §§19–23 from §§1–5 |
| P1 priority | still owed; Triage says "priority check owed; no novelty claim", which is correct |

The Review line there records both R5 reviews and "§§24 onward none".

**Triage:** positive structural reduction. Priority check owed, and §24 raises an additional priority point (§4). STATUS delta: none.

## 1. Easy direction: (L5) ⊂ U

* Bound `|P|≤M` on the box by absolute coefficient majorants. This is a polynomial in the parameters and is `DOR`-provable by monotonicity.
* Descent:
  * cost `P+M∈[0,2M]`;
  * move to the first strictly improving in-box neighbour, else freeze;
  * a strict improvement is at least 1 by discreteness.
* This is a §19 descent, valid in all `DOR`, so one `IR` gives (L5) in `U`.
* Signed boxes follow by shifting. An empty box (`b_i<0`) needs the usual dummy guard; state it.
* Correct for **any** degree. The ≤5 restriction only fixes the axiom list.

## 2. Hard direction: (L5) on class (5) + `DOR` ⊢ every (Sink) instance

**Separated-square evaluator.** For a gate with desired signed output `a` and pair `(u,v)` on whole-box bounds dominating `|a|`, the loss is
`L(u,v;a)=(u−v−a)²+2uv=u²+v²−2au+2av+a²`.
* `L` is zero exactly at `(a₊,a₋)`.
* The unit differences are `ΔL(u±1)=±2u+1∓2a` and `ΔL(v±1)=±2v+1±2a`.
* Case `a≥0`:
  * `v>0` gives an improving move `v−1`;
  * `v=0, u<a` gives `u+1`;
  * `v=0, u>a` gives `u−1`.
  * Each improves by at least 1 and stays in the box. `a<0` is symmetric.
* Positive parts are read from the first component, and the test `[a>0]=(a)₊−(a−1)₊` is valid on integers. So the §21 class (affine-sign tests, register-product equalities, clipping) compiles.

**Weights.** Each gate weight exceeds the sum of all later weight-times-loss-bounds on the **whole** box.
* A move at the first incorrect gate gains at least its weight and leaves earlier gates unchanged.
* Later losses vary within their whole-box bounds.
* So the net change is negative. `E=0` holds exactly at the correct evaluation.

**Forcing at a local minimum.** With the active sheet `A=H·E(s,w)+K·d(w)+J·Σ(t−f(w))²+E(t,v)`:
1. **`E(s,w)=0`.** `H` exceeds the variation of all later terms.
2. **`t=F(s)`.**
   * After (1) the readings are correct and `F(s)∈X`, so a unit step of `t_i` toward `F_i(s)` stays in the box and gains at least `J`.
   * `E(t,v)` varies by at most `R<J`.
3. **`E(t,v)=0`.** A target-wire move touches nothing else.
4. **The swap `h`.**
   * The active value is `K·c(s)`.
   * The swapped value is `K·c(t)+J·Σ(s−F(t))²` with both losses zero. The penalty is `<K`, because `K` exceeds the variation of the last two terms on the whole box.
   * Local minimality at `h` gives `c(s)≤c(t)=c(F(s))`, which is a (Sink) witness.
   * The §21 decoder then gives `W`.

All steps are finitely many open comparisons valid in every `DOR`, and no global minimization is used.

**Degree and height.**
* Losses have degree ≤4, since `a` has degree ≤2 in earlier wires.
* The mismatch term has degree 2, readings are affine, and `h` adds 1. Total state degree is ≤5.
* `H`, `K`, `J` and the nested weights are integer polynomials of fixed degree in the inputs, with value-polynomial height. The DAG depth is fixed.

**Separate convexity of (5).**
* Each square is affine in any single coordinate once repeated operands get separate copy pairs, as the note prescribes.
* `2uv` is separately linear, all weights are positive, and the expression is affine in `h`.
* Convexity is **not** used in the forcing proof. It is a structural refinement of the axiom class only.

**Boundary and fake points.** Every improving move used stays inside the box: `u+1` only when `u<a₊≤bound`, decrements only from positive values, and `t` moves toward `F(s)∈X`. Arbitrary box points are handled. There is no reachability or validity premise. ✔

## 3. §25

**Criterion.** `U⊬ES` iff, for every code of class (5) and every specified readings, some `DOR` with `n≥2` has a local minimum whose readings miss ES.
* *Necessity:* a countermodel of `U` with a bad `n` satisfies (L5), so a local minimum exists there and its readings miss.
* *Sufficiency:* §§19–24 plus completeness.

The real form with finite gap tests follows as in §22. Correct.

**"Limit" paragraph.** One-dimensional local minima are in `IOpen`: take the counterstep for `A(i)` = "strict descent into `i`". This is the right caution that coordinatewise existence does not glue. The real global minimum gives neither the gaps nor integrality. Correct as Assessment.

## 4. What this genuinely eliminates, and what it does not

**Eliminated:**
* the explicit update map, the validity predicate and readout bookkeeping;
* frames and sequencing;
* stage indices and any oracle or coded sequence.

The theory `U` becomes the static principle "polynomial objectives of state-degree ≤5 on integer boxes have unit-neighbor local minima".

**Not eliminated:**
* **The universal requirement.** A `U`-proof of ES must provide one code such that "every local minimum projects to a solution" is valid in **every** `DOR` (equivalently, over the reals with gap tests).
* **The difficulty.** Finding such a code is equivalent to finding a `U`-proof.
* **Nonconvexity.** The binary selector makes the objective non-convex, and separately convex quartics can have many coordinatewise local minima. So this is **not** a reduction to convex or global optimization.
* **Logical strength.** The axiom list is the same theory.

No decision of `U⊢ES` follows.

## 5. Weaknesses (fixable; none affects the conclusions)

* **W1 (priority).** With separately convex objectives and unit moves, a local minimum is a coordinatewise (block-)optimal point. That is a pure equilibrium of an exact potential game, or a local optimum of a polynomial-objective local-search problem. This is closely related to PLS-completeness and normal-form results, for example Schäffer–Yannakakis (local max-cut) and Fabrikant–Papadimitriou–Talwar (potential games). Include it in the owed priority check.
* **W2 (readings).** The readings "from the selected block" are `(1−h)ℓ(s)+hℓ(t)`, so they are bilinear in the state rather than affine. §25 should say this, or say "piecewise by `h`".
* **W3 (constants).** State explicitly that the wire boxes, `R`, `J`, `K`, `H` and the weights are whole-box polynomial majorants chosen in the order weights → `R` → `J` → `K` → `H`. The text does this in prose; a displayed list would aid audit.
* **W4 (guards).** Add the empty-box guard (`b_i<0`) to (L5), and the identical-bounds requirement for `σ`'s two blocks to (5). The latter is stated, but only in passing.
* **W5 (label).** §0 "PROVED rel. §§19–21". §25 also uses §22-type completeness and real-form compactness, and the single-input remark uses §23. Cite these.

## 6. Replay (exhaustive exact toy, throwaway, not committed)

* I compiled two small (Sink) instances by the §24 recipe:
  * `X=[0,3]` with `F(s)=(s−1)₊` and `c(s)=s`;
  * `X=[0,3]` with `F(s)=(2−(s−1)²)₊` via two gates and `c(s)=s`.
* Weights were last-to-first, `J=R+1`, and `K` and `H` were whole-box majorants.
* I enumerated **all** states of the two-sheet `(1−h)A+hA∘σ`: 8,192 and 6,223,392 states respectively. I tested unit-neighbor local minimality in every coordinate within the box.
* Local minima found: 2 and 4. **0** are non-witnesses.
* The active `s` values are exactly the true Sink witnesses: `{0}` and `{0,1}`.
* This checks the forcing order including fake and boundary states. It is not a proof.

No provider, auth or quota error occurred.
