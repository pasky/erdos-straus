# REFRESH — a moving quota with losses from earlier cuts

## §0

Result: Conditional on the fixed-prime estimates below, the number of strict, whole-debt drops can be taken to grow as `.009 log w / log log w`, `w=log log p`, with all but the first by factors `>exp(w^.98)/2`. At every intermediate step one may keep an arbitrarily small specified fraction of the available **distinct** parents and of the offers per retained parent (§1). Only one profile and one correction key are needed for the next step. A moving, one-sided concentration test replaces regularity at individual output coordinates (§3).

Label: CONDITIONAL on [z132 SMOOTH](../z132/SMOOTH.md) §1 (Q), or alternatively the versions of [z132 QUADRATIC](../z132/QUADRATIC.md) §1 (A),(B) in §2 below, **open**, and on [z131 INTERSECT](../z131/INTERSECT.md) §6 (9), [z131 SIDESTEP](../z131/SIDESTEP.md) §5 (4), their inputs and the adaptations below. Use base `64dabdfcc` throughout: SMOOTH §2 launch via [z131 MESH](../z131/MESH.md), §§3–4 model matrix bound and signed forward argument (not the fixed-r conclusion); QUADRATIC §§1–3,5 multiplier restriction, grid lemma, positive q-marking and crowded-label argument; [z129 CHARGE](../z129/CHARGE.md) §3 lock. See their §0s for dependencies and review scopes, including Dirichlet GRH (external Lean verification reported in [z84 LIT_SCOUT](../z84/LIT_SCOUT.md) §2; unrefereed), Hughes arXiv:2612.15815v1 proof internals as adapted in z131 (unrefereed), CRT, PNT, Mertens, Brun–Titchmarsh, Stirling, prime and character bounds, linear sieve, moments and elementary inequalities. No independent audit of those inputs here.

Scope: At each sufficiently large **prescribed** prime in the six Mordell classes. Minima over both types, all lifts and all credits at the indicated direct levels only. Not a minimum over levels, not a transfer from an arbitrary state, not density of paid levels, not debt one, not ES. No effective onset. In particular positive useful r alone requires enormous w.

Review: none.

Triage: NULL (conditional progress on the FRONTIER §7 iteration question).

STATUS delta: none.

|Screen|Where|
|---|---|
|F1 odd squares|No launch prime `3 mod 4` split for `−p` at an odd unit square. Nor is the signed label bit available.|
|F2 numerator eight|`4bs−1` and square coefficient 4 are literal; no extra even factor or prediction at 131,241.|
|F3 composite controls|Primality in the twists and gcds. No prediction at 105,4545.|
|F4 restricted|Not even an integral triple; no prediction on ★, López or II₁ at 409,2521,3361.|

All sampling, also at near squares, fixes p. We use actual divisor incidences with the same giant prime in a crowded fibre, not a congruence sign as a divisor certificate. This addresses profile costs for *unpaid* minima; nothing here bounds the error for a final tied divisor (B2/B3).

## 1. Statement and transfer

Take p prime in `{1,121,169,289,361,529} mod 840`, use natural logs and set

    L=log p,   w=log L,   X=p^.05,   τ=log log w,
    r=⌊.009 log w / τ⌋,   X_i=X exp(−(i−1)w^.98),   V_i=(X_i,2X_i),  1≤i≤r.

At `0<k<p`, `k≡3 mod 4`, put `x=(p+k)/4`. Minimize the debt over positive integral lifts

    T=1 or p,    G|x,   k|T+4Gu²,   D₀=(u,x/G),   credit GD₀,   debt u/D₀.

For `i<r` let `D_i` be any product of `d_i=⌊w^.9898/(100 log w)^{i−1}⌋` distinct primes from `(w²,2w²]`. Set `D_r=1`. Shared primes among different banks are allowed. The theorem supplies r strict arrows between Type II (`T=p`) lifts attaining the unrestricted minima with respective (credit, minimum debt)

    (1,H) → (H,b₁) → (b₁s₂,b₂) → … → (b_{r−1}s_r,b_r),               (1)
    8X<H<17X,   D_i|b_i∈V_i,   1≤s_i≤L,   H/b₁>4.

The coefficients G are 1, 1, then divisors of `D_{i−1}`. Only the displayed minimizer has to credit the preceding debt; old credit need not be retained. The final debt takes at least `X L^{−I₀−o(1)}` distinct values, `I₀=2 log 2−1`. This extends fixed r, not to the length needed for payment: even the whole log decrease is `O(r w^.98)=o(w)` against `log X=.05L`.

**Arithmetic first.** Launch as in MESH §§1–2: `t≡3 mod 8` prime in `(L⁸,L¹⁶]`, `m=4H−1∈(32X,64X]`, `t|p+4H²`, `(H,(t+1)/4)=1`, `m|b₁²+4p`. Take `k₀=(p+4H²)/t`, `G=1,u=H`, giving `(H,x₀)=1` by `t x₀=p(t+1)/4+H²`. For every other lift use this rule: from b to c take

    A=bs,   g|A squarefree,   n=4A−1 | F_g(c)=c²+4pg,
    G=g,   u=(A/g)c,   k=(p+4Gu²)/n.                                  (2)

Use `b=H,s=g=1,c=b₁` at the first arrow. Integrality follows by multiplying the numerator by `4g` modulo n. Then `x=A V` where `nV=p+(A/g)c²`, `(V,c)=1`. This gives exactly credit A and debt c. In all cases `k≡3 mod 4`, `0<k<p`, `k≥p^{.95−o(1)}`, `x/k≤p^{.05+o(1)}`, `Gu²≤p^{.2+o(1)}`. With debt `≤p^{.05+o(1)}` and `>1`, both left sides of CHARGE §3 (2) are `≤p^{.7+o(1)}`, giving the lock. No slot-sharing requirement is used.

**Cut rule.** Put

    δ_i=w^−.01 τ^{i−1},    T_i=wδ_i²,    σ_i=T_i/τ  (i≥2).           (3)

At the end of stage i the construction exhibits a set of distinct `b_i` in one profile at one key (§4). Keep **any** fraction at least `exp(−T_i)` of that set and just one available history per retained debt. At the next step, `D_{i+1}` may be chosen after this cut. Apart from a negligible fraction of the retained set each member will have a list of at least `exp(.6 d_i)` distinct offers `(s,g)` satisfying (2) with at least one `c∈V_{i+1}` divisible by `D_{i+1}`. Keep **any** fraction at least `exp(−T_i)` per such list and choose just one admissible c per retained offer. The next set is obtained among these c. The cuts can see all the arithmetic and earlier choices. The hypotheses must hold uniformly over allowed choices; no assertion of extension for each individual history. The first bank is fixed before launch.

## 2. Analytic interfaces and uniform scales

Use the medium set, omissions, bands, `η=w^−.02`, `N=⌈w^.1⌉`, `h=(1−η)/N` of SMOOTH §2 (the set with all the nonband omissions for `f,s≤L`). The medium profile t of `F_f(b)` has `hw t_v` distinct prime hits in block v; retain total at most `100w`. Write `𝒟(z)=1−z+z log z`, `0 log 0=0`, `I(t)=∑ h𝒟(t_v)`. At step `i≥2` take `D=D_{i−1}, E=D_i`, and

    j=⌊hw(1+δ_i)⌋,   a=j/(hw),   J=Nj,   B_i=(1−η)w𝒟(a)≤T_i,
    S=2^J exp(−σ_i)/E,    S/2<s≤S,    ω(s)≤w^.7.                      (4)

Use only labels `4bs−1=Pq` where q is prime above `X^{1/w²}` and P comprises j distinct medium primes per block and one per band, all to exponent one. In particular SMOOTH (5) holds. The incoming profile uses a key `f≤L` fixed at the preceding step, the outgoing one `g|D`. Both are squarefree.

Here are the scale checks, uniformly over `2≤i≤r`:

    T_{i−1}=σ_i/τ,    w^.98≤T_{i−1},    T_r=w^{.98+o(1)},
    log(X/X_i)=(i−1)w^.98=o(σ_i),   σ_i=o(T_i),   δ_{i−1}=δ_i/τ,
    d_{i−1}≥w^{.9808−o(1)}≫T_i,    log E≤.021 d_{i−1},
    log D≪w^.9898 log w=o(wδ_i),    S=L^{log 2+o(1)}.

Indeed `τ^{2r}=w^{o(1)}` and `(100 log w)^r≤w^{.009+o(1)}`. All `≫` comparisons to `T_i` in this display have ratios tending to infinity. In particular the bank need only shrink by a **constant times** `log w` in size d per step; we use the constant `.021` rather than absorbing `log E` into the error of a profile estimate.

**Alternative assumptions to (Q).** Use QUADRATIC §1 with the present parameters at each i. In detail the one or `n_*=⌈w^.1⌉` distinct tags `(P_l,s_l)` have comparable P's and a common giant prime dyad `Q<q≤2Q` at `Q≍X_{i−1}S/P_l`, covering `4b_l s_l−1=P_l q`, `b_l∈V_{i−1}`; use ordinary consecutive powers of two. There are an absolutely bounded number per tag. Write `R=lcm P_l`, `k₀=4D lcm s_l`. Use all compatible unit progressions `q≡v mod K` formed from `P_l q≡−1 mod 4Ds_l` and the positive q-hit expansion QUADRATIC §3 (3) at the preceding profile t, marking at most `100w` per tag in total on average. These are hits on `(P_l q+1)²+64pf s_l²` at medium primes. As there set

    Λ(W)=∏_{l|W prime} ρ_g(l)/l,   ρ_g(l)=#{c mod l : l|F_g(c)},
    H(W)=∑_{q prime in dyad and progression} #{0<c≤2X : E|c, qW|F_g(c)},
    M(W)=X Λ(W)/(E L φ(K)).

Use the *original* X here even on a shorter dyad. Require:

* (A′) One tag: `|H(PU)−Λ(U)H(P)|≤exp(−w^.985)M(PU)` for nonempty squarefree U off P on at most `2w^.985` medium primes, including shared primes with K.
* (B) Exactly `n_*` tags: `H(R)≤exp(w^1.05) M(R)` for `K, RQ/X > exp(.5 w^1.05)`.

These are still open, not claimed for free from GRH. (Q) at the original X implies both: `log P` lies between `L exp(−2w^.98)` and `2w L exp(−w^.98)`, so `X/Z≤Q≤X L^−20000` with `Z=exp(L exp(−.9w^.98))`, and `K,EW≤Z` even at the high moment. Sum (Q) over the `WΛ(W)` compatible c-classes as in QUADRATIC §1. The main terms in (A′) cancel before a prime asymptotic; the relative model-scale error is `O(L^−999)`. For (B) use Brun–Titchmarsh on the main term. No modulus depending on the history cut occurs. The two easy ranges of (B) in QUADRATIC §2 hold unchanged: count c first for small K (`O(1)` giant factors), q first by BT and CRT for small `RQ/X`, using `E=L^{o(1)}`.

We also need `H(P)≪M(P)` for a single tag. In QUADRATIC §2 with `U=1` the arc length is `2X/(E q P)` and its product with `2^J` is now `≍exp(σ_i)X/X_{i−1}` between `exp(.9σ_i)` and `exp(1.1σ_i)`. The same grid proof applies: the arc length remains `L^{−log 2+o(1)}`, its rounded values satisfy `2^J δ_arc≥exp(.7 σ_i)`, `J∼w`, and `m=2⌈exp(500)w/σ_i⌉` has `m²=o(w)`. Thus the same `O(L^−20)` bad grid fraction, summation by BT since `(K,P)=1`, and the same absolute implied constant suffice. No estimate at U an extra medium prime follows from this.

## 3. Single-label concentration without a coordinatewise threshold

Fix one tag and progression. Write u for the output `F_g(c)` profile, `y_v=u_v−a≥0` after subtracting the forced P hits. Call a profile good if retained and

    G_* = w∑ h 𝒟(y_v) ≤ .001 T_i.

Then, uniformly,

    I₀+.55δ_i ≤ I(u) ≤ I₀+O(δ_i).                                   (5)

This is SMOOTH §6 (15) with its proof unchanged: Jensen for the average of y and the tangent at 2 below; `𝒟(a+y)≤I₀+O(|a−1|+√𝒟(y)+𝒟(y))` above. Here `η=o(δ_i)` and `1/(hw)=o(δ_i)` uniformly.

**Claim.** With `k_*=⌊T_i/√τ⌋`, the count in `H(P)` on nongood outputs is

    ≪ M(P) exp(−Ω(k_* log τ)).                                      (6)

The loss scale dominates `σ_i` even at the earliest steps. We use (A′) only to upper bound a positive, even moment. A moment upper bound as below on each one-tag progression suffices in its place.

For a fixed retained bad profile set `z_v=log y_v` when `y_v≥1`, `z_v=y_v−1` otherwise. Consider the centered sum

    Z_c=∑_{l medium, l∤P} z_{v(l)} (1_{l|F_g(c)}−ρ_g(l)/l).

On this profile `Z_c≥G_*/2`: indeed `z_v(y_v−1)≥𝒟(y_v)` on both pieces (`log y≤y−1`), `max |z_v|≪log w`, and the block mass errors off P cost `O(w^.4 log w)` by SMOOTH §2. For independent c-digits,

    log 𝔼 exp(±s Z_c) ≤ C s² G_*      (0<s≤1/2),
    𝔼 Z_c^{2k_*} ≤ (C′ k_* G_*)^{k_*}.

Indeed `z² exp(|z|/2)≪𝒟(y)` uniformly by Taylor at 1 and comparison at infinity, and the block root masses are at most `2hw`. Apply the elementary exponential estimate for centered Bernoulli variables and then use the even power series of cosh at `s=√(k_*/G_*)`, eventually `≤1/2` uniformly. For the unretained tail use instead `z_v=1`, `G_*=90w`; the threshold `Z_c≥G_*/2` and both estimates still hold by the total mass bound.

The **actual** sum of `Z_c^{2k_*}` over `H(P)` is at most

    O(M(P)) [(C′ k_* G_*)^{k_*} + exp(−.5 w^.985)].                   (7)

In fact (A′) applies to each nonconstant product of indicators in the expansion, with U the distinct primes that occur in the product; for the constant term there is no error. As in QUADRATIC §4 the sum of absolute coefficients times model probabilities is at most `exp(O(k_* log w))`: group ordered prime tuples by equality pattern, at most `(2k_*)^{2k_*}` choices; for d repetitions at l the cost including the coefficient is `≤(C log w)^d ρ_g(l)/l` by the binomial theorem and idempotence. Sum the remaining densities using `∑ ρ_g(l)/l≤2w` on this range. Since `T_r=w^{.98+o(1)}`, the loss fits the stated error uniformly. Use `H(P)≪M(P)` for the model term. Now Markov with `k_*/G_*≪1/√τ` proves (6) even after summing the `exp(O(w^.1 log w))` profiles. This choice of weights avoids spending powers of `log w` in the ratio of successive tilts. It does not bound the moment at the translating roots unconditionally.

## 4. Induction with the cuts already made

At each i keep one key and one retained profile t of `F_f(b_i)` with `t_v≥1−1/(hw)` and

    I(t)≤I₀+C₀δ_i,
    #distinct reached b_i ≥ (X_i/D_i) exp(−wI(t)−C₁ T_i).            (8)

The constants can be fixed once, not raised with i. Indeed for launch, use SMOOTH §2's MESH argument at key 1, `B=D₁`, class 0, with quota `⌊hw⌋`. Its actual arrival weight lower bound `exp(−O(w^.98))`, profile count, and pointwise weight bound `exp(wΔ+O(w^.9))` off the negligible deletion give one occupied profile with `I−Δ≪w^−.02`. The maximizing-prefix inequality in MESH §5 yields `I≤I₀+O(w^−.01)` by Cauchy, and `Δ≤I` gives (8). No later choice is imposed at launch.

### Forward step

Suppose (8) at `i−1` with `I=I(t)`. Use SMOOTH §4's forward argument and QUADRATIC §1's restriction on `ω(s)` at (3)–(4). Outside at most

    (X_{i−1}/D) exp(−wI−c₀ σ_i)                                     (9)

inputs in that profile on the whole progression, each b has at least

    (2^{d_{i−1}}/E) exp(−B_i−O(σ_i))                                 (10)

offers as in §1, with the single-prime cofactor and the specified quotas. Here and below `c₀>0` and the implied constants can be absolute for fixed input constants. We spell out the uniformity since substituting growing i into a fixed-i estimate would not suffice.

* In SMOOTH (9) the one-label and double-splitting log means are `−J log 2−B_i+O(w^.98)` and at most `−2J log 2−B_i+O(w^.98)` uniformly, by the same block factorials with `a=1+o(1)`. With the incoming test of mass `π≤exp(−wI+O(w^.6))`, the unsigned and signed second moments in SMOOTH §4 are each `≪π S m̄ w^{O(1)}+O(L^−40)`, `m̄` the sum of those one-label means in ordinary units over g. Indeed the CRT sums of the unsigned tests use the unaltered band and prime ranges, `X_{i−1}≥XL^{−o(1)}`, `S^{1/50}>D`, `exp(O(S))=X^{o(1)}`. The `ω(s)` deletion removes `o(S/log S)` by QUADRATIC §1. The determinant comparison in SMOOTH (10) still has `x≍X_{i−1}su∈[p^.049,p^.051]` (u a second multiplier), `4suD≤L³`, `x/(X_{i−1}/D)≪L³`, and the same short-factor window by the bounds on P. Thus the same pair estimate via INTERSECT (9) and SIDESTEP (4) is used with the same marks, not a correlation on the reached set.
* `S m̄=(2^{d_{i−1}}/E) exp(−B_i−σ_i+O(w^.98))≥exp(.65d_{i−1})` eventually. Chebyshev and the same lower sieve for small-prime avoidance give (10) before spacing with smaller exception than (9). For spacing take `d_sp=⌊3σ_i⌋` in the [MANY](../z131/MANY.md) §5 argument as in SMOOTH §4. Now `w^.98≤σ_i≤w^.99`, so `w^.9/σ_i≪w^−.08` and `log(w/σ_i)≤.02 log w`. The conditional failure probabilities `≤w^−.04` and `⌊d_sp/20⌋` necessary failures still give `exp(−Ω(σ_i log w))` by the binomial bound. After scaling the shifts by `E⁻¹` (`E<S` and the label has no prime through S), the second-digit transfer and Markov deletion for half of (10) are unchanged: `π S m̄ exp(O(w^.98)−Ω(σ_i log w))+O(L^−60)` expected failed pairs on the profile. The target arc fits since `X_i/(En)≫2^−J exp(σ_i−w^.98)` and the covered arc length is at most `2^−J exp(σ_i/2)`. This proves (9)–(10) with uniform constants.

First discard any parents under §1's cut rule. Equation (9) costs a negligible fraction of what is *left*, as `(C₁+1)T_{i−1}=o(σ_i)`. Apply (10), which exceeds `exp(.6d_{i−1})`, and make the separate cut per surviving list. Choose c as in §1. After pigeonholing the `2^{d_{i−1}}` keys, one g has at least

    X/(DE) exp(−wI−B_i−O(σ_i))                                      (11)

actual tuples. The two cuts and all previous losses in (8) cost `(C₁+2)T_{i−1}` in the logarithm; `log(X/X_{i−1})=o(σ_i)` also fits. This is the only use of (8)'s deficit, not a repeated assumption about the distribution of an arrival.

### Inverse step

Count *all* tuples of §2 on this progression with the incoming profile t, irrespective of histories or the s and c selections. The nonnegative q-mark expansion in QUADRATIC §3 (3) applies since `t_v≥1−1/(hw)`, `I<1`, and the exceptional resultant primes still divide integers of log size `O(L)`. With one tag it costs `exp(−wI+O(w^.6))/φ(4Ds)` in q-class weights. Hence by (6) the nongood c cost at most

    X/(DE) exp(−wI−B_i+O(w^.98)−Ω(k_* log τ)),

using `∑_P Λ(P)≤L exp(−B_i+O(w^.98))` from SMOOTH (17), `∑_s 1/φ(4Ds)≪w^{O(1)}/D` and the bounded dyad count. This is negligible in (11). Pigeonhole a single good output profile u at logarithmic cost `O(w^.1 log w)`. Write `I′=I(u)`; by (5),

    w(I′−I) ≥ .5 wδ_i > log D                                      (12)

uniformly eventually. This is the diagonal reserve. It does **not** come from the number of offers, and dropping it would lose the old progression price D.

Let `K(c,q)` count the tags of all the tuples just described at c and q. With `n=n_*` locally and `(K)_n` the falling factorial, the QUADRATIC §5 estimate gives

    ∑_{c of profile u,q} (K(c,q))_n exp(−nw I′)
        ≤ X/(E D^n) exp(−nwI+O(n w^.96)).                            (13)

Here are the uniformity details. A tag fixes b once q is fixed. For n distinct tags with union R of medium and band parts, use its medium profile y with `a≤y_v≤u_v`. Replace `I′` in the weight by `max(.3,I(y))` and drop the other c-profile restrictions, since `a≥1` and (5) holds. The expanded q-mark weight is `≤exp(−nwI+O(n w^.6))/φ(k₀)`. Apply (B), including the easy ranges, at the enlarged c-interval. The loss `w^1.05` is `O(n w^.95)` in log. The multiplier sum of `1/φ(k₀)` is `≤D⁻¹ exp(O(n w^.7 log w))` by the lcm argument there, using the `ω(s)` restriction. In the product sum retain comparability and `P_l≡P_1 mod D` at each tag. The matrix bound in QUADRATIC §5 (7) costs `D^{−n} exp(O(w))` including the substituted penalty: the log-width ratios are absolutely bounded since the common `X_{i−1}` cancels, `log D=o(w)`, and `Δ(y)≤I(y)` with `nwh=O(w)`. Thus no new dependence on the number of stages enters (13). This use of (B) requires **one** common q, not a pair of different giant-prime root conditions.

At each c only `O(1)` primes `q=p^{.05−o(1)}` divide `F_g(c)≪pL`. If half of (11) up to the stated losses is at `K(c,q)<2n`, divide that count by `O(n)` and use (12). Otherwise use `K^n≤2^n(K)_n` at `K≥2n` and Hölder with (13). Exactly as in QUADRATIC §6, this gives at least

    (X/E) exp(−(n/(n−1))(wI′+B_i+O(σ_i+w^.96)))

distinct c in the latter case: `D^n` cancels. In both cases the count is at least `(X_i/E) exp(−wI′−3T_i)` eventually, since `w/n≪w^.9`, `B_i≤T_i`, `σ_i=o(T_i)`. Thus choose `C₀` large enough for launch and (5), `C₁≥3` large enough also for launch. The bound just proved **resets** the latter constant, absorbing its preceding value through the *single* comparison before (11). All comparisons are uniform and deterministic at the one p, so no accumulated exceptional probability or growing constant is implicit. This proves (8), hence (1). ∎
