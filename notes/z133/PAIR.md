# PAIR — planting exclusive and common factors at a shared drop

## §0

Result: For every sufficiently large hard prime, §§1–3 supply one c in a short window and prescribed progression giving many strict drops at pairwise distinct levels `k(t)`, all to the same exact minimum debt c, with both old and new minima locked. The exclusive and common factors are automatic from `mAT | p+D c²` with `A|m` and the bank conditions. Separately on HUB-style two-drop arrivals, given odd `R≤L^.001` dividing every chosen label n, §5 prescribes V mod A for `A≤L^.008`, `rad A|R`, not at primes off n. Pigeonholing gives `≥L^.081` different e at one c (with zero digit), or `≫X L^.121` ordered same-c, different-e pairs of the same colour with at most `L^.04` colours.

Label: PROVED rel. Dirichlet GRH (external Lean check reported in [z84 LIT_SCOUT](../z84/LIT_SCOUT.md) §2; unrefereed), the GRH prime-character estimate, CRT, Erdős–Turán, elementary counting and [CHARGE](../z129/CHARGE.md) §3. Uses ideas of CHARGE §§4–5 and [HUB](../z132/HUB.md) §2, not their distribution conclusions. §4 elementary or as there specified. No priority claim or effective onset.

§5 PROVED rel. [HUB](../z132/HUB.md) §§1–5 and their §0 inputs incl. Dirichlet GRH, [CORREL](../z131/CORREL.md) §§1,5 (Hughes [arXiv:2612.15815v1](https://arxiv.org/abs/2612.15815v1) proof internals as adapted there, unrefereed), [COSINE](../z131/COSINE.md) §§3,5, [HARMONIC](../z131/HARMONIC.md) §§2–3, [COVER](../z131/COVER.md) §§1–2 and the changes below. No re-audit of these inputs. The affine-separation addendum also uses [TAIL](../z132/TAIL.md) §7's unconditional sparse-pairs lemma and its classical inputs only.

Result §6: On a subconstruction of §5 no lift at the associated direct level `d c²` in class (8) has debt `y≤X^{1/3−ε}/F₀`, even exposing all n factors and a divisor F₀ of `V/4` with the rest treated as one factor. For zero digit and `F₀=A` this excludes completion (`y=1`), not all `y<c`; `F₀>X^{1/3−ε}` is not addressed. Label: PROVED elementary (including the divisor bound) for the obstruction; for the simultaneous paired supply also relative to §5's inputs including the GRH rank count of [DUAL](../z131/DUAL.md) §3.

Result §7: No positive affine interpolation of the two reciprocal triples in the indicated size range yields an ES solution (all three denominators positive integers), for **any of the six matchings**. Label: PROVED elementary, using only the identities, sizes, primality and distinct squarefree e. None of the planted divisibilities of §§1–5 is used; this does not assess their usefulness.

Scope: Fixed p, new populations. In §§1–3 one strict whole-debt move per branch, large varying landing coefficient, fixed gcd parameter D; §5 has two moves, small varying landing coefficient and varying gcd. Minima per selected level, not over levels. No claim for an arbitrary arrival, of further iteration, or of payment. §6 does not exclude arbitrary V-factors or other levels. §7 does not address signed combinations or nonlinear rules.

Review: Independent hostile cross-lab Opus reviews, each **ACCEPT-WITH-FIXES** on its specified pin. Links resolve on integration.

* [A](../../data/z133/xreview/REVIEW_PAIR_OPUS.md) `91cd84745` checked §§1–4 at `6f78c5f8f` (before the ratio dichotomy), including both lock interfaces, the sampling exponents and Appendix A’s reverse-CRT toys (4 and 8 branches, not a sampling or brute-force minimum test).
* [B](../../data/z133/xreview/REVIEW_PAIR_OPUSB.md) `d4caf61f6` checked the §0 changes, §4 ratio dichotomy and §5 at `a54e7cd00` line by line including the spacing adaptation, thinning and optional affine separation. Replayed constants, 115,180 toy pairs and 237 digit lifts; did not recheck §§1–3.
* [C](../../data/z133/xreview/REVIEW_PAIR_OPUSC.md) `89c0eca04` checked the §0 additions and §6 at `8ae0458d7` line by line including the parity adaptation and §5 interface; replayed 60 toy cases, 208 lifts and 1,115 class memberships, not §§1–5 generally.
* [D](../../data/z133/xreview/REVIEW_PAIR_OPUSD.md) `574a00885` checked the §0 additions, §7 at `62595a48d` and its size inputs, not the proofs of §§1–6. Symbolic checks of all six matchings, small-prime falsifier and 102,400 scaled post-reduction candidates; computed the explicit size margins used below.
* Upstream results taken at their interfaces, no asymptotic-scale or priority check. Post-review edits have not been independently re-audited; second cross-review of §5 owed.

Triage: §§1–5 NULL (pointwise partial transfer). §6 BARRIER-SCOPED (limited use of V at one alternate level; if exported, merge with the existing SCARCITY/divisor-count line of FRONTIER §6). §7 NULL/METHOD-CX (positive interpolation; WAVES only).

STATUS delta: none.

|Screen|Where|
|---|---|
|F1 odd squares|No split launch prime λ of class 3 mod 4 for −p at an odd unit square. In §5 neither HUB’s launch nor CORREL’s required negative bit `(n/p)=−1` is available. The §6 obstruction is elementary at fixed p; its population needs that same launch.|
|F2 numerator eight|The labels `4B−1`, the launch `p+4B²` and in §5 the labels `4H−1`, `4bs−1` are used literally. No even-factor assertion or conclusion for 8 at 131,241.|
|F3 composites|Primality in gcds and nonprincipal twists; no prediction at 4545.|
|F4 restricted|Not even an integral solution, let alone ★, López or II₁ at 409,2521,3361.|

All sampling, also at near squares, fixes p. We generate the paired divisibility by one larger product instead of multiplying two root-location probabilities; this does not establish a lower bound for the final tied divisor. Large counts refer to unpaid levels.

## 1. Interface and arithmetic first

Take p prime in `{1,121,169,289,361,529} mod 840`, D **any fixed odd positive integer**, `L=log p`, `w=log L`, `J=⌊L/(4000w)⌋`, `Z=exp(.005 J)`. At a direct `k≡3 mod 4`, `0<k<p`, `x=(p+k)/4`, minimize debt over both types, all lifts and all credits:

    G|x,   u>0,    k|T₀+4Gu²,   T₀=1 or p,
    d=(u,x/G),   credit Gd,   debt u/d.

In what follows T without a subscript is a bank product, not the type. The construction supplies

    m=p^{.05+o(1)},   Z^−2 m < c < 2 Z^−2 m,
    p+D c²=m T S,     A|m,   A|S,                                      (1)

with A and T chosen as in §2 **before** m and c. Call `t|T` **good** if `e_t=(mt+1)/(4D)` is squarefree; it is integral for all t. More than 90% of these divisors are good simultaneously. For every good t we have a strict transfer, in (credit of the exhibited minimizer, minimum debt) notation,

    (1,B_t) → (B_t,c),        n_t=m t=4B_t−1,   V_t=(T/t) S.             (2)

In particular `B_t/c>Z` eventually. The two Type II levels are

    k₀(t)=(p+4B_t²)/λ,        k(t)=V_t+D c²,       x(t)=B_t V_t.         (3)

Here λ is a common prime `≡3 mod 8` with `L⁸<λ≤2L⁸`, `λ|p+4B_t²`, `(B_t,(λ+1)/4)=1`. Here `B_t=D e_t`; the identities and exhibited lifts in (2)–(4) hold for every `t|T`. Goodness is needed for the new minimum assertion. For a fixed bank one can require **any two specified divisors** among the good t's. This does not mean every pair simultaneously.

**Arithmetic verification.** At the old level use `G=1,u=B_t`; the gcd is one since `λ x₀=p(λ+1)/4+B_t²`. At the new level `n_t V_t=p+D c²` gives `4x(t)=p+k(t)` and

    n_t k(t)=p+4e_t(Dc)².

Use `G=e_t,u=Dc`; the gcd is D by `(c,V_t)=1` from (1). Both k's are `3 mod 4` and in `(0,p)` by size for large p. In [CHARGE](../z129/CHARGE.md) §3 (2) use `(g,U,D_lock,W,R_lock)=(1,B_t,1,B_t,B_t²)` at the old level and `(e_t,Dc,D,c,e_t(Dc)²)` at the new one; `R_lock=Gu²`. Goodness supplies the required squarefree g at the latter. We have `k≥p^{.95−o(1)}`, `x/k≤p^{.05+o(1)}`, `Gu²≤p^{.15+o(1)}`, debts `≤p^{.05+o(1)}` at both levels, so both left sides are `≤p^{.6+o(1)}`. Thus for good t the minima are unrestricted at each level, not over levels. In particular neither direct denominator can be completed. The old minimizer is unique. The old debt itself is exactly the exhibited new credit; CHARGE gives credit `bB_t` with `b|D` for every new minimizer, with uniqueness guaranteed for `D=1`. At fixed c the k's in either column are distinct as t varies.

**Exclusive and shared factors.** The bank T is squarefree and `(m,T)=1`. For any two divisors t and u of T,

    t/(t,u) | gcd(n_t,V_u),       gcd(t/(t,u),n_u)=1,
    A | gcd(n_t,n_u,V_t,V_u),     S | V_t−V_u = k(t)−k(u).

For instance with both `t,rt` dividing T, r a product of bank primes disjoint from t, one has

    V_t=r V_{rt},    n_{rt}=r n_t,    4(x(t)−x(rt))=(r−1)V_{rt},
    B_{rt}−r B_t=(1−r)/4.                                             (4)

Hence one can force an extra factor of V and the difference, not just closeness of labels. The rational identity at a new level is

    4/p = 1/(B_t V_t) + 1/(p B_t) + c²/(p e_t V_t).

The branches differ in both integral slots. No retention is inferred from shared factors.

## 2. Prescriptions and the empirical law

A split prime here means an odd prime off pD with `−pD` square; the launch prime instead splits for `−p`. Choose λ as above with `λ≡1 mod D`. This exists by GRH: project to the fixed progression modulo `8D` and the sign of `−p`; the twists retain ramification at p. Set

    M=8 D² λ rad((λ+1)/4) ∏_{3≤r≤1000, r prime} r.

Prescribe any odd A up to Z supported on split primes, coprime to M. Prescribe any squarefree `T≤Z` supported on split primes `≡1 mod M`, coprime to A. These choices allow `A>Z^.9` and `T` with `h=⌊.005 J/(110w)⌋` primes simultaneously. Indeed one can take for A a split prime in `(Z/2,Z]`, and for T any h distinct split primes in `(L¹⁰⁰,2L¹⁰⁰]` in that class avoiding A. Since `M≪_D L¹⁶`, GRH gives `≫_D L⁸⁴/w` such candidates. The number of branches can thus exceed `exp(.00002 J/w)` eventually. Finally prescribe `1≤R≤Z` coprime to AT and any `v mod R`. We obtain (1) with `c≡v mod R`. All statements for given D are uniform in these choices. They are pointwise for a specified request, not simultaneous for all requests at one m.

Choose a unit class `m mod M` such that `m≡3 mod 8`, `m≡4D−1 mod D²`, `m≡4b−1 mod λ` for a unit root `4b²≡−p mod λ` with `4b≢1 mod λ`, and `m≡1` at every remaining odd prime dividing M. Such a root exists by switching sign, `(D,(λ+1)/4)=1`, and CRT applies, lifting arbitrarily through any unused powers. Since `t≡1 mod M` for all `t|T`, `B_t` is odd, divisible by D, coprime to `(λ+1)/4` and satisfies the launch test. Each `e_t=B_t/D` is coprime to M, including at the primes of D by the congruence modulo D².

Take P a product of J distinct split primes in `(L²⁰,2L²⁰]` avoiding `MATR`, available by GRH; `P=p^{.005+o(1)}`. Put `m=P A q`. Use **uniform counting on split primes** `q∈(Y,2Y]`, `Y=p^.045`, in the single required class modulo M. The sample size is `∼Y/(2φ(M) log Y)`; no conditioning on success at any t. All uses here and below of GRH for prime counts apply the usual prime-character bound `O(√Y log²(pY))` for moduli `≤p²`, by character orthogonality and the sign projection; the error is absolute per class, with a principal main term for ordinary unit classes and no main term for twists ramified at p. The same bound with Y replaced by the corresponding dyad suffices for the earlier prime selections. All congruence moduli used for q are prime to p. We have `(m,T)=1`, `(m,R)=1`. The signs are consistent: `m≡3 mod 4`, `m≡−1 mod D` give `(D/m)=(−m/D)=1`, so splitting forces `(m/p)=−1`. This is already accounted for by the sign projection on q.

**Squarefreeness cost.** For fixed t the probability that `e_t` is not squarefree is at most `.001+o(1)`. For each prime `ℓ≤p^.001` not dividing M, `ℓ²|e_t` is impossible or costs one further unit class on q modulo `ℓ²`. The sum of the relative errors is `≪p^.001 φ(M) L³/√Y=o(1)`; the main terms sum to at most `∑_{j>1000}1/(j(j−1))=.001`. For larger primes use all integers q, costing `O(Y p^−.001 + p^{.025+o(1)})` possibilities since `ℓ≤√e_t≤p^{.025+o(1)}`. This is negligible relative to the sample size. Markov and the union bound show that with probability `>.98`, fewer than 10% of all t fail and neither of two specified t's fails.

## 3. One common root, not two independent root tests

Put `W=m A T=P A² T q`. We need a single solution of `D c²≡−p mod W` in the required interval and progression. All local roots exist by splitting and Hensel. Write `c=v+R z` with `0≤v<R`, `0≤z<W`. Use arbitrary orientations off P (they may depend on q), and independent uniform signs at the J primes of P. For all but `o(1)` of the sampled q, the discrepancy of `z/W` on the circle is `O(exp(−.04 J))`.

Indeed for a frequency `1≤i≤exp(.04 J)` the absolute normalized Fourier coefficient is a product over `r|P` of

    |cos(2π i a_r q⁻¹/r)|,

with `a_r` a nonzero class independent of q, using a local nonzero root for c and dividing by `R (P/r) A² T` modulo r. Here i is the integer frequency and the inverse is modulo r. Translation and orientations off P contribute only a phase. By GRH the distribution of q on the units modulo P has per-class relative error `O(φ(MP)L³/√Y)=p^{−.0175+o(1)}`. Thus the mean of the nonnegative product transfers from uniform units by a factor `1+o(1)`. Under uniform units the factors are independent; at each `r∤i` the second moment is `(r−2)/(2(r−1))≤1/2`. Only `o(J)` primes of P can divide i, by the prime floor. Thus the mean absolute coefficient on q is at most `exp(−(.5 log 2−o(1))J)`. By Markov at `exp(−.10 J)` and a union over i this proves the discrepancy assertion by Erdős–Turán.

The interval for `z/W` giving (1) has length

    m Z^−2/(R W) = Z^−2/(R A T) ≥ exp(−.025 J).

It lies inside `(0,1)` eventually. Consequently at least `2^{J−1} exp(−.025 J)` different c work per retained q, all giving (1) with `A|S`. Intersecting with §2's `>.98` event proves §§1–2. The same prescription holds for each such c and each allowed choice of the fixed local signs. Already `h≥1` in the example requires `J≥22000w`; there is no practical claim about this scale. ∎

## 4. What the pair does not buy

At a common c, write `n_i=4B_i−1`, `B_i=e_i d_i`, `n_i V_i=p+d_i c²`. Any prime r dividing both `n₁` and `V₂` divides `d₁−d₂`: subtract the two identities and use `(r,c)=1`. Thus in the fixed-**coefficient** case `e₁=e₂=e` one has `4e d₂≡4e d₁≡1 mod r`, so **no such prime is exclusive to n₁**. In the fixed-**gcd** case `d₁=d₂=D` the entire family is instead a factorization of one integer `p+D c²`; this change is why (4) works, and why the coefficients are not small. [TAIL](../z132/TAIL.md) §7 does not apply to these `e_i=p^{.05+o(1)}`.

In fact, write `m=(n₁,n₂)`, `n_i=m t_i`. We have `m | d₁−d₂` and `m | e₁−e₂` by the same subtraction and the unit congruences `4e_i d_i≡1 mod m`. If both differences are nonzero then `m≤t₁t₂`. To see it, the larger d and the larger e each exceed m. The smaller d times the smaller e is at least `m/4` by the **cross** congruence `4e_i d_j≡1 mod m` (this product times four is greater than one). Thus `m³/4≤e₁d₁e₂d₂=(n₁+1)(n₂+1)/16≤m²t₁t₂/4`. Thus `t₁t₂<m` forces `d₁=d₂` or `e₁=e₂`; if both hold the arrivals coincide.

At `D≡3 mod 4` and c odd the tempting new direct level `D c²` gives `x′=(p+D c²)/4=m T (S/4)`. Since `2mT<D c²` eventually, **no** ratio of divisors of the planted `mT` alone is `−1 mod D c²`: their sum is too small. The factor `S/4`, the p factor, or another level cannot be dismissed this way. No payment rule using them has been forced.

## 5. Small coefficients: cofactor digits on the actual two-drop population

Here **reset** the letters of §§1–3. Use HUB §1's first step and a variant of its §5 second step. In particular keep `L=log p`, `w=log L`, `X=p^.05`; now H is the first debt. Let

    Y=X L^−.001,     σ=.353,     ρ=.525,     γ=.363,    τ=1−10^−7.

Fix any odd integer `1≤R≤L^.001` and integer `1≤A≤L^.008` with `rad A | R`. For each such choice there are **at least `X L^.08` distinct pairs `(c,e)`** with `Y<c<2Y`, e squarefree with `exp(w^{3/2})≤e≤exp(100w L^τ)`, on strict transfers with (credit, minimum debt)

    (1,H) → (H,b) → (bs,c),    H>4 L^.47 b,     X<b<2X,
    L^σ/2<s≤L^σ,    B=bs=e d,   e|b,   n=4B−1,   n V=p+d c²,
    R|n,            V≡a mod A,   k=V+d c²,   x=B V.                       (5)

The last step is Type II with coefficient e, root `dc` and quotient one. The residue a can be **any function of the selected data through `(b,s,e)`**, including the previous lifts, before picking c. For example `a=0` gives `A|V`; `a=(K+p)/(4B) mod A` gives `k≡K mod A` since `4B=n+1` is a unit. Thus direct and complementary labels can both be divisible by the same prescribed R by taking `A=R,K=0`. These are alternatives, not simultaneous congruences.

**Pair consequence.** With `a=0` some one c supports `≥L^.081` different e's with all `n_i` divisible by R and all `V_i` divisible by A. In fact `R A | d_i−d_j` across these arrivals since `(c,R A)=1`, by subtracting `n_i V_i=p+d_i c²`. This factor just restates the prescribed digit as `d_i≡−p c⁻² mod R A`, not a further distribution result. More generally keep one representative per `(c,e)` in (5) for any a. Even after an arbitrary coloring of the representatives with at most `L^.04` colors (e.g. by a tuple of residues, or by location in a partition), there are `≫X L^.121` ordered pairs of different e at the same c with the same color. Indeed the count including the diagonal is at least the squared population divided by `Y L^.04` up to `1+o(1)`, by Cauchy, and the diagonal is negligible. For the uncolored conclusion one may take exactly `⌈X L^.08⌉` distinct pairs and use that `(Y,2Y)` contains at most `Y+1` integers; for literal `≥L^.081` use the slack in the proof below.

**Arithmetic of the extra digit.** Given the parameters through e, the usual second landing requires `n|c²+4pe`, equivalently `n|p+d c²`. Instead solve

    p+d c² ≡ n a mod n A.                                              (6)

Every root modulo n extends: at a prime dividing A we have `r|n`, `r` odd, and `r∤p d c`, so the derivative `2dc` is a unit. Conversely (6) gives precisely (5)'s digit of V. The direct level and unrestricted lock are unchanged: `n k=p+4e d² c²`, `(V,c)=1`, `k≡3 mod 4`, `k=p^{.95+o(1)}`, `x/k≤p^{.05+o(1)}`, `e d² c²≤p^{.2+o(1)}`. Use CHARGE §3 as in §1 (now the larger left side is `≤p^{.7+o(1)}`). Only the new level is being computed from c; no denominator sharing is asserted.

**Fixed-p supply and losses.** In HUB §1 take its progression modulus `R`, `b≡1 mod R`, `Z=L^.47` in its notation (`R Z≤L^.471`). We have `≥X L^−.131` first landings even after deleting `O(L^−.13)` mass in the normalized progression measure. In particular deleting `o(X L^−.131)` integers b on the **whole interval** is safe. Use only the s in (5) with `4s≡1 mod R`, a set of size `J_s ≍ L^σ/R≥const·L^.352`. It is fixed before sampling b. Every b on the progression has `R|n` for those s.

Apply CORREL §1 at its `A=B=1` on **all** b, with this multiplier set. Use exactly HUB §5's Boolean test: for `M′=[L²⁰,exp(L^τ)]` require `⌊ρw⌋−K` prime hits in `P₀∩M′` and none in `P₀∖M′`, K the number of CORREL's marked bands. Its independent probability is `L^{−D_τ(ρ)−(1−τ)+o(1)}`, with `D_t(z)=t−z+z log(z/t)` and `D_τ(ρ)<.136713`. Thus off `O(X L^−.215)` b there are `≥2 J_s L^−.137` s giving the negative bit and the stated `⌊ρw⌋` medium primes of n. The square, total-ω and b-column deletions of HUB §5 are unchanged by restricting the s-list. In detail the discarded proportions are `O(L^−18)`, `O(L^−2)` and `O(L^−.133)` respectively. We also discard `ω_{M′}(b)>100w` at negligible cost by the unordered list count. At fixed s and `z=ω_{M′}(b)/w≤100`, failure to span the valuation-parity hyperplane costs at most

    L^{−D_τ(z)−D_τ(ρ)−(z−ρ) log 2+(1−τ)+o(1)}

on all b with that profile by HUB §5 (COSINE §5's unweighted form of its (6), without F-list). Summing over `O(w)` z and just these `J_s` multipliers, then dividing by `J_s L^−.137`, costs `O(L^−.135)` since `D_τ(z)+z log 2≥τ/2`. These absolute whole-interval counts also bound the bad b on the progression, without conditioning the estimates on its forced primes (`ω(R)=o(w)`); all fit the deletion allowance.

As in HUB, with `ω_{M′}(b)>.53w`, `ω(n)≤.526w` and full rank, at least `2^{.004w}` squarefree products e of these primes of b make `−4pe` a square mod n. Rank-nullity applies to all prime divisors of n by the negative bit and reciprocity. At most `L^{o(1)}` products are below `exp(w^{3/2})` (they have `≤√w/20` factors). The upper bound on e follows from the 100w cutoff. Choose one suitable e per surviving `(b,s)`.

**Spacing with (6).** COVER §2's conclusion for modulo n alone does not impose (6). Use its proof with the same medium-prime switches, now normalizing c by `n A`. At each of the `⌊ρw⌋` exponent-one primes r selected from M′, `r∤A`, and the two roots are still exactly the opposite roots of `−4pe` since `4ed=n+1`. The switches are COVER (2) with the multiplier `A⁻¹ mod r`, well-defined there even if `(A,n)>1`. The conditional digits `n/r mod r` in the proof are independent uniform units. This multiplier simply permutes them. All the off-list choices, including the lifts at primes dividing A, change only the translation. More explicitly, on the whole b interval the bad-switch cost for fixed s, e and list product F is `O_C(X L^−C/(eF))` plus summable `p^{o(1)}` rounding, by COVER §1 and CRT modulo `e F²` with the same restrictions `e|b`, `F|n`, `r∤n/r` for `r|F`. There is **no** need to impose `R|n` in this upper bound. Summing over lists, e and s costs only fixed log powers (`∑1/(eF)≪L²`); all lists have `O(w)` primes, so products, class counts and total rounding are `p^{o(1)}`. Hence a further `O(X L^−30)` deletion suffices, uniformly in the chosen digits, even if a depends on e. Every compatible set of off-list roots for (6) now gives a c in the desired interval since

    n A L^−γ ≤ 8X L^{.353+.008−.363} < Y.

**Thinning.** There are `≫X L^.084` retained `(b,s)` from `X L^−.131 · J_s L^−.137`. Choose one such c at each, then apply HARMONIC §§2–3 exactly as in HUB §5. For clarity, its triple count `≪X L^{12} e^{−4/3}` still holds with our Y: the lcm of three small parts is `≤X^.3<Y`, `n≤8XL`, `ω(n)≤2w`, `n|c²+4pe≤X²²`, and at fixed `(c,e)` and large part all small parts are in one unit class modulo e since `e|b`. The exceptional n in HARMONIC (4) cost `O(X L^−19)` allowing L choices of s per n. Otherwise the choices of large part at fixed `(c,e)` and of s at fixed n are each `L^{o(1)}`. Deleting groups with three or more small parts costs `O(X L^−19)` after summing the triple bound over `e≥exp(w^{3/2})` with these multiplicities. Thus there are `≥X L^.083` distinct `(c,e)` eventually, more than required. This is not a bound for distinct c. ∎

**Affine separation (optional).** We may even discard all b incident to different-e, same-c collisions with `|a₀ n′−b₀ n|≤X^{10^−11}`, `1≤a₀,b₀≤X^{10^−11}`. TAIL §7's sparse-pairs lemma applies with both debts equal (`A=B=1,c₀=0` there), squarefree corrections up to `exp(100w L^τ)=X^{o(1)}` and both labels in its range. Each label leaves at most L choices of b. Thus the loss is power-small even allowing another L for all multipliers at a removed b. In particular the shared-digit construction need not depend on nearly proportional labels. This also separates §5 from (4): in that formula a common giant part was the point.

## 6. Even all n factors and the extra digits of V can be insufficient

The identity `n V=p+d c²` suggests a **different** direct denominator, not either old slot:

    k′=d c²,        x′=n (V/4),                                        (7)

when `d≡3 mod 4` and c odd. This is in range by §5's sizes. Since `(x′,c)=1`, it cannot credit c; it would need to give an independent payment or some other useful small debt. Taking `a=0` in §5 exposes the prescribed factor A of `V/4`. Here we even allow **any** divisor to be exposed after seeing the entire population. The obstruction below applies to each member separately, whatever other members are used to choose the divisor.

**Theorem.** Fix `0<ε<1/3`. We may require in §5 that `d≡3 mod 4`, c odd and the following obstruction holds at (7). For **any** direct lift of either type there, write `x′=G D′ V′, u=D′ y, D′=(u,x′/G)` so the debt is y. For **any** factorization

    V/4=F₀ W,    D′/V′=(U/T_n) (a₁/a₂) W^β,     U T_n | n,   a₁ a₂ | F₀,
    β∈{−1,0,1},   U,T_n,a₁,a₂ positive integers,                         (8)

one necessarily has `F₀ y > X^{1/3−ε}`. In particular with `a=0` and `F₀=A`, no lift in class (8) has debt `y≤X^{1/3−ε}/A`, excluding completion (`y=1`) there. Neither disjointness of factors nor use of the whole signed budget is required. This says nothing against debts `X^{1/3−ε}/F₀<y<c` even in class (8), and it does not address `F₀>X^{1/3−ε}`. It is not a lower bound for the unrestricted minimum at (7).

**Why this tests payment.** For Type II the necessary condition is `k′|V′+D′ y²`, and for Type I it is `k′|V′+pD′ y²` by `p≡4x′ mod k′`. Use exponent `j=0,1` respectively, so

    p^j y² (D′/V′) ≡ −1 mod k′.                                       (9)

At y one these orientations include both forms of the divisor criterion (see [SCARCITY](../z128/SCARCITY.md) §1): two divisors of `px′` have opposite residues, and after cancellation and inversion if needed the ratio is `p^j D′/V′`, `D′V′|x′`. Conversely one can take `G=x′/(D′ V′), u=D′`. Thus testing (8)–(9) at y one excludes the entire indicated payment menu.

**Pointwise count.** Use only the numerical ranges of §5 and (7), at fixed p. Write `H₁=X^{1/3−ε}`. All factors of `4x′` and p are units mod `k′`, and

    W≡p/(4 n F₀) mod k′.

Putting `ι=j+β`, (8)–(9) imply

    p^ι y² (U/T_n) (a₁/a₂) (4 n F₀)^(−β) ≡ −1 mod k′.                 (10)

If `ι=0`, clearing denominators gives a positive sum `≤8 y² n² F₀²` (each term is at most `4 y² n² F₀²`), smaller than `k′=X^{3+o(1)}` since `n=X^{1+o(1)}` and `F₀ y≤H₁`. This case requires no deletion. Here and below `e=X^{o(1)}` is uniform by the explicit upper bound in §5.

For `ι≠0` put `P₊=p^{max(ι,0)}`, `P₋=p^{max(−ι,0)}`. Write `y² (a₁/a₂) (4F₀)^(−β)=σ₁/σ₂`, with `σ_i≤4y²F₀²` and denominators from the displayed expression. Modulo d we have `n≡−1`, hence

    d | (−1)^β P₊ σ₁ U + P₋ σ₂ T_n.

Write `n=U T_n Q`. The product of the two smallest of `U,T_n,Q` is at most `n^{2/3}`. Whichever two they are, they suffice to put d on a divisor list. With `U,T_n` use the last display. With `U,Q` multiply it by `UQ` to get

    d | (−1)^β P₊ σ₁ U² Q − P₋ σ₂.

With `T_n,Q` multiply by `T_n Q` to get

    d | −(−1)^β P₊ σ₁ + P₋ σ₂ T_n² Q.

All three tested integers are nonzero: one term contains a positive power of p and the other is nonzero of magnitude at most `4H₁² n²<p=X²⁰`. Their sizes are polynomial in X.

The two small factors have at most `X^{2/3+o(1)}` possible ordered values by the divisor-sum bound. Count all `F₀,y` with `F₀ y≤H₁` at cost `H₁ X^{o(1)}` including `a₁,a₂` by the divisor bound. The resulting list of at most `X^{1−ε+o(1)}` possible d is independent of c. For each d, `bs=e d` in §5, so there are only `X^{o(1)}` choices of `(b,s,e)` by the size of e and the multiplier bound. This costs a power-small number of the selected branches before thinning (one c per triple), not just of the d's.

This is the divisor-count mechanism of SCARCITY §1: the count uses `n≡−1 mod d`, sizes and the divisor bound, not the pairing or prescribed digits. The exponent `1/3` comes from enumerating the two smallest of `U,T_n,Q`, not from a proposed threshold for success.

**Supplying the parity tests simultaneously.** To constrain b and s to be odd in §5, take `b≡1 mod 2R` at launch, and only odd s with `4s≡1 mod R`. This is within HUB's allowance `2R L^.47≤L^.472` eventually, with constant-factor changes only. Use `c=1+2z` for (6) and run the same switch proof on `z/(nA)` instead; every switch is multiplied by `2⁻¹ mod r`, and the normalized interval loses only a factor two. It remains to choose e of the right class mod 4 so `d=bs/e≡3 mod 4`.

Append to the rank matrix the row `χ₄(r)=(−1/r)` at the primes r of the b-list. We need the original hyperplane times this free bit. If the original rank succeeds but this extension fails, some product of original rows equals the new one. As in DUAL §3 (4) let f be the smaller of the selected squarefree divisor and its complement in n; `1≤f≤√n` and `χ₄(r)(r/f)=1` on every b column since `(r/n)=1`. Now f **may be a square**, including 1, but the character `χ₄(·)(·/f)` is nonprincipal for every odd f by CRT. Its modulus `4f` is in the same GRH range.

For precision, at fixed s the extra bad proportion has the same upper bound as the rank display in §5. For `k_b=z w` b-hits, `m₀=⌊ρw⌋` n-hits, `j₀=ω_{M′}(f)≤m₀`, count `f|n` (cost `1/f`, impossible unless `(f,4s)=1`) and lists off f. The b-hit harmonic mass allowed is `τw/2+o(w)` by GRH partial summation from `L²⁰`; that for n is `τw+o(w)`. The union forbidden off the lists and f has mass `2τw+o(w)` since *all* unlisted b-hits are forbidden, including negative signs. Thus the upper count in DUAL §3 (5) with no deletions and no F-list is

    f⁻¹ L^{−2τ+o(1)} (τ w/2)^{k_b}/k_b! · (τ w)^{m₀−j₀}/(m₀−j₀)!

plus summable power-small errors. Indeed the b and n hit classes are disjoint, the no-hit Bonferroni truncation there at the next even order after `10⁴ w` costs `o(L^−100)` relative to the no-hit product, and summing all CRT rounding costs `X^{−1/2+o(1)}` normalized since `f≤√(8XL)` and all other lists involve only `O(w)` primes `≤exp(L^τ)`. Summing `1/f` at fixed `j₀` costs `≤L^{1−τ+o(1)}(τw)^{j₀}/j₀!` by the same Euler product even allowing squares. Convolution over `j₀` gives the factor `2^{m₀}` as before. Stirling yields §5's bound, so the extra rank deletion fits. Prescribing the extra bit halves the available solutions for e, still enough to select a large one. This proves the claimed supply. ∎

Even at the prescribed powers of a small prime one may choose the further V digits to expose a factor. This is much weaker than splitting enough of `V/4=p^{.95+o(1)}` in (8). No exclusion of an adaptive **larger** piece, let alone all transfers out of a collision, is inferred.

## 7. No ES solution by positive interpolation at these sizes, even rematching all three terms

Take two branches at a common c in either one of the families §§1–3 or §5, **with different e's**. Put `X=p^.05` in both cases. In local notation write

    Y_i=d_i c²,     B_i=e_i d_i,       n_i=4B_i−1,
    n_i V_i=p+Y_i,   x_i=B_i V_i,      i=1,2.

Thus `d_i=D` in §§1–3. The two ordered triples of reciprocal terms, **multiplied by p**, are

    (p, V_i, Y_i) / x_i.

**Theorem.** Assume the displayed positive integer identities, p prime, distinct squarefree `e_i`, and `X^{1−δ}≤B_i,c≤X^{1+δ}` for fixed `0<δ<1/9`. For sufficiently large p depending on δ, no permutation of the second triple and no real `0<α<1` yield an ES solution (all three denominators positive integers) by taking their coordinatewise weighted average with weights `α,1−α` and dividing by p. This includes taking a difference and adding a proper fraction of it back to one triple. It does not cover extrapolation beyond the endpoints.

**Inputs.** Both families have `B_i,c=X^{1+o(1)}`. None of their planted divisibilities enters this argument; the result does not test whether those divisibilities can be useful. The size separation matters. For example [review D](../../data/z133/xreview/REVIEW_PAIR_OPUSD.md) found 15 toy hits for `p<400`; at `p=131`, `c=2`, `(e,d)=(1,1),(7,1)` and `α=1/8` the aligned terms give `4/131=1/36+1/524+1/1179`. In the theorem's range `X^{2−2δ}≤Y_i≤X^{3+3δ}` and `X^{19−δ}≪V_i≪X^{19+δ}`. Also `B₁≠B₂`: equality would give a common n dividing `d₁−d₂` since c is a unit at n, impossible as `1≤d_i≤B_i`. We use both inequalities

    B₁Y₁≠B₂Y₂,      B₂Y₁≠B₁Y₂.                                      (11)

The first follows from the different squarefree parts of `e_i d_i²`, the second from `e₁≠e₂` itself.

**Forcing a short integer parameter.** Exchange the triples and reorder the coordinates if necessary, so `α≥1/2` and the first triple is in the displayed order. Suppose we get integral denominators. Each is `<p²/4`: it lies between the corresponding endpoint denominators, which individually satisfy the bound by size. At least two denominators must be multiples of p: clearing denominators requires at least one, and if exactly one is `pZ`, subtracting its reciprocal gives `p|4Z−1`, impossible since `Z<p/4`. But the first denominator y is `≤2x₁<p` by the weight and `4x₁=p+V₁+Y₁`. Thus the **second** denominator must be `pZ` for a positive integer `Z≤2B₁`.

Call the first two numerators matched from the second triple `J,K` (distinct entries of `p,V₂,Y₂`). Put

    P=x₂−B₁ K,        h=Z−B₁,
    N=p(x₂−Z K)+h V₁ J = p P + h(V₁ J−p K).

Since `K/x₂≠1/B₁` by size or `B₁≠B₂`, both P and h are nonzero. Moreover `|h|≤B₁` by `1≤Z≤2B₁`, and `|P|≫X^{19−δ}`: for `K=V₂` use `P=(B₂−B₁)V₂`, otherwise use sizes. The second coordinate gives `α=B₁(x₂−Z K)/(Z P)`, `1−α=h x₂/(Z P)`. Hence

    y N=p Z V₁ P.                                                      (12)

Set `N′=N/p` if `J=p`, and `N′=N` otherwise. In the latter case `p∤N` by reduction modulo p since `h,V₁,J` are nonzero of magnitude below p. Thus in both cases

    N′ | Z V₁ P,     |N′|≥ Z V₁ |P|/p ≫ Z X^{18−2δ},                   (13)

using `y<p`.

**The six cases.** First set aside `K=V₂` with `Y₁=Y₂`. In all other cases we show

    gcd(N′,V₁)≪X^{5+5δ},       gcd(N′,P)≪X^{11+11δ}.                   (14)

By the first expression for N, the former gcd divides `x₂−Z K` since `p∤V₁`. Multiply by `n₂` and use `p≡−Y₁ mod V₁`. In the order `K=p,V₂,Y₂` this gives divisibility by

    B₂(Y₂−Y₁)+n₂ Z Y₁,   (B₂−Z)(Y₂−Y₁),   B₂(Y₂−Y₁)−n₂ Z Y₂.

The outer expressions are strictly positive and strictly negative respectively as `n₂>B₂`. The middle is nonzero since Z is strictly between the two B's when `K=V₂`. This proves the first bound.

By the second expression for N, it suffices to bound `gcd(P,V₁ J−p K)≪X^{10+10δ}` since `|h|≤B₁`. If `K=V₂`, use `P=(B₂−B₁)V₂`, `(J,V₂)=1` and `gcd(V₁,V₂)|Y₁−Y₂≠0`. For the other cases set `D₀=n₂B₁−B₂=n₁B₂−B₁≍B₁B₂`. Here is a list of nonzero integers divisible by the gcd:

    K    J       multiple
    p    V₂      D₀ Y₂ (B₁ Y₁−B₂ Y₂)
    p    Y₂      Y₂ (D₀² Y₁−B₁ B₂ Y₂)
    Y₂   V₂      Y₂ (B₁ B₂ Y₁−D₀² Y₂)
    Y₂   p       B₂ Y₁−B₁ Y₂.

Indeed when `K=p`, reductions modulo P give `D₀ V₂≡B₁ Y₂`, `D₀ p≡B₂ Y₂`; multiply `V₁ J−p K` by `n₁ D₀²`. When `K=Y₂`, use `B₂ V₂≡B₁ Y₂`, `B₂ p≡D₀ Y₂` and multiply by `n₁ B₂²` in the third row. In the last row first cancel p (a unit modulo P since `0<D₀Y₂<p`), then multiply by `n₁ B₂`. The outer rows are nonzero by (11); in the middle rows the terms with `D₀²` dominate by a factor `≫X^{1−7δ}` by the Y ranges. This proves (14). Now `|N′|≤Z gcd(N′,V₁) gcd(N′,P)≪Z X^{16+16δ}` by (13)–(14), contradicting the lower bound since `δ<1/9`.

**The set-aside case.** Write `Y=Y₁=Y₂`, `K=V₂`. For `J=p` the slots are aligned and the averaged third term, after dividing by p, is `Y/(p y)`. Thus `Y|y` since `(p,Y)=1`. Also `4=(p+Y)/y+1/Z`, so `Y|Z`, impossible by size.

For `J=Y₂`, set `A₀=(B₂−Z)n₁`, `Δ=B₂−B₁`. Substituting `n_i V_i=p+Y` into (12) gives

    y [p A₀ + h n₂ Y] = p Z Δ (p+Y).

The bracket is prime to p. Its magnitude exceeds p since `A₀,h` have the same sign and `|A₀|≥n₁`. Its gcd with `p+Y` divides `h n₂−A₀` since `(p+Y,Y)=1`. Unless the latter difference vanishes the bracket has size at most `Z |Δ| |h n₂−A₀|≪X^{4+4δ}`, impossible. If it vanishes then `y A₀=p Z Δ`, again impossible since `0<|A₀|<p` and `0<y<p`. This exhausts the permutations. ∎
