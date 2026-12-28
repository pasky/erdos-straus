# REVIEW_FREEFORM_OPUSC: hostile specialist review of FREEFORM round 2, §§6–7

Reviewer: Opus (Claude), cross-lab of the Astra author. Assigned pin: `d91677914`. Re-pinned by the director to
`23be3f5bf`, which adds §§8–11 and fixes the logistic band order (`git diff f6bac4fde..23be3f5bf`). Round-two diff
reviewed: `git diff af2ae9cab..d91677914` and `git diff d91677914..23be3f5bf -- notes/z123/FREEFORM.md`.

## Verdict

* **§§6–7 (assigned): ACCEPT-WITH-FIXES.** The interface is sound. I found no error that breaks the regular comparison
  (7), the marked-lattice construction of ℒ, the radius tests or the quantifier chain. The fixes below are about
  stating the constant order explicitly, making J′ dominate every cutoff it must cover, and labelling.
* **R-order remedy (§8 item 3 at `23be3f5bf`): ACCEPTED.** Details in §3.
* **Whole approach (odd winding relaxation only): no fatal flaw found** in a read-level pass of the §§8–10
  interface. The round-two claim `ν≪_ε p^ε` should stay **CLAIMED / HOLD** for STATUS until three things happen:
  (a) a dedicated audit of §§8–11 (and §12 once written); (b) reviews of the two load-bearing inputs, REDUCE R2 §§7–9
  and STRIP §§1–5, both of which say `Review: none`; (c) given the size of the step from `1/23` to `ε`, I recommend
  two independent full audits rather than the one the gate requires for a repository record.
* Not an ES claim, and not a winding-one claim. No proof of ES or eventual ES. Nothing here needed an immediate flag.

## 1. Coverage

Checked line by line:
* §6: the theorem statement, scope, inputs, and the logic of "why change the cut argument".
* §6.1: Q_i, the target inequality (6), and the hierarchy bookkeeping, compared against UNWIND (2)–(7).
* §7, all of it: the finite center list, the marked lattices, the retention of anchors, uniqueness of the weak pair,
  the comparison count, the common-slit exclusion, the ordinary-cell count, and "Constants so far".
* §8 item 3: the R remedy.
* The interface of §§8–10 with (6) and (7):
  * protection of Q_i edges and of sandwiches;
  * the hyperbolic and parabolic block lemmas, at the level of their key inequalities;
  * the divergence and volume accounting.
* §11: only the hierarchy-to-distance step and the supply ranges.

Sources read: REDUCE §§7–10 at `e30616671`, STRIP §§0–5 at `82ff013d9`, UNWIND §§0–4, MINWIND §8.

**Not checked:**
* the internal proofs of REDUCE §§7–9 (port and pairing stability) and of STRIP §§2–5, taken as stated;
* the §11 min-cost-flow residual argument and the multiplicity in detail;
* round-one §§1–5 (covered by other reports);
* §12, which is still being written;
* any upstream input (Bourgain–Gamburd, EISEN tables, pressure).

## 2. Main deductions checked (§§6–7)

1. **Where the gain comes from.** UNWIND's error `p^{1+ε}σ³` in its (2) has two sources:
   * labels with two nearly aligned pairs (UNWIND §1.2 trace count);
   * narrow cells charged at weight σ.

   Round two removes both. STRIP pays the sandwiches, and fixed-radius balls about the rational centers ℒ are handled
   dynamically (§§8–9). The cutoffs σ_i, ρ_i, r_i are then p-independent, so (6) holds with **no** p-dependent error.
   The hierarchy start `Q₀≫A`, the end `Q_m≪p` and `m>2/ξ` give a ratio `p^ξ` at some index, and the bins have
   `O(p^{4ξ})` levels. The bound does not depend on A (any `A≥p^a` works), which is consistent with "4/5 suffices" for
   existence. This is a coherent architecture.
2. **(7) proof.** I checked the following, each against UNWIND §1.3 and MINWIND §8.1:
   * The minority step: failures 2/100, first-step discard 1/4, returns `1/2+1/8`, leaving at least 0.105 of the
     minority mass going to the other side.
   * The mean-zero bound is applied on the full label set, per the UNWIND erratum.
   * The retained labels contain every ordinary cell's label, because the short-row cutoff admits all J′-compact
     labels.
   * The joining paths stay inside one f tile, so their f label is the ordinary one and they pass the ρ_{i+1} test.
3. **Uniqueness of the weak pair outside r_i.** By compactness and the finite lists, two pairs aligned within a
   tolerance τ′ in the limit give an exact two-pair match. Its three or more rational directions force C to be
   rational up to scale, so C∈ℒ. This is correct, **provided τ′ is a third tolerance chosen after r_i** (realized by
   σ_{i+1} through UNWIND §1.1's O(σ) alignment) and not the sandwich θ (see F1). Opposite orientation in UNWIND §1.1
   is equivalent to color-1-to-color-1 matching, because f arrows point to color 1 and g arrows away from it, so the
   centers satisfy REDUCE's hypothesis. The REDUCE type check then gives opposite arrows on every coincidence at C.
4. **Marked lattices.** The mod-2 point is real: a row lattice determines Z only up to left SL₂(ℤ), but the overlay
   colors are invariant only under left Γ(2). I checked:
   * the label point `Γ(2)DX/√p` is well defined on f labels, since for θ∈Θ⁺ one has `DθD⁻¹∈Γ(2)` (c≡0 mod 2p);
   * g recenterings in the ball are level-two words;
   * the right Γ(2)-orbit of a rational center is finite;
   * MINWIND's condition-2 retention transfers verbatim to the finite cover.

   The short-row test stays unmarked, which is correct.
5. **Common slits.** On a common slit `b₀=±log p` (the heights are in ratio p), whereas `|b₀|≤2log K` on a joint
   compact. So no fixed comparison ball meets a common slit at large p. Correct.
6. **Q₀ and the strong anchors.** Every rational-up-to-scale lattice has both a horizontal and a vertical row, while
   anchor limits have neither (§4 and MINWIND §8.2). So adding the projection of ℒ to the strong condition 2, after
   fixing K₀, is legitimate. The intermediate walk labels are bounded-step translates, so `ρ₀≪ρ_S/C_l` suffices.
   There is no circularity: K₀ depends only on η and l.
7. **The near-ℒ population is not exceptional. This is the crux and should be said explicitly.** Label points are
   rational lattices of determinant p, equidistributed as Hecke points. A fixed radius r about one center therefore
   holds `≍r³p` labels for `r≫p^{-1/4}`. Below that scale the count is lumpy, matching UNWIND §1.2's
   `(1+σ²√p)(1+σ√p)`.

   Replay: for the Hecke row lattices `p^{-1/2}ℤ²[[1,t],[0,p]]`, counting those within Frobenius distance r of ℤ²
   (unmarked; Gauss reduction, then sign, swap and ±1 shear choices):

   | p | r | count | count/(r³p) |
   |---|---|---|---|
   | 100003 | 0.2 | 1484 | 1.85 |
   | 100003 | 0.1 | 100 | 1.0 |
   | 100003 | 0.05 | 0 | lumpy regime (`r²√p<1`) |
   | 10007 | 0.2 | 164 | 2.05 |

   This was a 30-line inline script, run under `ulimit -v 900000` and `timeout 90` with
   `uv run --offline --no-project python`; it is not committed.

   So (7) together with §§8–10 must handle a **positive proportion** of all labels without any counting. The entire
   exponent gain rests on the block analysis of §§8–9. Any failure there, such as long shadowing that is neither
   periodic nor tapered, would take the bound back to a power of p. This is consistent with the note's sentence
   "no estimate on the total population", but it deserves a one-line remark and a falsifier note (F6).

## 3. The R remedy (§8 item 3)

Claim: with `R=2log K_i+1` (any `R≥2log K_i+1` works), a K_i-compact segment carries a phase with `|b₀|≤2log K_i`.
This holds because `|B|` is at most the log of the maximal level-one cusp height in each chart.

Consider its F(b₀)-interval, which has length μ≤1:
* if the interval stays inside `[−R,R]`, the band holds all of μ;
* otherwise it covers `[R−1,R]` or `[−R,−R+1]`, so the band holds at least `c_i=F(R)−F(R−1)≥c_iμ`.

The same holds under the terminal convention, with heights 0 and 1 standing for u=±∞. If the holes have total F-mass
below `c_iσ_i/2`, every Q_i edge keeps at least `c_iμ/2` before deletions, and `c_iμ/2−O(H)≫μ` because σ_i is fixed
and H→0.

Ordering: R_i depends only on K_i, which is fixed in the first pass, so R_i comes before σ_i (σ_i is chosen at stage
i−1). The holes depend on 𝒞, h₀ and b, none of which depends on σ_i, so they come after it. **Accepted.**

One nit: §7 still says "R sufficiently large for K_i". Replace it with the explicit `R=2log K_i+1`. Also state that R
is never enlarged after σ_i; for example, UNWIND §3's "R large in terms of K" needs nothing more.

## 4. Required fixes (by location)

* **F1 (§7 "Constants so far", §8 item 4): one explicit order list.** It currently reads "holes, θ, r_i, σ_{i+1},
  ρ_{i+1}". It omits L, which comes between the holes and θ, and it omits the pair-uniqueness tolerance τ′(r_i). In
  "Retaining anchors", "sufficiently small tolerance" (that is, τ′) and "the given sandwich tolerance" (that is, θ)
  are two different quantities and must be named apart.

  Write the chain once:
  1. K_i, R_i, D₁, J, J′, l, η, balls, lists (all i);
  2. ℒ;
  3. ρ₀, σ₀;
  4. per stage: 𝒞₀, h₀, b, 𝒞, holes, L≪ρ_i, θ, r_i≪L, τ′(r_i), σ_{i+1} (weak pairs τ′-aligned), and
     `ρ_{i+1}≪r_i/C_l`.
* **F2 (§7 first paragraph): make J′ dominate every cutoff it must cover.** Require
  `J′≥max(2J, J_STRIP(J₀=J, K=K_i), K_i)`. At present only `J′≥2J` appears in §7, and STRIP's enlarged J appears only
  in §8. The lists, K_{i+1} and ℒ depend on J′, so this must be fixed before ℒ is built.
* **F3 (§6.1): define ℒ and the radius tests on the marked space from the start.** §6.1 defines ℒ and the
  neighborhoods on unmarked lattices (`Λ₀exp(E)`), and §7 then redefines them on the marked space. Define them once on
  `Γ(2)\PSL₂(ℝ)` with `E=log(C⁻¹Z)` (right convention, MINWIND's norm), as §8 item 1 uses. Note that the short-row
  test alone is unmarked.
* **F4 (§7 "Retaining anchors"): cite the correct mechanism.** "Failure ≤2/100 … shrink r_i as needed" is correct,
  but the mechanism is MINWIND condition 2's adjoint growth (landing within r_i from outside r_i needs a growth
  exception), together with disjoint l-step patches. It is not continuity, which would only give `r_i/C_l`. Cite it
  that way.
* **F5 (§7): state the orientation–color equivalence.** UNWIND §1.1's opposite orientation is equivalent to
  color-1-to-color-1 matching. This is what puts every limit center under REDUCE's hypothesis and type check.
* **F6 (§0, §6): labels, scope and falsifier.**
  * The round-2 paragraph in §0 must name REDUCE R2 §§7–9 and STRIP §§1–5 as **unreviewed, load-bearing** inputs.
  * Part 2 in §0 must carry `min(U,K)≤p^{1/2−κ}` with κ-dependent constants. It currently says "any prescribed
    negative cell of §6".
  * Add the remark from §2 item 7 that the near-ℒ labels are a positive proportion `≍r³p`. The improvement stands or
    falls with §§8–9's block analysis, which is the right falsifier target for later audits.
  * Triage "round 2 candidate RECORD" is acceptable. The STATUS delta should wait for the inputs to be reviewed.
* **F7 (§6 Inputs): give the multiplicity's exponent its own input.** "The original 4/5 input suffices" is correct
  for existence only. §11's multiplicity at `p^{19/23}` uses the replayed 19/23 pressure; §11 already says so, so
  mirror it in §6.

## 5. Stress tests on the §§8–10 interface (read level, for the next auditors)

**Passed:**
* **X is nontrivial.** Positive reduced words in a free, torsion-free Γ(2)/± are hyperbolic or parabolic. A period
  made only of g steps or only of f steps contradicts `Y⁻¹CX=C`.
* **Hyperbolic blocks.** The off-diagonals of `E=C⁻¹Z` in the eigenbasis are algebraic of size at least `p^{-O(1)}`,
  by a nonzero integral norm with conjugates `O(√p)`. Both-direction bounds:
  * `|e₊⁰|λ^{2n}≤L` and `|e₋ⁿ|λ^{2n}≤L`;
  * both zero forces exact periodicity, so the block is a whole cycle and is deleted;
  * otherwise `n=O(log p)≤1/H`.
* **Parabolic blocks.**
  * `B_j` is quadratic in j.
  * The extrapolated norms at −1 and n+1 are at least cL, by maximality and stability.
  * Markov interpolation gives slope `O(L/n)`, hence `≫n` visits in `[cL/3,cL/2]` before the first and after the last
    bad visit.
  * These visits are ordinary, using marked disjointness, the 2J witness, and sandwich protection.
  * The endpoint mass is `O(1/n)=O(H)`.
* **Q_i protection.** With `L≪ρ_i` and a one-step margin, every tapered edge has both f labels inside ρ_i.
* **Horocyclic compact "shoulders" of long parabolic passages.** I raised this myself. Away from ℒ the shoulders are
  ordinary J′-compact cells, already paid by (7). Near ℒ they are the parabolic blocks. No gap.

**Open (outside my scope):**
* §10's claim that consecutive bad events are within b steps, hence in one block, relies on §8 item 2's
  `h≥h₀` for whole arcs at bad cells. That in turn rests on REDUCE §9's h lower bound applied to every cell of a
  b-step arc.
* The measurability and averaging of the taper. The per-cell O(1) occurrence bound I checked (at most 8 incidences).
* §11's residual-cut nesting with the stage-i minority switch.

## 6. Triage

* §§6–7: interface lemmas, no separate STATUS item.
* Round 2 overall: candidate RECORD on the odd-winding relaxation, superseding `1/23` by `ε`. **HOLD** for STATUS
  pending the audits of §§8–12 and the reviews of REDUCE R2 and STRIP (gate §3; two audits recommended). No barrier
  in FRONTIER contradicts `p^ε`.
* Scope as stated: ineffective, odd winding only, not winding one, Type II or ES.
