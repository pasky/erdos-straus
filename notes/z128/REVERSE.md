# REVERSE — pay more than the level before asking for the last divisor

## §0

Result: At every sufficiently large prime `p≡1 (8)` and fixed small `ε>0`, at `≫ K/log^C p` different levels `k∈(K,2K]`, `p^θ<K<2K<p^{θ+ε}`, one can first pay a factor `F>k p^η` of the price `Gu`, then leave **the same integer** `V=(p+k)/(4F)` to test against more than `log^{1.03} p` distinct residual roots in each of Type I and Type II. Here `θ=1/(4√e)` (Euler's e), `η>0` depends on ε. Different levels use different F. If the least nonresidue ℓ is small, at `≫K/(ℓ log^C p)` levels even the paid part `F/G` of **u itself** exceeds `k p^η`.

Label: PROVED relative to prime-modulus Burgess, Mertens, quadratic reciprocity, the van der Corput second derivative test and differencing, Erdős–Turán, and the classical upper/lower fundamental lemma of sieve theory (fixed dimension). The application of the small-ℓ clause to all sufficiently large such p **also** uses the least-nonresidue consequence of Dirichlet GRH (external Lean check reported, unrefereed, [z84 LIT_SCOUT](../z84/LIT_SCOUT.md) §2). No GRH in the main assertion. No numerical onset or novelty claim.

Result (§6, PROVED rel. §§1–4 and the elementary divisor bound): Reallocating B gives `≫_ε 3^n` distinct residual classes and distinct actual lifts u per type per window still testing **the same V**, with `r<(n+1)k`. This allows several paid factors `F/w`, all still larger than the level by a power. It is not a count at one unchanged paid factor.

Scope: Pointwise **partial** divisibility. No solution of the last test `r|V`, no conversion of a subgroup into a divisor, no bound for the first successful level, no proof or disproof of ordinary ES.

Review: none

Triage: NULL for STATUS (positive method step, not a record on a listed quantity)

STATUS delta: none

|Screen|Where|
|---|---|
|F1 odd squares|The integral price F contains a prime Q negative at p; its sign excludes a rank obstruction on the entire level. No such prime on the units at an odd square. No exclusion of scaled solutions.|
|F2 numerator eight|`4x=p+k`, `4F²` is a square in every unit group here. No claim for 8/131 or 8/241, or extra even multiplier for the C-even zeros.|
|F3 composites|Prime p enters the sign supply and the unit tests. No integral Type II assertion at 4545, or at other composites.|
|F4 restricted primes|Neither ★ nor a López line nor `II₁` is required. No restricted prediction at 409, 2521 or 3361.|

No averaging over p, finite oracle menu, norm sufficiency, signed reflection or exchange of private large primes between shifts. The tie in FRONTIER §4 is kept in the final test of §1, also near squares. The power count is **not** of solutions.

## 1. One bill for both types

Fix `0<ε<.01`, put `L=log p`, `U=p^{θ+ε/2}`, `Y=p^{θ+ε/4}` and `n=⌈(3/2) log L⌉`. There are sufficiently small constants `ρ,c>0` depending only on ε, with `ρ<ε/100`, and a constant C, for the following result. Put `K=U p^{-4ρ}`.

**Theorem.** For every sufficiently large prime `p≡1 (8)` there are `≫_ε K/L^C` distinct k in `(K,2K]`, `k≡3 mod 4`, all their prime factors `>p^c`, with

    x=(p+k)/4=F V,    τ(x)≤L^C,    F=Q B z,    U<Q z≤2U.             (1)

Here Q is an odd prime `≤Y` with `(Q/p)=−1`; B is a product of n distinct primes other than Q from `[L³,exp(L^.9)]`; `z` has all prime factors `>p^c`. In particular `B=p^{o(1)}`, `Q B<k`, `F>k p^{3ρ}` for large p. For **every** unit T mod k the tests

    G | Q B,      0<r<k/2,       4 F² r² ≡ −T G mod k                 (2)

have exactly `2^n` pairs. The r's are distinct, and so are the **actual lifts** `u=(F/G)r`. With `d=F/G`, they satisfy

    k | T+4G u²,       k≡−p mod 4Gd,       u=d r,        d≥p^{ε/4}.

Here `G` is squarefree; `4G u²≪F²k²=o(p)` even for the largest lifts. For `ℓ≤p^ρ` one may alternatively require **Q=ℓ** at `≫_ε K/(ℓ L^C)` levels, so even `d≥U/ℓ>k p^{2ρ}`. In particular one may take `η=ρ` in §0. This last assertion is about lifts, not the least representatives of u mod k.

**The exact step left.** Fix k and the same F,V for both types. Take `T=p` for II or `T=1` for I. In II put `a=1`; in I put `a=p`. In either case `J=(V+a d r²)/k` is a positive integer: reduce (2) using `4F V≡p mod k`, and cancel units. Directly,

    4/p = 1/x + 1/(p F J) + 1/((p/a) G V J / r²).                    (3)

**The last argument is integral iff `r|V`.** Indeed `k` is coprime to r by (2), and `k J≡V mod r²`; at a prime with `j=v_l(V)<v_l(r)`, one has `v_l(J)=j`. Squarefreeness gives `2j+v_l(G)<2v_l(r)` and `l≠p` since `r<k<p`. Conversely `r|V` gives `r|J`. For a successful II label the last two denominators are divisible by p; for I only the middle one is, since `p∤G V J` in I. In reverse form the test at `T=p` is exactly `k|p+4Gu²` and `k≡−p mod 4Gu`; at `T=1` replace only the first dividend by `1+4Gu²`. Thus there is no further square or alignment hypothesis on a **whole divisor r** satisfying (2). Merely taking prime support in V, or paying r in a different V, is not that test. This is not a linked capped packet assertion.

For the [z116 REMDESC](../z116/REMDESC.md) §1 chamber in II set `t=k`, `j=⌊J/r⌋`, `e=d(J−jr)`; in I set `t=(1+4Gu²)/k`, `j=⌊V/r⌋`, `e=d(V−jr)`. In both take `v=jt−u`. Substitution gives `4G(uv+te)=p+t` in II and `=1+pt` in I. One has `t≡3 mod 4`, `0≤e<u<v`: in II `jt≥V/r−k`, in I `jt≥V/r−1`, and `V/r≫F k` by `F²k²=o(p)`. In both `d|e` and `e=0` is precisely the test above.

**Choice order.** First propose Q, B, z and the *entire* menu `G|QB`, `d=QBz/G`. For that paid factor F, the level is necessarily the least positive lift of `−p mod 4F`; it is not prescribed to be a particular BANK prime. Sections 2–3 force its size, roughness and usable signs. This chooses a divisor k of each displayed `T+4Gu²` **after the paid part** of u, not after its as yet unfunded part r. The thinness and the size of the remaining search are discussed in §5.

## 2. A near-product with two rough entries

Fix Q and B as in §1, not yet requiring `(Q/p)=−1`. Write `Z=U/Q≥p^{ε/4}`. For `Z<z≤2Z` seek an integer y with

    K<k=4BQ z y−p≤2K.                                              (4)

There is at most one y since `4BQ z>K`. Uniformly in Q and B, there are

    ≫_ε K/(BQ L²)                                                   (5)

such pairs with both z and k free of prime factors through `p^c`. The y of (4) will be V. The reciprocal-arc argument below is in the spirit of [z120 RARETAIL](../z120/RARETAIL.md) §5.3, but it does not ask for a character sum in z.

**Discrepancy fact.** For sufficiently small fixed `ρ=ρ(ε)>0`, any `m,t≤p^ρ`, on any progression `z≡b mod m` in the z-interval, both lists

    (p+iK)/(4BQ t z),    i=1,2,

have normalized discrepancy `O_ε(p^{-10ρ})`. To see uniformity, first allow `ρ≤ε/100` and integer frequencies `1≤h≤p^{20ρ}`. In progression indices the length is comparable to `N=Z/m≥p^{ε/5}` and the reciprocal phase has size parameter `H=h(p+iK)/(4BQ t Z)` between `p^.8` and `p^.9` eventually. Its derivatives of each fixed order j have constant sign and size comparable to `H N^{-j}`. Write `H=N^w`, so w ranges over a fixed compact subinterval of `(1,∞)` depending only on ε. Use l differencings, l the nearest integer to `w−1`. For positive shifts `a_i≤N^δ`, the resulting second derivative has size comparable to `H(∏ a_i) N^{-l-2}` by repeated integration. Since `1/2≤w−l≤3/2` and l is bounded, a fixed small `δ>0` places that size between constant multiples of `N^{-3/2}` and `N^{-1/4}`. The second derivative test gives a power saving over N; iterating the van der Corput inequality back with these shifts retains a fixed power saving depending only on ε (at each step the normalized square is bounded by a constant times `N^{-δ}` plus the maximum normalized differenced sum). Now take ρ smaller if necessary. Erdős–Turán with the indicated cutoff gives the assertion. This order of choice is independent of Q, B and the units specified later.

For coprime squarefree s,t with `st≤p^ρ`, count pairs with `s|z`, `t|k`. If `(t,4BQ)>1` there are none. Otherwise `z` is a unit mod t and in each allowed class modulo `st`, y lies in a fixed class `p/(4BQz) mod t`. Count y between the two real endpoints from (4) by differencing floors on this progression. Summing the two sawtooth errors costs `O_ε(Z p^{-10ρ})` by the discrepancy fact on the z-progressions (constant shifts of the lists are harmless). The main length at z is `K/(4BQtz)`. The harmonic sum over the `φ(t)` allowed classes mod st is `φ(t) log(2)/(st)+O(t/Z)`, by partial summation. Thus the count is

    M φ(t)/(s t²) + O_ε(Z p^{-10ρ}+M/Z),    M=K log(2)/(4BQ).

Apply the classical lower fundamental lemma to `zk` on these pairs, at level `p^ρ` and cutoff `p^c` with c sufficiently small in terms of ρ. Indeed `(z,k)=1` by (4) and `z<p`. The local densities of divisibility by a prime l are `1/l` at `l|4BQ`, and `2/l−1/l²` elsewhere. The inverse products on subintervals are bounded by the dimension-two Mertens products, and the full surviving product is `≫1/L²`. The summed divisor errors even with any fixed divisor-power weights are `o(M/L²)` since `M≍ Z p^{-4ρ}/B`, `B=p^{o(1)}`, `Z≥p^{ε/4}`. We use the usual fixed-dimension form giving a positive constant times the product for sufficiently large fixed `ρ/c` (as in [z84 BUDGET_MULTI](../z84/BUDGET_MULTI.md) §1.2). This proves (5).

## 3. Force the whole sign space on the resulting k's

Let the sign columns of a unit b be its Legendre signs at the distinct prime divisors of k, regarded as a binary vector. Since `4BQ|p+k`, for any prime `b|BQ` reciprocity gives

    (b/k)=(−k/b)=(p/b)=(b/p).

In particular the column of Q has total **Jacobi** sign −1 when `(Q/p)=−1`, also for nonsquarefree k. If the columns from BQ fail to span the sign space, some nonempty product h of distinct primes of k has `(b/h)=1` for **every** `b|BQ` prime. Hence `h≠k`. The following upper count is the reason to sift **both** entries in (4).

Fix B. Put `A=Q` if working with one fixed negative Q through `p^ρ`; put `A=1` if **pooling** all larger negative Q. The number of rough k in `(K,2K]`, `k≡−p mod 4BA`, that could have this obstruction for any allowed Q is

    ≪_ε K/(B A L 2^n).                                              (6)

Indeed write `k=f g`, with f the smaller of h and `k/h`. Then `p^c<f≤√(2K)` and for the n primes of B either `(b/f)=1` for all or `(b/f)=(p/b)` for all, by multiplicativity (no coprimality between f and g is needed). For fixed f, g is in one unit class modulo `4BA`. Its roughness gives at most `O_ε(K/(f φ(4BA)L))` choices. The harmonic sum of rough f under either sign prescription is `O_ε(2^{-n})`: fixing the class mod 4, reciprocity leaves a fraction `2^{-n}` of the unit classes mod B. On each dyad of size R in this range use `O_ε(R/(φ(4B)L))` rough integers per unit class mod `4B`, then sum over `O(L)` dyads. Both progression estimates are the ordinary upper sieve: in a unit class modulo m, at most `O_ε(H/(φ(m)L))` rough integers through H if `H/m≥p^{c/2}` here, by sifting to a sufficiently small fixed power of p below `p^c` (density `1/l` away from m, floor errors `O(1)` per divisor, level `p^{c/4}`). This length condition holds since `B=p^{o(1)}` and `√K/(4BA)≫p^{c/2}`. Also `φ(4BA)≫BA` since `b≥L³` on B and A is 1 or a single prime. This proves (6).

For fixed Q through `p^ρ`, (5) gives `≫K/(B Q L²)` **distinct** k: at fixed k, z is a rough divisor of x and there are `O_c(1)` such divisors, by counting prime factors with multiplicity. For the larger Q suppose their reciprocal sum through Y is bounded below by a positive constant. Sum (5) over them to get `≫K/(B L²)` distinct k, since now Q and z **both** are rough divisors of x. The loss (6) is little-oh of the corresponding bound in each case because `2^n≥ L^{(3/2)log 2}` and `(3/2)log 2>1`.

For a surviving k write `s=ω(k)`. Of the `2^{n+1}` squarefree divisors G of BQ exactly `2^{n+1−s}` supply the sign vector making `−TG` square on every component. Each such G gives exactly `2^{s−1}` roots r in (2), by odd prime-power lifting, CRT and negation. If two pairs give the same r then `G₁≡G₂ mod k`, and if the same u then also `G₁≡G₂ mod k` since u is a unit. The bound `QB<k` proves injectivity in each case. Moreover `s=O_c(1)`, so the number of distinct G is itself `≫_ε 2^n`. The sign argument concerns the **whole menu of prices for fixed F**; it does not make V divisible by a particular r.

## 4. Many genuinely different owners

As in [LEAST](../z127/LEAST.md) §2 without its lower cutoff, the negative primes Q through Y have reciprocal sum `≫_ε1`. Indeed Burgess gives `(1/2+o(1))p^β` negative integers through `p^β` for fixed `β>1/4` sufficiently close to `1/4`. Removing multiples of primes above Y costs at most `(log(β/(θ+ε/4))+o(1))p^β` by Mertens, less than half. Each remaining negative integer has a negative prime factor. The primes in B cost `O(n/L³)=o(1)` in reciprocal mass. Thus either the pooled argument of §3 applies, or the smaller Q have mass bounded below, in which case sum the fixed-Q argument. The extra multiplicity in this latter sum is `O(L)` since `Q|x`. For every fixed B we therefore have `≫K/(B L³)` distinct levels. Separately, when `ℓ≤p^ρ`, requiring `ℓ∤B` and fixing `Q=ℓ` gives `≫K/(B ℓ L²)`.

Do **not** freeze B in the conclusion. Sum over the stated products B, omitting ℓ if necessary. Their harmonic sum is at least `L^{-O(1)}`: Mertens gives `(.9+o(1))log L` reciprocal mass in the interval, and at each of n successive draws the primes already taken remove at most `n/L³`. Divide the ordered sum by `n!`. For each k the multiplicity across B is at most `τ(x)`. In the fixed-ℓ case it is at most `τ(x/ℓ)` and only `k≡−p mod 4ℓ` are counted. The ordinary short-interval moment

    Σ_{m∈I} τ(m)² ≪ |I| L^{C₀},    I⊂[1,p],   |I|≥p^.12

suffices in either case. For clarity, remove from m the prime factors greater than `p^.1`, at most ten with multiplicity; pack the rest successively into maximal consecutive blocks of product `≤p^.1`. Each consecutive pair of blocks has product `>p^.1`, so at most 21 blocks suffice. Taking the largest divisor count gives `τ(m)²≪Σ_{d|m,d≤p^.1}τ(d)^{42}`. Sum over I and use `Σ_{d≤p}τ(d)^{42}/d≪L^{O(1)}` by Euler products. The intervals for x or `x/ℓ` have lengths comparable to K or `K/ℓ`, respectively. Discarding occurrences with `τ(x)>L^C` costs at most `O((K/A)L^{C₀−C})`, with `A=1` or ℓ, using `τ(x)≤2τ(x/ℓ)` in the second case. Choose C large and divide the remaining incidence count by the multiplicity bound, increasing C in the statement as necessary. This proves (1)–(2). Finally **F determines k** since `k≡−p mod 4F` and `0<k<4F`. Thus the distinct-level lower bounds are also lower bounds on distinct F.

## 5. Comparison and remaining search (Assessment)

* [BANK §8](../z127/BANK.md) supplies many G with roots **at one fixed rich level**; [SCARCITY §§1–3](SCARCITY.md) (`10ae2ecab`) defeats universal payment with that richness or its fixed primorial. Here even the total divisor count of x can be taken polylogarithmic. Prices F **vary** on a power scale, and B runs over products from a pool whose harmonic mass is of order `log log p`; we do not ask for an exit at prescribed B. For fixed p a list of `p^{o(1)}` preassigned values of F cannot account for this supply. This does not say that the levels produced must include a successful one. No comparison of chamber minima with SCARCITY §3 is asserted.
* [REMDESC §17](../z116/REMDESC.md) pays an arbitrary prescribed odd factor d in Type I, at a level whose bound is quadratic in d. Here d is **selected**, not prescribed. In both types the paid price `Gd` exceeds the level by a power; for small ℓ even `d>k p^{2ρ}`. It is the *remaining factor*, not the whole lifted u, that lies below `k/2`. This uses a power-sized search in the paid variable z before testing any roots. It does not contradict §22 there, which concerns a prefix of forced levels, nor the `p=2521,k=11` fixed-x control of [CAP_ZERO §3](../z81/CAP_ZERO.md).
* After selecting one (1) per surviving k, the small-root search has exactly `2^n=L^{(3/2)log 2+o(1)}` distinct u per type per k. Even allowing **all** lifts, one may enumerate `r|V` against `G|BQ` in at most `L^{O(1)}` arithmetic tests per k, given the factorizations; across all levels this is `O(K L^{O(1)})`, not a polylogarithmic search at p. The last condition is an actual divisor in the indicated classes, not merely a supported word. A next test is to retain the selected product `Qz` but vary the small factor allocation freely: at the same k take **every** `Qz|F′|x` with `F′<p^{θ+ε}` and `G|F′`, and test `4F′²r²≡−TG mod k` on the actual divisors of `x/F′`. This changes the residual integer without preserving the planted split. No pointwise lower bound for such a hit is proved.

## 6. Three allocations per small prime, on the same V

**Corollary (PROVED).** Fix one (1) with the full sign rank of §3. For each of `T=p,1` the following menu gives `≫_ε 3^n` distinct classes r up to sign mod k, hence more than `L^{1.64}` for large p. They can all be lifted to `0<r<(n+1)k` giving **distinct u**, each with the same final test `r|V`:

    w | B,     G | QB/w,     4F²r² ≡ −T G w² mod k,     (r,w)=1,
    F′=F/w,    d=F′/G,       u=d r.                                  (7)

Indeed each prime of B may occur in w, in G or in neither. Reserve s independent sign columns among the `n+1` in §3, including Q (nonzero by its Jacobi sign). Allocate the other `n+1−s` primes freely, and take a subset of the reserved primes in G to supply the required sign, none in w. Each of these `3^{n+1−s}` choices gives `2^{s−1}` root classes up to sign. Distinct choices give disjoint classes: `G w²≤Q B²<k` eventually, and the integer `G w²` determines G and w by squarefreeness. Recall `s=O_c(1)`.

For each class choose its representative `0<r₀<k/2`. Among `r₀+j k` for `0≤j≤n` one is coprime to w: each prime of w is `>n`, prime to k and forbids at most one j. Equal u would force equal G by `4G u²≡−T mod k`, `G<k`; then the reduced fractions `r/w` would be equal. Thus the lifts are distinct. Here `F′≥Q z>k p^{3ρ}`, `d≥z`, and `F′²(n+1)²k²=o(p)`, so the §1 bounds still give compact states. Apply §1 with `F′,wV` in place of `F,V`: the test is `r|wV`, exactly `r|V` by coprimality. Allowing unrestricted lifts, the coprimality costs **no** payment in this menu: if `r|wV` before imposing it, divide r and w by their gcd. This preserves u and G and the congruence, and leaves a divisor of V. The short lifts constructed above are not asserted to pay.

**Across levels**, at either fixed type there are at least `K p^{-o(1)}` distinct prices Gu: each price has `p^{o(1)}` divisors, and its divisor `F′` determines k by least positive residue. Since `G≤Y p^{o(1)}`, there are at least `(K/Y)p^{-o(1)}>p^{ε/5}` distinct u. In the fixed-ℓ variant the corresponding lower bound for both quantities is `(K/ℓ)p^{-o(1)}` since G is a divisor of B or ℓ times such a divisor. These bounds already follow using `w=1`. The enlarged per-level menu is still polylogarithmic; neither the number of roots nor the size of the paid part controls which classes contain an actual divisor of V.
