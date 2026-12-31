# RADIAL — how large can the shift of a funded pair be?

## §0

Result: For **distinct integral** roots, the largest R has order in prime probability `L³/w` for prime R, `L³` for arbitrary R with a common orientation, and `L³w` including mixed signs; `L=log P, w=log L`. Repetitions defeat all three upper cutoffs.

Label: PROVED rel. PNT in fixed progressions, Siegel–Walfisz, Brun–Titchmarsh (BT), Bombieri–Vinogradov (BV), Mertens, divisor bounds, quadratic ideal factorization and reciprocity. Payment and interpretation at unrestricted minima use [VEER](../z134/VEER.md) §§1–4 with [HINGE](../z132/HINGE.md) §2 and [PUSH](../z132/PUSH.md) §1. Ineffective. No priority claim.

Scope: Each X or Y **integer** budget `Mrs | N`, at primes `p≡1 (8)` in `(P,2P]`, hence also within each hard class. Upper bounds simultaneously over all shifts, not just a menu. A mixed pair need not pay. No p-letter in X, no signed fractions, no obstruction to general ES and **no prescribed-prime supply**.

Review: none.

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

**Order** means: for every `η>0`, some fixed `K>1` puts the maximum in `[T/K,KT]` outside a fraction `≤η` of the indicated primes for all sufficiently large P. Not an asymptotic ratio. The upper assertions require no further hypotheses in (1). In particular only `O(P^{1−10^−6})` primes have a distinct pair with `R≥P^.01` even in the last row.

For the lower assertions one can require `s≡r (R)` in the first two lines, and `s≢±r (R)` in the last. One can also require all of

    r^(2j) ≢ 1 (R)  for 1≤j≤4,      M≡3 (8),       M r s odd squarefree,
    ν_l(N)=1 at each prime l|M r s,
    P^.001 < r ≤ P^.0025,     P^.004 < s ≤ P^.0055,   P^.02 < M ≤ P^.0305,
    G_y=(M+y²)/(4R) squarefree and coprime to R for y=r,s.               (2)

In particular M does not pay by itself, the two roots do not pay by being opposite, and neither can be spent twice. These are simultaneous actual divisibilities, not lower bounds on a count with free factor labels.

**Path interpretation of the first two lines.** Use `m=M, d=4N/M, y₁=s,y₂=r, e=1` in VEER §§2,4. The debts are odd, `s²<M`, `d(M−s²)>2v` for `v=R,1` respectively, and `sr|N/M` funds the cut. In X, HINGE §2 applies with `h=1,v=R` and these `G_y`. In Y, `(G_y,y)=1` by `(M,y)=1`, and no prime of y divides `d/4` twice, so PUSH §1 gives both costs y; its size check is as in VEER §4 since `M<p^.06`. Thus these are actual unrestricted level minima. The last transfer uses `rs<M`, credit `N/M` covering r. Both strict drops `s→r→1` are by powers of p. They are **selected together with** the payment; nothing is proved about continuing a supplied path. The last line of the table is a count of candidates, not a payment assertion.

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

Indeed `R|4Ar³s+1` by eliminating M, and `(s−r)(s+r)=(u−t)R`; reduce first modulo `s−r` after multiplying by `u−t`, then use `j≡(k−h)r`. The dividend in (5) never vanishes. Given `A,t,u,j`, choose `s−r` up to divisors; now r and s are fixed, then R and M. The count is `≪P^{1+o(1)} Q^{.004+.253−.976/3}`. This proves the claimed power exception including mixed signs; the corner would be absent if `s≡±r` since then `s≥R/2`.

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

Divide by `P/L` and sum dyadically from `H≥T` through `P^.01`. The irregular contribution is `o(1)` even at `H=L³/w`. By (6), PNT and `∑_{R≤x} 2^{ω(R)}≤∑_{R≤x}τ(R)≪x log(2x)`, the regular contribution is

    ≪ L³ f(H)/H,       f(H)=1/log H,  1,  log H

respectively. This and §2 give all upper assertions.
