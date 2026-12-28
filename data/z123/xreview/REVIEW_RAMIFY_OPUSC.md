# REVIEW_RAMIFY_OPUSC — hostile cross-model review of RAMIFY round 2 (§§3–5)

Reviewer: Claude Opus (Pi side agent z123-rramifyc). Author: Astra. Hostile review requested by the z123 director.

**Pins reviewed.**
* `47521c663` — `git diff 753c73188..47521c663 -- notes/z123/RAMIFY.md`: §0 edits, new §3 (cardinal rays on private
  switches) and §4 (cell bound, `H_j`, angular splice).
* `ed5cbcfde` — `git diff 47521c663..ed5cbcfde -- notes/z123/RAMIFY.md`: §0 edits and new §5 (polar half-plane),
  checked against CURL §1 at `b59c1d8ad`.

No lane scripts or data were changed in either range; the diffs touch only the note. §§1–2.1 were taken as stated
(earlier review `REVIEW_RAMIFY_OPUS.md` at `eebff35cd`) and used only where §§3–5 rely on them.

**Verdict on `ed5cbcfde`: ACCEPT-WITH-FIXES.** Triage NULL is fine (no ES consequence). Keep STATUS delta at none.
* No CLAIMED proof.
* No major flaw: every main deduction of §§3–5 checks by hand, and all exact sign rules replay numerically on actual
  overlays.
* One required fix is to the **statement** of the Switch rule. Taken literally it is false. The proof in §3.2 proves the
  correct (narrower) version.
* The other fixes are clarifications.

Verdict on the intermediate pin `47521c663`: the same (ACCEPT-WITH-FIXES, fix R1). §5 adds no new defect.

---

## 1. Required fix

**R1 (§3 "Switch rule", §0 Result, §3.2 "This is precisely an A/B switch").** The Switch rule says there is one
cardinal point on an internal segment "if the other tape, reading the segment, passes between an A side and a B side of
its quadrangle". The §3.2 proof shows something else: there is one stationary point of `X=Re F(w)` **iff the two sides
have the same x-sign**. In the right half these are the vertical at 1 (B entrance) and the semicircle on `(0,1)` (A exit).
In the left half they are the vertical at −1 and the semicircle on `(−1,0)`. Equivalently:
* the segment cuts off a **colour-1 corner** (±1) of the other tile; or
* in the other tape's reading, two consecutive letters of **different type and equal sign** (`BA`, `AB`, `ab`, `ba`).

An A side and a B side in opposite halves also "pass between an A side and a B side". There the reading is `Ba`, `bA`,
`Ab` or `aB` (type change with a sign change), and §3.2's own argument (crossing the imaginary axis once) gives **no**
cardinal point.
* Hand example: in the Q chart, the geodesic from 2 to −1/2 (centre 3/4, radius 5/4) enters across `x=1` and leaves
  across the semicircle on `(−1,0)`. It passes through `i`.
* Actual overlays: 32 such internal private segments at p=13 and 56 at p=29 (replay §4 below), all with zero cardinal
  points.

The §4 proofs are unaffected, since they use only "meets the ray". But "exactly individual switches" in §0 and "the
explicit arithmetic criterion of §3" in §4 must refer to the corrected criterion. Fix: define *switch* once as a
same-sign A/B change (colour-1 corner), and use that word in the Switch rule, §3.2 and §0.

## 2. Recommended clarifications (non-blocking)

* **C1 (§3.2, last sentence of "exact signs").** "For g slits exchange charts (`p M⁻¹`, `p/J`)" is correct as a formula:
  `p/J = j(pM⁻¹,w) T(w)/T(z)` follows from the cocycle, and I checked it by hand. Two things should be said explicitly:
  * "follow the arrow downwards" then means towards colour 1, i.e. **against** the reversed g arrow;
  * the imaginary-case rule then gives `sgn Im(p/J) = sgn c′`, i.e. `sgn Im J = −sgn c′`.

  Read literally it is right, but it is easy to misapply.
* **C2 (§3.2 "Finally…").** Say that at a switch the opposite reading has both letters of one sign, so "wrong sign for
  the paired cone" is well defined there. On mixed-sign segments it would be ambiguous, but they carry no cardinal point
  (R1).
* **C3 (§4 Angular splice).** Name the second marked cell explicitly as the cell of the **reflected** mark `ρP₂`. Note
  that "first hit" is not needed (any hit at that lifted argument works).
* **C4 (§5 Label/§0).** §5 uses CURL §1 only for the *definition* of θ and the straight shear interpolation. It does not
  use CURL's strict-advance or period claims; (10) is proved self-containedly from (9) and §4. CURL at `b59c1d8ad` is
  unreviewed ("Review: none"), so the Label should say "rel. … and CURL §1 (definition of θ only)", or similar.
* **C5 (§5 (10)).** State that both lifts are taken along the same joint path, or equivalently on the lifted cells in
  ℍ, starting at O with `M=D`. They are then well defined, because both have period `2πν` (EISEN (5); CURL §1). The
  proof already does this implicitly via "coherent".
* **C6 (§0 Review line).** Update it after this review. Suggested wording: "R2 §§3–5: Opus
  `[REVIEW_RAMIFY_OPUSC](../../data/z123/xreview/REVIEW_RAMIFY_OPUSC.md)` ACCEPT-WITH-FIXES (R1, C1–C5)".
* **C7 (F3 screen, optional).** §§3–5 are local. Paired-positive odd loops do exist at 4545 (EISEN §9, ν=3), and Type II
  fails there. So the splice predicts that at 4545 **no** directed `H_j` or polar-half-plane path joins two such marks.
  This is a cheap negative control to add to the screen. It is not run here, and nothing is assumed about the 4545
  overlay beyond what the splice proof uses.

---

## 3. Line-by-line checks (hand)

### §3.1
* **The three F identities.** `T(Sz)=−izT` gives `T²(Sz)=−z²T²`. This yields `F(Sz)=−F(z)` (constant 0 at `i`). The
  constant term 1 of `θ₃⁴` gives `F(z+2)=F(z)+2`, and `θ₃(−z̄)=conj θ₃(z)` gives `F(ρz)=−conj F(z)`. ✓
* **Re F on Q.** On the imaginary axis `T²>0`, so `Re F=0`. On `x=1`, `T>0` (Jacobi product), so `Re F` is constant;
  `F(1+iy)−F(−1+iy)=2` together with ρ gives ±1. Applying S carries this to the semicircles. ✓
* **Γ(2) acts by real translations.** `T(Az)=(2z+1)T(z)` (computed via `A=ST⁻²S`) and `T(Bz)=T(z)`. In the A,B-generated
  lift `T(γz)=j(γ,z)T(z)` is an exact cocycle, so `F∘γ−F` is constant, and it is real (2 on each generator). ✓
* **(5).** `dF(pz)/dF(z)=pT(pz)²/T(z)²=p/J²`. ✓
* **(6).** We have `R(i/F′)=1/F′`, of direction `−2κ`. On the right half with `|z|≥1`: `u_x<0` by (1), and `u_y>0` from
  §1.2 at `c=0≥c₁` together with monotonicity in c (at `|z|=1` this also uses strict `u_x<0`). With `0<2κ<π/2` this gives
  `u_x cos2κ − u_y sin2κ<0`.
  * Left half via ρ: ρ maps the flat-up vector to the flat-up vector and reverses orientation, so `dρ R=−R dρ` and the
    sign flips. ✓
  * Right half with `|z|<1` via S: the flat tangent flips (`F∘S=−F`), R commutes with conformal maps and u is
    S-invariant. The image lies in the left half with `|Sz|>1`, so the sign is negative. ✓
  * On the slits and the imaginary axis the derivative is 0, consistent with (6) being stated only in the open set.
* **(7).** The identity `κ(1/z̄)=π/2−arg z−κ(z)` comes from `T(ρSz)=i z̄ conj T(z)`; the branch is fixed on the
  imaginary axis. ✓
  * Boundary values: `κ=0` on `x=0,1` (`T>0`), and `κ=π/2−arg z` on the round side.
  * Near 1: `T(1−1/t)=θ₄(−1/t)²=−itθ₂(t)²` gives `κ→πa/2`, which is bounded. The bounded maximum principle then gives
    `0<κ`. The upper bound follows by applying the same to `κ(1/z̄)`, since inversion preserves the right half of Q.
  * On the unit arc, `κ=π/4−φ/2`. In the chamber, `a<1/2` at the cusp 1, so `κ<π/4`. ✓

### §3.2
* **Cardinal ⟺ flat g tangent vertical (along an f slit).** Not on a g slit, since tangent geodesics coincide and the
  slit is private. Not on the omitted diagonal: D is the identity mod 2, so the f slit keeps colours {0/∞,1}, while the
  diagonal has {0,∞}. The f term of (4) is 0 (gradient tangent) and the g term is ≠0 by (6), so the crossing is
  transverse and the point is not critical. ✓
* **Common slits.** Both charts straighten to verticals with `w−1=λ(z−1)`, `λ≠1`. Each term of `d u(1+iy)/d log y` is
  a positive multiple of `t/(e^t−1)`, which is strictly decreasing, so h is not stationary. Also no private slit crosses
  a common slit (an f slit and an f slit never cross), so there are no crossing vertices there. ✓
* **(8).** `d arg v=−dx/y` holds on any semicircle in either traversal direction. `2 d log|T|(Rv)=2 d arg T(v)` and
  `2 d log√y(Rv)=−Re v/y`. ✓
  * Extremum type: flat up at the right gives clockwise turning, i.e. a minimum. Flat down gives counterclockwise turning
    from −π/2, also a minimum. So the type does not depend on travel direction. Left gives maxima. The zero is simple. ✓
* **Rolle / counting.** Opposite halves: one transverse axis crossing with `X′>0` there (travelling left to right). A
  left maximum would force `X′<0` up to the axis, and a right minimum needs a preceding `X′<0`. So there are none.
  Same half: equal end values ±1 and only strict minima (respectively maxima), so exactly one. A geodesic cannot meet the
  axis twice or the same side twice. ✓
* **Internal segment lies in one g tile.** Its ends are consecutive private g crossings, and it cannot cross common
  slits. ✓
* **(9).** `j(M,z)=j(Y⁻¹,DXz)·j(D,Xz)·j(X,z)`, with `j(D,·)=1` and `j(Y⁻¹,Yw)=1/j(Y,w)`. ✓
  * S-conjugation: `SMS⁻¹=[d,−c;−b,a]`, and direct substitution gives `(dz′−c)/w′=−bz′+a`. ✓
* **Sign rule.** On a semicircle, x is monotone along the whole geodesic. So travelling from the right vertical gives
  `Re v<0` throughout. `2κ∈(0,π)` then forces the flat tangent down, so `J²=p·dF(z)/dF(w)>0` with `dF(z)` down. The
  other three cases follow by ρ and reversal. ✓
  * Real J: `arg(cz+d)=κ(w)+arg J` with `|κ|<π/2`, so `sgn J=sgn(c Re z+d)`.
  * Imaginary J: `sgn Im J=sgn(c)` (y>0).
* **"Finally".** `−dh(Rv)=−d arg J(v)` by Cauchy–Riemann, R=−i. Only the opposite chart contributes, and the
  single-tape lemma needs only the open end intervals. A rational end at a corner of the opposite tile cannot occur for
  a segment crossing both sides at that corner. ✓

### §4
* **Cell bound.** `0<Re(zT)/ReT=x−y tanκ≤x` follows from both bounds of (7). The second inequality comes from
  `T(Sz)=−izT`, `Sz·T(Sz)=iT`, and the left half from ρ. These are strict on sides too: on `x=1`, `Im T=0<yT`, and
  similarly elsewhere. ✓
  * Rows: `RM(z,1)ᵀ=(cz+d)·R(w,1)ᵀ`, so J is a ratio of two non-tie expressions. Each has its argument in an open
    half-plane, so their ratio lies in an open 2π window. The lifted cell is convex, hence simply connected. ✓
* **Splice bookkeeping.**
  * ρ normalises Θ, fixes O and the imaginary axis, and preserves both slit systems with their colours. It swaps left
    and right, and reversal restores the direction.
  * `J∘ρ=conj J`, so the reflected-reversed arm runs from phase `i^j` (lifted `(j−4)π/2` relative to its own start) and
    adds `(4−j)π/2`.
  * Within a cell, two points with equal phase mod 2π have equal lifted argument (cell bound). The closure in O is at
    `J>0`.
  * Total exactly 2π. A directed circuit is a based directed return with ν=1, which by EISEN §§6,8 is Type II. ✓
  * The arms avoid common slits (direction conflict, §2.1). ✓
* **Interface with THREE §12 / LOAN §1.** "Net O departures" means forward O exits minus reversed O exits. Arm 1
  supplies a forward exit, and a joining path avoiding O supplies no reversed exits. So "in particular it holds if the
  joining path avoids O" is correct. The note correctly does **not** claim the THREE §12 contiguity/retiming
  requirement. ✓

### §5 (ed5cbcfde) against CURL §1 (b59c1d8ad)
* **CURL's θ.** `θ(M)=arg(a+d+i(c−b))` with `M=Y⁻¹DX` and straight shear interpolation. This is the same M as RAMIFY
  (9). At O, `M=D`, so θ=0, and `J>0`. ✓
* **The frames `L_M` and `P_z`.** With rows written as `k+il`, `(l,k)M=(la+kc, lb+kd)`, so `L_M=[d,b;c,a]` and
  `α=(a+d+i(c−b))/2`. ✓ `P_z=[ReT, Re(zT); ImT, Im(zT)]` with `det=y|T|²>0`. Row dominance is exactly the §4
  inequalities. On a side, exactly one row may be tight (e.g. on `x=1` row 1 is tight and row 2 is strict). ✓
* **(12) and the composition coefficient.**
  * `P_z(L_Mξ)=(RM)(z,1)T(z)=J·P_w(ξ)` by (9). ✓
  * Composition with `P_z⁻¹η=(conj α_z η−β_z conj η)/det` gives the stated linear coefficient. ✓
  * `|β_zβ_w|<|α_zα_w|` and `|arg α_z|,|arg α_w|<π/4` (row dominance with one strict row) give `|θ−arg J|<π` mod 2π. ✓
* **Interpolation.**
  * f-side change `M′=MG`: `L_{M′}=L_G L_M` and `P_{z′}=P_z L_G⁻¹` (from `T(Gz′)=j(G,z′)T(z′)`).
  * g-side change `M′=G⁻¹M`: `P_{w′}=P_w L_{G⁻¹}`.
  * For a single shear, `G_t` and `G_t⁻¹` are both linear in t. So the frames are convex combinations of two
    row-dominant frames, and row dominance is a convex condition. Strictness survives for t∈(0,1).
  * Hence the mod-2π inequality never reaches π along the joint path, and the lifts stay within π. ✓
* **Cardinal hit.** Conjugation by a quarter rotation maps a row-dominant frame to a row-dominant frame (the diagonal
  and off-diagonal entries swap). We need `tr(adj Q·P_w)>0`, where the cross terms are bounded by the diagonal products
  and strictness comes from any strict row. Positive trace gives `Re α>0`, so `|θ−arg C|<π/2` mod 2π. Combined with the
  lifted `<π`, this gives the lifted `<π/2`. ✓
* **Widened splice.** (10) at the first mark puts its θ lift in `((j−1)π/2,(j+1)π/2)`. The half-plane (11) is convex, so
  straight shear interpolation keeps the lift there. At the second mark, the lifted `arg J ∈ ((j−2)π/2,(j+2)π/2)` and
  `≡jπ/2`, so it equals `jπ/2`. ✓ `j=2` ⟺ `a+d<0`. ✓ (10) also recovers §4's cell bound (θ is constant on a cell), which
  is consistent.

## 4. Independent replay (float64 numpy, one process, `ulimit -v 4000000`, `timeout`)

The scripts were throwaway, in `/tmp/opusc_ramify/` (not committed); their logic is described below.
* **`check1.py` (~5 s).** 21042 random points of the right half of Q (`y≥0.03`) plus their ρ-mirrors.
  * (7): `min κ=5e−10>0`; `max(κ−(π/2−arg z))=2e−16` (that is, ≤0 up to rounding); `max κ` on `|z|≥1` is
    `0.722<π/4`.
  * (6): all values are negative except 5 points of size `≤7e−16`. These lie near cusp 0 on the axis, where the true
    value is exponentially small. mpmath (80 digits) at three of them gives `−2.4e−26`, `−2.0e−27`, `−4.2e−19`.
  * Left mirror (negative control): positive.
  * Cell inequalities: `max(|Re zT|−ReT)<0` and `max(|ImT|−Im zT)<0`. `u_x<0` on the right half, and `u_y≥0.003` on
    `|z|≥1`.
* **`check2.py` (≈80 s for p=5,13; ≈170 s for p=5,13,29).** This is over the 90 s guideline, but it is one process with
  small memory.
  * Setup: private f slits `X·(C±)` for all reduced words X of length ≤3 (privacy = neither endpoint denominator
    ≡0 mod p): 66, 102 and 106 slits at p=5, 13, 29. Points `pζ` were reduced to Q by the A,B-lift algorithm (giving the
    g chart Y), and internal segments (≥50 samples) were classified by their entry and exit side.
  * Checked: (9) against direct `T(ζ)/T(pζ)` (max rel. err ≤1e−10, and ≤7e−6 for a few near-cusp points). Cardinal
    points were counted via sign changes of `Im J²`.
  * **304 same-sign switches** (36/126/142), each with exactly one cardinal point. All 304 agree with:
    * the S-chart `J²` sign rule;
    * the `sgn(c′Re z′+d′)` / `sgn c′` rule;
    * f arrow downward after S;
    * the "towards smaller |J| crosses forward iff wrong sign" rule (exact `(log J)′` series);
    * §5 (10), at most `1.42<π/2` at cardinal hits.
  * **798 non-switch internal segments** (30/220/548), with zero cardinal points. These include **88 mixed-sign A/B
    segments** (`Ba/bA` 32 at p=13; `Ab/aB/Ba/bA` 56 at p=29), the literal counterexamples to the Switch-rule wording
    (R1). The mod-2π `|θ(M)−arg J|` over all samples was ≤1.64<π.

## 5. Coverage and what was not checked

**Checked:** everything in §3 and §4 line by line, §5 line by line, the THREE §12 / LOAN §1 net-exit interface, and CURL
§1's definition of θ and its interpolation.

**Not checked:**
* the EISEN theorems (5.1, 6.1, 8.1, §10), which were taken as stated;
* §§1–2.1, covered by the earlier review;
* CURL §1's own strict-advance and period claims, and CURL §§2–5 (not load-bearing here, C4);
* THREE/LOAN beyond the cited interface;
* numerically: g slits read in the f chart (only checked by hand via the chart exchange), non-internal (cusp) segments,
  lifted (as opposed to mod-2π) coherence of (10) along long dual paths (only proved by hand), and the 4545 negative
  control of C7.

No search for directed `H_j` or half-plane connections was attempted. The note claims none.
