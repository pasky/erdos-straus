# QUOTIENT — an isolated minimum with one extra 2

## §0

Result: At X a 4-divisible leg with funded mate and no overrun at p admits an exact quotient-for-overrun exchange, strictly dropping every positive overrun at quotient one. Under in-range (`R<p`) resets on the three faces of [VEER §6](../z134/VEER.md), at soluble primes the first J Jacobi-forced labels can each carry a cheapest **positive** overrun isolated below multiplier `16A`, then a closed three-row component below `128A²`, both thresholds attained (`A→∞`). Even changing all slots, no Type II solution keeps any prime from either of two rough factors of the cheapest row; neither type keeps more than `p^.51` of either factor on the first such row.

Label: PROVED elementary for the drop. Nonemptiness at large p relative to z127 LEAST as specified in §1. The obstruction is PROVED relative to the prime ET parametrization, [z134 CLASP](../z134/CLASP.md) §§1–2.4, Bombieri–Vinogradov (BV), fixed-progression PNT, Brun–Titchmarsh, Mertens, the fundamental lemma of sieve theory, quadratic reciprocity, quadratic ideal factorization and the divisor bound. This obstruction uses no Dickson or Schinzel hypothesis (in contrast to CLASP §4's different trap). The imported CLASP §§1–2.4 have [Opus ACCEPT-WITH-FIXES](../../data/z134/xreview/REVIEW_CLASP_OPUS.md) `04a634424` on `5ec693cb8`; subsequent fixes not separately re-audited. Internal, no effectivity or priority claim.

Scope: The drop suffices for payment under the divisibility test in §1. The method counterexample uses constructed primes `P<p≤2P` for sufficiently large P **after** Q and the pins are fixed. No finite instance of the trap certified. The minimum over **all** costs is zero there. No trap claimed on unrestricted labels, all minimizers or arbitrary restarts. ES open.

Review: Independent hostile cross-lab [Opus ACCEPT-WITH-FIXES](../../data/z135/xreview/REVIEW_QUOTIENT_OPUS.md) `9c8169d14` on `3c07f33df`. Hand checks of §1, §2 bookkeeping, §3 sieve structure and switch, §4 exclusions and §5 overlap deductions. Independent replay of 5,204 (Q) instances (`p<1400, v<p, D<400`), including 465 strict quotient-one drops and the `1009` example; eight faces (not Y_t) at a moderate-size test prime had an **extra** S_t word outside the asymptotic setting (report §2). No numerical verification of the full asymptotic table, check of §2 BV constants, detailed §3 weighted BV errors or switch uniformity, independent audit of CLASP, LEAST, VEER beyond quoted definitions or priority comparisons. Fixes below not separately reviewed.

Triage: METHOD-CX (merge with [z126 SYZYGY](../z126/SYZYGY.md) and CLASP).

STATUS delta: none.

|Screen|Check|
|---|---|
|F1 odd squares|At an odd unit square, every prime of a shift budget has positive Jacobi sign at the label, keeping the input as one letter. A linked relation is impossible; so is the forced negative sign used here. No claim for scaling or mixed composite solutions.|
|F2 numerator eight|The simultaneous levels use `p+32A²=qt` and division by four. The raw word already overdraws the 2 in a budget of exact 2-valuation one. No prediction of extra divisibility, 8/131 or 8/241.|
|F3 composites|Prime p is used both in the three-face test and in the ET exclusions. No assertion for 4545.|
|F4 restricted|The target allows both ordinary types; no particular line at 409, 2521 or 3361 is inferred. The separate ★ in the example is planted.|

**Notation by scope.** The exchange and the construction use separate local variables. In the construction lowercase `r,c` always denote the two rough factors of (2).

|Where|Local notation|
|---|---|
|§1 exchange (Q)|`a,b` reduced legs, `d` common denominator factor in the converse, `j` quotient, `D` in the leg `4αD`, `S=X_v/q`.|
|§1 theorem through §4|`C` numerical multiplier, `K` ceiling; `Q` label scale, `P` input scale, `q,v,t` labels, `u` next label. `L` in the lcm conclusion and §5 is the ordinary denominator lcm.|
|§2 ★ only|`u,D,C` parameters in `p=4uDC−u−D`, unrelated to costs or labels.|
|§3 sieve|`d=4J` dimension; `u L` a tail with largest prime L, `D` the tail's slope in the progression parameter.|
|§4 (5)|`D=Z/p`, `d=hD a/b` a divisor of `(hD)²`, `h=C`; in the exponent tests `u` is a constant exponent.|
|§5|`a,b,C,d,e,f` ET coordinates, `D=d C` for the last coincidence, `N=p+V` a shift, `M,N₁,D₁` dyadic scales of `a,b,d`.|

## 1. Exit and obstruction

Fix a prime `p≡1 (8)`. At a label `0<R<p`, `R≡3 (4)`, take one of the three slots and budgets below, as in [z134 VEER §6](../z134/VEER.md). The residual after the slot is `R/Z` in lowest terms. For the exchange only, one may also allow **all** `R≡3 (4)`, `R>0`, imposing `p∤R` in X and S. The residual and positivity statements remain valid; no ordering of slots is required.

|face|slot|Z|
|---|---|---|
|X|`X_R=(p+R)/4`|`p X_R`|
|Y|`p Y_R=p(pR+1)/4`|`Y_R`|
|S|`p S_R=p(R+1)/4`|`p S_R`|

Use a positive ratio `w=a/b` reduced, up to inversion. It must equal `−1 mod R` and satisfy `rad(ab)|Z`. The latter permits borrowing copies of any primes already present. Charge the **numerical** multiplier

    C(w)=ab/gcd(ab,Z),       overrun log C(w).

This is not the maximum digit, the sum of digit excesses, or a least square root. With `j=(a+b)/R` the other two arguments are `Z j/b, Z j/a`. Since `(j,ab)=1`, the product of their reduced denominators is exactly C. Thus `C=1` pays. Conversely if `R/Z=1/(d a)+1/(d b)` with `(a,b)=1`, then `R d ab=Z(a+b)`, so `ab|Z` and `R|a+b`. On a hypothetical ES failure a strict decrease from a global minimum, allowing **any** new label and budget, suffices for contradiction. Even X alone supplies some finite-cost word whenever an in-range prime `R≡3 (4)` has `(p/R)=−1`: a negative prime of `X_R` raised to `(R−1)/2`. At every large hard p nonemptiness also follows from [z127 LEAST §§1–3](../z127/LEAST.md) (effective Burgess, Linnik, Mertens, BT, reciprocity and the fallback there): the generated subgroup of odd index contains −1. Generation does not bound the exponents by the available valuations.

**A strict drop test at this p.** Suppose a linked word in X at v has a 4-divisible leg, the other leg divides `pX_v`, and neither overdraws p. Write the coprime legs as `4αD, βq`, so

    v j=4αD+βq,      αβ|p,     p∤Dq,      X_v=q S.               (Q)

Thus `rad(4D)|S`, `(j,4αβDq)=1`. Define

    t=(4jS−β)/α,     q t=(p/α)j+4D,       X=(p j+βq)/4=q j S−αD.

These are positive integers by (Q), since α divides `4jS−β` when it divides `q(4jS−β)`; `t≡3 mod 4`. In the **same range** search require `t<p` as well. In the enlarged range no further condition is needed: when `α=1` the product `q t` is prime to p. Take the new anchor `p j S/β` (already an integral slot of the old row, since `Z j/(βq)=p j S/β`), i.e. S at t if `α=β=1`, X at t if `β=p`, Y at t if `α=p`. Use there the ratio `αβ D/(p j² S)` reduced. The exact prices are

    C_old=4D/gcd(4D,S),     C_new=j·D/gcd(D,S²).

Indeed `X t=(p/α) j² S+β D`, so the numerator plus denominator of the ratio before reduction equals `α X t`. Cancelling α and any other common factors leaves a sum divisible by t: after cancelling α the denominator is `(p/α) j² S`, prime to t by the residual and `t=(4jS−β)/α`. The resulting row is

    4/p = j/X + β/(p j S) + αβ D/(p j S X).

The ratio of the third term to the first is as claimed. Since `t/((p/α) j S)` is the reduced residual, linkage follows from `rad(4D)|S` (cancel p when `α=p`). In valuations `(D,X)=(D,S)` since `(D,q j)=1`, and `(j,X)=1` by (Q). So the first term has reduced numerator j and the third has reduced numerator `D/gcd(D,S²)`, proving the cost formula.

If `C_old>1` then `D/gcd(D,S²)` is a **proper divisor** of `C_old`: at every prime still overdrawn the exponent has fallen by at least one, since `ν_l(D)>2ν_l(S)≥2`. Thus a quotient `j<C_old·gcd(D,S²)/D` gives a strict decrease. In particular **`j=1, D|S²` pays**. In the range `v<p`, quotient one forces `α=β=1`, `q≡3 (4)` and `t<p` since `q≥3` and `4D<p`. Then `X=X_q`, giving the same new row also at X_q with word `D/X` by `D+X=q S`. This extends [DELTA_TRANSPORT §3.2](../../DELTA_TRANSPORT.md)'s one-extra-2 fold, which pays immediately. For instance at `p=1009`, `v=55`, the word `32/133` has `D=8, q=133, S=2, j=3`. It drops `16→6` at `t=23` despite the nonunit quotient: the new word is `4/9081` in the budget `6054` and the two residual terms are `3/790` and `8/(6054·790)`. This is not a minimality assertion. The other p-letter placements do not provide a free shortcut in the short range: if `β=p` there then `j>q` and `t>p`; if `α=p` then `j>4D` and the gain is too small. I cannot force a decreasing (Q) at a global minimum on a hypothetical failure.

**What if we reach the bottom from (Q)?** A label is **forced** if `(p/R)=−1` (Jacobi), not if its box is active or pays. In a search with `C≤K`, allow a reset holding any integral slot of the current triple or using **any face** at its reduced residual numerator, with free changes of factors, orientation and use of p. Consider only linked words in the range `R<p`. A row is the unordered triple of arguments; a reset can change both of the other arguments or switch the entire face. In the graph at ceiling K, join two rows when they have presentations of cost `C≤K` at the same in-range label. A shared integral slot of in-range label also gives such an edge here for `K<p`. In fact C is intrinsic (product of reduced denominators of the arguments). If two slots are integral, any prime of C is different from p and by linkage divides the anchor, hence also the other integral slot by the reciprocal sum. It therefore belongs to either residual budget. On swapping the anchor, take the reduced ratio `a/b` of the other arguments. In the expressions `Z(a+b)/(R b), Z(a+b)/(R a)` one is integral, forcing `R|a+b`. This ensures the same cost formula and linkage, since every missing prime of the ratio would divide C.

**Theorem (in-range resets only).** Fix `J≥1`. For each `Q≥Q₀(J)` choose pins and a progression as in §2. For every `P≥P₀(Q, pins, progression)` there exist primes `P<p≤2P`, `p≡1 mod 840`, with ★ satisfying the following conclusions simultaneously. The **entire** list of forced labels through `1.1 Q` consists of J primes

    Q<q₁<…<q_J≤1.1 Q.

In particular `q₁` is the least nonresidue. For each q in the list there is a prime `Q^.04<A≤2Q^.04`, and, writing

    B=32A²,   t=(p+B)/q,   r=(p+q)/(8A),   c=(t+1)/(8A),

these are integers, `q<v=q+B<t<p`, `q,t≡7 mod 16`, and all `3J` labels q,v,t are distinct. The entire list up to inversion at these three labels (all nine faces) for `C≤K=128A²` is

|C|X at q|S at t|X at v|
|---|---|---|---|
|2|`4A/r`|`4A/(p c)`|—|
|`16A`|`p/B`|`p/B`|`B/q`|
|`128A²`|—|`p/(256A³ c)`|`p/(256A³ c)`|

All other faces are empty through K. Call this table (1). Both first entries have `C=2`, the absolute minimum **nonzero** overrun even before choosing a label. They give the **same** row

    4/p = 1/(2A r) + 1/(2p A c) + 2/(p r c).                      (2)

Indeed `q c=r+4A` and `t r=p c+4A`. The only integral slots here have labels q,t. The second is also forced since `qt≡32A² mod p`. By contrast, v is unforced. No reset changes (2) below `16A`. At `16A` we reach exactly two more rows, written as triples of arguments:

    (2A r,   2A r t,   p r t/(16A)),
    (2p A c, 2A q c,   p q c/(16A)).

The extra integral slot `2A r t` is a p-unit for large p and has reduced residual numerator `4·2A r t−p=tp+B>p`. A reset there is excluded **only by the range restriction**. The other new slot `2A q c=X_v` is in range. The second row occurs both at S_t and X_v; at X_v this is **(Q)**, dropping straight back to (2). Thus this component of three rows is closed below `128A²`. At that exact multiplier the S_t word gives integral slot `2A c v`, with a **new in-range label** `u=4·2A c v−p=B t+v+B` between t and p for sufficiently large Q and then large p. For this calculation the sum `p+256A³ c=t v`; the third argument is `p v/(128A²)`. The X_v word at this threshold has instead extra integral slot `2A q c t` and third argument `p q t/(128A²)`. This is a threshold for leaving the component, not a payment assertion at u. The costs and reductions use the coprimalities in §§2–3.

Moreover, for the lcm L of the denominators of **any** ordinary solution at p:

* In Type II, `(L,rc)=1`.
* In either type, `(L,r),(L,c)≤p^.95`. For the **first** q both are `≤p^.51`.

These are all-slot exclusions, not just preservation of the ratio, the modulus, a particular position of an old prime or an entire denominator. They do not exclude preserving the smaller shared factor `2A`, or a small part of r or c in Type I.

**Comparison.** [OVERFLOW_DISTANCE](../../OVERFLOW_DISTANCE.md) and [DELTA_TRANSPORT §§3.1–3.4](../../DELTA_TRANSPORT.md) treat a one-letter excess on the direct face, including a fold when the quotient j is one. Here at X that quotient is c and grows. Unlike SYZYGY (two odd paid pairs with an unlinked 2 and a power-of-p ceiling), the extra 2 here belongs to both integral slots. We isolate the first forced choices with a ceiling growing in their size, and test even partial retention after arbitrary slot changes. The proof uses [z84 BUDGET_MULTI §1](../z84/BUDGET_MULTI.md)'s rough-tail switching and [z121 FREE §5](../z121/FREE.md)'s affine and reciprocal exclusions. The average over p below is **only** to refute a descent premise, not to supply an exit at prescribed p. No fixed-menu implication, near-square separation, sign-to-class inference or transfer from signs alone is used.

## 2. Choosing a large component of the second shift

The two shifts for the lcm argument will be

    p+q=8A r,       p+v=8A q c,       v=q+B.

For each q use one more prime `Q^.42<z≤2Q^.42`, with `z∥v`, and put `H=v/z`. We require

    m (−32A²)^i (−1/(256A³))^j ≠ −H/4 mod z                        (3)

for all `m|4A² H²`, `0≤i,j≤2`. The point of z is to control the last, nonlinear Type I coincidence of CLASP; v itself need not be prime.

Here are details giving J triples `(A,z,q)` with these conditions. Use the q,A ranges of §1, `A≡1 (4)`, `q≡7 (16)`, and prescribe `A,q≡1` at odd primes through `10J+20`, except `A≡2 (17)`. Also impose

    q≡−4 mod A,      q≡−32A² mod z.

BV gives `≫_J Q/log³ Q` triples: sum the prime counts for q over A,z, using fixed-progression PNT for their reciprocal sums. The moduli are distinct, a fixed factor times `Az≪Q^.46`, with **one** reduced class each. The `z²|v` exceptions are `O(Q^.04 Q^.42 (1+Q^.16))` even without primality. For violations of (3) fix A and `H≪Q^.58`, then m,i,j, in total `O(Q^(.62+o(1)))` choices. The two sides of (3) are distinct over the rationals: for equality `i+j` would be odd, and the 2-valuation on the left would be `ν₂(m)+5i−8j`, `0≤ν₂(m)≤2` since H is odd. For `(i,j)=(0,1),(1,0),(1,2),(2,1)` none can give −2. Thus z divides a nonzero integer of polynomial size in Q; this costs `Q^o(1)` choices, and q follows.

We want p prescribed modulo the three primes by

    p≡4 mod A,      p≡−B mod q,       p≡1 mod z.                    (4)

Of the four forms `p+q, p+v, pq+1, pv+1`, exactly the first two vanish at A, only the second at q (use `B²<q`), and none at z (use `B<z`, `q≡−B mod z`). Require that on each other triple's forms these prescriptions give **no** zero. Require all pinned primes distinct and all the shifts q,v distinct. These conditions allow successive selection of J triples:

* A specified A or z costs `o(Q/log³ Q)`: count q in the prescribed two classes at A,z by `O(1+Q/(Az))` for each pair, summing over the other prime. Thus also discard choices A or z dividing any of the earlier forms evaluated at 4 or 1 respectively. At a new q, the exclusions against those earlier forms make q divide, for fixed A, a nonzero integer `q_old−B, v_old−B, 1−B q_old` or `1−B v_old`. This costs `O(Q^(.04+o(1)))` triples, since z divides v. A prescribed q or v costs as little.
* At a fixed old pin l, the new q must avoid at most four classes per A. Since `l≫Q^.04` and `l≠A`, also requiring `q≡−4 mod A` leaves at most `O(Q^.04+Q/l)` exceptions summed over A, before `O(1)` choices of z per v.

Now fix these data and let P tend to infinity. Use a single reduced progression mod W prescribing (4), `p≡1 mod 16`, and p equal to 1 at odd primes through `10J+20` except `p≡4 mod 11`. All four forms are units at those odd primes by the choice of A and q (`1+v≡34`, with 130 instead at 17; at 11 we use `q≡1,v≡0`). In particular **`p≢1 mod v`**, though `p≡1 mod z`. At A and q lift (4) one more digit to make every indicated zero have valuation one, possible because `A²|B`. This gives r,c and `y_q=(pq+1)/8, y_v=(pv+1)/8` odd and unit at the pins; indeed `q,v≡7 (16)` gives exactly three factors 2 in each form. At all remaining primes through `4Q²`, prescribe square units avoiding zeros of all `4J` forms, possible since at most `4J` digits are forbidden. Finally take a prime `w>4Q²`, `w≡3 (4)`, and impose `p≡−1 mod w`. None of the forms vanishes there. Use for W the product of the specified prime powers. The forms `r,c,y_q,y_v` for every triple are units at all primes of W.

The last prescription gives ★, `p=4uDC−u−D` with `u=1,D=(p+1)/w,C=(w+1)/4`. Of the prime signs through `1.1 Q` only those at the selected q are negative: `(−B/q)=−1` since `q≡7 (8)`. This proves the prefix assertion by reciprocity and size. Since v is `<2Q` and distinct from each chosen prime, every prime of v has positive sign. The t labels are distinct and larger than `1.1 Q` for sufficiently large P by their distinct fixed slopes.

## 3. Keeping the actual factors

The asymptotics in P are for **fixed Q and pins**. The constants for the proportions lost to nonconstant vectors will be uniform in terms of J. We obtain `≫_{W,J} P/log^(4J+1) P` primes `P<p≤2P` in the progression with the following simultaneous properties. There is a fixed `δ=δ(J)>0`:

1. Every `r,c,y_q,y_v` is squarefree with all prime factors `>P^δ`.
2. For the first q, **both** r,c have a prime factor `>P^.495`.
3. In the following tests a product on the prime factors of a tail may use any vector of the indicated exponents. **No nonconstant vector** on those prime factors gives any of these congruences, with all prefactors and targets as specified:

|tail|modulus|exponents|congruences|
|---|---|---|---|
|r|q|`−1,0,1`|`p^e A^i 2^j product ≡−1`, `e=0,±1`, `abs i≤3`, `2^(abs j)≤2K`|
|`y_q,y_v` respectively|q,z respectively|`−1,0,1`|`2^j product ≡−1`, same j|
|r|q|`0,1`|`m product ≡−1`, `m∣8A`|
|r|q|`0,1,2`|`m product ≡8A²`, `m∣4A²`|
|c|z|`0,1`|`m product ≡−1`, `m∣8Aq`|
|c|z|`0,1,2`|`m product ≡−H/4`, `m∣4A² H² q²`|
|c|z|`−1,0,1`|`2^j A^s q^i product ≡−1`, `i=0,±1`, `abs s≤3`, `2^(abs j)≤2K`|

**Sieve and the two large factors.** Write `d=4J`, `Z₀=P^δ` and let

    U = (li(2P)−li(P))/φ(W) · ∏_{l≤Z₀, l∤W} (1−d/(l−1)),

with prime indices. This is comparable, with constants depending on J only, to `(P/W)(W/φ(W))^(d+1)/log^(d+1) P`, by Mertens. At primes off W all d roots in p are distinct and nonzero: the shifts and the nonzero determinants of the affine forms have prime factors `≤4Q²`. Use the fundamental lemma at level `P^.001`, choosing δ sufficiently small in terms of J to give relative errors below .001 in both bounds. Applied to primes in the progression it gives at least `.999 U+o(U)` primes with all the tails rough. Removing squares of primes above `Z₀` costs `O_W(P/Z₀+√P)` by direct counting over the affine values.

For either of the first r,c separately, sum `log l` over prime divisors `Z₀<l≤P^.495`. The sum over our rough population is at most

    1.001 U ∑_{Z₀<l≤P^.495} log l/(l−1) + o(U log P)
       ≤ (.496+o(1)) U log P.

Indeed impose the one extra residue modulo l before using the upper fundamental lemma. For both applications the AP errors are negligible by BV: moduli `W l n` with `n≤P^.001` squarefree and supported through `Z₀` off W, and l absent or in the stated disjoint range, are `≤P^.497` eventually. Apart from log weights the multiplicity is bounded by `d^ω(n)` from the roots, the index l being recoverable when present. Cauchy–Schwarz absorbs this factor by BV with arbitrary log saving and the trivial prime-count bound `O(P/m)` at modulus m, using `∑_{m≤P} d^(2ω(m))/m≪(log P)^{O_d(1)}`. The local products obey the fixed-dimensional sieve bound uniformly by Mertens. A squarefree tail without a larger prime contributes `log P+O_W(1)`; even adding the two losses leaves at least `.005 U` for large P. This uses no simultaneous prime-distribution input at the product of two large moduli.

**Nonconstant exponents.** We spell out the switch, since treating a rough cofactor as a single prime without this step need not work. Write a tail as `u L`, L its largest prime, u the product of the others in increasing order; there are at most `2/δ` prime factors. For fixed u the number of possible L is `≪_J U/u`. In fact, writing `p=p₀+W n`, the tail is an affine function with positive slope D, supported at primes of W. Thus L is in a unit class modulo D (for fixed u prime to W), and the corresponding progression in the relevant interval has length `P/(W u)+O(1)`, at least a constant depending on W times `P^δ` for feasible u. Sieve L, p and the other `d−1` forms in this progression to `P^η` with `η≪_J δ`, at level `P^(δ/3)`. Off W and below this cutoff the slopes are units since `P^−(u)>P^δ` if `u>1`; the roots are distinct by the same determinant test (L zero corresponds to the original tail zero). All are units at primes of W. The dimension `d+1` upper bound gives the claim, with ordinary interval rounding error `O_J(P^(δ/3)(log P)^{O_J(1)})` absorbed for large P.

The residue of the **whole** tail is prescribed and nonzero: r is `−4A mod q`, `y_q,y_v` are `1/8` modulo q,z respectively, c is `−1/(256A³) mod z`. Eliminate L in a nonconstant test using that product. For fixed other classes, a prime of u with exponent different from L's has at most two possible classes at the indicated prime modulus, since the nonzero difference has absolute value at most two. The harmonic sum over that prime in `[P^δ,O_W(P)]` costs `O_J(1/q)` or `O_J(1/z)` by partial summation of Brun–Titchmarsh; the other primes cost `O_J(1)` each. Summing `U/u` gives loss `O_J(U/Q^.42)` per vector and test. There are `Q^o(1)` tests counting all lengths and vectors, by the divisor bound. For sufficiently large Q this leaves `≫_J U` primes. ∎

## 4. All nine faces, including the moving ones

**X and Y at q,v.** Because `K=128 A²<min(A³,P^δ,q)`, only primes 2,A can overrun in these budgets. The X budgets are `2pAr,2pAqc`; the Y budgets are `2y_q,2y_v`. The prime p divides neither Y budget and occurs just once in X. Apply the first, second and last tests of §3. Only constant exponent vectors remain on the respective tails, including the case of one prime factor. On either Y this requires `2^(j−3u)≡−1` at q or z, with `2^(abs j)≤2K, abs u≤1`, impossible by size. At X_q we need

    (−32A²)^e A^i 2^j (−4A)^u ≡ −1 mod q,
    e,u∈{−1,0,1},    abs i≤3,    2^(abs j)≤2K.

This is equality over the rationals: on clearing denominators the size involved is `O(K A⁶)=o(q)`. Thus `e+u` is odd, `2e+i+u=0`, `5e+j+2u=0`. Just one of e,u is nonzero, giving either `4A/r` or `p/B` up to inversion.

At X_v work first modulo z, using `p≡1`. With `i,u=0,±1`, `abs s≤3`, `2^(abs j)≤2K` we need

    2^j A^s (−32A²)^i (−1/(256A³))^u = −1

literally, since both numerator and denominator are `O(K A⁸)=O(Q^.40)=o(z)`. Again `i+u` is odd, so just one of i,u is nonzero, and `j+5i−8u=s+2i−3u=0`. The only possibilities up to inversion are `p^e B/q` or `p^e 256A³ c` with `e=0,±1`. Modulo **v**, `q≡−B, 256A³ c≡−p`, so in the first case `p^e≡1` and in the second `p^(e+1)≡1`. By `p≡4 mod 11` and `11|v`, these force `e=0,−1` respectively, giving (1).

**S at v.** Here all primes of `S_v` have positive Jacobi sign at v by reciprocity and the supplement at 2; p does too by §2. Linkage forbids a hit at any cost.

**S at q and t; X at t.** Write `R=q` or t, `Z=p D` with `D=S_R` or, for X, `D=X_t`. Write the word as `p^e a/b`, `e∈{−1,0,1}` since `K<p`, and `ab|h D` with `h=C≤K`. Take `a/b≤1` by inversion. Then

    d=hD a/b,    d|(hD)²,    d≤hD,    d≡−hD(−B)^(−e) mod R,       (5)

using `p≡−B mod R`. In S put `(g,f)=(1,1)` and in X put `(g,f)=(q+1,−B)`, so `4D=gR+f`. For

    4B d = n R + E,            E=−h B f (−B)^(−e)

we have either `n=0` or `gE=n f`. Indeed `4B g d−4n D=gE−n f`, so `d|h²(gE−n f)²`. At `R=t` a nonzero n forces d to grow without bound as P grows, whereas `n,E` are bounded in terms of Q. At `R=q` (S only), `|E|≤hB²`, `|n|≪h B`, and `n≠0` gives `d≥q/(8B)`, larger than `O(h⁴ B⁴)` since `K⁴B⁵=o(q)`.

In the proportional case `d/(hD)=−(−B)^(−e)`; positivity and orientation require `1/B`. Thus `p/B` occurs, which by linkage needs `A|D`. This is possible only at S_t: `A∤S_q` by `q≡−4 mod A`, `A∤X_t` by the same congruence and `t≡−1 mod A`, and `S_t=2A c` with `A∤c`. For `n=0`, (5) now gives:

* In X, the only positive constant is `d=hB/4`, impossible since `A∤D` and linkage forces `A∤h` too.
* In S, `d=h B/4` with `e=−1` again requires `A|D`, giving `a/b=B/(4S_t)=4A/c`. The other positive case `d=h/(4B)` requires `h=K=4B`, so `A|D`, `e=1` and the word is `p/(4B S_t)`.

**Y at t.** We can discard `O_Q(P^(.5+o(1)))` inputs for each q. A word with `C=h≤K` would give positive integers `a≤b, n,G` with

    a+b=n t,       4G a b=h(q t²−B t+1).

Hence `f=(4G a²+h)/t` is an integer and

    4G a n=h q t−h B+f,       (n f−h q a)t=n h+a(f−h B).

The coefficient `n f−h q a` cannot vanish: otherwise `f(hB−f)=h²q`, impossible since `B²<4q`. As `b≥n t/2`, `G a n≪_Q t` and `f≪_Q a`. Multiplying the second identity by f and subtracting `h(nf−hqa)` gives

    (n f−h q a)(f t−h)=a(h² q+f(f−h B)).

Since `abs(n f−h q a)≥1` and `1≤f≪_Q a`, the identity gives `f t−h≤a(h²q+f²+fhB)≪_Q a f²`. Dividing by f gives `t≪_Q 1+a f≪_Q a²`. Combined with `G a n≪_Q t` and `t≪_Q P` this yields `G n≪_Q √P`. There are `O_Q(P^(.5+o(1)))` pairs G,n. Write `Δ=G n²−h q`. Then

    G(n t−2a)² = Δ t²+h B t−h.

Negative Δ is impossible for large P. Zero Δ gives only boundedly many G,n, and `O_Q(√P)` choices of the square root and hence of t. For positive Δ,

    (2Δ t+h B)²−4Δ G(n t−2a)²=h² B²+4Δ h.

There are `P^o(1)` possibilities per pair. For a square coefficient `4ΔG` factor over the integers. Otherwise take the algebraic integer `2Δ t+h B+(n t−2a)√(4ΔG)` in the real quadratic maximal order. Its nonzero norm and both embeddings are polynomially bounded in P. Each norm permits at most its divisor count many integral ideals by prime ideal factorization. Generators of one ideal differ by units, giving `O_Q(log P)` choices since the embeddings are also inverse-polynomially bounded below in absolute value, and a real quadratic unit of absolute value greater than one is at least the golden ratio in absolute value by trace and norm. This proves the claimed deletion even summing over `h≤K` at fixed Q. In particular it costs `o(U)`. This finishes the exclusions. Conversely the words in (1) all reduce to −1 by the displayed sums in §1 and `q t=p+B`. At X_q the legs 4A and r are coprime, and at S_t so are 4A and `pc`, with exactly one extra 2 in each word. The occurrences of `p/B` use one extra A and four extra 2's, as does `B/q` in X_v. The last two words overdraw two A's and seven 2's. This proves (1) and the component claims.

## 5. Even after leaving the three labels

Use the ET coordinates of CLASP §1 with `C` in place of its c, unrelated to our rough factor c or the overrun multiplier. Thus `a,b,C` are pairwise coprime, `a+b=C e`, `4dab=p+e` in II and `4dab=p e+1` in I, `f=4daC−p` in I, `e,f≡3 mod 4` where defined, `L=pabdC`. Allow either order of a,b. At each shift `N=p+V`, `V=q` or v, the coincidences CLASP (2) are

    II:   a=V C,      e=V,     4d a²+e=V;
    I:    V a=C,      V e=1,   f=V,     V f=V²+4d C².             (6)

We exclude **all** of them. First, no divisor of N is `−1 mod V`. At q write such a divisor as m times a divisor of r with `m|8A`. By §3 only `m` or `m r` need be checked. Modulo q their residues are `m,−4A m`, neither −1 by size and the factor 4. At v it suffices to work modulo z. Here only `m q^i c^j`, `m|8A`, `i,j=0,1` remain by §3. Substitute `q≡−32A², c≡−1/(256A³)`; equality to −1 would hold over the rationals by `z>Q^.42`, since after taking a common denominator the sizes are `O(A³)`. For odd `i+j` this requires `32A² m=1` or `m=256 A³`, impossible.

* Thus `a=V C` in II fails: then `C=1,a=V` by coprimality and `N=b(4dV−1)`. Likewise `V a=C` in I gives `a=1,C=V`, `N=b(4dV−p)` and `b≡−1 mod V` since `(p,V)=1`. Also `Ve=1` is impossible. The cases `e=V` in II or `f=V` in I require a solution at `X_V`, excluded at q and v by (1).
* In II, `4d a²+e=V` forces `N=4d a C e`, so `e|2A` at q and `e|2Aq` at v because the rough factors exceed V. Since `A≡1 (4)` and `e≡3 (4)`, only `e=q` at v is possible (`Aq>v`). Then `d a²=8A²` while `d a|2A c`, impossible at 2.
* For the last coincidence in I put `D=d C` and `F=aV−C`. Then `DF=V N/4>0`. Write `l=q` for `V=q` and `l=z` for `V=v`; `l∥V`, `l∤N`. The equation implies `l|d C²`, hence `l|D` and `l∤F C`. Putting `D′=D/l`, we have `C|D′` and

      C D′ ≡ −F D′ = −(V/l) N/4 mod l.

  At q the right side is `8A² mod q`, and `C D′|(2A r)²`. The fourth test of §3 leaves `m r^i` with `m|4A²`, `0≤i≤2`. But `m(−4A)^i=8A²` is impossible by sign and the 2-valuation, and reduction is faithful by size. At v we have `C D′|(2A H q c)²` and the target is `−H/4 mod z` by (4). The sixth test of §3 now leaves exactly the constants excluded by (3).

**Applying the overlap estimates.** By CLASP §1, off `O(P^.998)` primes in this dyad, for each such N and every ordinary solution, the gcd `(N,L)` is at most `P^.95` and has no prime above `P^(5/12)`. Indeed both fixed shifts are in its range for large P and (6) fails. This applies in particular to `(L,r)` and `(L,c)` using their respective shifts. On the first pair each of r,c loses a prime `>P^.495` by §3, so its overlap with L is `O(P^.505)≤p^.51`.

For II alone one can replace CLASP's smaller-prime cutoff by `P^δ` for these fixed shifts, with power saving depending on δ. Here are the details from its §2.1 count. Sort `a≤b`, put `a,b,d` on dyads of scales `M,N₁,D₁`, so `M N₁ D₁≍P` since `e≤a+b≤2ab`. Suppose a prime `l>P^δ` divides both `p+V` and `abdC`.

* For `l|d`, fix a,b and `e|a+b`. Then `l|e−V≠0`, costing only divisor choices, and d has to be a multiple of l.
* For `l|a` or `l|b`, again `l|e−V≠0`, so `e≥l` for large P and `C≪N₁/P^δ`. Fix a,d. For each C choose l among divisors of a in the first case, or of `a−V C≠0` in the second. Then e is fixed mod l, giving `O(1+N₁/(C P^δ))` possibilities, with b and p determined. Summing over C costs `O(N₁ P^(−δ+o(1)))`.
* For `l|C`, fix a,d,e. Then `b≡−a mod l`, so `l|4d a²+e−V≠0`. Count multiples C of l up to `4N₁/e`, recovering b and p. Sum harmonically in e.

Each count costs `O(P^(1−δ+o(1)))` including dyads, since divisor choices are subpower. Thus deleting these and CLASP's exceptional sets costs `o(U)` and proves the last assertion of §1.

**Gap.** At a prescribed prime a global positive-overrun minimizer would have to be compared with freely changing labels and freely chosen new factors, not just with words at either of its two slots. The example fixes Q before p and does not control unforced labels in general, later activations or all choices tied for the positive minimum. I have no way to force an improving relation there, nor to show that a global minimum including zero is positive at any prime.
