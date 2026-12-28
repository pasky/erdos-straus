# REVIEW_FREEFORM_OPUSD — specialist hostile audit of FREEFORM round 2, §§8–9

Reviewer: Opus D (Claude), cross-lab review of Astra work. Pins: `9c6d27391` (assigned), then the director's correction
pin `23be3f5bf`. Between these pins, §§6–9 differ **only** in §8 item 3, the logistic-band ordering. Interfaces read:
FREEFORM §§6–7 at both pins, `e30616671:notes/z123/REDUCE.md` §§7–9 and `82ff013d9:notes/z123/STRIP.md` §§1–5. For
context I also read the existing reviews `REVIEW_REDUCE_OPUSC.md` (60a2d7fa2) and `REVIEW_STRIP_OPUS.md` (35e76ab8d), and
the alternative taper in REDUCE §§11–14 (`1a4db76ea`). The REDUCE taper was used as a cross-check only, not as an input.

## 0. Verdict

**ACCEPT-WITH-FIXES for §§8–9 at `23be3f5bf`.** The fixes are on constant order and metrics, plus §0 form. I found no
mathematical defect in the block dynamics, the hyperbolic dwell bound, the parabolic taper or the sandwich protection,
within the stated scope (fixed hierarchy, p→∞).

At `9c6d27391` the verdict would have been HOLD. §8 item 3 chose R depending on `σ_i`, but ℒ, and hence `r_i` and
`σ_{i+1}`, depend on R through J and J′. That made the constant hierarchy circular. The author found the same glitch
independently. I checked the remedy at `23be3f5bf` (§2 below) and it is correct.

* **No CLAIMED ES proof.** Round 2 is a CLAIMED pointwise relaxation bound, `ν≪_ε p^ε`, correctly labelled as such.
* **Triage of §§8–9: METHOD lemma** inside a candidate RECORD. If the chain survives (§§10–12 are under separate audit),
  it replaces the z120 `1/23` in STATUS. A claim of that size warrants two independent cross-lab reviews of the whole
  chain before promotion (F6).

## 1. Line-by-line check of §8

**Bad cells, the global definition.** A J-compact cell is bad if its marked f label `Γ(2)Z` lies within `r_i` of ℒ. The
definition does not depend on the cut or on the phase. The marked point is well defined because `Γ(2)DX/√p=Γ(2)YZ=Γ(2)Z`
for g-deck `Y∈Γ(2)`. ℒ is finite in the marked space: for rational C the right stabilizer `C⁻¹Γ(2)C∩Γ(2)` has finite
index. Using J (not J′) is the right choice. Every cell carrying a singleton active edge in the band is J-compact (J covers
the nonhigh crossings and arc ends). Cells near ℒ that are J′-compact but not J-compact can therefore carry only interiors
of high arcs, and §10 handles those as arc interiors. ✔

**Item 1.** Write `Z=γC′exp(E)`. Then `γC′=Z exp(−E)` lies in the compact neighborhood, and since left `Γ(2)`
representatives are discrete, `𝒞₀` is finite. `log(C⁻¹Z)=E` is exactly the marked coordinate. ✔

**Item 2.** h₀ and b are defined from `𝒞₀` alone. REDUCE's lower bound (half the least positive cusp determinant at the
center) applies near each `C∈𝒞₀`. h is constant along a high arc, so a whole arc through a bad cell has `h≥h₀` and length
`O(1/h₀)` (STRIP §1). Then 𝒞 depends on b, and the holes depend on 𝒞. There is no circularity. Every member of 𝒞
satisfies REDUCE's hypothesis, because the hypothesis is invariant under level-two changes on both sides, and (8) uses only
level-two letters. ✔

**Item 3 at the new pin.** See §2. ✔ (F2 is wording only.)

**Item 4, separation.** Suppose two outer L-balls are joined by one step. Then `Y⁻¹CX` and the second center C″ are both
representatives of ℒ in a fixed compact set, and that set of representatives is discrete. For small L they coincide.
The argument is correct as stated.

Item 4 also says "every visit to a bad cell with activity and the next or previous at most b+1 steps is inside these outer
neighborhoods". This follows from port stability at the intermediate centers, which lie in 𝒞 by its construction, with
`r_i≪L`. ✔

**Sandwich protection.** Take the limit along a sequence with `L,θ→0`. This is legitimate because the counterexamples are
monotone in `(L,θ)`. By REDUCE §8 the active crossing point stays compact. In the uncrossed chart, the outer cell and the
sandwich share a quadrangle. The limiting point is in that open quadrangle (REDUCE port stability), yet it is `O(θ)` from
the sandwich axis there (STRIP §2), which is a side of that same quadrangle. This is a contradiction. The second claim
(J′-compact ends near ℒ) reduces to the first through item 1, provided `r_i` lies below the radius forced by L. ✔

**Blocks.** In a partial injection, any orbit segment with a repeated state is purely periodic all the way back to its
start. So a block longer than `|S|` is a single π-cycle. In particular π is defined at the block's last state (needed in
§9; see F5).

Three further checks:
* (9), `E→X⁻¹EX`, is exact: `(Y⁻¹CX)⁻¹Y⁻¹ZX=X⁻¹C⁻¹ZX`.
* The period word is nontrivial. It is a nonempty one-signed word, and if X is trivial then Y must be too.
* `Γ(2)/±I` is free, and traces are `≡2 (4)`, so X is hyperbolic or parabolic.

Replay: all 510 positive A,B-words of length ≤8 are nontrivial with `|tr|≥2` and `tr≡2 (4)`; 24 of them are parabolic. ✔

## 2. The ordering fix at `23be3f5bf` (author's remedy, checked)

The new order is: `R≥2log K_i+1` is fixed by `K_i`, then `D₁,J,J′`, then `K_{i+1}`, …, then ℒ. Only after that come
`σ_i`, the holes, L, θ, `r_i`, `σ_{i+1}`. This is consistent with §7's "K's and ℒ are chosen first".

Proof of the band-mass claim:
* At the joint compact point both heights are `≤K_i`. Level-one horoballs above height 1 are disjoint, so each B has
  `|B|≤log K_i`, and `|b₀|≤2log K_i≤R−1`.
* `b₀` is monotone on the segment. So the phase interval of μ contains `u₀` with `|u₀|≤R−1`.
* If that interval is not contained in `[−R,R]`, the band captures at least `F(R)−F(u₀)`, or `F(u₀)−F(−R)`. Both are at
  least `F(R)−F(R−1)` by monotonicity and `F(−x)=1−F(x)`.
* Since `μ≤1`, the band mass is `≥c_iμ`.
* The loss to holes is at most (total hole length)·`max F′`, i.e. length/4. Choosing that `<c_iσ_i/2` gives `w_I≥c_iμ/2`
  on `Q_i` edges.

Replay: random intervals through `|u₀|≤R−1`, including terminal ±∞, at R=3, 5, 9. The band/μ ratio was always `≥c_i`
(minimum about 0.6 versus `c_i≈0.07, 0.011, 2·10⁻⁴`).

STRIP's enlarged J depends only on `K, J₀, D` (`Y₀≍√D`). θ is chosen after the holes, as STRIP §4 needs. ✔

## 3. Line-by-line check of §9

**The three properties.**
* Deleted edges join consecutive block visits. So both ends are outer states, and their f labels are inside `ρ_i` (since
  `L≪ρ_i`). Hence no `Q_i` edge is touched.
* No such edge has a J′-compact sandwich end (protection). STRIP's sandwiches are J_STRIP-compact with `J_STRIP≤J′`, so
  they are covered.
* Every incident high crossing at an outer state has h bounded below by a fixed constant, which is `>H` for large p. ✔

**Hyperbolic case.** In the eigenbasis the two off-diagonals scale by `λ^{∓2}` per period. For the lower bound, the
following is a polynomial-in-p bound, as claimed:
* `√(p det L)·E=adj(L)·(√pZ)` is integral.
* The eigenbasis entries are fixed algebraic numbers.
* The norm from `Q(λ)` is a nonzero integer.

Sharper (REDUCE §14, checked): with conjugate eigenvectors, the two off-diagonals are Galois conjugates of each other. So
they vanish together, which removes the need for the "last visit" case split (F3).

If E commutes with X, the cell and port repeat. With at most two signed lifts, the cycle closes inside the block, so it is
a whole cycle and is deleted. Proper hyperbolic blocks have length `O(log p)<1/H=p^{3ξ}`.

Replay: `X=AB²` (tr −6), integral `N` with `det N=p` near `√p·I`, `p≈10⁸, 10¹⁰`. The minimum eigenbasis off-diagonal of
`N/√p` was `≈2·10⁴/p`, consistent with `≫1/p`. ✔

**Parabolic case.**
* *Degree.* `X=±(I+V)`, `V²=0`, so `B_j=X^{-j}B₀X^j` has degree ≤2 in j. Replay: symbolic check for `X=AB` gives degree 2.
* *Single-valued log.* By induction one period at a time, `log(X⁻¹E_jX)=X⁻¹(log E_j)X`, because both lie in the
  injectivity ball.
* *Maximality at the ends.* The actual predecessor of the block is the formal predecessor state: the incoming port is
  stable, and that state is in the cycle, hence in 𝒞. Its log error is a bounded conjugate of `B_{−1}`. So
  `‖B_{−1}‖<cL` would put it inside the outer neighborhoods, contradicting maximality. The same holds at `n+1`. This is
  correct modulo the metric point in F1.
* *Interpolation.* Interpolating at `0, ⌊n/2⌋, n` gives Lipschitz constant `O(L/n)` on `[−1,n+1]`.
* *Eligible visits.* Between `j=−1`, where `‖B‖≥cL`, and the reference index nearest the first bad visit, where
  `‖B‖=O(r_i)`, the norm spends at least `(cL/6)/O(L/n)≫n` integer steps in `[cL/3,cL/2]`. Bad visits in the boundary
  remainders are impossible for large n by the same Lipschitz bound, which is consistent with the note's "O(1) visits".
* *Each eligible visit is ordinary.*
  * It is at the reference state, so it has the 2J interior witness, persistent in the L-ball.
  * It is a nonsandwich by protection.
  * Its marked coordinate `B_j` exceeds `r_i` about its own center. About the other ℒ points this needs marked-space
    disjointness at radius about L (F1).
* *Charging.* Each visit is chosen with probability `O(1/n)=O(H)`, and a cell has at most 4 visits per phase. So the
  expected divergence is `O(H)` per ordinary cell.
* *Length property.* The endpoints are chosen before the first and after the last bad visit, so every bad visit of a long
  parabolic block is removed.

Replay: generic quadratic matrix families with a tiny value at `j=0`, about 2000 proper blocks with `n>50`. The minimum
fraction of eligible band visits on each side was 0.0087·n, a positive fraction as claimed. ✔

**Measure.** At fixed p the phase permutation is piecewise constant in u, with finitely many critical levels. The random
choice is a finite convex combination at each u. Divergence and volume are linear, so the averaged `w_i` inherits the
bounds, provided §10 applies the piece-length property per realization before averaging. §10 at `23be3f5bf` does this
("expected indicator of each edge"). ✔

**STRIP compatibility.** The taper never touches an edge at a sandwich. STRIP's medium-cell paying edge therefore
survives, and its non-sandwich end is not an outer state, so it is not bad. Cutting a high arc with `h≥h₀` at a reference
visit leaves a break at an ordinary cell only. STRIP's tiny/medium classification is unaffected, because medium status is
determined at the sandwich end. ✔

## 4. Required fixes (by location)

* **F1 (§8 item 4 and §9 parabolic; metric constants).**
  * The outer neighborhoods have radius L "in matrix space", while c, (10) and the maximality contradiction work in log
    coordinates `B=log(C⁻¹Z)`. Now `‖Z−C‖≤‖C‖·‖E−I‖` and `‖C‖` can exceed 1, so "`‖B‖≤L/2` ⇒ inside the outer
    neighborhood" can fail as written.
  * Fix: define the outer neighborhoods as `{C exp(B):‖B‖<L}`, as REDUCE §13 does, or put `max_𝒞‖C‖‖C⁻¹‖` into c.
  * Also state in item 4 that L is below half the marked-space separation of ℒ. §9 uses "the disjoint coordinate
    neighborhoods in the marked space", but item 4 asserts disjointness only in matrix space.
* **F2 (§7 band sentence and §8 item 3; wording).**
  * Put `R≥2log K_i+1` in §7 itself, and list `R, D₁, J, J′` among the constants "chosen first".
  * In item 3, say that `|B|≤log K_i` uses disjointness of the height-1 horoballs, that `μ≤1` is used, and that the hole
    loss is ≤ length/4.
* **F3 (§9 hyperbolic; optional sharpening).** Note that the off-diagonals are Galois conjugates under conjugate
  eigenvectors, so both vanish or neither does, and name the field. This simplifies the "last visit" clause.
* **F4 (§9, witness paragraph).**
  * Spell out the lemma: for open convex sets with nonempty intersection, the closure of the intersection is the
    intersection of the closures.
  * Note that the open overlap at C comes from activity at the reference.
  * Make the persistence choice explicit: L before `r_i`.
* **F5 (§8 Blocks).** State that a long block is a single π-cycle, so π is defined at its last state and the formal
  states at `−1` and `n+1` are in 𝒞. The maximality argument relies on this.
* **F6 (§0, form).**
  * The round-2 label should record the review status of its local inputs: REDUCE R2 §§7–9 (Opus C, ACCEPT-WITH-FIXES,
    `60a2d7fa2`; fixes at `01f93cf9c`) and STRIP (Opus, ACCEPT-WITH-FIXES, `35e76ab8d`).
  * Cite REDUCE §§11–14 (`1a4db76ea`) as an independent alternative taper, for attribution and cross-check.
  * Triage "candidate RECORD": if promoted, it replaces the z120 `1/23` (an internal record). Recommend at least two
    cross-lab reviews of §§6–12 as a chain before any STATUS edit.
* **F7 (interface for §§10–11, no change needed in §9).**
  * The third §9 bullet does not by itself say how the ends of pieces at block boundaries are charged. §10 supplies this:
    the boundary is within at most b steps of a mark, by item 4.
  * The §10 auditor should confirm that this covers exits along a high arc with `h₀≤h<1/(2√D₁)` into non-J′-compact
    cells.

## 5. Coverage

**Checked:**
* §8 in full (bad cells, items 1–4, protection, blocks, (8), (9)) and §9 in full (the three properties, hyperbolic,
  parabolic, charging, length), line by line.
* The new item 3 at `23be3f5bf`.
* The §§6–7 interface: (6), (7), the ordinary/marked definitions and the constant hierarchy.
* The use of REDUCE §§7–9 (statement-level use, including the type hypothesis) and STRIP §§1–4 (sandwich geometry,
  tiny/medium, the paying edge).

**Replays:** two scripts, together under 30 s, `ulimit -v 2000000`, one process, run in /tmp and not committed. They cover:
* positive-word trace classes;
* parabolic degree;
* the band-mass constant;
* the hyperbolic off-diagonal lower bound at `p≈10⁸, 10¹⁰`;
* the parabolic eligible fraction.

**Not checked:**
* §§1–5 (round 1, already reviewed);
* §§10–12 (separate reviewers), except as interfaces;
* the proofs internal to REDUCE §§7–9 and STRIP (reviewed elsewhere);
* EISEN, MINWIND and UNWIND internals;
* §7's retention and comparison argument, which feeds (7);
* whether ℒ, built from exact two-pair matches, captures every obstruction to the one-pair regime (§7/§10 territory);
* priority.

## 6. Screens

§§8–9 are local, uniform-in-p dynamics on fixed finite rational data. They contain nothing that could discriminate odd
squares (F1), numerator 8 (F2), composites such as 4545 (F3) or restricted classes such as 3361 (F4). The arithmetic
enters only through the prime-level charts and the signed cover used elsewhere. The scope statement "pointwise
relaxation, no constant bound, no ES" is accurate, and nothing in §§8–9 suggests a fixed winding.
