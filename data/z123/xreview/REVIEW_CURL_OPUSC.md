# REVIEW_CURL_OPUSC — independent hostile review of CURL round 2 (§§6–10)

Reviewer: Claude Opus (cross-lab; the author lane is Astra). Objects: `notes/z123/CURL.md` at **`f86063a4f`** (§§6–9, the §0
edits) and at **`27ca23dc2`** (adds §10, the routing lemma). The final verdict is on `27ca23dc2`. In both diffs
(`b59c1d8ad..f86063a4f` and `f86063a4f..27ca23dc2`) the only lane file touched is the note; there are no scripts or data.
I take §§1–5 as accepted in round 1 (`REVIEW_CURL_OPUS.md`, commit `80d659b04`). I checked them here only where round 2
uses them. RAMIFY §§1–2 is used as reviewed at `47521c663` (`REVIEW_RAMIFY_OPUS.md`).

**Verdict: ACCEPT-WITH-FIXES.** I found no mathematical error in a main deduction of §§6–10. The fixes concern
form, conventions and missing citations. The independent replays (§3 below) agree with every claim they test. There is
no CLAIMED proof of ES and none is implied. Triage: **BARRIER-SCOPED** for §§8–9 (one FRONTIER §6 line), and
**NULL for ES** for the rest. STATUS delta: **none** (correct as written).

## 1. What round 2 proves, restated

* **§6.** Mark a dual edge when the other tape's traverse of that segment joins two opposite sides. Under this marking
  every nontrivial component is a cycle of compact cells, and a saddle is isolated exactly when it is an octagon.
* **§7.** Let `H=log(|J|/√p)`. On every §6 component, the number of zeros of `d log J` equals the number of saddles. No
  zeros lie on unmarked edges or at crossings. Each octagon has exactly one simple zero.
* **§8.** Suppose a degree-one O-return visits an octagon. Then `p=4hUV−U−V` with `hV/2≤U≤2hV` and `0≤2hV−U≤3V`. This
  is a balanced (★) with `C=h` (FRONTIER §2.1).
* **§9.** Primes satisfying (7) have density 0. So for almost all `p≡1 (4)`, no one-turn return visits an octagon.
* **§10.** Every nonempty directed O-return can be retimed through an explicit pure saddle
  `L(u)=[a,−2j;2u,1]`, with `j=round(p/(4u+2))` and `(2u−1)²<p`, or through its tape exchange. The same holds at the
  terminal end. There are O(√p) such gates.

## 2. Line-by-line audit

### §6 (component theorem): correct
* **Noncompact cells.**
  * The widths at a cusp are in ratio p because the two lifts of each cusp have widths 1 and p.
  * The wider strip is the degree-one tile, which is exceptional. Its verticals are common slits, so the narrow fan is
    aligned on the integers.
  * Bottom endpoints lie on the half-integer grid (p is odd), so the bottom arcs cannot interleave.
  * The two kinds of edge are a narrow vertical running to the cusp, and a wide arc joining two narrow verticals. The two
    narrow verticals are *adjacent* sides: in Q, x=±1 share ∞ and the opposite pairs are {(−1,0),(1,∞)} and
    {(0,1),(∞,−1)}. So neither kind of edge is marked.
  * I checked this by hand.
* **Compact cells.**
  * Sides alternate between the two tapes and number 4, 6 or 8. The cyclic order of a tile's sides is the same in the
    cell as in the tile, because both are convex.
  * Octagon: no marks, and k=2 by direct sign reading.
  * Hexagon: of the three sides from each tile, exactly one pair is opposite, so there are exactly two marks.
  * Quadrangle: the "no plus-sign crossing" argument is correct. b₁ and b₁′ have one end in each of the arcs beyond a₁
    and a₁′. This forces b₂ beyond a₁′ and b₂′ beyond a₁. Then the common perpendicular of b₂ and b₂′ is longer than
    d(a₁,a₁′). This contradicts congruence, since z↦(z−1)/(z+1) rotates Q, so both opposite pairs are at the same
    distance.
* **Consistency.** A mark is a property of the segment, because both incident cells see the same opposite tile.

### §7 (localized index): correct
I rederived the argument with explicit conventions.
* **The reference field.** Orient each cell boundary counterclockwise. Put N_e=+T_e on incoming edges and −T_e on
  outgoing ones. This N_e depends only on the slit. On f slits it is the direction of ∇u_f: on x=1 the field u_y>0
  points up, which is +T for this incoming B-side. On g slits it is the direction of −∇u_g, because the g arrows are
  reversed (B-out x=−1 is incoming, T points down, ∇u points up).
* **Its degree.** A short turn at a corner with a sign change is ε−π. This gives degree 2π(1−k)/2π.
* **At the vertices.** ∇H=α N_f+β N_g with α,β>0, so it lies in the short arc.
* **On unmarked edges.** ∇u_f is tangent. ∇u_g has a nonzero normal component by the single-tape lemma applied to the
  one traverse. The lemma's strictness needs only that the ends lie strictly beyond the two crossed sides, which
  transversality gives for rational-ended slits. So ∇H is never ±N_e.
* **Marked edges.** Their contributions cancel in pairs because N_e is cell-independent.
* **Global count.** 2g=p−3, and the two simple poles are taken from EISEN §5 (not rechecked). So no zeros remain at
  cusps or in noncompact cells.
* **The lifted polygon embeds in Y.** A deck element preserving the cell fixes its Γ(2) tile, so it is ±1. The note
  does not say this, but it is needed for the per-cell count.

### §8 (octagon forces balanced ★): every inequality checked by hand
* **Setup.**
  * Interlacing gives `ad>0,us>0`, using `det=ad+4us=p`.
  * The lift at the cell is θ∈(0,π).
  * By §3 the prefix has at most two runs, and an empty tape would give s=0.
* **Turned case.**
  * I recomputed the four images. Note M(−1)=(2s−E)/(Q+2u).
  * I rederived the interlacing conditions `Q,E>2max(u,s)` and `|Q−E|<2(u+s)`. The case Q<2s is excluded by
    Q>2min(u,s), which holds for both j=0 and j≥1.
  * I rederived the reflected (5) data `w=lE−u` and `y=kE−s`, the identity `wy=u(s+iE)` and (9).
  * From `(2k−1)(2l−1)<4` the cases (1,2) and (2,1) are excluded exactly as written.
  * In case (1,1), I verified the identity `EQ+4su=4hUV−U−V` with h=i+1, U=s+iu, V=u, and all three (7) inequalities.
    They hold with slack: in fact 2hV−U>V.
* **Pure case.**
  * The images give `a<2min(u,s)` and `2|u−s|≤a−1`, using parity.
  * EISEN Thm 6.1 gives u′=kb and s′=ma, so `E′=4u′s′−p=(a+b)/d`, which is the note's `E′=(A+B)/d₀`.
  * The exclusions of the "both increase" and "+2" cases are correct, and so are the exclusions d₀=1 and k=1, using
    `u′≤2s`.
  * The result is exactly (★) with `2s−V<U≤2s`.
* **409** is a (★)-zero prime, so (7) fails there immediately. Say so (fix F4).

### §9 (density 0): correct
* **Fixed h.**
  * `4hp+1=(4hU−1)(4hV−1)` holds.
  * Both factors are ≍_h √X, and both are coprime to 4h.
  * The Turán–Kubilius-type bounds for ω(4hp+1) over primes are standard. So is the bound for ω(m) over integers.
  * Exceptional factors are handled by Brun–Titchmarsh plus Cauchy with the second moment of m/φ(m), giving Σ1/φ(m)=o(1).
  * If both factors are typical, their gcd has ≥0.4 log log X primes ℓ with ℓ²|4hp+1. Markov's inequality then makes
    these primes rare.
* **Tail.**
  * The bound "range O(X/h)" is right *because* `0≤2hV−U≤3V` leaves O(V) values of U. I first misread this as
    O(hV). With O(hV) the h-sum would diverge like log log X. Make this step explicit (fix F5).
  * The bound Σ_V q/φ(q) ≪ √X/h + log X is correct for h≤log²X.
* **Strength.** The method gives a decay of only roughly (log log X)^{−1}-type, not a quantitative rate. That is fine
  for "almost all".

### §10 (routing lemma): correct
* **j and a.**
  * A rounding tie would force `p=(2u+1)(2j+1)`.
  * j≥u−1 follows from `(2u−1)²/(4u+2)>u−3/2`.
  * The bounds on a follow from rounding. At j=u−1, a=p−(2u−1)²+1>1, so a≥3 by parity.
* **Positions of the images.** I checked both "second in (−1,1)" and "last in (1,∞)".
* **Saddle type.**
  * For u≥j and a<2j the cell is an octagon.
  * For a>2u and for 2j<a<2u the cyclic orders are as written.
  * I recomputed the contributing sides and the signs, with g arrows reversed. They are +−−+−− and +−++−−, so k=2 in
    each case. Without the g reversal the first pattern would have k=1, so the convention matters (fix F2).
* **Routing.**
  * In w=1/z, A acts as w↦w+2. The first B slit is therefore over [2u−1,2u] on f and [p/(2s),p/(2s−1)] on g. Both
    half-disks contain the terminal lift by the tree property.
  * This gives `(2u−1)(2s−1)<p<4us`, hence j≤s.
  * The piecewise-geodesic retiming is as in §1.
* **Consistency with §8.** When `a<2min(u,j)`, the gate L(u) of a degree-one return is an octagon, and then §8 forces
  balanced (★). The data agree (below).

## 3. Independent replays

These are my own scripts, kept in `/tmp` and not committed. They ran under uv with `ulimit -v 3e6` and timeouts; the
total wall time was about 8 minutes.
* **Exact cell enumeration (§6).** BFS over M=Y⁻¹DX with open overlap (Klein-model clipping) at p=13, 29, 41, 61, 101
  and 409.
  * Saddles = p−3 exactly, all of them compact.
  * The compact cell types are (sides,k,marks) ∈ {(4,1,0),(4,1,2),(6,1,2),(6,2,2),(8,2,0)}.
  * Marks are reciprocal, and every marked cell has degree 2, so the components are cycles. At 409 there are 74 cycles.
  * One caveat: common-slit sides (the tree boundaries) must *not* be counted as dual edges. Counting them gives 4
    spurious noncompact "saddles". The note's Z convention handles this, but §6 should say so (fix F3).
* **Analytic count (§7).** I counted the zeros of G′(w)=d/dw[2log θ₃(M⁻¹w)−2log θ₃(w)−log(a−cw)] by the argument
  principle on each compact polygon (mpmath, 30 digits).
  * At p=13 and p=29, over all 50 and 250 compact cells, the total is p−3. Every cell has exactly k−1 zeros: the
    octagons and the (6,2,2) hexagons one each, all other cells none.
  * At 41 and 61, each of the 10 octagons has one zero.
  * At these primes the per-cell equality is stronger than the per-component claim. The note need not claim it.
* **Degree-one returns (§§8, 10).** I enumerated all 2 144 degree-one returns from EISEN Thm 6.1 tuples at the 95
  primes p≡1 (4) up to 1200, including 409. I checked the closure D X=Y D, and enumerated every cell visited on some
  monotone retiming.
  * Octagon visits occur only at primes having a (7) solution. There are no violations at all; at 409 there are no
    octagon visits.
  * The L(u) gate is visited on **every** return, and `(2u−1)(2s−1)<p<4us` always holds.
  * 27 of the 95 primes visit an octagon, and 29 have a (7) solution.

**Not checked:**
* EISEN §5 (pole count), §8 (cusp widths, private/common slits), MINWIND and WINDSEMI.
* RAMIFY §§1–2 beyond its own review.
* The numerics of §7 beyond p=29 for all cells, and beyond 61 for octagons.
* No numerics for §9; it was checked by hand.
* The §8 turned/pure split was not replayed separately: only its conclusion was tested.
* §§1–5 were not reproved.

## 4. Required fixes (by location)

* **F1 (§0, required).** Result, Label and Triage do not mention §10, which was added at `27ca23dc2`. Add the routing
  lemma, labelled PROVED rel. §§1–3 and 6. Update `Review:` to cite this file.
* **F2 (§7, §10).**
  * State the orientation convention once: N_e=+T_e on incoming sides under counterclockwise orientation, and the g
    arrows reversed. It is used in the degree 1−k and in the §10 sign strings, and it decides k there.
  * State that the lifted cell embeds in Y.
* **F3 (§6).**
  * Say that common-slit sides are boundary of Z, not dual edges, both in "Noncompact cells are not saddles" and in k.
  * Say that the cycles are cycles of a multigraph.
* **F4 (§8).**
  * Cite the reflect-and-reverse symmetry explicitly (as used in §5).
  * Cite EISEN Thm 6.1's u′=kb and s′=ma for E′.
  * Note that (7) is (★) with C=h, so the 409 example is immediate from the (★)-zero list.
* **F5 (§9).**
  * Make explicit that the O(X/h) range uses 2hV−U≤3V.
  * Optional: Brun–Titchmarsh plus Siegel–Walfisz suffice in place of Bombieri–Vinogradov at moduli ≤X^{0.2}.
* **F6 (§10).**
  * Write "a≥3 by parity" at j=u−1.
  * Add one sentence on why tape exchange swaps u and j while preserving the in/out incidences.

## 5. Triage

* §§6–7 are geometric structure (NULL/DATA for ES).
* §§8–9 are BARRIER-SCOPED: "one-turn returns through isolated saddles need balanced (★), a density-0 set". This is one
  FRONTIER §6 line, rooted in (★) rarity.
* §10 is a structural routing lemma with no ES consequence.
* No STATUS row changes.
