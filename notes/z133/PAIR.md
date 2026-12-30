# PAIR — planting exclusive and common factors at a shared drop

## §0

Result: For every sufficiently large hard prime, one can prescribe factors **exclusive** to a complementary label that divide the **other** cofactor V, plus a factor common to all labels and V's, on many strict drops to a **single** unrestricted minimum (§§1–3). Separately on HUB-style two-drop arrivals one can prescribe **any** remaining digit of V at small primes of the complementary label and still force many collisions at common c with different corrections (§5).

Label: PROVED rel. Dirichlet GRH (external Lean check reported in [z84 LIT_SCOUT](../z84/LIT_SCOUT.md) §2; unrefereed), the GRH prime-character estimate, CRT, Erdős–Turán, elementary counting and [CHARGE](../z129/CHARGE.md) §3. Uses ideas of CHARGE §§4–5 and [HUB](../z132/HUB.md) §2, not their distribution conclusions. §4 elementary or as there specified. No priority claim or effective onset.

§5 PROVED rel. [HUB](../z132/HUB.md) §§1–5 and their §0 inputs incl. Dirichlet GRH, [CORREL](../z131/CORREL.md) §§1,5 (Hughes [arXiv:2612.15815v1](https://arxiv.org/abs/2612.15815v1) proof internals as adapted there, unrefereed), [COSINE](../z131/COSINE.md) §§3,5, [HARMONIC](../z131/HARMONIC.md) §§2–3, [COVER](../z131/COVER.md) §§1–2 and the changes below. No re-audit of these inputs. The affine-separation addendum also uses [TAIL](../z132/TAIL.md) §7's unconditional sparse-pairs lemma and its classical inputs only.

Scope: Fixed p, new populations. In §§1–3 one strict whole-debt move per branch, large varying landing coefficient, fixed gcd parameter D; §5 has two moves, small varying landing coefficient and varying gcd. Minima per selected level, not over levels. No claim for an arbitrary arrival, of further iteration, or of payment.

Review: none.

Triage: NULL (pointwise partial transfer).

STATUS delta: none.

|Screen|Where|
|---|---|
|F1 odd squares|No split launch prime λ of class 3 mod 4 for −p at an odd unit square.|
|F2 numerator eight|The labels are `4B−1` and the launch is `p+4B²`. No even-factor assertion or conclusion for 8 at 131,241.|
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

with A and T chosen as in §2 **before** m and c. For more than 90% of all divisors `t|T` simultaneously we have a strict transfer, in (credit, minimum debt) notation,

    (1,B_t) → (B_t,c),        n_t=m t=4B_t−1,   V_t=(T/t) S.             (2)

In particular `B_t/c>Z` eventually. The two Type II levels are

    k₀(t)=(p+4B_t²)/λ,        k(t)=V_t+D c²,       x(t)=B_t V_t.         (3)

Here λ is a common prime `≡3 mod 8` with `L⁸<λ≤2L⁸`, `λ|p+4B_t²`, `(B_t,(λ+1)/4)=1`. Also `B_t=D e_t` for squarefree e_t. For a fixed bank one can require **any two specified divisors** among the good t's. This does not mean every pair simultaneously.

**Arithmetic verification.** At the old level use `G=1,u=B_t`; the gcd is one since `λ x₀=p(λ+1)/4+B_t²`. At the new level `n_t V_t=p+D c²` gives `4x(t)=p+k(t)` and

    n_t k(t)=p+4e_t(Dc)².

Use `G=e_t,u=Dc`; the gcd is D by `(c,V_t)=1` from (1). Both k's are `3 mod 4` and in `(0,p)` by size for large p. For [CHARGE](../z129/CHARGE.md) §3 (2), `k≥p^{.95−o(1)}`, `x/k≤p^{.05+o(1)}`, `Gu²≤p^{.15+o(1)}`, debts `≤p^{.05+o(1)}` at both levels, so both left sides are `≤p^{.6+o(1)}`. Thus the minima are unrestricted at each level, not over levels. In particular neither direct denominator can be completed. The old credit need not be tracked; the old debt itself is exactly the new credit. At fixed c the k's in either column are distinct as t varies.

**Exclusive and shared factors.** The bank T is squarefree and `(m,T)=1`. For any two good divisors t and u,

    t/(t,u) | gcd(n_t,V_u),       gcd(t/(t,u),n_u)=1,
    A | gcd(n_t,n_u,V_t,V_u),     S | V_t−V_u = k(t)−k(u).

For instance with both `t,rt` good, r a product of bank primes disjoint from t, one has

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

Take P a product of J distinct split primes in `(L²⁰,2L²⁰]` avoiding `MATR`, available by GRH; `P=p^{.005+o(1)}`. Put `m=P A q`. Use **uniform counting on split primes** `q∈(Y,2Y]`, `Y=p^.045`, in the single required class modulo M. The sample size is `∼Y/(2φ(M) log Y)`; no conditioning on success at any t. All uses here and below of GRH for prime counts apply the usual prime-character bound `O(√Y log²(pY))` for moduli `≤p²`, by character orthogonality and the sign projection; the error is absolute per class, with a principal main term for ordinary unit classes and no main term for twists ramified at p. The same bound with Y replaced by the corresponding dyad suffices for the earlier prime selections. All congruence moduli used for q are prime to p. We have `(m,T)=1`, `(m,R)=1`.

**Squarefreeness cost.** For fixed t the probability that `e_t` is not squarefree is at most `.001+o(1)`. For each prime `ℓ≤p^.001` not dividing M, `ℓ²|e_t` is impossible or costs one further unit class on q modulo `ℓ²`. The sum of the relative errors is `≪p^.001 φ(M) L³/√Y=o(1)`; the main terms sum to at most `∑_{j>1000}1/(j(j−1))=.001`. For larger primes use all integers q, costing `O(Y p^−.001 + p^{.025+o(1)})` possibilities since `ℓ≤√e_t≤p^{.025+o(1)}`. This is negligible relative to the sample size. Markov and the union bound show that with probability `>.98`, fewer than 10% of all t fail and neither of two specified t's fails.

## 3. One common root, not two independent root tests

Put `W=m A T=P A² T q`. We need a single solution of `D c²≡−p mod W` in the required interval and progression. All local roots exist by splitting and Hensel. Write `c=v+R z` with `0≤v<R`, `0≤z<W`. Use arbitrary orientations off P (they may depend on q), and independent uniform signs at the J primes of P. For all but `o(1)` of the sampled q, the discrepancy of `z/W` on the circle is `O(exp(−.04 J))`.

Indeed for a frequency `1≤i≤exp(.04 J)` the absolute normalized Fourier coefficient is a product over `r|P` of

    |cos(2π i a_r q⁻¹/r)|,

with `a_r` a nonzero class independent of q, using a local nonzero root for c and dividing by `R (P/r) A² T` modulo r. Here i is the integer frequency and the inverse is modulo r. Translation and orientations off P contribute only a phase. The q classes on the units modulo P have relative error `o(1)` uniformly by GRH since `φ(MP)L³/√Y=o(1)`. Under uniform units the factors are independent; at each `r∤i` the second moment is `(r−2)/(2(r−1))≤1/2`. Only `o(J)` primes of P can divide i, by the prime floor. Thus the mean absolute coefficient on q is at most `exp(−(.5 log 2−o(1))J)`. By Markov at `exp(−.10 J)` and a union over i this proves the discrepancy assertion by Erdős–Turán.

The interval for `z/W` giving (1) has length

    m Z^−2/(R W) = Z^−2/(R A T) ≥ exp(−.025 J).

It lies inside `(0,1)` eventually. Consequently at least `2^{J−1} exp(−.025 J)` different c work per retained q, all giving (1) with `A|S`. Intersecting with §2's `>.98` event proves §§1–2. The same prescription holds for each such c and each allowed choice of the fixed local signs. Already `h≥1` in the example requires `J≥22000w`; there is no practical claim about this scale. ∎

## 4. What the pair does not buy

At a common c, write `n_i=4B_i−1`, `B_i=e_i d_i`, `n_i V_i=p+d_i c²`. Any prime r dividing both `n₁` and `V₂` divides `d₁−d₂`: subtract the two identities and use `(r,c)=1`. Thus in the fixed-**coefficient** case `e₁=e₂=e` one has `4e d₂≡4e d₁≡1 mod r`, so **no such prime is exclusive to n₁**. In the fixed-**gcd** case `d₁=d₂=D` the entire family is instead a factorization of one integer `p+D c²`; this change is why (4) works, and why the coefficients are not small. [TAIL](../z132/TAIL.md) §7 does not apply to these `e_i=p^{.05+o(1)}`.

In fact, write `m=(n₁,n₂)`, `n_i=m t_i`. We have `m | d₁−d₂` and `m | e₁−e₂` by the same subtraction and the unit congruences `4e_i d_i≡1 mod m`. If both differences are nonzero then `m≤t₁t₂`. To see it, the larger d and the larger e are each at least m. The smaller d times the smaller e is at least `m/4` by the **cross** congruence `4e_i d_j≡1 mod m` (this product times four is greater than one). Thus `m³/4≤e₁d₁e₂d₂=(n₁+1)(n₂+1)/16≤m²t₁t₂/4`. So a label ratio of sufficiently small height forces one of the two regimes.

At `D≡3 mod 4` and c odd the tempting new direct level `D c²` gives `x′=(p+D c²)/4=m T (S/4)`. Since `2mT<D c²` eventually, **no** ratio of divisors of the planted `mT` alone is `−1 mod D c²`: their sum is too small. The factor `S/4`, the p factor, or another level cannot be dismissed this way. No payment rule using them has been forced.

## 5. Small coefficients: cofactor digits on the actual two-drop population

Here **reset** the letters of §§1–3. Use HUB §1's first step and a variant of its §5 second step. In particular keep `L=log p`, `w=log L`, `X=p^.05`; now H is the first debt. Let

    Y=X L^−.001,     σ=.353,     ρ=.525,     γ=.363,    τ=1−10^−7.

Fix any odd integer `1≤R≤L^.001` and integer `1≤A≤L^.008` with `rad A | R`. For each such choice there are **at least `X L^.08` distinct pairs `(c,e)`** with `Y<c<2Y`, e squarefree with `exp(w^{3/2})≤e≤exp(100w L^τ)`, on strict transfers with (credit, minimum debt)

    (1,H) → (H,b) → (bs,c),    H>4 L^.47 b,     X<b<2X,
    L^σ/2<s≤L^σ,    B=bs=e d,   e|b,   n=4B−1,   n V=p+d c²,
    R|n,            V≡a mod A,   k=V+d c²,   x=B V.                       (5)

The last step is Type II with coefficient e, root `dc` and quotient one. The residue a can be **any function of the selected data through `(b,s,e)`**, including the previous lifts, before picking c. For example `a=0` gives `A|V`; `a=(K+p)/(4B) mod A` gives `k≡K mod A` since `4B=n+1` is a unit. Thus direct and complementary labels can both be divisible by the same prescribed R by taking `A=R,K=0`. These are alternatives, not simultaneous congruences.

**Pair consequence.** With `a=0` some one c supports `≥L^.081` different e's with all `n_i` divisible by R and all `V_i` divisible by A. In fact `R A | d_i−d_j` across these arrivals since `(c,R A)=1`, by subtracting `n_i V_i=p+d_i c²`. This obtains an extra factor even with no control of how the selected corrections are distributed across residues. More generally keep one representative per `(c,e)` in (5) for any a. Even after an arbitrary coloring of the representatives with at most `L^.04` colors (e.g. by a tuple of residues, or by location in a partition), there are `≫X L^.121` ordered pairs of different e at the same c with the same color. Indeed the count including the diagonal is at least the squared population divided by `Y L^.04` up to `1+o(1)`, by Cauchy, and the diagonal is negligible. For the uncolored conclusion one may take exactly `⌈X L^.08⌉` distinct pairs and use that `(Y,2Y)` contains at most `Y+1` integers; for literal `≥L^.081` use the slack in the proof below.

**Arithmetic of the extra digit.** Given the parameters through e, the usual second landing requires `n|c²+4pe`, equivalently `n|p+d c²`. Instead solve

    p+d c² ≡ n a mod n A.                                              (6)

Every root modulo n extends: at a prime dividing A we have `r|n`, `r` odd, and `r∤p d c`, so the derivative `2dc` is a unit. Conversely (6) gives precisely (5)'s digit of V. The direct level and unrestricted lock are unchanged: `n k=p+4e d² c²`, `(V,c)=1`, `k≡3 mod 4`, `k=p^{.95+o(1)}`, `x/k≤p^{.05+o(1)}`, `e d² c²≤p^{.2+o(1)}`. Use CHARGE §3 as in §1 (now the larger left side is `≤p^{.7+o(1)}`). Only the new level is being computed from c; no denominator sharing is asserted.

**Fixed-p supply and losses.** In HUB §1 take its progression modulus `R`, `b≡1 mod R`, `Z=L^.47` in its notation (`R Z≤L^.471`). We have `≥X L^−.131` first landings even after deleting `O(L^−.13)` mass in the normalized progression measure. In particular deleting `o(X L^−.131)` integers b on the **whole interval** is safe. Use only the s in (5) with `4s≡1 mod R`, a set of size `J_s ≍ L^σ/R≥const·L^.352`. It is fixed before sampling b. Every b on the progression has `R|n` for those s.

Apply CORREL §1 at its `A=B=1` on **all** b, with this multiplier set. Use exactly HUB §5's Boolean test: for `M′=[L²⁰,exp(L^τ)]` require `⌊ρw⌋−K` prime hits in `P₀∩M′` and none in `P₀∖M′`, K the number of CORREL's marked bands. Its independent probability is `L^{−D_τ(ρ)−(1−τ)+o(1)}`, with `D_t(z)=t−z+z log(z/t)` and `D_τ(ρ)<.136713`. Thus off `O(X L^−.215)` b there are `≥2 J_s L^−.137` s giving the negative bit and the stated `⌊ρw⌋` medium primes of n. The square, total-ω and b-column deletions of HUB §5 are unchanged by restricting the s-list. In detail the discarded proportions are `O(L^−18)`, `O(L^−2)` and `O(L^−.133)` respectively. We also discard `ω_{M′}(b)>100w` at negligible cost by the unordered list count. At fixed s and `z=ω_{M′}(b)/w≤100`, failure to span the valuation-parity hyperplane costs at most

    L^{−D_τ(z)−D_τ(ρ)−(z−ρ) log 2+(1−τ)+o(1)}

on all b with that profile by HUB §5 (COSINE §3 without F-list). Summing over `O(w)` z and just these `J_s` multipliers, then dividing by `J_s L^−.137`, costs `O(L^−.135)` since `D_τ(z)+z log 2≥τ/2`. All these costs are on the whole interval and fit the previous deletion allowance.

As in HUB, with `ω_{M′}(b)>.53w`, `ω(n)≤.526w` and full rank, at least `2^{.004w}` squarefree products e of these primes of b make `−4pe` a square mod n. Rank-nullity applies to all prime divisors of n by the negative bit and reciprocity. At most `L^{o(1)}` products are below `exp(w^{3/2})` (they have `≤√w/20` factors). The upper bound on e follows from the 100w cutoff. Choose one suitable e per surviving `(b,s)`.

**Spacing with (6).** COVER §2's conclusion for modulo n alone does not impose (6). Use its proof with the same medium-prime switches, now normalizing c by `n A`. At each of the `⌊ρw⌋` exponent-one primes r selected from M′, `r∤A`, and the two roots are still exactly the opposite roots of `−4pe` since `4ed=n+1`. The switches are COVER (2) with the multiplier `A⁻¹ mod r`, well-defined there even if `(A,n)>1`. The conditional digits `n/r mod r` in the proof are independent uniform units. This multiplier simply permutes them. All the off-list choices, including the lifts at primes dividing A, change only the translation. More explicitly, on the whole b interval the bad-switch cost for fixed s, e and list product F is `O_C(X L^−C/(eF))` plus summable `p^{o(1)}` rounding, by COVER §1 and CRT modulo `e F²` with the same restrictions `e|b`, `F|n`, `r∤n/r` for `r|F`. There is **no** need to impose `R|n` in this upper bound. Summing over lists, e and s costs only fixed log powers (`∑1/(eF)≪L²`); all lists have `O(w)` primes, so products, class counts and total rounding are `p^{o(1)}`. Hence a further `O(X L^−30)` deletion suffices, uniformly in the chosen digits, even if a depends on e. Every compatible set of off-list roots for (6) now gives a c in the desired interval since

    n A L^−γ ≤ 8X L^{.353+.008−.363} < Y.

**Thinning.** There are `≫X L^.084` retained `(b,s)` from `X L^−.131 · J_s L^−.137`. Choose one such c at each, then apply HARMONIC §§2–3 exactly as in HUB §5. For clarity, its triple count `≪X L^{12} e^{−4/3}` still holds with our Y: the lcm of three small parts is `≤X^.3<Y`, `n≤8XL`, `ω(n)≤2w`, `n|c²+4pe≤X²²`, and at fixed `(c,e)` and large part all small parts are in one unit class modulo e since `e|b`. The exceptional n in HARMONIC (4) cost `O(X L^−19)` allowing L choices of s per n. Otherwise the choices of large part at fixed `(c,e)` and of s at fixed n are each `L^{o(1)}`. Deleting groups with three or more small parts costs `O(X L^−19)` after summing the triple bound over `e≥exp(w^{3/2})` with these multiplicities. Thus there are `≥X L^.083` distinct `(c,e)` eventually, more than required. This is not a bound for distinct c. ∎

**Affine separation (optional).** We may even discard all b incident to different-e, same-c collisions with `|a₀ n′−b₀ n|≤X^{10^−11}`, `1≤a₀,b₀≤X^{10^−11}`. TAIL §7's sparse-pairs lemma applies with both debts equal (`A=B=1,c₀=0` there), squarefree corrections up to `exp(100w L^τ)=X^{o(1)}` and both labels in its range. Each label leaves at most L choices of b. Thus the loss is power-small even allowing another L for all multipliers at a removed b. In particular the shared-digit construction need not depend on nearly proportional labels. This also separates §5 from (4): in that formula a common giant part was the point.
