# ROUND — many errors at one fixed prime, and the change of height

## §0

Result: At every sufficiently large hard prime, one can plant simultaneous factors and a separate last-error residue on signed [PIVOT](../z121/PIVOT.md) §7 chains. The decoders in §§3–4 use the chain only to read a planted key or pair of keys; their outputs depend only on p and the keys. The W-counts are planting counts independent of success. No payment is forced. At each p one common partial payment on many changing signed labels can fail all their Type II tests (§7); §§5–6 give density-one obstructions.
Label: PROVED relative to PIVOT §7 and its inputs (in particular Dirichlet GRH, Lean-checked as reported in [LIT_SCOUT](../z84/LIT_SCOUT.md) §2, unrefereed), standard van der Corput derivative tests / Erdős–Turán, the divisor bound, and the Elsholtz–Tao parametrization in [WILD_ES](../z78/WILD_ES.md) §6. §5 elementary, §6 also the prime number theorem (a Chebyshev bound suffices). §7 final paragraph only: CONDITIONAL also on rational-point truncated Vojta and Hu's deduction.
Scope: A multiplication of *sources* of an existing payment, not a lower bound for payments. The chains and signs up to the last site are genuine. The shear and divisor decoders are arithmetic changes, not additional active (7) steps. No result asserting ES or eventual ES.
Review: Cross-model [Opus 5.5](../../data/z122/xreview/REVIEW_ROUND_OPUS.md) at `6b877dce3`, ACCEPT-WITH-FIXES on `7815b8e15` plus delta through `e1413de71`, §§0–8. F1–6 applied. Proofs and symbolic identities checked, including independent ET decoder replay at primes 1 mod 4 below 6000; upstream PIVOT, activation, GRH prime counts, ET classification and conditional Hu input taken as cited. No finite replay of asymptotic parameters or priority check beyond ET.
Triage: BARRIER-SCOPED (§§5–6), METHOD-CX (§7), otherwise NULL for ES.
STATUS delta: none

|Screen|Check|
|---|---|
|F1 odd squares|The signed construction needs negative characters on extra sign factors; the Jacobi character of an odd square cannot provide them. No assertion about its mixed solutions.|
|F2 numerator 8|All resets use the actual factor 4, with no even-multiplier condition for II; `p=241=4·62·1−(62+1)/9` has odd multiplier 1. No inference at 8/241 or 8/131.|
|F3 composite zeros|The sign factors and activation are at prime level, and the coverage of *all* triples in §4 uses the prime-input ET classification, not a claim at 4545.|
|F4 restricted zeros|Both types, both B exponents and the ET cofactor are free. The argument does not infer a hit on ★ (e.g. at 409), the López line (2521), or a split field (3361).|

**Screening.** In §§1–4 `p` is prescribed throughout, including in the estimates. There is no average recovery step. B3's subpower-fibre hypothesis fails for the **number of sources**: one specified solution has power-many sources solely by the redundancy of planting; their number gives no evidence that a solution exists. The actual charged split remains at B2. All large-prime averages in §§5–6 are for scoped obstructions only.

## 1. What a long chain can be made to contain

Use [PIVOT §7](../z121/PIVOT.md), including its schedule `H=log p`, `E_i=100·20^i`, `J` largest even integer with `20^J≤H^{1/4}`, `t_i=4^{i+1}`, `T=t_J`, `L=4T`. Use its notation

    q=4st−1,   Q=4uv−1,   w=qu−pt,   r=4vw−q,
    q′=δQ,     u′=q/(vδ),  t′=4t,    w′=4w−q/v=r/v.                 (1)

Write `W=w_J` and `q_*=q_J`. Use the following large interval, in place of `W≈p^.4`:

    Z=√p H^(−2E_J),                 Z<W<2Z.                         (2)

Both ends of this interval are `p^{1/2−o(1)}`. Most importantly, W can be **much larger** than the input label. A label exposed on a chain means simply a positive divisor of a specified diagonal, **not** a payment.

**Theorem A.** In each of the following three rows one can additionally prescribe:

* pairwise coprime odd `M_i≥1` for the even sites `0≤i≤J`, of product M, and require `M_i|q_i` simultaneously;
* `W≡R mod B` for any odd `B≤p^κ` prime to M and any integer R, with some fixed `κ>0` sufficiently small for the row (depending also on ε if present);
* in rows 2,3 a further **arbitrary odd** `1≤m≤2√p`, possibly sharing factors with the other data, and require that

      m | q_* + 4Tℓ,       0≤ℓ≤p^{θ+o(1)}.                          (3)

Here ℓ is a last change of `s_J` by ℓ, not a change to `p`. In row 1 there is no such change. In each row the number of **distinct W** satisfying all requirements on such chains is

    ≥ p^{θ−o(1)}/(M B²).

|row|θ|allowed M|
|---|---|---|
|1|`1/2`|`M≤p^{1/2−ε}`, fixed `0<ε<1/2`|
|2|`1/4+ε`|`M=1`, fixed `0<ε<1/4`|
|3|`2/5`|`M≤p^{1/3}`|

The constructed chains have `χ_p(q_i)=−1` at each site, least activation, `p>16 max(w,r)²` and strict drops through site J of PIVOT §7, in particular `Θ(log log p)` changes of diagonal. No restriction on the factorization of the `M_i`. In (3) the sheared diagonal is an auxiliary integer; no activation claim about it is made.

## 2. Simultaneous construction and short-arc rounding

**Preparations.** Work before PIVOT's sign rescaling. Use the same `q_0≡−1, u_0≡1 mod L`, choices of `v_i` and `h_i`, and recipe for `δ_i`, but take the distinct `5 mod 8` primes `b_i` up to `H^{1.2}`. Avoid the prime factors of `MB` in **all** the schedule primes. There are `O(H)` to avoid, so the fixed-AP PNT for `b_i`, PNT for `v_i`, and PIVOT's GRH count for `h_i` still suffice. Indeed `L=H^{log 4/(4 log 20)+o(1)}` and the weighted count at `H^10` is `≫H^10/φ(L)`. We still have `δ_i≤H^{1.2·4^{i+2}}≤H^{E_i/5}`. The original size estimates and pairwise disjointness of the odd schedule primes remain available.

PIVOT's integrality and sign-factor conditions define one progression per seed variable of moduli `p^o(1)`, before adding our new conditions. For even i, `q_i` is an affine function of `q_0` with slope a unit modulo MB, by the two-step recursion in PIVOT. Similarly `u_J` is affine in `u_0` with slope a unit there. Thus all the `M_i` constraints are independent, and we can additionally impose

    q_J≡1,         u_J≡pT+R mod B.

These are conditions **before** sign scaling. The resulting progressions have steps `D_1=MB p^o(1)`, `D_2=B p^o(1)` respectively. The eventual multipliers `λ_i∈{1,h_i}` preserve the `M_i` conditions and W without needing to preserve either displayed residue separately.

**Arc.** Write `q_J=A q_0+C` before scaling, with `0<A=p^o(1)` and `|C|≤p^o(1)`. In fact `A≫H^{.8 E_{J−1}}` for large p: the slope is

    4^{J/2} ∏_{i odd<J}(v_i δ_i) / ∏_{i even<J}(v_i δ_i),

and the denominator has logarithm to base H at most `(1.2·20/399+o(1))E_{J−1}`. In row 1 use the whole interval `[√p,2√p]` for `q_0`. In rows 2 and 3 first choose a multiple F of m with `F≡−1 mod 4T` so that `x=(F−C)/A` lies in `[1.4√p,1.6√p]`. The step `4Tm≤8T√p` is smaller than the image length. Use `x−p^θ<q_0<x`. Then

    F=q_J+4Tℓ₀,      0≤ℓ₀≤A p^θ/(4T).

After scaling use `λ_J F` and `ℓ=λ_J ℓ₀`. This pins the sheared height while keeping a whole arc of different inputs, not merely one pair of factors after completing a square.

**Rounding.** By (1), with `α,β,γ` of size at most `p^o(1)` as in PIVOT,

    W=4^J (q_0−γ)(u_0−F₀(q_0)),     F₀(x)=(pt_0+αx+β)/(x−γ).

Write `q_0=q_c+D_1 n`, `u_0≡u_c mod D_2`. In progression indices the arc has length `N≍p^θ/D_1`. For the phase `f(n)=(u_c−F₀(q_0))/D_2` and fixed `k≥2`, at frequencies `1≤h≤p^{2κ}` the k-th derivative has absolute value

    λ ≍_k h √p (D_1/√p)^k / D_2.                                    (4)

We record why a fixed power of saving is available uniformly, even on the short arc and after paying for the large factors. With `B=h=1` and `α₀=log M/log p` the exponents of λ and `λ N^k` are respectively

    1/2−k(1/2−α₀)+o(1),             1/2−k(1/2−θ)+o(1).

Use a fixed integer `k>1/ε` in row 1, `k=2` in row 2 and **`k=4`** in row 3. In row 3 the first exponent is at most `−1/6+o(1)` and the second is `1/10+o(1)`. In all rows the first is negative and the second positive by fixed margins. Also N exceeds a fixed positive power. These margins survive, halved, throughout `B≤p^κ, h≤p^{2κ}` if κ is sufficiently small, by (4).

Use **iterated differencing**, not a one-shot high-derivative test at a fixed order. Suppose `p^η≤N≤p`, `λ≤p^{−η}` and `λN^k≥p^η`. At order `k>2` use the van der Corput inequality with shift length `R=⌊min(N,p^{−η/3}/λ)/2⌋`, a positive power of p or larger. Discard shifts below `p^{−η/4}R` at trivial cost. For all remaining shifts r the `(k−1)`-st derivative of the difference has constant sign and size comparable to `rλ` by integrating the k-th derivative. We have `rλ≤p^{−η/3}` and `rλ(N/2)^{k−1}≫_k p^{5η/12}`, by either choice of minimum in R. The differenced arc still has length at least `N/2`. Thus the same three margins hold with smaller η at order `k−1`. At order 2 the normalized second derivative bound is `≪√λ+1/(N√λ)`. Induction gives normalized sums `≪p^{−c}` for some c independent of sufficiently small κ.

Take κ still smaller than `c/4`. Erdős–Turán gives discrepancy `≪p^{−2κ}+p^{−c} log p`. Restrict if needed to a fixed subarc of comparable length where `(q_0−γ)/√p` varies by a factor at most 1.2. A fixed subinterval of fractional parts of length `≍ Z/(4^J √p D_2)=p^{−o(1)}/B` now suffices for (2) using the next `u_0` on its progression. Thus at least `p^{θ−o(1)}/(MB²)` seed pairs work. Each W specifies `q_J u_J=pT+W`, giving only `p^o(1)` pairs by the divisor bound and injectivity of the two affine maps. This proves the claimed distinctness.

**Chain checks.** Before scaling `q_i,u_i` lie between `√p H^{−E_i/4}` and `√p H^{E_i/4}` as in PIVOT. Backwards `w_i=(q_i/v_i+w_{i+1})/4>0`, `w_i∼q_i/(4v_i)` for `i<J` since `w_{i+1}≤√p H^{−10E_i}` by (2) and induction. Thus each `w_i` is odd (`q_i,u_i` odd, `t_i` even), and each is `o(√p)`. Rescale as in PIVOT to make `χ_p(q_i)=−1`; for `i<J` the changed defect `λ_i v_i w_{i+1}` is in `(0,4w_i)`, and take the least v at J. These are strict drops since the next defect is below `4w_{i+1}`. The activation and compulsion claims follow from [REM §4](../z121/REM.md). The last error is not an endpoint estimate.

## 3. Changing height: what really pays at one prime

After the optional shear write

    F′=q_*+4Tℓ,      W′=W+4Tℓ u_J,     F′ u_J=pT+W′.                (5)

So a factor `m≡3 mod 4` of F′ buys *all* heights `W′` in the same congruence, not a single prescribed factorization of an integer on the right. For `C_m=(m+1)/4` a static exit is

    z | C_m²,        4T z ≡ W′ mod m.                               (6)

Indeed this is precisely `4z≡−p mod m` since m is odd. Split `z=sw` with `s,w|C_m`; set `t=C_m/s`, `v=C_m/w`, `u=(pt+w)/m`. These are positive integers and `4vw−m=1` by [REM §1](../z121/REM.md). In the unsheared case `m≪p^{1/2−ε}` this even resets W to a payment error `w≤C_m=o(W)`. No (1) claim about that last reset.

One can also decode at `X_m=(p+m)/4`, `Y_m=(pm+1)/4`: use opposite divisors modulo m of `pX_m` or `Y_m` for a completion after `1/X_m` or `1/(pY_m)` respectively, as in [ESCAPE §2](../z121/ESCAPE.md). All these tests use full factorization, not just signs.

**All Type II, without assuming any one line.** Use ET notation `a≤b`, `ce=a+b`, `p=4Dab−e`, `f=4Dac−1`. The denominators are `Dab,pDac,pDbc`. Then

    ef=p+4Da² ≤2p+e≤4p,

since `e≤a+b≤2ab` gives `p≥2Dab`. Thus **either e or f is ≤`2√p`**. The first is the ordinary `X_e` exit with opposite divisors a,b; the second is (6) at f with `z=Da²`. These recover the same given solution (for the first one use `ce=a+b`; for the second take `s=Da,w=a`). Consequently Theorem A row 2 plants that pivot label on chains with `≥p^{1/4+ε−o(1)}` distinct W and at most `p^{1/4+ε+o(1)}` last displacement. This same count holds for an unpaid label of the same size; the actual pivot test depends only on p and the label. If the smaller label is below `p^{1/2−ε}` no shear is needed, by row 1. Row 1 at the individual earlier even sites similarly permits simultaneous exposure of any **pairwise coprime** list of these labels of allowed product, together with the separate residue for W.

**Why this can miss.** Conditions (5)–(6) do not give independent trials at a fixed m: **every** exposed copy works or **none** works, since W′ is `−pT mod m` on all of them. Even if one controls W at every coprime B in Theorem A, the digit modulo m has no freedom there. In particular crossing from `W′<m` to `W′≫m` changes the multiplicity, not the cost of the missing divisor. For variable m, a different implication is needed.

## 4. No shear for II with a second split; one short shear for all I

Here the auxiliary factors are **keys for a second factorization**, not necessarily themselves pivot labels. The `2/5` key bound and underlying Type II divisor tests are Elsholtz–Tao's `f_II(p)≪p^{2/5+o(1)}` mechanism; the Type I letter bounds are inputs of their `f_I` argument (ET, arXiv:1107.1010). No novelty claimed for either. All keys can be read by taking divisors, with only `p^o(1)` possible keys and outputs per fixed tuple of terminal and sheared integers (not counting a search over ℓ). To read a possibly even key h from an odd integer, take a divisor and multiply by a power of two, retaining `h≤p`. The `O(log p)` possible dyadic exponents are included.

**II.** Read h from `q_*` alone. Try `h=e` as above, or a factorization of h into two of `D,a,c`. Each pair leaves only a divisor test:

* `D,a`: factor `p+4Da²=ef`;
* `a,c`: factor `pc+a=bf`;
* `D,c`: factor `4Dc²p+1=f(4Dbc−1)`.

Recover missing letters by the defining equations, checking all divisions, positivity and identities. This is the two-coordinate counting observation of PIVOT §4, now using it to select sources. A key `h≤p^{2/5}` always suffices for a given solution: if `e>p^{2/5}`, then `f≤4p^{3/5}`, so the smallest pair product is at most `((f+1)/4)^{2/3}`. In fact `ef≤2p+e` gives `f≤2p^{3/5}+1`, enough for the asserted bound. Row 1 with `M_J` the odd part of h gives `≥p^{1/10−o(1)}` distinct W without any shear. This is strictly a multiplicity conclusion conditional on the specified solution.

**I.** Write `a≤b`, `a+b=ce`, `4Dab=pe+1`, giving denominators `Dac,Dbc,pDab` ([WILD_ES §6](../z78/WILD_ES.md)). Here `x=Dac≤3p/4` is smallest since `pDab≥p` and at least one of the three denominators is `≤3p/4`. Put `f=4Dac−p>0`; then `ef=4Da²+1`. The two smallest of `a,c,D` are respectively `≤p^{1/3}` and `≤√p`. Expose the odd part of the first on `q_*` by `M_J`, and that of the second on `F′` by m, using row 3. The second split is now one of

    f | 4Da²+1       (D,a),      f | ap+c       (a,c),
    f | p²+4Dc²      (D,c).

The latter two follow by multiplying `ef=4Da²+1` by c or `4Dc²` and using `4Dac=p+f`. Recover the third letter by `p+f=4Dac`, then e,b as above, checking the identities. Thus the same Type I solution is recoverable from `≥p^{1/15−o(1)}` distinct W. This uses the information on **both** close diagonals, not a claim that small single pivot labels cover Type I.

The power counts are not a mass argument for nonemptiness. In particular, if there are no ES solutions then none of the second factorizations with these tests can produce an output. Planting all permitted keys at different sites or on different chains cannot change this implication.

## 5. What can pay before changing height?

A complementary obstruction is visible already at **one** step. This one does not bound the number of schedules, the length of the initial segment or the number of factors used for the repairs.

**Theorem B.** Put `H=log X`, `Y=H^60`. Outside `O(X/H^20)` inputs `p∈(X,2X]`, no launch in the following box can pay the static test on q or Q, or have a Type II `X_q` or `X_Q` payment:

* `q=4st−1, Q=4uv−1` both in `[X^.45,X^.55]`; `t≤H` a power of two, u odd;
* `v>1`, `v|q`, `0<r<4w`, `w=qu−pt`, `r=4vw−q`, `w′=r/v`;
* `t<w<q/Y`, `4t<w′<Q/Y`, both w and w′ odd.

For this statement at arbitrary integer inputs the tests mean precisely (6) at `m=q,Q` with `4z≡−p mod m`, and `X_m=Dab, m|a+b` respectively. By the fixed-AP PNT the exceptional proportion among hard primes is `O(H^{−19})`. The box applies simultaneously to every preterminal step `i<J` in Theorem A and in the original PIVOT §7 asymptotic construction, including after its sign changes for large p. Indeed `q_i,Q_i=p^{.5+o(1)}`, `w_i/q_i≪H^{−E_i}`, and `w_{i+1}≤√p H^{−10 E_i}` whereas `Q_i≫√p H^{.75 E_i}` by the pre-scaling bounds. The oddness follows as in §2. In particular these whole-diagonal exits cannot be forced by trying a cleverer seed in those ranges at each prime. This is **not** absence of Type I at X or Y, or of payments at other divisors.

**Small-remainder calculation.** At either label write

    (m,K,U)=(q,t,w)  or  (Q,4t,w′).

Then `U≡−Kp mod m` since `Q(q/v)=4tp+w′`. Here `K≤4H` is dyadic, `K<U<m/Y` and U is odd. Suppose first that the static test passes. Write `C_m=abD, z=a²D` by reducing `z/C_m` and using `z|C_m²`. For some integer k,

    U=4K a²D−km=4aD n+k,      n=K a−kb,
    4b²D U=K+m(K+4bD n).                                         (7)

Since `U<m`, k is nonnegative, and k=0 is excluded by oddness. If `n<0`, the last parenthesis is positive since `U>K`, so `4bD<K` and `4b²D<K²`. This contradicts `U<m/Y` in (7). When `n=0` we have `U=k=K a/b` with `(U,K)=1`, so `K|b, U|a`. At Q this is impossible since `C_Q=uv` is odd and `K=4t`. At q it gives `w|C_q`, so `q=4w(C_q/w)−1`. The condition `0<4vw−q<4w` then forces `v=C_q/w`, impossible with `v|q, v>1`.

Thus `0<n<b/Y` and `Ka≥b`. In dyads `a≍A,b≍B,D≍D₀` with `m≍M` one must have `A≫B/K`. For fixed b,D, each of `O(B/Y)` choices for n restricts a to one class modulo `b/(b,K)` and costs `O(AK/B)` possibilities. This gives `O(MK/Y)` tuples in the box. Each fixes one class of p mod m, costing `O(X/M)` inputs. Summing `O(H³)` boxes and dyadic K gives `O(XH⁴/Y)` inputs, without requiring the same data at different p.

**Ordinary Type II at these labels.** If `X_m=Dab`, `a≤b`, `a+b=g m`, then

    D a g ≪ X/M,       m | 4K D a²−U                              (8)

for `M≤m<2M`. The difference is nonzero by parity. For each `D,a,g,U` and divisor m in (8), b and p are determined. Put `Z₀=4K D a²`. Uniformly for these `Z₀`,

    ∑_{1≤U≤2M/Y, U odd} τ(|Z₀−U|) ≪ (M/Y) H^32.

Indeed `|Z₀−U|≤X^1.12` for large X. For any `n≥1`, `τ(n)≤4∑_{d|n, d≤n^{1/3}} τ(d)^5`: remove at most two primes above the cube root and pack the rest successively into blocks of product at most the cube root, starting a new block only if necessary. Six blocks would have three adjacent pairs each of product larger than the cube root. Use the largest divisor count of the at most five blocks (use 1 for an empty list). Now `d≤X^{1.12/3}<M/Y`, so each d costs `O(M/(Yd))` choices of U, and `τ(d)^5≤τ_{32}(d)` by the ordinary divisor moment inequality (encode five divisors at a prime by the successive subsets of the five exponents reaching each valuation). The harmonic sum is `O(H^32)`. This proves the estimate. The number of triples `D,a,g` is `O((X/M)H²)`, so even using `O(H)` values of K and `O(H)` dyads M the cost is `O(XH^36/Y)`, as required.

## 6. Releasing every split of the final product: a height threshold

The difference between many choices of W and many choices of p **per endpoint product** is important. Here we invert the counting argument, allowing arbitrary re-factorizations at that product. For clarity this is an independent proof for a scheduled family, not a claim about arbitrary backwards paths.

**Transfer.** Let `S⊂[1,Y₀]` be any pool of positive integers. Consider any `N∈S`, a fixed dyadic T, `N=pT+W`, `W>0`. For some `m≡3 mod 4` dividing N, require (6) with W in place of W′ and allow `W≤R m`, `R≥1`. This includes arbitrary new exponents on the chosen m. The number of possible p is

    ≪ R (|S| Y₀)^{1/2} log^C(2Y₀)                                   (9)

for an absolute C. Indeed each m and `z|C_m²` give one residue of W, hence at most `O(R)` choices. Put `F(N)=∑_{m|N} τ(m+1)²`. Then `∑_{N≤Y₀} F(N)² ≪ Y₀ log^{O(1)}(2Y₀)`: majorize the square by `τ(N) ∑_{m|N} τ(m+1)^4`, write `N=mn`, use `τ(N)≤τ(m)τ(n)` and Cauchy on m in each dyad. Only fixed ordinary moments of τ enter, bounded by the same subset encoding as in §5. Another Cauchy gives (9). In particular a tiny pool must access **large quotients W/m** on typical successful inputs; it is not enough to move off one prescribed m.

**Application.** Let `H=log X`, take `p∈(X,2X]`, and `j≍log H` subject to `20^j≤(log(2X))^{1/4}`. Start (1) at `q_0,u_0≤√X H^C`, `t_0≤H^C` dyadic, with any fixed C. Use the bands of PIVOT for the primes v (`H^{E_i}≤v_i≤3H^{E_i}` suffices). Allow **any** odd `δ_i≤H^{E_i/4}`, not just prime powers, as long as `V_i=v_iδ_i` at even indices are coprime to all the `V_i` at odd indices. There is no restriction on the number of prime factors of a repair. Keep `q_i≡−1 mod 4t_i` and integrality; no rounding or leastness is required. With `N=q_j u_j`, `T=t_j`, outside

    O(X exp(−j²/10))

inputs there is no static exit on **any** `m|N` with `0<W=N−pT≤m exp(j²/10)`. The original signed PIVOT construction and Theorem A are covered by applying this to their chains **before scaling**: the scaling leaves N fixed. A union over all such j costs at most `O(log H)` times the largest bound, still `o(X/log X)` since `j≍log H`. In particular at the endpoint of these chains on density-one primes the copies in §3 must really lose height or use a different pivot; this says nothing against the unbounded quotient allowed there.

**Pool size.** At a fixed schedule of v,δ the seed variables occupy at most one progression each modulo the products of the even and odd `V_i` respectively. To see the even statement start at the last even i with `V_i|q_i`, and read backwards by twos using

    q_{i+2}=4V_{i+1}(q_i/V_i)−δ_{i+1}.

At each step `4V_{i+1}` is a unit at the entire future even modulus, so the progression on the quotient lifts to a single progression on `q_i`, even when even-indexed moduli overlap. The odd statement ends with `q_1=4V_0 u_0−δ_0`. The product of the moduli is `X^o(1)`. Thus at most `O(XH^{2C}/∏V_i)` initial pairs can contribute. Each pair fixes N, and `N≤Y₀=X H^{O_C(1)}` since `q_{i+1}u_{i+1}=4q_i u_i−q_i/v_i`.

To sum the costs, fix `t_0` and both initial residues modulo `4t_j` at polylogarithmic cost. At a given prefix the next `u_i mod 4t_j` is known since the divisions are odd. After choosing `v_i`, the tie on `q_{i+1}=δ_i(4u_i v_i−1)` fixes δ in a **single odd class** mod `4t_{i+1}`. Consequently the sum of `1/V_i` over all permitted next choices, even dropping coprimality for this upper estimate, is

    ≪ (1/(E_i log H)) (1+E_i log H/(4t_{i+1})) ≪ 4^{−i}.

Use the prime upper bound on the v band and the harmonic sum in the δ progression. The product gives

    |S| ≤ X H^{O_C(1)} exp(−(log 4) j(j−1)/2+O(j)).

Summing (9) over the possible T proves the claim since `(log 4)/4−1/10>1/10`. The argument does not restrict exits after an unrelated new product, nor does it cost most of the **short** factors of N with `W/m` power-size. The genuinely free height in (5) need not obey (9) with this pool.

## 7. A simultaneous bank at **one p**, not just externally supplied labels

**Theorem C (same inputs as Theorem A).** For every sufficiently large hard p and **every odd** `3≤d≤p^.01`, one can produce a signed chain of Theorem A with two different negative labels `m_0=q_*` and `m_1|q_*`, both multiples of d and `3 mod 4`, both `≥p^{.43}`. The two budgets `C_{m_i}` have a common divisor z satisfying

    4z≡−p mod d,       equivalently 4Tz≡W mod d.                     (10)

Thus the static congruence modulo the common factor d holds **by construction**, with an actual divisor even of the *unsquared* budgets. Yet **neither** label pays (6), with **any** divisor, or the ordinary Type II `X_{m_i}` test. If `d≤(log p)^2` one can instead have `≫log p/log log p` different such labels in one chain, with the same z for all. There is no assertion of an obstruction at every chain. The main statement does not require checking Type I. This is a METHOD-CX for the shared lattice of §8: (10) on a shared budget divisor across many labels is not itself sufficient for payment. The estimates here count at fixed p, unlike §§5–6.

**Planting on a family of unknown co-factors.** Let A be the odd representative in `(0,2d)` of `−p/4 mod d`, and `B=A+2d`. They are coprime to each other and to d. Put

    K=(1+4dAB)²,     P=d K^l AB,

where `l≥1` is any integer with `P≤p^.095`. For `l=1`, `P≪d^9` suffices; for polylogarithmic d the indicated larger l is also possible. Construct as in Theorem A, row 1, with no W residue condition, avoiding the prime factors of P throughout. Use these conditions at the last **unscaled** diagonal q:

    q≡0 mod d K^l,        q≡−1 mod A,        h_J q≡−1 mod B.        (11)

The odd moduli are coprime, and `h_J` is already known when imposing them. This is exactly the same proof as for `M_J=P` with the zero class replaced by the one CRT class (11); the proof of the rounding estimate only uses the step. It gives `≥p^{.405−o(1)}` distinct W. Each final scaled diagonal `q_*` arises from at most two values of q, each fixing the initial `q_0` and hence the rounded `u_0`. So the number of different `q_*` is also `≥p^{.405−o(1)}`.

Use the labels `m_i=q_*/K^i`, `0≤i≤l`. They have the same negative sign as `q_*` since K is a square prime to p. They are `3 mod 4`. Take z=A if `λ_J=1`, otherwise B; since `K≡1 mod 4AB`, every `C_{m_i}` is divisible by z. Their size is `≥√p/K^l`. To ensure the displayed `p^.43` lower bound, take `l=1` when `d≤p^.01` (`K≪p^.06`); for `d≤(log p)^2` take `l=⌊.05 log p/log K⌋`. This proves the simultaneous partial lifts, including the sign and the shared divisor, on labels varying with the endpoint, not fixed before sampling.

**Removing all full hits.** There are at most `p^{.4+o(1)}` labels m in these ranges with **any** full static or ordinary Type II exit. Indeed the static rule of §3 gives Type II with denominator `p C_m`, and the ordinary test gives Type II with denominator `X_m` (all labels are `<p`). Each solution names only boundedly many labels. To see this Elsholtz–Tao bound directly, use §4: there are `≤p^{.4}` choices of h and at most `p^o(1)` solutions per h by its split tests, including the `h=e` case by factoring `(p+e)/4`. Thus the union of forbidden `q_*=K^i m` still costs only `p^{.4+o(1)}`. This leaves `≥p^{.405−o(1)}` choices as claimed. This use of an **upper** count does not assume any solution exists in the first place.

**All three pivots (conditional addition).** Under rational-point truncated Vojta and Hu's deduction `f₃(4,p)≤p^o(1)` ([HU §§1–3](../z108/HU.md), status caveats in [VOJTAINV §4](../z116/VOJTAINV.md)), also remove all m occurring in any solution as `X_m,pC_m,pY_m`, that is, remove a label if any of these is a denominator. There are at most nine labels per triple since each of the three functions is injective. This leaves the same supply and now even the three pivots of ESCAPE, both types included, miss on every chosen label. There is still no implication for unrelated labels at p.

## 8. Gap and next test (Assessment)

The useful regime in §3 is the opposite one: many reductions of W at *shorter* divisors. A candidate for a different lane is the following common arithmetic of the reductions. Choose a large planted odd M and write the actual endpoint `q_*=M d`; factor `W+Tp=q_* u_J`. For each factor `a|M` one can try (6) at the **moving** labels `m=a d≡3 mod 4`. Reducing first modulo d, every candidate ratio `x/y`, `xy|(ad+1)/4`, must satisfy the *same* equation `T x≡W y mod d`; it must then lift to the full product, not just independently modulo a if `(a,d)>1`. This uses a shared lattice for a whole list while allowing the budgets to vary. Theorem C of §7 defeats a lift inferred from just a common partial hit on a *prescribed* d. Theorem A allows M to contain an arbitrary prescribed odd bundle below the cutoff and W a separate prescribed residue, but does not choose d or prove a lift. A construction using only the already planted labels, with no arithmetic of d, gains no new constraint from repeating the exposures. No guarantee of even one exit at an arbitrary prime is obtained.
