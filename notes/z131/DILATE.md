# DILATE — paying the whole denominator from every direct lift

## §0

Result: With `lcm(1,…,A)³|x`, every lift at the small level, including any unexpected minimizer, has a full-credit companion of each type with debt `≤k/(A+1)` (§1). This can cost debt even in the best choice of a companion. At FLIP arrivals, one can also keep the raw root short **and** prescribe the exact debt at full credit (§2).

Label: §1 PROVED, elementary (including Dirichlet approximation); small example by finite enumeration with pseudocode, not independently replayed. §2 PROVED relative to [FLIP](FLIP.md) §§1–3,5–6 at `5adf09fca` including its [DENSE](DENSE.md) and Dirichlet GRH inputs (external Lean check reported in [z84 LIT_SCOUT](../z84/LIT_SCOUT.md) §2; unrefereed; deductions not formalized), [COVER](COVER.md) §1 at `d0f247406`, Mertens, CRT and divisor bound. No effective onset. §3 Assessment.

Scope: At a single level `k<4b`, with the bank below, this gives a strict decrease **from b** with credit x, not a proof that a minimizing lift pays b. Does not force a third move, a BIT sign or an ES solution.

Review: none.

Triage: NULL (partial transfer); §1 example METHOD-CX for automatic retention at a small level.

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

For the same type the new gcd `d′` has squarefree part that of de, and for the other type that of G. In particular with `r=1`, at least one of the two choices has `d′≤M²√x`. In the same type one can preserve the original root orientation up to a common sign under the identification below; this does not just solve the sign equations anew. If `k<4b`, `b|x`, `4r≤A`, either choice pays b with debt `<b`.

**Proof.** Write `de=f z²`, `G=g t²` with f,g squarefree. For the output parameter `α′` use one of the following unit roots, working modulo k:

|`α′`|`F`|`y` such that `1+α′ F y²≡0`|
|---|---|---|
|α|f|`z h/e`|
|1 if α=p|g|`2t d h`|
|p if α=1|g|`h/(2t g e)`|

The first follows from (1), and the last two use `p≡4g t²de`. In all cases `F M²|x`: a prime dividing M to exponent j requires at most `2j+1≤3j`, and `F|x` handles the others. Approximate `y/(r M)` modulo k: among the first `A+1` multiples starting with 0, two consecutive on the circle have gap `≤k/(A+1)`. They are distinct since each `1≤j≤A` divides M and is a unit. Thus for some such j take `0<c₀≤k/(A+1)`, `c₀≡±j y/(r M)`. Take

    c=r c₀,    d′=F(M/j)²,    e′=1,    G′=x/d′,    u′=d′c.

Then `(M/j)c≡±y` at all prime powers with the same sign, proving the lift by (1). Finally `fg≤x`. ∎

Two cases need not spend any debt: if `e|d`, use the same type with `d′=d/e`, `c=h`. In I, if `4d|e`, switch to II with `d′=4Gd²|x`, `c=h`. Both give full credit by (1).

**Application.** Take `w=log log p`, `A=⌊.04w⌋` and `B=M³`. Then `B≤(log p)^.15` by PNT. At the good arrivals of FLIP §6 for this B, the lemma applies even to **every** unrestricted minimizer since `B|b|x`. It compares to the incoming b, not to that minimizer. The reallocation need not preserve compactness or squarefreeness of G.

**Small example.** At `p=75721≡121 mod 840`, `b=1728=12³`, `V=⌈p/(4b)⌉=11`, `x=bV=19008`, `k=311`, take `A=4`. The unrestricted minimum 2 has just one lift `(d,e,α)=(32,27,p)`, credit 704. Both the least debt paying b and the least debt at full credit are 5. For verification, trial division through 275 proves primality. For `h=1,…,5` enumerate

    for d | x, e | (x/d), α in {1,p}:
        report (d,e,α) if gcd(h,e)=1 and k | e+α d h²

The lists through 4 are empty except for the above triple at 2 and `(8,27,p)` at 4. At 5 the full-credit triple `(2376,1,1)` suffices. This refutes automatic retention just from the small level, incoming divisor and bank, **not** from all the asymptotic hypotheses of FLIP, nor with an actual preceding drop imposed.

## 2. Short raw roots at full credit

At FLIP §6's small level one can use the complementary gcd, not only the complementary coefficient. Set `L=log p`, `X=p^.05`, `𝓜=[L²⁰,exp(L^{1−η})]`. Fix `K>0`, `0<γ<.60 log 2`. With the same parameters as there (η sufficiently small, number of profile blocks sufficiently large), at each sufficiently large hard p, uniformly for `1≤B≤L^.15`, there are `X^{1−o(1)}` distinct good DENSE arrivals `X<b<2X`, `B|b`, `k=4b⌈p/(4b)⌉−p`, `x=(p+k)/4`, with the following simultaneous property.

For `α=1,p`, **any** squarefree product g of the 𝓜-primes of x with `−αg` a square modulo k, `1≤D≤L^K`, `(D,k)=1`, every class v mod D and every open interval in `(0,b)` of length `D k L^{−γ}`, one can choose c in the interval in that class with

    k | 1+α g c²,     d=g,     G=x/g,     u=g c,     credit x,    debt c.    (3)

The rank in FLIP §1 gives suitable g for each α, also after any `≤10⁻⁶w` in/out prescriptions. The raw root u is `≤p^{.05+o(1)}`, `Gu²≤p^{1.1+o(1)}`, since at most `100w` primes enter g. The price `Gu=x c` is **unchanged** as a function of c compared with FLIP's full-credit row, whose gcd instead is `x/g`. Not FLIP's separate small-`Gu²` row. In particular use `D=1` and an interval starting at `b L^{−γ}` to get `c≤5b L^{−γ}`. Across these arrivals there are `X^{1−o(1)}` distinct such c for each type.

**Proof of the spacing adaptation.** By (1) one needs only `c²≡−1/(αg) mod k`. Keep FLIP §6's restriction that `m=⌊ρw⌋` distinct primes of 𝓜 divide k exactly once, `γ/log 2<ρ<.60`, and its weighted supply before imposing spacing. As there, it suffices to discard an arbitrarily high fixed log-power saving in unweighted b, by the second moment of the arrival weight. Write `V=⌈p/(4b)⌉`. For the union bound use disjoint squarefree products `g₁|b,g₂|V` with `g=g₁g₂` and `ω(g)≤100w`, and a product Q of m eligible exact factors of k with `(Q,Dg)=1`. For fixed lists the conditions in the uniform model on `(b/B,V)` modulo `gQ²` have probability at most `1/(gQ)`. Indeed at each prime `l|Q` one must have b a unit, then `V↦4bV−p` is a bijection modulo `l²`. Conditional on those conditions, the nonzero values of `k/l mod l` are independent uniform units. This law transfers with a power-small total error by FLIP §2.1: all moduli, residue counts and list counts are `p^{o(1)}`.

For each `l|Q` the local root `z_l²≡−1/(αg) mod l` can be fixed using the lists alone; absent roots make the assertion vacuous. Conditional on the model requirements, the orientation shifts of `D⁻¹(c−v)/k` (first reduce the numerator mod k) are

    [2 D⁻¹ z_l (k/l)⁻¹]_l / l,

independent and uniform on the nonzero grids. A miss would force failure of the local subset-sum cover in COVER §1, even if all other orientations or the translation were selected using the full data. An interval for c in the class v corresponds to an interval of length `k L^{−γ}` for `(c−v)/D`, so the cover controls all v and intervals together. Its failure probability is `O_J(L^{−J})` for arbitrary fixed J. Sum over D and both types, using `∑1/(gQ)≤∏_{l∈𝓜 prime}(1+3/l)≤L^{3+o(1)}`. This proves the spacing claim.

For a fixed c and α each g leaves k among the divisors of `1+αg c²`; there are `p^{o(1)}` possible g by the size bound and `p^{o(1)}` divisors each. Finally `b|x` leaves `p^{o(1)}` choices per k. This proves the count of distinct c. The same divisor-count observation works for FLIP's other full-credit row using its own root equation. ∎

## 3. Why this does not yet iterate

In II the small-gcd test `k|1+g c²` no longer involves p in the dividend. But `g|x` still depends on k and p. The count at the end of §2 can discard any family of c of size `≤X^{1−δ}` for fixed δ>0; it does **not** handle the log-power exceptional fraction in [CORREL](CORREL.md) §1 (`032665d07`). Even the `p^{o(1)}` possible g cannot simply be summed against that allowance. I have no proof of a favorable sign at one of these c, or that a transfer once more can reach debt one.
