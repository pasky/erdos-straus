# REVERSE — a paid factor Gd larger than the level, before asking for the last divisor

## §0

Result: Fix `0<ε<.01`, `θ=1/(4√e)` (Euler's e), `η=ρ(ε)>0` exponentially small in `1/ε` (§2), `K=p^{θ+ε/2−4ρ}`. At every sufficiently large prime `p≡1 (8)` there are `≫_ε K/log^C p` levels `k∈(K,2K]` with a factor `F=Gd>k p^η` of the price `Gu` already dividing `x=(p+k)/4`. The paid part d of **u itself** is `≥p^{ε/4}`, not necessarily larger than k. At each such level the **same integer** `V=x/F` is tested against more than `log^{1.03} p` distinct root classes up to sign in each of Type I and Type II. Different levels use different F. If the least quadratic nonresidue `ℓ≤p^ρ`, at `≫_ε K/(ℓ log^C p)` levels even `d>k p^{2ρ}`.

Label: PROVED relative to prime-modulus Burgess, Mertens, quadratic reciprocity, van der Corput's derivative tests and differencing, Erdős–Turán, Koksma's inequality, Stirling and the classical upper/lower fundamental lemma of sieve theory (fixed dimension). Both the main assertion and the clause **at primes with `ℓ≤p^ρ`** are unconditional. To apply that clause to **all** sufficiently large primes `p≡1 (8)` use `ℓ≪log²p` by N. C. Ankeny, *The least quadratic non residue*, Ann. of Math. 55 (1952), 65–72, relative to Dirichlet GRH (external Lean check of GRH reported, unrefereed, [z84 LIT_SCOUT](../z84/LIT_SCOUT.md) §2; deduction not formalized). The restriction `p≡1 (8)` keeps 2 a residue so that both ℓ and all negative primes in §4 are odd. No numerical onset or novelty claim.

Result (§6, PROVED rel. §§1–4 and the elementary divisor bound, same GRH qualification): Reallocating B gives `≫_ε 3^n` distinct residual classes and distinct actual lifts u per type **per level k** (each selected (1)), still testing **the same V**, with `r<(n+1)k`. This unions several paid factors `F/w`, all still larger than the level by a power. It does not enlarge the divisor set of V.

Scope: Pointwise **partial** divisibility. The final `r|V` is still B2, a tied-modulus divisor event, restricted by the chosen split. Even the illustrative model for short lifts on a sample of the guaranteed size gives only `o(1)` expected hits (§5, Assessment only). No conversion of a subgroup into a divisor, no bound for the first successful level, no proof or disproof of ordinary ES.

Review: Cross-lab Opus, all ACCEPT-WITH-FIXES. At `0d5d15017`, [A](../../data/z128/xreview/REVIEW_REVERSE_OPUS.md) `b25dda8ff`, [B](../../data/z128/xreview/REVIEW_REVERSE_OPUSB.md) `7e2924ecd`, [C](../../data/z128/xreview/REVIEW_REVERSE_OPUSC.md) `d57e967b5` reviewed §§0–5, including §§1,3–4 by hand, A/B line by line; A checked §2, B checked the counts and derivative ranges but not the full iteration, C checked §2 at sketch level. Independent toy algebra replays included A's 400 random primes and 60 further inputs, B's 22,506 levels, C's 17,536 pairs and 316 chamber-range pairs. At `f1ce270e5`, [D](../../data/z128/xreview/REVIEW_REVERSE_OPUSD.md) `f05fbfdb3` checked the §0/§6 delta line by line only, with 7,548 toy identity checks (gcd reduction by hand, no toy divisor hit). No numerical test of asymptotics, independent audit of sieve constants or Lean verification, or priority check. Fixes applied below, not re-reviewed.

Triage: NULL for STATUS (positive method step, not a record on a listed quantity)

STATUS delta: none

|Screen|Where|
|---|---|
|F1 odd squares|The integral price F contains a prime Q negative at p; its sign excludes a rank obstruction on the entire level. No such prime on the units at an odd square. No exclusion of scaled solutions.|
|F2 numerator eight|`4x=p+k`, `4F²` is a square in every unit group here. No claim for 8/131 or 8/241, or extra even multiplier for the C-even zeros.|
|F3 composites|Prime p enters the sign supply and the unit tests. No integral Type II assertion at 4545, or at other composites.|
|F4 restricted primes|Neither ★ nor a López line nor `II₁` is required. No restricted prediction at 409, 2521 or 3361.|

No averaging over p, finite oracle menu, norm sufficiency, signed reflection or exchange of private large primes between shifts. The modulus of the final divisor test varies with the proposed solution ([FRONTIER](../../FRONTIER.md) §4), also near squares. The power count is **not** of solutions.

## 1. One residual integer for both types

Fix `0<ε<.01`, put `L=log p`, `U=p^{θ+ε/2}`, `Y=p^{θ+ε/4}` and `n=⌈(3/2) log L⌉`. There are sufficiently small constants `ρ,c>0` depending only on ε, with `ρ<ε/100`, and a constant C, for the following result. Put `K=U p^{-4ρ}`.

**Theorem.** For every sufficiently large prime `p≡1 (8)` there are `≫_ε K/L^C` distinct k in `(K,2K]`, `k≡3 mod 4`, all their prime factors `>p^c`, with

    x=(p+k)/4=F V,    τ(x)≤L^C,    F=Q B z,    U<Q z≤2U.             (1)

Here Q is an odd prime `≤Y` with `(Q/p)=−1`; B is a product of n distinct primes other than Q from `[L³,exp(L^.9)]`; `z` has all prime factors `>p^c`. Even `Q|z` is allowed for `Q>p^c`: F need not be squarefree, only QB. Since `log B≤nL^.9=o(L)` and `K/Y=p^{ε/4−4ρ}`, we have `Q B<k`, `F>k p^{3ρ}` for large p. We require the full sign rank of §3. For **every** unit T mod k the tests

    G | Q B,      0<r<k/2,       4 F² r² ≡ −T G mod k                 (2)

have exactly `2^n` pairs using the least representatives up to sign `0<r<k/2`. The r's are distinct, and so are the **actual lifts** `u=(F/G)r`. With `d=F/G`, they satisfy

    k | T+4G u²,       k≡−p mod 4Gd,       u=d r,        d≥p^{ε/4}.

Here `G` is squarefree; `4G u²≪F²k²≤p^{4θ+2ε−8ρ+o(1)}=o(p)` even for the largest lifts in (2). For `ℓ≤p^ρ` one may alternatively require **Q=ℓ** at `≫_ε K/(ℓ L^C)` levels, so even `d≥U/ℓ>k p^{2ρ}`. In particular one may take `η=ρ` in §0. This last assertion is about lifts, not the least representatives of u mod k.

**The exact step left.** Fix k and the same F,V for both types. Take `T=p` for II or `T=1` for I. In II put `a=1`; in I put `a=p`. In either case `J=(V+a d r²)/k` is a positive integer: reduce (2) using `4F V≡p mod k`, and cancel units. Directly,

    4/p = 1/x + 1/(p F J) + 1/((p/a) G V J / r²).                    (3)

**The last argument is integral iff `r|V`.** This and (3) apply also to any lift in the classes `±r mod k` with `0<r<p`, including every possible divisor of `V<p`. Indeed `k` is coprime to r by (2), and `k J≡V mod r²`; at a prime with `j=v_l(V)<v_l(r)`, one has `v_l(J)=j`. Squarefreeness gives `2j+v_l(G)<2v_l(r)` and `l≠p` since `r<p`. Conversely `r|V` gives `r|J`. For a successful II label the last two denominators are divisible by p; for I only the middle one is, since `p∤G V J` in I. In reverse form the test at `T=p` is exactly `k|p+4Gu²` and `k≡−p mod 4Gu`; at `T=1` replace only the first dividend by `1+4Gu²`. Thus there is no further square or alignment hypothesis on a **whole divisor r** satisfying (2). Merely taking prime support in V, or paying r in a different V, is not that test. No claim that denominator primes of the last rational argument divide the other arguments.

For the [z116 REMDESC](../z116/REMDESC.md) §1 chamber in II set `t=k`, `j=⌊J/r⌋`, `e=d(J−jr)`; in I set `t=(1+4Gu²)/k`, `j=⌊V/r⌋`, `e=d(V−jr)`. In both take `v=jt−u`. Substitution gives `4G(uv+te)=p+t` in II and `=1+pt` in I. For the short lifts (2) one has `t≡3 mod 4`, `0≤e<u<v`: in II `jt≥V/r−k>2u`; in I `j≥V/r−1`, so `jt≥(V/r−1)t>2u`, since `V/(r F k)→∞` by `F²k²=o(p)`. In both `d|e` and `e=0` is precisely the test above.

**Choice order.** First propose Q, B, z and the *entire* menu `G|QB`, `d=QBz/G`. For that paid factor F, the level is necessarily the least positive lift of `−p mod 4F`; it is not prescribed to be prime or to have a given prime factor. Sections 2–3 force its size, roughness and usable signs. This chooses a divisor k of each displayed `T+4Gu²` **after the paid part** of u, not after its as yet unfunded part r. The thinness and the size of the remaining search are discussed in §5.

## 2. A near-product with two rough entries

Fix Q and B as in §1, not yet requiring `(Q/p)=−1`. Write `Z=U/Q≥p^{ε/4}`. For `Z<z≤2Z` seek an integer y with

    K<k=4BQ z y−p≤2K.                                              (4)

There is at most one y since `4BQ z>K`. Uniformly in Q and B, there are

    ≫_ε K/(BQ L²)                                                   (5)

such pairs with both z and k free of prime factors through `p^c`. The y of (4) will be V. The reciprocal-arc argument below is in the spirit of [z120 RARETAIL](../z120/RARETAIL.md) §5.3, but it does not ask for a character sum in z.

**Discrepancy fact.** For sufficiently small fixed `ρ=ρ(ε)>0`, any `m,t≤p^ρ`, on any progression `z≡b mod m` in the z-interval, both lists

    (p+iK)/(4BQ t z),    i=1,2,

have normalized discrepancy `O_ε(p^{-10ρ})`. First allow `ρ≤ε/100` and frequencies `1≤h≤p^{20ρ}`. In progression indices the length is comparable to `N=Z/m`, with `p^{ε/5}≤N≤p^.16`; the reciprocal phase has size parameter `H=h(p+iK)/(4BQ t Z)` between `p^.8` and `p^.9` eventually. Write `H=N^w`, so `5≤w≤4.5/ε`. Use the classical q-th derivative test (van der Corput; see Titchmarsh, *The Theory of the Riemann Zeta-function*, §5.13), `q=2+round(w−1)`: the q-th derivative has constant sign and absolute value comparable to `λ=N^{w−q}`, with `N^{-3/2}≤λ≤N^{-1/2}`.

For explicit losses a weak version suffices. Put `D=⌈5/ε⌉+2`, `δ=1/(4D)`, `σ=δ 2^{-D}`. The normalized exponential sum is `O_ε(N^{-σ})`: after `q−2<D` differencings with positive shifts `a_i≤N^δ`, the second derivative has absolute value comparable to `λ∏a_i` by repeated integration, between constant multiples of `N^{-3/2}` and `N^{-1/4}`. The normalized second derivative bound is `O_ε(N^{-1/8})`. At each step back the normalized square is bounded by a constant times `N^{-δ}` plus the maximum normalized differenced sum, giving the stated σ. Take `ρ=εσ/200`. The Erdős–Turán bound is `O_ε(p^{-20ρ}+L p^{-εσ/5})=O_ε(p^{-10ρ})` independently of Q and B.

For coprime squarefree s,t with `st≤p^ρ`, count pairs with `s|z`, `t|k`. If `(t,4BQ)>1` there are none. Otherwise `z` is a unit mod t and in each allowed class modulo `st`, y lies in a fixed class `p/(4BQz) mod t`. Count y between the two real endpoints from (4) by differencing floors on this progression. Summing the two sawtooth errors costs `O_ε(Z p^{-10ρ})` by Koksma's inequality on each z-progression: the shift by minus the y-class representative divided by t is constant on each class `z mod st`, and the shifted sawtooth has uniformly bounded variation. The main length at z is `K/(4BQtz)`. The harmonic sum over the `φ(t)` allowed classes mod st is `φ(t) log(2)/(st)+O(t/Z)`, by partial summation. Thus the count is

    M φ(t)/(s t²) + O_ε(Z p^{-10ρ}+M/Z),    M=K log(2)/(4BQ).

Apply the classical lower fundamental lemma to `zk` on these pairs, at level `p^ρ` and cutoff `p^c` with c sufficiently small in terms of ρ. Indeed `(z,k)=1` by (4) and `z<p`. The local densities of divisibility by a prime l are `1/l` at `l|4BQ`, and `2/l−1/l²` elsewhere. The inverse products on subintervals are bounded by the dimension-two Mertens products, and the full surviving product is `≫1/L²`. Summing the errors through the level, even with fixed divisor-power weights and all splits `st`, costs `≪p^{ρ+o(1)}(Z p^{-10ρ}+M/Z)≪M(p^{-5ρ+o(1)}+p^{ρ−ε/4+o(1)})=o(M/L²)`, since `M≍ Z p^{-4ρ}/B`, `B=p^{o(1)}`, `Z≥p^{ε/4}`. Take `c=ρ/s₂` with any sufficiently large absolute `s₂>2` for the dimension-two lower fundamental lemma giving a positive constant times the product (as in [z84 BUDGET_MULTI](../z84/BUDGET_MULTI.md) §1.2). This proves (5).

## 3. Force the whole sign space on the resulting k's

Let the sign columns of a unit b be its Legendre signs at the distinct prime divisors of k, regarded as a binary vector. Since `4BQ|p+k`, for any prime `b|BQ` reciprocity gives

    (b/k)=(−k/b)=(p/b)=(b/p).

In particular `(Q/k)=−1` when `(Q/p)=−1`; this Jacobi sign weights the components by the parity of their valuations in k, not necessarily all once. If the columns from BQ fail to span the sign space, some nonempty product h of distinct primes of k has `(b/h)=1` for **every** `b|BQ` prime. For squarefree k the Q sign forces `h≠k`; otherwise `h≤rad(k)<k` automatically. In particular `k/h>1` in both cases. The following upper count is the reason to sift **both** entries in (4).

Fix B. Put `A=Q` if working with one fixed negative Q through `p^ρ`; put `A=1` if **pooling** all larger negative Q. The number of rough k in `(K,2K]`, `k≡−p mod 4BA`, that could have this obstruction for any allowed Q is

    ≪_ε K/(B A L 2^n).                                              (6)

Indeed write `k=f g`, with f the smaller of h and `k/h`. Then `p^c<f≤√(2K)` and for the n primes of B either `(b/f)=1` for all or `(b/f)=(p/b)` for all, by multiplicativity (no coprimality between f and g is needed). For fixed f, g is in one unit class modulo `4BA`. Its roughness gives at most `O_ε(K/(f φ(4BA)L))` choices. The harmonic sum of rough f under either sign prescription is `O_ε(2^{-n})`: fixing the class mod 4, reciprocity leaves a fraction `2^{-n}` of the unit classes mod B. On each dyad of size R in this range use `O_ε(R/(φ(4B)L))` rough integers per unit class mod `4B`, then sum over `O(L)` dyads. Both progression estimates are the ordinary upper sieve: in a unit class modulo m, at most `O_ε(H/(φ(m)L))` rough integers through H if `H/m≥p^{c/2}` here, by sifting to a sufficiently small fixed power of p below `p^c` (density `1/l` away from m, floor errors `O(1)` per divisor, level `p^{c/4}`). This length condition holds since `B=p^{o(1)}` and `√K/(4BA)≫p^{c/2}`. Also `φ(4BA)≫BA` since `b≥L³` on B and A is 1 or a single prime. This proves (6).

For fixed Q through `p^ρ`, (5) gives `≫K/(B Q L²)` **distinct** k: at fixed k, z is a rough divisor of x and there are `O_c(1)` such divisors, by counting prime factors with multiplicity. For the larger Q suppose their reciprocal sum through Y is bounded below by a positive constant. Sum (5) over them to get `≫K/(B L²)` distinct k, since now Q and z **both** are rough divisors of x. In both cases the relative loss from (6) is `O_ε(L/2^n)=O_ε(L^{1−(3/2)log 2})=o(1)`. In the pooled case the count discarded does not use a particular Q, so this is not charged once per Q.

For a surviving k write `s=ω(k)`. Of the `2^{n+1}` squarefree divisors G of BQ exactly `2^{n+1−s}` supply the sign vector making `−TG` square on every component. Each such G gives exactly `2^{s−1}` roots r in (2), by odd prime-power lifting, CRT and negation. If two pairs give the same r then `G₁≡G₂ mod k`, and if the same u then also `G₁≡G₂ mod k` since u is a unit. The bound `QB<k` proves injectivity in each case. Moreover `s=O_c(1)`, so the number of distinct G is itself `≫_ε 2^n`. The sign argument concerns the **whole menu of prices for fixed F**; it does not make V divisible by a particular r.

## 4. Many different paid factors F

As in [LEAST](../z127/LEAST.md) §2 without its lower cutoff, the negative primes Q through Y have reciprocal sum `≫_ε1`. Indeed Burgess gives `(1/2+o(1))p^β` negative integers through `p^β` for `β=1/4+ε√e/8`. Removing multiples of primes above Y costs at most `(log(β/(θ+ε/4))+o(1))p^β` by Mertens, less than half. Each remaining negative integer has a negative prime factor. The primes in B cost `O(n/L³)=o(1)` in reciprocal mass. Thus either the pooled argument of §3 applies, or the smaller Q have mass bounded below, in which case sum the fixed-Q argument. The extra multiplicity in this latter sum is `O(L)` since `Q|x`. For every fixed B we therefore have `≫K/(B L³)` distinct levels. Separately, when `ℓ≤p^ρ`, requiring `ℓ∤B` and fixing `Q=ℓ` gives `≫K/(B ℓ L²)`.

Do **not** freeze B in the conclusion. Sum over the stated products B, omitting ℓ if necessary. Their harmonic sum is `L^{(3/2)(1+log(.6))+o(1)}≫L^{.7}`: Mertens gives `(.9+o(1))log L` reciprocal mass in the interval, and at each of n successive draws the primes already taken remove at most `n/L³`. Divide the ordered sum by `n!` and apply Stirling. For each k the multiplicity across B is at most `τ(x)`. In the fixed-ℓ case it is at most `τ(x/ℓ)` and only `k≡−p mod 4ℓ` are counted. The ordinary short-interval moment

    Σ_{m∈I} τ(m)² ≪ |I| L^{C₀},    I⊂[1,p],   |I|≥p^.12

suffices in either case. For clarity, remove from m the prime factors greater than `p^.1`, at most ten with multiplicity; pack the rest successively into maximal consecutive blocks of product `≤p^.1`. Each consecutive pair of blocks has product `>p^.1`, so at most 21 blocks suffice. Taking the largest divisor count gives `τ(m)²≪Σ_{d|m,d≤p^.1}τ(d)^{42}`. Sum over I and use `Σ_{d≤p}τ(d)^{42}/d≪L^{O(1)}` by Euler products. One may take `C₀=2^{42}` from the prime term of that product. The intervals for x or `x/ℓ` have lengths comparable to K or `K/ℓ`, respectively. With `A=1` or ℓ the incidence count is `≫_ε K/(A L³)` before discarding. At `C₁=C₀+6`, discarding occurrences with `τ(x)>L^{C₁}` costs at most `O((K/A)L^{C₀−C₁})`, using `τ(x)≤2τ(x/ℓ)` in the second case. Divide the remaining count by the multiplicity bound `L^{C₁}`; `C=C₁+4` suffices in §1. This proves (1)–(2). Finally **F determines k** since `k≡−p mod 4F` and `0<k<4F`. Thus the distinct-level lower bounds are also lower bounds on distinct F.

## 5. Comparison and remaining search (Assessment)

* [BANK §8](../z127/BANK.md) supplies many G with roots **at one fixed rich level**; [SCARCITY §§1–3](SCARCITY.md) (`10ae2ecab`) defeats universal payment with that richness or its fixed primorial. Here even the total divisor count of x can be taken polylogarithmic. Prices F **vary** on a power scale, and B runs over products from a pool whose harmonic mass is of order `log log p`; we do not ask for an exit at prescribed B. That a list of `p^{o(1)}` preassigned F cannot account for the supply follows just from `F` determining k. This gives no inference of success and does not contradict SCARCITY. No comparison of chamber minima with SCARCITY §3 is asserted.
* [REMDESC §17](../z116/REMDESC.md) pays an arbitrary prescribed odd factor d in Type I, at a level whose bound is quadratic in d. Here d is **selected**, not prescribed. In both types the paid factor `Gd` exceeds k by a power; for `ℓ≤p^ρ` in the fixed-ℓ variant even `d>k p^{2ρ}`. It is the *remaining factor*, not the whole lifted u, that lies below `k/2`. This uses a power-sized search in the paid variable z before testing any roots. It does not contradict §22 there, which concerns a prefix of forced levels, nor the `p=2521,k=11` fixed-x control of [CAP_ZERO §3](../z81/CAP_ZERO.md).
* For one selected (1) per surviving k, **§1 alone** (`w=1`) has exactly `2^n=L^{(3/2)log 2+o(1)}` different short lifts u per type per k. For `G|QB` the ordinary test with this denominator asks for `u|x/G`, `4Gu²≡−T mod k`. Requiring `d|u` restricts that divisor set; the least representatives in (2) restrict it further. The paid factor gives the chamber condition `d|e`, not leverage on the remaining B2 event. Even allowing **all** lifts (§1), one can test `r|V` against `G|BQ` in at most `2^{n+1}τ(V)` arithmetic tests per type and k, given factorizations. The union in §6 still costs `O(3^n τ(V))` per type and k. Across the levels this is `O(K L^{O(1)})`, not a polylogarithmic search at p.

**Scale check (Assessment only; neither evidence nor an estimate on these integers).** In a toy model with least roots uniform in `(0,k/2)` and divisibility chance `1/r`, a short root gives on average `O(L/K)` expected hits by the harmonic sum. For the §6 lifts the model with the same uniform least roots and chance `1/r` gives at most that order since lifting only increases r. On a sample of size `≍K/L^C` (only the size guaranteed, one selected split per k), this gives `O(L^{1+(3/2)log 2−C})` for §1 and `O_ε(L^{1+(3/2)log 3−C})` for §6, both `o(1)` at the C above. This does not upper-bound the actual supply or its hits. For all lifts a different toy model, uniform unit classes for the divisors of V, gives at most `O_ε(τ(V)3^n/K)` per level since `φ(k)≍k` for the rough levels; even over K such levels this is only polylogarithmic. No random model controls the prescribed cofactor V.

**Next test.** Retain `Qz` and try **every** `Qz|F′|x` with `F′<p^{θ+ε}` and squarefree `G|F′`, testing `4F′²r²≡−TG mod k` on actual divisors of `x/F′`. Section 6 handles the allocation `F′=F/w`, `w|B`, `G|QB/w`, not the use of other factors from `x/F` that genuinely change the residual integer. No pointwise lower bound for a hit is proved.

## 6. Three allocations per small prime, on the same V

**Corollary (PROVED).** Fix one (1) with the full sign rank of §3. For each of `T=p,1` the following menu gives `≫_ε 3^n` distinct classes r up to sign mod k, hence more than `L^{1.64}` for large p. They can all be lifted to `0<r<(n+1)k` giving **distinct u**, each with the same final test `r|V`:

    w | B,     G | QB/w,     4F²r² ≡ −T G w² mod k,     (r,w)=1,
    F′=F/w,    d=F′/G,       u=d r.                                  (7)

This is only the union of §1's algebra applied to `B/w` with residual `wV` over `w|B`: coprimality reduces `r|wV` back to `r|V`. Each prime of B may occur in w, in G or in neither. The subproducts need not retain full sign rank. Instead, reserve s independent sign columns among the `n+1` in §3, including Q (nonzero by its Jacobi sign). Allocate the other `n+1−s` primes freely, and take a subset of the reserved primes in G to supply the required sign, none in w. Each of these `3^{n+1−s}` choices gives `2^{s−1}` root classes up to sign. Distinct choices give disjoint classes: `G w²≤Q B w≤Q B²<k` eventually, and the integer `G w²` determines G and w by squarefreeness. Thus `3^{n+1−s}2^{s−1}=3^n(2/3)^{s−1}` is a lower bound (reserved primes are excluded from w); `s=O_c(1)`.

For each class choose its representative `0<r₀<k/2`. Among `r₀+j k` for `0≤j≤n` one is coprime to w: each prime of w is `>n`, prime to k and forbids at most one j. Since T is a unit, `4G u²≡−T mod k` makes u a unit mod k too. Equal u would then force equal G by `G<k`; then the reduced fractions `r/w` would be equal. Thus the lifts are distinct. Here `F′≥Q z>k p^{3ρ}`, `d≥z`, and `F′²(n+1)²k²=o(p)`, so the §1 bounds still give compact states. Apply §1 with `F′,wV` in place of `F,V`: the test is `r|wV`, exactly `r|V` by coprimality. Allowing unrestricted lifts, the coprimality costs **no** payment in this menu: if `r|wV` before imposing it, divide r and w by their gcd. This preserves u and G and the congruence, and leaves a divisor of V. The short lifts constructed above are not asserted to pay.

**Across levels**, at either fixed type there are at least `K p^{-o(1)}` distinct prices Gu: each price has `p^{o(1)}` divisors, and its divisor `F′` determines k by least positive residue. Since `G≤Y p^{o(1)}`, there are at least `(K/Y)p^{-o(1)}>p^{ε/5}` distinct u. In the fixed-ℓ variant the corresponding lower bound for both quantities is `(K/ℓ)p^{-o(1)}` since G is a divisor of the varying B (each `B=p^{o(1)}` uniformly) or ℓ times such a divisor. As in §0, this assumes `ℓ≤p^ρ`; its extension to all large primes in the stated class is relative to Dirichlet GRH. These bounds already follow using `w=1`. The enlarged per-level menu is still polylogarithmic; neither the number of roots nor the size of the paid part controls which classes contain an actual divisor of V.
