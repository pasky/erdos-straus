# DUAL — paying both ways, and an inverse corridor with no exits

## §0

Result (R1): At defect five one can pay by odd splits at **both** the signed third-run label and the aligned lift even with `t∤Y` at both; on other soluble primes the whole three-pivot tests miss simultaneously on two growing progressions of labels, on both p-lifts and near the long labels, and these labels cannot break the product-reset trap even at small nonterminal defects.
Label: PROVED (rel. Dirichlet GRH as in [z84 LIT_SCOUT §2](../z84/LIT_SCOUT.md), unrefereed, the standard GRH PNT in progressions, fixed-AP PNT, Mertens, lower linear sieve, divisor bound, reciprocity, [REM](../z121/REM.md) §§1,2,5,7 arithmetic, [ESCAPE](../z121/ESCAPE.md) §2 / [CROSS](../z121/CROSS.md) §2 three-pivot criterion, ESCAPE §8 (9), CROSS §4 spacing argument rederived here; prefix interpretation only rel. REM §1 and [UNWIND](../z120/UNWIND.md) §12).
Scope: Selected signed sites and resets specified in §2. Thin construction `v,t≍X^(1/5000)`, `q≍X^.008`, `H=V^(1/20)`, not typical primes or the `q≍p^.49` regime of REM §2. Asymptotic, no effective onset, numerically vacuous at testable sizes (`H≥2` needs base-two log of X ≥100000; §8 needs `H₀≥16`). The adverse primes have ★ elsewhere. The §2 trap caps the general product-divisor resets at `H₀=⌊log log X⌋`. With activated rebounds up to `R<√p/4`, that same bottom can instead reach packets on §12's new arms in at most three steps (short leg to a q packet exposing the requested arm, then the target). §8 pins both centers at separate primes; §9 adds candidates only. No obstruction to all starts or arbitrary changes of labels, no proof or disproof of ordinary ES.
Review: §§1–9 cross-model [Opus 5.5](../../data/z122/xreview/REVIEW_DUAL_OPUS.md) at `8dfa81fe1`, ACCEPT-WITH-FIXES on `fb324cb9e` (F1–8 addressed). Deductions checked and small deterministic tests replayed; no detailed redo of GRH/sieve bookkeeping and uniformity, §4 and §9 prime supply or §9 list count, no asymptotic replay, dependency reproof or priority check.
Result (R2): At every sufficiently large hard prime two small signed diagonals, one dividing **neither** new product, can each expose **both** long arms in full by activated product-divisor resets; all signed `3 mod 4` divisors there, including `≥exp(c_ε log p/log log p)` proper divisors above `p^(1−2ε)` (divisor-bound scale `p^{o(1)}`), can communicate with no cost proportional to their size.
Label (R2): PROVED §§10–12 (elementary, geometric interpretation rel. REM §4, prime supply in §12 rel. the same unrefereed Dirichlet GRH, standard GRH PNT with character twist and divisor bound; compare provisional [FREEDOM](FREEDOM.md) §§1–3 `b4b6f095c`, with the bridge rederived below). CERTIFIED §13 example (Python integers and Fraction, independent Opus SymPy replay; no committed script); Assessment §13 Gap.
Scope (R2): The arms are selected anew with `t=v=4`, **not** the odd-t,v §9 arms. Access and exact payment tests, not existence of a payment in the constructed families. The §12 supply is asymptotic and numerically vacuous: even the 64 compulsory tags need `640 log log p≤(ε/2) log p` for `G_i≤P^.5`. §13 is not a census or instance of the asymptotic scales. No ES proof.
Review (R2): §§10–13 cross-model [Opus 5.5](../../data/z122/xreview/REVIEW_DUAL_OPUSC.md) at `c548d525e`, ACCEPT-WITH-FIXES on `b57e75aba` (F1–9 addressed). §§10–12 checked by hand, including the §12 CRT; independent §13 replay, 90,000 small triples for (7), 1,633 in-bound static/additive tests. No end-to-end §12 replay (toy run timed out), detailed GRH uniformity audit, reproof of REM §4 or FREEDOM §2 beyond the short leg, R1 re-audit or priority check.
Triage: BARRIER-SCOPED (R1, merge into the defect resets line); NULL (R2 access lemma, ends at B2; WAVES only)
STATUS delta: none

|Screen|Check|
|---|---|
|F1 odd squares|The starting Jacobi sign on q is negative, impossible on a unit at an odd square. No exclusion of scaled solutions.|
|F2 C-even / 8|No universal positive assertion. The selected positive examples can even pay eight by halving when all three denominators are even. No transfer at 131 or 241 or to the C-even ★ line.|
|F3 composites|p is prime, in particular a single divisor slot at the additive and static tests. Nothing asserted about strict Type II at 4545.|
|F4 restricted zeros|No claimed supply of ★ or a fixed Type I gcd at any of the controls. The planted ★ uses a separate growing prime, not the inverse argument.|
|R2 F1–F2|Negative signed entries are impossible on units at a square. The `c=4` cut in §11 need not have an even multiplier for eight; the transfer alone supplies no hit for 4 or 8, including at 131 or 241.|
|R2 F3–F4|Prime-level activation and a nonprincipal prime character, not a step at 4545. No asserted hit on any line; the example uses a full `c=4` split, not ★ or López.|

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

## 10. R2: a way in from outside the product

Fix a Mordell-hard prime p (`p≡1,121,169,289,361,529 mod 840`), write `χ=(·/p)`. A signed diagonal here is positive, `3 mod 4`, of character −1. A **step** is a REM (1) reset at a signed divisor z of the current diagonal product. In full, its output is

    z=4ST−1,   zI=pT+E,   L=4IB−1,   R=4BE−z=zL−4cp,   c=TB,       (6)

all letters positive integers. Require `R<√p/4` throughout R2 for genuine activation by REM §4. That theorem requires neither least B nor `E<√p/4`; the latter gives extra compulsion. An increase of the defect is allowed. Re-selecting a packet at the current z counts as one step. This is a graph of actual starts, not splicing paths on one return.

**Short leg.** As in [FREEDOM](FREEDOM.md) §2, starting on a signed label a one can reach any prescribed activated packet at a signed z in two steps if `48az≤√p`. Only reachability is needed here, not a sign on the dividends or `R<4z` at the destination. At a take `T=B=1`, `I=⌈p/a⌉+l`, `z≤l<2z`, `4I≡1 mod z`. Then `E=aI−p∈(az,2az)` gives `0<R<8az`, and the product `a(4I−1)` is divisible by z. Now take the requested step. The second activation here is a hypothesis, not a consequence of the size of z.

**Why change the two levels?** At the odd-t,v §9 bottom a very large fresh divisor `m|u` cannot just be placed into a product (6) at small z. Necessarily `m | tR−4cw` and `16c≤(z+1)(z+R)`. If `m>tR+4cw`, equality is impossible by parity. Likewise for `m|W` replace `t,w` by `v,5s`. This suggests making the coefficient of p in **both** inventories divisible by four before controlling their new factors. The gain is not just that equality becomes possible: it can expose the whole product.

**Whole-product lemma.** Let `0<D≡1 mod 4`, `N=4p+D`. Given any signed z, put `g=(z,N)`, `a=z/g`, `n=N/g`. A packet (6) at z with `R=cD` exists exactly when some integer λ satisfies

    λ | (z+1)/4,      4a | λn+1,             aλD < √p/4.             (7)

Take positive λ. Then `T=λ, B=a, I=(λn+1)/(4a), E=(g+λD)/4`; the full product is `aλN`. Indeed `R=cD` requires `zL=cN`, so `a|c`, `L=λn` with `λ=c/a`. Since `(T,a)=1` and `(B,λ)=1`, `B=a` and `T=λ`. Conversely the formulas give (6), including integrality of E from `zI−pT`. Thus one packet exposes **every** divisor of N.

If `m|N` and

    m > √p/4 + D(z+1)(z+√p/4)/16,                                    (8)

(7) is even necessary to expose this particular m at z: `m|R−cD`, so (8) forces equality. Consequently the set of small z exposing any one such m is independent of which large factor is sought. No conditions on the other diagonal or on the prime powers in m have been lost. The two useful entries are:

* `z|N`: take `a=λ=1`. At **any** signed divisor of N this makes the product exactly N with defect D, as long as `D<√p/4`. Thus all signed divisor packets can communicate, with one step back to this product if needed.
* `z∤N`, `(z,N)=1`: it suffices to have `z≡−1 mod 12`, `z|3N+1`, `3zD<√p/4`. Here `a=z, λ=3`. The step uses the factorization of `3N+1` to expose all of **N**, not a common factor. The small signed z need not already occur anywhere in N.

## 11. Two arms, one external entry, and actual payment

At `t=v=4`, choose a signed `q≡15 mod 64` and write

    s=(q+1)/16,    j=qu−4p−s>0,     4|j,       r=16j+1,
    D₀=w=s+j,      D₁=sr=s+(q+1)j,  W=u+j,
    N₀=4p+D₀=qu,   N₁=4p+D₁=qW.                                     (9)

These are precisely §1's site and two fresh arms: `Q=16u−1`, `Q s−4p=W`. Both D's are `1 mod 4`. The q site in (9) is activated if `max(r,D₀)<√p/4`. Assume also `D₁<√p/16`. At q, either product in (9) is a one-step choice by (7). A *single other* signed z prime to both works when

    z≡−1 mod 12,    z|12p+3s+1,    z|j,    3z D₁<√p/4,                (10)

as both `3N_i+1` are then multiples of `4z`. No factorization on one arm is assumed to apply to the other. The two integers `N₁,N₀` differ by `qj`.

From either q or z every signed divisor m of either N admits a step to **any** activated packet there after the one exposure step. In particular at `m≡−1 mod 16`, write `D=D_i, h=N_i/m`. One choice with the stronger compulsion is

    T=4,  I=h,  E=D,   B=⌈m/(4D)⌉,   R=4BD−m∈[1,4D).                (11)

This works without any upper bound on m. Here B is least and there is no further decrease at fixed `(m,SE)` by REM (3), since D is odd. From **any** activated packet at one signed divisor to any such packet at another costs at most three steps: restore the first N there, change at q to the second N if needed, take the target. Restoring N at a large m can use `E=(m+D)/4>√p/4`; this is where REM §4's activation rather than its stronger compulsion matters. This route does not charge `m q` or `m z` against the height budget.

**Which payments really follow?** A factor `m≡−1 mod 16D` of N pays (11), with `D=D_i`, and is automatically signed: if `m=16Dk−1`, `p=4Dkh−(D+h)/4` and `4|D+h` since `mh=4p+D`. The Type II tuple is `(D,h,4,k)` in [Z57_BFII §1](../../Z57_BFII.md), giving denominators `Dhk,4pDk,4phk`; signedness follows from `(p/m)=(−D/m)=−1`. A factor `m≡−p mod 16D` pays I by ESCAPE §1 on `4p+D` (take `X_m,p h X_m/D,h X_m/4`). This split too occurs on an accessible signed packet: `χ(m)=−χ(D)` by `4p≡−D mod m`, `m≡−p mod D` and reciprocity, hence `χ(h)=−1`, `h≡3 mod 4`. At h restore N and the other diagonal is m. The reciprocal-sum identity here only needs the displayed congruence, not `m<p`.

On the large factors of §12 the two cuts even exhaust the **static and additive** payments. More precisely, assume `m≡3 mod 4`, `mh=4p+D`, `D≡1 mod 4`, `D≥5`, and `5(h+4)²D²<m<p`:

* The static test at m holds iff `16D|m+1`. Indeed `x y=((m+1)/4)²`, `4x≡−p mod m` require `16x=D+i m`, `D y=1+l m`. Both indices are positive by parity, size and `D>1`. Thus `il≤D(1+1/m)²<2D`. Multiplying gives `(il−D)m=2D−Dl−i`, whose right side has absolute value at most `2D²+4D<m`. Hence `il=D` and `i+Dl=2D`, so `i=D,l=1`, giving `16D|m+1`, as D odd. The converse was just proved.
* The additive test at m holds iff `16D|p+m`. Put `H=h+4` and use §7 with `A=h,B=4,C=D`. In II write `X_m=dxy`, `x≤y`, `x+y=l m`. Then `d l x≤2X_m/m<H/8`, so `|16d x²−D|<H²/4+D<m`. Comparing `4p=(16d l x−4)m−16d x²=h m−D` forces `4|h`, impossible. In I, `(jm−1)(im−D²)=(H m−D)²`, with positive indices and `ij≤4H²` since `m>2D²`. Thus `(ij−H²)m=jD²+i−2HD` has right side of absolute value `≤4H²D²+4H²+2HD<5H²D²<m`. This gives the polynomial identity, hence `j=H/D`. The required square divisor is `x=(jm−1)/4=4X_m/D`. Integrality and `x|X_m²` give `4D|X_m`, as claimed.

The inverse test at `pY_m` is not decided by this argument. Even in the exact large-factor regime one must not replace the two congruences by character tests.

## 12. Simultaneous construction at a prescribed prime

**Theorem (inputs in §0).** Fix `0<ε<1/100`, put `P=p^ε`, `J=p^(.5−6ε)`. For *each* sufficiently large hard p, prescribe **any** coprime odd `M₀,M₁≥1` with `M₀ M₁≤p^(.5−10ε)`. There are primes `P<q≤2P`, `P^.2<z≤2P^.2`, and a site (9) with `J<j≤2J` satisfying (10), where

    M₀|u,         M₁|W,        (u,W)≤3,       (uW,qQ)=1.

For **each** of `u,W` there are `≥exp(c_ε log p/log log p)` distinct proper signed divisors `m≡15 mod 64` with `m>p^(1−2ε)`. In particular all these genuinely new large factors have both routes of §11, including (11). The two original diagonals q,Q need supply **none** of their prime factors. For these m, (8) holds for every entry `≤2P`; thus in that range §10 classifies *all* one-packet exposures of any of them from any signed entry. The final two tests of §11 apply since `m≤max(u,W)<p`, `h≤5P²`, `D≪p^(.5−5ε)`; in particular `D>h+4` rules out the additive payment on those large m. The many proper divisors are not claimed to pay.

Consequently even across different choices of `M₀,M₁` at this same p the stated signed divisor packets communicate in at most six steps (restore an arm product in one, use the short leg at its q to the next q in two, then use §11; there is slack). Any signed starting label `≤√p/(96P)` has the same access by the short leg. This includes §2's bottom for large p. For prescribed signed `M_i≡3 mod 4`, use the marker itself if desired. Neither a small marker nor splitting a large one into keys is necessary to restore the product from the large marked factors.

**Proof.** Throughout p stays fixed. The standard Dirichlet GRH estimate supplies primes of either sign in a reduced class mod A, `p∤A`, in a dyad of scale Y, with main term `∼Y/(2φ(A) log Y)` and error `O(√Y log²(p A Y))` (use the logarithmic integral for the exact main term). Indeed project by the characters modulo A and by `(1±χ)/2`; all twists are nonprincipal since `p∤A`. Select a negative prime z in `−1 mod 12`, in its band, omitting divisors of `M₀M₁(192p+19)`. These omissions cost `O(log p)` primes.

For q prescribe `15 mod 64`, `64p+q+1≡3 mod 9`, and `3q≡−192p−19 mod z`. These are reduced (modulo 9, `q≡2−p`, a unit since `p≡1 mod 3`), and they imply `3∥4p+s`, `3∤q+1`, `z|12p+3s+1`. At every prime `l≥5` dividing `M₀ M₁` omit the unit classes `−1,−64p−1`. Inclusion-exclusion costs `≤3^{ω(M₀ M₁)}=p^{o(1)}` GRH errors, against a negative-prime main term `P^{.8−o(1)}`: the extra local product is at least `2^{−ω(M₀M₁)}`. Omit primes dividing `M₀ M₁` themselves. We obtain q, with `q+1` prime to both prescribed numbers and `4p+s` prime to their parts away from 3.

For each arm reserve a product `G_i` of distinct prime tags, the two sets disjoint. Use primes between `log^10 p` and `2 log^10 p`, prime to `q z M₀ M₁(q+1)(4p+s)`. For each odd class mod 64 include one prime of each sign, and add `⌊ε log p/(40 log log p)⌋` further primes per arm. The same GRH bound supplies these even after omitting `O(log p)` prime factors. We have `G_i≤P^.5` eventually.

Vary u in `J<q u−4p−s≤2J`. Impose `4z|j`, `M₀ G₀|u`, `M₁ G₁|W` using `W=(q+1)u−4p−s`. This is one progression by CRT, of length in progression indices `≫P^1.8` since its step is `4z M₀ M₁ G₀ G₁`. Exclude `l|u` at all primes `l>3` of `4p+s` other than q. They are prime to the step, including because `z∤4p+s` by (10)'s residue. Inclusion-exclusion leaves a fraction `≥p^{−o(1)}` by the divisor bound on `4p+s`, again with only `p^{o(1)}` rounding errors. Also avoid `q|u W`, at most two classes mod q. This gives `(u,W)≤3` by the displayed formula for W. Further `(u,Q)=1`, and `16W=(q+1)Q−64p` gives `(W,Q)=1` since `Q<p` eventually. All activation bounds follow from the scales (`3zD₁=o(√p)` as well).

On arm `A=u,W` respectively, multiply `A/G_i` by any subset of the extra tags. Use exactly one of the first tags to adjust the product simultaneously to negative sign and `15 mod 64`. Distinct subsets give distinct divisors by cancellation, even at prime powers in A. Many tags remain unused, and `A/G_i≫p/P^1.5`. This proves the theorem. ∎

## 13. A payment after the change, and the missing inference

For a small arithmetic example (not the asymptotic scales), take

    p=295066125481,   q=79, z=11, s=5, j=44, r=705,
    u=14940056987, W=14940057031, D₀=49, D₁=3525.

Here `p≡1 mod 840`; primality follows by the order of 19 using `p−1=8·3·5·7·83·4232159` (trial division of factors and modular exponentiation). Both q,z are negative by reciprocity or Euler's criterion. Start at z with `T=3,B=11,I=80472579917,E=2644`, product `33N₁`, defect 116325. Neither q nor z is needed as a factor of the new markers. Reset at the negative divisor `1487|W` to product `N₁` by (7), at q to `N₀`, then at `m=22068031=u/677` to (11). All defects are below `√p/4`. This m exceeds `40√p` but `m+1=16·49·28148`: the last packet has `I=53483`, `B=112592`, defect **one**, paying with `(49,53483,4,28148)` in the notation of §11. This does not claim that a smaller or unrelated solution was absent.

**Gap (Assessment).** At a single p, failure in the entire connected family would rule out the two cuts on *every* exposed N and all three-pivot completions on its signed diagonals, not just at the small prescribed factors. Yet the very large m all see the same D on their arm. For example their remaining static test needs `16D|m+1`, i.e. for the complementary h the actual divisibility `16D h | 4p+D+h`. Having two different short ways into that product supplies no additional h. The construction forces neither this divisibility nor an exit on the smaller or inverse labels. Changing the marked sets can change both products but does not give a contradiction to simultaneous failure. The point that would need a new argument is the **selection of a paying product**, not an extension of the short-leg diameter.

**R2 ends at B2.** The two §11 cuts require a divisor of `4p+D_i` in `−1` or `−p mod 16D_i` (FRONTIER §3). On §12's selected large factors the additive cut is impossible; the inverse pivot is not decided by this analysis. As a heuristic only, if the large divisors were uniform among units modulo `16D_i`, the static count predicted per arm would be at most `p^{o(1)}/φ(16D_i)`, hence `≤p^{−1/2+6ε+o(1)}` since `D₀≍p^(.5−6ε)` and `D₁≍p^(.5−5ε)`. The ε loss is fixed here. No such distribution or probability bound is proved: the lemma increases reachability, not a demonstrated chance of payment. ES remains open.
