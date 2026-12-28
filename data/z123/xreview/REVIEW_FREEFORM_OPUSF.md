# REVIEW_FREEFORM_OPUSF — hostile cross-lab referee pass II on FREEFORM round two (§§6–11)

Reviewer: Claude Opus (side agent z123-rfreeformf), reviewing Astra work. Pins: `f6bac4fde:notes/z123/FREEFORM.md`;
the correction pin `23be3f5bf` (logistic-band ordering, plus R1 wording carried over from `ead6588c0`). Dependencies were read at the
pins I was given: `e30616671:notes/z123/REDUCE.md` §§7–10 (also §§1–6 for consistency), `82ff013d9:notes/z123/STRIP.md` §§0–5,
`UNWIND` §§0–5 incl. Dec 28 erratum, `MINWIND` §§8.1–8.2.

**Verdict: ACCEPT-WITH-FIXES at `23be3f5bf`** for §§6–11 as a scoped theorem on the odd θ-winding relaxation:
`ν_odd ≪_ε p^ε` at primes `p≡1 (4)`, and symmetric odd winding `≪_{ε,κ} p^ε` through each negative Fricke midpoint with
`min(U,K)≤p^(1/2−κ)`. It is PROVED relative to the cited inputs, ineffective, and **not ES, not winding one, and not a fixed or bounded
winding**. I found no genuine gap in the deduction chain after the `23be3f5bf` fix. The remaining fixes concern wording, labels and scope.
The two load-bearing inputs, REDUCE R2 §§7–9 and STRIP §§1–5, have `Review: none` in their own notes. I checked them only as far as
FREEFORM uses them (see Coverage). Triage: **RECORD**, conditional on recording that scope for those inputs.

## 1. What the argument actually does (the reviewer's reconstruction)

UNWIND's `p^{1/23}` came from the error `p^{1+ε}σ³` in its (2), with σ tied to p by `pσ⁴=A`. That error has two parts:
labels near two almost-coincident slit pairs, and narrow cells next to one pair. FREEFORM removes both and so can fix every weight
threshold `σ_i` and radius independently of p:

* **One pair (sandwiches).** STRIP pays medium sandwiches through a retained edge to an ordinary neighbour (STRIP §4) and
  deletes tiny ones with zero divergence. No population count is needed.
* **Two pairs (bad cells, within `r_i` of the finite rational list ℒ).** These cells are not counted. Instead, at each generic
  phase the actual flow is a permutation on active edges (REDUCE §9 balance plus a fixed port order). Near ℒ the ports and the
  pairing are frozen (REDUCE §§7–9), so a run of visits inside the outer neighbourhoods follows a finite partial permutation. A long
  run is therefore periodic, with conjugation dynamics `E→X⁻¹EX` (9):
  * hyperbolic X: the run lasts `O(log p)`, by the algebraic lower bound `p^{−O(1)}` on nonzero off-diagonals;
  * parabolic X: the run is cut at ordinary visits chosen uniformly among `≫n` candidates, so each break costs `O(1/n)=O(H)`.
* **Ordinary cells** (`J′`-compact, not a sandwich, outside `r_i`) satisfy `N_i(X)≪Q_{i+1}` (7), with no error term. In a comparison
  ball there is at most one aligned pair within a fixed tolerance, since a second pair would give an exact match in ℒ in the limit.
* **Distance.** With `H=p^{−3ξ}` and `Q_{i+1}≤p^ξQ_i`, (6) gives `V≪p^{4ξ}P`. The residual-distance level count of UNWIND §4/§5 then
  gives `O(p^{4ξ}log p)` per augmentation. The anchors only need to give `Q_0≫A`, so the old `4/5` anchor threshold is not needed.

I re-derived each of these steps by hand (§3 below). The conclusion is not self-contradictory:
* REDUCE (2) and FREEFORM (3) force `r_N≫√T` only at cells whose smaller diagonal is `≳p^{1/2}` (for N in (1) both diagonals are
  `≍K≍p^{3/4−η}`), and part 2 excludes exactly these cells.
* The sharp REDUCE (7) is a criterion for cost one, not a power lower bound at small K.

## 2. The ordering glitch (raised to the director, fixed at `23be3f5bf`) — remedy checked

At `f6bac4fde` §8 item 3, R depended on `σ_i` ("logistic tails `<σ_i/4`"). But J, J′, `K_{i+1}` and ℒ depend on R, and §7
"Constants so far" says the K's and ℒ are chosen **first**. This was circular: ℒ ← J′ ← R ← σ_i ← r_{i−1} ← 𝒞 ← ℒ. I flagged it
independently before the director's message arrived.

**Remedy at `23be3f5bf`: correct.**
* Take `R≥2log K_i+1`.
* A `K_i`-compact segment has a point where `|b₀|≤2log K_i≤R−1`.
* If its μ-interval runs past `+R`, it contains `[R−1,R]`. If it runs past `−R`, it contains `[−R,−R+1]`. By `F(−x)=1−F(x)` both
  have F-mass `c_i=F(R)−F(R−1)`. Since `μ≤1`, the band keeps at least `c_iμ`. If the interval does not run past either end, the band
  keeps all of μ. The terminal convention (heights 0 and 1) is the case that runs past an end.
* Holes are then chosen after `σ_i`, with total F′-mass `<c_iσ_i/2`. This gives `w≥c_iμ/2` on every edge tested by `Q_i`.
* STRIP (2) then gives `≥c_iμ/2−O(H)≫μ`, because `μ≥σ_i` is fixed.
* R now depends only on `K_i`, so the chain `K_0→R_0→D₁→J→J′→K_1→…→K_m→ℒ` comes before every σ, ρ, hole, L, θ and r. I checked
  that nothing else downstream needs R large in terms of σ. In particular:
  * STRIP's J depends only on `(K,J₀)` and fixed `Y₀,η`;
  * θ is chosen after the holes, as STRIP §4 requires (θ small relative to the component lengths of I);
  * J′ does not depend on θ or on the holes.

## 3. Line-by-line checks (all by hand; I found no counterexample)

**§6 (6) ⇒ §11 (13).**
* `|out−in|≪H(p^ξQ_i+P_i)≪p^{−2ξ}P_i`.
* `V≪(p^ξQ_i+P_i)p^{3ξ}≪p^{4ξ}P_i`, using `Q_i≪P_i`.
* `Q_i` is monotone in i (K up, σ and ρ down), so `Q_i≥Q_0≫A`.
* A ratio `≤p^ξ` exists for any `A≥1`, since `mξ>2`.

**§7 (7).**
* Retention outside `r_i`: MINWIND §8.1 cond. 2 tests `‖w⁻¹Zw‖<ρ` from `‖Z‖≥ρ` by adjoint growth. It is uniform in ρ, so it holds
  with `r_i`.
* One pair per ball, by the limit argument: three rational points fix C rationally up to scale. In the limit the label's marked
  point is `Γ(2)ZX⁻¹`-related to the matched C, which needs Γ(2) recentering (fix F2).
* Weak segments (`μ<σ_{i+1}`) lie on that pair, using UNWIND §1.1 with `σ_{i+1}` chosen after `r_i`.
* An ordinary cell is never between the lines, since that would make it a sandwich: the nearby lines are sides of its own
  quadrangles by separation in the compact, and the color-1 ends match.
* Comparisons from start labels outside `r_i` stay outside `ρ_{i+1}` (bounded steps, Γ(2)-invariant ℒ).

**§8.**
* Cycles are well defined. At generic u in the band, each cell has equal in- and out-counts: REDUCE §9 boundary tracing, with common
  slits and shared ideal vertices at `±log p`, outside the band. Each active edge appears once, so the cycles reproduce w exactly.
* Partial permutation:
  * forward, by port stability and item 4 separation;
  * backward, because the in-port determines the previous step and the pairing is a bijection;
  * the states of the period lie in 𝒞, because they were actually visited. This also makes the formal extrapolation legitimate.
* X is never elliptic (Γ(2) is torsion free) and never trivial (one-way letters).
* Protection limit: the limiting active point lies on a side of one quadrangle and in the open other one (REDUCE §8). A sandwich
  forces both real parts to be `O(θ)`. This is a contradiction, also at the other end of the edge.
* REDUCE type hypothesis: inherited by every left and right Γ(2) translate, since Γ(2) acts trivially on colors.

**§9.**
* Hyperbolic case:
  * `E=adj(L)N/√(dp)`, so √p times an eigenbasis off-diagonal is a fixed-field algebraic number with conjugates `O(√p)`, divided by a
    fixed constant. Its nonzero norm gives `|·|≥p^{−O(1)}`, hence the run has `O(log p)` periods.
  * Both entries zero ⇒ Z repeats ⇒ the same downstairs cell (Z is invariant under the deck change) ⇒ the run is a whole cycle.
* Parabolic case:
  * `B_j=B+j[B,V]−j²VBV` has degree at most 2. Being `O(L)` at `0,n/2,n` gives slope `O(L/n)` on `[−1,n+1]`.
  * The norm falls from `≥cL` to `O(r_i)`, so there are `≫n` indices in `[cL/3,cL/2]` before the first bad visit, and likewise after
    the last.
  * A degenerate constant `B_j` cannot occur, because it would contradict extrapolation.
  * A bad visit cannot lie within one period of a block end when `r_i<c²L`; this is implicit and harmless.
* Chosen endpoints are ordinary:
  * `2J≤J′` witness;
  * outer state ⇒ not a sandwich;
  * norm `≥cL/3>r_i`, with disjoint marked patches.
* Each cell has at most 8 incidences per phase, so the divergence is `O(1/n)=O(H)`.

**§10.**
* Every J-compact cell is ordinary, a sandwich or bad. Divergence occurs only at J-compact cells.
* Bad cells get no divergence. Their incident high crossings have `h≥h₀>H` by REDUCE item 2: escape phases `±log d²` are removed,
  and an `h_i→0` high pair at a bounded point has phase `→±log d²`. Protection also rules out tiny neighbours.
* (11) holds because the STRIP §4 payee neighbour is ordinary (protection radius `≥r_i`) and the payment edge is untouched by the taper.
* Volume:
  * every break is a mark (tiny cells retain nothing; deleted `h<H` arcs never end at bad cells);
  * a piece with no internal event is a single arc of length `≤O(1/H)`;
  * a piece whose internal events are all bad lies in one outer block (b-step windows), and a long block of this kind had its bad
    visits deleted.
* Pieces that enter X from outside cross the cut, so they total `≤P_i·O(1/H)`.

**§11.**
* Residual cuts:
  * a used edge cannot enter the cut set;
  * every unused outgoing tail sits at level exactly j;
  * at most k used edges leave, each with `w≤1`;
  * the unused out-mass is `≫P_i`.
* Binning: there is one minority switch per index. Before it, tails go to the low side of the last cut; after it, to the high side of
  the first cut. Each bin holds `≤p^{4ξ}` levels.
* Successive shortest paths bound the total cost, and averaging leaves `≫A` short paths.
* Prefix-freeness follows from incomparable prefixes with positive letters.
* Multiplicity: `p^{δ−4ξ−o(1)}≥p^{19/23}`, or `p^{2κ·19/23}` in part 2.

**Part 2 supplies (§4 re-used for one cell).**
* I re-derived the row-vector calculation for general T: second entry `=√T(−m+ny₀)/(ρ−y₀)+o(1)`. With `a=o(√p)` this gives
  `n(ρ−y₀)=o(√T)`, which contradicts bad approximation. It uses only `T→∞`.
* Check that `K≡3 (4)` at `p≡5 (8)`: `p+z²≡1 (4)` ⇒ `K≡3·1`. This is fine.

**Replay.** `timeout 90 uv run … scripts/z120_unwind_pressure.py` (from `f6bac4fde`, `ulimit -v 900000`) printed
`100310654874 100347285029`, matching UNWIND §4. This input is needed only for the `19/23` multiplicity, not for the subpower bound.

## 4. Required fixes (by location)

* **F1 (done, `23be3f5bf`)** §8 item 3: R depends on `K_i` only (§2 above). Add to §7 "Constants so far" one explicit
  order line: `K_0,R_0,D₁,J,J′,K_1,…,K_m, ℒ; then per stage σ_i,ρ_i, 𝒞₀,h₀,b,𝒞, holes, L, θ, r_i, σ_{i+1},ρ_{i+1}`.
* **F2** §7 "Finite center list": state that the "one recentering on g" is by a **level-two** matrix. This is possible because the
  image lies in compact parts of the truncated quadrangle. Otherwise the marked insertion "modulo left Γ(2)" does not literally
  cover the limits.
* **F3** §0 Round-2 paragraph:
  * spell out part 2's hypothesis `min(U,K)≤p^(1/2−κ)` and the `κ` dependence of the constants (now "any prescribed negative cell
    of §6");
  * list REDUCE §§7–9 and STRIP §§1–5 by pin, and state that both have **no review of their own**;
  * list Bourgain–Gamburd, Burgess/Siegel or Pollack (for existence of a cell in part 2), and the pressure script (multiplicity
    only).
* **F4** §6 Thm part 2, "the small prime of §3": §3 supplies `U≍p^{1/4+η}`, not a small prime. Say "a cell of §3 (or Pollack's
  `U≪p^{1/4+o(1)}`)".
* **F5** §§0–5 interlock: if round two holds, then every M in (1) (`U≤p^{1/4+η}<p^{1/2−κ}`) has `r_M≪p^ε`.
  * The round-one exception set `<p^{1/4}` and the exponent `31/368` are then superseded.
  * The descent becomes `r_N≫p^{1/8−ε}` vs `r_M≪p^ε` for **all** pairs at `p≡1 (8)`.
  * §0 should say round-one's upper bound is superseded and kept only as an independent weaker proof.
* **F6** §9: define the threshold for "short" explicitly: `n<1/(kH)` reference periods, i.e. block length `≤1/H`. Note that
  `O(log p)<1/H` makes every hyperbolic block short for large p.
* **F7** Notation: H (§1 scale vs §6 cutoff) and A (generator vs count) are each reused. The note flags this, but a rename would
  help reviewers.

None of F2–F7 changes a mathematical conclusion.

## 5. Scope, labels, triage

* **Correct scope:**
  * an ineffective `p^ε` bound for the minimum odd θ-winding of based paired-positive returns at all primes `p≡1 (4)`, for every
    fixed ε;
  * a symmetric version through prescribed negative midpoints with `min(U,K)≤p^{1/2−κ}`;
  * `≫p^{19/23}` prefix-free g words at a common odd winding.
* **Not claimed, and not implied:**
  * any fixed or bounded winding, let alone winding one;
  * Type II, ES or eventual ES;
  * any identification of the true growth order;
  * any effective constant.

  As ξ→0 the constants of the hierarchy are uncontrolled, so no limiting argument to O(1) follows. The F1–F4 screens are unaffected
  (prime-level geometry, signed cover, no ★).
* **Label:** "PROVED rel. EISEN, MINWIND §8 (Bourgain–Gamburd), UNWIND §§1–3, REDUCE §§7–9, STRIP §§1–5, THREE §8". Make explicit
  that the last two are unreviewed except by this review in scope.
* **Triage:** RECORD (it replaces UNWIND's `1/23` in the odd-winding row, with the scope above). The size of the jump from `1/23` to
  subpower is a reason for caution. I recommend an independent hostile audit of REDUCE R2 §8 (exceptional-phase finiteness) and
  STRIP §4 (the opening-cusp case analysis) before STATUS promotion. This review covers them only as FREEFORM uses them.

## 6. Coverage

**Checked by hand:**
* all of §§6–11 at `23be3f5bf`;
* REDUCE §§7–9, at the level of their statements and the logic of the proofs;
* STRIP §§1–5, including the §2 arrow directions, the §3 tiny balance and the §4 axis-port geometry with its phase intervals;
* MINWIND §8.1 cond. 2 retention mechanism;
* UNWIND §§1.1–1.3 and §§3–5 as inherited;
* the part-2 row-lattice calculation.

**Replayed:** the UNWIND pressure script.

**Not checked:**
* Bourgain–Gamburd and upstream EISEN/THREE geometry;
* REDUCE §8's finiteness list item by item for every possible degenerate center;
* REDUCE §10 counterexample;
* STRIP §2.3 constants;
* §§1–5 beyond the interlock (they have two prior reviews);
* the §12 draft under development.

No numerical minima were computed; asymptotic claims have no finite falsifier here.

I found no CLAIMED ES proof or disproof.

> **Note (2026-12-28):** The statements above that REDUCE §§7–9 and STRIP §§1–5 have "Review: none" describe only the pins I checked (`e30616671`, `82ff013d9`). Both have since had independent hostile reviews on main at `dae4842cb` (`60a2d7fa2` and `35e76ab8d` respectively), with fixes in `394e505e6` and `c7b12967e`. This note relays the director's report; I did not re-audit those reviews.

## S1. Final recheck at `3b026cbb4` (2026-12-28; §0 and §§6–11 only)

**Scope of this recheck.** I compared `git diff 23be3f5bf..3b026cbb4 -- notes/z123/FREEFORM.md` against my F1–F7. I also checked the
dependency changes `e30616671..394e505e6` (REDUCE) and `82ff013d9..c7b12967e` (STRIP) for anything that weakens what FREEFORM uses.
I ran no new experiments and did not redo the audits. §§12–13 (prescribed compact ends, the density-one Duke corollary, small
off-diagonal) are **not** covered, although §0 now mentions them.

**Required fixes — all addressed:**
* **F1:** `R=2log K_i+1` is fixed in §7 and never enlarged. §8 item 3 now justifies `|b₀|≤2log K_i` (disjoint height-one horoballs)
  and bounds the hole loss by a quarter of the hole length (`F′≤1/4`). A new "Order of constants" list does the full K/R/D₁/J/J′/ℒ
  pass for all `i<m` before any σ, ρ, hole, L, θ, r, τ′. It is correct and non-circular.
* **F2:** §7 now uses level-two recentering on g, moving the image of the ball centre into the truncated quadrangle by `Γ(2)`. §6.1
  restates all tests on the marked space `Γ(2)\PSL₂(ℝ)`.
* **F3:** §0 has a separate round-2 Result, Label, Review and STATUS delta. Part 2's `min(U,K)≤p^(1/2−κ)` and the κ-dependence are
  explicit. The dependency pins and their reviews are listed, as are Pollack (existence only) and the pressure script (multiplicity
  only). The label remains **CLAIMED pending audit**, and the scope excludes winding one, Type II and ES.
* **F4:** "small prime of §3" is replaced by Pollack's prime `U≪p^(1/4+o(1))`, with (4) as the alternative.
* **F5:** §0 states that part 2 supersedes round one's upper bound for every M in (1), using `U≤p^(1/4+η)≤p^(1/2−1/5)`. It also states
  the all-pairs comparison `r_N≫p^(1/4−η)` (from §2, `√T≥p^(1/4−η)`) vs `r_M≪p^ε` at `p≡1 (8)`.
* **F6:** "short" now means `≤1/H` cell visits. Hyperbolic proper blocks are shown short (`O(log p)` including the bounded period and
  partial periods).
* **F7:** an explicit notation key (`H_flow`, `A_count`) is used instead of renaming. Acceptable.

**Other substantive edits, checked; none breaks the theorem:**
* **§7:** a separate endpoint tolerance `τ′(r_i)≪θ` is now used for the one-pair uniqueness, with `σ_{i+1}` chosen to force
  `τ′`-matching of weak segments. This is the right order, since a `τ′`-pair implies the θ-sandwich criterion. The retention step now
  gives the adjoint-growth argument explicitly. The fraction check `1/2+1/8+2/100+1/4<1` is correct. Dropping the "+1" alternative
  is justified by the common-slit exclusion on the compact.
* **§8:**
  * item 3 now also removes piece-boundary phases, matching REDUCE's `01f93cf9c` correction;
  * item 4 now takes L in log coordinates, with radius-`2L` marked charts disjoint;
  * the Blocks paragraph notes that the formal predecessor and successor states lie in 𝒞, which is what extrapolation needs.
* **§9:**
  * the interior witness uses `cl(A∩B)=clA∩clB` for open convex sets with nonempty intersection, which is valid;
  * the hyperbolic bound is now `≫1/p`, by conjugate eigenvectors over `ℚ(√(tr²−4))`. The two off-diagonals are Galois conjugates of
    an integral matrix's entries, so they vanish together or have nonzero norm. I re-derived this and it is correct, and slightly
    cleaner than my §3 version;
  * the new statement that no bad visit lies in the first or last partial period of a long block is correct (slope `O(L/n)` against
    an extrapolated norm `≥cL`).
* **§10:** adjacent intervals along arcs with `h₀≤h<1/(2√D₁)` through non-J′-compact cells are bounded by b for the whole arc. This is
  correct and fills a small exposition gap.
* **§11:** the paths are kept by Markov (at least half have length ≤ twice the bound). This matches what I checked.

**Dependencies.**
* **REDUCE:** between `e30616671` and `394e505e6`, §§7–9 change only by adding piece boundaries to the exceptional list, a clarification
  of genericity, and the opposite/aligned/no-match type trichotomy, which is invariant under level-two changes. These are
  strengthenings or clarifications; the stability theorem and the h lower bound are unchanged. `01f93cf9c..394e505e6` touches only §0
  and the taper §§11–14, which FREEFORM does not use. Citing `01f93cf9c` for §§7–9 is therefore accurate.
* **STRIP:** `c7b12967e` makes the parameter order `R→D→J₀→Y₀→η→J→θ→H` explicit, with holes after J and before θ. This is compatible
  with FREEFORM's `R,D₁,J,J′(≥J_STRIP)`, then holes, then θ. It also states that `P_H≥κQ/2` needs `CH≤κσ/2`. FREEFORM uses fixed
  `σ_i` and `κ=c_i/2` with `H=p^(−3ξ)→0`, so this is satisfied. §4's sharpened `a,d≍_R1` and `Y₀=C_R√D` only fix constants.

Both dependencies remain usable as FREEFORM uses them.

**S1 verdict.** ACCEPT for §0 and §§6–11 at `3b026cbb4`. All of my F1–F7 are resolved. I found no new gap. Scope and label are
correct: odd θ-winding relaxation, ineffective, `p^ε` for each fixed ε, CLAIMED pending audit, not winding one, Type II or ES.
* **Optional:** §0 could cite REDUCE at `394e505e6`, the latest pin, alongside `01f93cf9c`. This is cosmetic.
* §§12–13 need their own audit before any §0 or STATUS mention beyond "under development".
