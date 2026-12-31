# COSTS — changing reserve at a tight root

## §0

Result: There is a mixed-reserve exponential-moment test at one prime (§2), but on **any fixed number of initial Jacobi-forced offsets**, X and Y can independently pay or miss as prescribed while **each rational reserve has at most one actual root**. At each X and Y the number of reserve supports for roots other than 1 is `2^{n−1}` for even n and `2^{n−1}−1` for odd n (exponential in the cycle length `n≍_J log Q`, polynomial in Q), all but boundedly many slots have their own singleton equality reserve, even an integral prime, and the available primes generate the full unit group. S misses even with doubled exponents.

Label: PROVED elementary §§1–3 (also Dirichlet for realizing the four-slot example; trial division for the two numerical examples). §§4–6 PROVED rel. Linnik's least-prime bound, Bertrand, Dirichlet, quadratic reciprocity, Pólya–Vinogradov, the classical divisor bound, Bombieri–Vinogradov, Brun–Titchmarsh, Mertens and the fixed-dimensional fundamental lemma and upper sieve, adapting [z84 BUDGET_MULTI A, §§1.1–2](../z84/BUDGET_MULTI.md). The **additional** all-offset prefix in §7 is CONDITIONAL on Dickson. No effective onset or priority claim.

Scope: Actual budgets, including the p-letter in X,S, prime offsets in the unconditional construction; b=1 there. Exclude using a reserve already equal to −1 modulo the offset as a fractional certificate via root 1. The constructed primes have ★ elsewhere. No obstruction to other offsets, or to ES; no payment supply at every prescribed prime.

Review: Cross-lab [Opus](../../data/z135/xreview/REVIEW_COSTS_OPUS.md) `2bd9da7ae`, ACCEPT-WITH-FIXES on `aadbfd87a`. Hand checks §§1–7 including the cycle, carry, sieve setup and switching, and Dickson admissibility. Replayed both §3 examples (SymPy primality, not trial division) and all disjoint digit pairs for §4 at `(q,n)=(31,4),(311,5)`. Did not recheck VEER §6 list exclusion, BUDGET_MULTI §§1.1–2, ★, quantitative Linnik/binning constants or full fundamental-lemma errors; no numeric replay of the asymptotic construction or priority check. Post-review clarifications not separately audited. The §1 four-slot example also has the inverse triple, omitted in the review's list; it does not affect the minimum.

Triage: METHOD-CX / BARRIER-SCOPED.

STATUS delta: none.

**Exit first.** For a prescribed prime `p≡1 (8)` and `R≡3 (4)`, use one face of [z134 VEER §6](../z134/VEER.md):

    X: Z=p(p+R)/4, R<p;     Y: Z=(pR+1)/4;     S: Z=p(R+1)/4, R<p.

Take `b|Z`, `(p,b)=1`, and `W=Z/b`. All ratios are positive rational, `B(a/c)=ac` in lowest terms, `G=(ℤ/R)×`. A **hit** means `w≡−1 mod R`, `B(w)|W`; by the output rule there this gives an actual ES payment crediting b. A violation of (2) below, or the successful cycle alternatives of §3, suffices; no minimum or inherited debt must first be found. What is missing is a reason for such an event on one actual W at the prescribed p. No averaging over p enters §§1–3. The later sieve varies p only to disprove proposed forcing principles.

|Screen|Check|
|---|---|
|F1 odd squares|At a unit odd square, keeping the input as one letter, every available letter has positive Jacobi sign at R (VEER §§4,6); no `M≡−r²` occurs.|
|F2 numerator eight|The slots use division by four; e.g. the constructed X shift `(p+R)/4` and Y budget are odd. No halving at 131,241.|
|F3 composite|The p-letter is not split. No assertion for the composite zeros including 4545.|
|F4 restricted|Neither the mixed test nor the cycle needs ★, López or a single field; no prediction on those lines at 409,2521,3361. The programmed ★ is separate.|

## 1. What a tight price actually says

Take `B(M)D|W` and any nonempty family of representatives `r²≡−M`, `B(r)|D`. Give each prime l of D exactly `d_l=v_l(D)` slots, `N=Ω(D)`. Use `s=ω(R)` or VEER's sharper `1 +` actual binary dimension modulo global sign. Set `a_l(r)=|v_l(r)|`. Under a miss, the minimum over probability laws satisfies

    f = min Σ_l (E a_l)²/d_l  ≥  1/s + (k−1)/N,              (1)
    k = min_r Ω(B(r)).

Here `k≥1`, or M already pays. **Equality at the original 1/s** is possible precisely when the family supplies s distinct singleton slots. Every law attaining it uses only such slots, each with mass `1/s`; different roots charging the same slot may share that mass. Each singleton prime has `d_l=1`.

Indeed, replace each r by any selection of `a_l(r)` of the `d_l` slots for each l. The minimum squared norm of the mean incidence vector over laws on these selections is f: uniformizing within each prime minimizes that norm for fixed root weights. For any law with selection masses `p_v` the squared norm equals the expected intersection size of independent selections. This is at least

    1/s + Σ_v p_v² (|v|−1).

The first term is the probability lower bound for meeting, by the disjoint-clique argument in VEER §6; the second keeps the diagonal excess. The minimizing mean u is nonzero and is a convex combination of vertices in `u·v=||u||²` (one-sided derivatives). By Carathéodory it needs at most N such vertices, proving (1). For equality at `1/s` use the uniformized law itself: all selections have size one on its support. At most s different slots can occur, and equality requires uniform masses on s. Two slots for the same singleton prime would pay by repeating that root. Conversely s singleton slots suffice for equality under the miss.

For example, the two disjoint pairs in VEER §6's strict-loss example have quadratic load 1, but (1) would require at least `1+1/4` on that family: the proof uses only absence of a fitting list of length `s+1`, apart from excluding root 1 and the statement about repeating one root. The correction at `k=2` cannot in general be increased: use three slots of class g of order 10 and a separate reserve of class `g⁻¹` at a prime R. No signed sum of the four logs reaches 5. Each two-slot product is a root, as is the reciprocal of the three-slot product (log `−3`); no singleton is, and the uniform law on the three pairs gives `4/3`. These four prime slots alone can be W in Y: take `R=11`, choose distinct primes in the indicated classes above R, then a sufficiently large `p≡1 mod 840`, `Rp≡−1` modulo their product, by CRT and Dirichlet. Set `b=Z/W`; indeed `(p,b)=1`.

## 2. Pooling different reserves without assuming common prices

Take signed blocks `r_1,…,r_m` and a positive integer E with `E ∏ B(r_i) | W`. Repetitions are legal when separately funded. For each i one may supply any collection of pairs `(M,S)` with

    S ⊆ {1,…,m} ∖ {i},     B(M) | E ∏_{j∈S} B(r_j),     M≡−r_i².

The **same resources** E and later slots can back many different reserves. Let A be the image modulo global sign of the ordinary subset products of all m blocks. Under a miss, in **every ordering** at most `h=⌊log₂ |A|⌋ ≤ ⌊log₂(φ(R)/2)⌋` indices have some supplied S entirely later than themselves.

In fact the subset products on just these indices are distinct modulo sign. Otherwise by cancellation obtain `P=∏ r_j^{δ_j}≡±1`, digits `0,±1` not all zero. Invert so the last nonzero digit i is `+1`. The minus case pays immediately. In the plus case use

    w = r_i²/(M P) ≡ −1.

Only one copy of i remains, and M uses no earlier position or i. Thus the price of this *one* reserve is enough. This is not a claim that one can spend all reserves simultaneously.

**Mixed-reserve exponential-moment test.** For every i with choices, take any probability law on its supplied pairs, with `S_i,S_i′` independent copies of the resulting set. For arbitrary rates `c_i>0` and `c(T)=Σ_{j∈T} c_j`, a miss implies

    Σ_{i with choices} ∫₀^∞ c_i exp(−c_i t) / E exp(t c(S_i ∩ S_i′)) dt ≤ h.       (2)

Order by independent exponential clocks of rates `c_i`. Given time t at i, average `exp(t c(S)) 1[all S later]` over its law. This random variable has mean 1 and second moment the denominator in (2), so Cauchy lower bounds the probability of some usable S by the reciprocal. Sum and apply the ordered bound. In fact optimizing laws and rates recovers the maximum ordered count: take point masses at the desired S and rates decreasing by an arbitrarily large common factor along that order. The realized order has probability tending to one. The point of (2) is a test from overlap data, not a stronger result than exact ordering.

Unlike VEER (8), (2) disperses the **reserves for each root**, not the roots against each reserve. It works even at composite R without a sign-rank loss. It still needs real reserves and enough of them *at one level*. No invocation of subgroup generation to obtain them is justified.

## 3. When tight slots form cycles

Consider disjoint funded blocks as in §2. Draw an arrow `a→b` between two positions if `b≡−a²`. Thus a single later block can serve as reserve. A cycle with n distinct positions yields a payment unless

    n is even,    ord_R(−a) = 2^n−1                               (3)

at its first position. In the exceptional case the signed block products on the cycle cover exactly `H ∖ {−1}`, where `H=⟨−1,−a⟩`. For several disjoint surviving cycles the groups `⟨−a⟩` must form an internal direct product under a miss. In particular at most `dim_F₃ G[3]` such cycles survive; at most one for a prime-power R. A cycle cover in Y at b=1 by the ordinary prime occurrences is impossible under a miss: the full product of each surviving cycle is 1, whereas `Z≡1/4` (at `R=3` even a single surviving cycle is impossible by order).

**Proof.** Write `u=−a`, `d=2^n−1`. The residues are `−u^{2^i}` for `0≤i<n`, with `u^d=1`. Their product is `(−1)^n`; this pays for odd n. For each `0<t<d` take its n-bit digits. Both signs of `u^t` occur as signed products: at a cyclic adjacent low-to-high `1,0` replace those digits by `−1,1`. This preserves t modulo d even across the seam, flipping parity. Thus any order smaller than d pays. At order d the only signed binary sums zero modulo d are the empty sum and all digits `+1` or all `−1`, by strict growth past the sum of the preceding weights. This proves the claimed support and also shows that a nontrivial relation between the odd-order cyclic groups pays by a parity flip on one factor. Each d in (3) is divisible by 3. ∎

**Saturation at a prime-power R.** If every ordinary prime slot of Z (including the p-letter in X) has an arrow to another slot, then under a miss at b=1 they must form a single cycle of type (3). Indeed, select one outgoing arrow per slot. Two distinct predecessors at one target would be disjoint roots against that one reserved target slot and pay by VEER §6. Hence the selected arrows form a permutation, and at most one cycle can survive. In particular full saturation pays in Y. In X it pays unless `p≡2 mod R` and `R≡3 mod 8`: a surviving cycle gives `Z≡1`, thus `p≡±2`. All its entries are Jacobi negative since each is minus an odd-order unit. The minus choice would require `R≡7 mod 8`, where `(p+R)/4` is even and `p/2` pays. The plus choice requires `R≡3 mod 8`.

In an even exceptional cycle alone `|A|=d`, and the ordered count in §2 attains `h=n−1`. If there are extra blocks, any signed product of them taking a **nonidentity** value in H pays using the cycle. No theorem here forces that extra product, or the cycles, from p.

**Sparse actual examples (direct checks).** In Y at `R=211` take the indicated cycle of primes, `F` their product, `Z=FT`. Both inputs are `121 mod 840`.

|p|cycle, in order|T|order of minus the first|`T^{2d} mod 211`|
|---:|---|---:|---:|---:|
|128472498961|911, 997, 1489|5011|7|21|
|1659056154961|61, 4297, 1667, 3779|53|15|199|

All primalities by trial division through the square root (at most 1,288,100); the orders and `4FT=pR+1` are direct. The last column excludes either sign of a nonzero T-digit from H. The first cycle pays by F, the second misses. E.g. the first gives `t=(F+1)/211`, triple `Tt,pZ,Zt`. The next section explains why neither case gives even a nontrivial funded pair.

## 4. A simultaneous sharpness theorem, full b=1 budgets

Fix `J≥1` and independently prescribe hit or miss on **each** of X,Y at each of J positions. For arbitrarily large Q there are arbitrarily large ★-soluble primes `p≡1 mod 840` with the following properties. Among `R≤Q`, `R≡3 mod 4`, the **entire** list with `(p/R)=−1` consists of J primes `q_1<…<q_J` in `[.9Q,Q]`; `q_1` is the least nonresidue at p. At each q:

* S has no −1 even with doubled exponents. The X,Y budgets Z are squarefree and their primes generate the full unit group (even omitting p in X).
* In each of X,Y the ordinary prime occurrences contain a cycle of length `n≍_J log Q`, even for a prescribed miss and odd for a hit. It uses **all but `O_J(1)` occurrences**. Exactly the prescribed hits occur: the only nonempty signed block products of class ±1 are the product F of the cycle and its reciprocal, of class `(−1)^n`. Here and below every prime of Z is a separate block. In particular these hits use the whole cycle, even with p available.
* For each positive rational M there is at most **one** positive rational r with `B(r) B(M)|Z` and `r²≡−M`. Every nonempty proper odd-cardinality subset of the n cycle positions occurs as a reserve support for some such pair. The nontrivial root price `f` of §1 is the number of cyclic runs of that support. Thus VEER (8) holds for every law not using root 1, for every M; there is no nontrivial funded pair even allowing repeats (Z squarefree). This excludes neither the payment itself nor the trivial price violation taking M to be that payment and r=1.
* At each cycle slot `l_i`, taking `M=l_{i+1}`, `D=Z/M`, the **entire** root family is `{l_i}`. Thus the original minimum is exactly 1 for each of n different prime reserves. A nonnegative vector pricing all these constraints simultaneously must have squared cost at least n on Z, since `λ_{l_i}≥1` for every i. The all-ones vector costs only `n+O_J(1)` and covers every nonempty support. Mixing the singleton laws across M instead would give load `1/n` against the full Z, even on a miss.

**Local verification.** The construction below gives the cycles of §3 with `ord_q(−l_0)=d=2^n−1` and the extra property

    no nonzero vector of digits in [−2,2] on the remaining primes
    has product in H=⟨−1,−l_0⟩.                                     (4)

Since the cycle has odd-order parameter d, `|H|=2d`. The signed ±1 assertions follow from §3, and apply to the two examples as well (the quotient by H has odd order, so the single T outside H satisfies (4)).

**All root families by cyclic carries.** For a feasible `(r,M)` the exponents of `r²/M` lie in `[−2,2]`. By (4) and disjointness of r and M they both use only cycle primes. On these put `y_i=2v_{l_i}(r)−v_{l_i}(M)`. Since `l_i≡−u^{2^i}` with u of order d, the equation is exactly

    Σ y_i odd,       Σ 2^i y_i ≡ 0 mod d.

Equivalently for the second condition, `y_i=2z_i−z_{i−1}` for unique integral cyclic carries. Indeed set `z_{n−1}=Σ 2^i y_i / d` and run the recurrence backwards; telescoping gives the same `z_{−1}=z_{n−1}`. Rotating the formula shows `|z_i|≤2`, and equality would require all y equal to 2 or all equal to −2, impossible by parity. Thus the z have digits `0,±1`, with no adjacent opposite signs. Their support has odd size by summation. Shifted forward one position it is exactly the support of M, by reduction modulo two and squarefreeness.

On a proper support each run of z has constant sign, determined by M at the zero just following that run. The r-digits are exactly those signs at the starts of the runs, zero elsewhere. Conversely choose any proper odd support for z and any signs constant within runs. Its y-digits have size at most two and odd sum; assigning the odd digits to `−v(M)` and the nonzero even digits to `2v(r)` gives a legal pair. Full z-support allows only constant ±1, hence `r=1`. This proves uniqueness, the support count and the price formula. For `M=l_{i+1}` the known singleton is therefore the whole family.

## 5. Preparing the simultaneous shifts

Here p will be chosen **last**. Let v be large and even, setting `n=v` for a miss and `n=v+1` for a hit. Write `D_*=(2^v−1)(2^{v+1}−1)`. Choose J primes q in a common `[.9Q,Q]` with

    q≡3 mod 8,     q≡1 mod D_* and mod every odd prime ≤4J+7,
    D_*^4/2 ≤ q ≤ D_*^C,     4^{4d}≢1 mod q for both d.

Indeed take an auxiliary prime B between `D_*^4` and `2D_*^4`. For each of its `(B−1)/2` upper-half classes, CRT with the displayed progressions gives a reduced class modulo `K=B·lcm(8D_*, ∏_{l≤4J+7, l odd prime} l) ≍_J D_*^5`. Just **one** prime per class suffices: Linnik's least-prime bound `≪K^{C₀}` with absolute `C₀` puts distinct primes between `B/2` and `D_*^C`, with C fixed independently of v for all large v at fixed J. At most `O(2^v)` divide either unwanted power difference by its log size. The remaining `≫D_*^4` primes occupy at most `O_J(log D_*)=O_J(v)` bins of ratio `10/9`, so some bin contains at least J primes. This gives the size comparison for n.

At q and on either active face X,Y write `L=(q−1)/(2d)` for the odd index of H, `L≫D_*³`, and use bars for additive notation in `G/H` of order L (a different quotient per face). We have `ord(bar 4)>2`. Prescribe n distinct prime factors `l_i` in the classes `−u^{2^i}` with u of order d. Thus `F=∏ l_i` is a unit of class `(−1)^n`. We will impose one further prime factor P on each face, writing

    ap+c = 4 F P T,        (a,c)=(1,q) in X,  (q,1) in Y.          (5)

Choose the p-digit at each q to be a nonresidue with the following exclusions:

1. Avoid `−R,−1/R` for all `R≡3 mod 4`, `1≤R≤Q`, `q∤R`. Among nonresidues these cost at most `Q/4+O(√q log q)` possibilities together: each list has at most `Q/8+O(√q log q)` nonresidues by Pólya–Vinogradov (invert 4 to sum over an interval). For §4 only the other selected `R=q′` are needed here, to make their forms units at q; the full exclusions are for §7.
2. For `A=(q+1)/4` avoid `p^j z≡−1` for `0<|j|≤2`, `B(z)|A²`. This costs `O(τ(A⁴))=q^{o(1)}` classes. Without p, all primes of A are Jacobi positive by reciprocity, so this gives the S assertion.
3. In the X quotient avoid `(t+e) bar p − e bar 4 = 0` for `|t|,|e|≤2`, not both zero. This costs `O(d)` classes (if `t+e=0` there is no solution).

There is room since `q≥.9Q`. Now choose `bar P` generating the quotient of its face so that

    t bar p + f bar P + e bar T ≠ 0                              (6)

for integer digits `t,f,e∈[−2,2]` not all zero, `t=0` in Y. Indeed `bar T = bar p − bar 4 − bar P` in X and `bar T = − bar 4 − bar P` in Y. If `f=e` the condition holds already; otherwise only `O(1)` choices of `bar P` are forbidden among `φ(L)` generators. Each cycle prime individually generates H. This proves the generation claims and (4) whenever all prime digits within T are constant (in particular, when T is prime).

Take all the prescribed primes `l_i,P` distinct across all faces and q, larger than `2Q²`, using Dirichlet. Choose yet another such prime `π≡3 mod 4`. We impose `p≡−1 mod π`; with `B=2π` the integer `C=(p+1+B)/(4B)` exists since `p≡1 mod 8`. This gives ★ with `u=1`.

## 6. Nonconstant digits in the residuals

This is the rough-cofactor argument of BUDGET_MULTI §1.2 with `m=2J` linear forms, a variable leading coefficient on Y, and exclusion of the **whole subgroup** in (4). Here are details to specify the uniformity and the changes. Denote the equations (5) by `a_i p+c_i = D_i T_i`, `D_i=4F_i P_i`, `1≤i≤m`.

Make a modulus B₀ containing 840, π, all primes through Q, all primes dividing any `a_i c_j−a_j c_i` for `i≠j`, and the squares of all prescribed primes of the `F_i P_i`; take the lcm. Then each prime of B₀ divides every `B₀/D_i`. Choose a unit progression `p≡b₀ mod B₀` satisfying §5, `p≡1 mod 840`, with p a square at all primes through Q except the selected q, and all `T_i` integral and prime to B₀. At each prime `l|F_i P_i` prescribe `a_i p+c_i≡l mod l²`; the size forbids collisions with other forms. At 2 all `a_i p+c_i≡4 mod 8`. At the small odd primes `≤4J+7` take p of class 1. At all other unconstrained primes choose a unit square avoiding the at most m roots, possible by size. At π and the selected q the prescribed choices already work. This gives the claimed least nonresidue and the list through Q: any composite containing a selected q is too large, and use reciprocity at p.

For `X₀≤p<2X₀` take `X₀` arbitrarily large with `B₀≤log X₀`; below write X₀ as X in estimates only. For a sufficiently small fixed `δ=δ(J)>0`, the number of primes in the progression with every `T_i` squarefree and `X^δ`-rough is

    ≫_J U,    U = X/(B₀ (log X)^{m+1}) · (B₀/φ(B₀))^{m+1}.         (7)

Indeed outside B₀ there are m nonzero distinct sieve roots for p, density `m/(l−1)` at l. The fixed-dimensional lower fundamental lemma with level `X^{1/3}` gives (7) by Mertens; the excluded local factors at B₀ give the displayed normalization, uniformly by the `1+O_J(l^{−2})` ratios to `(1−1/l)^m` outside small primes. For squarefree `d′≤X^{1/3}` coprime to B₀ the errors cost at most `m^{ω(d′)}` times the maximum prime-AP error at `B₀d′`. Their sum saves arbitrary log powers by Bombieri–Vinogradov on these distinct moduli and Cauchy, using the trivial AP bound `O(X/d′)` and `Σ m^{2ω(d′)}/d′≪_J(log X)^{O_J(1)}` in the second factor. Repeated prime divisors `l≥X^δ` cost `O_J(X^{1−δ}+√(XB₀))` even over integers, since `T_i≤3XB₀` and l is prime to `a_i`. Each residual has at most `b=⌈2/δ⌉` prime factors.

Fix i and write `T_i=w r` with r its largest prime, w the product of the preceding ones. With w fixed, r is in one unit class modulo `a_i B₀/D_i`, by (5) and the progression for p; w is coprime to that modulus. We have at most

    O_J(U/w)                                                     (8′)

choices of r. Indeed the progression parameter ranges over an interval of length `X/(B₀ w)+O(1)`, at least `≫ X^δ/B₀²` when feasible. The forms `r,p,T_j (j≠i)` in that parameter have slopes `a_i B₀/D_i, w B₀, a_j w B₀/D_j`. The values of the forms are units at primes of B₀; at other primes below `X^η`, `0<η≪_Jδ`, their slopes are units and the `m+1` roots distinct by the determinants in B₀ (the r-root is the i-th root in p). Apply the interval upper sieve at level `X^{δ/3}` with Mertens. Rounding costs `O_J(X^{δ/3}(log X)^{O_J(1)})` by summing root counts, absorbed in (8′).

For a nonconstant digit vector on `T_i` replace `bar r` by `bar T_i − Σ_{l|w} bar l`. A violation of (4), for fixed digits on P and possibly p as well, requires one of the earlier primes to be in at most four classes modulo H once all other earlier classes are fixed: one digit differs from the last by a nonzero integer of magnitude at most four. In `[X^δ,X²]` such a restriction costs harmonic weight `O_J(1/L)` by Brun–Titchmarsh at q and partial summation, since each coset consists of `2d` classes; the other primes have harmonic weight `O_J(1)`. Thus summing (8′), allowing all `O_J(1)` lengths and digit choices, costs `O_J(U/L)` at i. Explicitly, (7) has lower constant `c_J>0` and this last exclusion has upper constant `C_J` per face, both depending only on J (via m and fixed sieve choices δ,η), uniformly in v and in all prescribed primes once `B₀≤log X` and X is sufficiently large. With `L_min` the least index over the m faces, `L_min≫D_*³→∞` as v grows, so the surviving count is at least `(c_J−m C_J/L_min)U≥c_J U/2` for all large v. This proves §4. In particular (8′) is only an upper sieve for *choosing counterfamilies*, not an approximation at prescribed p.

## 7. A longer veto, conditional on Dickson

One can additionally require **every** `R≡3 mod 4` through Q outside the J primes to miss on X,Y,S, even with arbitrary exponents. Keep §5 and the §6 progression. For each of the other R and both `p+R,pR+1`, fix all valuations at primes of B₀ by passing to a further progression with the same prime support. At each place just take a lift avoiding the finitely many exact zeros and retain one extra digit beyond the valuations. None of the selected q can divide these shifts by §5 item 1, and none of the large prescribed primes or π can by size and the chosen digits. Any odd prime of B₀ occurring in such a shift sees p as a square. Divide by the fixed parts, and for the selected shifts keep the `T_i`.

Apply Dickson simultaneously to p and all the resulting residual forms. They have positive slopes, are integral and pairwise nonproportional (the original zeros are `0,−R,−1/R`); all are units at primes of B₀, elsewhere all slopes are units and there are fewer forms than the prime. Thus the system is admissible. For the selected shifts the residuals being prime suffices by (6). For each unselected R every removed odd prime l has `(l/R)=(−R/l)=(p/l)=1` by reciprocity, including the inverse case. A 2 left after division by four requires `R≡7 mod 8`. The total Jacobi sign for each budget is positive by `(p/R)=1`, so the last prime also has positive sign. S needs no residual: p and every factor of `(R+1)/4` have positive sign. This proves the conditional extension.

**Limit.** The obstruction concerns these particular tests, not other methods using the same shifts. Even on this prefix, the odd-cycle hit is a direct output beyond the disjoint-list criterion. The unconditional construction does not control unforced offsets, and neither construction controls all admissible R for a prescribed p. No lower bound on prime-specific dispersion or on the existence of even one cycle has been obtained.
