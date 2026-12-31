# RADIAL — how large can the shift of a funded pair be?

## §0

Result: For **distinct integral** roots, the largest R giving a payment by (1) has quantile order `L³/w` for prime R and `L³` for arbitrary R with `s≡±r (R)`; allowing mixed signs gives order `L³w` for **candidates**, which need not pay. Here `L=log P, w=log L`; repetitions defeat all three upper cutoffs.

Label: PROVED. Upper bounds (§§2–3) effective rel. Brun–Titchmarsh (BT), Mertens, Chebyshev, divisor bounds and quadratic ideal factorization (also fixed-modulus PNT at 8 or 840 to normalize counts). Lower bounds (§§4–6) and §7’s growing-prime-R repeats ineffective rel. PNT in fixed progressions, Siegel–Walfisz, BT, Bombieri–Vinogradov (BV), Mertens and divisor bounds. The other §7 limits are qualitative via CRT and fixed-progression PNT. Reciprocity for F1. Only the payment and level-minimum interpretations, not the counts, use [VEER](../z134/VEER.md) §§1–4 with [HINGE](../z132/HINGE.md) §2 and [PUSH](../z132/PUSH.md) §1. No priority claim.

The lower bounds are numerically vacuous here: the `P^.001` tags and ineffective Siegel–Walfisz constants give no checked finite range. In §5.2 the savings of about `.19` and `.39` in the exponent of L face root-count losses `L^{O(1/log w)}`.

Scope: Each X or Y **integer** budget `Mrs | N`, at primes `p≡1 (8)` in `(P,2P]`, hence also within each hard class. Upper bounds simultaneously over all shifts, not just a menu. A mixed pair need not pay. No p-letter in X, no signed fractions, no obstruction to general ES and **no prescribed-prime supply**.

Review: Independent hostile cross-lab Opus reviews, both ACCEPT-WITH-FIXES at `e464a87e8`.
* [A](../../data/z135/xreview/REVIEW_RADIAL_OPUS.md) `561aaee31`: §0, §1 upper assertions and path interface, §§2–3 and §7 by hand, not §§4–6. Replays included 1,061 exact payments, X/Y eliminations, (5), eight repeat examples and bounded scale samples.
* [B](../../data/z135/xreview/REVIEW_RADIAL_OPUSB.md) `8c114b28f`: §0, §1 lower assertions and path interface, §§4–6 by hand, not §§2–3 or §7. Replayed color spans, moment and truncation exponents, tag budget and local comparison.
* Both checked the exit identities and minimum hypotheses, not a fresh audit of VEER/HINGE/PUSH internals. Neither verified asymptotic scales numerically or checked priority. These post-review clarifications were not separately audited.

Triage: BARRIER-SCOPED (distinct-pair strategies requiring larger R); not an ES record.

STATUS delta: none.

|Screen|Check|
|---|---|
|F1 odd squares|At an odd square coprime to R every prime factor of N has positive Jacobi sign at R by reciprocity and the supplement at 2; `M≡−r²` requires negative sign.|
|F2 numerator eight|The receiving shifts divide by four; no extra even factor forced, no assertion for 8/131 or 8/241.|
|F3 composites|Prime averages, no assertion at 4545.|
|F4 restricted|Not a ★, López or single-field claim at 409,2521,3361.|

**Exit and limitation.** Given p, take `R≡3 (4)` positive and **one** row

    X: N=(p+R)/4,  R<p;          Y: N=(pR+1)/4,  no cutoff.

Seek positive integers

    N=A M r s,      r,s>1,         r²≡s²≡−M (R).                      (1)

All factors are units modulo R. If `s≡r`, take the opposite divisors `rs,M`; if `s≡−r`, take `r,s`. In either case their product divides N and their sum is a multiple of R, so VEER §1 pays (orient the smaller first). One such **oriented** pair suffices even without distinctness or size restrictions. This is not a condition on which classes the factors generate. We count over p only to test universal demands on this exit. Requiring a distinct pair on a power-size R is untenable; ruling out all pairs on a positive proportion is untenable too. Neither conclusion determines what happens at any individual large hard prime, including one near a square. See §7 for a separate, very cheap escape with repeats.

## 1. Precise scale theorem

Use natural logarithms. In each row separately, put `r<s` in (1). The maximum eligible R (zero if empty) has the following order T:

|Eligibility|T|
|---|---|
|R prime|`L³/w`|
|`s≡±r (R)`, R arbitrary|`L³`|
|arbitrary R and signs|`L³ w`|

**Quantile order** means: for every `η>0`, some fixed `K=K(η)>1` puts the maximum in `[T/K,KT]` outside a fraction `≤η` of the indicated primes for all sufficiently large P. This is neither an asymptotic ratio nor supply at every prime. The upper assertions require no further hypotheses in (1). In particular only `O(P^{1−10^−6})` primes have a distinct pair with `R≥P^.01` even in the last row.

For the lower assertions one can require `s≡r (R)` in the first two lines, and `s≢±r (R)` in the last. One can also require all of

    r^(2j) ≢ 1 (R)  for 1≤j≤4,      M≡3 (8),       M r s odd squarefree,
    ν_l(N)=1 at each prime l|M r s,
    P^.001 < r ≤ P^.0025,     P^.004 < s ≤ P^.0055,   P^.02 < M ≤ P^.0305,
    G_y=(M+y²)/(4R) squarefree and coprime to R for y=r,s.               (2)

The power conditions say exactly that `r²≡s²≡−M` has multiplicative order greater than four modulo R, ruling out orders 2–4 as well as a direct hit `M≡−1`. The roots are not opposite. Neither can be spent twice: `r²∤N` and `s²∤N` by the exact valuations. This does not exclude hits by proper divisors or other letters. These are simultaneous actual divisibilities, not lower bounds on a count with free factor labels.

**Path interpretation of the first two lines.** Use `m=M, d=4N/M, y₁=s,y₂=r, e=1` in VEER §§2,4. The debts are odd, `s²<M`, `d(M−s²)>2v` for `v=R,1` respectively, and `sr|N/M` funds the cut. In X, HINGE §2 applies with `h=1,v=R` and these `G_y`. In Y, `(G_y,y)=1` by `(M,y)=1`, and no prime of y divides `d/4` twice, so PUSH §1 gives both costs y; its size check is as in VEER §4 since `M<p^.06`. Thus these are actual unrestricted level minima. The last transfer uses `rs<M`, credit `N/M` covering r. Both strict **debt** drops `s→r→1` have ratio at least `P^.001` by (2). They are **selected together with** the payment; nothing is proved about continuing a supplied path. The last line of the table is a count of candidates, not a payment assertion.

## 2. Upper bound: all the way through unbounded Y

Use dyadic scales, each actual variable between its scale and twice that scale, and write `Q` for the scale of R. Put `F={M,r,s}`. The following eliminations concern **positive integers**, with `s>r`.

* In either row any two members of F determine R up to divisors of a nonzero integer: `s²−r²`, `M+r²` or `M+s²`. Given R and one member the other two lie in `τ(R)^{O(1)}` classes by the root congruences.
* In Y, `4AMrs≡1 (R)` gives `R|16A² M⁴−1`, hence also `R|16A² r⁸−1, 16A² s⁸−1`. Thus **any** two of `A,M,r,s` determine R up to divisors. Given R and any one member, each other member lies in `τ(R)^{O(1)}` classes: for fixed A solve the fourth-power test for M, then take square roots. The unit group at an odd prime power is cyclic.
* All variables are polynomial in P. Indeed in Y if `M≥R/2` then `rs≪P`, so `R≤s²−r²≪P²`. Otherwise `r,s≥√(R/2)`, `AM≪P`, so `R≪P⁴` by the displayed divisor. In X this is immediate.

First take `Q≥P^.01/2`; `P^{o(1)}` losses, including the number of boxes, are harmless. In X fix the two smallest members of F. Their largest companion has size `≫√Q` by `s²−r²≥R`. Recover R up to divisors and the companion in the indicated classes. Counting A freely gives `≪P^{1+o(1)}/√Q` tuples per box since `AMrs≍P`.

In Y let `B≥C` be the largest two of the four **scales**. Fix the two remaining variables, recover R up to divisors and count the two largest in classes. As `AMrs≍P Q` this costs

    ≪ P^{1+o(1)} Q / (min(B,Q) min(C,Q)).                              (3)

Here `C≫√Q`: every two of F include a variable `≫√Q` by their nonzero dividend. So (3) suffices unless `BC≤Q^1.001`, where `B≪Q^.501`. In this corner `M≪Q^.501` forces `r,s≫√Q`. Write

    r²=tR−M,    s²=uR−M,    1≤t<u≪Q^.002,          AM≪P.                (4)

If `A≥Q^.01` fix `M,t,u`. There are `P^{o(1)}` pairs `r,s` from `u r²−t s²=(t−u)M`: factor `(ur)²−tu s²=−u(u−t)M` directly for square `tu`, otherwise in the maximal order of the real quadratic field. The principal ideal of `ur+s√(tu)` divides the ideal of the nonzero right side, with at most divisor-many choices (`≤τ(u(u−t)M)²`). Positive generators in `[1,P^{O(1)}]` per ideal number `O(log P)`, since a real quadratic unit above one is at least the golden ratio by its integral trace and norm. Now R is fixed and A is fixed modulo R, with `A<R`. This costs `≪P^{1+o(1)} Q^{−.006}`.

Suppose `A<Q^.01`. Then `0<4AM√(tu)−p≪ A M² Q^−.998` by `p=(4AMrs−1)/R` and (4), subtracting squares in `√(tu)−rs/R`. The difference of the corresponding squares is a **positive integer**, so

    1 ≪ (AM)² M Q^−.996,        M ≫ Q^(.976/3).

For fixed `t,u` use Dirichlet approximation to `α=√(u/t)` with `1≤k≤Q^.25`, `|kα−h|≪Q^−.25`. Here `h≠k` since `α−1≥1/(2u)`. As `|s−αr|=M(u−t)/(t(s+αr))≪Q^.003`, the integer `j=ks−hr` satisfies `|j|≪Q^.253`. Moreover

    s−r | (u−t)(4A j⁴+(k−h)⁴).                                      (5)

Indeed `R|4Ar³s+1` by eliminating M, and `(s−r)(s+r)=(u−t)R`; reduce first modulo `s−r` after multiplying by `u−t`, then use `j≡(k−h)r`. The dividend in (5) never vanishes. Given `A,t,u,j`, choose `s−r` up to divisors; now r and s are fixed, then R and M. Use `A≪P/M≪P Q^(−.976/3)` from (4) and the lower bound on M, not just `A<Q^.01`. The count is `≪P^{1+o(1)} Q^{.004+.253−.976/3}`. This proves the claimed power exception including mixed signs; the corner would be absent if `s≡±r` since then `s≥R/2`.

## 3. Upper bound at smaller Q

Take `Q<P^.01` down to the proposed cutoffs. The largest of `A,M,r,s`, called W, has scale `≫P^.25`. Once the other variables are fixed and a residue class mod R for W is specified, p runs along a progression with step `4R` times the other product in X, and `4` times the other product in Y. For `W=A` in X use no residue restriction and step `4Mrs`. All steps are `≪P^.78`, and a nonunit progression gives no such p. Thus in counting W one gets the ordinary bound for a class (scale divided by R, or full scale in the free case), multiplied by

    O(g(step)/L),                     g(n)=n/φ(n),

by BT. Always `g(step)≪w` by Mertens.

Call a box regular if all four scales are at least `Q²`. For fixed R there are exactly `φ(R) h_R` patterns of residues of F, with `h_R=2` for either orientation permitted and `h_R=2^{ω(R)}` for unrestricted signs. In Y these patterns also fix A. The totient loss averages out: on a unit class `a (R)` and dyad of scale `V≥Q²`,

    ∑_{n≍V, n≡a (R)} g(n) ≪ V/R,

by `g(n)=∑_{d|n} μ²(d)/φ(d)`, the convergent sum with an extra `1/d`, and `∑_{d≤2V} μ²(d)/φ(d)≪log(2V)` by Mertens. Without a class the bound is `O(V)`. Use submultiplicativity of g. In X the possible extra `g(R)` cancels against `φ(R)` in the pattern count. Thus each regular box costs, per R,

    ≪ P h_R / (L Q²),                                                 (6)

using `AMrs≍P` in X (three constrained variables) and `≍P Q` in Y (four). There are `O(L³)` boxes at Q, as the fourth scale is determined to constant factors.

For irregular boxes keep the `O(w)` loss, and let large mean scale `≥Q`. If at least two variables are large, the cost **summed over R** per box is

    ≪ (w P/L) Q^(-1+o(1)).                                           (7)

In Y fix the two smallest, recover R up to `Q^{o(1)}` choices if both are small. If one of the two smallest is large instead, sum freely over R and fix just the smallest, constraining all three remaining large variables by classes. In X if two of F are large fix the remaining member, sum freely over R and constrain those two by classes. Otherwise A is large, fix the two small members of F and recover R up to `Q^{o(1)}` choices. Use BT on W in every case (free if A in X). Only dividends of polynomial size in **Q** were used for the divisor losses. There are `O(L² log(2Q))` irregular boxes since one scale is below `Q²`.

With only one large variable, the same bound holds with exponent `−1/2+o(1)`, and `O(log³(2Q))` boxes suffice. In Y fix the two smallest and use the second-largest scale `≫√Q` as in (3). In X with W=A fix the two smallest of F and use the largest `≫√Q`; with W in F fix the other two of F, A free.

Divide by `P/L` and sum dyadically from `H≥T` through `P^.01`. The irregular contribution is `o(1)` even at `H=L³/w`. By (6), Chebyshev’s upper bound for prime R and `∑_{R≤x} 2^{ω(R)}≤∑_{R≤x}τ(R)≪x log(2x)`, the regular contribution is

    ≪ L³ f(H)/H,       f(H)=1/log H,  1,  log H

respectively. This and §2 give all upper assertions.

## 4. Lower test: labels, prime slots and three final tags

We show that lowering the cutoffs by any factor tending to infinity cannot give a positive proportion of failures of the indicated search **above** the lowered cutoff. This includes the prime and `s≡±r (R)` tests which pay. It does not imply that these tests suffice at every prime.

Fix `K>1`, `Q=T/K`. Use labels `(R,σ)` with `Q<R≤2Q`, `R≡3 (4)`, `φ(R)≥cR` for a sufficiently small absolute `c>0`, and `σ²≡1 (R)`. For the three lines respectively use

* prime R, `σ=1`;
* all such R, `σ=1`;
* all such R, every `σ≠±1`.

We impose `s≡σ r`. The label counts J satisfy

    J ≍ Q/log Q,   Q,   Q log Q,                                      (8)

respectively. For the last lower bound sum `2^{ω(R)}=∑_{d|R} μ²(d)` over the progression, already retaining just odd squarefree `d≤√Q`; their reciprocal sum is `≫log Q` by the elementary squarefree count. Subtracting two signs loses `O(Q)`. In each of the last two lines the restriction on φ is harmless: `∑_{R≤2Q} 2^{ω(R)} g(R)≪Q log Q`, by divisor expansion with squarefree coefficients `1+2/(l−1)` at primes l and Mertens; `∑g(R)≪Q` as before. Use PNT for the first line.

For now take p as independent uniform unit digits at each odd prime (up to the squares needed), with `p≡1 (8)`. Call an odd prime l active at R when `l∥N`. This has probability `1/l` if `l∤R`, zero otherwise. For two shifts R,S in the **same row**, simultaneous activity requires `l|R−S` by the two linear forms. Work with fixed large B and fixed `0<δ<10^−5` and put

    Y₀=exp(w²),       Z=P^(1/w²),       I=(Y₀,Z],
    I₀=(B,Y₀],       I₂=(Z,P^δ].

Use primes l in these intervals, omitting divisors of R. Assign each active prime one of four colors `0,r,s,M`; zero means unused. Inactive primes cannot be used. Write `r₀,s₀,M₀` for the products of the primes assigned to the respective three nonzero colors (empty product 1). Keep the following caps:

1. At most `4.05w` **active** primes in I, including unused ones.
2. At most `√w` **used** primes in `I₀∪I₂`, with their product at most `P^.0002`.

The used primes in I contribute at most `Z^(4.05w)=P^(4.05/w)`. Thus `r₀s₀M₀≤P^(.0002+4.05/w)≤P^.0005` for large P. Assign three more distinct active prime tags

    a∈(P^.001,P^.002],    b∈(P^.004,P^.005],    q∈(P^.02,P^.03],
    r=a r₀,                  s=b s₀,                  M=q M₀.

Keep `s≡σ r`, `M≡−r² (R)` and (2). All primality and residue requirements on these tags other than activity are now independent of the p digits.

**Tag mass.** Uniformly in the preliminary coloring, the sum C of `1/(abq)` over these arithmetically permitted tags (before activity) satisfies

    c₀/φ(R)² ≤ C ≪ 1/φ(R)²                                            (9)

for some absolute `c₀>0` and all sufficiently large B, then P sufficiently large depending on the fixed parameters. Indeed choose b first avoiding `s^(2j)≡1 (R)` for `1≤j≤4`. This removes `≤∑_{j=1}^4(2j)^{ω(R)}=Q^{o(1)}` classes, since R is odd. Then a lies in one unit class and `r^(2j)≡s^(2j)`. In these fixed power intervals the reciprocal-prime masses are `≍1` and `≍1/φ(R)` by Siegel–Walfisz and partial summation.

For q the unit class `q M₀≡−r² (R)` is fixed. Impose `q M₀≡3 (8)`, so both `G_y` are odd. At each `l|R` avoid `l|G_r G_s`; at most two of l lifts to the next power are excluded. The resulting product of fractions is bounded below absolutely since `φ(R)/R≥c` and R is odd. At odd `l≤B` not dividing R, avoid `l²|G_y` for each y. At most two of the `l(l−1)` unit classes are excluded. Again the retained product is bounded below absolutely. Combined moduli are `O_B(R²)`, so Siegel–Walfisz gives reciprocal mass `≫1/φ(R)` with an absolute constant before larger squares are screened.

For `B<l≤P^.004`, `l∤R`, a forbidden square requires at most one unit class modulo `l²` per y (or is impossible by `(M₀,y)=1` and the tag sizes). With the class modulo R, BT and partial summation bound the total loss by `≪1/(B φ(R))`. For a dyad `q≍V` the remaining primes l are at most `O(√V P^.00025)` by the size of `q M₀+y²`; counting integers in the classes modulo `l²` alone costs `O(V/P^.004+√V P^.00025)` per dyad, negligible after reciprocal weighting. This proves the lower estimate. The upper estimate just uses the one class for each of a and q. ∎

Give each permitted completed coloring weight `c₀/(φ(R)² C)≤1`, with C from **its own** preliminary coloring and label. This normalization prevents small-prime congruences of the tags from distorting the second moment. Let `T_Rσ` be the total weight of completed colorings, all designated primes actually active, and put `T_* = ∑_{R,σ} T_Rσ`. We are testing `T_*>0`.

## 5. Moments in the digit model

### 5.1. Mean and different shifts

Let `F_R=∏_{B<l≤P^δ, l∤R}(1+3/l)` over primes, F the same product without the exclusion. Then `F≍_{B,δ}L³`, `F_R≍ F` with absolute comparison by `φ(R)/R≥c`. By (9) the mean per label is

    1−15000δ−o(1) ≤ μ_R / ((c₀/φ(R)²) F_R) ≤ 1.                       (10)

Indeed `F_R` is the expected number of preliminary colorings without the caps. Weighting by this number makes activity independent with probabilities `4/(l+3)`, and use has probability `3/(l+3)`. In I the mean activity count is `4w+O(log w)` with variance `O(w)`. The mean use count outside I is `O_{B,δ}(log w)`. The expected log product of those used primes is `≤3δ L+O(1)` by Mertens. Markov at `.0002 L` costs at most `15000δ+o(1)`; the two count restrictions cost `o(1)` by Chebyshev and Markov. Dropping all caps gives the upper bound. The condition `δ<10^−5` is only a ceiling: we take δ arbitrarily small for the requested miss fraction, then fix it before P grows. Hence, for sufficiently small δ,

    μ=𝔼 T_* ≍ J F / Q² ≍_{B,δ} K.                                     (11)

Here and below K is fixed before P grows; the comparisons in (11) are uniform in that choice in the limit since `log Q∼3w`.

For `R≠S`, a completed coloring at each cannot share a tag since the tags exceed `2Q`. Summing the disjoint tag choices costs at most the product in (9) with its normalizations, conditional on the preliminary primes. Drop both preliminary caps. At a shared trial prime l, the expectation of the product of coloring counts `(1+3·1_active)` is at most the product of expectations unless `l|R−S`; even then the ratio is at most `1+9/l`. Thus

    𝔼(T_Rσ T_Sτ) ≤ c₀² F_R F_S / (φ(R)² φ(S)²) · ∏_{l|R−S, l>B}(1+9/l).   (12)

Averaged over distinct R,S with their label multiplicities, the excess of this last product over one is `O(1/B)+o(1)` with absolute constant. To check, expand it over squarefree `d|R−S`, `d>1` supported above B, with weight `9^{ω(d)}/d`. Terms `d>Q^.25` are uniformly `Q^(-.25+o(1))` by the divisor bound. For fixed R and smaller d, the fraction of labels over `S≡R (d)` is `≪1/φ(d)` in the prime case by BT, `≪1/d` in the second, and `≪τ(d)/d` in the third. For the last use `2^{ω(S)}≤τ(S)` and sum over divisors `e≤√(2Q)`: at most `O(Q(e,d)/(ed)+1)` multiples per e, with `∑_{e≤√(2Q)}(e,d)/e≪τ(d) log Q`. Now `∏_{l>B}(1+18/l²)−1≪1/B`. By (10)–(11) the comparison between weighting by `F_R/φ(R)²` and uniform weighting **on this excess** costs only an absolute constant. The sum of (12) is therefore at most

    (1+O(δ+1/B)+o(1)) μ².                                             (13)

### 5.2. Same shift: collisions of colorings

At each prime used in either coloring, record the pair of its color vectors, using

    v₀=(0,0),    v_r=(1,2),    v_s=(−1,0),    v_M=(0,−1).

These are the exponent columns of `r/s≡σ, r²/M≡−1 (R)`. For ordered pairs of completed colorings at the same R, take the dimension h over the rationals of the span of the paired columns **outside I₀**, including the three final tags on each side. Each projection has dimension two by the tags. The following counts are over all R and all signs used in the test.

**Ranks 3 and 4.** For a fixed span, there are at most `D₃=8, D₄=16` allowed color pairs per prime. In a hyperplane, fix one side and solve the nontrivial linear constraint on the other (interchange sides if necessary); no three of the four vectors are collinear. Only constantly many spans arise. Fix the color pattern and choose h independent columns outside `I₀`. Conditional on all other prime labels, the h primes in these columns must occupy at most `Q^{o(1)}` tuples of unit classes modulo R. Indeed take an invertible h-row minor; the adjugate raises each unknown to the same fixed nonzero bounded determinant power up to inversion. Use cyclicity at odd prime powers. This gives a saving `Q^{-h+o(1)}` in the reciprocal sums over these h primes:

* For a selected prime in `I₂` or a tag interval, its weight is `1/l`; BT and partial summation give `≪(1+log w)/φ(R)` in any unit class. There are `O(√w+1)` selected primes outside `I∪I₀`. One can order them within each interval, dividing by the factorial of the number in it, since the colors are summed as well. The unrestricted sums outside I, also in `I₀`, cost `w^{O(1)}` by `∏(1+15/l)` over these intervals. For this upper bound drop all tag and size restrictions except the color pattern, interval membership and the four congruences; pivot positions depend only on the pattern, not the primes.
* In I enumerate **all n active primes** as ordered lists, dividing by `n!`, allowing the unused pair as well. Their weight is `∏_{l∈I}(1−1/l)` times the product of `1/(l−1)` over the selected n (all `l∈I` exceed R). Here `λ=∑_{l∈I}1/(l−1)=w+O(log w)`, and in any unit class the sum is `≪w/φ(R)` by BT. In the sums one may drop distinctness after applying the class conditions, retaining the original product weights. Thus the same pivot saving holds on top of the bound

      exp(−λ+o(1)) ∑_{n≤4.05w} (D_h λ)^n/n! ≤ L^{κ_h+o(1)},
      κ_h=−1+4.05 log(e D_h/4.05).

The bound uses the increasing terms up to the cap and Stirling. In particular `κ₃<5.82`, `κ₄<8.63`. Combining the two counts, there are `Q^{1+o(1)}` shift and sign-pair choices, so the total is `≤L^{κ_h+3−3h+o(1)}=o(1)` for each h. A raw untruncated second moment would lose this saving.

**Rank 2.** The span is the graph of an invertible linear map between the two color planes, so supports of used primes outside `I₀` agree. In particular the mandatory tags agree by their disjoint intervals and prescribed colors; the map must be the identity. If the small colors also agree, the label is determined by the coloring (`σ≡s/r`), and the sum of squared weights is at most μ.

Otherwise, write `r_c,s_c,M_c` and their primed versions for products on `I₀` alone. The congruences force

    (r_c/s_c)² ≡ (r_c′/s_c′)²,       r_c²/M_c ≡ (r_c′)²/M_c′     (R).

At least one is not an equality of rationals by unique factorization and distinctness of the color vectors. Clear denominators in that one; R divides a nonzero integer H with `log(2|H|)≪w^(5/2)` by the cap. For each small color pair this leaves at most `Q^.8 L^{o(1)}` choices for R, since

    ∑_{d∣H, d>0} d^(-.8) ≤ ∏_{l|H}(1−l^(-.8))^(-1) ≤ exp(O(1+(log(2|H|))^.2))

by splitting the prime sum at `log(2|H|)` and then multiplying the displayed bound by `(2Q)^.8` to bound the number of divisors in `(Q,2Q]`. The small patterns cost `w^{O(1)}` by the same `∏(1+15/l)` bound. For each surviving R, the identical preliminary colors outside `I₀` cost at most `O(L³)`. Use just the first coloring's tag conditions for another `O(1/φ(R)²)` by (9); even counting all pairs of signs loses only `Q^{o(1)}`. The result `≪Q^{.8−2+o(1)} L³=o(1)` completes the same-shift bound.

Consequently

    𝔼 T_*² ≤ (1+O(δ+1/B)+o(1)) μ² + μ + o(1).                         (14)

## 6. Transfer to prime p

Here the digit experiment is not an independence assumption about actual factors. For both moments enumerate full active sets **only in I**, with their caps and colors; elsewhere enumerate just the used primes (including the tags). At the same R use the same active set in I; for distinct R,S the two sets in I must be disjoint since `l>2Q` there. Require all indicated exact activations, and in I the absence of all remaining activations at the one or two shifts. For distinct R,S an event at one prime already specified active rules out the other shift at that prime; do not test it again.

Use the two Bonferroni truncations around `100w` for the absence test. In the digit model their gap costs `o(1)` in each moment: conditional on the positive tests, the unrestricted remaining elementary sum of order `j=100w+O(1)` is bounded by `(2λ)^j/j!` (same-prime joint activations at distinct shifts vanish in I). Before the absence condition, the total positive mass is at most `L^{22+o(1)}`: `≤L^{6+o(1)}` label pairs, and per prime at most 16 nonempty paired statuses of weight at most `1/l` (including the unused pair when active in I at equal shifts; at distinct shifts in I there are at most eight statuses). This suffices since `100 log(2e/100)<−200`.

Each expanded test is a product of `O(w)` activation indicators with weights bounded by one. Expand `1_{l∥N}=1_{l|N}−1_{l²|N}`. Each surviving intersection is one unit class on including the fixed `1 mod 8` restriction. Its modulus is at most

    8 ( P^{2·(.0375)} Z^{109w} )² < P^.2

for sufficiently large P: each completed product `Mrs≤P^.0375` charges the used primes, and **unused** active primes in I cost at most `Z^{8.1w}` besides `Z^{100w+O(1)}` for the truncation, inside the square. For a given modulus the multiplicity including expansions is `L^{O(1)}`: label pairs cost `L^{6+o(1)}`, every trial prime occurs in the modulus, and each has a bounded list of statuses (including presence or absence-test term, colors and the exponent choices). Use sets rather than ordered lists for this transfer. Thus BV with arbitrarily large fixed logarithmic saving transfers both truncations with `o(1)` error in expectation normalized by `(Li(2P)−Li(P))/4`. Its main terms are exactly the digit probabilities by CRT; normalization by the actual prime count is harmless by fixed-class PNT. The two truncations therefore transfer (11), (14) with additive `o(1)`.

By Cauchy or Chebyshev the prime miss fraction is `O(δ+1/B)+O_{B,δ}(1/K)+o(1)`. Take B large and δ small first, then K large. This proves §1. Restricting to any one of the six hard classes just costs a constant by fixed-class PNT. All lower estimates average over p, not just over choices of tags for a prescribed p.

## 7. Why repetitions change the question

In **both** rows, for any `W(p)→∞`, almost every prime `p≡1 (8)` admits (1) with `r=s=2`, `M≢−1 (R)` and `R≫p/W(p)`. Here R need not be prime.

* X: take a prime `d=16A−1 | p+4`, set `M=(p+4)/d`, `R=M+4`. Then `R≡7 (8)`, `N=4AM` and `R<p` for large p.
* Y: take `v∈{7,15}` with `16|p+v`, and a prime `u|(p+v)/16` with `u≡−4p (v)`. Set `A=(p+v)/(16u)`, `R=(64A+1)/v`, `M=Ru−4`. The class of u makes R integral, `R≡7 (8)` and `4N=pR+1=16AM`.

In X one may take `d≤W(p)` outside a density-zero set; the same holds for u in Y. For Y first fix the class of p modulo `16v`; the u progression is reduced for large p. For either row use trial primes larger than the fixed moduli. For finitely many trials the limiting probability that none divides the specified form is `∏(1−1/(l−1))` by CRT and PNT in fixed progressions. This tends to zero by divergence of reciprocal primes in a reduced progression. One may replace W by `min(W,√p)` to ensure R grows. In both rows `M≡−4`, which is not `−1` for these large R.

**Prime R, repeats.** Fix any `D>0` and any integer `t>1`. In each row almost every such p admits (1) with `r=s=t`, `M≢−1 (R)` and prime `L^D<R≤2L^D`. Fix a unit class `p≡a mod lcm(8,4t²)` inside the progression, and take primes R in the indicated dyad `Q=L^D`, with `R≡−a` in X and `R≡−1/a` in Y modulo `4t²`. There are `≍_{t,D}Q/w` such R by fixed-class PNT, and `t²|N`.

In the same digit model (now restricted to that fixed class), count `M=l₁l₂q` with three active primes in the respective intervals

    (exp(L^.1),exp(L^.2)],    (exp(L^.3),exp(L^.4)],    (P^.02,P^.03],

requiring `M≡−t² (R)`. All exceed `2Q` and avoid the fixed modulus for large P. The mean per R is `≍w²/Q` by Mertens and Siegel–Walfisz in q; the total mean is `≍w`. Distinct shifts give at most the product of means, since a shared trial prime is impossible. At the same R the diagonal costs its mean. For two distinct triples there are two independent residue tests at reciprocal cost `O(w⁴/Q²)` in total per R: if the q's differ, use their two classes; otherwise `l₁l₂≡l₁′l₂′`, and one prime not shared among these products lies in a fixed class given the others, then q is fixed modulo R. In each of the finitely many overlap patterns use BT and partial summation for the restricted small-interval prime (`≪w/Q`); shared primes are weighted only once. Thus the variance is `O_{t,D}(w)`. Transfer both moments by BV exactly as in §6, now without the caps or truncations: at most six trial primes, squared product modulus `≤P^{.12+o(1)}` times the fixed modulus and multiplicities `L^{O_D(1)}`. Chebyshev proves the assertion. This does not give a near-linear **prime** R.

Even if one insists on **prime R** but permits small shifts, a fixed prime `R≡3 (4)`, `R≥11`, already gives distinct pairs with `M≢−1` at almost all these p. Take three distinct prime factors of N in the classes `2,2,−4` modulo R, using disjoint trial lists of divergent reciprocal mass as above. Conversely neither this argument nor the sharper §1 test controls the thin set of simultaneous small-shift failures. The size obstruction at growing R is for **distinct integral** roots; a repeated root or nonintegral representative cannot be inserted into its divisor elimination without a new argument.
