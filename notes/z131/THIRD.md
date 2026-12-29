# THIRD — dense starts of two-drop tails, with the first correction fixed

## §0

Result: At every sufficiently large hard prime, for each fixed ε>0, at least `X/(log p)^ε` **distinct starting debts** `b∈(X,2X)`, `X=p^.05`, admit two consecutive strict whole-debt drops through unrestricted minima. The first transfer uses coefficient 1. We can attach an earlier minimum H in any fixed power band below `X^.5`, credited in full **on a rise** to b.

Label: PROVED relative to the pins in §1 and their inputs, including Dirichlet GRH (external Lean check reported in [z84 LIT_SCOUT](../z84/LIT_SCOUT.md) §2; unrefereed), Hughes arXiv:2612.15815v1 **as adapted in CORREL** (unrefereed), PNT, Mertens, Stirling, CRT, elementary moments and Bonferroni. No effective onset.

Scope: At each selected direct level, both types, all credits and lifts. An exhibited minimizer pays the preceding debt. The minimum is not over levels. **Not three drops**, not a net fall from H, not compact or cumulative, no debt one or ES claim.

Review: none.

Triage: NULL (pointwise partial transfer).

STATUS delta: none.

|Screen|Where|
|---|---|
|F1 odd squares|No split launch prime in the class 3 mod 4 at an odd unit square. The negative bit in the last step would fail too.|
|F2 numerator eight|The square coefficient 4 and labels `4bs−1` give the precise parities used here. No added even-factor condition or claim at 131,241.|
|F3 composites|Prime p used in the character projections and gcds. No prediction at 4545.|
|F4 restricted|Not even an integral triple, much less ★, López or II₁ at 409,2521,3361.|

All sampling, even at near squares, fixes p. The large counts are of unpaid minima. No existence of a final divisor in the tied class is inferred.

## 1. Statement and idea

For p prime in `{1,121,169,289,361,529} mod 840`, put `L=log p`, `w=log L`, `X=p^.05`, `Y=X L^−.02`. At `0<k<p`, `k≡3 mod 4`, `x=(p+k)/4`, minimize over positive integers

    T=1 (I) or p (II),     G|x,     k|T+4Gu²,
    d=(u,x/G),     credit Gd,     debt u/d.

**Theorem.** For every fixed `ε>0, 0<α<β<1/2` and all sufficiently large p, at least `X L^−ε` distinct b occur in four Type II lifts attaining the unrestricted minima with respective (credit, debt)

    (1,H) → (H,b) → (bs,c) → (cj,h),                               (1)
    X^α < H < X^β,      1.6X<b<1.9X,      X<c<1.25X,      Y<h<2Y.

Here `s≤L^.694, j≤L^.57`. The first three lifts have `G=1`. For the last lift there are at least `L^.55` distinct choices of j after the other lifts are fixed. In particular b itself is an unrestricted minimum. H is **less than h**, so only the last two arrows are strict decreases.

Compare [TWO](TWO.md) `1f084f40f` and [DUAL](DUAL.md) §5: those count **middle** debts. Counting starts by simply dividing their estimates by the maximal number of roots per first label can cost a fixed log power. Here use *many multipliers* up to almost the full entropy of the first label and count how few such labels can be fully split at one start. In the other direction, the first correction being fixed controls repeated c by a weight on `F(c)=c²+4p`. We do not count distinct final h.

Inputs: [DENSE](DENSE.md) `265005188` §§2–4 (including [BIT](../z129/BIT.md) §2), [FLIP](FLIP.md) `5adf09fca` §3.1 F-only variant, [COUNT](COUNT.md) `1aff9c7d1` §§2–3, [DUAL](DUAL.md) `08b2b42d6` §§1–3, [CORREL](CORREL.md) `48288297a` §§1–5, [COVER](COVER.md) `34d59edc1` §§1–3, [CHARGE](../z129/CHARGE.md) §3 at `a0563abc2`. We use the profile theorem of CORREL, not just its fixed .55 instance. The elementary thinning of multipliers below is related to [HARMONIC](HARMONIC.md) `52c05848a` §3; we give the estimates needed here.

## 2. A large supply of split labels

Let `ℓ=log 2`, `D(z)=1−z+z log z`, continuous at 0. Take a fixed `a<1` sufficiently close to 1, with

    δ=D(a)>0,   2δ<ε,   δ<10^−5,   η=δ/100,   τ=1−η,
    σ=τ a ℓ−η,    S=L^σ.

Make a fixed equal partition of `[0,τ]` of width `r≤δ/4000`. In `M=[L²⁰,exp(L^τ)]` use blocks by `(log log l)/w` for primes l, as in DENSE. A profiled P is squarefree on M with `⌊a r w⌋` primes in each block. It has `J=τ a w+O(1)` primes. Call an odd prime split if `−p` is a unit square there.

For `S<s≤2S` count labels

    n=4bs−1=Pq,     1.6X<b<1.9X,                                   (2)

where P is profiled, all its primes and the prime q split. Require `m=4H−1|b²+4p` for some prime m giving a launch as below, and that n admit at least one root

    n|c²+4p,     X<c<1.25X.                                         (3)

We count `(b,s)` just once. The lower bound is

    ≥ X L^{−η−τδ−η+o(1)}.                                           (4)

**Launch primes.** Use primes `4X^α<m<3X^β` split with `m≡3 mod 4`, such that `H=(m+1)/4` satisfies

    p+4H²≡0 mod t,    (H,(t+1)/4)=1

for some split prime `L⁸<t≤L¹⁶`, `t≡3 mod 8`. Their reciprocal sum is `≫_{α,β}1`. Indeed on every full dyad in that band DENSE §2's pooled old-lock argument applies with its factor P set to 1 and this m as the large prime. It uses only prime-character estimates on moduli `L^{O(1)}` with the split twist at p and the first two moments of the t-conditions; the relative progression errors are power-small as `m>X^α`. Thus a positive fraction on each dyad survives, and summing the reciprocal counts gives the assertion. Each such m exceeds P and `4s` eventually, since `P≤exp(J L^τ)=p^{o(1)}`.

**Insert m before the root selection.** For each s, split P and such m, choose one of the opposite unit roots for `b²≡−4p mod m` with `4bs≢1 mod m`. Prescribe q accordingly modulo m and require `Pq≡−1 mod 4s`. This is a reduced class mod `4sm`. Over the interval (2) for q, of length `≍Xs/P`, the split primes in that class number

    ≫ X/(P m L).

In fact they are also equidistributed on units modulo P to relative error `X^{β−1/2+o(1)}`: even the combined modulus `4smP≤X^{β+o(1)}` is admissible in the GRH prime-character error `O(√(Xs/P) L²)` for log weights. The quadratic projection remains nonprincipal on twisting by any character of that modulus by ramification at p. The endpoint ratios are bounded away from 1. This is the use of `β<1/2`.

By DENSE §4's random-translation argument, all but an `o(1)` fraction in this class have (3). Indeed `q mod P` supplies independent uniform inverse units in the CRT shifts under the uniform model. The arc for c has length `X/(4n)≫1/S`, exceeding `L^{−τ a ℓ+η/2}` by a growing factor. The estimate concerns every translate, so the orientation at q need not be controlled. It applies uniformly in m and s. For a fixed `(b,s)`, q and P are unique as q exceeds the upper endpoint of M, and only `O_α(1)` of the indicated m divide `b²+4p≪p`. Thus we get at least

    ≫ X S L^−1 ∑_{P profiled, split} 1/P

pairs. By DENSE §3, or Mertens on split primes, the sum is `L^{τ(1−δ−aℓ)+o(1)}`: divide its `2^J/P` sum by `2^J`. This proves (4). Select just one m,t and one c per pair.

## 3. Repeats at the two ends of (3)

**At b.** For every fixed positive integer k the number of ordered distinct multipliers `s₁,…,s_k` in the range of (2), summed over b satisfying (2) at all of them, is at most

    X L^{k(σ−τ(δ+aℓ))+o(1)} = X L^{−k(η+τδ)+o(1)}.                 (5)

Indeed fix the multipliers. Each of the k forms must have exactly the prescribed hit list in M, all primes on the list split, with no other hits in M. At each prime of M the k linear classes for b are disjoint since that prime exceeds `2S`. List the hit primes, ignoring exponent conditions for the upper bound. In the independent uniform residue model the no-other-hit factor is at most `L^{−kτ+o(1)}`, since the union mass summed over M is `kτ w+o(w)` and all listed primes together cost `o(1)` there. The split-prime reciprocal sum in each block is `(r/2+o(1))w` by GRH as in DENSE §3. For each multiplier and block multiply by at most

    ((r/2+o(1))w)^{⌊a r w⌋}/⌊a r w⌋!

from the lists, dropping disjointness in this upper bound. Stirling gives the stated exponent before summing over the multipliers. The upper bound transfers to the b-interval by upper Bonferroni on unlisted primes through the next even order after `10⁴ k w`: in the model the error is bounded by `(2kw)^u/u!` for the first omitted u and absorbed by the no-other-hit estimate. There are only `p^{o(1)}` CRT terms, lists, and residue choices as k is fixed and only `O_k(w)` primes `≤exp(L^τ)` are involved. Rounding costs `p^{o(1)}` in total, negligible even after summing multipliers. This proves (5). Take k fixed with `k(η+τδ)>4`. Deleting b with at least k choices loses `O(X L^−3)` pairs, even charging `2S` each.

**At c.** Except for `O(X L^−3)` pairs, each n corresponds to only `L^{o(1)}` multipliers s. Indeed for `t₁=⌊w/√(log w)⌋` discard n with at least `t₁` distinct primes `≤L` in `n+1`. Up to `16XS` they number `≪XS (O(log w))^{t₁}/t₁!` by summing divisibility of `n+1` by products of `t₁` primes and Mertens, smaller than `X L^−5`. Even charging `2S` per n is harmless. Otherwise the exponents of a possible s occupy at most `t₁` positions and have sum `≤w/ℓ`, since `s≤2S≤L`. The number of vectors is at most `binom(t₁+⌊w/ℓ⌋,t₁)=L^{o(1)}`.

For each c let W(c) be the maximum number of profiled divisors of `F(c)=c²+4p` in a dyad `(y,2y]`. Each q from (2) divides F and is `X^{1+o(1)}`, so only `O(1)` q occur at c. Given q, the possible P are contained in a bounded number of dyads by (2). Therefore **every set E of c** receives at most

    L^{o(1)} ∑_{c∈E} W(c)                                            (6)

remaining pairs. No variable correction has been paid by cardinality in this estimate.

## 4. Retaining a further whole-debt exit

Normalize counts μ and W-sums ν by X over `X<c<2X`. We show that outside a set of `ν`-mass `O(L^{−1.10δ})`, every c in this interval admits the last move in (1). The small loss δ in (4) matters here; it cannot be replaced by zero in the following weight argument.

**Small sets.** For `μ(E)≤L^−.56`, we have `ν(E)≪L^{−1.11δ}`. Also the cost in ν of `ω_M(c)<.95w` is `O(L^−.001)`. To see this, at fixed `v=ω_M(c)/w` and block counts `z_i r w` for F put `I=∑ r D(z_i)`. By COUNT §2 the μ-mass is `≤L^{−D_τ(v)−I+o(1)}`, where `D_τ(v)=τ−v+v log(v/τ)`. As in DUAL §2 discard the tails `ω_M(c)+ω_M(F)>100w` at negligible ν-cost `O(L^−1)`. By FLIP §3.1's F-only variant with tolerance `δ/1000` and `A₀=100`, aside from further `O(L^−1)` ν-cost by the same second moment,

    W(c) ≤ L^{δ/1000 + Δ + o(1)},
    Δ = max over prefixes of ∑ r [H_a(max(z_i,a))−1],
    H_a(z) = z log z−a log a−(z−a)log(z−a).

Here `W>0` implies `z_i≥a−1/(rw)` and the rounded entropy costs `o(1)` as the partition is fixed. The identity

    H_a(z)−1 = D(z)−δ−D(z−a) ≤ (1−2δ)D(z)          (z≥a)

holds for a sufficiently close to 1: if `z≤2.1`, use `D(z)<.5` on `[a,2.1]`; if `z≥2.1`, the ratio `D(z−1)/D(z)` has positive infimum by continuity and its limit 1, and `D(z−a)≥D(z−1)`. It follows that `Δ≤(1−2δ)I+o(1)`. For E the saving before the tolerance is at least `max(.56,I)−(1−2δ)I≥1.12δ`. For the second assertion use simply `Δ≤I+o(1)` and `D_τ(v)≥D(.95)−η>.0012` if `v≤.95`. Summing the `L^{o(1)}` profiles proves both claims.

**Exit.** Use CORREL §§1,5 with `A=B=1`, multiplier list `1≤j≤L^.57`, and its Boolean test for exactly `⌊.90w⌋−K` hits in `P₀∩M`; the K marked bands are inside M eventually. This is the exact-profile variant (4b) there with .90 instead of .55: independent probability `L^{−D_τ(.90)+o(1)}` by Stirling. Since `D_τ(.90)≤D(.90)<.0052`, outside μ-mass `≪L^−.564` we have at least `2 L^{.57−D(.90)−.0002}` multipliers with

    N=4cj−1,     (N/p)=−1,      ω_M(N)=⌊.90w⌋.

Delete c with a prime square from M dividing any N at cost `O(L^−18)` in μ by CRT. Delete the exceptional c of COVER §2 with `ρ=.90, γ=.615, A=30, K=2` there. The total μ-cost fits the small-set estimate.

For each j at `v≥.95` the ν-cost of c with this N-profile but failing the sign span of DUAL (2) is `≪L^{−D(.90)−.03}` by that formula: `(.95−.90)ℓ−.0011−2η>.03`. Here DUAL's uniform α parameter is our a, and its M-block widths and B satisfy its hypotheses. Sum over j and divide by `L^{.57−D(.90)−.0002}` to delete c losing at least that many j. The cost `O(L^−.029)` in ν is harmless. For every remaining c at least `L^.55` admissible j remain, and at each such j there is a squarefree product g of M-primes of c with `−4pg` a unit square modulo N by DUAL §1. COVER §§2–3 gives `N|h²+4pg` with `Y<h<2Y` since `N L^−.615≤8X L^−.045<Y`.

The deletions cost `O(L^{−1.10δ})` in ν as claimed, so by (6) and (4) at least `X L^{−1.03δ}` pairs survive. By (5) each b accounts for fewer than k pairs. This gives the required number of distinct b.

## 5. Locks and boundary

The direct levels are

    (p+4H²)/t,   (p+4H²b²)/m,   (p+4b²s²c²)/n,   (p+4(cj)²h²/g)/N.

The first uses `G=1,u=H` and `(H,x)=1` by the t-conditions. For each subsequent row with credit F equal to `H,bs,cj`, new debt z respectively `b,c,h` and coefficient G respectively `1,1,g`, take `u=(F/G)z`. The label `R=4F−1` divides `z²+4pG`, giving integrality, and `x=F V`, `R V=p+(F/G)z²`, so `(V,z)=1`. Every k is 3 mod 4 in `(0,p)`, `G u²≤p^{.2+o(1)}`, `x/k≤p^{.05+o(1)}`, debt `≤p^{.05+o(1)}`, `k≥p^{.95−o(1)}`. Both left sides in CHARGE §3 (2) are `≤p^{.7+o(1)}`. This proves each unrestricted minimum, completing (1).

For a third strict drop one could replace the rise by **any** arrival at b from a larger debt, without keeping H. For instance the start population above and the arrivals of COUNT §4 (one can put both in the same fixed subinterval by shrinking the CRT root interval there) would suffice if they intersected. An `L^−ε` lower bound for each fixed ε is not density 1, nor do we know independence. Our q progression can insert m **below** `X^{1/2−κ}` for fixed κ, not `m>4b`. Even making the rise smaller than the two later drops combined would need `H>h>X L^−.02` here, beyond that argument.
