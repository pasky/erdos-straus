# CUT — turn repeated large-prime incidences into a much larger opening debt

## §0

Result (§1): At fixed hard p, sufficiently many **distinct large prime divisors at the same b** permit a strict drop in minimum debt from at least `exp((log X)^8/4)` to `X<b<2X`, `X=(log p)^1000`. The new credit contains the old price H, while the price **rises** from H to Hb. The debt ratio `exp(Θ((log log p)^8))` exceeds every fixed power of the polylogarithmic b but is much smaller in absolute terms than CHARGE §4's `exp(c log p/log log p)` guarantee at a different scale (new debt `p^(.05+o(1))`).

Label: PROVED relative to Dirichlet GRH (external Lean verification reported in [z84 LIT_SCOUT](../z84/LIT_SCOUT.md) §2; unrefereed; deductions not formalized), the classical GRH prime-character estimate as in [z131 RANK](../z131/RANK.md) §2 `4101650ab`, quadratic reciprocity, partial summation, Cauchy–Schwarz, Markov, Mertens, lower fundamental lemma in dimension one, Kneser's addition theorem for finite abelian groups (for product A of sets Aᵢ with stabilizer J, `|A|≥|J|+∑ᵢ(|AᵢJ|−|J|)`) and [z129 CHARGE](../z129/CHARGE.md) §3 at `a0563abc2` (elementary unrestricted lock). No effective onset or priority claim.

Result (§§2–4): At every sufficiently large hard prime, **either** two strict whole-debt decreases among unrestricted minima with all debts at polylogarithmic scale (ratios `4<H/b<17` and `b/c≍(log X)^10`), **or** the separate §1 drop `H′/d₀′ → b` with `H′` much larger than the first-arrow `H≍X`, each alternative with many distinct b. No claim which alternative occurs.

Label (dichotomy): PROVED relative also to the internal arguments in [z131 WIDE](../z131/WIDE.md) §§1–3,7 `eab23f878`, [CORREL](../z131/CORREL.md) §§2–4,6 `5b03c1cca`, [PRIMITIVE](../z131/PRIMITIVE.md) §§1,4,5 `7f4117006` and [DENSE](../z131/DENSE.md) §2 `265005188` including [z129 BIT](../z129/BIT.md) §2, with their applicable inputs (versions in `471e59584`). In particular **conditional on the correctness of the adaptations of Hughes [arXiv:2612.15815v1](https://arxiv.org/abs/2612.15815) proof internals**, not the cited theorem statements alone; Dirichlet GRH as above, fixed-progression PNT, reciprocity, CRT and Hensel, Erdős–Turán, Cauchy–Schwarz, elementary moments, Dirichlet polynomial mean value, Borel–Carathéodory and truncated Perron. The new small-scale use in §3 combines WIDE's growing bands with CORREL's large-prime saving. No reliance on an external formalization of this combination or the Hughes adaptations. The case split, (5) and the concentrated branch do not use Hughes. It enters only through §3, for the third level of the diffuse branch.

Result/Label (§5): A conditional link test, PROVED by elementary counting and Kneser, application relative to CHARGE §3. It does not close the gap in §4.

Scope: Only a local minimum over both types, all lifts and all credits at **each chosen direct level**, never a minimum over levels. No compactness, iteration from an arbitrary input, reduction of price asserted from the opening to the end or ES conclusion. The large-prime condition uses actual divisors; in §1 the auxiliary modulus t is chosen **after** those primes and remains far below them. Numerically vacuous: already `w^(1/4)>4·10¹¹(log(10w))²` in the progression budget below needs `w=log log X≳6·10^63` for §§3–4 (diffuse branch), hence for this proof of the dichotomy. This is not a sufficient onset.

Assessment: (1) is heuristically rare, not a generic source. In a random-F model with Poisson mean `Θ(1/l)` for dividing q in the dyad, `l=log X`, the probability of at least `⌈l^7⌉` is `exp(−(8+o(1))l^7 log l)` by Stirling. Even summing over at most `2X^1.1` choices of b,g,P at a given p leaves this order in the exponent. This is not a bound for actual primes. Neither the threshold nor the polynomial matches [MICRO](../z131/MICRO.md) (M); its failure does not supply (1) by that argument.

Review: Internal cross-lab Opus, all ACCEPT-WITH-FIXES.
* At `f28d2ba4b`, [A](../../data/z132/xreview/REVIEW_CUT_OPUS.md) `6cd9dd02e` and [B](../../data/z132/xreview/REVIEW_CUT_OPUSB.md) `7301687bf` checked §§0–1 including the sieve, collisions, Kneser and transfer, CHARGE interface and MICRO comparison; toy checks included 149 recipient and 78 opening locks (A) and 940 pairs of locks (B).
* At `1d6fdf7ac`, [C](../../data/z132/xreview/REVIEW_CUT_OPUSC.md) `2a7d1e617` checked §§0–4, [D](../../data/z132/xreview/REVIEW_CUT_OPUSD.md) `9de19852e` §§0,2–4 and the §1 interface. Both examined §3 at parameter and conductor level against WIDE and CORREL; C also spot-checked Hughes pp. 30–31. C replayed 200 first-pair and 1,737 third-lift identities (not minima); D checked 600 third lifts including 149 locks and 3,000 span trials.
* At `719a88c07`, [E](../../data/z132/xreview/REVIEW_CUT_OPUSE.md) `388b43048` checked §5, the residue and recipient algebra from §1 and 3,000 toy Kneser examples, not the lock proof or §§2–4. The audits did not independently reprove Hughes or the inherited WIDE machinery, verify external formalizations, or test asymptotic scales, onset or priority. The fixes here were not separately re-reviewed.

Triage: NULL (pointwise partial transfer).

STATUS delta: none.

|Screen|Where|
|---|---|
|F1 odd squares|No split launch prime t of class 3 mod 4 at an odd unit square; also the negative bit and the large-prime conductor in §3.|
|F2 numerator eight|The `4H−1` label, square 4 and corresponding lift are used. No even-factor assertion or prediction at 131,241.|
|F3 composites|Primality in character independence, gcds and locks; no claim at 4545.|
|F4 restricted|Not an integral triple, much less ★, López or II₁. No restricted prediction at 409,2521,3361.|

All sampling, also near squares, holds p fixed. In §1 even complete coverage in an auxiliary group is **not** coverage in the tied payment group at b.

## 1. Selecting the launch prime last

Put `L=log p`, `X=L^1000`, `l=log X`. Take p a sufficiently large prime in `{1,121,169,289,361,529} mod 840`. At each direct `0<k<p`, `k≡3 mod 4`, `x=(p+k)/4`, minimize over positive integers

    T=1 (I) or p (II),     G|x,   u>0,     k|T+4Gu²,
    d=(u,x/G),   debt u/d,   credit Gd,   price Gu.

**Large-multiplicity lemma.** Let `X<b<2X`, `g∈{1,2}` and `1≤P≤X^.1` odd with `P|F=b²+4pg`. Suppose there are at least `⌈l^7⌉` distinct primes q in `(32X/P,64X/P]` with

    q|F,        Pq≡−1 mod 4g.                                        (1)

Then for some prime `t∈(L^80,2L^80]` and some product m of P and an odd subset of these primes, putting `H=(m+1)/4`, the following Type II lifts attain the unrestricted minimum debts at their respective levels:

    k₀=(p+4H²)/t,        G=1,   u=H,          (credit,debt)=(d₀,H/d₀),
    k₁=(p+4H² b²/g)/m,   G=g,   u=(H/g)b,     (credit,debt)=(H,b),     (2)

with `H≤exp(2l^8)`, `d₀≤(t+1)/4`, `H/d₀≥exp(l^8/4)`. Even the **price** H enters the next credit, but the new price is **Hb**, not b. Relative to p both debts remain subpower.

**Proof.** Retain `⌈l^7⌉` primes. Reserve two, `q₁,q₂`. Make `⌈l^5⌉` disjoint blocks of `⌈2l⌉` primes from the others. Also fix a disjoint initial group of the largest odd number of primes not exceeding `l^7/2` in cardinality. This fits since `2+⌈l^5⌉⌈2l⌉+l^7/2≤⌈l^7⌉` eventually. Only this cardinality, not the magnitudes within the dyad, matters. Every odd product of these q has the same residue modulo `4g` as one q, since every unit has square one there.

Set `T₀=L^80`. Use primes `T₀<t≤2T₀` satisfying

    t≡3 mod 4,    (−p/t)=1,     (q₁q₂/t)=−1,
    (t−1)/2 free of primes ≤l^5,   t∤P.                              (3)

There are `≫ T₀/(l log l)` such primes. Indeed for any odd squarefree `a≤L` the count with the first three conditions and `a|t−1` is

    (Li(2T₀)−Li(T₀))/(8 φ(a)) + O(√T₀ L²).

Project the residue condition and signs by characters; the three square classes `−1,−p,q₁q₂` remain independent modulo twists at a since its prime factors are odd and smaller than `q₁,q₂,p`. Apply the GRH prime-character bound as in [z131 RANK](../z131/RANK.md) §2 (the log of the modulus is `O(L)`). The summed error is negligible. The odd-prime densities `1/(r−1)` have dimension one and lower product `≫1/log l` by Mertens; the lower fundamental lemma applies since `log L/log(l^5)→∞`. The 2-condition is automatic and deleting prime factors of P costs `O(l)`.

For one block consider the N integer products of **even** subsets, including 1. They are distinct by unique factorization, `N=2^(⌈2l⌉−1)>T₀²`, and their logs are `O(l²)`. For distinct products A,B at most `O(l)` possible t divide `A−B`, by size. Thus over the primes (3) the expected number of ordered collisions modulo t, diagonals included, is

    ≤ N + O(N² l² log l / T₀).

By Cauchy, fewer than `T₀/l^4` distinct residues would cost more than `N² l^4/T₀` collisions. Hence the expected fraction of blocks with fewer residues is `O(log l/l²)=o(1)`. Choose t with at least half the blocks good. This does **not** require a simultaneous upper bound for every block or independence among them.

In the unit group mod t take products of one available residue per good block. The product set has stabilizer J. If its index exceeds 2 it must exceed `l^5` by (3). But then Kneser's theorem gives size at least

    |J| + ∑_{good blocks} (T₀/l^4 − |J|) > t−1,

because `|J|<2T₀/l^5`. Thus J has index at most two. The additional choice of 1 or `q₁ q₂` supplies **every unit** by (3), since the index-two subgroup of the cyclic unit group consists of the squares. Multiply also by P and by every prime in the initial group, all units. The resulting m satisfy (1)'s residue requirement `m≡−1 mod 4g`, divide F, and can be prescribed in **any** unit class mod t. Choose `m≡−1±2√(−p) mod t`, in an orientation where the residue is a unit (at most one fails, when `t|4p+1`). Then `t|p+4H²`. We have `g|H` and `l^8/3≤log H≤2l^8` for large p from the number of initial primes, each exceeding `X^.9`.

Both levels in (2) are now integral and `3 mod 4` (at m use `4H≡1`, hence `4g(p+4H² b²/g)≡F`). They are direct since the numerators are `p+p^o(1)` and both t,m are `p^o(1)` and grow. At the first level `t x₀=p(t+1)/4+H²`, so `d₀=(H,x₀)=(H,(t+1)/4)` since `H<p` and `(t,H)=1`. At the second `x₁=H V`, `mV=p+(H/g)b²`, hence `(V,b)=1`. This gives the displayed pairs. Both locks follow from CHARGE §3 (2): `R=Gu²`, `x/k`, and both debts are `p^o(1)`, whereas `k=p^{1−o(1)}`, with squarefree displayed coefficients and debts greater than one. By its equality case every minimizer at k₁ has credit divisible by H, and at k₀ the prices of minimizers are multiples of H. ∎

**Comparison.** Formula (2) uses CHARGE §4 (4)'s transfer, allowing also `g=2` and `d₀>1`, with m built from supplied divisors of F. It closes no branch of MICRO §5. Failure of its (M) only gives a threshold `Q_b>l^.053` over all P, not `⌈l^7⌉`, and its g is a bounded odd prime from a different list, not 1 or 2. Even just covering all units at our t needs `≫l` primes by counting subsets. The fixed P alone is not the central issue: if allowing the range `X^.9<q≤64X` in the proof, with different eligible P for the same F, one could pigeonhole q modulo `4g` and keep any one corresponding P at a loss of at most `φ(4g)` in the count.

For either g with `4g|b`, a product divisor `m|F` with `m≡−1 mod b` would already be enough for ES by MICRO §5. The proof varies t, not b. It cannot replace t by that prescribed modulus. In particular removing all but small-index stabilizers used a sieve on `t−1`, not just the sizes of the products.

## 2. A launch dyad and the dichotomy

Keep `L,X,l` from §1 and now set

    w=log l,  T=l^10,   Z=log T=10w,   S=⌊T²⌋,   Y=X/T,
    U=exp(w^(5/4)),     K=⌊√w⌋.

Here T denotes the new spacing parameter, **not** `log p` as it does in PRIMITIVE; below all displayed minimizers are Type II.

**Theorem.** For every sufficiently large such p at least one of the following holds.

* **Diffuse:** At least `X^(1−o(1))` distinct `X<b<2X` occur in three Type II lifts attaining the unrestricted direct minima, with (exhibited credit, minimum debt)

      (1,H) → (H,b) → (bs,c),    4b<H≤17X,    Y<c<2Y.               (4)

  For each such b after fixing the first two levels, at least `T^1.9` distinct `s≤S` have `(4bs−1|p)=−1` and admit the last lift for c in any prescribed residue class modulo `M≤T` coprime to `4bs−1` and inside any open subinterval of `(Y,2Y)` of length `Y/T`. The bar in `(4bs−1|p)` denotes the Legendre symbol.
* **Concentrated:** At least `X^(.999−o(1))` distinct `X<b<2X` each admit both the first arrow of (4) and, **separately**, (2). Write `H′,d₀′` for the parameters H,d₀ of (2) here, to distinguish them from `H≍X,d₀=1` in the first arrow of (4). In (2) `H′/d₀′ ≥ exp(l^8/4)`, so the drop ends far below every fixed positive power of that opening debt. The price H′ is paid in full but the new price is `H′b`. In fact (1) holds at each of these b with the **same P,g**.

In both conclusions each b is divisible by `4g`, with g the coefficient at the second level of the first arrow. The powers in the counts do not measure the number of paid levels. No solution of [MICRO](../z131/MICRO.md) (M) is asserted.

**Setup.** Use PRIMITIVE §1 with this Z; D is the product of `⌈10000 Z⌉` distinct primes in `(Z²⁰,2Z²⁰]`. Choose E on `⌈100Z⌉` primes in `(Z⁴⁰,2Z⁴⁰]` satisfying PRIMITIVE (6): the sum of `1/f` for odd nonsquares `1<f≤√(8XT²)` with `(r/f)=1` for every prime `r|E` is at most `T^−10`. Its proof (§4 there) applies since the small tests `f≤exp(5000 Z log Z)` use GRH only at these auxiliary conductors, and the period count above that threshold has `O(l+Z)=O(T)` dyads. Put `J=⌈10⁹ Z log Z⌉`. Take `g∈{1,2}` and a product P of J distinct primes `r∈(Z³⁰,2Z³⁰]` split for `−pg`. As in PRIMITIVE §4, on primes with `(2/r)=−1` one of the two choices works for at least half the primes, by the fixed-AP PNT for their supply.

Set

    R=4g D² E,    B=RP,    Ω={X<b<2X: R|b, b²≡−4pg mod P}.

Then `log R≤450000 Z log Z`, `log B≤4·10¹⁰ Z(log Z)² < log U` for large p. The `2^J` classes give `|Ω|∼X 2^J/B=X^(1−o(1))`. A launch incidence `(b,q)` here means `b∈Ω`, q as in (1), and the first two lifts in (2) with `m=Pq`, `d₀=1`, **some** `L⁸<t≤L¹⁶` prime, not the t of §1. Count each pair once, writing `I_b` for the number of q. We claim

    ∑_{b∈Ω} I_b ≫ |Ω|/l,       I_b ≪ L/l.                            (5)

The upper bound is by `F≤9p` and `q>X^.9`. For the lower bound follow PRIMITIVE §4, retaining `log p=L` in the old launch pool and GRH errors. The split q for `−pg` in the dyad number `≫X/(P l)`; they are relatively equidistributed on units modulo P and separately at every modulus through `8L³²` needed for the initial lock. Indeed the GRH log-weighted error `O(√(64X/P) L²)` per class costs `X^{−.466+o(1)}` or less relatively (`P=X^o(1)` and `L³⁴=X^.034`); the twist survives at p. Apply partial summation for the counts.

As in DENSE §2 take split primes `t≡3 mod 8` for `−p` in that pool with bounded `∑_{r|(t+1)/4, r prime} 1/(r−1)`. They have reciprocal mass `≫1` by the GRH estimate there; `t>P` eventually. On the split q impose `Pq≡−1 mod 4g`, one orientation of `p+4H²≡0 mod t` for which m is a unit, and exclude `m≡−1 mod r` for primes `r|(t+1)/4`. These last exclusions are automatic at factors of P; all other such r are odd. Thus each marginal probability is `≫1/t`, with joint upper bound `O(1/(tt′))` at distinct t,t′ retaining only orientations. Cauchy–Schwarz gives a positive proportion of q with some such t.

Over **all** split q, the roots `z/m` of `R²z²≡−4pg mod m` have normalized discrepancy `≤exp(−10⁷ Z log Z)` off an `o(1)` fraction of q. Indeed `R` is a unit modulo m. The CRT absolute cosine product over P at frequencies through `exp(2·10⁷ Z log Z)` has mean `≤(1+o(1))2^(−(J−o(J))/2)` since `O(Z)=o(J)` primes of P can divide the frequency; use the above equidistribution modulo P and the independent-units cosine second moment as in PRIMITIVE §4. Erdős–Turán then Markov give the claim. Subtract these failures from the positive t-proportion, without requiring joint equidistribution. Each remaining q supplies `≫2^J/R` roots `b=Rz` in range since the normalized length is `≥1/(64R)`. The calculation after (3) in §1 applies now with `H≍X`, `d₀=1` by the exclusions, and `H>4b`. This proves (5).

## 3. Wide signs at `X=L^1000`

Here we check the only Hughes-dependent input. For each fixed progression `ℬ={X<b<2X:b≡v mod B}` in Ω, use the multipliers `1≤s≤S` with `(4vs−1,P)=1`. Then `n_s=4bs−1` is coprime to B. The relative loss among s is `O(J/Z³⁰+J/S)=o(1)`. Outside `O(|ℬ| T^−1.98)` elements b of ℬ there are `≥T^1.9` such s with

    (n_s|p)=−1,    exactly one prime of each band dividing n_s,
                          each occurring to exponent one.             (6)

The bands are WIDE §1's `P_i=(exp(w_i),exp(2w_i)]` with `w₁=l^.05/2`, `w_{i+1}=16w_i`, `1≤i≤K`. This is a relative estimate in the progression, not in the incidences `(b,q)`.

**Parameter check.** Use the proof of WIDE §§1–3 with Boolean test 1, replacing the large-conductor part of §2.3 as in WIDE §7 and CORREL §6, **not** applying WIDE's stated range. For clarity, WIDE's global `L,w,U` become `l,w,U` here, its local l becomes `l′=log x` at dyadic sizes `x≍Xsu` for distinct multipliers s,u, and `l′=(1+o(1))l`. WIDE's `T` in §2 is the arc parameter `U^1000`, not our T. Take the same bounded weight `0≤W(n)≤6` of its §3 (band test times the number of prime factors in `Q=(X^.18,X^.19]`).

* In the signed cross sum of WIDE (3) extract `k∈Q` from `n_s` and a product a of one prime per band from `n_u`, so `mk=u n_s`, `mk+u−s=a h`. Here m is local. The split into classes of k modulo `4suB≤U⁴` fixes the class of m, and the separated β on k has the factor `(k|p) k^{−σ+iτ}`, supported on such primes in one class, `0≤σ≤1, |τ|≤x⁵`. Both lengths exceed `x^{1/6}`, as `.18l−l′/6≫l`. These primes exceed `exp((l′)^.95)` and `U⁴`. No reduction for general ξ is needed: the band values are the unimodular `(r|p)` with `r<p`.
* The model moment and minor-arc transfer in WIDE §§2.1–2.2 use the character only as unimodular band values and bounded coefficients. Keep their `J′=⌊(l′)^.05⌋`, `R′=⌈(l′)^.30⌉` (local J,R), `f=exp(w₁)`. The band product scale `Y′` and auxiliary scale `d₀′` have logs `≤(l′)^.07, (l′)^.13`, since `16^K=l^o(1)`. The dirty Schur saving needs `K log(J′+1)≫ log U` with ratio tending to infinity, true as `K∼√w`. All path and boundary log losses in §2.2 are `o(l′)` with these unchanged lengths. Thus the same cube and trace errors and minor-arc bound apply. There is no `log p` loss in this part.
* On the major arcs the band primes can be much smaller than `log p`. Use WIDE §7 (7): the normalized band sum `B_λ(t)` exceeds `U^−A` in modulus in `|t|≤x²` only on a set of measure `exp(o(l′/(log l′)²))` for each fixed A. Indeed its bound there is `≪x² U^{2Aj} (j!)^K (exp(O(K))/Y′)^j`, `j=⌊log(x²)/log(4Y′)⌋`, with `log Y′≫(l′)^.05`; this is independent of p. Instead of the shortened large-prime range of WIDE §7 we have `N′≥x^{1/6}`, so CORREL §6's normalized GRH estimate for `N_β(t)` saves `x^{−.015}` on the entire range `|t|≤x²`. In detail project the class by characters on units, adding the rational arc character of modulus `q′≤U^1001` as in WIDE §2.3. As `4suB q′<p` the twist stays nonprincipal at p, with log modulus `O(L+l′)`. The bound `≪(N′)^{−1/4}(L+l′)²(l′)^{O(1)}` suffices since `L≤x^.0011`; the extra Perron height `2x⁵` is covered by CORREL §6. Even fixed U-powers are absorbed. This replaces WIDE §7's bound for the large prime sum, equally on the conjugate copy. On the exceptional set use this saving with the trivial bound for the other factor `M_α^{(s₀)}` of (8.13), and outside it use the `U^−A` band saving with (8.14). Thus WIDE §7's central integrals still save arbitrary powers of U times `1/s₀`; the tail, classes and arc costs in §2.3 are unchanged. This gives WIDE (2) in this restricted use and hence (3) by its §3, including the truncated Perron losses.
* For unsigned transfer only the bands and Q-counts are tested. WIDE §3's truncation order `⌈w^{3/2}⌉` gives error saving `U^−20`, and all CRT term counts are at most `X^{.38+o(1)}` with rounding per class `O(B/X)`. The disjoint-class and square costs are unchanged since these primes exceed every fixed power of U. The mean `m₀=exp(−O(K))=T^{−o(1)}` by Mertens. Thus the unsigned centered and signed uncentered second moments for the sum over s are `O(S m₀)` as there. Chebyshev at a quarter of the unsigned expectation gives (6), since the choice count is `(1−o(1))S`, `S m₀=T^{2−o(1)}`, and `W≤6`.

## 4. Spacing and charging the two branches

Apply PRIMITIVE §5 in each progression of Ω. Here are the details that depend on the scales. For every admitted s the columns indexed by primes r of E, with entries `(r/q′)` on primes `q′|n_s`, have product sign `(r/n_s)=1` by reciprocity. An extra annihilator beyond valuation parity would give an odd nonsquare `f≤√(8XT²)` dividing `n_s`, with `(r/f)=1` throughout E (take the smaller of an extra squarefree divisor and its complement). The class has relative mass `≤2/f` in the progression since `(f,B)=1` and `B√(8XT²)=o(X)`. Thus the E-test of §2 and summation over s remove relative mass `O(T^−8)`. Else each (6) gives a squarefree `e|E` with `−4pe` a unit square modulo `n_s`, by the parity `(−p/n_s)=1` and Hensel.

For every such e, PRIMITIVE §1 applies outside a further relative mass `O(T^−100)`. Indeed `K≥10⁵ log Z`, `w₁≥Z(log Z)³` eventually. Fix `s≤S`, `e|E`, `M≤T`, a residue of the translation parameter in (1) there, and a list of one prime `r_i` in each band, product A. Conditional on the exact single powers of the listed primes in the uniform CRT model, `n_s/r_i mod r_i` are independent uniform units since `(4sB,A)=1`. Where a root exists choose either local orientation, so the switch formula PRIMITIVE (2) gives the independent punctured grids. Its §1 bounds the bad mass for this list by `T^−300/A`, uniformly in the translate from all other factors. Rounding over classes modulo `BA²` costs at most `O(A²B/X)` relatively. The list count and each A are `X^o(1)`, and `∑1/A≤1` by Mertens. Sum also over s, M and translations and `τ(E)≤T^70`. No independence after imposing the bit or the unlisted splitting conditions is needed.

At each retained (6), `e D²|bs` and `M n_s T^−8≤8X T^−5<Y/T`. The primitive arc thus supplies `a|D` and c in the prescribed class and interval with `c²≡−4pe a² mod n_s`, `(a,c)=1`. Take

    G=e a²,   d=bs/G,    u=dc,    k₂=(p+4Gu²)/n_s.

Then `x₂=bs V` with `n_s V=p+d c²`, hence `(c,V)=1`. The displayed credit is bs, debt c. Reduction to coefficient e and root au keeps this debt because `(au,x₂/e)=ad` by primitivity. CHARGE §3 applies since `Gu²,x₂/k₂,c=p^o(1)` and `k₂=p^{1−o(1)}` is direct, `3 mod 4`. This proves the unrestricted lock for the exhibited lift, not that every minimizer pays b.

By (5) at least half the incidences have `I_b<⌈l^7⌉` or at least half have `I_b≥⌈l^7⌉`. In the first case there are `≫|Ω| l^−8` distinct b. The deletions in §§3–4 cost `o(|Ω| l^−8)` **before** requiring any q, so (4) follows. In the second case there are `≫|Ω|/L=X^{.999−o(1)}` distinct b with (1), each already having a first arrow of (4). Apply §1 separately at each. This proves the dichotomy. ∎

In particular the high-multiplicity outcome need not meet (6) at any of its selected b by this argument: the available exception estimate `T^−1.98` exceeds `1/L`. Conversely in the diffuse outcome neither debt drop was shown to be a fixed power of the preceding debt. The two outcomes are not mutually exclusive and the auxiliary modulus t of §1 does not remove this gap.

## 5. A test for using a previous arrival instead of t

**PROVED, elementary and Kneser; application relative to CHARGE §3.** This does not close the gap in §4. Fix a b with (1), and choose `Y₀≥X` with `V₀=log Y₀`. From the available q reserve an odd number of them for a base product `m₀=P∏q`, and make J₀ disjoint further blocks of `⌈2V₀⌉` distinct unused q each, with `J₀≥4`. Let ℬ be any collection of integers `Y₀<B′≤2Y₀` coprime to `m₀` and all the block primes. One may require a congruence on B′ or intersect with any set of arrivals. Put

    Δ=max(1, max_{1≤u≤exp(5lV₀)} #{B′∈ℬ:B′|u}).

Apart from at most `48Y₀Δ/J₀` values of B′, the following holds. If no product m of `m₀` and even subsets in the blocks satisfies `m≡−1 mod 4gB′`, then in

    𝒢=ker[(ℤ/(4gB′))^× → (ℤ/(4g))^×]

there is a subgroup of index between 2 and `J₀/2`, **not** containing `−1/m₀`, which contains **all pair products of distinct primes** within each of at least half the blocks. Here `m₀≡−1 mod 4g` by construction, and all pair products belong to 𝒢. In particular this is a joint obstruction, not a separately chosen subgroup at every block.

**Proof.** Each block has `N=2^(⌈2V₀⌉−1)>Y₀` distinct integer even-subset products, all `≤exp(5lV₀)` by (1). In this block the total number of ordered collisions modulo `4gB′`, summed over ℬ, is `≤2Y₀N+ΔN²≤3ΔN²` by charging differences. Fewer than `8Y₀/J₀` residues costs more than `J₀N²/(8Y₀)` collisions by Cauchy. Thus at most `24Y₀Δ/J₀` moduli fail per block. Summing over blocks and removing at most `48Y₀Δ/J₀` moduli leaves at least half the blocks with at least `8Y₀/J₀` residues each.

Let Stab be the stabilizer in 𝒢 of the product set of **all** blocks (no base product). As `|𝒢|≤B′≤2Y₀`, Kneser's bound as in §1 forces `|Stab|≥4Y₀/J₀`. This product set contains 1, hence Stab; it omits `−1/m₀` by hypothesis. Thus `2≤[𝒢:Stab]≤J₀/2`. Each block not contained in Stab meets at least two Stab-cosets, since the empty subset is allowed. By the same Kneser bound their number is at most `[𝒢:Stab]−2` since the product omits a whole Stab-coset. This gives the pair condition. ∎

For primes B′ one has `Δ≤5l`. Requiring at most k prime factors with multiplicity gives `Δ≤(1+8lV₀)^k` by counting products of at most k prime divisors of u. With all prime factors at least `exp(V₀/w′)` for `w′≥1`, there are at most `5lw′` available primes and at most `2w′` per B′ with multiplicity, giving `Δ≤(1+5lw′)^(2w′)`. The exception estimate is **absolute**, without a density factor for any prescribed progression.

For the application keep the total q count `≤⌈l^7⌉`. Suppose B′ is the debt of a preceding exhibited unrestricted minimizer, itself reached by a strict transfer, and require **also** `B′>b` (automatic if `Y₀≥2X`, not from `Y₀≥X` alone). If the congruence succeeds then `H=(m+1)/4` in (2) is divisible by B′. Thus the second level of (2) alone appends a strict drop to b, crediting B′ in full: `m|F`, `g|H` and `m=p^o(1)` suffice for the lock.

The problem is structural: using the incidence list of (5), `J₀≤I_b/(2V₀)≪L/(lV₀)`, so the **budget** `Y₀Δ/J₀ ≫ Y₀ lV₀/L ≥ Y₀ l²/L` for every `V₀≥l`, even with Δ=1. With the q-cap it is at least of order `Y₀/l^6`, already above the density budget for a set prepared as in Ω (where `2^J/B=o(l^−6)`). This is not a lower bound on the actual exceptions. The absolute bound does not justify deleting `o(Y₀/L)` values or charging a sparse earlier arrival set, even before the subgroup issue. No primality or roughness of those earlier debts is asserted.
