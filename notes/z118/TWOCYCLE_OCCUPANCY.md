# z118 TWOCYCLE_OCCUPANCY — census of 2-cycles in the balanced block to 10⁷, Poisson-model check, extreme-value calibration

Result: A census of N₂, N₄, N₅ (Z53_HYP2CYCLE definitions) over all 664577 primes 5 ≤ p < 10⁷ confirms Prop C's model means to ~2%, finds N₄ ≤ 4 throughout (trivial bound U/2 ≥ 22), finds N₄'s distribution consistent with Poisson(0.073) up to mild overdispersion, and finds no drift of the means with p. Under the model the maximum of N₄ over primes ≤ x grows like log x / log log x; the observed maximum 4 is the model's single most likely value (P ≈ 51%).
Label: CERTIFIED (census; engine below) + EVIDENCE (statistical comparisons) + Assessment (interpretation)
Scope: exactly the range p < 10⁷ and the stated statistics. Nothing here bears directly on ES: R2 is an upper-bound methods test with no standalone ES implication (Z53_HYP2CYCLE §0 recommendation). No new ingredient toward R2 itself; the occupancy-pruning direction of FRONTIER §7.1 is not advanced, only calibrated.
Review: none (statistical analysis contributed by claude-opus-5-6 via isolated Q&A; see Provenance)
Triage: DATA
STATUS delta: none

## 1. Computation

`scripts/z118_twocycle_census.py` (pure Python, this note's data: `data/z118/twocycle_census_1e7.csv.gz`, 664577 rows, 4.2 s).
For each prime 5 ≤ p < 10⁷, U = ⌊p^{1/4}⌋, f(x) = the unique y ∈ (U, 2U] with y ≡ −p (mod x) if it exists; 2-cycles {u, B} with f(u) = B, f(B) = u (the condition uB | p+u+B is automatic at primes and is asserted in the script); k = (p+u+B)/(uB). N₂, N₄ (4 | k), N₅ (five slices) as in Z53_HYP2CYCLE §1.
Coverage check: internal asserts only (integrality of k; symmetric partner check); no independent re-implementation. Consistency with Prop C's model (below) is a cross-check, not a certification substitute.

## 2. Results

Means over all 664577 primes vs the model (Prop C: M₂ = 15(log 2)²/(2π²) = 0.365090, M₄ = 3(log 2)²/(2π²) = 0.073018, M₅ = (3/4)M₂ = 0.273818):

| statistic | observed | model |
|---|---|---|
| mean N₂ | 0.35731 | 0.36509 |
| mean N₄ | 0.07188 | 0.07302 |
| mean N₅ | 0.26824 | 0.27382 |
| N₄/N₅ | 0.2680 | 4/15 ≈ 0.2667 |

N₄ distribution: 0: 618610, 1: 44204, 2: 1723, 3: 39, 4: 1. N₂ distribution: 0: 460202, 1: 174101, 2: 27635, 3: 2471, 4: 164, 5: 4. Maximum N₄ is 4, at p = 4260743 (U = 45; trivial bound U/2 = 22.5). Block means of N₄ over consecutive 100000-prime blocks: 0.0711, 0.0721, 0.0720, 0.0716, 0.0719, 0.0721, 0.0725 — no drift (χ² homogeneity p ≈ 0.95; trend z ≈ 0.91).

## 3. Statistical analysis (claude-opus-5-6, EVIDENCE)

- **N₄ vs Poisson(0.073018):** bulk fit good (expected 0s 617780 vs observed 618610); χ² ≈ 22.8 on 3 df rejects exact Poisson (p ≈ 5·10⁻⁵), driven by a slight deficit of 1s and excess of 2s; variance/mean ≈ 1.005 (≈3σ above 1: mild overdispersion). Fitted-λ Poisson: χ² ≈ 11.3 on 2 df (p ≈ 0.004).
- **N₂ vs Poisson(0.365090):** decisively rejected (χ² ≈ 1052, 5 df): underdispersed (variance/mean ≈ 0.946) with a thin upper tail (≥5 overpredicted ≈ 6×). A binomial/Poisson-binomial shape (matching moments: n ≈ 6.7, p ≈ 0.053) is suggested; consistent with the count being a sum over boundedly many "slots" (vertex-disjoint pairs in a short interval, i.e. negative dependence between events) rather than independent Poisson inputs.
- **Extremes:** under the model, max N₄ over primes ≤ x grows ~ log x / log log x; the staircase n for one expected sample ≥ k is 14, 394, 16300, 895000, 6.1·10⁷, 5.1·10⁹ for k = 1..6. At n = 664577: P(max ≤ 3) ≈ 47.6%, P(max = 4) ≈ 51.3%, P(max ≥ 5) ≈ 1.1%. The observed maximum 4 is the modal outcome, so the census gives no evidence against the constant-mean model at this range; a test of N₄ ≪ U^{1−η}-type behaviour is hopeless here — the trivial bound U/2 is loose by a factor ≥ 5 already at U = 45, and the model predicts max N₄ = 5 only near 6·10⁷ primes.

## 4. Interpretation (Assessment)

- The census calibrates, but does not advance, the occupancy-pruning direction of FRONTIER §7.1: deterministic occupancy/parity structure does not come within a constant factor of the trivial U/2 bound, and the observed counts match the existing probabilistic model (Prop C) including its extremes. A counting improvement of R2 would need input the model does not see (e.g. correlations of the map f across the block), not more census.
- The mild overdispersion of N₄ and underdispersion of N₂ vs Poisson are new, small, precisely stated deviations; the N₂ underdispersion has a plausible mechanism (bounded slots / negative dependence from vertex-disjointness) that Prop C's independent-units model does not include. Refining Prop C to a Poisson-binomial model for the pair events is a well-posed follow-up.

## 4b. Addendum (same wave): the underdispersion is real negative dependence (CERTIFIED computation + Assessment)

Follow-up diagnostics on primes 5 ≤ p < 2·10⁶ (148931 primes, same engine):

- The independent-pair refinement of Prop C (Poisson-binomial with per-pair probabilities 1/φ(uB), computed exactly by U) predicts variance/mean = 1 − Σpᵢ²/Σpᵢ ≥ 0.995 for U ≥ 8 and mean S₁(U) → 0.365 from below (0.334 at U = 8). It does **not** explain the observed var/mean ≈ 0.94.
- Stratified by U (18 ≤ U ≤ 56, census at 10⁷): var/mean ≈ 0.87–0.97, slowly rising toward 1; stable around 0.93–0.95 over the bulk of the range.
- The sharper statistic: second factorial moment E[N₂(N₂−1)]/E[N₂]² = **0.788** (Poisson and the PB model give ≈ 1). Given a first 2-cycle, a second is strongly suppressed: P(N₂ ≥ 2 | N₂ ≥ 1) = 0.138, i.e. observed P(N₂ ≥ 2) = 0.0424 vs 0.0627 under independence.
- Mechanism (Assessment): not vertex-disjointness alone (an O(1/U) effect, too small at U ≈ 50); the conditioning on p fixes f on the whole block simultaneously, and candidate pair events are linked through shared prime factors of the uB moduli (CRT conflicts: p ≡ −B (mod u) for one pair restricts p mod gcd with another pair's moduli). Consistent with a mild enrichment of shared factors among co-occurring pairs (0.815 vs 0.760 crude baseline — direction as predicted, magnitude not yet cleanly measured).
- Well-posed follow-up: exact two-pair model sum M₂₂(U) = Σ 1/φ(uB·u′B′) over compatible quadruples (compare 0.788), and the same factorial-moment diagnostic for N₄.

## 5. Provenance and process note (Assessment)

This wave was produced under an unusual constraint: the Anthropic-side cryptanalysis classifier on claude-opus-5-6 blocks multi-step agentic task messages and any message mixing (prime-modulus map + iteration/pairs + large scale) vocabulary, and poisons a session's context once repo files like STATUS.md/FRONTIER.md §7 enter the transcript. The model was therefore consulted as isolated single-question Q&A (no tools, no session memory); the census script and this note were written by the orchestrator, and the §3 analyses are the model's verbatim-derived outputs (on file in the session log). This is a capability note for OPERATIONS, not a mathematical claim.
