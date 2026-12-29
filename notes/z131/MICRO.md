# MICRO — two whole-debt drops at smaller scales, and the large-prime loss

## §0

Result: At every sufficiently large hard prime p, two consecutive strict whole-debt transfers between unrestricted minima are possible uniformly in `exp((log p)^.95) ≤ X ≤ p^.05`, and down to `X=(log p)^1000` the same conclusion reduces to one multiplicity estimate (M).

Label: PROVED for `exp(L^.95)≤X≤p^.05`, `L=log p`, relative to the §1 inputs and the scale adaptations proved here in §§2–4. In conventional terms conditional on Dirichlet GRH (external Lean check reported in [z84 LIT_SCOUT](../z84/LIT_SCOUT.md) §2, unrefereed; deductions not formalized) and correctness of the cited Hughes [arXiv:2612.15815v1](https://arxiv.org/abs/2612.15815v1) machinery **including proof internals** (§§4–8, unrefereed) as adapted in CORREL §§2,6. GRH prime-character bounds are also used directly for the t-pool, q-equidistribution and the character modulo f in (6). Other inputs include PNT, Chebyshev's prime upper bound, Mertens including fixed progressions, CRT, reciprocity, Hensel, Erdős–Turán, Stirling, Bonferroni, Cauchy–Schwarz, Markov, Paley–Zygmund and elementary linear algebra.

Label (smaller scales): CONDITIONAL additionally on (M) for `L^1000≤X<exp(L^.95)`. The supply (2) and the upper estimates in §§3–4 hold throughout without (M). §6's further transfers are CONDITIONAL on the HEIR (1) Jacobi tests at every round; the implication uses [HEIR](../z130/HEIR.md) §§2–3 and [TWIST](../z130/TWIST.md) §4 at `a0563abc2` including their inputs and the rescaled uniformity in the modulus in COVER §2 below.

Scope: Three jointly constructed levels, not a transition from a prescribed level. Unrestricted minimum at each level, not over levels. Exhibited credits, not cumulative. Noncompact method; the last debt still has size `X^(1+o(1))`. §5 restates the classical Type II divisor condition on the high-multiplicity set that carries the incidences under failure of (1); no new obstruction. No third drop forced and no ES conclusion. No effective onset: `⌊a h w⌋≥1` already needs `w=log log X>1.5·10⁶`, the estimates use `w=o((log X)^(10^−6))`, and even one §6 round requires `log w=log log log X` about 120 on the large branch. No numerical claim at accessible sizes.

Review: Cross-lab Opus, all ACCEPT-WITH-FIXES. [A](../../data/z131/xreview/REVIEW_MICRO_OPUS.md) `e690ea105`, [B](../../data/z131/xreview/REVIEW_MICRO_OPUSB.md) `ff5ecdeac` and [C](../../data/z131/xreview/REVIEW_MICRO_OPUSC.md) `4f47e8b4d` checked the original §§0–5 at `cace352f9`, including the scale substitutions, twisted supply, locks, multiplicity gap, deletion bounds, input interfaces and numerical margins. A replayed 109 initial pairs, 819 exits and 545 sign checks (GRH summation and Erdős–Turán at sketch level); B brute-forced unrestricted minima in 14 toy chains; C replayed overlap and Jacobi identities, one toy chain and an 11,001-point profile grid. [D](../../data/z131/xreview/REVIEW_MICRO_OPUSD.md) `2391c2bc3` checked the §5 addition and §6 at `3a11f0c74` against their inputs, including the modified §4 margins and 553 exact divisor hits, treating the earlier argument as given. No independent audit here of Hughes, GRH, the internal CORREL adaptation, FLIP moment or COVER growth proofs, no asymptotic simulation or priority search. Post-review edits (including the simpler simultaneous tail use in §6) not separately re-audited.

Triage: NULL for STATUS (pointwise partial descent).

STATUS delta: none.

|Screen|Where|
|---|---|
|F1 odd squares|No split t in class 3 mod 4 at launch; the p-twist and the negative unit bit in CORREL would fail.|
|F2 numerator eight|4 is a square; `4bs−1` makes the product parity exact, even at 2. No additional even-factor prescription or prediction at 131,241.|
|F3 composites|Primality in the conductor projections, gcds and locks. No conclusion at 4545.|
|F4 restricted|Not even an integral triple, much less ★, López or II₁ at 409,2521,3361.|

All sampling, also near squares, is auxiliary with p fixed. Counts of unpaid states do not force a last divisor on a tied level. We use a growing family of actual divisors; the multiplicity problem below is at **one input**, not over primes p.

## 1. Statement

Let p be prime in `{1,121,169,289,361,529} mod 840`. At each direct `0<k<p`, `k≡3 mod 4`, `x=(p+k)/4`, minimize debt over all positive integral data

    T=1 (I) or p (II),     G|x,   u>0,     k|T+4Gu²,
    d=(u,x/G),     credit Gd,     debt u/d.

Use natural logarithms and put

    L=log p,   L^1000≤X≤p^.05,   l=log X,   w=log l,   Y=X l^(−.0025).

**Theorem.** There is an absolute `p₀` such that for every such prime `p≥p₀` and every `X∈[L^1000,p^.05]` with either `X≥exp(L^.95)` or (M) for **some** admissible choice in §2, there are at least `X l^−.41` distinct `X<b<2X` with three direct Type II lifts attaining the unrestricted minima, of (credit, debt)

    (1,H) → (H,b) → (bs,c),    H>4b,    Y<c<2Y.                     (1)

The second drop has factor `b/c>l^.0025/2`. For each b we may fix the first two levels, then choose s among at least `l^.14` distinct positive integers `≤l^.63`, each with `(4bs−1/p)=−1` (Legendre symbol with numerator `4bs−1`). For each such s we may prescribe c modulo any `D₀≤l^.001` coprime to `4bs−1` and in any open subinterval of `(Y,2Y)` of length `Y l^−.001`. In fact the levels and exhibited lifts are

    k₀=(p+4H²)/t,          G₀=1,   u₀=H,
    k₁=(p+4H²b²/g)/m,     G₁=g,   u₁=Hb/g,    m=4H−1,
    k₂=(p+4(bs)²c²/e)/n,  G₂=e,   u₂=(bs/e)c, n=4bs−1.

Here t is a prime split for `−p` in `(L⁸,L¹⁶]`, `32X<m≤64X`, g is a bounded odd prime dividing H and e is squarefree dividing b. Below, t without a subscript in the launch is this prime; `(t_i)` in §3 is a profile vector. M denotes a set of primes; (M) is the multiplicity hypothesis. `D(z)` and `H_a(z)` are functions, not the class modulus D₀ and initial debt H.

**Inputs and changes from [TWO](TWO.md) `1f084f40f`.** We import the profile theorem and small-prime tail of [CORREL](CORREL.md) `5b03c1cca` §§1,5,6, the random-shift lemma of [COVER](COVER.md) `34d59edc1` §1 and the unrestricted lock of [CHARGE](../z129/CHARGE.md) §3 at `a0563abc2`, with their dependencies. CORREL §6 takes the conductor saving on a **large** prime, not on the tiny marked bands. We use the profile theorem itself, not just its fixed `.55` instance.

Here §§2–4 re-derive the estimates at `l=log X` by adapting [DENSE](DENSE.md) `265005188` §§1–3 (including the [BIT](../z129/BIT.md) §2 pool at `a0563abc2`), [FLIP](FLIP.md) `a1ebe043f` §3.1's F-only moment, [COUNT](COUNT.md) `1aff9c7d1` §§2–3, [DUAL](DUAL.md) `dc66d2426` §§2–3 and COVER §§2–3. We do not import their fixed-scale conclusions at smaller X. These reviewed pins leave the ingredients used from the earlier versions unchanged in substance; sibling links resolve on integration. The loss `log p/log X` must be paid even though we are keeping p fixed. The F-only moment does **not** require the reciprocal arc estimate of FLIP §2.1.

## 2. A twisted incidence supply, before the multiplicity loss

Take `η=10^−6, τ=1−η, N=10⁶, h=τ/N, a=.65`. Split

    M=[l²⁰,exp(l^τ)]

into N blocks by `(log log r)/w ∈ ((i−1)h,ih]`. Only primes r are counted. Fix `δ=10^−10`. At **each** p,X choose g from one fixed finite set of odd primes so that for a set `M′⊂M` of retained primes,

* no `r∈M′` divides `1+64pgs²` for **any** integer `1≤s≤l`;
* the block sums over `M′` of `(1+(−pg/r))/r` lie between `(1−δ)h w` and `(1+δ)h w`.

Here and below the notation `(−pg/r)` means the Legendre symbol of `−pg` modulo r. To prove existence, in each block use the probability weights proportional to `1/r`, total before normalization `h w+o(w)` by Mertens (the first block loses `O(log w)`). For a fixed finite set of distinct candidate primes g the vectors `(g/r)` have Gram matrix `I+o(1)` in operator norm by fixed-modulus Mertens in progressions: the pairwise products are nonprincipal characters. Thus the sum of squared inner products against the unit vector `(−p/r)` is `≤1+o(1)`. In each block only `O(δ^−2)` g can give absolute correlation `>δ/4`. Moreover for `r∈M` eventually `r>(max g)l²` and `r<p`, so `r|1+64pgs²` selects at most **one pair** `(g,s)`: the integers `gs²` are distinct by squarefree part. The total reciprocal mass lost across g and s in the block is at most `h w+o(w)`. This excludes `O(δ^−1)` candidates at the threshold `δ h w/8`. The exclusions per block total at most `(16δ^−2+8δ^−1)(1+o(1))`. Fix a list of more than `2N(16δ^−2+8δ^−1)` candidates before varying p,X; some g survives all blocks. Delete the indicated overlap primes from M to form M′. This argument makes no assertion about the small-prime bias of `(−p/r)` itself.

Write `F=b²+4pg`. Call P profiled if it is squarefree on M′ with `j=⌊a h w⌋` primes in each block, `J=Nj`. Define

    W(b)=max_{y>0} #{profiled P|F : y<P≤2y},     ν(E)=X⁻¹∑_{b∈E} W(b)

on `X<b<2X`. For this p,X and any g,M′ meeting the two block and overlap requirements, let A consist of b admitting the first two rows in §1 with `m=Pq|F`, P profiled and q prime. Count all such incidences `(P,q,b)` once regardless of how many t work, allowing any t as in §1 (the pool below suffices for the lower bound). Write `I_b` for their count at b and `Q_b` for the number of distinct such q. We prove

    ∑ I_b ≥ X l^−.07001,             I_b ≤ Q_b W(b).                 (2)

A sufficient hypothesis for (1) is

    ∑_{b : Q_b≤l^.053} I_b ≥ X l^−.07002.                            (M)

This is a pointwise hypothesis at p,X for a single admissible g,M′ with the parameters and incidence convention just fixed, not a simultaneous requirement over the list. It is open at the polylogarithmic scale; no numerical or heuristic evidence for it is offered. All estimates are uniform in X and these choices. Indeed (M) gives `ν(A)≥l^−.12302`. If `X≥exp(L^.95)`, each counted q has `q=X^{1−o(1)}` since `log P≤J l^τ=o(l)`. Also `F≪p`, so `Q_b≪L/l≤l^(1/19)` up to a constant and (M) holds by (2). For a fixed q all possible P are in `(32X/q,64X/q]`, proving the second bound of (2). The key issue is the number of q **over all P combined**.

### Proof of the supply in (2)

Fix a profiled P split for `−pg`, i.e. `(−pg/r)=1` for every `r|P`. Use primes q split for `−pg` in `(Q,2Q]`, `Q=32X/P`. There are `≫Q/l` such q. They are relatively equidistributed on units modulo P and separately modulo each modulus `≤O_g(L^32)` used below. Indeed the log-weighted GRH prime-character error is `O(√Q log²(p A Q))` per class modulo A, including the splitting condition by a twist ramified at p (`p∤A`). Relative to the main term this costs `O(A L²/√Q)` up to logarithms, negligible as `Q=X^{1−o(1)}`, `X≥L^1000`; use partial summation for the counts.

We need `m=Pq≡−1 mod 4g`, so `g|H`. Adapt the old-lock pool of [BIT](../z129/BIT.md) §2 at `a0563abc2` with

    L⁸<t≤L¹⁶,    t prime,    t≡3 mod 8,    t≡1 mod g,    (−p/t)=1,
    t∤P,          ∑_{r|t+1, r odd prime} 1/(r−1) ≤ C_g.

Its reciprocal sum is `≫_g1`: before the last two conditions it is `(1/(8φ(g))+o(1))log 2` by the same GRH projection at t. Factors of P cost `O(J/L⁸)`. The weighted mean of the last sum before its cutoff is bounded even over all primes t of these sizes: `r>L` cost `O(1/L)` pointwise, and for `r≤L` the reciprocal t-mass in `−1 mod r` is `≪1/(r−1)` by GRH. Take `C_g` sufficiently large.

For each t fix one orientation of `p+4H²≡0 mod t` for which m is a unit (at least one works; this itself forces `t∤P` for a successful q). Impose this and `m≡−1 mod 4g` and exclude `m≡−1 mod r` at each prime `r|(t+1)/4`. These primes are odd and **none equals g**, since `t≡1 mod g`. If `r|P` the exclusion is automatic; do not impose it as a condition on q. All other tests are on units, jointly of modulus at most `4gt rad((t+1)/4)`. Their relative mass among split q is asymptotic to

    1/(φ(4g)(t−1)) ∏_{r|(t+1)/4, r∤P} (1−1/(r−1)) ≫_g 1/t

(product over primes). Distinct t,t′ cost `O(1/(tt′))` jointly by retaining only the orientations, of modulus `tt′≤L³²`. The number of qualifying t per q thus has first moment `≫_g1` and bounded second moment, so a positive fraction of q work. This handles both possible overlaps with P; it would be incorrect to assume `min M > max t` down to the smallest X.

Average over all the split q **before** these restrictions. Each m has `2^{J+1}` roots of `b²≡−4pg mod m`. At frequency `1≤i≤l` their normalized Fourier coefficient for `b/m` has absolute value at most

    ∏_{r|P} |cos(2π i z_r ((P/r)q)⁻¹/r)|

with either unit root `z_r` at r, by CRT omitting the q factor. For uniform units q modulo P the expected product is `≤2^(−J/2)` by independence and the cosine second moment (`r>l`). Relative equidistribution transfers this upper bound with factor `1+o(1)`. Thus Erdős–Turán gives mean discrepancy `≪l^−1 + w 2^(−J/2)=o(1)`. Except at `o(1)` of the q we get `≫2^J` distinct b in the desired interval, whose normalized length is `≥1/64`.

At a retained q the first two k are integral: `4g(p+4H² b²/g)≡F mod m`. Both are `3 mod 4` in `(0,p)`, and

    t x₀=p(t+1)/4+H²,     x₁=H V,     m V=p+(H/g)b².

Thus `(H,x₀)=1` by the excluded classes, and `(Hb/g,x₁/g)=H/g` since `(b,V)=1`. For the lock of CHARGE §3 in both rows `R=Gu²≤p^(.2+o(1))`, `x/k≤p^(.05+o(1))`, `k≥p^(.95−o(1))`, debt `≤p^(.05+o(1))`. Both left sides of its (2) are `≤p^(.7+o(1))`. With g squarefree these are unrestricted minima, not merely upper bounds.

Summing gives `∑ I_b ≫ (X/l)∑_{P split} 2^J/P`. In each block the harmonic mass of the split primes with weight `2/r` is at least `(1−δ)h w`. The j-th elementary symmetric sum is the j-th power of the mass divided by `j!`, up to relative `o(1)`, by a union bound for collisions in j draws (`r≥l²⁰`). Multiplying and applying Stirling gives exponent at least

    −1+τ a(1−log a+log(1−δ))+o(1) > −.07001

on l, proving (2).

## 3. Weighted deletion bounds at the changed scales

Use `D(z)=1−z+z log z`, `D_τ(z)=τ−z+z log(z/τ)` with `0 log 0=0`, and `λ=log 2`. Denote by `ω_M` the number of distinct M-primes, and set

    v=ω_M(b)/w,    t_i=ω_{M′,i}(F)/(h w),    I(t)=∑ h D(t_i).

Normalize ordinary counts by X, denoting the measure by μ. We may discard `ω_M(b)+ω_{M′}(F)>100w` at ν-cost `O(l^−2)`. The sum over `⌊100w⌋` unordered prime hits is `≤(3w+o(w))^{⌊100w⌋}/⌊100w⌋!` plus power-small CRT errors. Also `X⁻¹∑W²≤l^{6+o(1)}` by expanding pairs, using the lcm and bounding by `∏_{r∈M}(1+6/r)` (three membership choices, at most two roots). Apply Cauchy–Schwarz. Here and below any `O(w)` primes in M, their lists, residue choices of bounded size per prime, products and fixed powers thereof cost `X^{o(1)}` since `w l^τ=o(l)`.

**Counting profiles.** As in COUNT §2, at a retained `(v,t)` we have

    μ(profile) ≤ l^{−D(v)−I(t)+.000003+o(1)}.                       (3)

Indeed the b and F hits are disjoint, with local probabilities `1/r` and `1_{r∈M′}(1+(−pg/r))/r` at M-primes. Require the exact hit lists, then no other hits. Upper Bonferroni through the next even order after `10⁴ w` on unlisted primes has summable CRT errors `X^{−1+o(1)}` and the independent-model remainder `≤(4w)^k/k!` at the omitted order k is negligible against the no-hit factor. The latter is at most `exp(−(2−δ)τ w+o(w))` as removing listed primes costs `o(1)` reciprocal mass. Sum over ordered lists with masses `τ w+o(w)` for b and `≤(1+δ)h w` per F block, dividing by the within-list factorials. Stirling gives the bound since `D_τ(v)≥D(v)−η` and the perturbation costs `≤101δ` in the exponent.

**Weight.** Outside further ν-cost `O(l^−2)`,

    W ≤ l^{.00003+.693 I(t)}.                                       (4)

In FLIP §3.1's F-only moment replace F by `b²+4pg`, M by M′ and L by l, taking `ε=.00002`, `A₀=100`, `C=100`. The upper bounds needed survive: at most two roots per prime give the CRT bound `∏2/r` plus summable errors for distinct hit lists, and the same prime harmonic upper bounds hold on M′. Put `z_i=max(a,t_i)` and `H_a(z)=z log z−a log a−(z−a)log(z−a)`. The resulting exponent is `ε+Δ`, where `Δ=max_j ∑_{i≤j}h[H_a(z_i)−1]`, including empty prefix.

Indeed in a fixed J₀-th moment of near subsets the number of ordered hits is `O(w)` before the binary J₀-row inclusion matrix is counted. Subtract the first row and fix the column spans from each block upwards of dimensions `d_i`. At most `d_i+1` rows determine block i, each with `binom(t_i h w,j₀)` options where `j₀=⌊a h w⌋` (assume `W>0`). The `d_i−d_{i+1}` new pivot columns in that block have prime logs confined to intervals of length `O_{J₀}(1)` after fixing the nonpivots, by inversion of a nonsingular integer minor. Each costs `O_{J₀}(l^{−(i−1)h})` by the ordinary prime upper bound. The remaining harmonic masses divided by list factorials cost `≤l^{2+o(1)}`. Summation by parts gives moment exponent at most `300+J₀(Δ+h)+o(1)` (FLIP's `200+C`). Since `h≤ε/2`, take `J₀ ε/4>300+C+A₀` and apply Markov then the second moment above; all CRT errors use X, not p. Rounding costs `o(1)` uniformly in the retained profiles. Finally

    H_a(z)−1 ≤ .693 D(z)    (z≥.65).

The difference is strictly concave, with derivative `log(z/(z−.65))−.693 log z`, positive at 1.859, negative at 1.861. At 1.86 its value is `<−.00029` and derivative of absolute value `<.00011`; use the tangent. This proves (4) by nonnegativity and continuity of D.

On one v, any subset E of retained b with `μ(E)≤l^−β` thus has

    ν(E) ≤ l^{.00004−max{D(v), .307β+.693D(v)}+o(1)}.               (5)

Indeed in each profile take the smaller of the size bound and (3), using either (3) alone or powers `.307,.693` of the respective bounds to absorb (4). The number of profiles is `l^{o(1)}` at fixed N. In particular we may discard `v∉[.5,1.6]` at ν-cost `O(l^−.14)`.

**Rank.** At `n=4bs−1`, `1≤s≤l`, use the binary matrix of signs `(r/z)` for columns `r∈M` prime dividing b, rows all distinct primes `z|n`. Call a pair bad if the columns do not span the hyperplane orthogonal to the valuation parity vector of n. For each fixed s and `u=ω_M(n)/w≤1`, on retained profiles,

    ν(bad at v,u) ≤ l^{−D(v)−D(u)−(v−u)λ+.00005+o(1)}.             (6)

Here is the DUAL §§2–3 argument with the changed inputs and **no** column deletion. By reciprocity `(r/n)=1` for each column. An extra annihilator gives a squarefree divisor d of n other than 1 and its squarefree part, and `f=min(d,n/d)` is odd nonsquare `≤√n` with `(r/f)=1` for all columns. The condition `f|n` leaves one class of b mod f or none. It forces `j_f=ω_M(f)` n-hits, no b- or counted F-hits there (by M′). On M-primes outside f the b-positive, b-negative, n- and F-hits are disjoint. The first two split the harmonic mass `τ w+o(w)` equally up to `o(w)` by the GRH prime-character estimate for `(·/f)` of modulus `f≤√(8Xl)<X` and partial summation from `l²⁰`. Removing factors of f costs `o(1)` reciprocal mass. There is **no** analogous GRH estimate invoked here for `−pg` on M. The n-hit mass is `τ w+o(w)` and F masses are as in (3).

Repeat the list count of (3) with the extra modulus f. All b-hits must be positive, hence their list numerator gains `2^{−vw+o(w)}`. Put `m₀=u w`. For the n-list the factorial term after summing f is at most

    ∑_{j=0}^{m₀} l^{η+o(1)} (τ w)^j/j! · ((τ+o(1)) w)^{m₀−j}/(m₀−j)!
      = l^{η+o(1)} (2τ w)^{m₀}/m₀!.

Indeed the `1/f` sum for each j is bounded by the first factor using `1/(r−1)` at the j selected M-primes and the full harmonic Euler product outside M through `√(8Xl)` (cost `l^{η+o(1)}`). The no-hit exponential now includes n. Aggregate rounding errors `X^{−1/2+o(1)}` remain negligible. Stirling gives (6) after (4), since `3η+101δ+.00003<.00005` and the `I(t)` cost absorbs the weight. For a nonbad pair `(n/p)=−1` suffices to realize `−pe` as a unit square modulo n with a squarefree product e of columns: the target has product sign `(−p/n)=−(n/p)=1` and we lift through odd prime powers.

## 4. Match the sign profile to the available columns

We intentionally vary the profile of n with v **before** charging the sign exceptions; taking a fixed `.55` throughout would not cover the claimed loss in (M). Put

    r₀=min(.9,.2+.55v),    ρ=10^−4 ⌊10⁴r₀⌋,
    σ=ρλ−.006,    S=⌊l^σ⌋,    γ=ρλ−.0005.

For each of the at most `10⁴` grid values of ρ, apply CORREL §§1,5,6 separately with `L=log X=l`. Fix its `A=B=1`, multiplier list `[1,S]`, signs `ε_s=−1` (use the positive twisted sign) and Boolean test `F_ρ` **before varying b**. As in its exact variant (4b), `F_ρ` requires exactly `⌊ρw⌋−K` distinct primes in the part of M outside its K marked bands, with no restriction on other unmarked primes. Together with one prime per marked band this gives `⌊ρw⌋` distinct M-primes of n. Indeed `M⊂(l¹⁹,X^{1/w²}]` eventually and all bands lie in M. The independent-model probability for this Boolean test is `l^{−D_τ(ρ)+o(1)}` by Stirling; `D_τ(ρ)≤D(ρ)` since `ρ≤.9<τ`. Consequently outside `O(X l^{−σ+D(ρ)+o(1)})` b there are at least

    S l^{−D(ρ)−.0001}

choices of s with the required count and negative bit. We may demand that all these M-primes occur to exponent one: the extra exceptional set over all s costs `O(X l^{1−20}+X^{o(1)})` by CRT.

Write `E_ρ` for this exceptional set on the whole interval. Delete the union over v of `E_{ρ(v)}∩{b : ω_M(b)=vw}`, applying (5) on each intersection with `β=σ−D(ρ)−o(1)` for that ρ. The deleted ν-cost is `O(l^−.124)` after summing v. Here are the margins. For `R=.2+.55v` define

    f(v)=.307 [R λ−D(R)]+.693 D(v).

It is convex since `.693/v > .307·.55²/R`. At `.75` its value exceeds `.12727` and the derivative is between 0 and `.00046`. Its tangent thus gives `f(v)>.12715` throughout `[.5,1.6]`. When capped at .9 instead use `.307[.9λ−D(.9)]>.18`. Rounding ρ costs at most `.307·.0001 log(2/.4749)` by differentiation. Subtracting also `.307·.006+.00004` still leaves `>.124`. This is a bound for an arbitrary exceptional set on the whole interval; we did not condition a signed estimate on W or on v.

By (6) sum bad pairs at `u=⌊ρw⌋/w` over these s and delete b losing at least half the lower bound. On the v-profile this costs at most

    l^{−D(v)−(v−ρ)λ+.00015+o(1)}

in ν. Here `D(v)+(v−ρ)λ ≥ 1−2^(−.45)−.2λ >.129`, by minimizing over v. Thus at least `l^.14` nonbad choices remain per retained b, since `σ−D(ρ)>.15`. The numerical logarithm inequalities here and in §3 can for example be checked by the series `log y=2∑ z^(2j+1)/(2j+1)` for `z=(y−1)/(y+1)`, 40 terms with tail `≤2|z|^81/(81(1−z²))`, and the ordinary exponential series for the indicated power of 2.

**Rescaling COVER.** For each ρ take `L=l`, `A=10`, `K_cover=2` (its exponent K, unrelated to the number of CORREL bands). In §1 there, `C=19>2ρλ+γ+2`, and with `m₀=⌊ρw⌋` the grid errors for primes `r≥l²⁰` are `O((1+2^{2m₀})/l²⁰)=O(l^{1.26−20})`. In §2 there, `exp(l^τ)≤X^{1/w²}` eventually, so all lists of `O(w)` M-primes, their residue choices and CRT moduli have size or count `X^{o(1)}` in place of `p^{o(1)}`. We have already restricted `ω_M(b)≤100w`.

Specifically fix any correction e and product R of `m₀` exact n-factors from M with `(R,es)=1`. In the CRT classes `e|b`, `R|n`, `r∤n/r` for `r|R` prime, modulo `eR²`, the residues `n/r mod r` are independent uniform units. Thus for fixed s and D₀, switching the local roots of `−4pe` after multiplying by `D₀⁻¹` gives the independent punctured-grid shifts of COVER §1: the multiplier is fixed modulo each r if invertible, and a missing local root makes the implication vacuous. Other roots and the requested class only change the translation. No estimate at conductor p is used. Each class family costs `≤X/(eR)` plus summable rounding errors, and `∑1/(eR)≤∏_{r∈M}(1+1/r)²≪l²`. Use §1 with failure probability `O(l^−20)` and sum over these lists and `s,D₀≤l^{K_cover}`. This gives `O(X l^−10)` exceptions, negligible in ν by the second moment. Hence the spacing applies to **every** chosen correction e and class, even adaptively. As in COVER §3, writing `c=v₀+D₀ z` scales the requested interval by `1/D₀`, and

    D₀ n l^−γ ≤ 8X l^(.001+σ−γ) = 8X l^−.0045 < Y l^−.001.

We obtain `c²≡−4pe mod n` as prescribed. Then `k₂` is integral by `4bs≡1 mod n`, direct and `3 mod 4`, and `x₂=bs V₂`, `nV₂=p+(bs/e)c²`. Hence `(c,V₂)=1`, and CHARGE §3 applies with the same power bounds as in §2, proving (1) at this b.

Total deletion costs `O(l^−.124)` in ν. Under (M) this leaves `≫l^−.12302` in actual arrivals; there must be at least `X l^−.41` distinct such b by (5), since `.307·.41−.00004>.125`. This proves the theorem. ∎

## 5. What is missing at polylogarithmic X

Even at `X=L^1000` the unconditional-in-(M) estimates above give `≫X l^−.07001` incidences and `O(l^−.124)` total W-cost of the deleted set. But the elementary bound on `Q_b` there is only `O(L/l)`, **not** a small power of l. (M) asks for enough incidences off that high-multiplicity tail. Splitting q into a bounded number of primes in fixed positive log-scale bands would not by itself justify a moment bound: a counted product already has size `>32X` with P included, so adding even one more such factor exceeds the CRT counting length by a power. The near-subset moment used in §3 only covers the `X^{o(1)}` part. No estimate here forces a first arrival off the deleted set at that X.

**A tied test if the multiplicity loss really occurs.** One can in fact insist on `B=4g | b` throughout, using (M) restricted to those b. This costs just a bounded factor. In §2 count roots of `B²z²≡−4pg mod m` with `b=Bz`: multiplication by a unit leaves the cosine estimate unchanged and the normalized interval length is at least `1/(64B)`. Thus (2) still holds with its stated exponents by the slack there. The upper bounds of §§3–4 still apply by restriction, with no change in ambient normalization.

Thus restricted (M) implies (1) with its stated multiplicities and `B|b`. Throughout `L^1000≤X<exp(L^.95)`, failure even of unrestricted (1) forces

    ∑_{B|b, Q_b>l^.053} I_b ≥ (X/2) l^−.07001,

by subtracting `<X l^−.07002` from the restricted supply, using `l^.00001≥2` eventually.

Independently, if p fails ES then for **every** b with `B|b`, in particular those carrying this mass,

    −1 mod b is absent among the divisors of N_b=p+4g z²,    z=b/(4g).

This is the classical Elsholtz–Tao Type II divisor criterion (2013, Prop. 2.7; cf. [CONDITIONAL_ES](../../CONDITIONAL_ES.md) §1 Lemma 1.2), not a new necessary condition. The avoidance holds for every positive g,z under failure of ES, regardless of (M), `Q_b` or the sampling. Indeed if `n|N_b` and `n≡−1 mod 4gz`, put `n=4gz j−1`, `k=N_b/n`. Then `k≡3 mod 4` and `x=(p+k)/4=gz V` with `nV=pj+z`, `kj=V+z`. In our range `0<k<p` since `z<p` and `n≥4gz−1`, giving the [SIGN](../z129/SIGN.md) §1 Type II lift `G=g,u=z,d=z` of debt one. The identity itself needs no bound on z:

    4/p = 1/x + 1/(p g z j) + 1/(p g V j).

All squarefree subset products of the `Q_b` distinct q divide this same `N_b`, since `F=4g N_b` and `q∤4g`, but the available congruence is only `m≡−1 mod 4g`. Counting rules out coverage of **all** units by those products when `Q_b<log φ(b)/log 2=(1/log 2+o(1))l`, not a hit on any one target. The high-multiplicity alternative allows `Q_b` as large as order `L/l=X^.001/l` at `X=L^1000`, where counting alone is silent.

## 6. Inheritance

As in TWO §3 take TWIST §4 at `L′=w`, `w′=log w`, starting at `X′₁=Y`. We can require the first stage modulus `M′₁` to be prime to the chosen n. CORREL §§5–6 at `A=B=1` give `o(w)` distinct prime factors of n below `l¹⁹`, simultaneously for all `1≤s≤l` outside `O(X l^−2)` b. No change to the Boolean test is needed. Charge that exception by (5) with `β=2−o(1)` after the global deletions in §3.

Thus omitting all primes of n in the bank samples on `(w³⁰,2w³⁰]` and `(w⁴⁰,2w⁴⁰]`, both below `l¹⁹`, costs `o(1)` in the sampling means by PNT. The prime-character estimates here involve only the small bank moduli, not conductor p. TWIST §4 gives `log M′₁=O(w^.8(log w)⁴)=o(w)` so `D₀=M′₁≤l^.001` fits the §1 prescription on c; §4's simultaneous COVER bound permits choosing the bank after b,s. For `⌊.04 log w/log log w⌋` further rounds, given the current debt h starting with this c, take any `1≤j≤⌊(log w)²⌋` and `N′=4h j−1`. A new minimizing lift of credit hj with strictly smaller debt, ready for the next round if one remains, is available **if**

    (−p/f)=1 for every squarefree f|N′ on which (r/f)=1 for all primes r|hj.

This is the local compatibility test of HEIR §3, not necessarily a single bit. For `J′_i=⌊w^.8/(log w)^{6(i−1)}⌋`, the ratio `X′_{i+1}/X′_i=exp(−.001 J′_i)` and `log M′_{i+1}=o(J′_i)` give the required normalized length `X′_{i+1}/(M′_{i+1} N′)≥exp(−.002 J′_i)` as in TWIST. Since `∑ J′_i=O(w^.8)`, `log X′_i=l−O(w)` keeps all representatives in range and gives the same upper power bounds for the CHARGE lock as in §2. Even passage of all these tests leaves debt `X^(1+o(1))`.
