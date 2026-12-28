> Independent Opus 5.5 review of the z120 pin `4e3cc6b04` (2026-12-28 UTC). Line numbers and verdicts refer to that pin.

# Cross-lab review of z120 FLOW: odd θ-winding ≪ p^{1/22}, then ≪ p^{1/23}

**Pin:** `4e3cc6b047020fe0d9c099e9e07c006f458b6d96` (read in a fresh worktree; nothing edited).

**Scope:** `notes/z120/FLOW.md` §§0–8 and §13, plus the inputs they name: `WINDSEMI` §19 (read in full), `MINWIND` §8 (read in full) and `EISEN` §12 (table and conventions). I also checked whether FLOW can be used as SPLICE §7.1 uses it. Another reviewer has §§9–12 and §§14–18. Where I relied on an inherited theorem without verifying it, I say so.

**Pin consistency:** `git diff 5c803b534 HEAD -- notes/z120/FLOW.md` has exactly two hunks: the §0 header block (lines 2–23) and the new §§14–18 added after §13. FLOW §§1–13 are byte-identical to the SPLICE pin `5c803b534`. After `3b5e0a349`, §§2–8 changed only by the endpoint-conventions paragraph and §8.5 (`db97c4220`), both clarifications.

## Verdicts

| Claim | Verdict |
|---|---|
| (1) with exponent (1−δ)/3, giving ν ≪ p^{2/33} (§§3–7) | **ACCEPT-WITH-FIXES** (local wording only) |
| Odd winding ≪ p^{1/22} and ≫ p^{17/22} common-winding supply (§8, (10)) | **ACCEPT-WITH-FIXES** (local; nothing fatal found) |
| Residual min-cost flow and edge-disjoint middles (§7, second paragraph) | **ACCEPT** |
| UNWIND pressure transfer to 1/23 and 18/23 (§13) | **ACCEPT** (exact integer check replayed; independent controls) |
| Whether SPLICE §7.1 can use FLOW §§2–8,13 | **ACCEPT**: FLOW's side is valid; SPLICE's own anchor claims were not reviewed |
| §1 (splice arithmetic at a minimum) | ACCEPT, read as an Assessment |
| §0 form | ACCEPT-WITH-FIXES (cosmetic) |

## What I re-derived

**§3, the potential.** The function u is well defined, invariant and 1-Lipschitz. The standard horoballs {Y_v ≥ 1} are the Ford circles, with disjoint interiors, so the McShane infimum extension works. The tangent horoballs cover each Farey edge, so U is nondecreasing on every directed slit.

- **Crossing value.** I checked U = log(a/d) directly. The relative chart (cz+a)/(−dz+b) has determinant ad+bc = p. At z = iY with Y² = ab/(cd), the g-height is y′ = pY/(b²+d²Y²) = Yc/b, so Yy′ = a/d. This matches the "d y y′ = a" convention and WINDSEMI's statement that a/d increases along every primal path.
- **Common slits.** Since p is odd, Δ ≡ I mod 2, so f-colours and g-colours agree. On a common slit the colour-1 ends therefore coincide and U is constant ±log p, as claimed.
- **Signs at the ends (F8).** The ±log p values at private-slit ends are an EISEN interface. Monotonicity together with a/d ∈ (1/p, p) forces the source end to be −log p and the target end +log p, so the terminal-segment step in §4 is sound.
- **Equal-sign arcs.** The algebra holds: w = −H/z, H = p/h², and the level set is |z|² = Hr with Im w = y/r. Traversing an arc gives one directed path, left to right on both fans. Each deep equal-sign crossing lies on exactly one arc, because the high horoballs are unique.
- **Bound 1.** The endpoint abscissa x = ±√(Hr − 4max(1,r)²) has |dx/dt| ≥ √(Hr)/4 when √H > T_R. The proof therefore gives O(√R/T_R) per cell and cusp pair, stronger than the stated R²/T_R (cosmetic).
- **Bound 2.** The comparison point satisfies Hy₀/(X²+y₀²) ≤ CR with y₀ ∈ [1/(CR), CR]. This forces |X| ≫ √H/R. The g-strip condition then confines t to a set of measure ≤ 2R/|X| ≪ R²/T_R. This is correct, and it rightly bounds the removed mass on the *whole* segment, not only near the comparison point.

**§4, weak segments.**
- **Norm and determinants.** A point of (2) lies within log R + O(1) of the chart centres, so ‖M‖ ≪ √R and all four determinants are ≪ √(Rp) at both ends of the segment.
- **Row 1.** c ≪ d/A gives bc ≪ Rp/A, hence ad ≥ p/2 and d/a ≪ R. The lower-crossing height Y² ≤ C²R² then gives bc ≪ R⁴p/A².
- **Row 3.** The identity a′d − bc′ = p checks with s = 1, t = 2, and b c′ ≪ p/A².
- **Row 2.** This needs the *upper*-crossing inverse height c′d/(a′b) ≪ R², giving bc′ ≪ R⁴p/A². The text says only "reverse, using the new endpoint" (fix F1).
- **Count.** Divisor sums give O_ε(R⁴p^{1+ε}/A²) exceptions.

**§5, compact cells (5).**
- **Retention.** Every tile counted in n_R has shortest row ≫ 1/√R; this also holds when the point is high in an f-cusp. Each tile has O(R⁴) relevant cells, from relative SL₂(ℤ) changes of norm ≤ R.
- **Walks.** Only condition 1 of MINWIND §8.1 is used. The shrink-uniqueness step needs 3^l η/√R < 1, which holds.
- **Choice of side X.** X is the minority side for *all* anchors, but X ∩ retained can still exceed half the retained set (up to N/2 against ≥ 0.9N retained). The expansion statement as written ("subset of at most half the retained labels") then needs one more line: apply it to the complement and use reversibility of the walk (fix F2). §8.3 does it correctly by working on all labels.
- **Cells reached from outside X.** The vertical descent keeps H₀(f)H₀(g) nonincreasing. The crossed g segment belongs to one tile only.

**§6, the cut estimate.**
- **Imbalance (7).** Only cut-straddling deleted arcs contribute. Every such arc has an endpoint in X, and endpoints qualify for n_R because the height product is ≤ 4R (this needs C₀ ≥ 4). Σ_R R^{-K}·R^{K+10}·R²/(T R^{30}) converges. E/T = c^{−2}p^{δ−2ε} = o(B).
- **Volume (9).** Non-arc crossings with |U| ≤ log R always satisfy the compact condition. The length-weighted starting mass is O(R) per cell when √H ≥ 10R² and O(R³ log R) below that. I checked that E = o(TB): p^{(1+2δ)/3−ε} against p^{(1+2δ)/3+ε}.
- **No leaks.** The side X is fixed per cut and the bounds hold pointwise per cut. Nothing is averaged over cuts.

**§7, growth and flow.**
- **Levels.** V_j − V_{j−1} ≥ Q_j ≥ B/4 ≫ max(p^δ, m_j/F). Dyadic bands give O(F log p) levels.
- **Residual cut.** No used arc enters a residual-distance cut (its reverse has cost ≤ 0). Exactly k used arcs leave, so all but k forward anchors are inside and all but k backward anchors outside. Unused leaving arcs have tails at exactly level j.
- **Budget.** Per-edge w is O(1), so the used mass is O(c₁p^δ) ≤ Q/2.
- **Decomposition.** A minimum-cost flow with positive real-edge costs has no cycles, and half the paths are within twice the average length.
- **Exponents.** (4δ−1)/3 > 25/33 and (5δ−1)/4 > 17/22 for δ > 9/11. With δ > 19/23: 1/23 and 18/23, strictly.

**§8.1, flags.**
- **Row 1.** The witness relative matrix is [[d, −b], [c, a]]. Its off-diagonals are b, c ≪ R^{3.5}√p/A, so normalised ≤ C₁R⁴/A.
- **Row 3 adjacency.** The claim that the matching g side "joins the old target and the new source" depends on the reflection convention *flipping* between the two crossings. From EISEN §12's columns X = (−a, c), Y = (b, d): the new colour-1 end is X − 2Y with ratio a′/c′ > 0, the new non-1 end has ratio −b′/d′, and det(Y, X−2Y) = p. So Y and X − 2Y are adjacent g vertices with small determinants b and c′. The claim is correct, but the text should say this (fix F6).
- **Consequences.** Both geometric consequences check, with the §8.5 powers: diagonals ≫ R^{−1/2}, D⁻¹N − I = O(R^{4.5}/A), conjugation costs O(R), so q = C₂R⁶/A. Count (11) costs R⁸.

**§8.2, two flags (12).**
- **Distinct images.** Two distinct f sides have three distinct ends. Distinct w_i follow from det(v_i, v_j) ∈ ℤ∖{0} against poly(R)/A.
- **Near a line.** The rank-3 integer constraints have cofactor kernel P with ‖P‖ = O(R³) and inverse minors O(R²), so N is within O(R⁶√p/A) of ℝP.
- **Discriminant.** Z = adj(P)N has det Z = p·det P. Its discriminant is ≤ R¹⁸p/A², which forces det P > 0.
- **Off-diagonals.** These cannot vanish (p would divide a diagonal entry of size < p).
- **Count.** O(R¹⁸√p/A²) traces × O(R⁹√p/A) diagonal pairs × p^ε. Since A < p^{0.2}, both factors exceed 1, giving R³³p^{1+ε}/A³.

**§8.3, regular cells and strips.**
- **No averaging leak.** The good-walk mass over unexceptional starts S′ ⊂ S is ≥ |S′|(1 − 0.01 − 1/3) − 0.51|S|, a positive multiple of |S| minus the (12) error.
- **Hitting bound.** The tile tree is the Cayley tree of ⟨F, G⟩ ≅ F₂, which is 4-regular. 3^{−dist} is a martingale for the lazy walk ((1/4)·3 + (3/4)/3 = 1), so the hitting probability is ≤ 1/3.
- **Weak segments near the walk.** A weak f segment would flag the crossed side. A weak g segment would have to lie within poly(R)/A of a flagged side of the *current* tile, which the walk avoids.
- **Strips.** Each strip carries ≤ 4 U-intervals of length poly(R)/A. For an endpoint, the abscissa window is O(R⁷/A). Combining the abscissa width with 1/√H, rather than taking a minimum of the two bounds, is the essential point, and it is done right.
- **Ledger.** b = 64 > 41 + 2. E′/T = c^{−3}p^{δ−3ε} = o(B), and E′ = o(TB).

**§13 and the pressure input.** Convexity of (6/(b+ct))^{38/23} holds on [0, 1/5]: b + ct > 0 there, since b + c/5 = 6 + (5j+1)(12k−12)/5. The tangent multipliers at t = 1/14 are 1 + 38c/(23m) and 1 − 342c/(115m) with m = 14b + c. Both are correct.

## Replays and independent controls

All runs used `ulimit -v 1800000` and one process.

1. The §13 integer loop, extracted verbatim: `10000000000 10026051601 10030854518`, all asserts pass, 7 s. The rounding is honest: v^{23}m^{38} ≤ 84^{38}B^{23} is an exact lower bound, and the multiplier products are floored.
2. `scripts/z116_windsemi_pressure.py | diff data/z116/windsemi/pressure.txt -` gives identical output.
3. Independent control (my own script; exact rationals for the formula, floats for the sum):
   - **Derivative formula.** For the conjugated derivative of φ₁^{j−1}∘φ_k under t = x/(6−x), I checked exactly that ψ′(t) = 36/(b+ct)² for j ∈ {1,2,3,7,50,2800}, k ∈ {2,3,4,9,400,2800} and four values of t: 0 mismatches. The maps send [0, 1/5] into itself.
   - **Pressure sum.** The float sum Σψ′^{19/23} is at least 1.0033 on a grid of t in [0, 1/5]; the minimum is near t = 1/14. That is consistent with the certified tangent bound of 1.0026.
4. By hand, for the alphabet enlarged to j, k ≤ 2800: first-level images are pairwise disjoint, digits are bounded by 2800, 2-runs by 2799, and the limit set lies in [1/5600, 1 − η] ⊂ (0, 1). These are the hypotheses MINWIND §8.2 uses.

## Issues found

None is fatal. The ones that need a fix are local wording gaps (F1, F2, F5, F6); the rest are cosmetic.

- **F1 (local), §4 row 2.** State the upper-crossing bound c′d/(a′b) ≪ R² explicitly. The lower-height bound used for row 1 does not suffice here.
- **F2 (local), §5, sentence starting "Thus for any subset…".** X ∩ retained may exceed half the retained set. Add the complement-plus-reversibility step, or state the expansion for subsets of at most half of *all* labels, as §8.3 does.
- **F3 (cosmetic), §3 bound 1.** The derivation gives O(√R/T_R); the stated R²/T_R is merely weaker.
- **F4 (cosmetic), §8.3.** Name the tree as the Cayley tree of free Γ(2) = ⟨F, G⟩, with each non-idle step crossing exactly one side. Note that the martingale also applies to the lazy walk.
- **F5 (local reliance), §2 and §13.** "Enlarging the fixed digit and run bounds changes only constants" is asserted, not shown. List it explicitly as reliance on EISEN §11 Step 3, MINWIND §8.2 and WINDSEMI §19.6–7 holding uniformly for any fixed finite alphabet of this shape. I checked the three structural hypotheses (item 4 above); I did not re-run those proofs.
- **F6 (local), §8.1 row 3.** Spell out the reflection flip and the det(Y, X−2Y) = p adjacency, as derived above.
- **F7 (cosmetic), §0.**
  - Update the Review field.
  - Note that §13 is an exact integer check, replayed.
  - The STATUS delta should keep "ineffective", "for all sufficiently large p" (for the 18/23 supply) and "relaxation, not winding one".
  - Credit to UNWIND is properly scoped: §13's proof is self-contained (convexity plus integer rounding) and does not use UNWIND's geometry.
- **F8 (cosmetic), §3.** Add one sentence saying that monotonicity forces the end values (−log p at the source, +log p at the target), which the terminal-segment step relies on.
- **F9 (cosmetic).** Note that C₀ ≥ 4 is needed for arc endpoints to qualify.
- **F10 (cosmetic), §7 flow paragraph.** The costs there are edge counts, not switch counts. Winding ≤ switches ≤ edges, so the bound transfers.

## Whether SPLICE §7.1 can use FLOW

- **Same text.** FLOW §§1–13 are unchanged between the SPLICE pin and the review pin.
- **What SPLICE uses.** It takes the cut estimates (14) at a general exponent σ. These hold for arbitrary cuts: X is chosen from the weak anchors, independently of the strong ones. They need only B ≫ p^σ, A < p^{0.2} (true for σ > 0.2), and ε < (1−σ)/1000.
- **Removed slits.** w per whole slit is ≤ Σ_R R^{-K}·2 log R = O(1). So removing ≤ c·p^σ slits plus k ≤ c′·p^σ used arcs leaves ≥ Q/2, provided c and c′ are small relative to the cut constant. Cut volumes are taken in the original w, as in FLOW §10.3, so this is valid.
- **Explicit margin.** 1.0025·10^{−16/20000} > 1 holds. Each ψ′ ≥ 36/(7.9·10⁷)² > 10^{−16}. With λ = 1/80000 and ξ = 1/100000, (1−2λ−2ξ)δ > s holds at δ = s + 1/20000.
- **Remaining dependency.** B ≫ p^σ requires SPLICE's own anchor lists to carry WINDSEMI-(32)-type strong comparisons: all determinants ≍ √p and bounded multiplicity. That is SPLICE's claim, outside FLOW, and I did not review it.
- **Observation on SPLICE §11 (not my scope).** Its two thresholds are knife-edge: (1 − 2/209)·19/23 = 9/11 and (1 − 48/209)·19/23 = 7/11 exactly. They are valid only because δ > 19/23 strictly; SPLICE's explicit margin supplies this.

## Reliance and residual uncertainty

- **Checked only as interfaces, not independently:**
  - Bourgain–Gamburd and the MINWIND §8.1 row-growth estimate.
  - MINWIND §8.2–3 compactness (ineffective).
  - WINDSEMI (32) with bounded multiplicity, and the §19.7 prefix thinning.
  - EISEN §§5,8: ±log p at slit ends, O(1) crossings per quadruple, and odd returns at small primes.
  - The block-distortion step of WINDSEMI §19.6.
- **Depth of my own check.** Everything else in §§2–8 and §13 I checked by reading and re-deriving each estimate. I found no hidden dependence of the R-exponents on K or b, no averaging leak, and no missing hypothesis beyond F1–F10.
- **Residual risk.** The text is very compressed, so the main remaining risk is a mistake in a "routine" geometric claim I accepted after a sanity check, for example bounded cusp-pair multiplicity per cell or O(R⁴) cells per tile. I consider that risk low.

## Not covered

- FLOW §§9–12 and §§14–18 (the other reviewer's), `scripts/z120_flow_masks.py`, and UNWIND's geometry.
- SPLICE outside §7.1.
- Lean, and any external priority check.
