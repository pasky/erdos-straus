# DUAL — paying both ways, and an inverse corridor with no exits

## §0

Result: At defect five one can pay by odd splits at **both** the signed third-run label and the aligned lift even with `t∤Y` at both; on other soluble primes the whole three-pivot tests miss simultaneously on two growing progressions of labels, on both p-lifts and near the long labels, and these labels cannot break the product-reset trap even at small nonterminal defects.
Label: PROVED (rel. Dirichlet GRH as in [z84 LIT_SCOUT §2](../z84/LIT_SCOUT.md), unrefereed, the standard GRH PNT in progressions, fixed-AP PNT, Mertens, lower linear sieve, divisor bound, reciprocity, [REM](../z121/REM.md) §§1,2,5,7 arithmetic, [ESCAPE](../z121/ESCAPE.md) §2 / [CROSS](../z121/CROSS.md) §2 three-pivot criterion, ESCAPE §8 (9), CROSS §4 spacing argument rederived here; prefix interpretation only rel. REM §1 and [UNWIND](../z120/UNWIND.md) §12).
Scope: Selected signed sites and resets specified in §2. Thin construction `v,t≍X^(1/5000)`, `q≍X^.008`, `H=V^(1/20)`, not typical primes or the `q≍p^.49` regime of REM §2. Asymptotic, no effective onset, numerically vacuous at testable sizes (`H≥2` needs base-two log of X ≥100000; §8 needs `H₀≥16`). The adverse primes have ★ elsewhere. §8 pins both centers at separate primes; §9 adds candidates only. No obstruction to all starts or arbitrary changes of labels, no proof or disproof of ordinary ES.
Review: §§1–9 cross-model [Opus 5.5](../../data/z122/xreview/REVIEW_DUAL_OPUS.md) at `8dfa81fe1`, ACCEPT-WITH-FIXES on `fb324cb9e` (F1–8 addressed). Deductions checked and small deterministic tests replayed; no detailed redo of GRH/sieve bookkeeping and uniformity, §4 and §9 prime supply or §9 list count, no asymptotic replay, dependency reproof or priority check.
Triage: BARRIER-SCOPED (merge into the defect resets line)
STATUS delta: none

|Screen|Check|
|---|---|
|F1 odd squares|The starting Jacobi sign on q is negative, impossible on a unit at an odd square. No exclusion of scaled solutions.|
|F2 C-even / 8|No universal positive assertion. The selected positive examples can even pay eight by halving when all three denominators are even. No transfer at 131 or 241 or to the C-even ★ line.|
|F3 composites|p is prime, in particular a single divisor slot at the additive and static tests. Nothing asserted about strict Type II at 4545.|
|F4 restricted zeros|No claimed supply of ★ or a fixed Type I gcd at any of the controls. The planted ★ uses a separate growing prime, not the inverse argument.|

**Screening.** Averages here *construct bad starts*, not a hit at a prescribed prime. All the indicated moves fail at one and the same p. No parity-to-class inference, pooling of private primes or claim of a positive power-size population of payments. The positive construction in §4 needs actual divisibility by new primes. §8 keeps the same v-support but rules out *every* such split at both centers. It does not dispose of FRONTIER §3 B2.

## 1. What a forced inverse factor buys

Use the notation of [ESCAPE](../z121/ESCAPE.md) §§1,8:

    q=4st−1, Q=4vu−1, b=4vt, w=qu−pt, W=Qs−pv,
    r=qQ−bp=4vw−q, F=4su−p, K=4va−1, e=ra−w.

For `k≡3 mod 4` write `X_k=(p+k)/4, C_k=(k+1)/4, Y_k=(pk+1)/4`. In a **three-pivot test**, ask for any ES completion after `X_k, p C_k, p Y_k`, respectively (these are denominators). For `0<k<p`, p prime `1 mod 4`, the tests are precisely opposite divisor residues modulo k in `p X_k, p C_k, Y_k`, respectively: reduce the two completing denominators by their gcd, or conversely use `jN/A,jN/B` when `AB|N, A+B=jk` for the residual `k/N`. No restriction on the other denominator labels or the factorizations. See also [CROSS](../z121/CROSS.md) §2 and [z88 OVERLAP](../z88/OVERLAP.md) §§4–6.

At `r=5`, `(5,q)=1`, the labels forcing `q|Y_k` are exactly

    5k=cq+b,    c≡1 mod 4,       Y_k=qR,     4·5R=cp+Q.             (1)

Here c need not be positive in general. This follows by reducing `qQ=bp+5` modulo q and using `(b,q)=1`. At `k=K`, `5K=q+4ve`, so `q|Y_K` iff `e≡t mod q` (use `(v,q)=1`). In particular `c=1` gives `e=t`, not necessarily a minimum run. The old pair `X_Q,pY_K` then pays iff `b|Y_K` by ESCAPE §8. The following different test uses *all* inverse splits.

**Private-factor bound.** Suppose `c=1`, q prime, `t∤Y_k`. If there is a payment at `p Y_k`, write `R=DAB` by putting the marked q either outside the opposite pair or on its first member. The exact alternatives are

    A+B≡0 mod k       or       B−bA≡0 mod k.                       (2)

In either alternative the product of **any two** of `D,A,B` is at least `√(k−1)/(2b)`. In particular a prime R cannot pay for `k>4b²+1`. Indeed `4qDAB≡1`, `q≡−b`. In the first case `4bDA²,4bDB²≡1`; neither integer can equal 1, and `A+B≥k`. In the second case `4b²DA²,4DB²≡−1`, and the difference in (2) cannot vanish since `t∤Y_k`. This gives the bound including for AB. The argument does not assume q occurs only once. The second alternative, unlike the pair of ESCAPE §8, can use two odd factors `q,B` (§4). A small fixed cost in the old split need not supply the missing private factor.

## 2. Simultaneous obstruction

**Theorem.** Choose either sign `σ=±1`. There are arbitrarily large primes `p≡1 mod 840` with ★ and the following data. The scale is `X<p≤2X`,

    V=X^(1/5000),    Z=V^40,    H=V^(1/20),    H₀=⌊log log X⌋,
    M=4^J the largest power of four ≤V^(1/10).

There is a signed active site as in REM §1, with distinct primes `V<v≤2V, 2V<t≤4V, Z<q≤2Z`, `r=5`, both q,Q negative at p, `w≡−σ mod 5`. Thus `a_σ=(w+σ)/5` has excess σ. Both `a_t=(w+t)/5` and its reverse `(W+v)/5` are integral as well. The two labels in §§4,8 are `k₁=4va_σ−1=(q+4vσ)/5` and `k₂=4va_t−1=(q+b)/5`. For `σ=−1`, `k₁` uses the floor run, **not** the least activating run. This is the bottom of REM (4), a chain of `J≫log p` literal strict drops at fixed `(q,sw)`; put `v_i=(v+(4^i−1)/3)/4^i`, `0≤i≤J`.

This theorem is existential in `(v,t,q)`: §6.1 bounds the cost of the progression labels on average over v or t. The separate §8 result works per pair with a smaller list. **All three pivots miss** for every positive `k≡3 mod 4` in the following lists. The distance in a congruence means least absolute residue.

* Short: `V≤k≤10ZH`, within H of `−1 mod 4v_i` for **any** i, or of `−1 mod 4t`. Also in that range within H of `s,w` or of any of `0, ±p, ±1/p mod q`.
* Long: within H of `Q,F,5F`; also `k=(Q+h)/5` with `|h|≤10tH` or `|h−b|≤10H`.

In particular the whole `4va−1` line through this cutoff is tested, not just fixed translates of the minimum. The long labels include the reverse runs `(Q+4te′)/5` at either sign for `|e′|≤2H` when integral, and the alignment `(Q+b)/5`. On the short alignment `K=(q+b)/5` we may insist that `t∤Y_K`. This is not a family in which just one restricted I or II decoder is tested.

**Even the small-defect restarts are trapped.** Start at this bottom. Allow the three rows (12) of REM §5 without a height bound, interleaved with any operations preserving the ratio `r/b`. Allow also the full REM (1) reset to any listed k at any positive `R≡1 mod 4`, `R≤H₀`. Finally allow that same full reset at **any divisor of the current diagonal product**, with both input and output defects `≤H₀` and either a negative output diagonal or `2W_new<m` (m the reset diagonal and `W_new` the factor in REM (1)). Then the ratio cannot change and no step reaches 1. For nonincreasing defect from the bottom the condition on output sign or `2W_new` at product divisors is unnecessary. The three-pivot misses are for the fixed lists above; there is no assertion about every new list constructed after a move.

**Proof plan.** We choose v,t before q, but estimate the ordinary, unforced short pivots by summing in the *opposite* order: the small factor pair determines only divisor-many k, each of which determines only divisor-many v or t for each displacement. At forced lifts this argument loses a q. There one must remove the actual q and handle the possible integer equalities in (2) and their variants. The long labels require a different test, including the integer-root case in CROSS §4. Details follow.

## 3. Plant and trap the product

Take a prime `H₀<L≤2H₀`, `L≡3 mod 4` (fixed-AP PNT). Use the following reduced classes:

* `v≡−(M−1)/3 mod M`, `t≡σ mod 4`, `v≡−σ, t≡σ mod 5`. At every odd prime through `H₀` except 5 take `v≡1,t≡−1`; at L take both 1.
* `q≡−1 mod 8Mt`, `q≡−5 mod 4v`, `q≡−4vσ mod 5`.
* `p≡1 mod lcm(1,…,H₀)`, `p≡−1 mod L`, `bp≡−5 mod q`.

The first two lines are simultaneously available by CRT and the GRH PNT in progressions (error `O(√x log²(xm))` for a reduced class of modulus m in a dyadic interval of scale x). There are `≥V^.9/(log X)^C` choices of v and `≥V/(log X)^C` of t for an absolute C; the q modulus is `O(M V²)`. For each such pair **fix just one** q. The `lcm` and the product of primes through `H₀` are polylogarithmic by the ordinary PNT. The common dyadic condition on q is consistent. Write `s=(q+1)/(4t), w=(q+5)/(4v), u=(pt+w)/q`. Here `u` is integral, `w` odd, `vw−st=1`, `M|s`, `2Mw<q`, `w≡−σ mod 5`, and `W=(Q+5)/(4t)≡σ mod 5` since `Q≡−1 mod 5`. REM (2) gives `χ_p(q)=−1` and `χ_p(Q)=−1` follows by `χ_p(5)=1`. REM (4) applies since `p>200 v²q², 5<4w`; its sites have positive exponents and the prefix bounds, and the bottom is at its fixed-product floor by `(w,t)=1`. The independent ★ is `p=L·((p+1)/L)−1`, `L≡3 mod 4`.

**Prime supply per pair.** In this progression require all prime factors of `Q=(bp+5)/q` to exceed `X^.02`. We retain `≫X/(Z(log X)^C)` primes, increasing C if needed. Indeed primes of the fixed p modulus other than q are automatically absent by the chosen digits, and primes of `5b` are absent. Discard `q|Q` separately at cost `O(X/q²+1)`. At every remaining prime through the cutoff one reduced class is forbidden; the linear lower sieve of level `X^.2` has dimension one by Mertens (`1/(ℓ−1)` at the retained odd primes; omitting primes only helps). The GRH errors summed to that level are `O(X^.7 log² X)` by CRT; the main scale is at least the unsieved progression main term divided by `O(log X)`. The argument also works with the extra reduced pins of §4, with the progression modulus replacing q times the small primes and with `q|Q` discarded in the refined progression.

**No divisor of `qQ` is `−1` or `−5 mod 4b`**, after a negligible deletion. Indeed q fails by its classes modulo v,t. So does Q: `Q≡−1 mod v` and `t∤u` since `(t,w)=1`. Neither 1 nor `qQ` is `3 mod 4`. Otherwise some `X^.02<d≤√Q` dividing Q lies in at most eight unit classes modulo `4b`, by removing q if present and taking the complement in Q if needed (`Q mod 4b` is fixed since `p≡1 mod 4`). Each d coprime to the p modulus and `5b` costs `O(X/(q d)+1)` integers. Summing costs

    ≪ (X/q)(X^(−.02)+log X/b)+√(bX),

negligible against the sieve supply. In §4 this calculation uses the refined modulus instead of q in the denominator, since the extra primes do not divide Q.

Now REM §7 (15) prevents the first two rows there from changing `5/b`, and the third row preserves it. While it is unchanged the product is `λqQ`, defect `5λ`, coefficient `bλ`, with integral λ. When `5λ≤H₀`, every divisor m with a prime of `qQ` exceeds `5λ·bλ·(5λ+bλH₀)`, so the three rows exhaust the full reset at m by REM (12). Otherwise `m|λ`, impossible for nonincreasing steps from 5. For `R≤H₀`, `p≡1 mod m` implies `W_new≡−T mod m` with `1≤T≤(m+1)/4`, so `2W_new<m` fails. Both output signs are positive by reciprocity at m and R. It remains to check the listed labels even outside the product; this is done in §§5–7.

## 4. Alternative positive splits at the same small data

**Proposition.** Keep any v,t,q as in §3. With other choices of p in the same progression, the **product and row** trap of §3 still holds, yet both

    k₁=(q+4vσ)/5,            k₂=(q+b)/5

pay by odd inverse splits, with `v|Y_ki, t∤Y_ki` at each. At `k₁` we have `e=σ≠t`, `q∤Y_k₁`; at `k₂` we have `e=t`, `q|Y_k₂`, but the ESCAPE §8 pair still fails. This proposition does **not** impose the extra short- and long-label exclusions of §2.

Indeed impose `p≡1 mod v`, and one nonzero class mod t avoiding both `p k_i≡−1`. Choose distinct primes `Z³<d_i≤2Z³` in the classes `−v mod k₁, −q mod k₂`, respectively (units; GRH PNT as above). Impose `p≡−1/k_i mod d_i`. These new pins are compatible; `d_i∤Q` since `5k_i−b` is nonzero and smaller than `d_i` in absolute value. The p modulus is now `≤X^.06`, so §3's estimates still work, including the separate `q²` cost by CRT. The factors `v,d₁` in the first Y and `q,d₂` in the second are opposite. Neither needs even a single copy of t. These primes d need not come from any of the original labels: the proof uses the freedom to choose p, not a private-factor theorem at a prescribed p.

## 5. All listed small-defect resets, including the static pivot

Return to the **unrefined** p progression of §3. In the rest of the proof we may count integers `X<p≤2X` with just `bp≡−5 mod q`, dropping the polylogarithmic pins and the sieve, to upper-bound failures of our exclusions. A cost per pair `(v,t)` of `(X/Z) V^{−c+o(1)}` with any fixed `c>0` is negligible, also if obtained **on average** over the pairs. The divisor bound on numbers polynomial in X costs `V^{o(1)}`. All labels are `3 mod 4` and in `(1,p)` at the primes of interest. Unsubscripted X and V denote the scales of §2 (not `X_k` or REM's V); capital letters A–D in the long table, (2) and the factorizations of §6 are local, as is c separately at each resonance in §6.2.

At label k a full REM (1) reset asks for

    zz*=(k+1)(k+R)/16,              4z≡−p mod k.                       (3)

Its new ratio is `R/(4z*)`. At `R=1` this also tests exactly the static pivot: a split needs `A+pB≡0`, `C_k=DAB` (without the p factor the sum is too small), so take `z=D A²`; conversely every divisor of `C_k²` is of this shape by valuations.

**Short, `q∤k`.** For each `R≤H₀` a divisor in (3) costs `≪X/(qk)` by CRT. The sum of `1/k` on the short list is `≪V^{−.8+o(1)}`: use `v_i≥V/M`, sum the reciprocal progression bounds `O(1/V+log X/v_i)` with `O(H)` displacements per progression (likewise for t), and add `O(H²)` extra labels `≥V`. Thus no such reset occurs after negligible deletions.

**Short, `k=m q`, `1≤m≤10H`.** In this case `(3)` implies

    4b z=5+i q,             20 z*=b R+j q.

Here `i>0` by parity and `j≥0` by size. At `j=0` the ratio stays `5/b`. Otherwise multiplying gives `ij≪b m²`; on expanding, every term except the coefficient of `q²` is `o(q²)` since `q>Z=V^40`. Hence `ij=5b m²` and comparing the linear terms gives `i=5m` or `5m/R`. Thus `4b` divides `m q+1` or `m q+R`. The former is impossible modulo v (`5m≡1`); the latter forces `R=5m` modulo v and then `t|4m`, impossible.

**Long, all labels.** Write `A k=B p+C` with

|k|A|B|C|
|---|---:|---:|---:|
|`Q+h`|q|b|`5+h q`|
|`(Q+h)/5`|`5q`|b|`5+h q`|
|`F+h`|q|1|`4sw+h q`|
|`5F+h`|q|5|`20sw+h q`|

Here `(A,B)=1`, `|h|≤H` except on the second line, where `|h|≤10tH` or `|h−b|≤10H` and `h≠0` since `Q≡−1 mod 5`. For the last two lines `C≍q²/b`; throughout `0<|C|≤V^82`, `X^.99<k<X` for large X. For **counting** solutions we retain integrality of k, so one may count in the corresponding progression `p mod A` and vary k by B. Equations (3) imply

    4B z=C+i k,              4C z*=B R+j k.

We have `i≥0`; zero would need `4B|C` and `z=C/(4B)`. If `C=5` this is impossible, otherwise `(3)` gives `C|B(k+1)(k+R)`. To bound this last event, put `N=C/(C,B)` for positive C. It requires `d|k+1, N/d|k+R` for some `d|N`. For a given d the larger divisor is at least `√N` and costs `≪(X/q) B/√N+1` choices of p by the k step. This loss is negligible even summed over h and R, since `C≫q` here.

Now `i>0`; `j=0` requires `4C|BR`, possible only at `C=5`, preserving `5/b`. Otherwise `|ij|≪ B|C|` by the product, even at negative C (use `|C|+BR=o(k)`). Expanding and comparing the leading then linear terms, as above, gives `ij=BC`, `i=C` or `C/R`. In particular `C>0`, and `C|B(k+R)` or `C|BR(k+1)`, by integrality of `z*`. When `C≫q` this costs at most `O((X/q) B²R/C+1)` per label and R. At `C=5` we are at Q and need `4b|Q+1` or `4b|Q+R` by integrality of z. Both fail: the latter first forces `R=1` modulo v, and `t∤u`. This finishes the reset assertion of §2 by induction with §3. Since no `R=1` preserves `5/b`, the static pivots all miss.

## 6. The two moving pivots on the short list

In the following bounds a pair of small factors `x,y` is charged its harmonic weight `1/(xy)`. If they satisfy a unit congruence determining either variable given the other up to `V^{o(1)}` possibilities modulo `n≥V` and `max(x,y)≥V^α`, `0<α≤1`, their total weight up to `X²` is `≤V^{−α+o(1)}`. Sum first on the larger in each progression, then on the smaller. We use only linear and quadratic unit equations (`≤2^{ω(n)}` square roots at odd n). This adapts CROSS §3 but also has to treat a **polynomial number** of unforced labels per pair.

Write `Y_k=D A B`. Its test is `A+B≡0 mod k`. Write `X_k=D A B`. Its test is either `A+B≡0` or `A+pB≡0 mod k`, the latter equivalent to `4D B²≡−1`. These statements are at prime p; thereafter we majorize by counting integers satisfying the indicated necessary equations. All factors are units modulo k. When factoring an inventory, hold out the largest of the three letters, say the other two are `x,y`. Each admissible choice of the largest determines p. All ensuing counts in progressions absorb rounding: a feasible upper bound on the largest is `≫(X/q)^{1/3}` (also after removing one forced q), larger than `q k` on the entire short list.

### 6.1 Ordinary labels

For Y assume `q∤Y_k`. The whole Y is fixed and invertible modulo `q k` since p is fixed modulo q, **even if `q|k`**. Thus the largest factor costs `≪X/(q x y)`. In every case the remaining pair satisfies one of

    k|A+B,              k|4D A²+1,              k|4D B²+1,             (4)

using `4DAB≡1`. For X assume `q∤k X_k`. If the largest occurs in the required congruence it costs `≪V^{o(1)}X/(q k x y)` by CRT and the unit root bound. Sum as in §5. Otherwise it costs `≪X/(q x y)` and the remaining pair satisfies one of (4).

For the `O(H²)` extra labels outside the two sets of progressions in §2, (4) requires `max(x,y)≫V^{1/3}`; the harmonic bound suffices. For the progressions themselves **sum first over v or t for fixed x,y**. There are `V^{o(1)}` choices of k by (4). For each displacement `|d|≤H` the integer `k+1−d` is positive. Each of `v_i,t` in its required position divides this integer, hence has only `V^{o(1)}` choices, and each `i,v_i` determines v. Since there are `≫V^.9/(log X)^C` choices of either free prime before this test, the average relative cost is at most `H V^{−.9+o(1)}` including the two harmonic sums. The bound `1/q≤1/Z` permits the previously fixed q to vary throughout this argument. No distribution of divisors of `4D A²+1` inside one class was assumed.

### 6.2 Forced q at the inverse or additive label

There are `O(H)` short labels per resonance `q|Y_k` or `q|X_k`, even taking **all** such labels in the interval. Always `q∤k`. Remove one q and use `D,A,B` for the three factors of the remaining inventory. For Y the largest costs `≪X/(q x y)` since `Y_k/q` is fixed and a unit modulo k; for X this bound follows from size alone. For either inventory we can still use the same harmonic estimate if one of x,y is at least `V^.5`.

In Y, (1) holds with `0<c≪H` since `b<q`; c is odd. The opposite pair is `q^i A,q^j B` with `i,j≥0, i+j≤1`. Thus the two smaller factors obey one of

    q^i A+q^j B≡0,     4q^(1+i−j) D A²+1≡0,     4q^(1+j−i) D B²+1≡0   (mod k).

In X write `b k=c q+5`, `0<c≪bH`, c odd. We have `c≡1 mod v`, `c≡5 mod t`, so `c>V`. The tests on the full X reduce after stripping q to `q^i A+q^j B≡0` or `4q^l D B²+1≡0` with `l=0,1,2` (assign the marked copy according to its factor). If the largest appears in the required test it costs the extra factor `V^{o(1)}/k` by counting that variable in classes modulo k. Otherwise we again have a test on the two small factors.

If both smaller factors are below `V^.5`, substitute `c q≡−b` for Y or `c q≡−5` for X, clearing c by multiplication, never division. All resulting absolute values are below k since `k≫q/b`. A quadratic equation cannot vanish: the only minus sign occurs at power one, requiring an odd c to be a multiple of four. A linear sum can vanish only with one q marked, say on A. It requires `c B=b A` in Y, or `c B=5 A` in X. For Y this needs `v|Y_k` since `c<v`. For X it needs `c/(c,5)|X_k`. Either costs `O((X/q)/V+1)` by CRT, since `c≪bH<q` (in Y, if `v|k` the test is impossible). Delete these p for all such k; at `k=(q+b)/5` also delete `t|Y_k` at the same cost. All remaining cases have harmonic loss `V^{−.5+o(1)}` per label. This treats even a payment which uses other copies of q.

### 6.3 Additive label `k=m q`

Here `m≤10H`. The inventory X is fixed and invertible modulo q; the largest costs `≪X/(q x y)`. Modulo q each of the smaller pairs has one of the conditions

    A+B≡0,   4bD A²≡5,    4bD B²≡5                  (A+B test),
    b A≡5 B, 4b²D A²≡−25, 4D B²≡−1                 (A+pB test),

by `4DAB≡−5/b`. If both factors are below `V^.5` the only possible equality is `b A=5 B`, requiring `v|X_k`. Exclude this by CRT as above. The same harmonic bound now finishes the short labels.

## 7. The two moving pivots on the long list

Use `A k=B p+C` from §5 and delete `p≡1,−q mod v` at cost `O(X/(q v)+1)`. Recall `|C|≤V^82=X^.0164`, `k>X^.99`. We give the moving-coefficient details to distinguish the automatic integer roots from genuine losses.

**Additive, II.** Write `X_k=D x y, x≤y, x+y=l k`. Then

    p=(4D l x−1)k−4D x²,      D l x≤2X_k/k.

Comparing coefficients is exact: the constant difference after clearing B is `O(B(X/k)²+|C|)=o(k)`. Hence `B|A`, possible only for `F+h`, and `C=4D x²`. At h zero this needs `sw|X_F²`, impossible: `X_F=su`, `(s,w)=1`, `(w,u)=1` by `qu=pt+w`, `(w,t)=1` and `w<p`. At nonzero h we need `D x|X_k`, with `D x≥√(C/4)`, `D x|C`. But `(q+1,C)≤b|h|` since `b C=(q+1)(q+5)+b h q`. Thus for each of the divisor-many choices, `D x|X_k` costs `O((X/q) b|h|/√C+1)` using the step `q+1` in `4X_k` as p varies by q. This is negligible.

**Additive, I.** As in ESCAPE §5 let `D D′=X_k²`, `4D≡−1 mod k`. Then

    (j k−1)(i k−C²)=((A+B)k−C)²,
    4D=j k−1,             4 B²D′=i k−C².

Both indices are positive and `ij≪(A+B)²`, so the quadratic coefficients agree by size (`O(V^300)` bounds all coefficients, versus `k>V^4950`). We get a polynomial identity, requiring `j=(A+B)/C` by the root of the first factor. Only `k=Q` remains: the last two C's are too large, and for `C=5+h q, h≠0`, `C|A+B` would imply `C|h b−5A/q`, nonzero and of smaller absolute value. At Q, `j=(q+b)/5` is indeed integral, but `D=b(p+Q)/20` would require `v|X_Q`, or `p≡1 mod v`, deleted above.

**Inverse.** Write `Y_k=D x y`, `x≤y`, `x+y=l k`, and put

    j=(4D x²+1)/k=4D l x−p,       4D x(B j l−A x)=B j²−C j+A.          (5)

These follow by substitution. If the right side vanishes we need `j|A`, `C=Bj+A/j`. For the last two labels `C` is too large. For the first two, reducing modulo q, `j=1,5` cannot work (when divisors), as `5≢b j`. For `q|j`, we must have `A/j=5`, hence `A=5q, j=q, h=b`. This is the reverse alignment `k=(Q+b)/5`. Here `D x²=b(p+q)/20`, so `v|Y_k=Q(p+q)/20`, already excluded by `p≢−q mod v`.

Otherwise for `j≤X^(2/3)` the divisor bound in (5) gives `X^{o(1)}` possibilities for `D,x` per j, determining k and p. For larger j, `D l x≤2Y_k/k≪X` gives `D l²≪X²/(k j−1)≤O(X^.344)`. Use the spacing argument of CROSS §4: for each such `D,l` put `g=B D, n=g l²−A`. Then

    g(y−x)²=n k²+C k−B.

Negative n is impossible. At `n=0` we have divisor-many `D,l` by `B D l²=A`, and `O(1+√(|C|X))` possibilities for `y−x`, each fixing k. At positive n,

    U²−4ng(y−x)²=J′,         U=2n k+C,        J′=C²+4nB≪X^.35.

Here U is positive and in a bounded-ratio interval `[U₀,O(U₀)]` for fixed coefficients. Distinct solutions in `U,y−x` give distinct fractions `(y−x)/U` since `J′>0`. They are separated by `≫U₀^(−2)` and all within `O(J′/U₀²)` of `1/√(4ng)` by the equation. Thus there are `O(1+J′)` possibilities per pair. Summing gives `≪X^.71` for the inverse count per label formula, negligible even after all displacements. This completes the proof of §2. ∎

## 8. Pin even the shared support — smaller short list

**Corollary.** For any of the small data `v,t,q` chosen in §3, there are also p as in §2 with `p≡1 mod 4v`, so that **at both** `k₁,k₂` of §4,

    v|Y_ki,     t∤Y_ki,     no three-pivot completion.

For `σ=1` even `4v|Y_ki` at both, so on the short alignment the ESCAPE §8 divisibility misses only t. Retain the whole conclusion of §2 except that on the short list replace the `4v_i,4t` progressions by just the two H-neighborhoods of `k₁,k₂`. This is a separate choice of p, not asserted simultaneously with the full short list.

Thus the obstruction need not be just the shared-v condition (director communication from EVEN): at `Q=4vu−1`, `K=4va−1`, `v|(QK−1)/4`, so even before using the defect identity that particular pair needs `v|((p−1)/4)²`. Here v already divides `(p−1)/4`.

**Proof.** Pin `p≡1 mod v` in §3. Also delete `p≡5 mod t` and `t|Y_ki`, costing `O(X/(q v t)+1)` per test. Since `k_i≡−1 mod 4v`, the v-divisibility holds; for `σ=1`, `v≡−1 mod 4`, `q≡−1 mod 16`, `t≡1 mod 4` give `k_i≡−1 mod 16`. Here also `p≡1 mod 16` by the lcm pin once `H₀≥16`, as required. The sieve and product proof of §3 apply. In §§5,7 every counting loss remains negligible even multiplied by v: the reduced short list has `O(H²)` elements, all `≫q/b` (at `±p,±1/p mod q` use `bp≡−5` and `5∤b`). The exclusion `p≢−q mod v` is automatic. **Replace** §7's deletion `p≡1 mod v` at the additive Q test: `D=b(p+Q)/20` also needs `t|X_Q`, hence `p≡5 mod t` since `Q≡−5 mod t`.

Here are details for §6, where multiplying the old losses by v would not suffice. For `k=m q` we have `v∤k X_k Y_k` because `1−5m≢0 mod v`. The old largest-factor counts now gain `1/v` by the extra progression: Y is fixed modulo `v q k`, X modulo `v q`. The possible equality `b A=5 B` is automatically excluded. For `q∤k`, strip out **one** v from the inventory exactly when `v|k+1`, in addition to the q when forced. In all cases the largest factor costs `≪X/(q v x y)`:

* For Y, every unremoved prime among q,v supplies its modulus, in addition to k, and each removed one saves its size in the inventory. More explicitly if `P|qv` is the removed product, `Y_k/P` is fixed and invertible modulo `k qv/P` since p is fixed modulo `qv` and `4Y_k=pk+1`.
* For X, similarly use the modulus `qv/P`. If the largest occurs in the required test it saves a further factor `≤V^{o(1)}v/k` by the unit root bound and CRT, allowing `v|k`. All rounding errors are still absorbed by the cube-root size bound.

Otherwise, as in §6, the two smaller factors carry a linear sum or a quadratic `4q^l v^j D A²+1` (or its B version), `0≤l,j≤2`. The sum has the two letters with the marked primes placed once or not at all. An unremoved prime has exponent zero throughout. These unit tests give harmonic loss `V^{−.5+o(1)}` unless both smaller letters are below `V^.5`. In that case the same substitutions as in §6.2 if q was removed give absolute values below k: even the crude bound `O((bH)² V² V^{1.5})` suffices. Quadratic equality is impossible by sign or parity. Linear equality in Y would require `c v^j B=b v^i A` with `0<c≪H`, forcing `t|B`. In X it would require `c v^j B=5 v^i A` with `c>V`, `(c,v)=1`, forcing `c|5A`. Both are impossible by size. This proves the corollary. ∎

## 9. A different direction out of the trap

**Supplement to §2.** One can simultaneously insist that **each** long arm `u,W` has `≥exp(c log p/log log p)` proper divisors d, each `3 mod 4`, negative at p, and prime to the trapped product `bp+5`. Here c is some absolute positive constant. The two arms are coprime (`tW−vu=1`). This is supply of candidates, not an obstruction to the new resets.

Indeed put `U=.005 log V`. Extend the prescriptions `v≡1,t≡−1,p≡1` through the odd primes ≤U except 5 and L, retaining the old classes at those exceptions. Include precision `7²,3²` in these prescriptions. Set `q≡2 mod L`. Split the primes `1 mod 4` through U except 5 into two lists of comparable length. At the first list and at `7²` set `q≡−1`, and at the second and at `3²` set `q≡−1/5`. Thus all first moduli divide u and all second moduli divide W: locally `4q u≡q+1`, `4q W≡−1−5q`. The new v,t,q moduli cost factors at most `V^{.005+o(1)}` each by PNT. The GRH choices in §3 still work, with at least `V^.89` choices for each free prime.

Force `χ_p(s)=χ_p(w)=1` as well. Neither s nor w is divisible by L for L large. At each prime `ℓ>U` dividing `sw`, require p to be a nonzero square avoiding `bp+5≡0 mod ℓ`; at least `ℓ/3` classes remain. These primes are different from q. Their product P is `≤sw`, with `3^{ω(P)}=V^{o(1)}`. Each refined p modulus is `≤X^.03`, so apply §3 per class, with the actual progression modulus in its counting bounds. In addition to `q∤Q` require `q∤u W`; these exclude at most two further lifts mod `q²` since the slopes of `u,W` in the progression `p mod q` are t,v. On summing the disjoint classes the p supply per pair is `≥(X/Z)V^{−.005−o(1)}`. This still dominates §§5–7: the losses there are `≪(X/Z)V^{−.2+o(1)}` on average, even with `V^.89` choices in §6.1 (the `O(H²)` extra labels there cost `V^{.1−1/3+o(1)}` relatively). No change to those tests is needed.

Now `χ_p(u)=−χ_p(w)` and `χ_p(W)=−χ_p(s)`. Also `(u,Q)=1`, `(W,Q)=1` by `Q=4vu−1`, `4tW=Q+5` and `5∤Q`. On each arm choose any negative prime factor. Multiply it if needed by one copy of 7 on u or 3 on W to get class `3 mod 4`; one copy remains unused. Multiply further by any subset product of the corresponding list. The chosen negative prime lies above U, and all added primes have positive sign. The fixed-AP PNT gives the asserted count.

**Gap and bridge.** This is a chosen bottom with growing v,t, **not** known minimal over other diagonals. The positive branch also makes no individual-prime prediction. Use **two new pairs** `(a,c)=(w,t),(5s,v)` with `cp+a=qu,qW`, respectively. For any of these d dividing the corresponding arm, a fresh attempt at (3) uses `4z≡a/c mod d`, since `(t,u)=(v,W)=1`. Neither needs v- or t-support in Y. Alternatively, the sufficient direct cuts are `4ac|d+1` (II) or `4ac|p+d` (I) by the proof of ESCAPE (2). Can one **select** a signed bottom so that a proper divisor of one of `u,W` permits (3) at a lower defect, or one of these cuts? Even for the new candidates just supplied, the congruence and the divisor budget remain tied. No such selection at arbitrary p is proved here.
