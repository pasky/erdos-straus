# REVIEW_ORDER_OPUSB — hostile cross-model review of `notes/z127/ORDER.md`

Reviewer: Claude Opus (side agent z127-rorderb), independent of the Astra author.
Reviewed pin: `17595a827` (diff `446540a69..17595a827`, note only: the lane added **no** scripts or data).
Read via `git show 17595a827:notes/z127/ORDER.md`. Priority: §§2–4. §1 is audited separately; here it got only a finite spot check.

**Verdict: ACCEPT-WITH-FIXES.** I found no mathematical error in §§2–4. Every main deduction checks by hand, and every
exact finite test I could build agrees with the sharpest claims, including the §4 fold theorem at several windings. The
fixes concern the §0 summary (it omits §4), one unstated nonemptiness step in the §3 count, an ambiguous "symmetric",
and some small rigour and notation points. **No CLAIMED proof of ES or Type II.** The scope is correct: these are
structural facts about least-J minimizers at one prime, and nothing forces winding one.
Triage **NULL (structural)** agreed. STATUS delta **none** agreed.

---

## 1. Coverage

**By hand, line by line:**

* §2 distance formula: `cosh d=(v+u)/(v−u)=ad+bc=1+8pJ`. I rederived the common perpendicular.
* §2 identification of J with endpoint determinants. Because the axes are Farey edges the denominators are 1, so
  `cosh D−1=2|det(0-ends)||det(∞-ends)|`.
* The Plücker/Ptolemy step for (2), in all four endpoint choices, and the alternating additive identity.
* The algebra of (3): `Δ(ad)=uw·ab+vz·cd+vw(ad+bc)` and `(ad+bc)/√(abcd)=2coth D`.
* The sign lemma `uw,vz>0, vw<−1`, in both "which remainder ends A" cases.
* Suffix lemma ⇒ distinct, noncrossing, non-nested axes in at most four colour blocks.
* Outerplanar cycle argument and the DIAMOND §7 interface for the four-cycle.
* §3, all steps: no interior α encounter; tangency ⇒ coincidence; before-sector at slits and vertices; same-sheet
  splice contradiction; middle exchange; order reversal; triple points; nested self-pairs; the δ counter; the
  order-preserving involution for star and ρ; ρ fixed points (private slit, slit crossing, open tile ⇒ common omitted
  edge).
* §4, by hand:
  * the reflection matrices: trace zero gives (5), and the mirror endpoints are `(l±1/√p)/m`, recomputed;
  * colour parity, white ⇔ `l` even and `m` odd, black ⇔ `l` odd and `2m|pl²−1`;
  * separation ⇔ (4), including the need for `l≥1`;
  * T normalizes Γ (`HgH⁻¹=[d,c/p;pb,a]`), and `HUH⁻¹≡S mod 2`, which gives the commutation modulo Θ;
  * the CURL angle is invariant under `M↦[M₁₁,−M₂₁;−M₁₂,M₂₂]` and under S-conjugation. Edge increments lie in `(0,π)`,
    so they are determined by the endpoint values;
  * black mirrors are disjoint by torsion-freeness, the double fold is `R₁R₂X`, and the products of the coset
    classes check out;
  * the white chamber tree, simple transitivity, and the "at most two edges, exchanged by T" step;
  * the τ-fixed-chart paragraph (`(fg⁻¹H)²=pI`, and `fg⁻¹∈Γ₀(p)` from integrality of the H-conjugate).

**By reading only (interfaces, not re-audited):**

* EISEN §13: exactly two common omitted-edge classes α, β (hexagon), and U/W₄.
* The SWITCH §2 portal lemma.
* CURL §1: strict angle and the period identification.
* SPLICE (1).
* DIAMOND §7.
* MINWIND §5.
* The black single-hit price formula ("concatenate the leg with its U image, divide by two").
* Standard reflection-group facts (chambers form a tree; simple transitivity).

**Not checked:**

* §1 proof (separate audit).
* Any instance with least odd winding `r>1`. None is known: every prime tested has `r=1`, so the §3 counting claims
  were exercised only in their degenerate `r=1` form ("no crossings at all").
* Black single-hit legs, numerically.
* The geometric arc realization at slit vertices, numerically.
* Priority.

## 2. Independent replays (exact integer arithmetic; Python stdlib + one small C helper)

All runs used `uv run --offline --no-project`, `ulimit -v 2–3·10⁶`, `timeout`, and one process. The scratch directory
came from `mktemp -d` (`/tmp/orderrev.*`); it was not committed, per instructions. Every run took under 45 s.

**Engine.** Complete enumeration of all paired-positive returns with `J≤Jmax` at a prime p.

* Write `X=[a,b;c,d]` with positive entries. Then `b=2j`, `c=2pk`, `J=jk`, and `a` runs over the divisors of `1+4pJ`.
* Take the SL₂ lift with diagonal entries `≡1 mod 4`, and put `G=HFH⁻¹=[d,c/p;pb,a]`.
* Reduce each of F and G to a word in A and B by the ping-pong regions of the base quadrangle (exact integer tests).
* Keep the pair if both words are positive, start and end in A, and contain B. Then `ν` is the total number of
  switches divided by 4.
* The enumeration is complete in J, so the minimum J found at each ν is the true minimum.
* Hits of (4) come from an `__int128` C loop over `m≤2cd/√p+2`, testing `l∈{⌊mb/d⌋,⌊mb/d⌋+1}` exactly with the colour
  divisibility.

| test | primes, bound | result |
|---|---|---|
| **§4 white fold:** `X′=g·HXH⁻¹`, `g=[a₀,l;−pl,m]`, is a positive return with the same ν and strictly smaller J | 13,17,29 (J≤400); 37,41,53,61,73 (J≤300); 808 returns, all ν present | **202/202** white hits OK |
| **§4 black double fold:** `X′=g₁(Hg₂H⁻¹)X`, outer mirror first; same ν, smaller J; black mirrors nested (disjoint) | same | **106/106** pairs OK, 0 crossing black mirrors |
| **§4 at a ν-minimum of J:** no white hit, at most one black hit | same; 176 minimizers over all ν with a return | **0 violations** |
| **§4 white orbit:** white descent with three hit-selection rules (outermost, innermost, middle) ends at the same return, up to τ | same; 194 starting returns with white hits | **0 disagreements** |
| **§4 last paragraph:** at every formal cut with a τ-fixed chart (`g⁻¹Hf=f⁻¹Hg`), the swap `(f·G_suffix, g·F_suffix)` | 13–53, J≤300 | ν always preserved. On white-minimal returns, **650/650** genuine swaps strictly raise J. Identical-tape cuts give equal J (1,548) |
| **§2 at `r=1`:** combinations IV are r-returns; suffix/prefix lemma; distinct endpoints; each axis cyclically adjacent (non-nested); at most 4 colour blocks; law (2), its `1+4pJ` form and the D-sum; forest of global-min-J edges (union–find cycle test) | 13,…,97 (10 primes); 21,620 charts, 4,116 with two or more arms on one side, 2,584 min-J edges, 56 non-alternating quads | **0 failures** |
| **§2 geometry stressed at ν=3** (not the odd minimum, so the combination step is not claimed): suffix lemma, endpoints, blocks, law (2) | 13,17,29,37 | 5,860 non-alternating quads, **0 law failures**; 224 alternating quads; **0 suffix failures** even here |
| **§3 at `r=1`:** downstairs crossings via all `θ=w₁w₂⁻¹∈Θ` over f-prefix pairs, then the exact intersection of the arcs `|z|=√(ab/cd)` in 80-digit Decimal; sheet `=(θ₂₂/p)` | 13–37 (J≤400), 41–73 (J≤300) | **no crossing and no self-crossing involving any least-J arc.** The detector does fire: 12 same-sheet crossings among non-least winding-one arcs, and 16 opposite-sheet crossings plus about 160 same-sheet ones at ν=3, p=13,17 |
| **§1 spot check:** repeated exact charts on one return are coordinatewise ordered; at `ν=r=1` only the base/end pair repeats (opposite sheet) | 13–41, J≤300, 400 returns | 866 repeated pairs, **all ordered**. Projective chart equality always implies exact equality. 0 same-sheet repeats at ν=1 |

These are EVIDENCE for the proved statements, not a substitute for the proofs. The §3 replay is weak because `r=1`
everywhere. The §4 replay is the strongest one: it tests the actual mechanism (fold ⇒ same winding, smaller J) at
windings 1–15.

## 3. Substance: point-by-point challenges

**§2: geometric disjointness.**

* The suffix lemma is the load-bearing step. A nonempty `w=f_Kf_I⁻¹∈Θ` makes the actual f tape visit a projected O
  tile. The portal lemma then retimes this to an internal O visit, which odd minimality excludes. The "at the end" case
  is `f_I` empty and `w=F_K`; it is excluded because then `χ(w)=χ(F_K)=−1`, the opposite sheet.
* One consequence is worth stating, and is only implicit in "Ignore a starting or finishing chart…". An empty incoming
  f-prefix is a suffix of every other incoming f-prefix. Such a chart therefore has exactly one incoming arm. This is
  why the problematic case `A_I=α`, with endpoints at the cusps 0 and ∞ of Q, never coexists with other incoming axes
  (**fix F5**).
* The divergence argument is correct: the two entrance sides `[−1,0]` and `[1,∞]` of Q have disjoint closed intervals.
* Non-nesting holds. An axis lying beyond a slit has its exterior half-plane inside the half-plane beyond that slit.
  The replay confirms that each axis's endpoints are cyclically adjacent.
* Mixed pairs have endpoints `0<b/d<a/c<∞` because the entries are strictly positive. Correct.

**(2) and (3).**

* Both are correct.
* The product law follows from `J_ij∝|det(a_i⁰,b_j⁰)||det(a_i^∞,b_j^∞)|` together with Ptolemy on four points in
  cyclic order. I verified this.
* The sign lemma in (3) holds for either placement of the A-ending remainder. The phrase "likewise on inversion" covers
  this, tersely.
* "Thresholds … fixed before inspecting the opposite arms" is vague but harmless.

**Forest.**

* Correct. A crossing pair of chords forces a non-alternating 4-pattern, so by (2) one cross combination has
  `J<J_min`, a contradiction.
* A cycle in a non-crossing chord graph is in convex position. Restricting the colour pattern to a subset cannot
  create blocks. So the cycle length is at most 4, and DIAMOND §7 kills the 4-cycle. Its hypotheses hold: same signed
  chart, `I≠K`, `V≠W`, all four at the global odd minimum, one common J.

**§3: uncrossing.**

* The mechanism is sound: splice or middle-exchange, odd-sum parity, then a strict bend. Lifting is handled correctly.
  At the second crossing the continuation is re-lifted by the appropriate Θ element, since two lifts in ℍ meet only
  once. The text leaves this implicit, but it is valid.
* **Gap (fix F3).** The count `δ∈[2−r,r−2]` needs both single-crossing outputs to be **nonempty**, since `r−δ=0` is
  even. The text asserts "positive even" without argument. A valid argument exists:
  * an empty output means the crossing point lies both in the initial O cell of one arc and in the final O cell of the
    other;
  * in the base cell, departures leave α into `Re z>0` (the first f letter is A, across `[0,1]`);
  * arrivals enter from `Re z<0` (the last letter is A, entering across `A⁻¹[0,1]=[−1,0]`);
  * α separates the two half-cells, and interior points of the arcs avoid α.

  Add this sentence.
* **Transversality (fix F4).** The note uses without comment that arcs never run along a slit and never meet a cusp.
  This holds: the arc's geodesic has ideal endpoints `±√(ab/(cd))`, and `ab·cd=ad·bc=N(N−1)` with `N=1+4pJ>1` is
  never a square, so the endpoints are irrational. This makes every slit contact a transverse crossing, which the
  before-sector argument and the slit-crossing case in the §4 fold need. One line suffices.
* The order-reversal, nesting and δ-monotonicity arguments are correct. In particular, the circuit
  `ℓ₁[P,Q]·ℓ₂[Q,P]` is directed, and it is nonempty by the one-cell argument. The order-preserving map
  `(t,u)↦(D−u,D−t)` correctly pins every crossing to a σ-fixed point.
* Star: the half-turn differential is −1. Hence the image tangent equals the original tangent, and the contact is
  non-transverse, so coincident. Correct.
* ρ fixed points lie only on common omitted edges or common slits. The arcs avoid common slits, so only β remains. It
  is met at most once, by the portal lemma and convexity. Correct.
* **Ambiguity (fix F2).** "Symmetric" in §0 and in §3 item 3 is proved for **star**-symmetric arcs. For
  **ρ**-symmetric arcs the midpoint is ρ-fixed, hence lies on β. A self-crossing would then add two more β encounters,
  so ρ-symmetric arcs are simple too, but the note does not say this. State which symmetry is meant, or add the
  one-line ρ case. "No asymmetric minimizer crosses its star" should read "no star-asymmetric least-J odd minimizer".

**§4: mirror folding.**

* I verified the following:
  * the reflection classification `R=[a₀,l;−pl,m]H`, `a₀m=1−pl²`, which is complete since `l=0` gives T;
  * the endpoints; α meets only T's mirror, which is concentric with every arc `|z|=s`, so it is never an interior hit;
  * colour ⇔ coset;
  * separation ⇔ (4) with `l,m≥1`;
  * the redundant bound;
  * the directed fold at open-cell points and at slit vertices. At an f-slit point, `R(s)` is a g slit through the
    same point, so the original arc already passes through a crossing vertex, and the sectors match.
* The winding preservation via the CURL angle is correct, because the chart action of Θ is trivial and those of T and
  U fix θ. The replay confirms this decisively: 202 white folds and 106 black double folds, all ν-preserving, all
  strictly decreasing J.
* The white-orbit uniqueness holds. Changing the target chamber composes with the edge's own mirror, and changing the
  source chamber composes with T. The three-strategy descent agrees on all 194 orbits.
* **Wording (fix F9).** "The white rule has a converse in its whole reflection orbit" should be stated as a theorem:
  in the W-orbit, the J-minimum is attained exactly at the white-hit-free edges, which are unique up to T, and every
  other orbit element has strictly larger J.
* The final paragraph (τ-fixed-chart swaps strictly raise J at white minima unless a side has identical tapes) is
  correct. It is replayed on 650 genuine instances.
* The black single-hit leg price is by reading only. Note that the fold theorem itself never needs a single black
  hit to produce a return.

**Falsifier screens.** F1–F4 are adequate for §§1–3.

* §4 holds at **every** winding and never uses the character. The fold mechanism (reflections `gT`, `g∈Γ₀(n)`)
  plausibly survives at composite levels, so it cannot by itself discriminate 4545. This is harmless, because folding
  preserves winding.
* A one-line F3 entry for §4 would close the screen (**fix F7**, optional).

## 4. Form

* **F1 (required).** The §0 Result summarizes §§1–3 only. The §4 fold theorem is absent, although it is the note's
  most robust and most general statement (any winding ν; no white hit and at most one black hit at a ν-minimum of J;
  unique white-minimal representative). So is the four-product law (2). Add them to the Result and the Scope.
* **F1b (required).** The Label omits sources used in the text:
  * TIES §1 for the symmetries τ, ρ and star (§3);
  * MINWIND §§5–6 (§3 alternative, §4 comparison);
  * EISEN §13 specifically for U/W₄ and the β class in §4. "the two portals" is listed, but §4's use of the coset
    group Γ should be named.
* **F6 (optional).** Overloaded symbols:
  * D is used for `diag(p,1)` (upstream), for `D(J)`, and for arc length (§3);
  * u, v are used for the §1 ratios, the §2/§4 endpoints, and the entries of L in (3);
  * J here is a scalar, but `J=[0,1;1,0]` in TIES and TILT. The note avoids this by writing E, but the clash with the
    cited notes deserves a sentence.
* **F8 (optional).** The lane shipped no replay. Everything is labelled PROVED, so this is not required, but a small
  exact replay of the §4 fold (`X′=g·HXH⁻¹` is again a return) would be cheap and would protect against sign slips.
  The construction in §2 above can be copied.
* Review line: update it to cite this review.

## 5. Required fixes, by location

1. **§0 Result/Scope (F1):** add §4 (the fold theorem at any fixed winding, white-orbit uniqueness) and (2).
   **§0 Label (F1b):** add TIES §1 and MINWIND §§5–6, and name EISEN §13's U/Γ use in §4.
2. **§3, count paragraph (F3):** prove nonemptiness of the single-crossing outputs. α separates departures
   (`Re>0`) from arrivals (`Re<0`) in the O cell, so `δ≠±r`.
3. **§0 and §3 item 3 (F2):** specify star-symmetric, and add or scope the ρ-symmetric case (simple, by the
   midpoint-on-β argument).
4. **§3 opening / §2 arc paragraph (F4):** arcs are transverse to all slits and avoid cusps, since their ideal
   endpoints `±√(ab/cd)` are irrational (`N(N−1)` is not a square).
5. **§2, "Ignore a starting or finishing chart…" (F5):** state that the suffix lemma forces a unique arm when one
   f-prefix or f-suffix is empty.
6. **§4 "White orbit" (F9):** restate the "converse" as a precise uniqueness-and-strictness statement.

Optional: F6 (notation), F7 (§4 screen line), F8 (replay script).

## 6. Bottom line

These are structural results only, scoped correctly, with nothing toward Type II at a prime with `r>1`. §§2–4 are
correct as far as I can check by hand and by exact finite replay. The §3 counting statements are untested beyond
`r=1`, because no prime with `r>1` is known. Triage NULL (structural); STATUS delta none. **ACCEPT-WITH-FIXES.**
