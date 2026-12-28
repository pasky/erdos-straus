# Hostile cross-lab review: z123 FREEFORM (Opus 5.5)

Reviewed: `notes/z123/FREEFORM.md` at `af2ae9cab` (118 lines; the commit touches only the note: no scripts or data in
`d9d8e4c6e..af2ae9cab`). Reviewer: Opus 5.5, side agent `z123-rfreeform`, independent of the Astra author.
Scope requested: main review of §§1–5, with independent "B" attention to the §§4–5 pressure and transfer.

**Verdict: ACCEPT-WITH-FIXES.** I found no gap in the main deductions relative to the cited inputs. The fixes are about
framing, label completeness, one stale wording and two under-justified one-liners. **No CLAIMED proof of ES, and no
major flaw.** The proposed triage RECORD is acceptable only as a restricted-relaxation item. I recommend merging it
into the odd-θ row together with REDUCE (§6 below), not adding a new row.

## 1. What the note actually proves (my restatement)

Fix `p≡1 (8)`, a small η and `H=p^{1/4+η}`. The reservoir consists of pairs `(U,z)` with `H/2<U≤H`, `U≡3 (4)`,
`0<z<U` even and `U|p+z²`. Each pair gives the cell `M=[−U,z;z,−K]` and its mate `N=RMR⁻¹`. Write `T=p/U²≥p^{1/2−2η}`.
The note proves:

* **(L)** every N in the reservoir has `r_N ≥ (√T−5)/4 ≫ p^{1/4−η}`, by elementary geometry (§2);
* **(U)** all but `<p^{1/4}` of the M have `r_M ≤ p^{31/368}` for large p. The proof uses UNWIND (7) with `A=p^α`,
  `α>61/92`. Backward anchors from any `≥p^{1/4}` cells number `≫p^{1/4}·T^δ` and have bounded label multiplicity
  (§§4–5);
* **(R)** the reservoir has `≫H L(1,χ_{−4p})` cells, by Burgess plus Siegel (§3).

Together, (L) and (U) give the ">p^{1/4} strict descents". The **mathematical content is (U)**, and with it the
unconditional bound `r_sym ≪ p^{31/368}`. The "descent" comes from (L): it holds for every N in the reservoir. It
compares the minima at two *different* cells, one of which is forced to be far from O. It is not an operation that
lowers a given minimum. The note says this in its Gap paragraph, but its §0 headline leads with the descent (F1).

## 2. Line-by-line checks (all passed unless noted)

**§1, the cells.**
* `N=[−(U+K+2z)/2,(K−U)/2;(K−U)/2,−(U+K−2z)/2]`: re-derived, and checked symbolically (sympy).
* `RAR⁻¹=A⁻¹S`, `RBR⁻¹=B⁻¹S`, `SAS⁻¹=B` and `R²=2S` hold exactly as matrices.
* `Sg=ρ−T/(f−ρ)` for `g=Mf` checked symbolically. The fixed point is `ρ+i√T`.
* Congruences, by hand:
  * `K≡U (8)` if `4|z`, and `K≡U+4 (8)` otherwise.
  * In both cases `U+K±2z≡6 (8)`, so N's diagonals are `≡1 (4)` and its off-diagonal is even.
  * `det N=p`.
  * Both M and N satisfy THREE (16): for N, `K_N−z_N=U−z>0` and `U_N−z_N=U+z`.
* Exhaustive replay of these conditions on all 49 reservoir cells at the first four primes `p≡1 (8)` above 10⁷ (with
  `H=p^{0.3}`): 0 failures.
* As the note implicitly needs, `p≡1 (8)` is used **only** for N's lift. M is a negative cell at every `p≡1 (4)` (F3).

**§2, the lower bound (L).**
* *Tessellation.* Slits are the Farey edges joining color `(1,1)` to another color. R doubles determinants, and the
  color-`(1,1)` endpoint is then halved, so slits go to slits in both directions. R permutes `{−1,0,1,∞}`, fixes the
  base quadrangle and swaps the color classes, so it reverses orientations. ✓
* *Common endpoint.* The common ideal endpoint of the O tile pair in N's terminal charts is `X⁻¹·0`, resp. `Y⁻¹·0`.
  These are related by N since `N=Y⁻¹DX`, `D·0=0`. Its color is `(0,1)` because `⟨A,B⟩≡I`, `N≡I (2)`. After
  `R⁻¹`, resp. `SR⁻¹`, it has color `(1,1)`, so x and y₀ are finite. ✓ The boundary relation of (2) then gives
  `|x−ρ||y₀−ρ|=T`. ✓
* *Count of crossings.* Odd k with `1≤k<|x|`, excluding `k=x` when x is an odd integer, give at least
  `(|x|−1)/2≥(√T−2)/2` separating vertical lines. The edge `k→∞` borders only the strip tiles. Hence the reduced tree
  path read from N runs through `Q,Q±2,Q±4,…` consecutively. ✓
* *Alternation.* `(RB^{−1}R⁻¹)^mQ=(AS⁻¹)^mQ` reads `Q,AQ,ABQ,…`. With the forward-letter convention these are
  alternating `A⁻¹/B⁻¹` steps, so every step is a switch. The same holds for `RS⁻¹` on the other tape. ✓
* *Constant.* `d≥(√T−5)/2` gives `r_N≥(√T−5)/4`. ✓
* *Cross-check.* REDUCE (2) on side branch `z123-reduce` (`a012ff221`), applied to this N with corner parameter
  `Q_N=U`, gives the **stronger** `r_N≥(√T−1)/2`. It uses a different method, the product law (6) there. The two
  bounds are consistent. FREEFORM loses a factor of about 2 by using only `max(|x|,|y₀|)` instead of both tapes
  (`|x|+|y₀|≥2√T−O(1)`). Optional to tighten.

**§3, the reservoir (R).**
* The identity `b=Σ_{j²|n}a(n/j²)` holds for odd `n<p`: checked at split and inert prime powers.
* χ is the Kronecker character of `−4p` on odd n, using `p≡1 (4)`.
* For (4), I re-derived the hyperbola split at `Y=p^{1/4+η/4}`:
  * `d≤Y` gives `(X/2)Σχ(d)/d+O(Y)`.
  * `d>Y` uses Burgess for the cube-free modulus `4p`, with the restriction to odd d by subtracting even terms.
  * The L-tail is handled by partial summation and periodicity.
  * The twisted sum has d-coefficient `χ_p·1_odd` and a bounded `χ₄` cofactor sum below Y.
  * The `O(Y)` term is `≤Xp^{−η/4}`.
* *Möbius step.* Odd j preserve the class `3 (4)`. The (4) errors are proportional to `H/j²`, so they sum to
  `O(Hp^{−c})` (no loss in `J=p^{η/5}`). The tail is `≪H log H/J`. The main term is `(HL/8)·(8/π²)`, using
  `Σ_{j odd}μ(j)/j²=8/π²`. Range: `H/(2j²)≥p^{1/4+3η/5}/2≥p^{1/4+η/2}`. ✓
* The even-lift and negation pairing is correct: `z≠0` since `U∤p`, and `gcd(z,U)=1`.
* Numerical sanity: 23 cells at `p=10⁹+9`, `H=501`, against the main term `H L/(2π²)≈25L`.
* Siegel makes the result ineffective, as labelled.

**§4, the reverse leg and anchors.**
* *Leg (my own computation).* On the horizontal part, `f−ρ=T(s+i√T)/(s²+T)`. On the vertical part,
  `Re f−ρ=T c/(c²+t²)` and `Im f=T t/(c²+t²)`, with `c=ρ−y₀∈(3,5)`. Consequences:
  * Re f is monotone increasing, so the f tape takes only backward `B⁻¹` steps.
  * `Im f≥min(endpoints)≫L`.
  * (5) holds with error `O(L²/T)`.
  * On y the steps are two B steps, then the positive itinerary of x starting with A (the first semicircle crossed is
    `−4→−3`, a slit).
  * The y and g tape conventions match "backwards on g", and they match REDUCE §3's mirror construction.
* *No-vertical-row argument.* Write `2i−ρ=T/c+O(1)`. Then:
  * `|a−ncU|≪(√p+|a|)/T≪U²/√p=p^{2η}`;
  * `a=o(√p)` therefore forces `nU=o(√p)`, i.e. `n=o(√T)`;
  * since `a−ncU=U(ny₀−m)`, this gives `|ny₀−m|≪1/√T`, contradicting uniform bad approximation.

  It is uniform in `(p,U,z,x)` and bounded shifts. The shift `B⁻¹` acts on rows as `(x,y)↦(x,2x+y)` and fixes exactly
  the vertical rows. So "no vertical limit row" is the correct analogue of MINWIND §8.2's "no horizontal row". It
  feeds conditions 1–3 exactly as there; REDUCE §4 (9) is the mirror image.
* *Labels.*
  * The label is `(row line mod p, χ-sheet)`, since `Θ=Γ(2)∩Γ₀(p)` has index `p+1`. The lattice
    `ℤ²DXB^{−i}=ℤ²YMB^{−i}` has row line `(1,2i−zU⁻¹)`. ✓
  * Coincidence argument: `|h|=O(1)` since `iU²≪p` and `zU≪H²=o(p)`. `U₂≡hz₁ (U₁)` gives at most one `U₂` in
    `(H/2,H]`. Then `hz₂≡−U₁ (U₂)` gives at most `gcd(h,U₂)≤|h|` values of z₂. `h=0` forces `U₁|U₂|U₁` and then
    `z₁=z₂`, `i₁=i₂`. ✓
  * Distinctness within one M: `d(2i)/dx≥T/25`, so spacing `C/T` with `C≫J₀` suffices. ✓
* **Replay of the multiplicity lemma.** All integer i over each cell's full anchor range
  `[T/(2(4+ρ))−3, T/(2(3+ρ))+8]` (a superset of the actual anchors plus shifts):

  | p | H | cells | labels | collisions |
  |---|---|---|---|---|
  | `10⁹+9` | 501 | 23 | 5,976 | none (multiplicity 1) |
  | `3·10⁹+209` | 1,341 | 116 | 12,869 | none (multiplicity 1) |

**§5, the transfer (the independent B part).**
* *Exponents.* `1/4+(1/2)(19/23)=61/92` and `(1−61/92)/4=31/368≈0.0842`, exact in Fraction. `α<δ` since
  `δ>1/2`. The backward count is `≥p^{1/4}·p^{(1/2−2η)δ}/O(1)≫p^α`, and the forward count is `p^δ>p^α`. ✓
* *Pressure input.* Replayed `scripts/z120_unwind_pressure.py` (`ulimit -v 900000`, 11.8 s). Output:
  `100310654874 100347285029`, matching UNWIND §4. So some fixed `δ>19/23` is available. ✓
* *Cut logic with many terminals.* A backward anchor a with a directed leg of `O(log p)` switches to a lift `M̃`
  satisfies `D₀(a)≥D₀(M̃)−O(log p)≥min D₀−O(log p)`. So on every cut with `C log p<j<min D₀−C log p`, all forward
  anchors lie below and all backward anchors above. UNWIND §4 uses its terminal O₋ only in this way: the bins,
  nesting and minority-side selection are terminal-agnostic. The conclusion bounds `min D₀` over the chosen lifts.
  It is applied by contradiction to the set of cells with large `r_M`, with constants uniform over families. ✓
* *Small A in UNWIND §§1–3.* The only constraints are `σ=(A/p)^{1/4}≥p^{−1/4}` (§1.2's divisor count) and `σ=o(1)`.
  The balancing `pσ⁴=A` makes the exceptional term `p^{1+ξ}σ³=p^ξA/σ≤p^ξQ/σ`, as stated. The number of hierarchy
  steps must exceed `(1−α)/ξ`, and "more than 2/ξ" suffices. The REVIEW_UNWIND_OPUS fix 1 already flagged this
  extension ("anchor lists of size `(p/q²)^δ`") as routine. I agree, at the level of parameter bookkeeping.
* *Shared labels.* If at least half the backward labels coincide with forward labels, the within-tile compact joins
  cross every middle cut. They are core tiles, so the MINWIND §8.3 determinant lower bound applies with `W=I`.
  Otherwise the disjoint halves give both sides `≫A` core labels. Both cases give `Q_j(K₀)≫A`. ✓
* *Final step.* Distance `≪p^{3ξ+(1−α)/4}`, then doubling gives `r_M≤(D₀+1)/2`. The exceptional set has fewer than
  `p^{1/4}` cells against a reservoir of `≫p^{1/4+η/2}`, so it is a power saving. ✓

## 3. Required fixes (by location)

* **F1 (§0 Result and title; framing).** Lead with (U):
  * all but `<p^{1/4}` cells of the reservoir have `r_M≪p^{31/368}`;
  * hence `r_sym≪p^{31/368}` unconditionally (rel. Burgess and Siegel, ineffective);
  * the strict descents are a corollary of (U) and the uniform bound (L).

  Add one sentence stating that the "descent" compares minima at two different cells, with the long one forced
  everywhere by (L). It is not a lowering operation at a given or global minimum. The current Gap paragraph says this;
  §0 should too.
* **F2 (Attribution, and §0 Label or Review).** Cite REDUCE (`side-agent/z123-reduce`, `a012ff221`) precisely:
  * REDUCE §1 already proves the same quarter-turn descent for **one** pair, at any cell with corner parameter
    `≤p^{.32}` (unconditional once the cell is given; existence of a polylog cell rel. GRH).
  * REDUCE §3 B proves the single-prescribed-cell upper bound.
  * Combined with Pollack (`U≪p^{1/4+ε}`), REDUCE alone yields one unconditional pair with exponent `27/184≈0.147`.
    FREEFORM's genuine increment is the many-endpoint amplification `27/184→31/368`, plus `>p^{1/4}` pairs.
  * Note that REDUCE (2) gives the stronger constant in (3).
* **F3 (§0 Scope).** State that (R) and (U), and the `r_sym` bound, need only `p≡1 (4)`. `p≡1 (8)` is used solely so
  that N is a negative cell with the `1 (4)` lift. (Optional but cheap, and it widens the result.)
* **F4 (§0 Label).** List the inputs actually used:
  * WINDSEMI §§19.1, 19.5–6: μ, the distance cuts, the pressure;
  * Bourgain–Gamburd, via MINWIND §8.1;
  * the UNWIND Dec 28 erratum;
  * `scripts/z120_unwind_pressure.py`.

  Drop MINWIND §5 if it is unused; I found no use of it. Say explicitly that §5 extends UNWIND §4 below its displayed
  `δ≥4/5` hypothesis, and that this extension is reviewed here only as parameter bookkeeping.
* **F5 (§5, second paragraph; stale wording).** "the last cut before its anchor median … first cut after the median"
  reintroduces the wording the UNWIND erratum and REVIEW_UNWIND_OPUS fix 4 replaced. Use: "while the side selected by
  (2) at J_i (minority of retained J_i-anchors) is the low side; one switch per hierarchy index".
* **F6 (§4 Reverse leg, last sentence; under-justified).** Replace "no common edge can be in them since the two
  required orientations there are incompatible" with the concrete check. In y, the vertical f slit `Re f=k` joins
  `z/U` to `(K−kz)/(z−kU)`. These columns have determinant `−p`, and `0<|z−kU|<p` for `k≪T`, so the slit is never a y
  slit. Every crossing on the leg is therefore private.
* **F7 (§0 screen F2; opaque).** "the symmetric pair `(1,9,62)` and its reverse works for 4 only" is not decodable
  from the note: there is no definition or pointer. Define the triple and cite where it is checked, or drop it.
* **F8 (§5 "for an absolute C"; precision).** The bound is `C_{ξ,δ,η}p^{3ξ+(1−α)/4}=o(p^{31/368})`. Say "for all
  sufficiently large p, with constants depending on the fixed construction". "Absolute" is misleading next to an
  ineffective Siegel input.

Optional:
* (3) can be doubled by counting both tapes, as in REDUCE (2).
* §3 could state that c depends on η (Burgess saving of order η²) and that this is harmless.

## 4. Triage and STATUS

* **Triage:** RECORD in a restricted relaxation (the symmetric odd minimum through a cell, and `r_sym`). It is not an
  improvement of the unrestricted odd-θ `1/23` (`31/368>16/368`). One cross-lab review is now present (this file),
  which meets the AGENTS §3 gate for a non-published-record item.
* **STATUS:** under the "strong number theorist" test this is marginal. Do **not** add a row. If REDUCE is promoted
  too, add one clause to the §1B odd-θ row covering both:
  * symmetric odd returns: unconditionally `r_sym≪p^{31/368}`, through all but `<p^{1/4}` of the cells with
    `U≍p^{1/4+η}` (FREEFORM §§3–5, rel. Burgess, Siegel and the UNWIND inputs);
  * `≪p^{1/23}` through prescribed polylog-diagonal cells (REDUCE; such cells exist rel. Dirichlet GRH);
  * ineffective, and not `II₁`.

  Otherwise a WAVES line suffices. FRONTIER §6: the amplification idea could merge with REDUCE's line (same root:
  skew Fricke cell, then backward bounded-digit anchors, then the UNWIND/FLOW transfer).

## 5. Coverage and what was not checked

**Checked:**
* §§1–3 line by line, with the symbolic identities, congruences and analytic estimates re-derived.
* The §4 leg geometry, the lattice computation and the label-coincidence lemma, by hand and with the replay above.
* §5 exponent arithmetic, the pressure replay, the use of the cut with many terminals, and the small-A bookkeeping
  in UNWIND §§1–4.

**Not checked:**
* No re-audit of UNWIND §§1–3 (narrow-strip discount, cusp transport, hierarchy) or of MINWIND §8.1–3 (core retention,
  Bourgain–Gamburd input). These were taken as stated in their reviewed scope.
* THREE §8's decomposition of symmetric returns as `JJ*`, taken as stated.
* No computation of any actual `r_M` or `r_N` (no dual-graph search). In particular no numerical evidence that the
  exceptional set is small at accessible p. The result is asymptotic and ineffective, so this is expected.
* The MINWIND-style limit arguments for conditions 2–3 were checked for correct transposition (vertical versus
  horizontal rows, shift orbits), not re-proved.
* External priority: not checked.

Replay commands used (ulimit-bounded, each under 15 s, one process): sympy identity and congruence script, label
collision script (`/tmp`, not committed), and
`ulimit -v 900000; timeout 90 uv run --offline --no-project python -B scripts/z120_unwind_pressure.py`.
