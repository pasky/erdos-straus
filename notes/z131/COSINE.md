# COSINE — many distinct second exits by shortening the sign coefficient

## §0

Result: At each sufficiently large hard prime, two strict whole-debt transfers between unrestricted minima can use only primes `≤exp(L^.599)` in the exit coefficient. At least `X exp(−L^.60)` **distinct** final debts are then available, even in a prescribed small progression.

Label: PROVED relative to [DENSE](DENSE.md) §4 `c86bc08d7`, [FLIP](FLIP.md) §3.1 `56f6ae5e3`, [COUNT](COUNT.md) §§2–3 `e3bf33684`, [DUAL](DUAL.md) §§1–3 `43e4c4382` and §5 `08b2b42d6`, [CORREL](CORREL.md) §§1–5 `032665d07` (clarified `5b03c1cca`), [COVER](COVER.md) §§1–3 `d0f247406`, and their inputs including Hughes arXiv:2612.15815v1 **proof internals as adapted in CORREL** and Dirichlet GRH (external Lean check reported in [z84 LIT_SCOUT](../z84/LIT_SCOUT.md) §2; both unrefereed), Mertens, Stirling, CRT, elementary divisor moments. No effective onset.

Scope: At fixed p, distinct debts rather than distinct histories. Not an inverse-log density, no minimum over levels or ES conclusion. No claim about the full set of compatible coefficients at a single label. §5 gives a third strict transfer **CONDITIONAL** on its collision test and the above inputs, also using CORREL §6 `5b03c1cca` at the new scale.

Review: none.

Triage: NULL for STATUS (pointwise partial descent).

STATUS delta: none.

|Screen|Where|
|---|---|
|F1 odd squares|No split auxiliary prime 3 mod 4 or negative unit bit at a square.|
|F2 numerator eight|The square coefficient 4 and label `4bs−1` give the lift and its product parity. No even-factor condition or claim at 131,241.|
|F3 composites|Primality in character projections and gcds. No prediction at 4545.|
|F4 restricted|Not even an integral solution, let alone ★, López or II₁ at 409,2521,3361.|

All sampling, even near squares, keeps p fixed. Large counts here are of unpaid minima. Bounding repeats by the number of divisors of one integer per coefficient does not force the divisor in a tied class required for a last payment.

## 1. Statement

For p prime in the six Mordell classes take `L=log p, w=log L, X=p^.05, Y=X L^(−.0002)`. At a direct `0<k<p, k≡3 mod 4`, set `x=(p+k)/4`. Minimize the debt over both types and all lifts and credits at that k:

    T=1 or p,    G|x,    k|T+4Gu²,    d=(u,x/G),    credit Gd,    debt u/d.

All variables are positive integers. Debt 1 suffices for ES.

**Theorem.** For sufficiently large p, for any integer `1≤D₀≤L^.0002` and any residue modulo `D₀`, at least `X exp(−L^.60)` distinct c in `(Y,2Y)` in that class occur in three Type II (`T=p`) lifts attaining unrestricted minima, of respective (exhibited credit, minimum debt)

    (1,H) → (H,b) → (bs,c),    H>4b,    X<b<2X,    D₀|s,    s≤L.

Here the last complementary label is `n=4bs−1`, and the lift has

    G=g,    u=(bs/g)c,    c²≡−4pg mod n,    k=(p+4gu²)/n,            (1)

with g a squarefree divisor of b supported on `[L²⁰,exp(L^.599)]` and `ω(g)≤w`. The first two lifts are those of DENSE §1. The hypotheses permit either the prescribed class or a forbidden set of fewer than `X exp(−L^.60)` debts to depend arbitrarily on p; one may impose both simultaneously.

We use COVER's full-circle estimate in place of a sum of absolute cosines. The new issue is the number of different g to charge in reversing (1). We shorten the available columns in DUAL while retaining **all** the medium primes as rows and as CRT shifts. In compensating for the rank loss we keep both the b and the F profiles until after the choice of exit profile.

## 2. A joint profile with room for rank and signs

Take `η=10^(−7), τ=1−η, t=.599, a=.81, ℓ=log 2`, and put

    D(z)=1−z+z log z,    D_j(z)=j D(z/j)    (j>0, 0 log 0=0),
    M=[L²⁰,exp(L^τ)],    M′=[L²⁰,exp(L^t)],     F=b²+4p.

Use DENSE's W for the constant profile a, on a fixed partition of `[0,τ]` of widths `h_i≤10^(−7)` by `(log log r)/w`. Thus W is the largest count in any `(y,2y]` of squarefree divisors P of F with exactly `⌊a h_i w⌋` primes in each block and no other primes. Normalize counts and W-sums by X. DENSE §4 at `B=Z=1` gives W-mass `≥L^{−η−τ D(a)+o(1)}≥L^−.01932` in actual arrivals.

Record the joint profile and its costs

    v=ω_{M′}(b)/w,    z_i=ω_i(F)/(h_i w),    d=D_t(v),    I=∑ h_i D(z_i),
    Δ=max_{0≤s≤N} ∑_{i≤s} h_i [H(max(z_i,a),a)−1],
    H(z,a)=z log z−a log a−(z−a)log(z−a).

Here and below ω counts distinct primes and `ω_i` denotes the block count. Discard `ω_{M′}(b)+ω_M(F)>100w` and `W>L^{Δ+.000001}` at negligible W-cost `O(L^−1)`. Indeed the list tail and second moment `E W²≤L^{6+o(1)}` in COUNT §2 apply unchanged (the latter just expands two divisors); use the F-only variant of FLIP §3.1 with `A₀=100` for the other tail. For the retained profiles the normalized unweighted count is at most

    L^{−d−I+o(1)}.                                                     (2)

This is the CRT count COUNT §2 (4) with b recorded only in M′: the b-hit mass is `tw+o(w)` and there are no b-hit or avoidance requirements outside M′. The F-hit masses are `h_i w+o(w)`, unchanged, and the two events at a shared prime are disjoint. Thus upper Bonferroni through an even order `10⁴w+O(1)` gives the no-unlisted-hit factor `L^{−t−τ+o(1)}` besides the list probabilities, with summable power-small rounding errors since all lists, products and residue counts are `p^{o(1)}`. List factorials and Stirling give (2).

Use the entropy bound

    Δ ≤ r I + o(1),    r=.9303.                                     (3)

Indeed `H(z,a)−1−rD(z)=(1−r)D(z)−D(a)−D(z−a)` for `z≥a`. The right side is strictly concave, has positive derivative at `1.853`, derivative between `−.00004` and zero at `1.854`, and value `<−.000018` at `1.854`. Its tangent there bounds the maximum by a negative number. On W-positive profiles rounding changes the sum by `o(1)` by continuity. All numerical log bounds here can be verified using `log y=2∑_{j≥0} u^{2j+1}/(2j+1)`, `u=(y−1)/(y+1)`, reducing arguments to `[1,2]` by powers of two, using 40 terms and tail `≤2|u|^81/(81(1−u²))`.

There are `L^{o(1)}` profiles, so fix one with W-mass `≥L^−.019323` on retained actual arrivals. Write

    A=.01933,    β=A+Δ,    e=β−d−I,    q=r/(1−r).

These arrivals have unweighted mass `≥L^{−β+.000005}`. Hence by (2), `e≥0` eventually. Also `d+e=A+Δ−I≤A+o(1)`, giving `.45<v<.77`, and (3) gives

    β ≤ A/(1−r) − q(d+e) + o(1).                                    (4)

Keeping e matters: when large W forces a large β, **less** additional rank saving is needed on that profile.

## 3. Short columns suffice

Round `v−(e+.0005)/ℓ` **down** to the nearest `.0001` and call the result ρ. Put

    σ=ρℓ−.002,    γ=ρℓ−.001.

Only finitely many triples occur. We have `.42<ρ<.77`, and

    (v−ρ)ℓ ≥ e+.0005,        σ−D(ρ) > β+.005.                        (5)

For the latter, on `.45≤v≤.77` the function

    Φ(v)=vℓ−D(v)−A/(1−r)+qD_t(v)

is strictly convex, with derivative in `(−.007,0)` at `.543`, positive at `.544` and value `>.00970` at `.543`, so is `>.00969` throughout. Moving from v to ρ costs at most `(ℓ+.9)(v−ρ)≤2.31e+.0014` in `vℓ−D(v)` by the derivative bound on `[.42,.77]`. Use (4) and `q>13` to get (5).

Fix `D₀` as in §1. Take `S={s≤L^σ:D₀|s}`, `J=|S|≍L^σ/D₀`. As in DUAL §5.4, apply CORREL §1 with `A=B=1` in its notation on **all** b, with its Boolean function requiring `⌊ρw⌋−K` prime divisors from `P₀∩M`; its K marked bands are inside M eventually. This imposes `ω_M(n)=⌊ρw⌋`, at independent cost `L^{−D_τ(ρ)+o(1)}` by the same Stirling calculation as CORREL §5 (4b). Thus outside normalized mass `≪J^{-1} L^{D_τ(ρ)+o(1)}` there are at least `2J L^{−D_τ(ρ)−.00005}` s in S with that profile and `(n/p)=−1`. This exceptional mass is `o(L^{−β})` by (5), since `D_τ(ρ)≤D(ρ)`. Also delete b with some `s≤L` giving an M-prime square dividing n, or a common M-prime of n and F. The costs are `O(L^−18)` by CRT and by `r|1+64ps²` at a common prime r (only `O(L)` prime choices per s).

For fixed s, on the selected b,F profile, the normalized **unweighted** count with `ω_M(n)=⌊ρw⌋` where the sign columns from `M′`-primes of b fail to span the valuation-parity hyperplane on the primes of n is at most

    L^{−d−I−D_τ(ρ)−(v−ρ)ℓ+η+o(1)}                                  (6)

on the retained set. Here no columns may be deleted. To check the changes to DUAL §3, failure still gives a nonsquare `1<f≤√n` dividing n with `(r/f)=1` at every selected column r, by reciprocity and the smaller-factor argument there. At fixed f, outside its primes, the positive and negative b-hit masses are each `tw/2+o(w)` by GRH on M′, while the n and F masses remain `τw+o(w)` and `h_i w+o(w)`. Thus in DUAL (5) use the no-hit factor `L^{−2τ−t+o(1)}` and b-list term `(tw/2)^{vw}/(vw)!`, with **no** allowance for negative signs. Everything else, including the factor `1/f`, full F profile, `L^{η+o(1)}` outside-M harmonic cost and convolution `2^{⌊ρw⌋}` for the n-list, is unchanged. For the upper bound one retains the disjoint hit lists, as common hits were discarded. Summing the Bonferroni CRT errors over all f still costs `p^{−.025+o(1)}`. This proves (6).

By (5), the exponent in (6) is `≤−β−D_τ(ρ)−.0005+η+o(1)`. Summing over S and dividing by `J L^{−D_τ(ρ)−.00005}` shows that b losing that many s to rank failure have mass `o(L^{−β})`. Delete COVER §2's exceptions at `A=30,K=2` there, including inverse multipliers as in its §3. We retain at least `X L^{−β}` actual b and at least `J L^{−D_τ(ρ)−.00005}` eligible s per b. In particular there are `>X L^.004` distinct pairs.

For each pair the negative bit and span give a squarefree g from the M′ columns of b, by DUAL §1. Here `ω(g)≤vw<w`. Since `(D₀,n)=1`, COVER §§2–3 gives a c in the desired class and interval: `D₀ n L^{−γ} ≤ 8X L^{−.0008}<Y`. Its exact exit gives (1) with unrestricted minimum c and credit bs, using [CHARGE](../z129/CHARGE.md) §3. Choose just one g and one such c per pair.

## 4. Counting backwards

All coefficients above satisfy `g≤G_*:=exp(w L^.599)`. At fixed c and g, n must divide `F_g(c)=c²+4pg`. Thus the number of possible pairs is at most `L τ₀(F_g(c))`, where `τ₀` is the ordinary divisor function: each n leaves at most L multiplier choices, and each s fixes b. We do **not** bound this divisor function pointwise.

Uniformly for squarefree `g≤G_*` supported on M′,

    ∑_{c≤2X} τ₀(F_g(c))² ≪ X L^C                                     (7)

for some absolute C. Indeed `F_g(c)≤X²²` eventually. Prime factors `>X^{1/4}` have bounded total multiplicity. Greedily group the remaining primes with repetitions into maximal consecutive blocks of product `≤X^{1/2}`; each pair of successive blocks has product `>X^{1/2}`, hence there are at most 100 blocks. Taking one with largest divisor count gives

    τ₀(F_g(c))² ≪ ∑_{d|F_g(c), d≤X^{1/2}} τ₀(d)^{200}.

There are at most `8·2^{ω(d)}` root classes modulo d. At an odd prime dividing pg the right side of the root congruence has valuation one, at any other odd prime use Hensel, and at 2 divide by 4 and allow both lifts of each odd root. Each class costs `O(X/d)` in the sum. The resulting Euler product is bounded by a fixed power of L by Mertens: each prime contributes at most `1+2·2^{200}/r+O(r^{−2})` with an absolute constant. This proves (7).

For **any** set E of at most `X exp(−L^.60)` integers in `(Y,2Y)`, Cauchy–Schwarz and (7) bound the number of selected pairs ending in E by

    ≪ L G_* |E|^{1/2} (X L^C)^{1/2} = o(X),

since `w L^.599=o(L^.60)`. This is less than the pair supply and proves the theorem. ∎

**What is missing.** At fixed c the extra condition `n≡−1 mod 4g` has not been used in (7). Paying for every g by cardinality loses a stretched exponential rather than a log power. A harmonic cost per g would be quite different, but a divisor count in that moving progression at the same `c²+4pg` is not given by (7). In particular CORREL's next exceptional sets have only inverse-log savings. This proof cannot yet ensure a third strict whole-debt move.

## 5. Sufficient collision tests for one more whole transfer

Take `D₀=1`, the §2 joint profile, and `κ=σ−D_τ(ρ)−β>.005`. Put `V=(Y,2Y)`. For each integer c in V let `μ(c)` count **all** triples `(b,s,g)` such that

* `X<b<2X` with the selected `v,(z_i)`, `L^σ/2<s≤L^σ`, `n=4bs−1` with exactly `⌊ρw⌋` primes in M, all simple, none dividing F;
* the M′ columns of b span the full valuation-parity hyperplane at n; g is any squarefree product of those columns' primes and `n|c²+4pg`.

No arrival, W, next sign or q condition is imposed. Write `N_j(E)=∑_{c∈E} μ(c)(μ(c)−1)⋯(μ(c)−j+1)`. It suffices that the following hold for the chosen profile with a constant uniform as p varies (alternatively impose it uniformly for every possible such profile):

    N₂(V) ≪ X L^{2κ+.16}.                                             (8)

**Relaxation with two extra tests.** One can replace `.16` by **`.26`** if additionally

    N₂(V_lo) ≪ X L^{2κ+.26−.05},     N₂(B) ≪ X L^{2κ+.26−.134}.       (9)

Both extra sets are defined without any new p-sign test. Use `Λ=log Y`, `w′=log Λ`, `M₀=[Λ²⁰,exp(Λ^τ)]`, `z=ω_{M₀}(c)/w′`. Take `V_lo={c∈V:z<.70}`. For (9) take `r=.525` on `V_lo`, `.565` otherwise. Put `J=⌊Λ^{rℓ−.001}⌋`. Count `j≤J` at which `m=4cj−1` has `⌊rw′⌋` distinct M₀-primes but the M₀ columns of c fail to span the valuation-parity hyperplane at m. B is the set of c with this count `≥J Λ^{−D_τ(r)−.0002}`.

**Proof of sufficiency.** The §3 argument with S restricted to the displayed dyad (still `J` of §3 comparable to `L^σ`) supplies `≥X L^{κ−.0002}` pairs and hence as many selected triples including their c, a subcount of μ. For the next step on V we claim:

* At constant `r=.48`, off `O(X L^−.163)` c one can transfer c to a strictly smaller unrestricted minimum with credit a multiple of c.
* With the two r's of (9), `|V_lo|≪X L^−.05` and `|B|≪X L^−.134`. Outside B the further exceptions are `O(X L^−.225)` on `V_lo` and `O(X L^−.277)` off it.

Indeed `D_τ(.70)>.05` gives the first size bound by (2) without F. For each r use CORREL §§1,5,6 at scale Y with the same exact-profile prescription as §3. The exceptional c with fewer than `2J Λ^{−D_τ(r)−.0002}` negative bits on this profile cost `O(X L^{−rℓ+.001+D_τ(r)+o(1)})`, giving respectively the `.163,.225,.277` savings. For rank, (6) at fixed j without any F list, with `M′=M=M₀` there, gives a cost after summing and dividing by the B threshold with saving at least

    D_τ(z)+(z−r)ℓ−η−.0002+o(1).

The bound holds for `z≤100` and larger z can be discarded by the §2 list tail. Only the character of `f≤√m` is needed for this count. Minimize at `z=τ/2` for `.48,.525`, at `.70` on the upper side for `.565`, obtaining savings `>.166,.135,.143` respectively. M₀-prime squares at any such j and COVER exceptions are negligible by the same counts as §3: COVER §2's CRT proof uses `log Y≍log p` and local units, unchanged with interval scale Y and parameter Λ. Apply its exit at `γ′=rℓ−.0005`, targeting the interval `(Y/4,Y/2)` at one remaining compatible label. The lock bounds are unchanged, proving the claims.

For exceptions `E⊆E₀`, their selected mass is at most `|E|+√(|E|N₂(E₀))`. In (8) use `E₀=V`. With (9) use respectively `E₀=B,V_lo,V` for rank, low and high exceptions; the three collision surcharges `.126,.21,.26` are strictly below `.134,.225,.277`. In either case total loss is `o(X L^{κ−.0002})`, proving the conditional third transfer. The unstratified second-moment argument alone does **not** give `.26`; alternatively the single test `N₃(V)≪X L^{3κ+.30}` suffices by Hölder at `.163`.

**Calibration.** In fact `∑_V μ(c)≪X L^{κ+.043}`. For each s, (2) with the extra n-list costs `L^{−d−I−D_τ(ρ)+o(1)}` since the lists are disjoint and the total mass of primes where n and F could coincide is negligible as in §3. For each full-rank pair the total number of roots over g is zero or exactly `2^{vw+1}` by rank-nullity. We may charge only a fraction `O(L^{.001−σ})` for the interval V, outside `O(X L^−30)` exceptional b. Here are details of this upper counterpart of COVER.

For its `m₀=⌊ρw⌋` independent shifts, let Z count subset sums in any fixed arc of length `λ=10 L^−σ`. For fixed integer k, `E Z^k≪_k(2^{m₀}λ)^k`: group the k binary rows by real rank h. There are `O_k(2^{h m₀})` matrices since h basis rows determine their span and projection to h pivot coordinates is injective there. Freeze shifts off those pivot columns. Replacing the h remaining shifts by independent continuous circle variables changes sums by `O_k(L^−20)` under quantile coupling. The h basis sums then have uniform joint law by the nonsingular integer minor (character orthogonality), so the probability is `O_k(λ^h)`. Sum using `2^{m₀}λ≥1`. A grid of `O(1/λ)` arcs covers every interval of length `≤λ/2` by containment in one arc. Markov at `L^.001·2^{m₀}λ` with k sufficiently large saves arbitrary log powers, transferring as in COVER §2 uniformly over g and outside orientations; `Y/n≤λ/2`. This proves the claimed fraction. Exceptional b cost `O(X L^−30·L·2^{vw+1})` by the unrestricted root count. Consequently the exponent of the total mass divided by X is at most

    vℓ−d−I−D_τ(ρ)+.001+o(1) = κ+e+(v−ρ)ℓ+.003+o(1) < κ+.043

by §3 and `e≤A+o(1)`. **Heuristic only:** independent uniform endpoints for this many triples would have expected `N₂(E)≪X L^{2κ+.087}|E|/Y` for any fixed test set E. This motivates both budgets; actual congruences, repeated labels and shared coefficients are not independent. Neither collision bound is established.
