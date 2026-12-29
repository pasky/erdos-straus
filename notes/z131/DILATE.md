# DILATE — paying the whole denominator from every direct lift

## §0

Result: With `lcm(1,…,A)³|x`, any one lift certifies full-credit lifts of both types with debt `≤k/(A+1)` and specified squarefree parts of their gcds (§1). The full-credit minimum can exceed the unrestricted minimum (5 vs 2 in §1's example). At FLIP arrivals §2 keeps the raw root short and gives exact debts in prescribed intervals and classes at full credit, not a prescribed individual debt.

Label: §1 lemma PROVED, elementary (including Dirichlet approximation); small example CERTIFIED by divisor enumeration with pseudocode, independently replayed. §1 application and §2 PROVED relative to [FLIP](FLIP.md) §§1–6 including its [DENSE](DENSE.md) and Dirichlet GRH inputs (external Lean check reported in [z84 LIT_SCOUT](../z84/LIT_SCOUT.md) §2; unrefereed; deductions not formalized), [COVER](COVER.md) §1, PNT, Mertens, CRT and divisor bound. No effective onset. §3 Assessment.

Inputs: At the review pin FLIP `5adf09fca` was unmerged and its note listed no review. FLIP §§1–5 at `c34429bf1` and §6 at `5adf09fca` have since received Opus reviews (scope and links in FLIP §0, corrected `a1ebe043f`); COVER at `d0f247406` received two Opus reviews (COVER §0, corrected `34d59edc1`). The links here refer to the integrated tree, not the isolated DILATE branch.

Scope: Given a lift at a single level `k<4b`, with `b|x`, `A≥4` and `lcm(1,…,A)³|x`, §1 gives a strict decrease **from b** with credit x, not a proof that a minimizing lift pays b. Does not force a third move, a BIT sign or an ES solution.

Review: Cross-lab [Opus](../../data/z131/xreview/REVIEW_DILATE_OPUS.md) `08de1d34f`, ACCEPT-WITH-FIXES at `2e340c38d`. Hand check of §1 and §2 algebra, spacing adaptation and multiplicity; machine checks of 220 inputs and 1,650 outputs in §1, independent 75721 enumeration through debt 7, 4,754 §2 lifts and 3,796 root correspondences. FLIP §§2–5 and §6's prime-count deletion checked for interfaces only; no reproof of DENSE, COVER §1, the reciprocal arc estimate or analytic inputs, asymptotic-scale computation or priority check. These edits not separately reviewed.

Triage: NULL (partial transfer); §1 example METHOD-CX for automatic retention at a small level (group with FLIP's limit).

STATUS delta: none.

|Screen|Where|
|---|---|
|F1 odd squares|§1 assumes a lift, not its existence; FLIP's rank and DENSE's split prime fail at unit squares.|
|F2 numerator eight|The change of type uses `p≡4x mod k` with 4 a square. No assertion for 131,241.|
|F3 composites|Prime p used for coprimality and the sign supply; no inference at 4545.|
|F4 restricted|Not even an integral triple, much less a restricted one at 409,2521,3361.|

All sampling is auxiliary at a fixed p, including near squares. The counts are of unpaid states. A divisor in the actual tied class would still be needed to finish.

## 1. A safeguard against changing the credited factors

Fix a hard prime p, `0<k<p`, `k≡3 mod 4`, `x=(p+k)/4`. Use [CHARGE](../z129/CHARGE.md) §1: `T=1` (I) or `p` (II), `G|x`, `u>0`, `k|T+4Gu²`, `d=(u,x/G)`, credit `Gd` and debt `h=u/d`. Allow all positive G. Put `e=x/(Gd)`, `α=p/T`. The exact conditions are

    x=Gde,    (e,h)=1,    e+α d h² ≡ 0 mod k.                     (1)

Indeed multiply by e and use `4x≡p`, cancelling units since `(px,k)=1`. Conversely (1) gives the lift `u=dh`. Full credit means `e=1`, so no gcd can change the indicated debt. An arbitrary credit pays all of `b|x` iff `e|x/b`.

**Lemma.** Let `M=lcm(1,…,A)`, `A≥1`, `M³|x`. Given **any** lift (1), and any integer `r≥1` coprime to k, there are full-credit lifts of both types with exact debts

    r | c,     1 ≤ c ≤ r k/(A+1).                                 (2)

For the same type the new gcd `d′` has squarefree part that of de, and for the other type that of G. At least one of the two choices has `d′≤M²√x`. In the same type, writing `de=f z²` with f squarefree, one has `(M/j)c≡ε·z h/e mod k` for some `1≤j≤A` and one `ε∈{±1}` common to all prime powers of k. If `k<4b`, `b|x`, `4r≤A`, either choice pays b with debt `<b`.

**Proof.** Write `de=f z²`, `G=g t²` with f,g squarefree. For the output parameter `α′` use one of the following unit roots, working modulo k:

|`α′`|`F`|`y` such that `1+α′ F y²≡0`|
|---|---|---|
|α|f|`z h/e`|
|1 if α=p|g|`2t d h`|
|p if α=1|g|`h/(2t g e)`|

The first follows from (1), the second is the original Type I congruence, and the third uses `p≡4g t²de`. In all cases `F M²|x`: a prime dividing M to exponent j requires at most `2j+1≤3j`, and `F|x` handles the others. Approximate `y/(r M)` modulo k: among the first `A+1` multiples starting with 0, two consecutive on the circle have gap `≤k/(A+1)`. They are distinct since each `1≤j≤A` divides M and is a unit. Thus for some such j take `0<c₀≤k/(A+1)`, `c₀≡±j y/(r M)`. Take

    c=r c₀,    d′=F(M/j)²,    e′=1,    G′=x/d′,    u′=d′c.

Then `(M/j)c≡±y` at all prime powers with the same sign, proving the lift by (1). Finally `fg≤x`. ∎

Two cases need not spend any debt: if `e|d`, use the same type with `d′=d/e`, `c=h`. In I, if `4d|e`, switch to II with `d′=4Gd²|x`, `c=h`. Both give full credit by (1).

**Application.** Take `w=log log p`, `A=⌊.04w⌋` and `B=M³`. Then `B≤(log p)^.15` by PNT. At the good arrivals of FLIP §6 for this B, `B|b|x`, so the lemma applies to any lift, including a minimizer. FLIP §6's second row already gives the stronger full-credit debt bound `≤5b(log p)^{−γ}` compared with the §1 guarantee `≤4b/(A+1)` at `r=1`. The point of the lemma is that it needs neither GRH nor rank at the given level and tracks the squarefree parts from any input lift. Its debt bound compares to the incoming b, not to the minimizer. The reallocation need not preserve compactness or squarefreeness of G.

**Small example.** At `p=75721≡121 mod 840`, `b=1728=12³`, `V=⌈p/(4b)⌉=11`, `x=bV=19008`, `k=311`, take `A=4`. The unrestricted minimum 2 has just one lift `(d,e,α)=(32,27,p)`, credit 704. Both the least debt paying b and the least debt at full credit are 5. For verification, trial division through 275 proves primality. For `h=1,…,5` enumerate

    for d | x, e | (x/d), α in {1,p}:
        report (d,e,α) if gcd(h,e)=1 and k | e+α d h²

The lists through 4 are empty except for the above triple at 2 and `(8,27,p)` at 4. At 5 the full-credit triple `(2376,1,1)` suffices. This refutes automatic retention just from the small level, incoming divisor and bank, **not** from all the asymptotic hypotheses of FLIP, nor with an actual preceding drop imposed.

## 2. Short raw roots at full credit

At FLIP §6's small level one can use the complementary gcd, not only the complementary coefficient. Set `L=log p`, `X=p^.05`, `𝓜=[L²⁰,exp(L^{1−η})]`. Fix `K>0`, `0<γ<.60 log 2`. With the same parameters as there (η sufficiently small, number of profile blocks sufficiently large), at each sufficiently large hard p, uniformly for `1≤B≤L^.15`, there are `X^{1−o(1)}` distinct good DENSE arrivals `X<b<2X`, `B|b`, `k=4b⌈p/(4b)⌉−p`, `x=(p+k)/4`, with the following simultaneous property.

For `α=1,p`, **any** squarefree product g of the 𝓜-primes of x with `−αg` a square modulo k, `1≤D≤L^K`, `(D,k)=1`, every class v mod D and every open interval in `(0,b)` of length `D k L^{−γ}` (only when the interval fits), one can choose c in the interval in that class with

    k | 1+α g c²,     d=g,     G=x/g,     u=g c,     credit x,    debt c.    (3)

The rank in FLIP §1 gives suitable g for each α, also after any `≤10⁻⁶w` in/out prescriptions. The raw root u is `≤p^{.05+o(1)}`, `Gu²≤p^{1.1+o(1)}`, since at most `100w` primes enter g. The price `Gu=x c` is **unchanged** as a function of c compared with FLIP's full-credit row, whose gcd instead is `x/g`. Not FLIP's separate small-`Gu²` row. In particular use `D=1` and an interval starting at `b L^{−γ}` to get `c≤5b L^{−γ}`. Across these arrivals there are `X^{1−o(1)}` distinct such c for each type.

**Root correspondence.** The g-set in (3) is FLIP §6 row 2's set for the opposite type, `T′=α`. If `c_F²≡−4αg/p² mod k` is that row's root, then `c≡T c_F/(2g) mod k` is a root for (3), and conversely by inversion, since `T=p/α`. This unit multiplier need not be small or the inverse of a small integer, so FLIP's spacing statement does not directly transfer.

**Proof of the spacing adaptation.** By (1) one needs only `c²≡−1/(αg) mod k`. Keep FLIP §6's restriction that `m=⌊ρw⌋` distinct primes of 𝓜 divide k exactly once, `γ/log 2<ρ<.60`, and its weighted supply before imposing spacing. As there, it suffices to discard an arbitrarily high fixed log-power saving in unweighted b, by the second moment of the arrival weight. Write `V=⌈p/(4b)⌉`. For the union bound use disjoint squarefree products `g₁|b,g₂|V` with `g=g₁g₂` and `ω(g)≤100w`, and a product Q of m eligible exact factors of k with `(Q,Dg)=1`. For fixed lists the conditions in the uniform model on `(b/B,V)` modulo `gQ²` have probability at most `1/(gQ)`. Indeed at each prime `l|Q` one must have b a unit, then `V↦4bV−p` is a bijection modulo `l²`. Conditional on those conditions, the nonzero values of `k/l mod l` are independent uniform units. This law transfers with a power-small total error by FLIP §2.1: all moduli, residue counts and list counts are `p^{o(1)}`.

For each `l|Q` the local root `z_l²≡−1/(αg) mod l` can be fixed using the lists alone; absent roots make the assertion vacuous. Conditional on the model requirements, the orientation shifts of `D⁻¹(c−v)/k` (first reduce the numerator mod k) are

    [2 D⁻¹ z_l (k/l)⁻¹]_l / l,

independent and uniform on the nonzero grids. A miss would force failure of the local subset-sum cover in COVER §1, even if all other orientations or the translation were selected using the full data. An interval for c in the class v corresponds to an interval of length `k L^{−γ}` for `(c−v)/D`, so the cover controls all v and intervals together. Its failure probability is `O_J(L^{−J})` for arbitrary fixed J. Sum over D and both types, using `∑1/(gQ)≤∏_{l∈𝓜 prime}(1+3/l)≤L^{3+o(1)}`. This proves the spacing claim.

For a fixed c and α each g leaves k among the divisors of `1+αg c²`; there are `p^{o(1)}` possible g by the size bound and `p^{o(1)}` divisors each. Finally `b|x` leaves `p^{o(1)}` choices per k. This proves the count of distinct c. The same divisor-count observation works for FLIP's other full-credit row using its own root equation. ∎

## 3. Why this does not yet iterate

In II the small-gcd test `k|1+g c²` no longer involves p in the dividend. But `g|x` still depends on k and p. The count at the end of §2 can discard any family of c of size `≤X^{1−δ}` for fixed δ>0; it does **not** handle the log-power exceptional fraction in CORREL §1 (separate pin `032665d07:notes/z131/CORREL.md`, not an input here). Even the `p^{o(1)}` possible g cannot simply be summed against that allowance. I have no proof of a favorable sign at one of these c, or that a transfer once more can reach debt one.
