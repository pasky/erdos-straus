# THREE — assembly of the proposed third strict transfer

## §0

Result: At each sufficiently large hard prime, three successive strict whole-debt decreases through four selected unrestricted minima follow from the two marked determinant estimates and the indicated input stack.

Label: CONDITIONAL on the analytic and arithmetic inputs below, in particular [INTERSECT](INTERSECT.md) (1) and (9), [SIDESTEP](SIDESTEP.md) (4), Dirichlet GRH (external Lean verification reported in [z84 LIT_SCOUT](../z84/LIT_SCOUT.md) §2; unrefereed) and the internals of Hughes [arXiv:2612.15815v1](https://arxiv.org/abs/2612.15815v1) as adapted in the notes. There are proposed proofs of these estimates, not invocations of a stated theorem at these parameters. No formal check of the adaptations.

Scope: Minimize over both types, all lifts and all credits separately at each chosen level. An exhibited minimizer pays the preceding debt, not necessarily every minimizer. No decrease of the minimum over levels, cumulative credit, compactness or iteration from an arbitrary state. No payment at debt one or ES conclusion. Numerically vacuous; no effective onset.

Review: none.

Triage: NULL for STATUS (conditional pointwise partial transfer).

STATUS delta: none.

|Screen|Where|
|---|---|
|F1 odd squares|No split prime of class 3 mod 4 at launch for a unit square. Both negative product bits fail.|
|F2 numerator eight|4 is a square; `4bs−1` gives product parity for all divisors of bs. No even-factor assertion or prediction at 131,241.|
|F3 composites|Prime p used in twists and exact gcds. No prediction at 4545.|
|F4 restricted|Not even an integral triple, no restricted prediction at 409,2521,3361.|

The input prime stays fixed, also near squares. The large counts are of unpaid minima: no inference at a last tied divisor. This is a dependency and scope check for [REACH](REACH.md) (4), not a second proof of its component estimates.

## 1. Target and common parameters

Let p be prime in `{1,121,169,289,361,529} mod 840`, `L=log p`, `w=log L`, `X=p^.05`. At a direct `k≡3 mod 4`, `0<k<p`, `x=(p+k)/4`, use positive integers `G|x, u`, with `k|T+4Gu²` for `T=1` or p, `d′=(u,x/G)`, credit `Gd′` and debt `u/d′`.

**Conditional conclusion.** There are four Type II (`T=p`) lifts with (credit, minimum debt)

    (1,H) → (H,b) → (bs,c) → (cj,z),
    H>4b,    X<b<2X,    X/4<c<X/2,    X L^−.005<z<2X L^−.005.

One gets at least `X L^−.391` distinct b and `X L^−1.80` distinct c, not a product count. Even the final minimum is `p^(.05+o(1))`.

Use the growing partition in REACH §1: `η=w^−.02`, `⌈w^.1⌉` blocks, lower prime cutoff `L^(10⁹)`, upper `exp(L/exp(w^.98))`. Omit the `K=⌈w^.3⌉` bands with first log-scale `exp(w^.7)` and successive ratio 16, and also the divisors of `1+64p g s²`, `s≤L`, when testing the polynomial `c²+4pg` (take g=1 at launch). For a single fixed g this last deletion costs `o(1)` reciprocal mass. The choices are fixed before each test. Take `d=⌊.002 w/log w⌋`, D the product of d primes from `(w²,2w²]` by PNT, so `D=L^(.004+o(1))`.

## 2. Interfaces

Use the indicated provisions of the following notes and the inputs in their §0s. The pins are for the initial assembly, before final edits.

* **First two moves.** [MESH](MESH.md) `dd56f954c`, with `B=D, b≡0 mod D, g₀=1`, supplies the incoming weight and its deletion rule. [MANY](MANY.md) `889501821` §2 (H) is [INTERSECT](INTERSECT.md) `22980de09` (1): the extra polynomial tests in the rational argument mark at most three classes avoiding 0 and the negative shift at each retained prime, and the large-prime twists and `4suB` are in range. The letter u here indexes the second multiplier, not the lift root. MANY §§1–6 then give REACH (A), with at least `2^{2d/3−o(d)}` successful s before selecting a tuple. In particular `n=4bs−1 | c²+4pg` for some `g|D`. The same D works throughout; no uniformity across a bank chosen retrospectively is needed.
* **Final sign test.** Use the **Single** convention of [SIDESTEP](SIDESTEP.md) `c8f7eced4` with the upper-subinterval requirement, not the alternative with an extra anchor. Its (FR) follows from INTERSECT §§6–10 (9) by the corollary there. Both copies share the list W of hits at the negative shift. Drawing ordinary lists independently instead of conditionally off W changes the product law by at most `O(∑_{r≥L^(10⁹)} r^−2)`, absorbed by the absolute raw estimate. Only m, m′, the two band products and these observed lists enter the centered multiplier; the unrestricted h-weight has been removed by Cauchy. The two rough β choices and short m-range are exactly those in SIDESTEP §5. Its unmasked estimate (4) and Jensen give the remaining mean, and §7 gives its (H), distinct from MANY's (H).
* **Transfer back to c.** SIDESTEP §§1–3 now give [REACH](REACH.md) `8db1013c0` (B) for the growing partition at each `g|D`: the saving beyond `I` is at least `.5−(log 2−.68)−.07+o(1)>.405` (for the capped column count use `.9 log 2>.5`). The additive `O(X L^−7)` is harmless at `I≤1.80`. The resulting complementary label has at least `⌊.995w⌋` medium primes occurring to exponent one, with a squarefree correction dividing c. Only the required giant cofactor is prime by the Single test.
* **No independent selection assumption.** Apply REACH §§2–3: choose one incoming tuple per b. Summing its inverse estimate (5) over `2^d=L^{o(1)}` corrections loses at most `O(X L^−.399)` tuples, smaller than the `X L^{−(2 log 2−1)−.004−o(1)}` available. The final compatible label and [COVER](COVER.md) §§1–2 at `.995 log 2>.686` yield the z interval. REACH (4) and the [CHARGE](../z129/CHARGE.md) §3 locks give the stated assertion. ∎

The last step uses a correction made out of the **actual** factors of c, not the fixed divisors of D. There is no comparable control here on the multiplicity at z, let alone a stopping rule at one.
