# QUADRATIC — separating sparse and crowded landings

## §0

Result: For the fixed-length descent of [SMOOTH](SMOOTH.md) at `2529f68c6`, the open (Q) can be replaced by two raw estimates. **(A) remains two-sided**, comparing to the empirical single-label count at model scale `exp(−w^.99)`, `w=log log p`; already one extra medium prime presents the large-discriminant problem. Only **(B) is one-sided**, allowing loss `exp(w^1.05)=L^{w^.05}`, larger than any fixed power of L, but testing lcms of `n=⌈w^.1⌉` labels rather than two. Neither estimate in its full required range is proved.

Label: CONDITIONAL on (A),(B) in §1 and the other inputs listed in SMOOTH §0, including the z131 adaptations [INTERSECT](../z131/INTERSECT.md) (9) and [SIDESTEP](../z131/SIDESTEP.md) (4) of Hughes arXiv:2612.15815v1 proof internals and Dirichlet GRH (external Lean verification reported in [z84 LIT_SCOUT](../z84/LIT_SCOUT.md) §2; both unrefereed). Use SMOOTH §2's [MESH](../z131/MESH.md) launch (`j=⌊hw⌋` there), §3's pre-Markov model matrix count (relative to MESH §§3–4, Brun–Titchmarsh, CRT and group theory; `D≤L`, no actual-integer form of (6)), §4's forward supply, §5's resultant argument, §6 (17), and §7's selection and [CHARGE](../z129/CHARGE.md) §3 lock. All z131 references at `471e59584`. Also elementary independent moments, Stirling, Mertens, Hölder and Sperner's theorem.

§2 label: PROVED internally relative to elementary inputs and Brun–Titchmarsh (BT) for the easy ranges, empirical base and (2) with the explicit q-sum. Only its evaluation as a relative asymptotic uses GRH. The grid estimate makes no hypothesis on the translating root. Of the single-tag results, §§3–6 use only `H(P)≪M(P)`, not the side extension to auxiliary U, which cannot contain any medium prime.

Scope: At each sufficiently large hard prime, any **fixed** number of strict whole-debt decreases among unrestricted minima at selected levels, with exactly the conclusion and limits of SMOOTH (1), **conditionally** as above. Numerically vacuous: already the grid lemma uses `C=exp(500)` with `m²=o(w)`, and (4) needs `w^−.02=o(δ_i)`. Not from arbitrary states, no minimum over levels, debt one, ES, effective onset or priority claim.

Review: Internal cross-lab Opus (links resolve on integration).
* Checkpoint `040e3d049`: [A](../../data/z132/xreview/REVIEW_QUADRATIC_OPUS.md) `a2c134da7` and [B](../../data/z132/xreview/REVIEW_QUADRATIC_OPUSB.md) `333803af5` checked §§0–2 including the grid lemma and BT transfer line by line, accepted §2 subject to wording fixes and withheld judgment on the reduction because §§3–6 were absent. Replays included binary-space and antichain checks (A), and 299 exact CRT examples (B).
* Full proof `0943ee971`: ACCEPT-WITH-FIXES. [C](../../data/z132/xreview/REVIEW_QUADRATIC_OPUSC.md) `d58fa2d62` checked §§3–6 and the grid lemma line by line and §1 ranges against SMOOTH `2529f68c6`. [D](../../data/z132/xreview/REVIEW_QUADRATIC_OPUSD.md) `c2026f1bd` checked §1 and §§3–6 including the moment and Hölder exponents, taking §2 at its interface. [E](../../data/z132/xreview/REVIEW_QUADRATIC_OPUSE.md) `8a72abc03` checked §§1–6 including the grid lemma and the MESH launch quota, the matrix adaptation at the fibre and pivot-interval level. D,E used SMOOTH `cc2067698`. Replays included toy root counts (C,E), resultant and exponent algebra (D) and multiplier checks (C–E).
* No independent reproof of the inherited analytic stack, matrix count or locks, no verification of (A),(B) or priority. The alternative spacing handoff at `76a629a19` and subsequent edits were not re-audited.

Triage: NULL (weaker conditional analytic inputs).

STATUS delta: none.

|Screen|Where|
|---|---|
|F1 odd squares|No split launch prime in class 3 mod 4 at an odd unit square. The signed forward comparison needs ramification at p. The inverse upper bound alone need not fail there.|
|F2 numerator eight|The label `4bs−1` and square coefficient 4 are used literally. No even-factor assertion or prediction at 131,241.|
|F3 composites|Prime p used for the twists and exact gcds. No prediction at 4545.|
|F4 restricted|Not even an integral triple, much less ★, López or II₁ at 409,2521,3361.|

The prime stays fixed, including near squares. These power counts of unpaid minima are not estimates for payment in a final tied divisor class.

## 1. Two replacement targets

Use SMOOTH §§1–4 verbatim for notation, in particular `L=log p, X=p^.05`, step `i≥2`, previous and next banks `D,E`, keys `f,g`, multiplier dyad `(S/2,S]`, label `Pq=4bs−1`, `D|b`, `E|c`, `Pq|F_g(c)=c²+4pg`. Here P has j primes in each of N medium blocks (`J=Nj`) and one prime in each of the omitted bands. We restrict s further to `ω(s)≤w^.7` (distinct primes). The forward conclusion (7)–(8) of SMOOTH survives: delete the other s from all its sums. The absolute pairwise variance bounds still apply, and `∑ I_s≫S/log S` is unchanged in order since by `∑_{s≤S}2^{ω(s)}≤∑_{s≤S}τ(s)≪S log S` the number deleted is `o(S/log S)`. All mean and spacing bounds there are uniform per retained s. No extra scarcity assumption on actual arrivals is used.

For one or `n=⌈w^.1⌉` distinct tags `(P_a,s_a)`, take a common dyad `Q<q≤2Q` for a possible prime q (`Q≍_r XS/P_a`, P ratios bounded, r the fixed length; use ordinary consecutive powers of two). Put

    R = lcm_a P_a,      k₀=4D lcm_a s_a.

Require compatible `P_a q≡−1 mod 4Ds_a` for all a; thus the P's agree mod D. Impose also at most `100nw` distinct extra medium primes (at most `100w` in the one-tag case) on q, one unit class at each, chosen to hit at least one of

    (P_a q+1)²+64pf s_a² ≡ 0.                                         (1)

Write `q≡v mod K` for the resulting unit class, including the conditions at `k₀`. For one tag `(P,s)` we have `(K,P)=1`: at a medium prime of P the constant in (1) is nonzero by the omissions in SMOOTH §2. Define at a squarefree product W on the medium and band primes

    Λ(W)=∏_{l|W} ρ_g(l)/l,       ρ_g(l)=#{c mod l : l|F_g(c)},
    H(W)=∑_{Q<q≤2Q prime, q≡v mod K} #{0<c≤2X : E|c, qW|F_g(c)},
    M(W)=X Λ(W)/(E L φ(K)).

Zero densities cause no issue. All K and EW below are below SMOOTH's Z by the bounds on medium primes and `O(nw)` total factors; all q are in its (Q) range by its (5). Use the same Q,K,v on both sides of any comparison. **Sufficiency (proved in §§3–6).** Fix `r≥3` and the banks at the given hard prime p as in SMOOTH §1. Assume the following at that p uniformly over steps `2≤i≤r`, admissible incoming profiles t and keys f, `g|D`, all profiled comparable tags and restricted multipliers above, the `O_r(1)` possible dyads per tag, every progression `(K,v)` generated by §3 (3), and every indicated U. Constants in the deductions may depend on fixed r.

* **(A) One tag.** For any nonempty squarefree product U of `≤2w^.99` medium primes off P, **allowing shared primes with K** (needed in §4),

      |H(PU) − Λ(U) H(P)| ≤ exp(−w^.99) M(PU).

* **(B) Exactly n distinct tags.** For the progression modulus K including up to `100nw` marks besides `k₀≤4DS^n`, if `K>exp(.5 w^1.05)` and `RQ/X>exp(.5 w^1.05)`,

      H(R) ≤ exp(w^1.05) M(R).

Both targets follow for sufficiently large p from (Q) with any fixed `C_Q` by summing over the `WΛ(W)` compatible c-classes modulo EW; the main term before any q-asymptotic is proportional to Λ(W). For (B) the upper bound on this main term follows already by Brun–Titchmarsh. In (A), **no** q-asymptotic is required to cancel the main terms; the errors total `O(C_Q L^−999 M(PU))` even for `(U,K)>1`, as (Q) permits overlapping moduli. These are restrictions on raw observations, before marking any earlier arrival. In particular (B) does not test a single additional c-prime. Counting a higher moment, with a penalty for the number of medium factors already visible in the union R, is what permits this omission.

This implication uses the full modulus range of (Q), not just SMOOTH's one- and two-label applications. The two tests offer another sufficient route, not a proved improvement over SMOOTH §8's (MT), averaged errors or one-sided variant. No comparison in either direction with those variants is claimed.

## 2. What can be proved at the actual roots?

**Easy ranges of (B).** With `K≤exp(.5 w^1.05)` count c first. Each c supports `O(1)` primes `q=p^{.05+o(1)}` dividing `F_g(c)≪pL`, and `ER=p^{o(1)}`. Thus `H(R)≪X Λ(R)/E`. With `RQ/X≤exp(.5 w^1.05)`, count q first by Brun–Titchmarsh, then c by CRT with the endpoint error:

    H(R) ≪ M(R) (1+ERQ/X).

Both give the bound in (B), since `E=L^{o(1)}`. No use of (A). These are the two elementary bounds, not a resolution of the main crowded case: with pairwise coprime multipliers, for example, `log k₀∼(log 2) w^1.1` already exceeds `.5 w^1.05`.

**Single-tag base.** Uniformly in the allowed `P,s,K,v,g,Q`, one has `H(P)≪M(P)` by elementary arguments and BT. With the same inputs, uniformly also in an auxiliary squarefree product U of primes off `2pEgPK`, `1≤U≤exp(σ_i/4)` (including U=1),

    H(PU) = 2X Λ(PU)/E · ∑_{Q<q≤2Q prime, q≡v mod K} ρ_g(q)/q
              + O(exp(−c_grid σ_i) M(PU)),                               (2)

with an absolute `c_grid>0`. Here H, Λ and M have their same definitions at the auxiliary primes. Only to turn (2) into an asymptotic relative to its main term for positive density, use GRH as in SMOOTH §5: the split twist stays ramified at p, so the sum of `ρ_g(q)/q` is asymptotic to `∫_Q^{2Q} dt/(t log t)/φ(K)`. In the upper bound `H(P)≪M(P)` one can likewise include U as above with M(PU) instead. For U=1 the elementary per-orientation boundary error summed absolutely would lose order S times E. **This is not (A):** the first extra medium prime is already above `exp(σ_i/4)`, (2) excludes shared primes with K, and the desired error in (A) is smaller. The U>1 extension is unused downstream.

We give the near-critical uniform arc argument. Assume `Λ(PU)>0`. For each fixed q, root mod q, orientation on the bands and choice of root mod U, the normalized roots of `F_g(Ez)=0 mod qPU` as `z/(qPU)` are a translate of the `2^J` subset sums of shifts

    [2z_l (E q U (P/l))^{-1}]_l / l,

where `l|P` runs over the medium primes and `z_l²≡−4pg mod l`. This is just CRT. For uniform unit q-digits at these l the shifts are independent uniform punctured grids. The arc length under consideration is `δ_arc=2X/(E q P U)`, with `2^J δ_arc≍_r exp(σ_i)/U` by SMOOTH (3); in particular `δ_arc<1` eventually. Its position can be arbitrary, even a function of all shifts.

**Grid lemma.** Put `C=exp(500)` and `c_grid=1/C`. Except on a proportion `O(L^−20)` of those digits the arc count is `(1+O(exp(−c_grid σ_i)))2^J δ_arc`, simultaneously in position and the stated range of lengths. Couple the shifts to independent Haar shifts with errors `≤2/l` each by rounding. Thus each subset sum moves by `O(w L^{−10⁹})`. It suffices to test arcs with endpoints on a mesh of width `≤L^−3` and `O(L³)` points, enlarging and shrinking by rounding outwards and inwards after the perturbation. These lengths have `2^J δ_arc≥exp(.7 σ_i)` and the mesh and perturbation errors are negligible relative to `δ_arc exp(−c_grid σ_i)`. Here `δ_arc` also denotes a tested length. Good Haar shifts for those mesh arcs imply good rounded digits, so the bad-digit probability is at most the bad-Haar probability. The exceptional set is for each fixed U, not simultaneous in U.

For the continuous shifts omit the empty subset at cost one. Expand the centered moment of even order `m=2⌈Cw/σ_i⌉` for this arc, indexing the factors by m nonzero binary rows of length J. If a row is outside the real span of all others, its circle value is independent Haar even given the others, so this term vanishes. Indeed one can translate along a real null vector of the other rows in the torus. Likewise rank k (local to this argument) implies k independent uniform values. For a surviving matrix of rank k the absolute mixed moment is at most `2^m δ_arc^k`: expand the centering and note that dropping t rows costs at most t in rank and inserts `δ_arc^t`.

There are `≤(1+2^m)^m` column spaces, by choosing a basis of binary columns. Each k-space contains at most `2^k` binary vectors by injective coordinate projection. Put `d=m−k≥1`. After division by `(2^J δ_arc)^m` the contribution at this d is at most

    exp(O(m²)) (2^J δ_arc)^(−d).

For `d≥1000w/σ_i` this is `≤exp(−700w+o(w))`, since `m²=o(w)`. For the other d choose k independent coordinate rows and express the other d as linear forms on those k coordinates. Once the coordinate basis is chosen, these forms depend only on the column space: the same constraints apply to all J columns. Each of the k occurs with nonzero coefficient at least once, since otherwise the corresponding row would have been outside the span of the others. Some dependent row therefore involves `t≥k/d>C/1000` coordinates. For independent fair binary coordinates the probability its value lies in `{0,1}` is `≤2 binom(t,⌊t/2⌋)/2^t≤4/√t<exp(−200)`: flip negative coefficients, then each one-value family is an antichain, and use Sperner and Stirling. Thus the bound gains a factor `exp(−200J)` in this case. Since `J∼w` and `m c_grid σ_i≤3w` eventually, Markov at relative error `exp(−c_grid σ_i)` and the `O(L⁶)` arc union prove the grid lemma.

The exceptional proportion transfers to prime q in the desired class by applying Brun–Titchmarsh per unit class also modulo the medium part of P (`(P,K)=1`, `KP=p^{o(1)}`). This costs `O(L^−20 Q/(φ(K)L))` primes. Count all orientations at these exceptions, costing relatively `O(L^−20 /δ_arc)` against M(PU); the reciprocal arc length is `L^{log 2+o(1)}`. Else sum the estimate of the grid lemma, giving precisely the leading expression of (2) with its stated error, since the total orientation count is `ρ_g(q) PU Λ(PU)` and `δ_arc=2X/(E q P U)`. Brun–Titchmarsh bounds this expression by `O(M(PU))` without GRH, which itself is used only to compare the sum of `ρ_g(q)/q` with the prime integral divided by `φ(K)`.

**Alternative spacing handoff to SMOOTH §4.** In fact §2 also suffices to add spacing to that section's pre-spacing supply without any second-digit transfer at b. Take `U=1` and the interval `c∈V_i` instead of `0<c≤2X`; the constant in `≍_r` changes and the proof is unchanged. For each fixed g, s, split P, take no extra q marks; by the grid lemma and Brun–Titchmarsh at most `O_r(L^−20 XS/(P L))` primes in range have bad shifts (even without the `4Ds` congruence). Each q fixes at most one b. Summing uses `∑_{P split}1/P≤∑_P Λ(P)≤L exp(O(w^.98))` from SMOOTH (17), and at most `S 2^{d_{i−1}}` choices of s,g. The total `≪X L^−17` bad tuples is negligible even for the unweighted exception (7) of SMOOTH, since `I<1` eventually. On the other tuples with a splitting q the interval contains roots by relative occupancy. This use needs the prime cofactor, not a general rough cofactor.

## 3. Positive q-mark expansion

We keep SMOOTH's invariant (2), and also `t_v≥1−1/(hw)` in each incoming block v. This holds at launch by `W>0` and at later landings by the mandatory P. Put `I=I(t)` and take l equal to 1 or n, the number of distinct tags. In this section the letters l and z are not primes. There is a nonnegative linear combination of the q-class conditions of §1 majorizing the indicator that **all l incoming arguments** have profile t and satisfy the congruences at `k₀`. The sum of the coefficients weighted by `1/φ(K)` is

    ≤ exp(−l w I + O(l w^.6))/φ(k₀).                               (3)

Indeed, for `z_v=max(1,t_v)` multiply together over all pairs (tag, medium prime r in block v) the factors `1+(z_v−1) 1_{hit}` with hit defined by (1). Truncate the positive expansion to `≤100lw` chosen pairs. On the desired event this removes nothing; divide by `∏_v z_v^{l hw t_v}`. Every term is a sum of the allowed q-classes, including when several chosen hits involve one prime; use compatible unit digits only, as q exceeds all the tested primes.

In the independent unit q-digit law off `k₀`, restore the full product to bound its mean. For each distinct pair of tags the two polynomials (1) have no common complex root: real parts specify P and then imaginary parts specify s. Their nonzero integral resultants have log sizes `O(L)`. Outside the primes dividing these resultants or R, hits are disjoint at each r, with individual probabilities `ρ_f(r)/(r−1)`. At the exceptional `O(n²L)` primes the probability of some hit is `O(n/r)` by SMOOTH's constant-term omissions. Even paying `max z_v^n≤exp(O(n log w))` there costs `o(1)` in the log of the upper bound. Thus the product mean has log at most

    l ∑_v (z_v−1) hw + O(l w^.6),

by `z_v≤1+100/h` and SMOOTH §2's block mass errors. The class at `k₀` is independent of these primes. After division the blocks with `t_v<1` lose only `O(lw/(hw)²)` in the log by Taylor's formula. This proves (3). The positive expansion is material: a model comparison paying an absolute `L^−100` for all resultant primes would not suffice at this moment order.

## 4. Single labels and the diagonal reserve

For one fixed g count all tuples of SMOOTH (11) with the above s restriction, irrespective of past arrivals. At c put `u_v=ω_v(F_g(c))/(hw)`, counting distinct hits. Call u regular if

    ∑_v h |u_v−a−1| ≤ δ_i/(log w)²,      a=j/(hw).

It is then retained (`∑hw u_v≤100w`) and

    I₀+.55δ_i ≤ I(u) ≤ I₀+O(δ_i),       I₀=2 log 2−1.                (4)

Indeed all `u_v≥a>1` for sufficiently large p. The derivative of 𝒟 on `[1,100/h]` is `O(log w)`, and `∑h=1−w^−.02`, `a=1+δ_i+O(1/(hw))`. Expand 𝒟 around 2, using `𝒟′(2)=log 2` and `w^−.02=o(δ_i)`.

Under (A) the number of tuples on nonregular outputs is at most

    X/(DE) exp(−wI−B_i−Ω(k log w)),                                  (5)

where `B_i=(1−η)w 𝒟(a)`, `k=⌊w^β⌋` and `β=(α_{i−1}+3α_i)/4` in the notation of SMOOTH (2)–(4). Thus `σ_i=o(k)` and `k=o(w^{α_i})`, `α_i<.99` for each fixed step. Here k and the threshold T below are local moment and deviation parameters, not the level and type in SMOOTH. We need some loss smaller than the arrival and supply slacks, not a sharp large deviation.

To prove (5), fix one tag and one of the classes in (3). Count at the enlarged intervals in H(P). Off P the signed deviation

    Z_ε(c)=∑_{r∈𝓜, r∤P} ε_{v(r)} [1_{r|F_g(c)}−ρ_g(r)/r]

uses a sign per block, fixed for the moment. For nonregular u, choose `ε_v=sign(u_v−a−1)` with either sign at zero. Then `Z_ε(c)≥T=w δ_i/(2(log w)²)` by the block mass estimate: `w∑h|u_v−a−1|>2T`, its mass error is `O(w^.4)=o(T)` and removing P subtracts negligible reciprocal mass. The centered moment of order `2k` in the independent c-model off P is `≤(C₁kw)^k` for an absolute constant `C₁`: the exponential moment at `±√(k/w)` is `≤exp(O(k))` by independence, Taylor and total mass `O(w)`, and use the even power series of cosh.

By (A) the sum of `Z_ε(c)^{2k}` over the actual pairs counted by H(P) differs from this model moment times H(P) by

    ≤ M(P) exp(−w^.99+O(k log w)).

Indeed expand into ordered prime tuples, replacing repeated indicator powers by one occurrence before applying (A) to the product U of distinct indicated primes, possibly including primes marking q in (3). No discrepancy at all is charged for `U=1`. For the absolute costs at a prime occurring d times, with `θ=ρ_g(r)/r`, the sum of absolute coefficients times model probabilities is at most `θ^d+2^d θ≤2^{d+1}θ`. Group indices by their prime-equality partition (at most `(2k)^{2k}` choices), then sum with `∑θ=O(w)`. This proves the claimed error, even with repeated indices. Since `T²/(kw)≫w^{α_i−β}/(log w)^4` and `k log w=o(w^.99)`, §2 and Markov give `M(P) exp(−Ω(k log w))` after the union over `2^N` sign vectors. This covers the entire unretained tail too.

Apply (3) and sum over tags, using the bounded number of q dyads per P, `∑_{s≤S}1/φ(4Ds)≪w^{O(1)}/D` and `∑_P Λ(P)≤L exp(−B_i+O(w^.98))` from SMOOTH (17), which uses just prime masses and factorials. This gives (5) since `β>.98`. In particular we did not ask for estimates at the exponentially small exact no-other-hit probability in all the c blocks.

## 5. Crowded landings: charge the union of n labels

Let `𝒦(c,q)` count the tags of actual tuples in §4 at fixed c and q (the progression modulus remains K). Distinct tuples here have distinct tags. Write `(𝒦)_n=𝒦(𝒦−1)⋯(𝒦−n+1)`. Under (B),

    ∑_{c regular,q} (𝒦(c,q))_n exp(−nw I(u(c)))
      ≤ X/(E D^n) exp(−nwI+O(n w^.96)).                              (6)

For n ordered distinct tags, let y be the medium profile of the **union R**, with `hw y_v` distinct primes in block v. On a regular c counted for these tags,

    a≤y_v≤u_v,      ∑hw y_v≤100w,      I(u)≥max(.3,I(y)).

This uses (4) and monotonicity on `[1,∞)`. Substitute this weaker exponent in the summand, then drop the c-profile entirely apart from `R|F_g(c)` and the retained bound on y. The resulting weight is a function only of the tags. Apply the positive expansion (3), then (B) including §2's easy ranges. Aside from the common factor

    X/(EL) exp(−nw I + O(n w^.6) + w^1.05),

it remains to sum `Λ(R) exp(−nw max(.3,I(y)))/φ(k₀)` over tags with comparable P's agreeing mod D and retained y. Enlarging to finitely many q dyads costs `O_r(1)`. Two details are important for this sum.

**Multipliers.** The sum of `1/φ(k₀)` over the allowed s-tuples is `≤D^{−1} exp(O(n w^.7 log w))`. Indeed `k₀/φ(k₀)≪w^{O(1)}` by Mertens since `k₀≤4DS^n`. At each extension of an lcm H the ratio of old to new lcm is `(s,H)/s`, summing to at most `τ(H)(1+log S)` by summing over divisors. Instead of bounding this by all divisors of H, retain only divisors with `≤w^.7` prime factors **without multiplicity**, since they must divide the new s. H has `O(nw)` prime factors and every exponent is `O(w)`; hence there are at most `exp(O(w^.7 log w))` such divisors. This is the reason for the harmless s restriction. We can drop the remaining `D^{−1}` here.

**Products.** The needed estimate, not requiring a q-root hypothesis, is

    ∑ Λ(R) exp(−nw max(.3,I(y))) ≤ D^{−n} exp(O(w)).                   (7)

Here the sum retains comparability, `P_a≡P_1 mod D` and the bound on y; drop all restrictions from the s's. Repetitions among the P's are allowed. First fix all band parts. In summing their contribution to Λ, partition the n rows in each band by equal primes, at most `n^n` partitions. Each part costs `∑ 2/r=O(1)` over band primes r. Thus the total band factor is `exp(O(K₀ n log n))=exp(o(w))`, where `K₀=⌈w^.3⌉` is the band count, not the progression modulus.

At fixed y order the medium primes of R in each block, with factorial division. Each column in the n-row binary matrix is nonzero and the medium weight is bounded by the product of `2/r` over the listed primes. Apply the matrix sum **before Markov** in SMOOTH §3 (6); it gives at most

    exp(O(w)) max(1, exp(nw(Δ(y)+h)) φ(D)^{−n}),
    Δ(y)=max_{prefixes} ∑ h [H_a(y_v)−1] ≤ I(y).

Here are the three changes to the proof of that matrix sum:

1. There is no no-other-hit probability (already dropped there). Union columns must be nonzero, but permitting zero columns for the projected basis and entropy counts only enlarges them, after applying the `2/r` weights to the actual union.
2. Moving the band factors to the right sides translates the log-difference intervals relative to the first row. Their lengths remain bounded, so the real pivot interval lengths remain `O_r(1+n!)`.
3. Moving those factors likewise prescribes residue *ratios* rather than equality. Each nonempty fibre of the unit-group homomorphism is a coset of its kernel. Thus the same fraction bound `φ(D)^{−k′}` for class assignments holds, k′ the minimum of the ranks of the difference matrix over primes dividing `φ(D)`.

Multiplying by the penalty in (7) absorbs the first term since `log D=o(w)` and the second since `nwh=O(w)` and `n log(D/φ(D))=o(w)`. The number of retained y is `exp(o(w))`. This proves (7).

Together these estimates give (6), since `w^1.05=O(n w^.95)`. In contrast to comparing exact output profiles at a pair of labels, the harmonic mass of the unobserved primes can cost `exp(O(w))` here: its nth root is small enough.

## 6. Induction and limits

Use the launch of SMOOTH §2. At step i apply its §4 with the restriction in §1 here. As in SMOOTH §7 choose one c for each offered `(s,g)` at every surviving b and pigeonhole g. Thus for one fixed g at least

    X/(DE) exp(−w I−B_i−O(σ_i))

actual tuples are available. Delete (5), then select one regular profile u at a cost `exp(O(w^.1 log w))`. Put `I′=I(u)`; by (4) and the incoming invariant, `w(I′−I)≥log D` eventually because `δ_{i−1}=o(δ_i)` and `log D=o(wδ_i)`.

Each c supports only `O(1)` possible q. If at least half the retained tuples are at `𝒦(c,q)<2n`, divide by `O(n)` to get at least `(X/E) exp(−wI′−O(w^{α_i}))` distinct c, as required. Otherwise use `𝒦^n≤2^n(𝒦)_n` for `𝒦≥2n`. By (6) and Hölder the number of distinct c in this case is at least

    (X/E) exp(−(n/(n−1)) (wI′+B_i+O(σ_i+w^.96))).

Indeed the count to the power n is bounded above by the support size in `(c,q)` to the power `n−1` times the n-th moment, and both powers `D^n` cancel. Since `w/n=O(w^.9)` and `B_i=O(w^{α_i})`, this also gives SMOOTH (2), including `I′≤I₀+O(δ_i)` by (4). The c profile meets the quota in every block. The locks and the strict inequalities are exactly those of SMOOTH §7 (using [CHARGE](../z129/CHARGE.md) §3). Thus its conditional theorem follows with (A),(B) in place of (Q). ∎

**Assessment.** This does not resolve the large-discriminant problem. In (A), already one extra prime can exceed the number of orientations surviving in the short arc; for `U≫exp(σ_i)`, control of a translate uniformly for each q cannot yield a relative count at a particular class. In (B) the tolerable loss is larger than every fixed log power, but both the progression K and `RQ/X` can still be exponentially larger than that allowance. Counting one side by a sieve and the other by all possible roots, as in §2, leaves the smaller of those two losses, not their product, but does not force either to be small. No cancellation in the large prime's root as a function of q is asserted here.
