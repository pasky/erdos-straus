# THIRD — dense starts of two-drop tails, with the first correction fixed

## §0

Result (§§1–5): At each sufficiently large hard prime p, put `X=p^.05, L=log p, w=log L`. For each fixed ε>0 and `0<α<β<1/2`, at least `X L^−ε` **distinct starting debts** b at the second level admit two strict whole-debt drops `b→c→h` with `b/c>1.28` and `c/h>L^.02/2`. The transfer to c uses `G=1`; only the last lift may need a correction `g|c`. The preceding transfer from H pays H in full **on a rise** `b/H>1.6X^{1−β}`. This trades drop size for start density; DUAL §5 counts middle debts instead (§1).

Result (§§6–8): At `≥X L^−ε` starts b entered by a rise, even with all primes of `n_s=4bs−1` in `(U,X^{1/w²}]` split, the CORREL marks and a favorable bit `(n_s/p)=−1`, it can happen that no Type II lift at that label has coefficient with squarefree part supported on primes `≤U=exp(w²)`. There is no replacement within the same restrictions below. A separate population matching the profile counts has the two drops. (8) bounds factorial moments of the candidate count before testing the bit.

Result (§9, a different population): For any fixed `A≥1` and any collection Γ of `≤exp(L^.299)` integers, at `≥X L^−.389` distinct b among DENSE §4 arrivals with two strict drops `H→b→c`, every Type II lift at any entropy-qualified label `n_{s′}` (`s′≤L^A`, `2^{ω(n_{s′})}≥s′ L^.30`) needs a coefficient whose squarefree part lies outside Γ and has a prime `>exp(L^.299)`.

Label: PROVED relative to the pins and adaptations in §§1–4, including Dirichlet GRH (external Lean check reported in [z84 LIT_SCOUT](../z84/LIT_SCOUT.md) §2; unrefereed), Hughes arXiv:2612.15815v1 **as adapted in CORREL**, including proof internals (unrefereed), PNT, Mertens, Stirling, CRT, elementary moments and Bonferroni. The positive set in §§6–8 uses CORREL/Hughes via §4; the negative one does not. In §9 the exclusion uses GRH prime-character estimates, CRT, COUNT §2 and FLIP §3.1 with the elementary inputs; the realized drops also use DENSE §4, CORREL/Hughes, DUAL (2), COVER and CHARGE §3.

Scope (positive chains): Both types, all credits and lifts at each jointly selected direct level, **not** a minimum over levels. An exhibited minimizer pays the preceding debt. **Not three drops**; in (1) not even a net fall from H. No compactness, cumulative payment, debt one or ES claim. No effective onset. Numerically vacuous: the §§1–5 final comparison has margin about `.09δ<10^−6` of a power of L against `L^{o(1)}` losses, and needs `L^η≫w²`.

Scope (exclusions): Type II only. In §§6–8 only corrections through U at labels `s′≤L^A` above (7)'s size threshold `θ=γ/2` are excluded. This does **not** exclude DUAL's larger M-prime corrections or show a failure of a whole-debt move, and b need not have been reached by a strict drop. §9 concerns selected strict arrivals, not every arrival, lower-entropy labels (which could still give short roots) or Type I.

Review: Independent cross-lab Opus, all ACCEPT-WITH-FIXES. [A](../../data/z131/xreview/REVIEW_THIRD_OPUS.md) `e7f9d1e7d` and [B](../../data/z131/xreview/REVIEW_THIRD_OPUSB.md) `3afcf2944` checked §§0–5 at `a6b426195` by hand including the exponent and input-interface checks. Both replayed constants; A tested 795 lift identities, 3,000 sign and 500 gcd checks; B tested 80 toy chains and sampled their minima outside the asymptotic lock ranges. [C](../../data/z131/xreview/REVIEW_THIRD_OPUSC.md) `643227730` and [D](../../data/z131/xreview/REVIEW_THIRD_OPUSD.md) `52c27bdd3` checked §§6–8 and the §0 additions at `d98bdb82f`, not the earlier exit proof; C checked the earlier interfaces, GRH/Bonferroni at sketch level, and replayed margins and 1,734 two-inert labels. D checked the sign, counting and GRH ranges and replayed 4,000 toy labels plus 880 small-correction exclusions, 96 of which larger letters rescued. [E](../../data/z131/xreview/REVIEW_THIRD_OPUSE.md) `dede8cf67` checked §9 and its §0 edits at `54e7b12ae` line by line, earlier sections only at the interfaces; replayed margins and sign/divisibility checks on 1,316 toy roots and 57 collisions. No reproof of the upstream analytic inputs, actual asymptotic realization, priority check or independent re-audit of these edits.

Triage: NULL (pointwise partial transfers and (8)); §§6–8 METHOD-CX for the missing sign span with letters `≤exp(w²)`; §9 METHOD-CX for small global banks on entropy-qualified labels. Merge with the existing sign-span and HARMONIC lines respectively, not new broad barriers.

STATUS delta: none.

|Screen|Where|
|---|---|
|F1 odd squares|No split launch prime in the class 3 mod 4 at an odd unit square. The negative bit in the last step would fail too.|
|F2 numerator eight|The square coefficient 4 and labels `4bs−1` give the precise parities used here. No added even-factor condition or claim at 131,241.|
|F3 composites|Prime p used in the character projections and gcds. No prediction at 4545.|
|F4 restricted|Not even an integral triple, much less ★, López or II₁ at 409,2521,3361.|

All sampling, even at near squares, fixes p. The large counts are of unpaid minima. No existence of a final divisor in the tied class is inferred.

## 1. Statement and idea

For p prime in `{1,121,169,289,361,529} mod 840`, put `L=log p`, `w=log L`, `X=p^.05`, `Y=X L^−.02`. At `0<k_*<p`, `k_*≡3 mod 4`, `x=(p+k_*)/4`, minimize over positive integers

    T=1 (I) or p (II),     G|x,     k_*|T+4G u_*²,
    d=(u_*,x/G),     credit Gd,     debt u_*/d.

**Theorem.** For every fixed `ε>0, 0<α<β<1/2` and all sufficiently large p, at least `X L^−ε` distinct b occur in four Type II lifts attaining the unrestricted minima with respective (credit, debt)

    (1,H) → (H,b) → (bs,c) → (cj,h),                               (1)
    X^α < H < X^β,      1.6X<b<1.9X,      X<c<1.25X,      Y<h<2Y.

Here `s≤L^.694, j≤L^.57`. The first three lifts have `G=1`; after fixing these, at least `L^.55` distinct choices of j allow the last lift with a squarefree `G=g|c` that may depend on j. The levels are jointly selected; each minimum is unrestricted at its own level, not over levels. The start b of the two-drop tail is reached on a rise `b/H>1.6X^{1−β}`. The drops have `b/c>1.28`, `c/h>L^.02/2`. H is **less than h**.

Compare [TWO](TWO.md) `086e59e55` and [DUAL](DUAL.md) §5: those count **middle** debts, DUAL giving `≥X L^−.30` with larger drop factors `>4L^.58` and `>L^.35/2`. Counting starts by simply dividing their estimates by the maximal number of roots per first label can cost a fixed log power. Here use *many multipliers* up to almost the full entropy of the first label and count how few such labels can be fully split at one start. In the other direction, the first correction being fixed controls repeated c by a weight on `F(c)=c²+4p`. We do not count distinct final h.

**Inputs and adaptations.** Links resolve on integration. The original FLIP `5adf09fca`, DUAL `08b2b42d6` and CORREL `48288297a` texts said “Review: none”. The following z131 pins incorporate internal cross-lab Opus ACCEPT-WITH-FIXES reviews of the inputs used here; see each §0 for coverage and subsequent edits. The corrected interfaces have the same hypotheses needed here.

* [DENSE](DENSE.md) `265005188` §§2–4: §2 below rescales its old-lock argument with P=1 to the launch band and supplies GRH equidistribution for §4's random translations in a larger progression modulo `4smP`. Earlier inputs [BIT](../z129/BIT.md) §2, [SIGN](../z129/SIGN.md) §§1,4 and [CHARGE](../z129/CHARGE.md) §3 are at `a0563abc2` (internal Opus reviews as in their §0s).
* [COUNT](COUNT.md) `1aff9c7d1` §2 (4) at `B=1` counts joint profiles independently of a. Use [FLIP](FLIP.md) `a1ebe043f` §3.1's F-only variant and [DUAL](DUAL.md) `dc66d2426` §§1–3 (2) with their profile parameter `α=a` near 1; choices checked in §4.
* [CORREL](CORREL.md) `5b03c1cca` §§1–5: use the general profile theorem, adapting the calculation of (4b) from .55 to .90 in §4 and .997 in §9, followed by [COVER](COVER.md) `34d59edc1` §§1–3. [HARMONIC](HARMONIC.md) `282c544aa` §§3,6 is related work only, not an input; we give the multiplier thinning here.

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

    ≥ X L^{−2η−τδ+o(1)}.                                            (4)

**Launch primes.** Use primes `4X^α<m<3X^β` split with `m≡3 mod 4`, such that `H=(m+1)/4` satisfies

    p+4H²≡0 mod t,    (H,(t+1)/4)=1

for some split prime `L⁸<t≤L¹⁶`, `t≡3 mod 8`. Their reciprocal sum is `≫_{α,β}1`. Indeed on every full dyad in that band DENSE §2's pooled old-lock argument applies with its factor P set to 1 and this m as the large prime. There are no P-primes to exclude and `m>t` makes m a unit modulo t. This uses only prime-character estimates on moduli `L^{O(1)}` with the split twist at p and the first two moments of the t-conditions; the relative progression errors are power-small as `m>X^α`. Thus a positive fraction on each dyad survives, and summing the reciprocal counts gives the assertion. Each such m exceeds P and `4s` eventually, since `P≤exp(J L^τ)=p^{o(1)}`.

**Insert m before the root selection.** For each s, split P and such m, choose one of the opposite unit roots for `b²≡−4p mod m` with `4bs≢1 mod m`. Prescribe q accordingly modulo m and require `Pq≡−1 mod 4s`. This is a reduced class mod `4sm`. Over the interval (2) for q, of length `≍Xs/P`, the split primes in that class number

    ≫ (Xs/P)/(φ(4sm)L) ≥ X/(4PmL)      since φ(4sm)≤4sm.

In fact they are also equidistributed on units modulo P to relative error `X^{β−1/2+o(1)}`: even the combined modulus `4smP≤X^{β+o(1)}` is admissible in the GRH prime-character error `O(√(Xs/P) L²)` for log weights. The quadratic projection remains nonprincipal on twisting by any character of that modulus by ramification at p. The endpoint ratios are bounded away from 1. This is the use of `β<1/2`.

By DENSE §4's random-translation argument, all but an `o(1)` fraction in this class have (3). Indeed `q mod P` supplies independent uniform inverse units in the CRT shifts under the uniform model. The arc for c has length `X/(4n)≥L^{−τ a ℓ+η}/61`. Use the random-translation proof with `C=τa` and DENSE's slack `ε=η/2`: even `61S≤L^{τaℓ−η/2}` eventually, and the arc is longer than its mesh scale `L^{−τaℓ+η/4}` by a growing factor. The estimate concerns every translate, so the orientation at q need not be controlled. It applies uniformly in m and s. For a fixed `(b,s)`, q and P are unique as q exceeds the upper endpoint of M, and only `O_α(1)` of the indicated m divide `b²+4p≪p`. Sum over m using `∑_m 1/m≫_{α,β}1`, then over s and P. We get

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

**Small sets.** For `μ(E)≤L^−.56`, we have `ν(E)≪L^{−1.11δ}`. Also the cost in ν of `ω_M(c)<.95w` is `O(L^−.001)`. To see this, at fixed `v=ω_M(c)/w` and block counts `z_i r w` for F put `I=∑ r D(z_i)`. By COUNT §2 the μ-mass is `≤L^{−D_τ(v)−I+o(1)}`, where `D_τ(v)=τ−v+v log(v/τ)`. As in DUAL §2 discard the tails `ω_M(c)+ω_M(F)>100w` at negligible ν-cost `O(L^−1)`. The mesh `r≤δ/4000` is below half of FLIP's tolerance `δ/1000`; it also satisfies COUNT's `r≤.00001` and DUAL's `r≤.0005`. We have `η<10^−6`, below both COUNT's `.000005` and DUAL's `.001` limits. By FLIP §3.1's F-only variant with that tolerance and `A₀=100`, aside from further `O(L^−1)` ν-cost by the same second moment,

    W(c) ≤ L^{δ/1000 + Δ + o(1)},
    Δ = max over prefixes of ∑ r [H_a(max(z_i,a))−1],
    H_a(z) = z log z−a log a−(z−a)log(z−a).

Here `W>0` implies `z_i≥a−1/(rw)` and the rounded entropy costs `o(1)` as the partition is fixed. The identity

    H_a(z)−1 = D(z)−δ−D(z−a) ≤ (1−2δ)D(z)          (z≥a)

holds for a sufficiently close to 1: if `z≤2.1`, use `D(z)<.5` on `[a,2.1]`; if `z≥2.1`, the ratio `D(z−1)/D(z)` has positive infimum by continuity and its limit 1, and `D(z−a)≥D(z−1)`. It follows that `Δ≤(1−2δ)I+o(1)`. For E the saving before the tolerance is at least `max(.56,I)−(1−2δ)I≥1.12δ`. For the second assertion use simply `Δ≤I+o(1)` and `D_τ(v)≥D(.95)−η>.0012` if `v≤.95`. Summing the `L^{o(1)}` profiles proves both claims.

**Exit.** Use CORREL §§1,5 with `A=B=1`, fixing the multiplier list `𝒮={1≤j≤L^.57}` and the Boolean test for exactly `⌊.90w⌋−K` hits in `P₀∩M` before varying c. The K marked bands lie inside M eventually. Apart from those bands M lies in `P₀`: `L²⁰>L¹⁹` and `exp(L^τ)<X^{1/w²}` once `L^η>20w²`. Impose no restriction outside M. This adapts the calculation of (4b) from .55 to .90. Stirling gives independent probability `μ₀=L^{−D_τ(.90)+o(1)}≥L^−1`. Thus `|𝒮|μ₀=L^{.57−D_τ(.90)+o(1)}`, with `.57−D_τ(.90)≥.57−D(.90)>.5648`. Outside μ-mass `O(1/(|𝒮|μ₀))≪L^−.564` we have at least `2 L^{.57−D(.90)−.0002}` multipliers with

    N=4cj−1,     (N/p)=−1,      ω_M(N)=⌊.90w⌋.

Delete c with a prime square from M dividing any N at cost `O(L^−18)` in μ: for each j sum `1/l²+O(1/X)` only over M-primes with `l²≤8XL`, since `l²|N` forces `l²≤N<8XL`. Delete the exceptional c of COVER §2 with `ρ=.90, γ=.615, A=30, K=2` there. The total μ-cost fits the small-set estimate.

For each j at `.95≤v≤100` the ν-cost of c with this N-profile but failing the sign span of DUAL (2) is `≪L^{−D(.90)−.03}` by that formula: `(.95−.90)ℓ−.0011−2η>.03`. Use DUAL's `α=a`, `B=1`, `s=j≤L`, `u=⌊.90w⌋/w`, and the same blocks as W. The additive `L^−2` term is negligible. Sum over j and divide by `L^{.57−D(.90)−.0002}` to delete c losing at least that many j. The cost `O(L^−.029)` in ν is harmless. For every remaining c at least `L^.55` admissible j remain, and at each such j there is a squarefree product g of M-primes of c with `−4pg` a unit square modulo N by DUAL §1. COVER §§2–3 gives `N|h²+4pg` with `Y<h<2Y` since `N L^−.615≤8X L^−.045<Y`.

The deletions cost `O(L^{−1.10δ})` in ν as claimed, so by (6) and (4) at least `X L^{−1.03δ}` pairs survive. By (5) each b accounts for fewer than k pairs. This gives the required number of distinct b.

## 5. Locks and boundary

The direct levels are

    (p+4H²)/t,   (p+4H²b²)/m,   (p+4b²s²c²)/n,   (p+4(cj)²h²/g)/N.

The first uses `G=1,u_*=H` and `(H,x)=1` by the t-conditions. For each subsequent row with credit F equal to `H,bs,cj`, new debt z respectively `b,c,h` and coefficient G respectively `1,1,g`, take `u_*=(F/G)z`. The label `R_*=4F−1` divides `z²+4pG`, giving integrality, and `x=F V`, `R_* V=p+(F/G)z²`, so `(V,z)=1`. Every `k_*` is 3 mod 4 in `(0,p)`, `G u_*²≤p^{.2+o(1)}`, `x/k_*≤p^{.05+o(1)}`, debt `≤p^{.05+o(1)}`, `k_*≥p^{.95−o(1)}`. Both left sides in CHARGE §3 (2) are `≤p^{.7+o(1)}`. This proves each unrestricted minimum, completing (1).

**Assessment.** For a third strict drop one could replace the rise by **any** arrival at b from a larger debt, without keeping H. For instance the start population above and the arrivals of COUNT §4 (one can put both in the same fixed subinterval by shrinking the CRT root interval there) would suffice if they intersected. An `L^−ε` lower bound for each fixed ε is not density 1, nor do we know independence. Our q progression can insert m **below** `X^{1/2−κ}` for fixed κ, not `m>4b`. Even making the rise smaller than the two later drops combined would need `H>h>X L^−.02` here, beyond that argument.

## 6. Can exact cancellation of the last bit force all the splitting?

Consider trying to join an incoming population to the preceding proof at b by testing many `n_s=4bs−1` at once. There are two separate problems: very few tests can afford the entropy, and even the product bit on a marked test with split medium primes can leave two inert primes. We give a pointwise version, including alternative multipliers and small-prime corrections. It concerns a particular way of forcing the drop, not the drop itself.

Use the same p,L,w,X. In §§6–9, A is our fixed multiplier exponent `A≥1`, and B in §§6–7 is a tail-saving exponent, not the parameters of CORREL or SIGN. Put

    U=exp(w²),       M*=(U,X^{1/w²}]    (primes),      𝓘=(1.6X,1.9X).

A small correction means `G|bs` whose **squarefree part** g (odd valuations only) has all primes `≤U`. For any Type II lift at complementary label `n_s`, necessarily `G|bs` and `−pg` is a unit square modulo `n_s` by [SIGN](../z129/SIGN.md) §§1,4 at `a0563abc2` (indeed `Gd|bs` and `n_s|p+4G u_*²`). For `θ≥0` count a multiplier `1≤s≤L^A` as a candidate at b if

    2^{ω(n_s)} ≥ s L^θ,       and for some small correction,
    (−pg/l)=1 at every l∈M* dividing n_s.                             (7)

Write `T_θ(b)` for this count. We need not test the product bit, the other primes, any roots or any earlier arrival. The size condition is the cardinality threshold for covering the circle with gaps `≤n_s/(s L^θ)` using just the roots for **one** G. It is not necessary for a particular short root or a union of several translates.

**Factorial moments.** For every fixed `θ≥0` and positive integer k,

    ∑_{b∈𝓘} (T_θ(b))_k ≤ X L^{−kθ+o(1)},                            (8)

where `(z)_k=z(z−1)⋯(z−k+1)`. In particular for every fixed `ξ>0` and `B>0`, outside `O(X L^−B)` b even `T₀(b)<L^ξ` for large p. This includes all but a negligible share of any first-arrival population of inverse-log density. It does **not** preclude a single successful label there.

**Two populations.** Take any fixed `ε>0, 0<α<β<.40`. Keep §2's `a,δ` sufficiently close to 1 and 0 respectively but set

    η=δ/1000,   τ=1−η,   γ=δ/100,   σ=τ a ℓ−γ,   S=L^σ.

Use the same M and profiled products with this τ and a fixed partition as in §2. There are two disjoint sets, each of **at least `X L^−ε` distinct b in 𝓘**, with these features:

* The first two locks of (1) hold, so the entire H was paid **on a rise**. Exactly one multiplier passes (7) for `θ=γ/2`. It is a prime `S<s≤2S`, and `2^{ω(n_s)}≥s L^{γ+o(1)}`.
* `n_s` is squarefree; all its primes in M* form one split profiled P supported on `M∩M*`. They include exactly one prime of each of the K bands of CORREL §1, with any one fixed K as there. There is exactly one prime in `Q=(X^.18,X^.19]`. The product bit `(n_s/p)` is **negative**.
* On the positive set, (1) continues through both strict drops from b with this s and first correction 1. On the negative set there is **no** Type II lift whose coefficient has squarefree part supported on primes `≤U` at **any** complementary label `4bs′−1`, `1≤s′≤L^A` satisfying `2^{ω(n_{s′})}≥s′ L^{γ/2}`.

The coincidence is in the listed tests and counts, not in prime identities or residues. The negative set leaves uncontrolled the primes of b in `(U,exp(L^τ)]` and above, including precisely the larger M-prime corrections of DUAL §1 used in §4. On nonbad pairs DUAL's span makes the bit sufficient for local compatibility; this set is **not** shown to be bad. Nor does the exclusion cover unexpectedly short roots below the threshold, Type I, or arrivals required to follow a strict drop. It is no evidence that a whole-debt move fails.

## 7. Proof of the factorial moments and the joint deletion

Use `t₁=⌊w/√(log w)⌋`. Outside `O_B(X L^−B)` b for any desired fixed B we have simultaneously

    ω_{≤U}(b)≤t₁,   ω(n_s)−ω_{M*}(n_s)≤5t₁,   ω_{M*}(n_s)≤C w        (s≤L^A),

with C sufficiently large in terms of A,B. Indeed for the small primes use the reciprocal mass `O(log w)` through U and sum divisibility by products of `t₁` distinct primes. For `>X^{1/w²}` if there are at least `4t₁` primes, the smallest `t₁` have product `≤n_s^{1/4}<X^.3` and the mass between `X^{1/w²}` and `X^.3` is again `O(log w)`. In both cases each product costs `O(X/product)` including rounding (or zero), giving proportion `O((O(log w))^{t₁}/t₁!)`, smaller than any inverse log power. Similarly use `⌊Cw⌋` primes in M* and mass `≤2w` for the last bound. All those products are `X^{o(1)}`. Sum over s. Take B large enough to absorb up to `L^{kA}` per discarded b in (8).

Take distinct `s_i` and write the squarefree parts of the chosen corrections as `g_i=d_i f_i` with `d_i|s_i, f_i|b` (put shared primes into `d_i`). Thus `f_i≤U^{t₁}` is squarefree on primes through U. At the cost of summing over these choices, require `f=[f₁,…,f_k]|b` and weight the remaining tests by

    ∏_i 2^{ω_{M*}(n_{s_i})} 1[all M* signs for g_i positive].

With the `Cw` cutoffs, the sum of this weight is at most `(X/f)L^{o(1)}`. At a prime in M* the k classes are disjoint since `U>L^A`, and the modulus f is coprime to that prime. List the hits, only allowing split primes for `−pg_i` in list i. The harmonic mass **with factor 2** is `w+o(w)` uniformly, as `pg_i≤p^{1+o(1)}` has odd p-valuation and all primes in M* are units there. Indeed partial summation of the GRH prime-character estimate gives `∑_{l∈M*}(−pg_i/l)/l≪U^{−1/2}L^{O(1)}=o(1)` since `U=L^w`. The joint no-other-hit factor is `L^{−k+o(1)}`; the ordered list sums divided by their factorials cost at most `exp(k(w+o(w)))`. As in (5), upper Bonferroni on unlisted primes through the next even order after `10⁴ k w` suffices. Products and numbers of terms are now at most `X^{O_{k,C}(1/w)}` apart from `p^{o(1)}` factors for f and the powers of two, so all rounding errors are negligible. This proves the bound.

On (7) divide the weight by at least `∏_i (s_i L^{θ−o(1)})` to bound the number of qualifying b, using the `5t₁` tail. There are `L^{o(1)}` choices of each d uniformly by the divisor bound. For the other choices

    ∑_{f₁,…,f_k} 1/[f₁,…,f_k] ≤ ∏_{l≤U prime} (1+(2^k−1)/l) = L^{o(1)}.

The harmonic sums over the multipliers are `O_A(w)` each. This proves (8).

**Joint version.** Call `(b,s)` marked if `S<s≤2S` and in `M∩M*` exactly J distinct primes divide `n_s`, all split for `−p`, with J as in §2 at the new τ. The number of marked pairs with some **different** `s′` passing (7) at `θ=γ/2` is at most

    X L^{−τδ−γ−γ/2+o(1)}.                                             (9)

Use the same proof with one candidate multiplier `s′` and one extra unweighted list for s on `M∩M*` with harmonic mass `(τ/2+o(1))w`. Its extra no-hit factor is `L^{−τ+o(1)}` by disjointness. Its list count is J, so by Stirling these factors together cost `L^{−τ(δ+aℓ)+o(1)}` as in (5), even forgetting the individual blocks. The sum over s costs `O(S)`, proving (9). In particular the cost in (9) is smaller than `X L^{−τδ−γ−η+o(1)}`.

## 8. Proof of the two populations

In (2) choose s prime in the indicated dyad (`L^{σ+o(1)}` choices), replace `Pq` by

    P R q,    R∈Q prime,    q prime,    (−p/R)=(−p/q)=e,
    (s/R)=1,      e=+1 or −1.                                        (10)

Use P profiled and split as in §2, here supported on `M∩M*=(U,exp(L^τ)]` with the K band primes counted in their blocks. This costs `L^{o(1)}` in the harmonic sum of §2. Indeed the removed initial part through U costs `O(log w)` in block harmonic mass. In each band one can choose its prime in a subinterval inside one block with split harmonic mass bounded below: in `log log` coordinates the width is `log 2`, while the fixed blocks have widths `r w→∞`, so one piece has width at least `(log 2)/2`. Use GRH on that piece, omit the entire bands elsewhere and subtract the K fixed counts from the corresponding blocks. The remaining block masses are still `(r/2+o(1))w`, and the same distinct-draw estimate as DENSE §3 applies.

For each s,P and launch prime m of §2, the allowed R other than m have reciprocal sum `≫1` by GRH: the two characters on R are independent by ramification at p and s. Now `q≍Xs/(PR)≥X^{.81−o(1)}`. Use §2's prescribed unit class modulo `4sm` with `PR` in place of P, and the prescribed splitting sign e. **In both populations impose `(s/R)=1` and exclude every prime `l≤U` with `(l/R)=−1` from b.** Thus s is not among the excluded primes. At l the additional forbidden class of q has relative cost `1/(l−1)` for odd l: indeed `l∤smPR` and the forbidden class is `−1/(PR)` modulo l. When `(2/R)=−1` require b odd, forbidding half the lifts from `4s` to `8s`. Thus the product of the surviving fractions is `≥exp(−O(log w))` by Mertens. Lower and upper Bonferroni at consecutive orders near w give this factor up to relative `o(1)`, since the omitted absolute sums are bounded by `(O(log w))^j/j!` at these orders. The estimates transfer uniformly even in each prescribed unit class of q modulo P: all the combined moduli are `≤X^{β+o(1)}`, the number of sieve terms is `≤U^{O(w)}=p^{o(1)}`, and `β<.40<.81/2` leaves a power saving in the GRH error. The projection at p remains independent by ramification there. Thus for each fixed s,P,m,R there are at least

    X L^{−1+o(1)}/(P R m)

allowed q, and their units modulo P remain relatively equidistributed. Primes R and q are the only factors of the label outside M*. It follows from (10) that `(−p/n_s)=1`, hence `(n_s/p)=−1` since `n_s≡3 mod 4` and `p≡1 mod 4`.

When `e=+1`, the uniform units of `Rq mod P` allow (3) by the same translation argument: its arc length `≫1/S` exceeds `L^{−τ a ℓ+γ/2}` by a growing factor. When `e=−1`, by the exclusions and the sign of s we have `(G/R)=1` for **every** small correction. Thus `−pG` is not square modulo R and no such lift at this label exists. No short-root or minimality assumption is needed for this exclusion.

In either construction the number of marked pairs is at least `X L^{−τδ−γ−η+o(1)}` by summing as in (4), since R is determined by the label and has constant-order reciprocal supply. The marked condition of §7 alone says nothing about `M*∖M`. But `n_s=PRq` has **no** prime there, so each constructed pair passes (7) with `g=1` by the split P and `2^J=L^{τ a ℓ+o(1)}`. Remove (9); each b now occurs at most once and no alternative passes (7). Indeed any second constructed multiplier would itself pass (7). The two populations are disjoint since the unique s would determine the same R and hence the same e. On the positive side (6) still holds: R and q are each prime divisors `>X^.18` of F, hence have boundedly many choices at c, and P still lies in a bounded number of dyads for each such pair. The small-s divisor-vector deletion of §3 costs `O(X L^−3)` as before. Thus §4 supplies the last drop after deleting `O(X L^{−1.10δ+o(1)})` pairs, negligible since `τδ+γ+η<1.02δ`. The required locks in both cases are exactly §5. This proves the two claims. ∎

**Assessment.** Exact marked sign cancellation in CORREL is not a prime-by-prime splitting assertion. The obstruction is the missing span of the small letters, not the product bit itself. The split profile cannot replace SIGN's planted bank and span hypotheses. DUAL's larger letters might well restore local compatibility on most of the negative set; neither that heuristic nor its contrary is proved here. Even ignoring the fixed K bands in the split test, an exact `τ a w+O(1)` medium split profile and no other medium hits cost `L^{−τ(δ+aℓ)+o(1)}` rather than `L^{−τδ+o(1)}`. At our `S=L^{τ a ℓ−γ}` the expected number of tests in the independent model tends to zero before the product bit is checked. The diagonal of CORREL's second moment is not overcome by making its off-diagonal error smaller. Equations (8)–(10) separate this issue from both the failure of pointwise splitting on the remaining primes and the question of an actual overlap with a strict incoming drop. They do not address a joint estimate using arithmetic information about that drop, a different supply of short roots, or unbounded letter scales.

## 9. On genuine strict arrivals: all profiles at once

This version bears on a proposed workaround: keep the actual b after a decrease but **change the multiplier and the profile** to place the correcting coefficient in a small global bank. [HARMONIC](HARMONIC.md) `282c544aa` §6 treats a given dyad and profile in a different supply (bank size `exp(L^.515)` for pairs, `exp(L^.024)` for distinct b with multiplier reselection). We allow all profiles and a whole log-power range, at the cost of a **root entropy** hypothesis. [WIDE](WIDE.md) `0c563b8d6` §4 plants its bank on sparse progressions; the following obstruction does not rule that out.

**Theorem.** Fix `A≥1`. At each sufficiently large p, for **any** collection Γ of `≤exp(L^.299)` integers (even chosen using p and the supply), at least `X L^−.389` distinct `X<b<2X` occur with unrestricted minima and credits

    (1,H) → (H,b) → (bs,c),    8X<H≤16X,   s≤L^.39,   X L^−.30<c<2X L^−.30.

Here the three minimizing lifts are Type II. **Unlike (1), only the first two have `G=1`.** The last has `G=g`, a squarefree product of M-primes of b from DUAL §1. The last label `n_s=4bs−1` has exactly `⌊.997w⌋` distinct M-primes, all to exponent one, and `2^{ω(n_s)}≥s L^.30`.

Put `Z_*=exp(w² L^.299)`. For **every** `1≤s′≤L^A` with `2^{ω(n_{s′})}≥s′ L^.30`, any Type II lift at `n_{s′}=4bs′−1` has coefficient G whose kernel (squarefree part g) exceeds `Z_*`, lies outside Γ **and** has a prime `>exp(L^.299)`. This includes the displayed last lift by taking `s′=s`. Even testing only `(−pg/l)=1` on M* primes l dividing the label excludes all the listed corrections. There is no assertion on a smaller-entropy orientation that happens to be short, on Type I, or on every strict arrival.

**Weighted exclusion.** Use §2's `a,δ` with `δ<10^−10`, now `η=δ/10000`, and §§3–4's W,μ,ν on b. Outside negligible ν-cost restrict all kernels being tested to `g≤Z_*`: if a squarefree divisor of `bs′` supported on primes `≤exp(L^.299)` is larger, then b has `>w²/2` such primes since `ω(s′)=O_A(w)`. The unordered-list bound gives μ-cost smaller than any inverse log power (products of `⌊w²/2⌋` primes are `p^{o(1)}`). For larger g in Γ sum `O(Xs′/g)` b per `s′,g` since `g/(g,s′)|b` (zero if this divisor exceeds `2X`). Use the W second moment `≤L^{6+o(1)}` to transfer both discards. Also discard the §7 tails at arbitrarily high fixed log saving.

For fixed `s′≤L^A, g≤Z_*`, use `f=g/(g,s′)` and `f|b`. Test the split signs of `−pg` on the M* primes of `n_{s′}`. From this list we may omit all primes dividing `1+64p(s′)²` after discarding b with such a hit: there are `O_A(L)` possibilities above U per multiplier, so even summing over `s′` their ν-cost is negligible by CRT and the second moment. (The smaller M-primes outside M* were already absent from this sign list.) On a fixed retained F profile of cost I from §4, the normalized count of sign-compatible b satisfying the entropy test is at most

    (f s′)^−1 L^{−.30−I+o(1)}.

Indeed apply §7's one-list weight, dividing by `s′ L^{.30−o(1)}`. In the CRT estimate retain also the F hit lists and avoidances from COUNT §2. Their masses are unchanged to `o(w)` per block: at primes of f there are no F-hits since `b≡0`, and their reciprocal mass in M and M* is negligible. At remaining primes the two hit lists are disjoint by the omission just made, so the no-hit factor has the additional `L^{−τ+o(1)}` and the extra factorials give exactly the `L^{−I+o(1)}` bound. All additional moduli and numbers of terms are `p^{o(1)}` including the choices of g. Use `W≤L^{δ/1000+I+o(1)}` off §4's negligible tail. At each `s′`, summing `1/f` costs at most `τ₀(s′)(1+log Z_*)=L^{.299+o(1)}` with `τ₀` the divisor count, since `g/f|s′`. Sum harmonically over `s′` and then over the profiles. Thus excluded b cost `O(L^−.0009)` in ν, without specifying the prime profile of the alternative label.

**Supply after exclusion.** DENSE §4 with `Z=B=1` in its notation gives `ν≥L^{−η−τδ+o(1)}` in the first two locks. There `32X<m=Pq=4H−1≤64X`; discard `64X−1<m≤64X` to ensure `H≤16X`. This costs negligible ν-mass: at most one integer m, and `m|b²+4p` gives at most `2^{J+1}=L^{O(1)}` b in the interval by CRT, so use the W second moment. In §4 above replace `2δ` in the entropy comparison by `2.58δ`: use cutoff `2.001` instead of `2.1`, since `2.58 D(2.001)<.999`, and take a sufficiently close to 1 as before. Thus μ-mass `≤L^−.389` costs `O(L^{−1.002δ})` in ν since `2.58·.389−.001>1.002`. The cost of `v<.999` is `O(L^−.0000004)` by `D(.999)>.0000005` (the exponent comparison here only needs `δ<4·10^−7`; we retain `δ<10^−10`).

Repeat §4's exit at `ρ=.997` with multiplier list `𝒮={1≤s≤L^.39}`. CORREL with `A=B=1` and the fixed Boolean test requiring `⌊.997w⌋−K` prime divisors in `P₀∩M` gives `μ₀=L^{−D_τ(.997)+o(1)}`. Its exception count divided by X is `O(1/(|𝒮|μ₀))≪L^{−.39+D_τ(.997)+o(1)}`. Since `D_τ(.997)≤D(.997)<.000005`, the total μ-cost including M-prime squares and COVER is `≤L^−.389`. Retain at least `2 L^{.39−D(.997)−.00002}` candidate multipliers per b before rank deletion. In DUAL (2) take `u=⌊.997w⌋/w`, `.999≤v≤100`, `α=a`, `B=1`. Its ν-cost per multiplier is `≪L^{−D(.997)−.00025}` since `(v−u)ℓ−.0011≥.002ℓ−.0011>.00028`, `D_τ(u)≥D(.997)−η` and the additive `L^−2` is harmless. Losing half the candidates thus costs `O(L^−.0002)` in ν.

Finally `.997ℓ>.691`, giving the required entropy and enough room for COVER with spacing exponent `.6905`: `8X L^{.39−.6905}<X L^−.30`. Even this inequality needs `L^.0005>8`, i.e. `w>4158.88…`, so the estimate is numerically vacuous. The locks are as in §5. All deletions together fit inside `O(L^{−1.002δ})` in ν; the remaining ν-mass forces the claimed distinct-b count by the same small-set bound. ∎
