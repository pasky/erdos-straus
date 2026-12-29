# HUB — pooling the first coefficients with an inverse progression constraint

## §0

Result: For each sufficiently large hard prime, at least `X/(B L^.13)` distinct b in **any** prescribed class modulo B occur in `H→b`, a strict whole-debt decrease with `H>4Zb`, `B Z≤L^.472`, `Z≥1` (§1). At `B=1,Z=L^.47` retain this count with a second drop by `>L^.09/2`; separately, with smaller second drop there are `≥X L^.09` **distinct (terminal debt, last correction)** pairs (§5).

Label: PROVED relative to the inputs and adaptations in §§1–5. §§1–4 use Dirichlet GRH (external Lean check reported in [z84 LIT_SCOUT](../z84/LIT_SCOUT.md) §2; unrefereed), GRH prime-character bounds, PNT, Mertens, Brun–Titchmarsh, CRT, elementary moments, Stirling, Bonferroni, entropy, [CHARGE](../z129/CHARGE.md) §3, and the methods of [DENSE](../z131/DENSE.md) §§2–4, [MESH](../z131/MESH.md) §§2–4 and [COUNT](../z131/COUNT.md) §4. §5 also uses [CORREL](../z131/CORREL.md) §§1–5 (Hughes [arXiv:2612.15815v1](https://arxiv.org/abs/2612.15815v1) proof internals as adapted there, unrefereed), [COSINE](../z131/COSINE.md) §§3,5, [COVER](../z131/COVER.md) §§1–3, [HARMONIC](../z131/HARMONIC.md) §§2–3 and their inputs. All references at `471e59584`; no independent verification here of the analytic inputs. The congruence-pivot and simultaneous-profile ideas were also reached independently in the SMOOTH lane.

Separate result (§6): Profiled [TAIL](TAIL.md) §1 input at θ=.134 CONDITIONAL on (5), a one-sided, parity-sensitive prime correlation over **distinct** shifts of growing order, and relative to §§1–4 above and their inputs, [MANY](../z131/MANY.md) §§3–5 and its applicable inputs including COVER and CHARGE §3. The unsigned count and spacing deletions are PROVED rel. MANY's elementary/GRH, linear sieve, bounded-differences and spacing inputs and the adaptations below, **not** its (H). MANY and [SIDESTEP](../z131/SIDESTEP.md) (convention only) at `471e59584`. No derivation of (5) from GRH, sieves, or existing two-point estimates is known here; it already implies prime-cofactor existence for almost all b on the progression. Only the supply in TAIL (1) is addressed (`130bcbeec`, reviewed interface at `65863a2cc`); TAIL's further transfers remain conditional on its THREE inputs, and its fourth move needs also the open different-correction estimate (10).

Scope: Unrestricted minima over both types, all lifts and all credits **per selected level**, not over levels. The credit of an exhibited minimizer contains the preceding minimum debt. No cumulative credit, third drop here, or ES claim. Ineffective, numerically vacuous (even `L^(10^−8)>w` eventually requires `w` in the billions on the large-w branch).

Review: Independent cross-lab Opus, all ACCEPT-WITH-FIXES. Links resolve on integration.

* At `907df058f`, [A](../../data/z132/xreview/REVIEW_HUB_OPUS.md) `9522ec61b` checked §§1–4 line by line and §5 at the input interfaces; [B](../../data/z132/xreview/REVIEW_HUB_OPUSB.md) `135921fe8` checked §§0–5 line by line including §5's rank exponent. Both replayed the numerical margins and toy systems (A: 120 congruence pivots and 1,770 lifts; B: 300 pivots, 7,226 lifts and 2,551 rank/reciprocity cases). Neither checked §6.
* At `bdb26ccb5`, [C](../../data/z132/xreview/REVIEW_HUB_OPUSC.md) `7a1cbb554` and [D](../../data/z132/xreview/REVIEW_HUB_OPUSD.md) `3cf095818` checked the §0 addition and §6 line by line, including the §1 and TAIL `65863a2cc` interfaces. C checked (6)'s list-intersection loss at order-of-magnitude level. Both replayed exponents, cycles and reciprocity; C also the square screen and earlier constants, D the one-sided bound, lift identities and first-moment centering. Neither re-reviewed §§1–5 proofs, established (5), or audited downstream TAIL arguments.
* No independent reproof of the upstream inputs, re-audit of their post-review edits or these fixes, interval certification, asymptotic-scale test or priority check.

Triage: §§1–5 NULL for STATUS; propose WAVES and FRONTIER §7 update to the two-drop count: `H>4L^.47 b`, `b/c>L^.09/2` at `≥X L^−.13` distinct b, and separately `≥X L^.09` pairs `(c,e)` in row 2. Keep [TWO](../z131/TWO.md) for its extra prescriptions and [DUAL](../z131/DUAL.md) §5 for its larger drops. §1 improves COUNT §4's worst-case `.16` and range, not its `ω_M(b)>.575w` clause. §6 NULL (conditional reduction, not a STATUS target).

STATUS delta: none.

|Screen|Where|
|---|---|
|F1 odd squares|No launch prime t of class 3 mod 4 split for `−p` at an odd unit square. Nor is the negative bit of §5 available. In §6 at squares on unit labels, `E_s=−Y_s`; with the same unsigned supply `N≫T/w`, the even distinct sum is the falling factorial of N, `≥L^{−o(1)}T^{k′}`, contradicting (5).|
|F2 numerator eight|The coefficient 4 is square; `4H−1` and `4bs−1` are used literally. No even-factor assertion or conclusion at 131,241.|
|F3 composites|Prime p used in twists and exact gcds. No prediction at 4545.|
|F4 restricted|Not even an integral triple, much less ★, López or II₁ at 409,2521,3361.|

All sampling, also at near squares, fixes p. The large counts are of unpaid minima. An **upper** bound for tied divisor multiplicities in progressions here is not a last-divisor lower bound.

## 1. Statement

For p prime in `{1,121,169,289,361,529} mod 840`, put `X=p^.05`, `L=log p`, `w=log L`, `ℓ=log 2`. At direct `0<k<p`, `k≡3 mod 4`, `x=(p+k)/4`, minimize debt over positive integers

    T=1 (I) or p (II),     G|x,     k|T+4Gu²,
    d=(u,x/G),     credit Gd,     debt u/d.

Use the following fixed parameters:

    α=.0679,   Γ={primes g : L^α<g≤2L^α},   κ=.13,
    η=10^−8,   S=1−η,   M=[L²⁰,exp(L^S)] on primes,
    d₁=.8581894,   d₂=1−d₁,    a₁=.6478772,   a₂=.8907605.

Divide `[0,S]` into successive bands of lengths `S d_j` and each band into `⌈w^.1⌉` equal blocks. For the primes in M use coordinate `(log log r)/w`. Block i has width `h_i` and quota `⌊a_j h_i w⌋` in band j. A profiled P is a squarefree product on M with exactly these counts. Denote the sum of quotas by J. Put

    D(y)=1−y+y log y,   D(0)=1,   δ=η+S ∑ d_j D(a_j)<.061733,
    Jℓ/w → S ℓ ∑ d_j a_j > .4729.

Take `Z≥1`, integer `B≥1`, `BZ≤L^.472` and any class `v mod B`. Use normalized counting measure μ (mass `B/X` per point) on `X<b<2X`, `b≡v mod B`. Uniformly in `(B,Z,v)` at all sufficiently large p, at least `X/(B L^κ)` distinct such b occur as follows, **even after** deleting any set of μ-mass `O(L^−κ)` (it may depend on `p,B,Z,v`, with any fixed implied constant):

    (credit, minimum debt)  (1,H) → (H,b),   H>4Zb,
    k₀=(p+4H²)/t,          k₁=(p+4H² b²/g)/m,
    m=Pq=4H−1∈(32ZX,64ZX],      m|F_g(b)=b²+4pg,     g∈Γ,  g|H,
    P profiled,   q prime,   t prime in (L⁸,L¹⁶],  t≡3 mod 8,
    t split for −p,   t≢−1 mod g,   p+4H²≡0 mod t,   (H,(t+1)/4)=1.

**Notation.** In §§1–2 t and q are primes, m the label, H the initial debt. In §§3–4 t is a profile, `m_i` its block counts, `H_a` an entropy function and `q_j` a numerical slope. `S,M,D(·)` describe the first profile, `I,Δ,W_g` its rate and multiplicities. §5 uses a new prime set M′. §6 resets the profile, uses D for a bank product and T for a mean scale, not a lift type.

The main change from COUNT §4 (`.16`, `BZ≤L^.414`) is that a large local multiplicity now pays for a **common residue** of the divisors P as well as a common dyad; moreover, few g can simultaneously give a sufficiently atypical profile at b. A small local multiplicity need not pay for this residue. The different g contribute only `∑1/g`, not `#Γ`, in the lower bound.

## 2. Lower bound on occurrences

For each g count tuples `(b,P,q)` as in §1, once regardless of how many t work. Require `p+4H²≡0 mod t` and `(H,(t+1)/4)=1`. We claim a normalized count

    ≥ g⁻¹ L^{−δ+o(1)}.                                                (1)

Take profiled P split at every prime for `−pg` and use split primes `32ZX/P<q≤64ZX/P` with `Pq≡−1 mod 4g`. By MESH §2 there are `≫ZX/(P g L)` such q, relatively uniform among units modulo P, and a proportion `≫w^−4` satisfies the t condition. Indeed `log P≤w L^S=o(L)` eventually. The GRH prime estimate on the q dyad has relative error `p^{−.025+o(1)}` even in each class at the combined `4gP` or at `4g` times the auxiliary moduli in MESH §2. The projection twist retains ramification at p. The t test uses split primes for `−p`, excluding `t≡−1 mod g` so no gcd condition on H there conflicts with `g|H`; the mean `≫w^−2` and bounded second moment of MESH are unchanged.

Re-run DENSE §4's proof for the roots of `(v+Bz)²≡−4pg mod m` with `0≤v<B`, normalized as `z/m`. The fixed extra g changes only the local unit roots: as q runs over uniform units modulo P the CRT orientation switches are independent nonzero grids of orders the primes of P, regardless of the shift. The proof there needs `Jℓ/w>.472+ε` for some fixed ε and `r≥L²⁰`, not fixed block count. For clarity, its failure probability for the lower bound `≫2^J/(BZ)` roots in the target arc of length `X/(Bm)≥1/(64BZ)` is `o(w^−4)`, before imposing t: take `ε=.0005` (not DENSE's ε), `λ=L^−.47225`, reserve `K=⌈10/ε⌉=20000` switches and put `R=2^{J−K}`. Then `log(Rλ)/w→.000698618…` (`.0007` in the reviews is rounded, not a strict lower bound), so `Rλ≥L^.000698` eventually. The bound for the mean bad length is `O(L^(-ε/2))` by `Rλ≫L^(ε/2)` and the two-subset overlap bound, so Markov at `L^(-ε/4)` and the subsequent grid union bound both save fixed log powers. This transfers under the stated unit equidistribution. Thus the normalized count is at least

    ≫ (g L w⁴)⁻¹ ∑_{P profiled, split} 2^J/P = g⁻¹ L^{−δ+o(1)}.

The sum evaluation uses MESH §2 (6) without deletions. The mass `∑ 2/r` on split primes per block is `h_i w+O(log w)`, uniformly by Mertens and GRH; repeat errors in weighted draws are negligible by the prime floor. Divide by the block factorials and use Stirling, with total error in the log `O(w^.1 log w)`. This proves (1); summing Γ by PNT gives `≥L^{−δ+o(1)}`.

Both lifts are Type II, `G=1,u=H` and `G=g,u=(H/g)b`. The t requirements give `(H,x₀)=1` by `t x₀=p(t+1)/4+H²`. At the second level `4H≡1 mod m` gives integrality, `x₁=HV`, `mV=p+(H/g)b²`, `(V,b)=1`. Hence the gcd, credit and debt are as stated. Both k are `3 mod 4` in `(0,p)` and `k≥p^{.95−o(1)}`, `x/k≤p^{.05+o(1)}`, `Gu²≤p^{.2+o(1)}`, debts `≤p^{.05+o(1)}`. Both left sides of CHARGE §3 (2) are `≤p^{.7+o(1)}`, so the minima are unrestricted.

## 3. Congruence pivot and simultaneous profiles

For each g and b write `m_i` for the number of distinct primes of `F_g(b)` in block i, `t_i=m_i/(h_i w)`, `a_i′` for the quota divided by `h_i w`. Put

    I=∑ h_i D(t_i),       H_a(t)=t log t−a log a−(t−a)log(t−a),
    Δ=max_{prefix} ∑ h_i [H_{a_i′}(t_i)−1].

Use `0 log 0=0`, include the empty prefix and consider Δ only when all quotas are met. Define `W_g` to be the maximum, over a dyad `(y,2y]` and a unit class mod g, of the number of profiled divisors P of `F_g(b)` in that dyad and class. For each fixed g there are `O(1)` possible `q|F_g(b)≪pL` over all P since `q≥p^{.05−o(1)}`. For a fixed q the P lie in **one dyad and one unit class** `−1/q mod g`. Thus the normalized count landing in E is at most

    O(1) ∫_E ∑_{g∈Γ} W_g dμ.                                         (2)

Here are the estimates on V, the whole b progression:

* For each fixed g, `∫_V W_g² dμ≤L^{6+o(1)}` and `μ(∑ m_i>100w)≪L^−100` by MESH §3. Only the bound of two roots per prime and `O(w)`-prime lists are needed; the split masses are as in §2. The number of retained count profiles is `L^{o(1)}`.
* For any fixed integer j and j distinct g, the μ-mass realizing a given retained profile t at **all j** is `≤L^{−j I+o(1)}` uniformly. Indeed the roots of different `F_g` are disjoint at every M-prime, since the nonzero differences `4p(g−g′)` are units there. In the exact-list upper bound of MESH §3 use the union no-hit factor `≤L^{−j S+o(1)}` and the ordered list factors `∏_i ((h_i w+O(log w))^{m_i}/m_i!)^j`. Require disjoint lists before dropping that restriction in the main upper bound. Upper Bonferroni to an even order above `10⁴ j w` has negligible relative model remainder, and the CRT rounding costs `p^{−.05+o(1)}` in total since the lists and expansions have `O_j(w)` primes, each `≤exp(L^S)` with `w L^S=o(L)`. This additive cost fits even at `I=O(log w)` in the retained range. Stirling gives the estimate.
* Outside μ-mass `O(L^−100)` for each g, on retained profiles,

      W_g ≤ L^{max(0,Δ−α)+o(1)}.                                     (3)

To prove (3) use the MESH §4 near-subset moment with order `n=⌈w^.1⌉`. Count ordered n-tuples in one maximizing dyad and class, repetitions allowed, by requiring all log-products within `log 2` of the first and all products congruent to it mod g. There is **no factor g for choosing a class**. List the `m_i` hits in each block in order with factorial division, recording the n binary membership rows and omitting no-other-hit constraints. The main CRT weight per listed prime r is at most `2/r`; as before all rounding errors are summable, even with `2^{100nw}` matrices.

Subtract row one in each column, retaining the last `n−1` entries. Let `r_i′` be the dimension of the real span of all projected columns in blocks i and later, appending zero after the last block. There are `exp(O(w^.3))` possible sequences of spaces (each has a basis of at most n projected binary columns). At fixed spaces the matrix count is bounded by

    exp(w∑ (r_i′+1) e_i),    e_i=h_i H_{a_i′}(t_i),   ∑ e_i≤100ℓ,

since at most `r_i′+1` coordinate rows specify the block injectively and each row has the given quota. This extends MESH §4 to block-dependent widths and quotas as in COUNT §4's extension of FLIP §3.1: use `binom(m_i,⌊a_j h_i w⌋)^{r_i′+1}` in block i of band j before the entropy bound. Choose independent pivot columns greedily from later blocks first, taking `r_i′−r_{i+1}′` in block i. Put `r*=r₁′`, the total rank. Fix all nonpivot primes. A nonsingular `r*`-row minor of the pivot matrix has integer determinant d of magnitude between 1 and `n!` if `r*>0`. The log constraints confine each pivot log to an interval of length at most `2n!` by the cofactor formula. **The same minor** in the congruence constraints is a multiplicative system on units mod g with those integer exponents, now possibly negative. Taking products to powers given by the adjugate determines each pivot prime to the power d modulo g. Thus at most `n!` classes per pivot remain by the polynomial root bound over the prime field (invert for negative d). Rank zero requires no constraints.

For a pivot in block i beginning at coordinate `u_i=∑_{l<i}h_l`, cover the allowed log interval after intersection by `O(1+n!)` unit intervals beginning at or above `max(L^{u_i},20w)`. For primes in a fixed class mod g there the harmonic cost with weight `2/r` is `≪L^{−u_i}/g` per interval by Brun–Titchmarsh, since the lower endpoint in prime size is at least `L²⁰≫g²`. The losses from intervals and classes have log `O(n² log n)=o(w)` in total. Nonpivots cost at most `exp(2w+o(w))` including factorials, by the exponential series for the whole block masses padded to at least 1. Thus the log savings in units w are

    α r* + ∑ u_i(r_i′−r_{i+1}′) = α r* + ∑ h_i r_{i+1}′.

The difference from `∑ r_i′ e_i` is controlled by summation by parts: `∑ r_i′(e_i−h_i)≤r* Δ`, and the block-boundary loss is `≤ n max h_i`. This gives the nth moment on that profile at most `exp(100w+n w(max(0,Δ−α)+max h_i))` eventually. Markov adding `300/n` to the exponent of the nth root, then summing profiles, proves (3). In particular one cannot always subtract α from Δ without taking the positive part.

## 4. Paying for an arbitrary exceptional set

Uniformly for `μ(E)≪L^−κ`, the integral in (2) is `≪L^−.061734`. For the proof discard from V the previous large-hit and (3) exceptions for any g at negligible total cost by Cauchy and the second moments. Write `N_t(b)=#{g∈Γ : the F_g-profile at b is t and meets all quotas}`. Then

    ∑_g W_g(b) ≤ ∑_t N_t(b) L^{max(0,Δ(t)−α)+o(1)}.

On profiles with `Δ≤α` the contribution is `≤L^{α−κ+o(1)}` even charging all g.

On a fixed remaining t with `Δ>α` we have `I≥Δ>α` by

    H_a(y)−1 = D(y)−D(a)−D(y−a),   y≥a.

By the simultaneous bound of §3, the jth factorial moment of `N_t` is at most `L^{j(α−I)+o(1)}≤L^{o(1)}` for each fixed j. For instance `N_t>L^.0000001` thus costs `O(L^−100)` in μ by taking `j=2·10⁹` (fixed, not an effective range). Remove such points for all profiles by Cauchy as above. The (3) and `N_t` exceptions involve at most `L^{α+o(1)}` sets even counting all (g, profile) pairs. Also `∫_V N_t dμ≤L^{α−I+o(1)}`. By (3) the contribution on E is at most

    L^{min(Δ−I, Δ−α−κ+.0000001)+o(1)}.                               (4)

Here are details on the profile margins. Put `I*=.19775`. On a maximizing prefix ending in band j use `q₁=.312514, q₂=.019508` respectively. The concave function `q_j D(y)−D(y−a)−D(a)` on `y≥a` has the following upper bounds `−c_{ji}` for `a=a_i` in band i:

    j    i       c_{ji}       tangent point
    1    1       0            1.86238563
    2    1       .0674426     1.65778695
    2    2       0            1.90339578

Indeed at the listed point its value is `<−c_{ji}−.00000008`, derivative magnitude `<.00000001`, and the derivative changes from positive to negative across the interval of radius `.001` about it. All log bounds here and in the exponents may be checked by `log y=2∑_{n≥0} u^{2n+1}/(2n+1)`, `u=(y−1)/(y+1)`, using 60 terms and tail `≤2|u|^121/(121(1−u²))`. Use the same bounds up to `o(1)` for rounded quotas by continuity of the maximum (the strictly decreasing derivative `q_j log y−log(y−a)` has its root in the same interval for all sufficiently close a). Consequently

    Δ ≤ (1−q_j) I − S∑_{i<j} d_i c_{ji} + o(1),
    q_j I* + S∑_{i<j} d_i c_{ji} > .061736.

For `I≥I*` use the first term of (4); for `I≤I*` use the second since `α+κ=.1979>I*+.0000001`. In either case the saving is at least `.061736+o(1)`. The margins are thin: row 2 gives `.06173623…` against `.061736`, tangent slacks are of order `10^−7`, and the gap from `δ=.06173214…` to `.061734` is about `1.9·10^−6`. Changing the parameters requires rechecking these bounds. Summing the `L^{o(1)}` profiles proves the integral bound, and comparison with (1) summed over Γ proves §1, taking E to include any putative surviving set of size `≤X/(B L^κ)` as well as the deleted set. ∎

## 5. A second strict payment, with many different pairs

At `B=1, Z=L^.47` take either row:

    σ       θ          s≤L^σ,   X L^−θ<c<2X L^−θ
    .27     .09
    .362    .0002

At least `X L^−.13` distinct b of §1 have a further Type II minimizing lift of credit `bs` and debt c; in the second row there are at least `X L^.09` distinct pairs `(c,e)` where e is the squarefree coefficient of the further lift. The pair count uses the entire surviving population and does not assert that many distinct c alone. Compare HARMONIC §1's pairs, with a different restriction on the upper prime size of e.

Use `ρ=.525`, `γ=.363`, `τ=1−10^−7`, `M′=[L²⁰,exp(L^τ)]`, `n_s=4bs−1`, `L^σ/2<s≤L^σ`. Take all `M′` primes of b for columns, as in COSINE §5's third step (`t` replaced by τ, its `M′=M`), **not** §3's shortened columns. Apply CORREL §§1,5 with its `A=B=1` and Boolean test requiring `⌊ρw⌋−K` hits in its `P₀∩M′` and none in `P₀∖M′`, as in HARMONIC §3. Its fixed K bands lie in M′ eventually. This costs `L^{−D_τ(ρ)−(1−τ)+o(1)}` in independent probability, `D_τ(z)=τ−z+z log(z/τ)`, by Stirling and Mertens. Since `D_τ(ρ)≤D(ρ)<.136713`, off μ-mass `≪L^{−.133}` the negative bit `(n_s/p)=−1` occurs at that test at least `2 L^{σ−.137}` times, with `ω_{M′}(n_s)=⌊ρw⌋`. The limiting row `σ=.27` gives exception exponent `.27−D_τ(ρ)−(1−τ)=.133287…` against `κ=.13`. Delete b having an `M′`-prime square on any label (`O(L^−18)` mass by counting multiples). By CORREL §5's tail argument `ω(n_s)≤.526w` on the tested labels outside `O(L^−2)` mass: the untested primes through `L¹⁹` and above `X^{1/w²}` have `O(log w)` reciprocal mass; count products of `⌊.0003w⌋` distinct ones in each range, using the smallest such primes in the upper range if there are `>.0006w` there, so all products are `≤X^.51`. CORREL's K band primes are already in M′; its Q-prime is above `X^{1/w²}` and included in the `.0006w` allowance. Summing over s is harmless. By CRT list counts, `ω_{M′}(b)>.53w` except at cost `≤L^{−D_τ(.53)+o(1)}≪L^−.133`.

For the rank deletion use COSINE §5's unweighted form of its (6) (no F-list, all columns). For fixed s and `z=ω_{M′}(b)/w≤100`, failure at this n-profile to span the valuation-parity hyperplane costs

    ≤ L^{−D_τ(z)−D_τ(ρ)−(z−ρ)ℓ+(1−τ)+o(1)}.

This is the same proof at `.525` there: a nonsquare `f≤√n_s` dividing the label tests all b columns by `(r/f)=1`; the complementary n hit list contributes `2^{⌊ρw⌋}`, and the omitted prime harmonic cost is `L^{1−τ+o(1)}`. Profiles `z>100` are negligible by the unordered list bound. Sum over s and divide by `L^{σ−.137}`. Since `D_τ(z)+zℓ≥τ/2`, `D_τ(ρ)>.136712`, `.5−ρℓ>.13609`, losing this many s costs `O(L^−.135)` in μ. Finally delete COVER §2's exceptions at `A=30,K=2`. All these deletions fit §1.

For each remaining b and each of the `≥L^{σ−.137}` good s there are `≥2^{.004w}` squarefree products e of the M′ primes of b with `−pe` a square at all prime factors of `n_s`, by rank-nullity and reciprocity as in HARMONIC §3. One may require `e≥H₀=exp(w^{3/2})`: smaller choices use at most `√w/20` out of at most `100w` primes, hence number `L^{o(1)}`. Use COVER §§2–3 with this e (`σ≤.362<γ=.363<ρℓ`), since `n_s L^−γ≤8X L^{σ−γ}<X L^−θ`. Thus `n_s|c²+4pe`, `G=e, u=(bs/e)c, k=(p+4Gu²)/n_s` gives exactly the desired further lift and unrestricted minimum by CHARGE §3 as in §2.

For the second row choose one e and c per `(b,s)` above. There are `≥X L^.095` such pairs `(b,s)`. Apply HARMONIC §§2–3's thinning: `θ=.0002` matches its interval V for (3), and `e|b<2X` already gives the size bound on `c²+4pe` needed here. For precision: delete the exceptions of its (4) among `n≤8XL` (at most L pairs per n). For fixed `(c,e)` there are `L^{o(1)}` large parts of n by the same count of submultisets of prime factors of `c²+4pe≤X²²`, and `L^{o(1)}` s per n. For each large part all small parts lie in one unit class mod e since `e|b`. If there are three or more small parts, charge to (3) there, which uses only `ω(n)≤2w`, `c∈(X L^−.0002,2X L^−.0002)`, small parts `≤X^.1` and the unit-class condition. Its `≪X L^{12}e^{−4/3}` estimate sums for `e≥H₀` even with the two `L^{o(1)}` multiplicities, discarding `O(X L^−20)` pairs. Each remaining `(c,e)` receives `L^{o(1)}` selected pairs, proving the claim. ∎

The different-e collisions of HARMONIC §4 are **not** controlled. Also (1) loses a fixed log power relative to the local-profile upper bounds: [MANY](../z131/MANY.md) §1's `exp(−Θ(w/log w))` weighted deletion does not match it. These counts do not supply a fourth drop or an iterated rule.

## 6. A distinct-shift test to keep the correction list short

Use §1 at `Z=1`, `B=D`, `D|b` where D is a fixed product of `d₀=⌊.002 w/log w⌋` primes in `(w²,2w²]`; thus `D=L^{.004+o(1)}`. In **this section** g denotes a second correction `g|D`, not the first coefficient. Average uniformly on that b progression. Put `z=2^{w−d₀/3}`, `z/2<s≤z`, `n_s=4bs−1`, `Z₀=X^{1/w²}`. Use MANY §1's `𝓜*` with `C=10⁹` and delete all primes dividing any `1+64pg j²`, `g|D`, `1≤j≤L`, as permitted there and in TAIL §2. Use MANY's growing blocks, quotas and K bands, **not** §1's two-band profile.

Use indicators `I_s` for no hits in `n_s` through z; `M_{sg}` for the following on `(z,Z₀]`: exactly the quotas of `𝓜*` hits, one hit per band, all prime hits to exponent one and split for `−pg`, no other hits. The positive final-block quota already implies SIDESTEP §1's upper-subinterval hit: the final block has log-log width `≤w^.9` and so lies above `exp(L/exp(2w^.98))` eventually. No MANY Q-pair condition. Put `Y_s=I_s 1[∃g M_{sg}=1]`. On success remove all these small factors from `n_s`, leaving `Q_s`; write

    E_s = Y_s [(log Q_s) 1[Q_s prime] (1−(n_s/p))/c_Z − 1],
    c_Z=∏_{r≤Z₀ prime} (1−1/r)⁻¹,   k′=2⌈300 log w⌉,
    m_g=Pr(M_{sg}=1),    a=∑_{g|D} m_g,    T=z a.

Set `E_s=0` when `Y_s=0`. The model for `m_g` uses independent uniform digits mod `r²` at primes `z<r≤Z₀`, with the exact exponent-one and splitting tests for g. Thus `a` is independent of s since `r∤4s`. By MANY §3 (5), dropping its Q-pair factor at constant cost, `T=2^{2d₀/3+o(d₀)}`. Here is a sufficient **open** estimate (ordered sum, one-sided bound, no conditioning on arrivals or spacing):

    𝔼_b ∑_{s₁,…,s_{k′} distinct} E_{s₁}⋯E_{s_{k′}} ≪ L^−.131 T^{k′}.    (5)

**Strength (Assessment).** This is a parity-sensitive Hardy–Littlewood-type correlation of growing order `k′∼600 log w`, not numerically testable at the required scales. Its expansion includes simultaneous prime tests on the rough cofactors and prime-weighted twists by polynomial characters `(∏(4bs_i−1)/p)` of degree up to k′ over an interval of length `p^.05`. Only the combined bound is requested. No route from sieves, GRH, Burgess/Weil estimates or two-point Hughes methods is known here, nor a proved comparison with MANY (H) or SIDESTEP (SM). A fixed moment order would give only `L^{−o(1)}` diagonal saving in the argument below since `T=L^{o(1)}`; MANY §3 (7)'s cofactor moment range `≤.04 log w` does not reach k′. Prime detection keeps the summands bounded by `O(w²)` but introduces the simultaneous prime tests.

In fact (5) would force a profiled small part times a **single prime**, with negative label bit, off proportion `L^{−.131+o(1)}` of the whole progression. Using §§1–4, profiled TAIL (1) would follow at `θ=.134`: for `≥X L^{−.134−o(1)}` b with the first drop there are second drops to `X/4<c<X/2` with correction in the **fixed list** of divisors of D.

**Unsigned estimates.** Write `N=∑Y_s`. Off probability `O(L^−.20)`, `N≫T/w`; also `𝔼 N^{k′/2}≤L^{o(1)} T^{k′/2}`. Here are details needed because the moment order grows. Condition on b modulo the full period through z (including D), of size `exp(O(z))=X^{o(1)}`. By MANY §4 off probability `O(L^−100)` at least `≫z/log z` multipliers survive `I_s`; its sieve uses `z^{1/50}>D`. For any j distinct survivors, `1≤j≤k′`, the joint success probability conditional on the fixed period residue is

    a^j (1+O(L^−.6)) + O(L^{−20k′}).                            (6)

Indeed transfer arbitrary Boolean tests of these label lists to independent digits at primes in `(z,Z₀]` by MANY §3 subset inversion, truncated below `t′=⌈w^{3/2}⌉`. At each prime the label classes are disjoint; the expected number of hit primes over the j labels is `≤2k′w`. Thus the mean error bound `(1+3^{t′})(2k′w)^{t′}/t′!` saves more than `L^{−20k′}`. The polynomials and this majorant transfer termwise with rounding `X^{−1+o(1)}` in total, since `Z₀^{O(t′)} (k′)^{O(t′)}=X^{o(1)}` even using full second digits.

For fixed g per label, compare the independent-digit model to independent **labels**. For disjoint lists the probability ratio is `1+O((k′)²/z+(k′)²w/L^{10⁹})`, by multiplying the joint no-hit factors `(1−j/r)/(1−1/r)^j` at unused primes and the corrections at used primes (including the band primes, whose floor `exp(exp(w^.7))` exceeds `L^{10⁹}` eventually). The independent-label mass lost to list intersections is relatively `≪(k′)² w²/L^{10⁹}`: given quotas, the exact-hit weights relative to no hit are `1/r`. Use ordered independent draws conditioned distinct within each block or band. Each split mass is bounded below, so each atom costs `O(L^{−10⁹})` per draw. A union bound over all pairs of the `O(k′w)` draws suffices, even after conditioning since the same bound on repeats is `o(1)`. Sum over tuples of g. Overcounts by a second successful g at one label are relatively `≤j 2^{d₀} L^{−ℓ+o(1)}` by MANY §3 (5) for double splitting, using just the upper ratio for disjoint lists. This proves (6).

With J surviving s expand the moment of order k′ of `N−Ja`. Compare to a binomial variable with `J` trials of mean a: (6) costs `≪L^−.6 (2T)^{k′} + O(L^{−10k′})`, since the expansion with all signs positive is bounded in the model by `𝔼(N_bin+Ja)^{k′}≤(2T)^{k′}(1+o(1))`. Indeed `𝔼 N_bin^i≤(T+i)^i` for `i≤k′`, by exposing one more position (repeats cost at most i); `(k′)²=o(T)`. The centered model moment is `≤exp(O(k′ log k′)) T^{k′/2}` by grouping repeated indices, since singletons vanish. As `(k′/2)log T=(.4ℓ+o(1))w`, Markov at `Ja/2≫T/w` proves the lower tail. The raw moment assertion follows directly from (6) even at small J.

**Spacing.** Call a successful s defective if for some successful g the orientation switches on its `𝓜*` hits fail MANY §5's covering at length `2^{−w+d₀/6}`. Off probability `O(L^−.2)`, at most `T/w⁶` successes are defective. Indeed in the independent-digit calculation for fixed disjoint lists and choices of g the second digits at their hits give independent nonzero grids, even across labels. The failure probability per label for a specified successful g is `≤exp(−Ω(d₀ log w))≤L^{−c_*}` for some absolute `c_*>0`, by MANY §5. This uses the grid bound conditional on the lists; even starting with just its split-list mass, the bands and outer no-hit comparison to `m_g` cost at most `exp(O(w^.98+w^.3))=exp(o(d₀ log w))`. Thus for any fixed j the jth factorial moment of the defective count is `≪T^j L^{−c_* j}+O(L^{−10k′})`, by the same upper summation and transfer as (6), counting the defective g as the chosen one. Take fixed `j>1/c_*` and use Markov. This step does not require `c_*>.13`.

**One-sided passage.** By Mertens `|E_s|≤M₀=2 log(8Xz)/c_Z+1=(2 exp(−γ_E)+o(1))w²+1`, where `γ_E` is Euler's constant. Put `S₁=∑E_s`, `U=M₀√N`. The ordered distinct sum `R` in (5) is at least

    (1/2) S₁^{k′} − exp(O((k′)² log k′)) U^{k′}.

Indeed inclusion-exclusion by cycle partitions writes it as a signed sum over permutations of products of power sums at the cycle lengths (expand by indices; the sign sum over permutations preserving a repeated index vanishes). The identity contributes `S₁^{k′}`. At most `binom(k′,j)(k′−j)!=k′!/j!` permutations have exactly j fixed points. Each contributes in absolute value at most `|S₁|^j U^{k′−j}` since `|∑ E_s^m|≤M₀^m N≤U^m` for `m≥2`. If `|S₁|≥√(2k′!) U`, each nonidentity (`j≤k′−2`) costs at most `S₁^{k′}/(2k′!)`, so all together cost at most half the main term; otherwise use the displayed loss. Thus for any fixed `a₀>0`, by the unsigned estimate, (5) and Markov,

    𝔼 S₁^{k′} ≤ 2 𝔼 R + L^{−.4ℓ+o(1)} T^{k′} ≪ L^−.131 T^{k′},
    Pr(|S₁|≥a₀ T/w) ≪ (w/a₀)^{k′} L^−.131 = L^{−.131+o(1)}.

The loss `exp(O((log w)²))` fits the margin from `.131` to `.13`. If there is no nondefective success with prime `Q_s` and negative bit, then `S₁≤−N+O(w² T/w⁶)` outside the spacing exception. This contradicts the preceding bound off the stated exceptions (choose the fixed threshold small compared to the lower bound for N). The overall deletion `L^{−.131+o(1)}=o(L^−.13)` on the whole progression fits §1; even its plain count suffices here since only `X L^{−.134−o(1)}` survivors are needed. On a retained success reciprocity gives `(g/n_s)=1` and `(−pg/n_s)=1`; the sole remaining prime splits since all the small primes do. Now MANY §5 gives the root interval and lock, since `n_s 2^{−w+d₀/6}≤8X 2^{−d₀/6}<X/4`. This proves the claimed implication. No estimate here resolves TAIL §6's separate different-correction problem. ∎
