# COSINE — many distinct second exits by shortening the sign coefficient

## §0

Result: At each sufficiently large hard prime, two strict whole-debt transfers between unrestricted minima can use only primes `≤exp(L^.599)` in the exit coefficient. At least `X exp(−L^.60)` **distinct** final debts are then available, even in a prescribed small progression.

Label: §§1–4 PROVED relative to [DENSE](DENSE.md) §4 `c86bc08d7`, [FLIP](FLIP.md) §3.1 `56f6ae5e3`, [COUNT](COUNT.md) §§2–3 `e3bf33684`, [DUAL](DUAL.md) §§1–3 `43e4c4382` and §5 `08b2b42d6`, [CORREL](CORREL.md) §§1–5 `032665d07`, [COVER](COVER.md) §§1–3 `d0f247406`, [CHARGE](../z129/CHARGE.md) §3 `a0563abc2`, and their inputs including Hughes arXiv:2612.15815v1 **proof internals as adapted in CORREL** and Dirichlet GRH (external Lean check reported in [z84 LIT_SCOUT](../z84/LIT_SCOUT.md) §2; both unrefereed), Mertens, Stirling, CRT, elementary divisor moments. §5 third transfer CONDITIONAL on (8), or (8′)+(9), or the N₃ bound, relative additionally to CORREL §6 `5b03c1cca` and COVER §§2–3 rescaled to `(Y,Λ,w′)` below. No effective onset.

Scope: At fixed p, distinct debts rather than distinct histories. Not an inverse-log density, no minimum over levels or ES conclusion. No claim about the full set of compatible coefficients at a single label. The conditional third drop has factor in `(2,8)` only; no iteration or distinct c′ count.

Review: Independent cross-lab Opus, all ACCEPT-WITH-FIXES. [A](../../data/z131/xreview/REVIEW_COSINE_OPUS.md) `df6b43420` and [B](../../data/z131/xreview/REVIEW_COSINE_OPUSB.md) `5e27048f9` at `51ae2e9cb` checked §§1–4, including the backward count, shortened-profile and rank adaptations, input interfaces and numerical margins. A replayed prime-power root bounds for `d<600` over 300 random `(p,g)`; B checked 3,176 toy exit identities, not the lock. [C](../../data/z131/xreview/REVIEW_COSINE_OPUSC.md) `1bd8738ad` at `daab2c924` checked §5 line by line, including conditional sufficiency, exceptional sizes, calibration moment and budgets, rechecked §§2–3 numerics and inspected the main deductions of §§2–4. C replayed 255 full-rank root counts and sampled subset-sum moments. No independent audit of the full input proofs, GRH or Hughes, actual collision test, asymptotic-scale replay or priority check. Post-review edits not separately audited.

The initial z131 input pins predate their full reviews; the six integrated notes now record Opus reviews in their §0s: DENSE `265005188`, FLIP `a1ebe043f`, COUNT `1aff9c7d1`, DUAL `dc66d2426`, CORREL `5b03c1cca`, COVER `34d59edc1`. The pins are authoritative where links to sibling notes or reviews do not resolve in the isolated lane.

Triage: NULL for STATUS (pointwise partial descent).

STATUS delta: none.

|Screen|Where|
|---|---|
|F1 odd squares|No split auxiliary prime 3 mod 4 or negative unit bit at a square. On the unit-square analogue (`(n,p)=1`), `(−4pg/n)=−1` by reciprocity, so μ vanishes and (8) alone is trivial. Primality enters sufficiency via CORREL.|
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

with g a squarefree divisor of b supported on `[L²⁰,exp(L^.599)]` and `ω(g)≤w`. The first two lifts are those of DENSE §1 with the §4 profile change. The hypotheses permit either the prescribed class or a forbidden set of fewer than `X exp(−L^.60)` debts to depend arbitrarily on p; one may impose both simultaneously.

We use COVER's full-circle estimate in place of a sum of absolute cosines. The new issue is the number of different g to charge in reversing (1). We shorten the available columns in DUAL while retaining **all** the medium primes as rows and as CRT shifts. In compensating for the rank loss we keep both the b and the F profiles until after the choice of exit profile.

## 2. A joint profile with room for rank and signs

Take `η=10^(−7), τ=1−η, t=.599, a=.81, ℓ=log 2`, and put

    D(z)=1−z+z log z,    D_j(z)=j D(z/j)    (j>0, 0 log 0=0),
    M=[L²⁰,exp(L^τ)],    M′=[L²⁰,exp(L^t)],     F=b²+4p.

Use DENSE's W for the constant profile a, on a fixed partition of `[0,τ]` of widths `h_i≤10^(−7)` by `(log log r)/w`. Thus W is the largest count in any `(y,2y]` of squarefree divisors P of F with exactly `⌊a h_i w⌋` primes in each block and no other primes. Normalize counts and W-sums by X. DENSE §4 at `B=Z=1` gives W-mass `≥L^{−η−τ D(a)+o(1)}≥L^−.01932` in actual arrivals.

Record the joint profile and its costs (`D₀` denotes only the prescribed progression modulus):

    v=ω_{M′}(b)/w,    z_i=ω_i(F)/(h_i w),    d_b=D_t(v),    I=∑ h_i D(z_i),
    Δ=max_{0≤s≤N} ∑_{i≤s} h_i [H(max(z_i,a),a)−1],
    H(z,a)=z log z−a log a−(z−a)log(z−a).

Here and below ω counts distinct primes and `ω_i` denotes the block count. Discard `ω_{M′}(b)+ω_M(F)>100w` and `W>L^{Δ+.000001}` at negligible W-cost `O(L^−1)`. Indeed the list tail and second moment `E W²≤L^{6+o(1)}` in COUNT §2 apply unchanged (the latter just expands two divisors); use the F-only variant of FLIP §3.1 with `ε=10⁻⁶`, `A₀=100` for the other tail. In its (6) take fixed moment order `10¹⁰`, so `qε/4=2500>300+100+100` there and the mesh loss `max h_i≤10⁻⁷<ε/2` fits even with rounding. For the retained profiles the normalized unweighted count is at most

    L^{−d_b−I+o(1)}.                                                     (2)

This is the CRT count COUNT §2 (4) with b recorded only in M′: the b-hit mass is `tw+o(w)` and there are no b-hit or avoidance requirements outside M′. The F-hit masses are `h_i w+o(w)`, unchanged, and the two events at a shared prime are disjoint. Thus upper Bonferroni through an even order `10⁴w+O(1)` gives the no-unlisted-hit factor `L^{−t−τ+o(1)}` besides the list probabilities, with summable power-small rounding errors since all lists, products and residue counts are `p^{o(1)}`. List factorials and Stirling give (2).

Use the entropy bound

    Δ ≤ r_ent I + o(1),    r_ent=.9303.                               (3)

Indeed `H(z,a)−1−r_ent D(z)=(1−r_ent)D(z)−D(a)−D(z−a)` for `z≥a`. The right side is strictly concave, has positive derivative at `1.853`, derivative between `−.00004` and zero at `1.854`, and value `<−.000018` at `1.854`. Thus the maximizer lies in `(1.853,1.854)`, where the tangent at `1.854` gives `<−.000018+.00004·.001<0`. The slope choice is close to the threshold (about `.93024`; `.93` fails already at `1.854`). On W-positive profiles rounding changes the sum by `o(1)` by continuity. All numerical log bounds here can be verified using `log y=2∑_{j≥0} u^{2j+1}/(2j+1)`, `u=(y−1)/(y+1)`, reducing arguments to `[1,2]` by powers of two, using 40 terms and tail `≤2|u|^81/(81(1−u²))`.

There are `L^{o(1)}` profiles, so fix one with W-mass `≥L^−.019323` on retained actual arrivals. Write

    A_W=.01933,    β=A_W+Δ,    e=β−d_b−I,    q=r_ent/(1−r_ent).

These arrivals have unweighted mass `≥L^{−β+.000005}`. Hence by (2), `e≥0` eventually. Also `Δ≤I` directly from the entropy identity and `D≥0` (if `z_i<a`, the Δ summand before weighting is `−1`). Thus `e≤A_W−d_b≤A_W`, giving `.45<v<.77`, and (3) gives

    β ≤ A_W/(1−r_ent) − q(d_b+e) + o(1).                                    (4)

Keeping e matters: when large W forces a large β, **less** additional rank saving is needed on that profile.

## 3. Short columns suffice

Round `v−(e+.0005)/ℓ` **down** to the nearest `.0001` and call the result ρ. Put

    σ=ρℓ−.002,    γ=ρℓ−.001.

Only finitely many triples `(ρ,σ,γ)` occur, so take the CORREL and COVER onsets uniformly over this grid. Since `e≤A_W`, we have `ρ≥.45−(A_W+.0005)/ℓ−.0001>.42` and `ρ<.77`; thus ρ is positive for COVER. We claim

    (v−ρ)ℓ ≥ e+.0005,        σ−D(ρ) > β+.005.                        (5)

For the latter, on `.45≤v≤.77` the function

    Φ(v)=vℓ−D(v)−A_W/(1−r_ent)+qD_t(v)

is strictly convex, with derivative in `(−.007,0)` at `.543`, positive at `.544` and value `>.00970` at `.543`. Its minimum lies in `(.543,.544)`, where the tangent at `.543` gives `>.00970−.007·.001>.00969`. Moving from v to ρ costs at most `(ℓ+.9)(v−ρ)≤2.31e+.0014` in `vℓ−D(v)` by the derivative bound on `[.42,.77]`. Use (4) and `q>13` to get (5).

Fix `D₀` as in §1. Take `S={s≤L^σ:D₀|s}`, `J=|S|≍L^σ/D₀`. As in DUAL §5.4, apply CORREL §1 with `A=B=1` in its notation on **all** b, with multiplier count J and its Boolean function (not our F) requiring `⌊ρw⌋−K` prime divisors from `P₀∩M`; its K marked bands are inside M eventually. This imposes `ω_M(n)=⌊ρw⌋`, at independent cost `L^{−D_τ(ρ)+o(1)}` by the same Stirling calculation as CORREL §5 (4b). Thus outside normalized mass `≪J^{-1} L^{D_τ(ρ)+o(1)}` there are at least `2J L^{−D_τ(ρ)−.00005}` s in S with that profile and `(n/p)=−1`. This exceptional mass is `o(L^{−β})` by (5), since `D_τ(ρ)≤D(ρ)`. Also delete b with some `s≤L` giving an M-prime square dividing n, or a common M-prime of n and F. The costs are `O(L^−18)` by CRT and by `r|1+64ps²` at a common prime r (only `O(L)` prime choices per s).

For fixed s, on the selected b,F profile, the normalized **unweighted** count with `ω_M(n)=⌊ρw⌋` where the sign columns from `M′`-primes of b fail to span the valuation-parity hyperplane on the primes of n is at most

    L^{−d_b−I−D_τ(ρ)−(v−ρ)ℓ+η+o(1)}                                  (6)

on the retained set. Here no columns may be deleted. To check the changes to DUAL §3, failure still gives a nonsquare `1<f≤√n` dividing n with `(r/f)=1` at every selected column r, by reciprocity and the smaller-factor argument there. At fixed f, outside its primes, the positive and negative b-hit masses are each `tw/2+o(w)` by GRH on M′, while the n and F masses remain `τw+o(w)` and `h_i w+o(w)`. Thus in DUAL (5) use the no-hit factor `L^{−2τ−t+o(1)}` and b-list term `(tw/2)^{vw}/(vw)!`, with **no** allowance for negative signs. Everything else, including the factor `1/f`, full F profile, `L^{η+o(1)}` outside-M harmonic cost and convolution `2^{⌊ρw⌋}` for the n-list, is unchanged. For the upper bound one retains the disjoint hit lists, as common hits were discarded. Summing the Bonferroni CRT errors over all f still costs `p^{−.025+o(1)}`. This proves (6).

By (5), the exponent in (6) is `≤−β−D_τ(ρ)−.0005+η+o(1)`. Summing over S and dividing by `J L^{−D_τ(ρ)−.00005}` shows that b losing that many s to rank failure have mass `o(L^{−β})`. Delete COVER §2's exceptions at `A=30,K=2` there, including inverse multipliers as in its §3. We retain at least `X L^{−β}` actual b and at least `J L^{−D_τ(ρ)−.00005}` eligible s per b. In particular there are `>X L^.004` distinct pairs.

For each pair the negative bit and span give a squarefree g from the M′ columns of b, by DUAL §1. Here `ω(g)≤vw<w`. Since `(D₀,n)=1`, COVER §§2–3 gives a c in the desired class and interval: `D₀ n L^{−γ} ≤ 8X L^{−.0008}<Y`. Its exact exit gives (1) with unrestricted minimum c and credit bs, using [CHARGE](../z129/CHARGE.md) §3. Choose just one g and one such c per pair. This is purely asymptotic: the interval inequality alone needs `w>log(8)/.0006`, and even one prime per block requires `w≥10⁷/.81`.

## 4. Counting backwards

All coefficients above satisfy `g≤G_*:=exp(w L^.599)`. At fixed c and g, n must divide `F_g(c)=c²+4pg`. Thus the number of possible pairs is at most `L τ₀(F_g(c))`, where `τ₀` is the ordinary divisor function: each n leaves at most L multiplier choices, and each s fixes b. We do **not** bound this divisor function pointwise.

Uniformly for squarefree `g≤G_*` supported on M′,

    ∑_{c≤2X} τ₀(F_g(c))² ≪ X L^C                                     (7)

for some absolute C. Indeed `F_g(c)≤X²²` eventually. Prime factors `>X^{1/4}` have bounded total multiplicity. Greedily group the remaining primes with repetitions into maximal consecutive blocks of product `≤X^{1/2}`; each pair of successive blocks has product `>X^{1/2}`, hence there are at most 100 blocks. By submultiplicativity even across split prime powers, taking one with largest divisor count (or 1 if empty) gives

    τ₀(F_g(c))² ≪ ∑_{d|F_g(c), d≤X^{1/2}} τ₀(d)^{200}.

There are at most `8·2^{ω(d)}` root classes modulo d. At an odd prime dividing pg the right side of the root congruence has valuation one, at any other odd prime use Hensel, and at 2 divide by 4 and allow both lifts of each odd root. Each class costs `O(X/d)` in the sum. The resulting Euler product is bounded by a fixed power of L by Mertens: each prime contributes at most `1+2·2^{200}/r+O(r^{−2})` with an absolute constant. This proves (7), with an absolute but huge C of order `2^201`.

For **any** set E of at most `2X exp(−L^.60)` integers in `(Y,2Y)`, Cauchy–Schwarz and (7) bound the number of selected pairs ending in E by

    ≪ L G_* |E|^{1/2} (X L^C)^{1/2} = o(X),

since `w L^.599=o(L^.60)`. This is less than the pair supply. If the required number of distinct debts were not attained outside the forbidden set, take E to be that forbidden set union all attained debts outside it, restricted to the interval. This would capture the whole supply, a contradiction. ∎

**Comparison.** Applying the same argument to DUAL §5, restricting to `ω_M(b)≤100w` by its tail bound, already gives `≥X exp(−O(w L^{1−η}))` distinct debts at scale `X L^−.35`: (7) only needs squarefree odd `g=p^{o(1)}` coprime to p. Here the gain is the loss exponent `.60` and the different exit scale, not the order `X p^{−o(1)}`. Separately [WIDE](WIDE.md) §§4–6 `0c563b8d6` (unreviewed at that pin) reports a stronger distinct-debt density `X exp(−10⁶ w(log w)²)` by using wider progressions and one small coefficient bank. It uses this reversal, not vice versa.

**What is missing.** At fixed c the extra condition `n≡−1 mod 4g` has not been used in (7). Paying for every g by cardinality loses a stretched exponential rather than a log power. A harmonic cost per g would be quite different, but a divisor count in that moving progression at the same `c²+4pg` is not given by (7). In particular CORREL's next exceptional sets have only inverse-log savings. This proof cannot yet ensure a third strict whole-debt move. §5 gives a conditional one.

## 5. Sufficient collision tests for one more whole transfer

Take `D₀=1`. For each sufficiently large hard p, call a §2 profile `(v,(z_i))` **admissible** if it occurs at a b with `W>0`, `ω_{M′}(b)+ω_M(F)≤100w`, `W≤L^{Δ+.000001}` and `e=A_W+Δ−d_b−I≥0`. This does not require an arrival. For every such profile the same (3)–(5) give `.42<ρ<.77` and `κ=σ−D_τ(ρ)−β>.005`, using the §3 rounding rule. At least one admissible profile supplies the §2 arrival mass.

Put `V=(Y,2Y)`. For each admissible profile and integer c in V let `μ(c)` count **all** triples `(b,s,g)` such that

* `X<b<2X` with the selected `v,(z_i)`, `L^σ/2<s≤L^σ`, `n=4bs−1` with exactly `⌊ρw⌋` primes in M, all simple, none dividing F;
* the M′ columns of b span the full valuation-parity hyperplane at n; g is any squarefree product of those columns' primes and `n|c²+4pg`.

No arrival, W, next sign or large prime divisor condition is imposed on the triples. Write `N_j(E)=∑_{c∈E} μ(c)(μ(c)−1)⋯(μ(c)−j+1)`. Consider the following open bound:

    N₂(V) ≪ X L^{2κ+.16}.                                             (8)

**Alternative with two extra tests:**

    N₂(V) ≪ X L^{2κ+.26},                                             (8′)
    N₂(V_lo) ≪ X L^{2κ+.26−.05},     N₂(𝔅) ≪ X L^{2κ+.26−.134}.       (9)

Both extra sets are defined without any new p-sign test. Use `Λ=log Y`, `w′=log Λ`, `M₀=[Λ²⁰,exp(Λ^τ)]`, `z=ω_{M₀}(c)/w′`. Take `V_lo={c∈V:z<.70}`. For (9) take `ϱ=.525` on `V_lo`, `.565` otherwise; in the other tests use `ϱ=.48`. Put `J₃=⌊Λ^{ϱℓ−.001}⌋`. Count `j≤J₃` at which `m=4cj−1` has `⌊ϱw′⌋` distinct M₀-primes but the M₀ columns of c fail to span the valuation-parity hyperplane at m. 𝔅 is the set of c with this count `≥J₃ Λ^{−D_τ(ϱ)−.0002}`.

**Conditional theorem.** Assume (8), or (8′) together with (9), or `N₃(V)≪X L^{3κ+.30}`, uniformly for every admissible profile and all sufficiently large hard p. Then at each such p there is an admissible profile for which at least `(1−o(1))X L^{κ−.0002}` distinct pairs `(b,s)` from §3, with s in the displayed dyad, admit chains of Type II lifts attaining unrestricted minima, with (exhibited credit, minimum debt)

    (1,H) → (H,b) → (bs,c) → (cj,c′),    j≤J₃,    Y/4<c′<Y/2.

There is no assertion of distinct c′.

**Proof of sufficiency.** The §3 argument with S restricted to the displayed dyad (still `J` of §3 comparable to `L^σ`) supplies `≥X L^{κ−.0002}` pairs and hence as many selected triples including their c, a subcount of μ. For the next step on V we claim:

* At constant `ϱ=.48`, off `O(X L^−.163)` c one can transfer c to a strictly smaller unrestricted minimum with credit cj.
* With the two choices of ϱ in (9), `|V_lo|≪X L^−.05` and `|𝔅|≪X L^−.134`. Outside 𝔅 the further exceptions are `O(X L^−.225)` on `V_lo` and `O(X L^−.277)` off it.

Indeed `D_τ(.70)>.05` gives the first size bound by (2) without F. For each ϱ use CORREL §§1,5,6 at scale Y with the same exact-profile prescription as §3. The K marked bands lie inside M₀ and all of M₀ off those bands belongs to the rescaled `P₀` eventually, since `exp(Λ^τ)<Y^{1/w′²}`. The prescription probability is `Λ^{−D_τ(ϱ)+o(1)}≥Λ^−1`. The exceptional c with fewer than `2J₃ Λ^{−D_τ(ϱ)−.0002}` negative bits on this profile cost `O(X L^{−ϱℓ+.001+D_τ(ϱ)+o(1)})`, giving respectively the `.163,.225,.277` savings. For rank, use (6) at fixed j without any F list, with `M′=M=M₀`, i.e. t replaced by τ: no shortening is needed since we do not reverse this last transfer. Summing and dividing by the 𝔅 threshold gives saving at least

    D_τ(z)+(z−ϱ)ℓ−η−.0002+o(1).

For `z<ϱ` even the trivial profile saving `D_τ(z)` is stronger. The bound holds for `z≤100` and larger z can be discarded by the §2 list tail. Only the character of `f≤√m` is needed for this count. Minimize at `z=τ/2` for `.48,.525`, at `.70` on the upper side for `.565`, obtaining savings `>.166,.135,.143` respectively.

M₀-prime squares at any such j are negligible by the same count as §3. For COVER §2, `O(w′)` primes of M₀, their products and CRT moduli (including squares) have `p^{o(1)}` choices and size against `Y=p^{.05−o(1)}`. Mertens gives reciprocal mass `τw′+o(w′)`, and COVER §1 with `C=19` applies below the floor exponent 20. Thus its deletion at `A=30,K=2` remains negligible. At one remaining compatible label apply its exit with `α=ϱℓ−.001<γ′=ϱℓ−.0005`: `mΛ^{−γ′}≤8YΛ^{−.0005}<Y/4` eventually. This places c′ in `(Y/4,Y/2)⊂(1,c)` with credit cj. In CHARGE §3 the new `Gu²≤(cjc′)²≤p^{.2+o(1)}`, `x/k≤p^{.05+o(1)}`, `k≥p^{.95−o(1)}` and the debt is at most `p^.05`, so both lock inequalities hold as in COVER §3. This proves the claims.

For exceptions `E⊆E₀`, their selected mass is at most `|E|+√(|E|N₂(E₀))`. In (8) use `E₀=V`. With (8′)+(9) use respectively `E₀=𝔅,V_lo,V` for rank, low and high exceptions; the three collision surcharges `.126,.21,.26` are strictly below `.134,.225,.277`. In either case total loss is `o(X L^{κ−.0002})`, proving the conditional third transfer. The unstratified second-moment argument alone does **not** give `.26`; alternatively the single test `N₃(V)≪X L^{3κ+.30}` suffices by Hölder at `.163`, since `μ(μ−1)(μ−2)≥2μ³/9` for `μ≥3`. ∎

**Calibration (PROVED relative to the §0 inputs, without collision hypotheses).** In fact `∑_V μ(c)≪X L^{κ+.043}` for each admissible profile. For each s, (2) with the extra n-list costs `L^{−d_b−I−D_τ(ρ)+o(1)}` since the lists are disjoint and the total mass of primes where n and F could coincide is negligible as in §3. For each full-rank pair the total number of roots over g is zero or exactly `2^{vw+1}` by rank-nullity. We may charge only a fraction `O(L^{.001−σ})` for the interval V, outside `O(X L^−30)` exceptional b. Here are details of this upper counterpart of COVER.

For its `m₀=⌊ρw⌋` independent shifts, let Z count subset sums in any fixed arc of length `λ=10 L^−σ`. For fixed integer k, `E Z^k≪_k(2^{m₀}λ)^k`: group the k binary rows by real rank h. There are `O_k(2^{h m₀})` matrices since h basis rows determine their span and projection to h pivot coordinates is injective there. Freeze shifts off those pivot columns. Replacing the h remaining shifts by independent continuous circle variables changes sums by `O_k(L^−20)` under quantile coupling. The h basis sums then have uniform joint law by the nonsingular integer minor (character orthogonality), so the probability is `O_k(λ^h)`. Sum using `2^{m₀}λ≥1`. A grid of `O(1/λ)` arcs covers every interval of length `≤λ/2` by containment in one arc. Markov at `L^.001·2^{m₀}λ` with k sufficiently large saves arbitrary log powers, transferring as in COVER §2 uniformly over g and outside orientations; `Y/n≤λ/2`. This proves the claimed fraction. Exceptional b cost `O(X L^−30·L·2^{vw+1})` by the unrestricted root count. Consequently the exponent of the total mass divided by X is at most

    vℓ−d_b−I−D_τ(ρ)+.001+o(1) = κ+e+(v−ρ)ℓ+.003+o(1) < κ+.043

by the rounding bound `(v−ρ)ℓ≤e+.0005+.0001ℓ` and `e≤A_W`. On the profile supplying the §2 mass, `T_μ=∑_V μ(c)≥X L^{κ−.0002}`. Thus `T_μ/|V|→∞` and Cauchy–Schwarz forces

    N₂(V) ≥ T_μ²/|V|−T_μ ≫ X L^{2κ−.0002}.

So (8) allows a factor `L^.1602` above this floor.

**Heuristic only.** Independent uniform endpoints for this many incidences would have expected `N₂(E)≪X L^{2κ+.087}|E|/Y` for any fixed test set E. This leaves `L^.073` in (8) above that model bound. Actual congruences, repeated labels and shared coefficients are not independent. Even for coprime labels n and n′, the joint root modulus `nn′≍X²L^{2σ}` is far larger than Y, so termwise CRT counting gives a rounding error larger than the expected mass per class. This is a short-interval correlation problem; none of the collision hypotheses is established.
