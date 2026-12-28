# Hostile cross-model review D of z123 REDUCE R2 §§11–14 (deterministic taper on rational phase cycles)

Reviewer: Opus 5.5 (Claude). Author lane: Astra (GPT). Target: `1a4db76ea:notes/z123/REDUCE.md`, the §0 R2-extension
lines and §§11–14 (`git diff 025cd1ec0..1a4db76ea`; that diff touches only this note). §§7–9 (the stability theorem) are
used as a black box; they are audited separately. Relevance is judged against `9c6d27391:notes/z123/FREEFORM.md` §§6–9.

## Verdict

**ACCEPT-WITH-FIXES.** I found no mathematical error in §§11–14. The gauge transport, the parabolic identity (11) with
its invariant, the `O(H)` divergence at the ramp references, the two-way dwell bounds and the charging behind (10) all
check out. The fixed constants can be chosen in an order with no circularity, and I reconstruct that order below. The
fixes concern the interface with FREEFORM (one property FREEFORM §9 lists is not stated), scope wording, label and triage
lines, and notation clashes.

No CLAIMED proof of ES, and no major flaw. This is a local technical lemma. Its weight comes from being an input to
FREEFORM Round 2, which is CLAIMED (`r≪p^ε`, a relaxation, not ES).

## Coverage

* **Read line by line:** the §0 R2 lines, and §§11, 12, 13 and 14.
* **Checked by hand:**
  * the finite-orbit claim of §11;
  * the §12 truncation bounds (product of heights `≤1/h²≤m`, the equal-sign bound `e^R`, and at most one horoball above
    height 1 per chart);
  * the transport identity and the return conjugation of §13;
  * nontriviality of T and its type;
  * the bounds `|a−d|≤H√(1+2L)` and `a+d=2+O(H²)`;
  * the ramp-only weight changes, the parabolic three-point interpolation and the hyperbolic algebraic-norm bound;
  * the charging count behind (10);
  * the constant order.
* **Replayed** (uv, `ulimit -v 2e6`, each under 90 s, scripts in `/tmp/rv`, not committed; their essentials are restated
  here):
  1. sympy: (11) for `T^{−j}ET^{j}`, `T=[[1,λ],[0,1]]`, and invariance of `(a−d)²+4bc`. Both hold.
  2. Every one of 300 random words in `A^{±1},B^{±1}` has trace ≡ 2 (mod 4).
  3. For 200 random integral L with `det L=m>0` and γ in `Γ(2m)`, `Lγ adj(L)/m` is integral and ≡ I (mod 2). This is the
     §11 stabilizer claim.
  4. Five hyperbolic T in `⟨A,B⟩` (traces −6, −6, −10, 10, 10), with 300 random integral M each. In an eigenbasis with
     conjugate eigenvectors, the product of the two off-diagonals of `G⁻¹MG` times `(det G)²` is always a nonzero
     integer, or zero exactly when M commutes with T. Polynomials in T give two zero off-diagonals. This confirms the
     §14 lower bound `|bc| ≥ 1/(m₀p|(det G)²|)`.
  5. Parabolic dwell: 2·10⁴ random `E=exp(X)` with `‖E−I‖<L/20` and `L=.05`. The number m of consecutive returns
     inside `L/3` satisfies `m√S/√(L+L²) ≤ 1.34`, consistent with `m≪1/H` for `S>H²`.
  6. Slow taper: for `S≤H²` and `|b|<L/2`, one return changes `ψ(|b|)` by at most `5.97·H/L`. The theoretical bound is
     `6(√(1+2L)+H)·H/L`.
* **Not checked:**
  * §§1–10, including the stability theorem §§7–9, used exactly as stated;
  * UNWIND §2 (the high-arc rule) and the prime-level balance sentence of §11 ("private terminal heights and common sides
    have phases outside the band");
  * STRIP; FREEFORM §§6–9 internals beyond the interface; measurability beyond the stated piecewise-constant structure.
* **No end-to-end check:** FREEFORM at `9c6d27391` cites §§10–11 that do not exist there yet, so the final use of this
  lemma could not be audited.

## Main deductions, line by line

**§11 setup.**
* The finite orbit holds. `Γ(2)Cγ=Γ(2)C` iff `CγC⁻¹∈Γ(2)`. With `C=L/√det L` and `γ≡I (mod 2 det L)`,
  `LγadjL/detL = I+2·(integral)`. Replay 3 confirms this.
* The hypothesis passes to all representatives because §7 allows level-two changes of chart on both sides.
* The sandwich consequence (an open limiting overlap with a strict interior point excludes sandwiches at small tolerance)
  is sound by the limit argument given.

**§12 finite list.**
* The truncation is correct.
  * Distinct vertices, both heights above 1: straightening to `w=−1/(h²z)` gives `Y₁Y₂=(Im z)²/(h²|z|²)≤1/h²`, and
    `h≥1/√m` since the entries lie in `ℤ/√m`.
  * Identified vertices with opposite signs: the constant phases `±log d²` are finite in number (`d=δ/√m`, `δ|m`) and
    are deleted.
  * Equal signs: the product is at most `e^R`.
  * One height at most 1: the other is at most `e^R`. Horoballs of height 1 in one chart are disjoint, so this is the
    only remaining case.
* Compactness of the transporting matrices, together with the bounded denominators, gives finiteness.
* The rational map `C_{i+1}=Y_i⁻¹C_iX_i` is a permutation, by inverse pairing.
* Inner incidences lie near active states: Z is canonical per cell (simultaneous lift changes cancel), a lift through a
  bounded set of left `Γ(2)` elements picks the nearest representative, and stability gives the same active ports
  uniformly over the closed retained band.
* The reference has a strict point with heights `<J′`. This follows from convexity of `P∩C⁻¹P` and `J′>J` strictly, so
  J′ need not grow with the periods. Correct.

**§13 transport.**
* `E=P_iC_i⁻¹ZP_i⁻¹=C₀⁻¹Q_iZP_i⁻¹` with `Q_i=Y₀⋯Y_{i−1}`. This is invariant under `Z→Y_i⁻¹ZX_i`.
* At the return, `Q_n=C₀TC₀⁻¹`, so the new error is `T⁻¹ET`. Correct.
* `T≠I` projectively: `T=I` would force the nonempty one-sign word `Q_n=I`.
* Every element of `Γ(2)` has trace ≡ 2 (mod 4), so T is hyperbolic or parabolic.
* **Hyperbolic deletion.** E commutes with T, so E is constant along the itinerary. The actual orbit therefore stays in
  the ball forever. In a finite graph that orbit is a whole actual cycle, so the deletion has zero divergence. Correct.
* **Parabolic taper.**
  * (11) and `S=|tr²E−4|+|c|` were replayed.
  * The slow-state bounds hold: `|c|≤H²`, `(a−d)²≤S+4|b||c|≤H²(1+2L)`, and `(a+d)²−4=(a−d)²+4bc`, so `a+d=2+O(H²)` on
    the lift near I. Hence `‖E−I‖<L`, so the predecessor and successor are in the ball with the same S. There is no jump
    at the boundary of the ball.
  * Weight changes occur only at references with `|b|∈[L/3−O(H),L/2+O(H)]`, which are ordinary. The cost is
    `Lip(ψ)·O(H)=O(H/L)` per port, and there are at most 8 ports.

**§14 dwell.**
* A positive inner visit is neither slow (that would give `ψ(|b|)=0` because `|b|<L/20`) nor commuting-hyperbolic.
* Parabolic: three-point interpolation gives `|c|≪L/m²` and `|a−d|≪L/m`, so `S≪(L+L²)/m²`. With `S>H²` this gives
  `m≪1/H`.
* Hyperbolic: conjugate eigenvectors give off-diagonal numerators `α=det[v,Mv]∈O_K` and its conjugate, with
  `(det G)²∈ℚ`. The product is `N(α)/((det G)²m₀p)`, and it is zero only if both entries vanish (commutation).
  Replay 4 confirms this. So each entry is `≫1/p` in the C₁L ball, which gives `O(log p)` returns each way.
* Charging: back-exit reference in X, or a cut edge on an itinerary of weight 1. Each port or edge has a unique forward
  trajectory, so it receives `O(1/H)` charges per phase. Integrating gives (10).

**Fixed constant order (reconstructed; consistent).**
1. R, D, J, then `J′>J`.
2. ℒ, ρ.
3. The finite active list (it is independent of the hole widths).
4. The phase holes.
5. The stability neighbourhoods and the reference strict points.
6. The per-cycle bases and C₁ (finitely many permutations, hence finitely many T).
7. L.
8. The sandwich tolerance.
9. r.
10. `H=p^{−3ξ}`, p large.

None of these constants depends on p or on the cut.

**No hidden loss.**
* The divergence of the taper is supported on ordinary cells at `O(H)` each, and the hyperbolic deletion has none.
* (10) charges only to `N(X)` and the two-way `w*` cut mass.
* `w*=w` on edges with labels outside ρ and on high passages with `h<H`. So FREEFORM's `P_i≫Q_i` survives.

## Stress points that held

* An actual edge cannot belong to two states: matrix neighbourhoods are disjoint and the port is fixed.
* A matrix revisited in one cycle at different ports gives different `P_i`. Each edge is still well defined.
* One nonzero off-diagonal with the other zero (a non-escaping hyperbolic orbit) is impossible, by the norm argument. This
  is slightly sharper than FREEFORM §9's "nonzero expanding entry".
* The chi-cover sheet and signs play no role: the weights read only Z and the port, and the lifts lie near I.
* An outgoing ramp at a reference whose predecessor lies outside the ball: (11) at `j=−1` puts the predecessor inside.

## Relevance to FREEFORM's random taper (`9c6d27391` §9)

REDUCE replaces FREEFORM's block-based construction with a per-state, cut-independent and deterministic one:
* only slow parabolic states are tapered, by ψ;
* commuting hyperbolic orbits are deleted as whole actual cycles;
* fast passages are kept and charged by their bounded two-way dwell.

FREEFORM's construction picked random endpoints among the norm-band reference visits and deleted the middle of each long
block.

REDUCE's version avoids three of FREEFORM's devices: block maximality with the extrapolated norms at `−1,n+1`, the "bad
visits left behind" bookkeeping, and expectation over random endpoints. It delivers:
* FREEFORM (6) line 2 for the taper part, via `N≪Q_{i+1}` from FREEFORM (7);
* line 3 restricted to **inner tails**.

It does **not** deliver the rest of `V_i(X)`: sandwich tails, ordinary tails (trivially at most `8N`), and high-arc and
non-J-compact tails near ℒ. REDUCE §14's last sentence admits this.

## Required fixes

1. **§11 Taper lemma, interface (medium).** FREEFORM §9's first bullet also requires that no incident edge at a J′-compact
   sandwich is changed (protection, FREEFORM §8).
   * The REDUCE lemma does not state this.
   * The tools are present: §12 says "all these neighborhoods admit strict joint points", and §11's sandwich consequence
     applies.
   * Add the bullet "no changed incidence has a sandwich end (for sufficiently small tolerance)" with that one-line proof,
     or state explicitly that FREEFORM's use does not need it.
2. **§0 R2 extension (minor scope).**
   * "Every retained inner compact visit has ordinary … visits within `O(1/H)` steps" should read **"every inner visit
     with positive `w*`"**. Removed-hyperbolic and slow-parabolic inner visits have no such escape.
   * Add that the volume bound covers inner tails only, not FREEFORM's full `V_i(X)`.
3. **§0 R2 label (minor).** "PROVED rel." should name REDUCE §§7–9 explicitly (separately audited) as the input of
   §§11–14, together with the elementary algebraic-norm step of §14. Update "Review: none" to cite this review.
4. **§0 Triage (minor).**
   * BARRIER-SCOPED fits §§7–9, and §10 is METHOD-CX. §§11–14 are a positive technical lemma, not a barrier.
   * Mark §§11–14 as an input lemma whose triage follows FREEFORM Round 2 (CLAIMED). STATUS delta stays none.
5. **Notation (minor).** The following symbols are overloaded:
   * L is the §7 integral matrix and also the §13 radius (with `L₀` in §14);
   * m is the §12 denominators and also the §14 return count;
   * H is `p/K²` in §3 and also `p^{−3ξ}` in §11;
   * C means an arbitrary representative in §12.

   Rename the §13 radius and the §14 count, for example ℓ and k.
6. **Constant order (minor exposition).** §11 asks to "choose … tolerance and inner radius r" before L is introduced in
   §13. Add the explicit chain reconstructed above.

## Triage recommendation

The note's own triage line says BARRIER-SCOPED, which is wrong for §§11–14 (Fix 4). These sections are an input lemma
with no STATUS delta of their own, and their triage follows FREEFORM Round 2 (CLAIMED). The label can stay PROVED rel.
§§7–9 and UNWIND §2 once Fix 3 is made. §10 remains METHOD-CX.
