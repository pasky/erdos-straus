# BUNDLE — one prime arrival, separate odd subsets in many banks

## §0

Result: At each sufficiently large hard prime, for any prescribed bundle of up to `n/l^25` banks of [KIT](../z132/KIT.md) §1, there is **one** strict whole-debt transfer `x→y` with prime y that can continue separately to **every** destination b of the bundle, with `y→b` realized by an actual odd subset in its bank. The level-K (third-row) lift minimizes at its level. The two incoming lifts are **exhibited, not required to minimize** (the first does not). No pooling of factors.

Label: PROVED relative to Dirichlet GRH (external Lean verification reported in [z84 LIT_SCOUT](../z84/LIT_SCOUT.md) §2; unrefereed; deductions not formalized), its classical prime-character bound, CRT, reciprocity, Mertens, fixed-dimensional lower fundamental lemma, Cauchy–Schwarz, Kneser's theorem for finite abelian groups and the elementary [CHARGE](../z129/CHARGE.md) §3 lock. Bank existence is **hypothesized** as in §1. No effective onset, priority claim or external verification.

Result (§5): For at least `Y/l^22` choices of y with the simultaneous bank hits, the exhibited middle lift has minimal debt y among lifts of either type in **class (6)**. At that debt the ties in (6) are exactly Type II with `v/a=1/d`, of credit `x/v` for every `v²|x/d`, not necessarily full credit. Any cheaper lift satisfies (7); the unrestricted minimum is **not** proved to be y. Label: PROVED relative also to the real quadratic norm-form count as in [SCALE](../z131/SCALE.md) §4 (elementary ideal and unit bounds, divisor bound), not its CM hypothesis.

Result (§6): Every cheaper lift satisfies `z·min(Ga,Gv,a₀v₀)>Y^(1−ε)`. Write `Q=P⁺(x)` for the largest prime factor, `M=x/Q`. If `M≤Y^δ`, the Type II minimum is exactly y and every cheaper Type I lift has `Q|a`. The unrestricted lower bound `min(y,Y^(1−ε)/M)` is vacuous unless `M<Y^(1−ε)`; no such arrival is supplied. Label: PROVED relative to §5, not a prime-factor assertion for x.

Scope: A different incoming population from KIT §§2,7; **not** a bridge on KIT's locked law, a new all-minimum chain or payment. The new ingredient is a dense prime arrival via a small direct level at full credit, paying the moving nonresidue and two root tests by summing compatible progressions. This permits [CUT](../z132/CUT.md) §5's absolute collision bound to work on **exhibited, not necessarily minimizing, arrivals**. CUT §5's application requires a preceding unrestricted minimizer; we do not meet that premise. The launch/arrival construction is independent of every bank. The guaranteed `Y/l^15` arrivals of §2 represent a fraction `≍V/l^15` of the primes in the dyad (a lower guarantee, not an upper bound). One y serves a prescribed small bundle: `n/l^25=L^o(1)` is a vanishing fraction of KIT §1's concentrated family with `≥X^(.999−o(1))` distinct b.

Review: Independent cross-lab Opus; all **ACCEPT-WITH-FIXES**, NULL. Links resolve on integration.

* [A](../../data/z133/xreview/REVIEW_BUNDLE_OPUS.md) `ce1fb4cd3` on `0686421dd`, §§0–4: lift algebra and CHARGE §3 interface, sign pools, sieve budgets, distinctness, collisions, Kneser and union bound. Toys: 8 incoming pairs (one nonminimal middle lift); 640 third levels, including 73/73 checked locks under CHARGE (2).
* [B](../../data/z133/xreview/REVIEW_BUNDLE_OPUSB.md) `2cf9c92d8` on `227276e5b`, §0 addition and §5: markers, sieve and second moment, local exclusions, divisor and norm-form counts, ties and §§1–3 interfaces. Toys: 41 tuples and 60 lifts, without markers or asymptotic sieve. Not a re-audit of §§1–4.
* [C](../../data/z133/xreview/REVIEW_BUNDLE_OPUSC.md) `46a9b48fa` on `c8ed66df6`, §6 and its §5 dependencies ((8), (9), symbol tests, divisor count and conics): 116,724 toy lifts and 23,928 sign checks. Not a repeat of the marker, sieve or second-moment review; §5 is separately covered by B.

No independent reproof of the GRH input, sieve constants or inherited lock, no verification of bank existence or numerical onset, and no separate re-audit of these fixes.

Triage: NULL (partial transfer with weaker incoming requirement).

STATUS delta: none.

## 1. Statement and transfer before averaging

Fix a prime `p mod 840 ∈ {1,121,169,289,361,529}`. Put

    L=log p,   X=L^1000,   l=log X,   w=log l,   n=⌈exp(w^1.2)⌉,
    V=10⁸ l w,   Y=exp(V).

All estimates are at this p, sufficiently large. At direct `0<k<p`, `k≡3 mod 4`, write `x=(p+k)/4`. In a lift `G|x, u>0, k|T+4Gu²` (`T=1` or p), write `a=(u,x/G)`; the credit is `Ga` and the debt `u/a`. Minimizing means minimizing over both types, all G and all lifts **at this level**. We use Type II (`T=p`).

Prescribe `≤n/l^25` banks. Each consists of `X<b<2X`, `g∈{1,2}`, odd `1≤P≤X^.1`, and n distinct primes `X^.9<q≤64X` in a set A satisfying

    Pq | b²+4pg,       Pq ≡ −1 mod 4g.                              (1)

There is no uniformity requirement on the parameters between banks and no overlap test. This includes any such list in KIT §1's concentrated case. We will obtain at least `Y/l^16` **different primes** `y∈(Y,2Y]`, each supplying a common first two rows, and separately for each bank a third row:

    direct level               G          u          (credit, debt)
    t                          1          x             (1,x)
    k=(1+d y²)/(2h)            x/d        d y           (x,y)
    K=(p+4H²b²/g)/m            g          Hb/g          (H,b)

Here `d,t` are primes in `(L⁸,2L⁸]`, h is prime in `(L^60,2L^60]`, and

    m=P ∏_{q∈S} q,    S⊆A of odd size,    m≡−1 mod y,    H=(m+1)/4.

Only y must be covered by H, not x. Both decreases are strict: `x>p/4>2Y≥y>Y>2X>b`. The count is for distinct y, not a count of distinct payment levels.

Indeed, the first two rows require just

    d | x,       k∈(0,p),   k≡3 mod 4,       t≡3 mod 4,
    t | p+4x²,                 (x,(p+t)/4)=1.                      (2)

For the second row, `p+4xd y² ≡ p(1+d y²) mod k`. For the third, odd subsets preserve the q-class mod `4g`, whose square is one. Thus `g|H` and `y|H`, and (1) gives `m|b²+4pg`. We have `log m=O(nl)=o(L)`. By `4H≡1 mod m`, K is integral, `3 mod 4` and `0<K<p`. Its direct denominator equals `H J` with `mJ=p+(H/g)b²`, hence `(J,b)=1`. This gives the stated credit and debt. The unrestricted CHARGE §3 lock applies: g is squarefree, `b>1`, `Gu²,(p+K)/(4K),b=p^o(1)` and `K=p^{1−o(1)}`, so both inequalities (2) there hold. In fact the last minimizer at K has credit divisible by H by that lemma (for every choice of minimizer).

In contrast the first row is certainly not minimal: reducing x modulo t up to sign gives a positive root at most `t/2`, with debt at most `t/2`. We do not infer minimality in the second row either. The two rows exist **without assuming (1)**; if there are no banks the third assertion is empty.

## 2. A dense set of prime arrivals at full credit

Choose d prime as above in `1 mod 8` with `(p/d)=−1`. Choose t prime as above in `19 mod 24` with `(−p/t)=1`, excluding `d|p+t`. Each pool has `≫ L⁸/l` members even after the `O(1)` exclusions per d. Indeed use character projection on the fixed classes and signs; the twists at p stay nonprincipal. The Dirichlet GRH error on primes in an interval `(M,2M]` for a nonprincipal character mod f is `O(√M log²(2Mf))`; the principal estimate has the same admissible error after the logarithmic integral main term. This suffices at `M=L⁸, log f=O(L)`. We have `d≠t`, and `x_t=(p+t)/4` is coprime to `6dt` since `p≡1 mod 24`.

Fix one of `α=±2√(−p)−p mod t` which is nonzero. Require

    h≡3 mod 4,      2ph≡−1 mod d,       ( (2αh−1)/d | t )=1,       (3)

where the last symbol is the Legendre symbol of the unit-field expression `(2αh−1)d⁻¹ mod t`. Also require `h∤x_t` so that `r∤8h` for every prime `r|x_t` in the gcd test. For each d,t the h count is `≫ L^60/(d l)`; the upper bound without t's tests is `O(L^60/(d l))`. Indeed (3) uses one reduced class modulo `4d` and `≥(t−3)/2` unit classes mod t. Apply the GRH estimate per class modulo `4dt` (`4dt≪L^16`), deleting at most `O(L)` prime factors of `x_t`. The upper estimate uses just modulus `4d`.

For every such tuple, `(-d/h)=1`: by reciprocity and `d≡1 mod 8`,

    (d/h)=(h/d)=(−1/d)(2/d)(p/d)=−1.

Choose one root `y²≡−1/d mod h` and one root `y²≡(2αh−1)/d mod t`. They are units. Impose these **fixed** classes on y, and `y≡3 mod 4`. Then k is integral, and `k≡3 mod 4` because `1+d y²≡2 mod 8` and `h≡3 mod 4`. It lies in `(0,p)` since it is positive and `d,Y=p^o(1)`. Also `k≡−p mod d`, `k≡α mod t`, proving all of (2) except the gcd.

**Sieve and gcd.** For each tuple take primes `Y<y≤2Y` in this reduced class mod `4ht`. Remove `y≡1 mod r` for every odd prime `r≤L³`. For those r dividing `x_t` remove also

    2ph+1+d y² ≡ 0 mod r,

since `8h x=2ph+1+d y²`. The number of excluded unit classes is at most 3 per r and is 1 at 3. Thus there are

    ≫ Y/(V h t l³)                                                  (4)

survivors by the fixed-dimensional lower fundamental lemma of sieve. In detail the local densities are the excluded counts divided by `r−1`, the product of survival fractions is `≫l^−3` by Mertens, and the dimension-three upper product bound follows by the same theorem with bounded initial factors. The sieving level `L^w` has log ratio `w/3→∞` to the prime cutoff. On each squarefree index j of the sieve, the GRH per-class remainder in the progression modulo `4htj` costs `O(3^{ω(j)}√Y V²)`. Their sum is `O(L^{3w}√Y V²)` by `3^{ω(j)}≤j²`, negligible compared with (4). The unsieved progression main term is `≍Y/(V h t)`.

For each of the `O(L)` primes `r>L³` dividing `x_t`, we have `r∤2dht`. At most two classes mod r are excluded, at total additional cost `O(L(Y/(ht L³)+1))` even counting integers. The `+1` covers the possible `r=y` as well. This is negligible in (4). Thus (2) holds and `(y−1)/2` has no prime divisor through `L³`.

**Distinctness.** Write `R(y)` for the number of these tuples producing y. By the pool sizes

    ∑_y R(y) ≫ Y/(V l⁶),             ∑_y R(y)² ≪ Y.                  (5)

For the latter bound, use integers y and discard the sieve. If two h's coincide the d's must agree by `h|1+d y²` and `d<h`. With distinct h's and/or distinct t's each compatible class costs `O(Y/(∏h ∏t))` over **distinct** primes of each kind, since even two of each have product `o(Y)`. Ignore compatibility in the upper bound. The sum of `1/t` over t is `O(1)` and the sum of `1/h` over d,h using just the first two tests of (3) is `O(1)` by the upper pool bound. Use one or two such sums respectively according as the primes coincide or not. This proves (5). By Cauchy there are at least `Y/l^15` different y for large p, since `V=10⁸ l w`.

## 3. One arrival serves the bundle

Work first with a fixed bank. Reserve one base prime, and `r=⌈10w^1.2⌉` disjoint pairs, all different. Except on `O(Y/2^r+√Y l^C)` primes y in the **entire** dyad, for an absolute C, one of these pairs has product nonsquare mod y. Indeed, expand the product of the r indicators of square signs. Every nonempty product of the pair symbols is nonprincipal by disjointness and reciprocity. The GRH prime error costs `O(√Y (V+r l)²)` after averaging, and the constant term costs `O(Y/2^r)`. This calculation does not condition on any earlier tests.

Make `J=⌊(n−1−2r)/⌈2V⌉⌋` disjoint blocks of `⌈2V⌉` of the remaining primes. Inside each block use all N even-subset products including 1, `N=2^(⌈2V⌉−1)>Y`. Distinct products differ by a nonzero integer of log absolute value `O(Vl)`, hence agree modulo only `O(l)` primes y in this dyad. Summing ordered collisions including diagonals over y therefore costs `O(YN+l N²)=O(l N²)` per block. Fewer than `8Y/J` residues costs more than `J N²/(8Y)` collisions. Thus all but `O(Yl/J)` primes y have at least half the blocks with `≥8Y/J` residues: sum bad incidences over J blocks and divide by `J/2`.

Fix a remaining y from §2. In `(ℤ/y)^×` multiply one residue from each good block. If the stabilizer has index bigger than 2 this index exceeds `L³` by the sieve (and `y≡3 mod 4`). Since `J≤n<L³`, the stabilizer then has size `<2Y/J`. By Kneser the size of the product set is at least the stabilizer size plus the sum over good blocks of the excess of each saturated block size over the stabilizer size. This exceeds `2Y`, impossible. Thus the product set, containing 1, contains the squares. Allowing the reserved nonsquare pair or the empty set now gives every unit. Multiply by P and the base prime. In particular −1 is hit using **one odd subset**, without repetitions.

The total exception bound for the prescribed bundle is

    O((n/l^25)(Y/2^r + √Y l^C + Y l V/n)) = o(Y/l^16).

Subtract from §2. This proves §1 using only one choice of y and one of its tuples, common to all the banks. This count on the full dyad is crucial: on the earlier incidence law of KIT it does not license the same subtraction. ∎

## 4. Screens and missing steps

* F1: both sign pools in §2 fail at odd unit squares. No square or near-square extrapolation; p stays fixed.
* F2: the literal 4 in `p+4x²`, `4x−p` and `4H−1` is used. No even-coefficient prescription or assertion at 8/131 or 8/241.
* F3: p prime in sign twists and gcds. No prediction at 4545 or other composites.
* F4: neither an integral triple nor ★, López or II₁ is supplied. No restricted prediction at 409, 2521 or 3361.

Full coverage here is at an auxiliary **prime** y, not in the tied payment group. If `4g|b` the divisor needed for [MICRO](../z131/MICRO.md) §5 is `−1 mod b` on `p+4g(b/(4g))²`; no such hit follows. The large-prime inputs (1) are for just that bank; no prime from any other shift goes into its divisor. The result bypasses high-order mixing for this new incoming population but does not bypass B2, or recover the unrestricted minimum on arrival.

## 5. A middle minimum on two ranges

Here we strengthen the **middle** row of §1 at a cost in the count of distinct arrivals. Fix `0<δ<.01` sufficiently small in terms only of the dimension-five fundamental-lemma constant, and fix `0<ε<.1`. The onset and implied constants may depend on δ and ε. Retaining at least `Y/l^22` choices of y with the simultaneous bank hits, we can impose the following. Write a competing lift at k as

    x=G a v,        u=a z,        a=(u,x/G),        z=debt,
    v/a=v₀/a₀      in lowest terms.

The minimum is y over both types and the **union** of the two ranges

    G≤Y^δ,   a≤Y^.25;                 or              max(a₀,v₀)≤Y^δ.   (6)

In particular the exhibited lift is in the second range. Within (6) equality requires Type II and `v/a=1/d`, hence `G a²=xd`. Conversely, at `z=y` the ties are precisely `G=x/(dv²), a=dv, u=dvy` for `v²|x/d`: the lift congruence is unchanged and `(y,v)=1` by the deletion `y∤x` in §5.3. Thus credit `x/v` need not equal x. Moreover **every** cheaper lift (`z<y`), without (6), would have to satisfy the corresponding row of

    I:   Gu > Y^(3/2−ε),    j=(1+4G u²)/k > Y^(1−ε),    a₀ v₀ z > Y^(1−ε);
    II:  Gu > Y^(1−ε),      v₀ j > Y^(1−ε),  j=(v₀+a₀ z²)/k.          (7)

Here j denotes a positive integral quotient in either row, not the same formula. In particular a Type I improvement requires credit `>Y^(.5−ε)/2`. In Type II (7) excludes `a₀ v₀≤Y^(1−2ε)` for a cheaper lift since then `j≤a₀ Y^o(1)`. Our x has at least `m₀=⌈w/(log w)²⌉` distinct prime factors other than d with **product** below `Y^δ`, so both menus of potential coefficients (`G` small, `G` close to x) can grow. These are restrictions on competitors, not a way of forcing their existence. We do not obtain (6) for the first row or exclude intermediate coefficients at the middle row.

### 5.1. A local test and compatible small factors

Keep §2's construction with `d≡17 mod 24` in place of `d≡1 mod 8`. This retains the d count. Take `y≡3 mod 4` in the one class mod 8 for which `k≡3 mod 8`: changing y between 3 and 7 changes `(1+d y²)/2` by 4 mod 8. Then x is odd, and `3∤x` since `d≡2 mod 3` gives `3|k`. For each triple `d,h,t` choose additionally a prime

    L^20<f≤2L^20,    f≡1 mod 4,    (d/f)=1,    (p/f)=−1,

and impose `y²≡−1/d mod f` in one fixed orientation, so `f|k`. There are `≫L^20/l` choices by GRH as before: the three squareclasses `−1,d,p` are independent. In particular `(x/f)=−1`. We will require

    (r/f)=1       for every prime r≤Y^δ dividing x.                    (8)

We can insist that many such positive primes occur. Take `m₀` distinct marker primes r from

    L^100<r≤L^200,    (−d(2ph+1)/r)=1,    (r/f)=1,    r∤x_t.

Their pool has reciprocal mass bounded above and below by positive absolute constants. Indeed `−d(2ph+1)` is negative and f positive nonsquare, so the two characters on r are independent by reciprocity. The GRH errors from their moduli with log `O(L)` are negligible here by partial summation, and primes dividing `x_t` or a conductor modulus cost `O(L/L^100)`. The harmonic sum over unordered sets of `m₀` such markers is at least `c^{m₀}/m₀!=l^−o(1)` as a lower bound, by dropping previous choices at cost `O(m₀/L^100)` in each successive draw. Write R for their product. Uniformly `log R≤200m₀ log L=o(V)`; in particular `R<Y^δ` eventually. At each r impose one fixed root `y²≡−(2ph+1)/d mod r`, so `R|x`.

### 5.2. Sieve and multiplicities

For each choice above, count primes y on the resulting unit class modulo `8htfR=Y^o(1)`. Apply these exclusions:

* `y≡1 mod r` for odd primes `r≤L³`;
* `2ph+1+d y²≡0 mod r` for primes `3<r≤Y^δ` not dividing `2dhtfR`;
* `1+d y²≡0 mod r` for primes `5<r≤Y^δ` not dividing `2dhtfR`.

At x, d and the markers are positive symbols and do not divide `x_t`; t does not divide x by `k≡α mod t`; f does not divide x by `f|k`; h is handled separately. There is no exclusion for x at 3 by §5.1. At k we allow 3, 5, h, f as divisors, while d and the markers are coprime to k since they divide x, and t is coprime to k by the choice of α. The number of excluded unit classes is at most 5 per prime, at most 3 at 5 and 1 at 3. As in §2 the densities have dimension at most five and the surviving product is `≫V^−5`. Use the lower fundamental lemma with level `Y^.05` and fixed δ sufficiently small that `.05/δ` exceeds its required constant. The sum of per-class errors is `O(Y^(.5+.20) V²)` as in §2, since the base modulus is `Y^o(1)` and there are at most `j³` classes per index j (`5^{ω(j)}≤j³`). This gives

    ≫ Y/(h t f R V⁶)

primes. Remove `h|x`: since h is an odd prime with `h∤dy`, this fixes at most one lift of the class of y mod h to a class mod `h²` by `8h x=2ph+1+d y²`. The cost `O(Y/(h²t f R)+1)` is negligible. The `O(L)` primes `r>Y^δ` dividing `x_t` cost `O(L(Y/(htfR Y^δ)+1))`, again negligible. We have enforced (2), (8) and

    ω(k) ≤ 4+3/δ,       #{primes r≤Y^δ : r|x} ≤ 1+m₀.                 (9)

Indeed `k≤Y³`. These bounds count distinct primes only.

Summing now gives `∑ R₁(y)≥Y l^{−10−o(1)}` where `R₁` counts enriched tuples: compared to §2 we have the f pool of reciprocal mass `≫1/l`, the marker loss `l^−o(1)` and `V=l^{1+o(1)}`. Still `∑ R₁(y)²≪Y`. Indeed the product of two class moduli is `Y^o(1)`. There are at most `L^{200m₀}` marker sets and `L^{O(1)}` other parameter choices, so the number of tuple pairs is `Y^o(1)` and the `+1` rounding terms are negligible. Use §2's bound on the d,h,t sums. Repeated f's cost one reciprocal f, distinct ones two; their unrestricted harmonic sums are bounded. For the marker sets, over a common ambient pool in `(L^100,L^200]` the sum of the reciprocal of the lcm of two products is bounded by

    ∏_{L^100<r≤L^200, r prime} (1+3/r) ≪ 1.

This also works if a repeated marker requires different roots, since then we may still use the same upper bound. The prime ranges are disjoint apart from d and t, distinguished by class. Thus Cauchy gives at least `Y/l^21` different y before the remaining exclusions.

### 5.3. Guarding the debt

At f the original lift congruence requires `(G/f)=(−T/f)`. For `G≤Y^δ` condition (8) therefore excludes Type II regardless of a. For `max(a₀,v₀)≤Y^δ` it excludes Type I instead: modulo f,

    G a² ≡ x a₀/v₀,

and both `a₀,v₀` divide x and have positive symbol, whereas x has negative symbol.

Here is the useful consequence of (9). For any fixed integer `0<N≤p³`, the number of divisors of N which could be k, or a divisor `≤Y⁴` of x, **as y and all the ancillary parameters vary**, is `Y^o(1)`. Each such candidate has `≤m₀+O_δ(1)` distinct primes, since beyond `Y^δ` only `O_δ(1)` factors fit in `Y⁴`. Both the number of distinct primes in N and their exponents are `O(L)`, and `exp(O_δ((1+m₀) log L))=Y^o(1)`. In particular fixing d,h and such an N divisible by k costs only `Y^o(1)` y, since k determines y. The number of d,h choices is itself `Y^o(1)`.

* In either type the pairs G,u with `Gu≤Y^(1−ε)` cost `Y^(1−ε+o(1))` y by applying this to `N=T+4G u²`. In Type I the same bound holds for triples with `a₀ v₀ z≤Y^(1−ε)`, using `N=v₀+p a₀ z²`: multiply the lift congruence by v, use `4x≡p mod k`, and cancel `(a,v)` since `(k,x)=1`. We use the elementary product count `O(B(1+log B)²)` for ordered triples of product ≤B.
* Discard `y|x`, which forces `y|2ph+1`, costing `Y^o(1)` y.

We discard a further `o(Y/l^22)` y by elementary norm counts. With fixed positive integers A,B and nonzero C of absolute sizes `Y^{O(1)}`, the number of positive integral solutions of `A y²−B z²=C` with coordinates `≤Y^{O(1)}` is `Y^o(1)` uniformly. Factor `(A y)²−AB z²=AC` if AB is square. Otherwise the element `A y+√(AB) z` generates one of at most `τ(|AC|)²` ideals of absolute norm `|AC|` in the real quadratic field by unique ideal factorization. Generators of a given ideal on this positive embedding are separated multiplicatively by at least the golden ratio, since a unit >1 has norm ±1 and integral trace. Thus there are `O(log Y)` per ideal, as in SCALE §4. The number of d,h choices below is `Y^o(1)`; no summation over t,f or markers is needed in this deletion.

* Type I: the condition `j=(1+4G u²)/k≤Y^(1−ε)` is implied by `Gu≤Y^(3/2−ε)`, and also by `G≤Y^δ, a≤Y^.25, z≤y`, since `k≥Y^{2−o(1)}`. We have

      G | pj+1,          j d y² − 8h G u² = 2h−j.

  Indeed `G|p+k`, and `G≤jk≤Y⁴`. By the divisor count above only `Y^o(1)` choices of G are possible for each j. A zero right side would imply `d y²=4G u²`, impossible by parity. Summing the norm bound over G,j costs `≤Y^(1−ε+o(1))` y; u is the second variable, not a parameter summed outside the conic.
* Type II with `z≤y`: multiply the lift congruence by v and cancel p to get `k|v+a z²`, hence `k|v₀+a₀z²` since `(k,x)=1`. Write `v₀+a₀z²=j k` and test `v₀ j≤Y^(1−ε)` (includes the second range of (6) at `z≤y`). Since `a₀|x` this forces `a₀|pj+v₀` and `a₀≤jk≤Y⁴`, again `Y^o(1)` possibilities per pair j,v₀. Then

      j d y² − 2h a₀ z² = 2h v₀−j.

  For nonzero right side this costs `≤Y^(1−ε+o(1))` y by summing over `j,v₀` under their product bound and over the specified `a₀`. Otherwise `d v₀ y²=a₀z²`. Since y is prime and does not divide x, it divides z, so `z=y`, `a₀=d v₀` as claimed.

All costs fit the deletion budget. Subtract also §3's `O((n/l^25)(Y/2^r+√Y l^C+Y l V/n))=o(Y/l^22)` exceptions to get the stated common arrivals. This still does not determine the unrestricted minimum: for example we have not controlled Type II with a large G and large reduced complementary height together. ∎

## 6. The unrestricted debt versus the largest prime of x

In §5 we may require simultaneously, for **every** cheaper lift of either type,

    z · min(Ga, Gv, a₀v₀) > Y^(1−ε).                                 (10)

Indeed the first quantity is the price. For the third, in II, `k|v₀+a₀z²` suffices to do the same deletion as for `v₀+p a₀z²` in I. For the second, multiply the congruence by `4Gv²` to get, after cancelling units (cf. [FREE](../z131/FREE.md) §2),

    k | 4Gv² + (p² or p) z²                       in I or II respectively.

Use the divisor count deduced from (9) in §5.3 on these integers, again `≤p³` when the product `Gv z≤Y^(1−ε)`. As in §5.3 this deletes `≤Y^(1−ε+o(1))` y over all triples, before making the final subtraction. This proves (10) with the §5 count unchanged.

Write `Q=P⁺(x)`, `M=x/Q`. Since `x=Gav` at least one of the three pairwise products is ≤M. Consequently the **unrestricted** minimum at the middle level is at least

    min(y, Y^(1−ε)/M).

If `M≤Y^δ` the pure Type II minimum is **exactly y**. In fact (8) excludes `G≤M` for Type II, so `Q|G` and `av≤M`, in (6). A cheaper Type I lift then necessarily has `Q|a`: if `Q|G` then `av≤M`, while `Q|v` implies `Ga≤M`, both in (6). In particular all these cheaper lifts credit Q. This would not itself pay x, nor give a bank hit at a smaller replacement for y. Even under this hypothesis, Type I debts between `Y^(1−ε)/M` and y remain possible. The sieve concerns primes only through `Y^δ`, not the splitting of the residual factor. We do not supply even one arrival with `M<Y^(1−ε)`, the threshold below which the displayed unrestricted bound exceeds one.

**Assessment.** For a typical integer of this size one expects `M=x^{Θ(1)}` and the bound is vacuous; this is not a distribution theorem for our arrivals. Even `M≤Y` would put a prime Q in a window of length `O(Y³/M)` near `p/(4M)`, since `4MQ=p+k` and `k≤Y³`. These windows for `M≤Y` have total length `p^o(1)`, well below the square-root scale of the GRH prime estimate used here, before imposing the sieved quadratic conditions on y.
