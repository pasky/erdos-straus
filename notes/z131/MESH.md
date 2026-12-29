# MESH — a moving F-profile for the first whole-debt drop

## §0

Result: At every sufficiently large hard prime, use `w=log log p`, `η=w^−.02`, block count and moment order `⌈w^.1⌉`, and fill the profile at density 1. In any class modulo `B≤(log p)^.01`, actual first arrivals retain a share `≥exp(−o(w/log w))` of the total local-divisor weight. This tolerates deletions on the `exp(−c w/log w)` scale, **in that weight**. A squarefree first correction `g₀≤log p` costs at most an additional factor `g₀` in the weighted lower bound.

Label: PROVED relative to Dirichlet GRH (external Lean check reported in [z84 LIT_SCOUT](../z84/LIT_SCOUT.md) §2; unrefereed; deductions not formalized), its classical prime-character estimate as in [z129 SIGN](../z129/SIGN.md) §2, character orthogonality and partial summation (including prime counts in progressions under GRH), Mertens, Chebyshev's upper bound for primes, CRT, Stirling, Erdős–Turán, Cauchy–Schwarz (including the second-moment lower bound), Markov, Bonferroni, elementary binary entropy and cofactor bounds and [z129 CHARGE](../z129/CHARGE.md) §3's elementary unrestricted lock. No effective onset. We adapt [DENSE](DENSE.md) §§1–3, [FLIP](FLIP.md) §3.1 F-only and [COUNT](COUNT.md) §§2–3 at `7af65bd99` (see also [MICRO](MICRO.md) §2 for a fixed twist). We do **not** substitute growing parameters into their fixed-parameter conclusions. No reliance on a signed two-shift estimate or any subsequent exit.

Scope: Jointly selected levels, at a **fixed** p. The exhibited second minimizer has credit H; every second minimizer has credit a multiple of H (§2). Only one strict drop (`H>4b`), no compactness, no minimum over levels or ES conclusion. The share stated without the `g₀` loss takes `g₀=1`. The ordinary density bound after deletion, `L^{−(2 log 2−1)−o(1)}`, is weaker than COUNT's `L^−.2222` for multiples of B or `L^−.16` in classes, for different arrival profiles. The gain is the weighted deletion interface, not a better unweighted count. Numerically vacuous: already `L^.09>64` is used at the largest B, and even `w^.98<.002w/log w` in (4) requires `w>exp(600)` on the large-w branch.

Review: Cross-lab Opus [A](../../data/z131/xreview/REVIEW_MESH_OPUS.md) `1f0777176` and [B](../../data/z131/xreview/REVIEW_MESH_OPUSB.md) `cf9f8d3eb`, both ACCEPT-WITH-FIXES at `dd56f954c`. Both checked §§1–5 by hand, including the CHARGE interface, growing pivot constants, CRT errors, weight and deletion bounds. A replayed 160 toy pairs of minima (99 satisfying the lock inequalities), 30 negative controls and 1,050 CRT Fourier checks. B replayed 300 Fourier checks and 70 algebra/minimum toys (none satisfying the lock inequalities; 69 in range for the second level, 40 matching both minima). Both checked elementary moment inequalities numerically. No independent audit of GRH, the inherited prime estimates or CHARGE proof, numerical realization of the asymptotics, downstream uses or priority. Post-review edits not independently re-reviewed.

Triage: NULL (partial descent input).

STATUS delta: none.

|Screen|Where|
|---|---|
|F1 odd squares|No split auxiliary t of class 3 mod 4 at an odd unit square.|
|F2 numerator eight|4 is a square and `m=4H−1` is used in the lock identities. No even-factor constraint or prediction at 131,241.|
|F3 composites|Prime p used for character projections and exact gcds. No prediction at 4545.|
|F4 restricted|Not even an integral triple, much less ★, López or II₁ at 409,2521,3361.|

All sampling, also near squares, is auxiliary with p fixed. Counts of unpaid minima are not counts of ES solutions; no last divisor in the tied class is inferred.

## 1. Statement and deletion interface

Take p prime in `{1,121,169,289,361,529} mod 840`. At a direct level `0<k<p`, `k≡3 mod 4`, `x=(p+k)/4`, minimize debt over **both types and all lifts and credits**:

    T=1 or p,    G|x,   u>0,    k|T+4Gu²,    d=(u,x/G),   debt u/d,   credit Gd.

Use positive integers throughout, natural logs, and

    L=log p,   w=log L,   X=p^.05,   η=w^−.02,   S=1−η,
    N=⌈w^.1⌉,   h=S/N,   j=⌊hw⌋,   a=j/(hw),   J=Nj.

Let M be all primes in `[L^C,exp(L^S)]` except any set of reciprocal sum at most `w^.4`, where `C≥20` is any fixed constant, e.g. `10^9`. Use N successive blocks of width h in `(log log r)/w ∈[0,S]`, right-closed. Thus it is permissible to omit `⌈w^.3⌉` bands `(exp(y),exp(2y)]` by Mertens, also all primes dividing any `1+64pg₀s²` with `1≤s≤L` (at most `O(L²)` primes altogether). These optional exclusions serve downstream interfaces; all removals defining M are fixed before b varies. A profiled P is squarefree on M with exactly j primes in each block. Even `j≥1` is not enough for the proof: e.g. we use `hw≫log(Cw)+w^.4` with ratio tending to infinity.

Take **any** squarefree `1≤g₀≤L`, any integer `1≤B≤L^.01` and any class v mod B. On `ℬ={X<b<2X : b≡v mod B}` set

    F=b²+4pg₀,      W(b)=max_{y>0} #{profiled P|F : y<P≤2y},
    μ(E)=(B/X) #E,      ν(E)=(B/X) ∑_{b∈E} W(b)       (E⊆ℬ).

No coprimality of B, v, `g₀` is required. An arrival b admits two direct levels and Type II lifts (`T=p`) realizing the unrestricted minima with

    (credit, debt) = (1,H) → (H,b),
    k₀=(p+4H²)/t,          G=1,   u=H,
    k₁=(p+4H² b²/g₀)/m,   G=g₀,  u=(H/g₀)b,
    32X<m=Pq=4H−1≤64X,   g₀|H,   m|F,   P profiled,
    t,q prime,   L⁸<t≤L¹⁶,   t≡3 mod 8.

In particular `H>4b`. Let A be the set of arrivals in ℬ.

**Theorem.** Uniformly in the above choices at sufficiently large p (constants may depend on C),

    ν(A) ≥ g₀⁻¹ exp(−w^.98−O(w^.4)),        ν(ℬ) ≤ exp(O(w^.9)).     (1)

Here are the component estimates, usable also for deletions. Let `m_i` be the number of **distinct M-primes** dividing F in block i, `t_i=m_i/(hw)`, and use `0 log 0=0`:

    D(z)=1−z+z log z,       I(t)=∑_i h D(t_i),
    H_a(z)=z log z−a log a−(z−a) log(z−a)       (z≥a),
    Δ(t)=max_{0≤s≤N} ∑_{i≤s} h [H_a(t_i)−1].

Only use Δ for `W>0`, hence `t_i≥a`. For every such profile `Δ(t)≤I(t)` without exception (§4). For each profile with `∑ m_i≤100w`,

    μ(profile t) ≤ exp(−w I(t)+O(w^.4)).                              (2)

Except for a set of total `ν`-cost `O(L^−30)`, all b with `W>0` satisfy

    ∑ m_i≤100w,     W(b) ≤ exp(w Δ(t)+O(w^.9)).                     (3)

The number of such count profiles is `exp(O(w^.1 log w))`. In particular `I(t)` is **not** restricted to typical profiles in (2)–(3).

**Interface.** Write `d_*∼.002w/log w` (not the gcd d). If `log g₀=o(d_*)`, after deleting any set E with `ν(E)≤exp(−c d_*)` for any fixed `c>0`, one still has

    ν(A∖E) ≥ ½ g₀⁻¹ exp(−w^.98−O(w^.4)),
    μ(A∖E) ≥ L^{−(2 log 2−1)−o(1)}.                                 (4)

This also holds for deletion of a fraction `≤exp(−c d_*)` of `ν(ℬ)`, or e.g. if `μ(E∩{profile t})≤exp(−w I(t)−c d_*)` for every profile in (3). A global unweighted deletion `μ(E)≤exp(−c d_*)` is **not** covered: these estimates permit the arrival weight to concentrate on a doubled profile of ordinary mass `L^{−S D(2)+o(1)}` (§5). The unnormalized count in (4) has the extra factor `X/B`. The first bound in (4) still works for larger `g₀≤L` if the absolute ν-deletion allowance is divided by `g₀`; we do not then assert the second bound. The power bound for μ is proved in §5. In particular at `g₀=1`, `B` may be a product of `⌊.002w/log w⌋` primes in `(w²,2w²]` prescribing `B|b`, since `log B≤(.004+o(1))w`.

## 2. Supply with a prescribed squarefree coefficient

Fix a profiled P split for `−pg₀` at all its primes. We have

    log P ≤ J L^S ≤ w L exp(−w^.98)=o(L),    (P,Bg₀)=1.

Use split primes q (same sign) on `(Q,2Q]`, `Q=32X/P=p^{.05−o(1)}`, imposing already `Pq≡−1 mod 4g₀`. There are `≫Q/(φ(4g₀)L)` of them. Given this condition, their classes are relatively uniform among units modulo P, and separately at the coprime auxiliary moduli below, with relative errors `p^{−.025+o(1)}`. Indeed a log-weighted prime sum of a nonprincipal character of modulus D through Y has GRH bound `O(√Y log²(DY))` (with the classical corresponding error after subtracting the principal main term). On projection by the split character the extra twists remain nonprincipal by ramification at p. Apply character orthogonality and partial summation; the progression moduli including `4g₀` are `p^{o(1)}` and prime to p. We condition **before** the exceptional root estimate; losing `1/g₀` there by absolute subtraction from unconditioned counts need not work.

For the old lock take primes t in `(L⁸,L¹⁶]` with `t≡3 mod 8`, split for **`−p`**, and `t≢−1 mod r` for every odd prime `r|g₀`. Their reciprocal sum is `≫1/w`. In fact on the modulus `lcm(8,g₀)≤8L` the relative error for individual classes with the sign projection is `O(L·L²/L⁴)` up to powers of `log L`, uniformly from the lower endpoint. Equivalently, integrate the log-weighted bound by parts for reciprocal sums. The density before the independent sign projection is

    (1/4) ∏_{r|g₀, r odd prime}(1−1/(r−1)) ≫ 1/w.

For the last bound compare the factors to `1−1/r` (ratio `1−1/(r−1)²`) and use Mertens through L. The total reciprocal mass is also bounded above by a constant.

Write `m=Pq`, `H=(m+1)/4`. For each such t choose one orientation `p+4H²≡0 mod t` for which m is a unit, possible by the opposite roots. Also exclude `m≡−1 mod r` for every prime `r|(t+1)/4`; all these primes are odd, prime to `4g₀P` by construction and the lower cutoff of M. Among the conditioned q this costs a probability (of success) asymptotic to

    1/(t−1) ∏_{r|(t+1)/4 prime}(1−1/(r−1)) ≫ 1/(tw)

by the same product estimate through `L¹⁶`; the product notation ranges over prime divisors. For distinct t,t′ the joint probability is `O(1/(tt′))` by retaining just the orientations. Thus the number of usable t has mean `≫w^−2` and second moment `O(1)`. A proportion `≫w^−4` of the conditioned q works, by Cauchy–Schwarz. Keep only one such t, so `(H,(t+1)/4)=1`.

Take `0≤v<B` and the `2^{J+1}` normalized roots `z/m`, `0≤z<m`, of `(v+Bz)²≡−4pg₀ mod m`. For a frequency `1≤i≤L`, CRT bounds the absolute Fourier coefficient by

    ∏_{r|P prime} |cos(2π i z_r (B(P/r)q)⁻¹/r)|,

where `z_r` is one unit square root of `−4pg₀ mod r` and the inverse is modulo r. Translation contributes only a phase; the omitted q factor has absolute value at most one. Under uniform units q mod P each local factor has mean at most `1/√2` by the cosine second moment since `r>L`, independently. Thus averaging over all the conditioned q, before imposing the old lock, Erdős–Turán bounds the mean discrepancy by

    ≪ L^−1 + w 2^{−J/2} ≪ L^−.3

since `J=w−w^.98+O(w^.1)`. By Markov the fraction failing discrepancy `≤L^−.1` is `o(w^−4)`. The open interval `X<v+Bm(z/m)<2X` lies inside the unit range and has normalized length `≥1/(64B)`. Thus each of `≫Q/(g₀ L w⁴)` q provides `≫2^J/B` distinct b.

These are actual arrivals. Integrality of `k₁` follows by multiplying its numerator by `4g₀` modulo m and using `4H≡1 mod m`; `g₀|H` by the imposed class. Both levels are `3 mod 4` and in `(0,p)`. We have `t x₀=p(t+1)/4+H²`, so `(H,x₀)=1`, and

    x₁=H V,       m V=p+(H/g₀)b²,       (V,b)=1.

In particular `gcd((H/g₀)b,x₁/g₀)=H/g₀` regardless of common primes of H and b. In CHARGE §3 notation `R=Gu²≤p^{.2+o(1)}`, `x/k≤p^{.05+o(1)}`, both displayed debts are `≤p^{.05+o(1)}` and `k≥p^{.95−o(1)}`. Both left sides of CHARGE (2) are `≤p^{.7+o(1)}`; G is squarefree. This proves unrestricted minimality. At `k₁`, CHARGE's `D=H/g₀`, `W=b`. Its §3 equality case gives every minimizer as Type II with coefficient `g₀e²` and credit `g₀eD=eH` for some positive integer e, not necessarily the displayed representation.

Only `O(1)` primes `q=p^{.05−o(1)}` divide `F≪pL` for the same b over **all** the P. For each q the P lie in `(32X/q,64X/q]`. Counting each tuple `(P,q,b)` once therefore yields

    ν(A) ≫ (g₀ L w⁴)⁻¹ ∑_{P profiled, split} 2^J/P.                 (5)

At `r∈M` put `λ_r=(1+(−pg₀/r))/r`, using the Legendre symbol, and `λ_i` the sum over block i. Then

    λ_i ≤ hw+O(1),       ∑_i |λ_i−hw| ≪ w^.4.                        (6)

Indeed the full block sum for `1/r` differs from `hw` by `O(1)` apart from losing `O(log(Cw))` at the lower cutoff in the first block. The quadratic prime bias is `o(1)` on each full block by partial summation from `L^C` of the GRH log-weighted error for modulus `≤4pg₀` (a bound `O(L^{2−C/2})` suffices). Deletions are then charged at most twice their reciprocal mass. In particular `λ_i∼hw` uniformly. Sampling j times with weights proportional to `λ_r` in block i gives repeat probability `O(j²/(λ_i L^C))`. This remains negligible after summing over N. Dividing by the block factorials, the log of the sum in (5) is therefore

    ∑_i [j log λ_i − log(j!)] + o(1) = Sw+O(w^.4).

Here replacing `λ_i` by `hw` costs `O(w^.4)` by (6), and rounding and Stirling cost `O(N log w)` in total. This proves the first inequality of (1) without using any weight upper bound.

## 3. CRT accounting and the count profiles

A squarefree product of `O(w)` M-primes has logarithm `O(w L^S)=o(L)`, and there are at most `exp(O(w L^S))=p^{o(1)}` ordered lists, including all lengths up to any fixed multiple of w. For simultaneous F hits, each prime r admits exactly `r λ_r` residues, at most two, and is prime to B. The normalized count on the progression equals the product of the `λ_r` with absolute error `O(2^{#list} B/X)` for distinct primes. Even multiplication of the number of terms by `exp(O(w²))` leaves total error `p^{−.05+o(1)}`. This applies also to signed expansions by summing absolute errors; no modulus at p is used in these CRT counts.

The normalized second moment of W is `≤L^{6+o(1)}`. Expand two profiled divisors ignoring their location in log intervals, use the CRT bound on their union, and estimate the main terms by `∏_{r∈M}(1+6/r)` since each used prime has three membership choices. Also `μ(∑ m_i>100w)≪L^−100` by counting unordered choices of `k=⌊100w⌋` hits, at most `(2w)^k/k!` plus power-small error by (6). Hence this tail and any set of normalized mass `O(L^−100)` have `ν`-cost `O(L^−30)` by Cauchy–Schwarz.

For fixed retained counts specify the distinct hits and require no other hits. Use upper Bonferroni through the next even order after `10⁴ w` on the unlisted primes. The CRT errors over all lists and terms are summable as above. In the independent model with these local probabilities the no-hit product is at most `exp(−Sw+O(w^.4))` by (6), since the listed primes remove `o(1)` mass. At the first omitted order k the bound `(2w)^k/k!` for the absolute sum is negligible relative to `exp(−Sw)` (the ratio is at most `exp(w)(2ew/k)^k`). Like the no-hit product, this remainder **multiplies** the common product of the listed `λ_r` before summing lists; it is not an absolute error added to (2). Summing over ordered hit lists with factorial division gives the upper bound

    exp(−Sw+O(w^.4)) ∏_i λ_i^{m_i}/m_i!  +  p^{−.05+o(1)}.

Using the upper half of (6), replacing `λ_i` by `hw` in this upper bound costs in the log only `O(∑ m_i/(hw))=O(w^.1)`. Now `m!≥(m/e)^m`, including the zero-count convention, proves (2). The absolute error is harmless even at the largest rates since `wI(t)≪w log w` for retained counts.

## 4. A growing near-subset moment

Take moment order `n=⌈w^.1⌉`. At each retained profile with `m_i≥j` we prove

    (B/X) ∑_{b of this profile} W(b)^n ≤ exp(100w+n w (Δ(t)+h)).     (7)

The issue here is the dependence on n of both the number of possible spaces and the archimedean pivot bounds in FLIP §3.1.

Order the `m_i` hit primes arbitrarily in each block, dividing by `∏ m_i!`. At a given b the n ordered profiled subsets from any one maximizing dyad have log-products differing from the first by at most `ℓ=log 2`. Count all ordered n-tuples with this latter property, allowing repeated subsets. After recording their binary membership matrix, drop the requirement of no further hits of F: the listed primes need only divide F. For the main terms use `∏ 2/r` over the listed primes by CRT. There are at most `2^{100nw}` choices of matrices per ordered list, within §3's error allowance.

Subtract row one in each column from rows two through n, projecting each binary column to a vector in `ℝ^{n−1}`. For block i let `V_i` be the real span of all projected columns in that block and higher blocks, `d_i=dim V_i`, `d_{N+1}=0`. There are at most `(1+2^n)^{nN}` sequences of spaces, since each space has a basis of at most n projected binary columns. This costs `O(Nn²)=o(w)` in the log. For a fixed sequence, the unprojected columns in block i lie in a space of dimension `d_i+1` (preimage of `V_i`). Choose `d_i+1` coordinate rows giving an injective projection on this space. Each row on this block has exactly j ones. Hence the number of matrices is at most

    ∏_i binom(m_i,j)^{d_i+1} ≤ exp(w ∑_i (d_i+1) e_i),    e_i=h H_a(t_i).

Here the binomial bound follows from the binary entropy inequality, valid also at `m_i=j`. In particular `∑ e_i≤100ℓ` by `H_a(z)≤zℓ`.

For each matrix, choose pivots by extending the basis downwards from the highest block, taking `d_i−d_{i+1}` pivot columns in block i. Fix all nonpivot primes. The inequalities for the `n−1` projected log sums (absolute values at most ℓ) then confine each pivot log to a single interval of length at most `2ℓ·d₁!≤2n!`. Indeed a nonsingular `d₁`-row minor has nonzero integral determinant and all entries in `{−1,0,1}`, so each inverse row has sum of absolute values at most `d₁!` by the cofactor formula. If `d₁=0` no pivot is needed. The intervals may have arbitrary centers. Covering each by unit log intervals starting at or above the block's lower log-height `L^{(i−1)h}` after intersection, Chebyshev's upper bound gives harmonic cost

    ≪ (1+n!) L^{−(i−1)h}

for that pivot with weight `2/r`. There are at most n pivots, so the total constant costs `O(n² log n)=o(w)` in the log. Nonpivots can use the whole block and need not be distinct in the harmonic bound. Padding each block's mass `∑ 2/r` to at least 1, the product of these mass bounds to the nonpivot counts divided by `∏ m_i!` is `≤exp(2w+o(w))` by the exponential series and Mertens. These relaxations occur **after** CRT on distinct primes.

The pivot saving in units of w is `∑ (i−1)h(d_i−d_{i+1})=h∑_{i≥2} d_i`. Since the d's are nonincreasing,

    ∑ d_i(e_i−h) = ∑_s (d_s−d_{s+1}) ∑_{i≤s}(e_i−h) ≤ n Δ(t).

The uncharged first block contributes at most `nh`. The remaining terms have log at most `(100ℓ+2)w+o(w)<100w` eventually, giving (7). By Markov at `exp(w(Δ+h+300/n))`, the exceptional μ-mass is `≤exp(−200w)` per profile. Summing over at most `(101w)^N=exp(o(w))` profiles and using §3 yields the weight bound of (3). Finally the identity

    H_a(t)−1 = D(t)−D(t−a)−D(a)      (t≥a)

and nonnegativity of D give `Δ≤I`. Multiplying (2) by (3) and summing proves the upper bound in (1). In particular all these estimates are for the progressions themselves; none assume distribution *among* actual arrivals.

## 5. From a surviving weighted population to distinct arrivals

The first assertion in (4), including the deletion variants, now follows from (1)–(3): `w^.98`, `w^.9` and the log of the number of profiles are all `o(d_*)`. Discard also the exceptions of (3), and select a single count profile t retaining `ν`-mass `≥exp(−o(d_*))`. By (2)–(3), `I−Δ=o(1/log w)`. If s realizes Δ then

    I−Δ = ∑_{i≤s} h [D(t_i−a)+D(a)] + ∑_{i>s} h D(t_i).

In particular `I≤D(2)+o(1)`: on the prefix use

    D(a+y) ≤ D(2)+O(√D(y)+D(y))      (y≥0,  1/2≤a≤1).

For `|y−1|≤1/2`, use `1≤a+y≤2+|y−1|`, monotonicity on `[1,∞)` and `D(y)≫(y−1)²`; outside this interval `D(y)` is bounded away from zero and `D(a+y)=O(D(y))` uniformly by continuity and comparison at infinity. Sum by Cauchy–Schwarz on the prefix and use the displayed identity for its complement. Applying (3) on the selected set now gives the second part of (4), since `D(2)=2 log 2−1`; the exponent loss is `O((log w)^{−1/2})`. This uses no unweighted small-exception assertion at the first launch. ∎

The endpoint profile `t_i≈2` can carry `I≈Δ≈D(2)` in this ledger. Thus the `o(d_*)` comparison of weighted costs does not by itself give an unweighted count near `X/B`, nor does it remove any multiplicity from a further transfer to another debt.
