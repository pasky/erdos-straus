# Hostile cross-model review: z127 CONTACT

Reviewer: Opus 5.5 (Claude), side agent z127-rcontact. The target is `notes/z127/CONTACT.md` at `50ccbc450` (124 lines).
The diff `446540a69..50ccbc450` contains only this note: there are no scripts or data. The author lane is Astra (GPT). I
read the whole note. The priority checkpoint was §§1–3: the arithmetic pole charge (the slot inventory (1)), the
compulsory meeting, and the constants in (2)–(4). I also checked the ORDER dependency at `17595a827` and, as cited inputs,
DIAMOND §7, TIES §1 and §9, and FREEFORM §0.

**Verdict: ACCEPT-WITH-FIXES.** I found no CLAIMED proof of ES and no major flaw.
* The capacity lemma, the forced meeting with its exact separator criterion, the inventory (1), the asymptotic (4) and
  both bounds in (3) hold up under hand-checks.
* An exact replay corroborates them at scale (§3 below), with zero counterexamples within the hypotheses.
* The fixes concern a misstated example parent, a dangling and partly unreviewed dependency, the §0 wording of the
  length bound, chart conventions, and putting a load-bearing hypothesis of the direction test into its statement.
* Triage NULL (structural) and STATUS delta none are appropriate.

## 1. What is claimed, and on what it rests

* **(C1) Capacity/slot lemma (§2).**
  * Statement: every interior run without a portal, in its fan chart, has its two f-cusp witnesses X<Y in the middle and
    the pole-side child of its minimal Γ(2) Farey parent.
  * Consequence: every gap interval `I_t` of that run lies within `2/[d(2b₀+d)]` of the pole `c/d`.
  * Rests on: the EISEN directed itinerary and colors, CURL §3 and SWITCH §2 (the initial g tile meets only pure-A f
    tiles), and no-wrap.
* **(C2) Forced meeting (§2).**
  * Statement: two runs in one slot (fan, sign, pole, side) sharing an index t give a physical same-sheet meeting at
    that gap.
  * Sharper form: for the same fan, sign and t, the g tree intervals meet iff no g slit strictly separates the two
    witness pairs.
  * Rests on: Farey nesting, and Helly/convexity of the SPLICE §12 type for the realization.
* **(C3) Long-path test (2).**
  * Statement: at a global odd minimum, `B₀ > pW(8r−4)` or a visit to E forces a genuine same-sheet contact.
  * Consequence: another orbit and another J, via TIES §1 and DIAMOND §7. A maximum-J minimizer therefore gets a strictly
    smaller J.
  * ORDER is **not** needed for (C3). On a single image, a self-hit is excluded by odd minimality anyway.
* **(C4) Bounds (3).**
  * Line 2 is just (C3) restated for four distinct exterior powers.
  * Line 1, the "always" bound, needs ORDER §1 (within-image disjointness) and TIES §9 (reduction of a τ meeting to a
    trace-zero chart).
* **(C5) Asymptotic (4).** `W(n) = (8 log 3/π²) log n + O(1)`. This is elementary.
* **(C6) Direction test (§3).** Interlaced witness intervals lower the product of the two outputs, and nested ones raise
  it. This needs ORDER §2's four-product law **and no internal O**.
* **(C7) §0 length.** A global odd minimizer has `O(p log 2r)` letters. This holds only relative to FREEFORM
  (`r ≪_ε p^ε`, ineffective). Unconditionally (3) gives `O(p log 2r + r√p)`.

## 2. Hand-checks, line by line

**Index and witness formulas.** Write `U=[a,b;c,d]` for the prefix before the run and V for the suffix after it.
* **A runs.** The deck map is `δ=A^l U⁻¹`. It lies in `Γ₀(p)` iff `l ≡ c/(2d)` (mod p). This matches the note. The
  witnesses are `x_init = 2l − a/b` and `x_term = 2(l+k) + d′/b′`. The sign is `χ(a−2lb)`.
* **B runs.** Use `δ=S B^l U⁻¹` with `S=[0,−1;1,0]` as the E lift. This gives `l ≡ −d/(2c)`, again matching the note.
  The witnesses are `x_init = 2l + b/a` and `x_term = 2(l+k) − b′/d′`. The sign is `χ(−b−2la)`.
* **The 109 check.** For `U=A^n` the sign reduces to `χ(c)`, which reproduces the note's sign check: 28 and 4 have ratio
  7, a square mod 109. ✓
* **(6)** then becomes `−a/b ∈ [0,1)` and the analogous condition at the terminal end. ✓ (replayed, §3)

**Capacity.**
* The children of `[a/b, c/d]` are cut at `(2a+c)/(2b+d)` and `(a+c)/(b+d)`. Colors alternate around the quadrangle, and
  both new cuts are color 1 or color 0 as stated.
* With `|bc−ad|=1` we get `c/d − (2a+c)/(2b+d) = 2/[d(2b+d)]`. ✓
* `I_t ⊂ [X,Y]` because `X < (2l+1)/p` and `Y > (2(l+k)−1)/p`. ✓
* Disjoint open intervals of length `2/p` inside a window of that width number at most `p/[d(2b₀+d)]`. ✓
* `b ≡ ±c⁻¹ (mod d)`, with the sign fixed by the side, so `b ≥ b₀`. ✓
* The arrow/entrance step ("the child entrances consist of just the middle one") was **not** re-derived by hand. It is
  only replayed numerically (§3).

**Inventory (1).**
* For odd `d>1`, the poles in `(−1,1)` are the odd lifts of the units mod d: exactly one of `c` and `c∓d` is odd. That
  gives φ(d) poles.
* On each side, `b₀` runs once over the units in `[1,d]`.
* Two sides, two fans and two signs give 8 copies of each weight. ✓
* For `d=1`, the poles ±1 each have only the inward side, which gives 8 copies of 1/3. ✓
* Each occupied slot is an injective image in the multiset, and there are at most 8r−4 occupied slots. So `B₀ ≤ pW(8r−4)`
  absent a genuine hit. ✓
* The gap count `B₀ = 2(L_int−(4r−2))` with four distinct exterior powers is correct: the exterior power can be read off
  the prefix or suffix of each image. ✓

**Forced meeting.**
* The separator S is a slit interval containing the inner pair. By Farey nesting and minimality, `S ⊇ P_inner ∋ c/d`.
* The outer witness on the pole side satisfies `Y′ ≤ c/d` (closed), so S cannot lie strictly inside `(X′,Y′)`.
  Contradiction. ✓
* Helly for three pairwise-meeting subtrees ✓. The realization by geodesic segments in convex tile chains is accepted as
  in SPLICE §12. I did not recheck it.
* Genuineness: the selected gaps have distinct f prefixes and suffixes, which is the DIAMOND §7 / TIES §1 definition ✓.
  The output windings are `r±δ` with δ even, so both outputs are minimizers ✓.
* The "max-J ⇒ strictly smaller J" step is correct: DIAMOND §7 gives at least two J values among the four ✓.

**Bound (3), line 1.**
* **Trace zero.** In the TIES §9 rectangle, `(U,V)` is `(f,g)` or `(fX,gX)`. So `V⁻¹HU` is the τ-fixed meet chart or a
  conjugate of it. ✓
* **Fixed points.** `[a,b;c,−a]` with `a²+bc=p` has fixed points `2√p/|c|` apart, and `(cx−a)(cy−a)=p`. ✓
* **Overlap.** Both incoming coordinates lie below `L*=2(max l−t)+1` and both outgoing ones above `H*=2(min h−t)−1`. The
  two fixed points are therefore distinct and separated by more than `H*−L*`. Hence
  `min h − max l − 1 < √p/|c| ≤ √p`. ✓
* **Charging.** Charge each overlapping pair to its later left end. Within each family the gap ranges are disjoint, so
  every run is charged at most once. That gives at most `4r−2` pairs. ✓
* **Total.** This sums to (3). ✓
* **Remark.** At small r the bound is weaker than the trivial no-wrap bound `L < (2r+1)p`. It first beats it around
  r≈5, since `W(10)≈2.80` and `W(18)≈3.64`. The note's "coefficient comparison concerns unbounded r" covers this, but
  saying it explicitly would help (F7).

**(4).**
* `∑_{b≤d,(b,d)=1} 1/[d(d+2b)] = φ(d)log3/(2d²)+O(τ(d)/d²)` ✓.
* `∑_{d≤x odd} φ(d)/d² = (4/π²) log x + O(1)`, since `∏_{q odd}(1−q⁻²)=8/π²` ✓.
* The count of weights with `d≤x` is `~16x²/π²`, so `x≍√n` and the coefficient is `(16 log3/π²)·½ = 8 log3/π² ≈ 0.8905`
  ✓.

**E clause (§1).**
* `HX = X[0,p;1,0]` forces `X₁₂=X₂₁`. Opposite column signs then exclude this for an A…B word ✓.
* That the f prefix to E ends in B is asserted, not shown. I did **not** verify it. DIAMOND §8's mod-4 argument
  (`1=A²−pU²`) is an independent route to the same conclusion.

## 3. Independent replay (exact rational arithmetic, uv Python, one process, <90 s each, `ulimit -v ≤3 GB`, scratch `mktemp -d`)

**Data set.** For each of the 12 primes `13,17,29,37,41,53,61,73,89,97,101,109` I enumerated **every** based return with
`J ≤ 2500`:
* F ranges over `[a,2b′;2pc″,d]` with `b′c″=J` and `ad=1+4pJ`.
* F and `G=HFH⁻¹` are decomposed in the free Γ(2) normal form, and the pair is kept iff both are positive words from A
  to A.
* This gives 6,170 returns at windings 1–27.

**Results.**
* **Examples.** All four word equations, windings 1 and J values 14→18 and 704→368 replay ✓. So do the charts
  `[−3,2;−2,−35]` and `[−3,10;−10,−303]` (b=−c), the indices −37, −41, 336 and 252, and the squares 7 and 253
  (4·253≡3). At 241, `G(1,9,62)=(62,9,1)` with J=81 ✓.
* **(6) and capacity (C1).** All 108,632 interior non-portal runs on F and G of all 6,170 returns, at every winding and
  not only minima, satisfy (6), the (middle, pole-side child) placement, and the `2/[d(2b₀+d)]` window. There are 0
  failures. The 1,016 runs through index 0 were excluded as portal runs.
* **Forced meeting (C2).** I tested all pairs of runs from *any* two returns at the same p that share fan, sign and gap
  index, sampling ≤30–60 pairs per group. I splice `F′=P₁S₂` and require `HF′H⁻¹` to be a positive A-to-A word.
  * Same slot: 44,403 of 44,403 splice ✓.
  * Different slot and interlaced: 191 of 191 ✓, which confirms "strict partial interlacing already works".
  * **Separator iff.** I computed g-tree intersection exactly: does some g prefix `g₁=HP₁P₂⁻¹H⁻¹·g₂` occur? Over 12,438
    nested pairs, a strict non-common separator exists **exactly** when the g intervals miss (319/319 and 12,119/12,119).
* **Parity.** In same-parity same-slot pairs the output windings always keep the sheet parity, and the winding sums are
  always conserved (36,522 of 36,522).
* **Direction test (C6).** 4,458 of 4,460 interlaced pairs strictly lower the output product and 6,311 of 6,318 nested
  pairs strictly raise it. **All 9 exceptions** have one input with an internal projected O and even winding, outside the
  hypotheses. For example, at p=13 the pair `(4,2,1,3,2)`, J=817, r=3 against `(1,2,4,2,1)`, J=840, r=2 (O inside) is
  nested, yet the product falls (341550·2 < 817·840). The no-internal-O hypothesis is load-bearing (F5).
* **Trace zero and √p overlap.**
  * F-run against G-run in the same slot on odd returns: the overlap is `< √p` in 176 of 176 cases.
  * `tr V⁻¹HU = 0` holds in 16 of 16 cases at r=1, which here are the global minima.
  * At non-minimal odd returns (r>1) it fails in 24 of 208 cases. This is consistent with TIES §9 needing the global
    minimum.
* **(4).** `W(n) − 0.8905 log n` equals 0.723, 0.631, 0.6238, 0.6229 and 0.62272 at n = 32, 800, 8·10³, 8·10⁴ and 8·10⁶.
  It converges ✓.
* **Activation of (2).** I checked the 134 r=1 returns (all are global odd minima here) with a bipartite-matching B₀.
  The threshold `B₀ > 4p/3` **never fires**. 8 of the 134 nevertheless have a genuine same-slot pair below threshold. The
  test is sound, but in this sample it has no demonstrated activation.

**Not checked:**
* the upstream proofs of EISEN, SWITCH, SPLICE §12, TIES §§1, 9–10, DIAMOND §7, ORDER §§1–2 and FREEFORM;
* the arrow/entrance colour step by hand (numerics only);
* the E-prefix-ends-in-B assertion;
* the ρ-image case separately (ρ images are returns with the same J, so they lie in the enumeration);
* returns with J>2500 or primes p>109, apart from the two examples;
* the F3 and F4 screen data at 4545, 409 and 3361;
* priority.

## 4. Required fixes

* **F1 (§3 Examples, form error).** Both stated parents are wrong; the poles and slots are right.
  * At 109 the witness pairs `(−74,−70)/109` and `(−82,−68)/109` lie in `[−1,−1/2]`. The minimal parent is
    `[−1,−1/2]` (b=2) for **both** runs, not `[−1,0]`.
  * At 1009 the F run `(672,688)/1009` has parent `[1/2,1]`. Only the G run has parent `[0,1]`.
  * The slot (pole ±1, same side) is unchanged, which is exactly the point that the slot does not record a/b. Say so.
* **F2 (Label / Review, dependency).** `ORDER.md` does not exist in the tree at `50ccbc450`. It is on the sibling branch
  `side-agent/z127-order` at `17595a827`, so the link dangles until merge.
  * ORDER §1 has an Opus ACCEPT-WITH-FIXES review, at the earlier `15512fde2`. ORDER §2 is unreviewed.
  * State that (3) line 1 and the direction test are PROVED rel. ORDER §1 and §2 respectively, with §2 still owing
    cross-review.
  * State that (2) and (C3) do not use ORDER. Make sure this note is not exported before ORDER.
* **F3 (§0 Result).** "Every global odd minimizer … has `O(p log 2r)` letters" should read:
  * `L ≤ pW(4r−2)+4p+(4r−2)(1+√p) = O(p log 2r + r√p)` (PROVED rel. ORDER §1 and TIES §9);
  * `O(p log 2r)` holds only rel. FREEFORM (ineffective, not uniform in ε).
* **F4 (conventions).** Say explicitly that "normalized chart" means `N=g⁻¹Hf`, with τ-fixed ⇔ `tr N=0` (O is H, E is
  `[0,p;1,0]`), and "original chart" means `M=JN`, with τ-fixed ⇔ `b=−c`, as in the examples. Define "visits E" as a
  physical cut at the E cell.
* **F5 (direction test).** Move "global odd minimum, no internal O" into the statement of the direction test. Cite the
  replay exceptions (§3) to show the hypothesis is necessary for the witness-order proxy.
* **F6 (E clause).** Either justify that the f prefix from O to E ends in B or cite DIAMOND §8's mod-4 exclusion instead.
* **F7 (minor).**
  * Rewrite the (4) selection sentence as the sandwich `S(c√n) ≤ W(n) ≤ S(C√n)`, where S sums over `d≤x`.
  * Note that (3) line 1 beats the trivial `(2r+1)p` only from r≈5.
  * Note that (2) did not fire on any r=1 minimum in a 134-return sample. This is a structural test, not one with a
    demonstrated supply.

**Triage:** NULL (structural) as proposed. It goes on a WAVES line only, with STATUS delta none. An extra FRONTIER
§6 dead-end/method line is optional, e.g. "slot packing forces contact only above `pW(8r−4)`; no shortening".
