# Hostile cross-model review: notes/z123/STRIP.md at 82ff013d9 (Opus)

Reviewer: Claude (Opus line), side-agent `z123-rstrip`. Author lab: Astra/GPT. Target: `git show 82ff013d9:notes/z123/STRIP.md`
(131 lines; the commit touches only this file, so there are no scripts or data for this lane to replay).

**Verdict: ACCEPT-WITH-FIXES.** I found no mathematical defect in the Strip lemma (2)–(4) or in its proof §§2–5 within the
stated scope. The required fixes concern provenance, the statement of the last "In particular", and precise wording for the
intended application. **Triage: NULL**, as proposed (a lemma for the pressure argument; no STATUS delta). There is no
CLAIMED proof of ES.

## 1. What was checked

Line by line: §1 (conventions, path decomposition, (1)), §2 (local geometry, items 1–3), §3 (deletion), §4 (opening cusp,
(5), (6), the two axis edges), §5 ((7), (3), (4)), and the final "In particular". Inputs taken as given and **not**
re-derived: UNWIND §2 (the potential `b₀`, the high-arc formula (3), the local end estimate) and UNWIND §3 (an O(H)
loss per compact edge), both previously cross-reviewed, and EISEN §§5,8,11 conventions. The dual-edge direction convention
("left to right") is not re-derived; §2 item 2 does not depend on it (see below).

Independent float replay (stdlib Python, `ulimit -v 900000`, under 2 s, one process; script kept outside the repo,
logic summarized here):
* **Conjugations.** `z↦1/z̄` on both charts sends `M=[[a,b],[c,d]]` to `[[d,c],[b,a]]`, and `z↦−z̄` sends it to
  `[[a,−b],[−c,d]]`. This held on 1000 random det-1 matrices. It confirms "permute a,d and b,c or negate both
  off-diagonals".
* **§4 case analysis.** I drew 20,000 random sandwich endpoints: `t∈[10⁻⁶,10^−1.5]`, `D=50`, `x∈(0,3t)`, y solved from
  `y²=D|cz+d|²`, and I kept only those with `Re Mz<0`. All four branches occurred (c>0 with exchange: 14 draws; c<0, b≥0:
  9926; both negative, kept: 5062; both negative, exchanged: 4998). Every draw satisfied the following:
  * (5) held;
  * after the normalization, `c<0`;
  * the new h was at least the original |c|, so `h≥H` is inherited;
  * `max |b|/h = 45.1 < D` and `max t/h = 45.1`, so `|b|≪h` and `h≍t` hold with a constant of about D;
  * `max |U′_end−2 log d|/t² = 51.5`, so (6) holds.

  In the exchanged branches I checked the endpoint phase directly from the heights in the 0-cusp charts of the new
  coordinates.
* **The axis edges.** For `h∈[t/(2D),t]`, `|b|≤45h`, a fixed `Y₀` and `η=0.1`, I tested `Y∈{Y₀, √(Y₀Y_max), η/√h}`.
  * The image of the f axis has abscissa in (−1,0) and height >2. The image of the g axis has abscissa in (0,1) and
    height >2.
  * The phase formulas `log(d²+h²Y²)` and `−log(a²+h²Y²)` agree with `log(Y_f/Y_g)` computed from the actual heights.
  * At `Y₀` the phases are `U*+O(t²)`. At `Y_max` they are `U*±≫t`, with the expected constant `η²/(2Dd²)`.

**Not checked:** no replay on an actual prime-level overlay (actual quadrangles and colors at some p); the algebra above is
chart-local. UNWIND §§2–3 and EISEN were not re-audited. Nothing about how `N(X)` is to be bounded (the note disclaims this).

## 2. The main deductions (all verified)

* **§2, preliminaries.** M is bounded with a bounded inverse at a fixed cutoff, because it maps a point of a compact set
  into a compact set. `a,d>0` and `a,d≍1` follow from `ad=1+bc`. `b,c≠0` holds because an integral det-p matrix with a
  zero off-diagonal has diagonal `{±1,±p}`.
* **x=O(t).** The numerator of `Re z_g` is `adx+O(t)`, and `Re z_f≥0≥Re z_g`. So the whole J-compact closure lies within
  O(t) of both axes.
* **Item 1.** Uniqueness and "J-compact sides lie only on the two axes" both follow from same-tessellation separation.
  The g slits are excluded near the f axis because the two axes are O(t)-close on compacts. Crossing an axis gives a
  non-sandwich: by separation at the crossing point, any sandwich pair of the new cell must be the same two axes, and
  then only one real-part sign has changed. A defining axis cannot be a common slit, since that would force `t=0`.
* **Item 2.** With `Re z_f>0` and `Re z_g<0`, the cell lies to the right of both antiparallel arrows (the f arrow up, the
  g arrow down). So it is the same side for either direction convention, and all compact singleton incidences have one
  direction. Singletons are J₀-compact edges, hence on the axes.
* **Item 3.** The endpoint heights exceed 10, and nonvertical Farey edges have height ≤1/2. So the endpoint cusps are ends
  of the axes. They are the *same* ends, because the cusp signs must be opposite (f: ∞ is +, 0 is −; g: reversed). Then
  `h=|c|` or `|b|`, using `SMS⁻¹=[[d,−c],[−b,a]]`. The x-window of the endpoint has width O(t) and `|dx/du|≫1/h` for
  `h≤1/(2√D)`, which gives endpoint mass O(ht) and length×mass O(t). In fact at most 2 cusp pairs are possible here, not
  16.
* **§3, deletion.** This is the key trick, and it is sound. A tiny cell has no retained active endpoint mass, and its
  singletons are all in or all out. So the **sum** of their masses equals the |net| deleted endpoint mass, which is
  O(Ht). Their other ends are non-sandwiches (item 1), so tiny–tiny edges do not exist and each non-sandwich loses O(H)
  by bounded degree. The resulting divergences are 0 at tiny cells, O(Ht) at medium cells and O(H) at non-sandwiches.
  Every nonzero divergence sits at a J₀-compact cell. Arcs passing through a cell and empty or loop arcs are harmless.
  (2) follows from the UNWIND §3 loss plus O(Ht).
* **§4, the opening cusp.** The point is that `c<0` (with the cell on the right in f and on the left in g) is exactly what
  makes the f axis at heights ≥Y₀ enter the **cell's own** g quadrangle, and symmetrically for the g axis. That is why an
  exchange of ends is sometimes needed.
  * (5) follows from monotonicity of the real-part numerator, derivative `ad+bc+2acx≈1`.
  * The c>0 branch gives `|b|>D(1+O(t²))|c|`. The c<0, b≥0 branch gives `b<D(1+O(t²))|c|`.
  * The sign bookkeeping in (6) for the exchanged case is right: `U′_end=−log|cz+d|²` measured at the old ∞ pair, and
    `−2 log a=2 log d+O(t²)`.
  * The axis segment bounds C, with no crossing, because its image lies strictly inside the opposite quadrangle's strip.
    C is the unique cell there by convexity of the intersection.
  * Crossings on the edge are either high with the opening pair (`h≥H`, so retained, and the pair is unique by disjoint
    horoballs) or singletons between a medium cell and a non-sandwich. Neither kind is deleted.
  * The active component of `I′` has length ≥ℓ₀. So one of the two phase intervals `[U*+O(t²), U*±c₀t]` meets it in
    length `≫t`, because `c₀t≫t²` and `c₀t<ℓ₀/2` for small θ. The density `F′≥F′(R)` is bounded below.
  * The parameter order R→D→J₀→(a,d bounds)→Y₀,η→J→θ→H has no circularity. J does not depend on θ, as the lemma states.
* **§5.** In (7) each non-sandwich receives at most 8 charges of size t≤1, and each cut edge receives at most one (its
  other end is a non-sandwich). (3) is the sum of the §3 divergences. In (4) the terms are:
  * singletons at non-sandwiches: O(N);
  * singletons at medium cells: the adjacent-or-cut split, with no count of medium cells needed;
  * retained paths starting at a non-sandwich: O(1) each; starting at a medium cell: O(t) each, via (7);
  * paths starting outside X with a tail in X: mass ≤P_H, length O(1/H).

## 3. Required fixes (all minor; none affects the proof)

* **F1 (§0 Review line, provenance).** The line reads "Independent overlapping argument by RAMIFY … coordinated before
  pinning". `notes/z123/RAMIFY.md` at 82ff013d9 is the angular-clock note and contains no strip or deletion argument.
  Either cite the file or commit where that argument lives, or drop the line. As written it is also not "independent"
  if it was coordinated. Set `Review:` to this file once integrated.
* **F2 (the "In particular" after (4)).** As stated it is correct only for **fixed** σ,κ (with H=o(1)). The UNWIND
  application has `σ=(A/p)^{1/4}→0`. State it as "whenever `H≤cκσ`" (equivalently `H=o(κσ)`); then `w_H≥κμ/2` on these
  edges by (2).
* **F3 (§0 Result).** Mention that (3) now carries an `H·P_H` term, which UNWIND (4) did not. This is harmless where
  `P_H` is the mass being used, but it is a change of form. Also mention that `N(X)` depends on θ and on J.
* **F4 (scope for the application; add one sentence near the end of §5).** STRIP does not show that UNWIND's "narrow"
  cells are sandwiches, or that UNWIND (2)'s "ordinary" count bounds `N(X)`. Any pressure argument that bounds `N(X)` via
  UNWIND §1.3 must prove that link: narrow ⊂ sandwich, with matched cutoffs K/J and σ≤θ. It must also keep the separate
  `p^{1+ε}σ³` term from UNWIND §1.2's exceptional labels, whose cells are counted as ordinary there. STRIP removes the
  narrow-cell term only.
* **F5 (wording).**
  * §2 item 3: "at most 16" can be sharpened to "at most 2 (the two pairs of matched axis ends)".
  * §4: "y≍1 with constants depending on J₀" should read "on R,D".
  * §4: rephrase "The first change swaps the vertex roles, so … the potential is log(Y_f/Y_g)". The identity
    `U=±log(Y_f/Y_g)` near any opposite-sign pair holds independently of the change.
  * State the parameter order once (R, D, J₀, Y₀, η, J, θ, H) and note that `Y₀≍√D` via `|b|≤(1+o(1))D h`.

## 4. Falsifier screens, labels and scope

The F1–F4 screens are appropriate: the lemma is local and does not discriminate squares, composites or restricted classes,
and it claims nothing that would. The label PROVED rel. EISEN and UNWIND §§2–3 is justified for (2)–(4), subject to this
review. The scope is accurate: the note explicitly does not bound `N(X)`, odd winding, Type II or ES.
