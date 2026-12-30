# REFRESH — a moving quota with losses from earlier cuts

## §0

Result: Two conditional iterations at a prescribed prime: a uniform schedule with adversarial cuts (§§1–4), and a longer transfer by balancing adjacent edge counts (§§5–8).

**§§1–4.** Under a common input such as (Q), the earlier fixed-r theorems already allow *some* unbounded r by taking successive thresholds, with no specified rate. Here `r=⌊.009 log w / log log w⌋`, `w=log log p`, with uniform constants, strict whole-debt drops by factors `>exp(w^.98)/2` after the first, and retention of **any** fraction `≥exp(−T_i)`, `T_i=w^.98 (log log w)^{2i−2}≤w^{.98+o(1)}`, of distinct parents and separately of structured offers per retained parent (§1). The log-weighted test in §3 avoids the threshold loss of QUADRATIC's blockwise L¹ test.

Label: CONDITIONAL on [z132 SMOOTH](../z132/SMOOTH.md) §1 (Q), or alternatively the versions of [z132 QUADRATIC](../z132/QUADRATIC.md) §1 (A),(B) in §2 below, **open**, and on [z131 INTERSECT](../z131/INTERSECT.md) §6 (9), [z131 SIDESTEP](../z131/SIDESTEP.md) §5 (4), their inputs and the adaptations below. Use base `64dabdfcc` throughout: SMOOTH §2 launch via [z131 MESH](../z131/MESH.md), §§3–4 model matrix bound and signed forward argument (not the fixed-r conclusion); QUADRATIC §§1–3,5 multiplier restriction, grid lemma, positive q-marking and crowded-label argument; [z129 CHARGE](../z129/CHARGE.md) §3 lock. See their §0s for dependencies and review scopes, including Dirichlet GRH (external Lean verification reported in [z84 LIT_SCOUT](../z84/LIT_SCOUT.md) §2; unrefereed), Hughes arXiv:2612.15815v1 proof internals as adapted in z131 (unrefereed), CRT, PNT, Mertens, Brun–Titchmarsh, Stirling, prime and character bounds, linear sieve, moments and elementary inequalities. No independent audit of those inputs here.

Separate result (§§5–7): A single signed collision budget for longer multipliers would sustain `Θ(log p)` strict drops from scale `p^.05` to `p^ε` for any fixed `0<ε<.05`, without another sign test at an arriving state. The cuts cost additively. Label: CONDITIONAL on (W) and the corrected (F) below, **both open**. The deductions use [z131 HARMONIC](../z131/HARMONIC.md) §2, CHARGE §3, SMOOTH §2 and MESH §2 (6) for (16), elementary counting, Mertens, Stirling and Dirichlet GRH; no signed determinant stack for this result. The sender fixed-label fixed-correction bound and the receiver triple bound are PROVED without (W),(F) (§6); the receiver same-correction second moment additionally uses (W), not (F). No implication from (Q) or TAIL (10) is claimed.

Extension (§8): By changing the quotas, the multiplier family and both open tests, the telescoping conclusion would reach `(log p)^1000` up to a bounded factor, or any fixed exponent `>4` with the tests continued that far. With the changed input ranges §8.6 gets down to `(log p)^{2+o(1)}`. The signed pair test now uses only **different giant primes**. Label: CONDITIONAL on (W′) and the corrected (F′), or just the corrected (E),(F′) via §8.5, and the indicated inputs (Dirichlet GRH, Mertens, Stirling, Brun–Titchmarsh and elementary counting, §8.6 also the smooth explicit formula; height obstruction there PROVED by the reciprocity argument of [z57 BFII](../../Z57_BFII.md) Lemma 2.1, Prop 2.2 and Cor 2.4, plus Linnik and PNT); no p-average or signed determinant. In particular (W′) reaches a much more severe discriminant regime than (Q). No implication between the two pairs of open tests claimed.

**Correction.** (F),(F′),(E) throughout use the `log q/log Q` tag correction at `8edb5a18b`. The earlier tests are superseded: that package fails the continuous random-model screen at (F),(F′) (in §8 even the predicted sum of total-variation losses diverges like `w`). This does not refute the earlier linear (E) alone. The new weights remove that slope only; see §§5,7,8.4 for heuristic scope.

Scope: At each sufficiently large **prescribed** prime in the six Mordell classes meeting the stated inputs. Minima over both types, all lifts and all credits at the selected direct levels only. Terminal debts `p^{.05+o(1)}` in §1, `≍p^ε` in §7 and polylogarithmic in §8. Not a minimum over levels, not a transfer from an arbitrary state, not density of paid levels, not debt one, not ES.

**Numerically vacuous.** No effective onset. In §2 already `r≥2` needs `log w` about 1650 or more on the large branch. At i=2 the comparison `.5 wδ₂>log D₁` needs `4 log w/τ≲w^.0002` (`log w` around `5·10⁴` at crossover). Ignoring floors, `log(d_{r−1}/T_r)/log w` is about `.0008−(.009 log 100+.018 log τ)/τ`, crossing zero around `τ=log log w≈170`. These are diagnostics, not sufficient thresholds. In §8.4 a margin of only `.0098` in the exponent must overcome losses of order `W^−.02`.

Review: Internal cross-lab Opus, all **ACCEPT-WITH-FIXES** (links resolve on integration).
* At `d1473cfc5`, [A](../../data/z133/xreview/REVIEW_REFRESH_OPUS.md) `a5ec323c0` and [B](../../data/z133/xreview/REVIEW_REFRESH_OPUSB.md) `080d4b402` checked §§0–4 line by line at the inherited interfaces, especially uniformity, concentration, spacing, reset and cuts. Replays included scale comparisons, inequalities and 754 / 7,467 toy lifts.
* At `463c06889`, [C](../../data/z133/xreview/REVIEW_REFRESH_OPUSC.md) `5574e3c2f` and [D](../../data/z133/xreview/REVIEW_REFRESH_OPUSD.md) `7e05e5aed` checked §§5–8.4 at careful-sketch level, including lock, companion and telescoping arguments. Both flagged the uncorrected prime-density slope; numeric checks included the variance and margins, D also a toy outgoing profile. No re-audit of §§1–4 or ONETAG.
* [E](../../data/z133/xreview/REVIEW_REFRESH_OPUSE.md) `2654fccef` reviewed `463c06889..67d0c31a3`, chiefly §§8.5–6, with §§5–8 read for context, endpoint estimates at the explicit-formula interface; replays included 35,772 sign checks and a small Linnik example. [F](../../data/z133/xreview/REVIEW_REFRESH_OPUSF.md) `5ed6f77e2` audited `67d0c31a3..8edb5a18b`, all uses of the corrected weight and first-order heuristic including an outgoing-profile toy, not actual-root flux or second-order correlations.
* No independent reproof of the inherited analytic stack, verification of the open inputs, priority audit or separate review of subsequent wording fixes.

Triage: NULL (conditional progress on the FRONTIER §7 iteration question; §8.6 is not a new barrier).

STATUS delta: none.

|Screen|Where|
|---|---|
|F1 odd squares|No launch prime `3 mod 4` split for `−p` at an odd unit square. Nor is the signed label bit available.|
|F2 numerator eight|`4bs−1` and square coefficient 4 are literal; no extra even factor or prediction at 131,241.|
|F3 composite controls|Primality in the twists and gcds. No prediction at 105,4545.|
|F4 restricted|Not even an integral triple; no prediction on ★, López or II₁ at 409,2521,3361.|
|Flux calibration|The model marginal difference has no prime-density slope with the corrected weights under the assumptions in §7; no estimate on actual flux.|

All sampling, also at near squares, fixes p. We use actual divisor incidences with the same giant prime in a crowded fibre, not a congruence sign as a divisor certificate. This addresses profile costs for *unpaid* minima; nothing here bounds the error for a final tied divisor (B2/B3).

## 1. Statement and transfer

Take p prime in `{1,121,169,289,361,529} mod 840`, use natural logs and set

    L=log p,   w=log L,   X=p^.05,   τ=log log w,
    r=⌊.009 log w / τ⌋,   X_i=X exp(−(i−1)w^.98),   V_i=(X_i,2X_i),  1≤i≤r.

At `0<k<p`, `k≡3 mod 4`, put `x=(p+k)/4`. Minimize the debt over positive integral lifts

    κ=1 or p,    G|x,   k|κ+4Gu²,   D₀=(u,x/G),   credit GD₀,   debt u/D₀.

For `i<r` let `D_i` be any product of `d_i=⌊w^.9898/(100 log w)^{i−1}⌋` distinct primes from `(w²,2w²]`. Set `D_r=1`. Shared primes among different banks are allowed. Fix the constants in the §0 analytic inputs, in particular `C_Q` if using (Q), before p. For every sufficiently large such p satisfying those inputs uniformly over §2's permitted stages, banks, profiles, keys, tags and progressions, the theorem supplies r strict arrows between Type II (`κ=p`) lifts attaining the unrestricted minima with respective (credit, minimum debt)

    (1,H) → (H,b₁) → (b₁s₂,b₂) → … → (b_{r−1}s_r,b_r),               (1)
    8X<H<17X,   D_i|b_i∈V_i,   1≤s_i≤L,   H/b₁>4.

The coefficients G are 1, 1, then divisors of `D_{i−1}`. Only the displayed minimizer has to credit the preceding debt; old credit need not be retained. The final debt takes at least `X L^{−I₀−o(1)}` distinct values, `I₀=2 log 2−1`. This extends fixed r, not to the length needed for payment: even the whole log decrease is `O(r w^.98)=o(w)` against `log X=.05L`.

**Arithmetic first.** Launch as in MESH §§1–2: `t≡3 mod 8` prime in `(L⁸,L¹⁶]`, `m=4H−1∈(32X,64X]`, `t|p+4H²`, `(H,(t+1)/4)=1`, `m|b₁²+4p`. Take `k₀=(p+4H²)/t`, `G=1,u=H`, giving `(H,x₀)=1` by `t x₀=p(t+1)/4+H²`. For every other lift use this rule: from b to c take

    A=bs,   g|A squarefree,   n=4A−1 | F_g(c)=c²+4pg,
    G=g,   u=(A/g)c,   k=(p+4Gu²)/n.                                  (2)

Use `b=H,s=g=1,c=b₁` at the first arrow. Integrality follows by multiplying the numerator by `4g` modulo n. Then `x=A V` where `nV=p+(A/g)c²`, `(V,c)=1`. This gives exactly credit A and debt c. In all cases `k≡3 mod 4`, `0<k<p`, `k≥p^{.95−o(1)}`, `x/k≤p^{.05+o(1)}`, `Gu²≤p^{.2+o(1)}`. With debt `≤p^{.05+o(1)}` and `>1`, both left sides of CHARGE §3 (2) are `≤p^{.7+o(1)}`, giving the lock. No slot-sharing requirement is used.

**Cut rule.** Put

    δ_i=w^−.01 τ^{i−1},    T_i=wδ_i²   (1≤i≤r),    σ_i=T_i/τ  (i≥2). (3)

At the end of each stage `i<r` the construction exhibits a set of distinct `b_i` in one profile at one key (§4). Keep **any** fraction at least `exp(−T_i)` of that set and just one available history per retained debt. At the next step, `D_{i+1}` may be chosen after this cut. Apart from a negligible fraction of the retained set each member has the **structured list** of §4 (10), of size at least `exp(.6 d_i)`. These are distinct `(s,g)` with `g|D_i`, `S/2<s≤S`, `ω(s)≤w^.7`, `4b_i s−1=Pq` with P profiled at the next quota j and q prime `>X^{1/w²}` (parameters (4) at `i+1`), admitting (2) at some `c∈V_{i+1}` divisible by `D_{i+1}`. Keep **any** fraction at least `exp(−T_i)` of each list supplied by (10), not of all algebraic lifts, and choose just one admissible c per retained offer. The next set is obtained among these c. The cuts can see all the arithmetic and earlier choices. The hypotheses must hold uniformly over allowed choices; no assertion of extension for each individual history. The first bank is fixed before launch.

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

Indeed `τ^{2r}=w^{o(1)}` and `(100 log w)^r≤w^{.009+o(1)}`. Every bank has `log D_i≤w^.9898 log(2w²)=o(w)`; in particular `D₁≤L^.01` for launch and `D≤L` in SMOOTH §3. All `≫` comparisons to `T_i` in this display have ratios tending to infinity. In particular the bank need only shrink by a **constant times** `log w` in size d per step; we use the constant `.021` rather than absorbing `log E` into the error of a profile estimate.

**Alternative assumptions to (Q).** Use QUADRATIC §1 with the present parameters at each i. In detail the one or `n_*=⌈w^.1⌉` distinct tags `(P_l,s_l)` have comparable P's and a common giant prime dyad `Q<q≤2Q` at `Q≍X_{i−1}S/P_l`, covering `4b_l s_l−1=P_l q`, `b_l∈V_{i−1}`; use ordinary consecutive powers of two. There are an absolutely bounded number per tag. Write `R=lcm P_l`, `k₀=4D lcm s_l`. Use all compatible unit progressions `q≡v mod K` formed from `P_l q≡−1 mod 4Ds_l` and the positive q-hit expansion QUADRATIC §3 (3) at the preceding profile t, marking at most `100w` hits for one tag or `100n_*w` total for `n_*` tags. These are hits on `(P_l q+1)²+64pf s_l²` at medium primes. As there set

    Λ(W)=∏_{l|W prime} ρ_g(l)/l,   ρ_g(l)=#{c mod l : l|F_g(c)},
    H(W)=∑_{q prime in dyad and progression} #{0<c≤2X : E|c, qW|F_g(c)},
    M(W)=X Λ(W)/(E L φ(K)).

Use the *original* X here even on a shorter dyad. Require:

* (A′) One tag: `|H(PU)−Λ(U)H(P)|≤exp(−w^.985)M(PU)` for nonempty squarefree U off P on at most `2w^.985` medium primes, including shared primes with K.
* (B) Exactly `n_*` tags: `H(R)≤exp(w^1.05) M(R)` for `K, RQ/X > exp(.5 w^1.05)`.

These are still open, not claimed for free from GRH. At equal parameters (A′) asks less than QUADRATIC (A) (fewer primes and larger error). Its fixed-r (A),(B) with different quotas and `X/4^{i−1}` do not directly give the present estimates. (Q) at the original X implies both: `log P` lies between `L exp(−2w^.98)` and `2w L exp(−w^.98)`, so `X/Z≤Q≤X L^−20000` with `Z=exp(L exp(−.9w^.98))`, and `K,EW≤Z` even at the high moment. Sum (Q) over the `WΛ(W)` compatible c-classes as in QUADRATIC §1. The main terms in (A′) cancel before a prime asymptotic; the relative model-scale error is `O(L^−999)`. For (B) use Brun–Titchmarsh on the main term. No modulus depending on the history cut occurs. The two easy ranges of (B) in QUADRATIC §2 hold unchanged: count c first for small K (`O(1)` giant factors), q first by BT and CRT for small `RQ/X`, using `E=L^{o(1)}`.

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

Indeed `z² exp(|z|/2)≪𝒟(y)` uniformly by Taylor at 1, continuity down to `𝒟(0)=1` and comparison at infinity, and the block root masses are at most `2hw`. Apply the elementary exponential estimate for centered Bernoulli variables and then use the even power series of cosh at `s=√(k_*/G_*)`, eventually `≤1/2` uniformly. For the unretained tail use instead `z_v=1`, `G_*=90w`; the threshold `Z_c≥G_*/2` and both estimates still hold by the total mass bound.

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

Let `𝒦(c,q)` count the tags of all the tuples just described at c and q. With `n=n_*` locally and `(𝒦)_n` the falling factorial, the QUADRATIC §5 estimate gives

    ∑_{c of profile u,q} (𝒦(c,q))_n exp(−nw I′)
        ≤ X/(E D^n) exp(−nwI+O(n w^.96)).                            (13)

Here are the uniformity details. A tag fixes b once q is fixed. For n distinct tags with union R of medium and band parts, use its medium profile ψ with `a≤ψ_v≤u_v`. Replace `I′` in the weight by `max(.3,I(ψ))` and drop the other c-profile restrictions, since `a≥1` and (5) holds. The expanded q-mark weight is `≤exp(−nwI+O(n w^.6))/φ(k₀)`. Apply (B), including the easy ranges, at the enlarged c-interval. The loss `w^1.05` is `O(n w^.95)` in log. The multiplier sum of `1/φ(k₀)` is `≤D⁻¹ exp(O(n w^.7 log w))` by the lcm argument there, using the `ω(s)` restriction. In the product sum retain comparability and `P_l≡P_1 mod D` at each tag. The matrix bound in QUADRATIC §5 (7) costs `D^{−n} exp(O(w))` including the substituted penalty: the log-width ratios are absolutely bounded since the common `X_{i−1}` cancels, `log D=o(w)`, and `Δ(ψ)≤I(ψ)` with `nwh=O(w)`. Thus no new dependence on the number of stages enters (13). This use of (B) requires **one** common q, not a pair of different giant-prime root conditions.

At each c only `O(1)` primes `q=p^{.05−o(1)}` divide `F_g(c)≪pL`. If half of (11) up to the stated losses is at `𝒦(c,q)<2n`, divide that count by `O(n)` and use (12). Otherwise use `𝒦^n≤2^n(𝒦)_n` at `𝒦≥2n` and Hölder with (13). Exactly as in QUADRATIC §6, this gives at least

    (X/E) exp(−(n/(n−1))(wI′+B_i+O(σ_i+w^.96)))

distinct c in the latter case: `D^n` cancels. In both cases the count is at least `(X_i/E) exp(−wI′−3T_i)` eventually, since `w/n≪w^.9`, `B_i≤T_i`, `σ_i=o(T_i)`. Thus choose `C₀` large enough for launch and (5), `C₁≥3` large enough also for launch. The bound just proved **resets** the latter constant, absorbing its preceding value through the *single* comparison before (11). All comparisons are uniform and deterministic at the one p, so no accumulated exceptional probability or growing constant is implicit. This proves (8), hence (1). ∎

**Interface.** [ONETAG](ONETAG.md) §§5–6 at `1f8b93247` additionally selects c avoiding all shared medium hits. With that selection (rather than arbitrary admissible c), (A′) can be restricted to `(U,K)=1`: use the sum off K in (7), decreasing the threshold to `G_*/3` as there. This is a separate strengthening, not an input above.

## 5. A different iteration: pool three factors of the multiplier

Here the analytic questions are different; I do not know how to deduce them from the earlier assumptions in this note. The aim is to leave the precision scale `exp(−w^{.98+o(1)})` altogether. Counting just one multiplier dyad misses two facts: one can sum a harmonic range of dyads *three times*, and to pass a chain between consecutive dyads one need only balance two empirical marginals, not compare either to Lebesgue measure. The gain is large enough that several kinds of repeats can be left in the transition with no leading loss even after `Θ(L)` successive cuts.

Fix `0<ε<.05` and p as before, still `L=log p, w=log L`. Put `Y₀=2^{⌊.05L/log 2⌋}`, `Y_i=Y₀/4^i`, and stop at the largest m with `Y_m≥p^ε`. Let `V_i=(Y_i,2Y_i]` on integers, `0≤i≤m`; these scales replace those in §1. At each `0≤i<m` write `Y=Y_i`. An edge from `b∈V_i` to `c∈V_{i+1}` is a tuple with positive g,t,h, g squarefree, satisfying

    s=g t h,   n=4bs−1=Pq,   n | c²+4p g t²,   (c,t)=1,              (14)

with further filters below. Before any counting, take

    G=g,    u=b h c,   k=(p+4G u²)/n,    x=(p+k)/4.

Indeed `4gt²(p+4Gu²)≡4pgt²+c² mod n`, so k is integral. It is `3 mod 4` and in `(0,p)` at the sizes below. We have `x=bgh V` with `n V=p t+b h c²`; thus `(c,V)=1` by `(c,pt)=1`. Credit is **bgh**, debt **c**. Since `s=p^{o(1)}`, the bounds in §1 for `Gu²,x/k,k` and the lock hold unchanged. The coefficient `g t²` in the quadratic is not the lift coefficient: t is the uncredited part of `(n+1)/(4b)`. Taking consecutive edges gives a chain of unrestricted Type II minima with strict drops by factors in `(2,8)` between successive debts. No requirement that the artificial first b was a minimum: m edges give m minima and `m−1` drops.

**Filters.** Put `A=L exp(−3 w^.98)`, `Z=exp(A)` in §§5–7 only. Let `𝒥` consist of products of one prime in `(Z^{1/3},Z^{1/2}]` and exactly `j₀=⌊∑ 1/l⌋` distinct primes in `(L^{100},Z^{1/(2w)}]`, the sum being over primes in that latter interval. Use `g,t,h∈𝒥`, not necessarily pairwise coprime. Then

    j₀∼w,   Z^{1/3}<h≤Z,   τ₀(h)=2^{j₀+1}≤L^.71,   ∑_{h∈𝒥} 1/h=L^{1+o(1)},  (15)

where `τ₀` counts divisors. Indeed by Mertens `j₀=w−3w^.98−O(log w)<w`; the prime ranges are disjoint, the upper-prime harmonic sum tends to `log(3/2)` and the lower-prime sum to the `j₀`th power divided by `j₀!` is `exp((1+o(1))w)` by Stirling. Repeats lose `o(1)` relatively by the prime floor.

Use the §2 medium set and `P` squarefree with exactly `⌊hw⌋` primes in each block (here h in the quota denotes the **block width** of §2, not the multiplier factor), no others. Require `(P,s)=1` and every prime of P split for `−pg`. The remaining factor q is prime. For clarity write `λ(P)=2^{ω(P)}/P`. Uniformly at fixed `g,t,h` the relevant products satisfy

    L exp(−2w^.98) ≤ log P ≤ 2w L exp(−w^.98),   ∑_P λ(P)=L^{1+o(1)}.  (16)

The height follows even using just the bottom of the last block for the lower bound. For the mass use the argument of MESH §2 (6): the conductor of the split twist is at most `4pZ`, ramified at p, so the GRH prime estimate above `L^{10⁹}` and harmonic summation cost `o(1)` on each full block. Omissions of the bands, the lower cutoff and the other §2 deletions cost `O(w^.4)` total, factors of s negligibly. Ordered split-prime choices with weights `2/l` in each block have total mass before powering equal to the block width times w up to those errors and `O(1)` per block. Divide by the factorials and use Stirling, ignoring a relative `o(1)` repeated-prime loss. This gives (16). In particular `P=p^{o(1)}` and `q=Y p^{o(1)}` is much larger than all the small factors, so the Pq decomposition is unique.

For each tag `e=(g,t,h,P,q)` with `Q=4Ys/P`, `Q<q≤2Q`, `Pq≡−1 mod 4s`, `b=(Pq+1)/(4s)`, use the weight

    a_e=(b/Y) (log q/log Q) ∏_{3≤l≤L^{10} prime, l|b} (l−2)/(l−1).

Give every edge of that tag weight `a_e`, the same at both ends. The weight is defined even before seeing c. By Mertens `1/w≪a_e≤3` eventually (`1≤log q/log Q≤1+log 2/log Q`). The first and last factors compensate heuristically for `1/b` in the root density and for a small prime dividing b never dividing `4bs−1`, whereas if it does not divide b and s runs over units, avoidance costs `(l−2)/(l−1)`.

**Weight correction (Opus C and D at `463c06889`).** The middle factor is new throughout §§5–8, including (E). In a continuous prime-density comparison at fixed `P,s`, writing `x=b/Y`, the prime intensity carries `1/log q` with `q=Qx−1/P`. Without the correction, even after canceling the other factors, its normalized squared distance from flat on `1<x≤2` is `(1−2(log 2)²+o(1))/(log Q)²`, by expanding in `1/log Q` and taking the variance of `log x`. This alone would miss the budgets (F),(F′) against flat arrivals: the old model excess summed in (F) is `≍_ε1/L`, and even the sum of model total variations in §8 diverges as `≍w`. The new factor cancels the slope exactly in that comparison; `b/(4bs−1)` is constant in b up to relative `O(1/Y)`. Model arrivals stay flat since the added factor does not depend on c. This is a calibration, **not** a proof of the new tests or their equivalence to the old ones.

**Open one-tag estimate (W).** For each permitted `g,t,h,P` let `Q=4Ys/P`. In `Q<q≤2Q` on primes, require `Pq≡−1 mod 4s k₁` with `1≤k₁≤Z³` integral, `(k₁,P)=1`. For `d=1` or a prime divisor of t, assume uniformly

    ∑_q #{Y/4<c≤Y/2 : d|c, Pq|c²+4p g t²}
          ≤ C_W Y λ(P)/(d L φ(4s k₁)),                               (W)
    and ≥ Y λ(P)/(C_W L φ(4s)) for k₁=d=1.

Here and for (W′), fix `C_W≥1` in advance: require the upper bound with factor `C_W` uniformly at every `0≤i<m` and every permitted `g,t,h,P,k₁,d`, and the lower bound with factor `1/C_W` only at `k₁=d=1`. The q interval gives **exactly** the b interval at `k₁=1` by integrality of Y, and the extra class asks for `k₁|b`. This is a constant-factor location test at a single giant prime, with coefficient up to `Z³` and q and c on moving scales; not (Q) in its stated range. For example, an analogue of (Q) with `X` replaced by Y at these scales, the c interval in (W), coefficient `g t²` and moduli `M=dP, K=4s k₁` suffices: sum over `2^{ω(P)}` c-classes, using GRH on the residual split sign at q as in SMOOTH §5 (still ramified at p). The class moduli are `p^{o(1)}` against `Q≥p^{ε−o(1)}`. The expected count per (W) is `Y p^{o(1)}`, yet the interval per orientation modulo `Pq` has length `≍1/s`, so the short-multiplier grid estimates do not establish (W).

## 6. Which repeated edges can be paid for?

Use **all** the edges of §5; `M_i` denotes the total weight. Under (W), uniformly in i,

    M_i=Y_i L^{3+o(1)}.                                              (17)

Indeed by (W) at `k₁=d=1` the count before imposing coprimality with t is `≍_ε Y λ(P)/(L φ(4s))` per `g,t,h,P`. Excluding `(c,t)>1` costs a relative `O_ε(∑_{l|t prime}1/l)=o(1)` by (W). Summing with `1/s≪1/φ(4s)≪w/s`, (15),(16) give `Y L^{3+o(1)}` edges; the weights preserve this order in powers of L. This proves (17).

**One P.** Group edges by `(c,g,t,q,P)` and let a group have size m′. The value `b h=(Pq+1)/(4gt)` is fixed throughout the group. Each other possible `h′∈𝒥` lies in `(h/2,2h]`, determines b′ and satisfies `h′|b h`. This is exactly `k₁|b` with `k₁=h′/(h,h′)`; if `(k₁,P)>1` it is impossible. Use (W), `φ(4s)/φ(4s k₁)≤k₁⁻¹∏_{l|k₁ prime}(1−1/l)⁻¹≪w/k₁`, and

    ∑_{h/2<h′≤2h} (h,h′)/h′ ≤ ∑_{d|h} ∑_{h/(2d)<u≤2h/d} 1/u ≪ τ₀(h).

Consequently `∑ (m′)²≤M_i L^{.71+o(1)}`, by counting one base edge and then one possibly repeated companion and using (15). We also have `∑ (m′)^4≤M_i L^{O(1)}`. Indeed with three companions use `k₁=lcm(r₁,r₂,r₃)`, `r_j=h′_j/(h,h′_j)≤h′_j≤Z` because the actual companions belong to `𝒥` by (15), so the lcm is within `Z³` in (W). Each r leaves at most `τ₀(h)` choices of h′. Thus the loss over the unrestricted one-tag bound is

    ≪_ε w τ₀(h)^3 ∑_{r₁,r₂,r₃≤Z} 1/lcm(r₁,r₂,r₃) ≤ L^{O(1)}:

the Euler majorant has factors `1+∑_{a≥1} ((a+1)³−a³)/l^a=1+O(1/l)` for primes through Z. Both moment comparisons allow an extra `O(w)` from the weight lower bound. Keeping the moments, rather than deleting large group sizes at a modest power of L, avoids a potentially costly bias in the outgoing marginal in §7.

**Several P.** For fixed `c,g,t`, there are `O_ε(1)` q because each divides `c²+4pgt²≪p^{1+o(1)}`. For one such q the P are short divisors in one unit class `−1/q mod g t`. By HARMONIC §2 (3) the number of ordered triples of distinct such divisors summed over c (class allowed to vary) is

    ≪ Y L^{12} (g t)^{−4/3}.

Precisely, its proof needs `P≤Y^.1`, `ω(P)≤2w`, the lcm of three P's below `Y/4`, and at most two simple roots per prime power since all are units off `2pgt`. These hold by (16); it does not matter that `g t²` in the quadratic is not `g t` in the class. The same six dyad and harmonic costs are bounded using `log Y≤L`. For each group `G_*=(c,g,t,q)` let N count its P's. By the bound just proved, **without** (W),

    ∑_{G_* : N≥3} N³ ≪_ε Y L^{12} ∑_{g,t>Z^{1/3}} (g t)^{−4/3} ≪_ε Y L^{12} Z^{−2/9}.

Indeed the count of distinct ordered triples controls `N³` for `N≥3`, even allowing an arbitrary common class, and there are only `O_ε(1)` q. The total ordered pairs in these groups, now allowing repeats of P, are at most

    ∑_{G_* : N≥3} N ∑_{P in group} (m′)²
        ≤ (∑_{G_* : N≥3} N³)^{1/2} (∑ (m′)^4)^{1/2} ≪_ε M_i L^−100

by Cauchy and (W) via the fourth moment. For `N≤2` use the second moment above directly. Thus:

* Among ordered pairs of edges at the same receiver c, pairs with the same key `(g,t)` have total weight `≤M_i L^{.71+o(1)}` under (W), using Cauchy over the `O(1/ε)` possible q (a constant loss) and the weight upper bound. Different keys have different `gt²` by squarefreeness of g, so their labels have gcd dividing the nonzero difference `gt²−g′t′²` and cannot share their giant prime.
* Unconditionally at one sender b, each fixed `(g,t,h)` occurs `≤2^{ω(P)+1}≤L^.71` times: the label and its factorization are fixed, `n>Y`, and the count per residue class is at most one. This does **not** include changing the factorization `s=g t h` of the multiplier while keeping n fixed.

The third harmonic factor in (17) is consequential: raw square-root sampling loss at mean degree `L^{2+o(1)}` would already cost `L^{−1+o(1)}` per cut before allowing these repeats.

## 7. A single signed collision budget sufficient for all m levels

For an intermediate dyad `1≤i<m`, write `u_i(z)` for the total incoming weight at `z∈V_i` divided by `M_{i−1}`, and `v_i(z)` for the total outgoing weight there divided by `M_i`. In `∑_z u_i(z)²` omit ordered pairs with the **same (g,t)**; in `∑_z v_i(z)²` omit pairs with the **same (g,t,h)**. Denote the two remaining sums by `U_i,V_i^*`, respectively. Keep the negative term in full. An open, one-sided test is

    ∑_{1≤i<m} Y_i (U_i+V_i^*−2∑_{z∈V_i} u_i(z)v_i(z)) ≤ C_F L^−1.05.  (F)

All edges here are taken before conditioning on a chain or on earlier cuts, **without** deleting repeated labels. (F) involves only pairs on the same or adjacent scales. A sufficient but stronger version bounds each summand above by `O_ε(L^−2.05)`. No main term for either marginal is used in the deduction, but matching the model main terms is a necessary plausibility check. In particular this is a bound for an *excess*, not an upper bound allowing a fixed constant times the expected total collision count. (F) is much more demanding in that respect than [z132 TAIL](../z132/TAIL.md) (10), and the edge sets are different.

**First-order model screen for §§7–8 (Assessment).** Put `B=L` here, `B=log Y` in §8. As a calibration aim for relative L² mismatch `o(B^−1.03)` per cut, stronger than needed for a squared bias `o(B^−2.05)`. This is a per-level screen, not a necessary consequence of an aggregate inequality. Model the marginals by normalizing the expected unnormalized masses. Use continuous prime intensity, random translating roots, an unbiased split sign, and independent uniform unit digits of s at odd primes through `B^10` **also under the tag filters**. These are assumptions of a heuristic, not claims about the actual p.

* At an outgoing z the smooth factors at fixed s,P give `(z/Y)(log q/log Q)/(n log q)=(1+O(1/Y))/(4Ys log Q)`. At each small prime l, averaging over s when `l∤z` gives avoidance `(l−2)/(l−1)`; when `l|z` avoidance is automatic and the weight inserts that same factor. Without the unit-equidistribution assumption the nonzero z-classes can still differ. The mixture of `1/log Q` constants creates no z-slope.
* At an incoming z each q contributes root density proportional to `2^{ω(P)}(1+(−pg/q))/(Pq)` times a weight independent of z, before the `(z,t)=1` restriction. In the independent model the relative cost from primes of t dividing z is `O(ω(z) B^{−100})` up to log powers. The residual local factors above `B^10` dividing z are of size `1+O(1/l)` in this model; the centered squared cost is `O(∑_{l>B^10} l^{−3})` (even `O(B^−9)` relative error suffices by counting divisors that are prime). Thus the model gives `Y_i∑_z(ū_i(z)−v̄_i(z))²=o(B^−2.05)` for the two normalized main terms. None of this controls the actual `χ_p(4zs−1)` fluctuations, root positions, shared-prime effects in pairs or cross-correlations of the two measures.

**Conditional theorem.** Fix `0<ε<.05`, `C_W,C_F≥1`. There is `p₀(ε,C_W,C_F)` such that for every hard prime `p>p₀` satisfying (W) as quantified in §5 and (F) with these constants, there is a path of m edges from `V₀` to `V_m`, giving `m−1=(.05−ε)L/log 4+O(1)` strict whole-debt decreases among unrestricted minima with terminal debt in `[p^ε,8p^ε]`. In fact any initial set of edges of normalized weight θ reaches a set of terminal edges of normalized weight `≥θ−O_ε(L^−.025)`, where weight at stage i is divided by `M_i`. One may also delete arbitrary edges during the construction, subtracting the sum of their normalized weights at their respective stages from the lower bound.

**Proof.** By (17), §6 and `a_e≤3`, the omitted pair masses times `Y_i` are at most `Y_i L^{.71+o(1)}(1/M_{i−1}+1/M_i)≤L^{−2.29+o(1)}` per i, including identical edges. Thus (F) gives

    ∑_{1≤i<m} Y_i ∑_z (u_i(z)−v_i(z))² ≪_ε L^−1.05,
    ∑_{1≤i<m} ½∑_z |u_i(z)−v_i(z)| ≪_ε L^−.025

by Cauchy twice and `m=O(L)`, `#V_i=Y_i`. At any stage the reached intermediate debts carry incoming probability at least the previous normalized retained weight. Their outgoing probability is no smaller than this minus the total-variation distance on that dyad. Every outgoing edge there can be taken from some retained history by (14); only the debt has to agree, not a key, profile, label or slot. Remove the next cut and iterate this additive inequality. Starting with θ=1 proves the claim. ∎

This is a way of **not** proving distinctness estimates on a progressively conditioned population. It does not derive (F) by comparing independent copies of root positions, or permit harmonic pooling of actual divisors from different shifts. In particular an elementary count using `(n,n′)|gt²−g′t′²` on the receiver side still has to place two roots in an interval shorter than either label, and says nothing about the mixed term. No estimate here forces a terminal hit even if the remaining tests held for every fixed ε.

## 8. Moving the scales to polylog and removing **all** equal-giant pairs

This version uses open estimates further down the scale. It is not a substitution of a decreasing ε in §7. On the sender side we can now afford **all** repeated factorizations of a label. On the receiver side we leave different giants at one key in the open estimate: uniformly bounding the *number* of giant factors of `c²+4pgt²` by a constant is no longer available.

### 8.1. Statement and new weights

Keep `Y₀,Y_i,V_i` and the arithmetic (14), stopping at the largest m with `Y_m≥L^{1000}`. Replace the filters in §5 by the following, local to `Y=Y_i`:

    T=log Y,   W=log T,   A=T exp(−3 W^.98),   Z=exp(A),
    j_g=⌊W⌋,   j_t=j_h=⌊W/2⌋,   J=⌊1.2 W⌋.

* For each of `g,t,h`, use one large prime from `(Z^{1/3},Z^{1/2}]` and exactly `j_g,j_t,j_h` respectively small primes from `(T^{100},Z^{1/(4W)}]`.
* P contains exactly J primes from `(T^{100},exp(T exp(−5W^.98))]`, each split for `−pg`. All the listed factors across P,g,t,h are distinct. No bands or earlier omission sets. The q in `n=Pq` is prime. Use the full tag weight `a_e` of §5 with T in place of L in the prime cutoff, in particular `1/W≪a_e≤3`.

Thus `Z^{1/3}<g,t,h≤Z^{.75}`, `P≤Z^{o(1)}`, `q≥Y Z^{1−o(1)}` and `q=Y^{1+o(1)}`. In particular q is unique and larger than `2Y Z^.75`, not just a fixed power of Y. The factors are `p^{o(1)}` apart from q, uniformly, so the exact transfer in §5 and its unrestricted lock are still valid. These are all Type II steps, releasing old credit and not preserving any slot by requirement.

**(W′).** Use (W) with these parameters, T in place of L in both bounds, `1≤k₁≤Z`, still `Q=4Ys/P` and `λ(P)=2^J/P`. As before only upper bounds are needed when `d k₁>1`. This tests q **larger** than Y and goes down to `Y≍L^{1000}`. While `q≥L^{1000}` still leaves room for the GRH prime count with the p twist and class modulus `Y^{o(1)}`, no root-location bound on this scale is inferred from that fact. In particular, near the bottom p is much larger than every fixed power of q.

Define `M_i,u_i,v_i` by the actual weights as in §§6–7. For two measures `a_i,b_i` among `u_i,v_i` write `[a_i,b_i]_{≠}` for the sum of products of the normalized edge weights at the same `z∈V_i` **restricted to `q≠q′`**, using the respective incident edges in each measure. Put `T_i^*=log Y_i`. Assume one further signed estimate, an upper bound only:

    ∑_{1≤i<m} (T_i^*)^1.05 Y_i ([u_i,u_i]_{≠}+[v_i,v_i]_{≠}−2[u_i,v_i]_{≠}) ≤ C_F.  (F′)

**Conditional theorem.** Fix `C_W,C_F≥1` in advance. For every hard prime `p>p₀(C_W,C_F)` satisfying (W′) at every scale with the uniform quantifiers of §5 and (F′) over that entire range, there are `m−1=(.05L−1000 log L)/log 4+O(1)` strict whole-debt decreases among unrestricted minima with terminal debt in `[L^{1000},8L^{1000}]`. The cut conclusion of §7 holds with loss `O((log L)^−.025)` plus the stated edge cuts. Throughout §§7–8 constants in conclusions may depend on the fixed input bounds, and thresholds and constants may also depend on a fixed replacement exponent α in §8.5. The endpoint scale is comparable to [z132 CUT](../z132/CUT.md) §1's small scale; the conclusion gives no particular congruence, bank, or subset product there.

### 8.2. Supply

Uniformly over the scales under (W′), write `R(x)=x(1−log x)` and

    M_i=Y T^{D+o(1)},   D=R(1)+2R(.5)+R(1.2)−1 > 2.674.              (18)

To prove this, the same count as §6 reduces the mass up to `T^{o(1)}` to

    (Y/T) ∑_{g,t,h,P} 2^J/(g t h P),

with the displayed filters. Indeed the loss to `(c,t)>1` is relatively `≪W T^−100` by (W′), and the weight and totient ratios cost powers of W. No mark chosen using the current path occurs.

First sum the P primes *without* the split test and the small primes of g,t,h with reciprocal weights. The two ranges have respective harmonic mass `W+o(W)` by Mertens. Thus a quota `⌊xW⌋` costs a factor `T^{R(x)+o(1)}` by ordered choices and Stirling. Requiring all choices distinct changes the combined sum by relative `o(1)` by the prime floor (even for overlapping ranges). Now take the large primes. For t,h these have constant positive harmonic mass. For g, write `g=g₀ l` with l its large prime. For each divisor prime of P the condition on l takes exactly half the unit classes since `p g₀` is a unit. The combined cost is `2^−J`, canceling the numerator above. This uses only GRH on **auxiliary characters modulo P**, not a prime-count estimate at conductor p on the P-primes: by `P=Z^{o(1)}` and `l>Z^{1/3}`, the GRH discrepancy for each reduced progression is relatively `O(Z^{−1/6+o(1)})` on the harmonic range by partial summation. The same holds for any union of such classes. Repeated large primes are negligible by size, even before accounting for the `2^−J` factor. This proves (18).

### 8.3. Equal giants on the two positive terms

On the receiver side, fix `c,q`. For every edge there `q|c²+4pgt²`, and `gt²<q`. Thus `gt²` is fixed and by squarefreeness of g so are g and t. Next `P≡−1/q mod 4gt`, `P<gt`, so P is unique. The one-P companion estimate of §6 applies using (W′) with `k₁≤Z`: at fixed base h one needs `h/2<h′≤2h`, `h′|b h`, hence `k₁=h′/(h,h′)` and the harmonic cost `≪τ₀(h)`. Now `τ₀(h)≤T^{.5 log 2+o(1)}`. The *unnormalized* weight of all ordered pairs at common c and common q is therefore at most

    M_i T^{.5 log 2+o(1)}.                                             (19)

This applies to the receiver of an edge from scale Y; at an intermediate dyad use the preceding scale for this bound.

On the sender side, fix b,q. Necessarily `4b s≡1 mod q`, so `s<q` is fixed, hence n and P. Moreover for a fixed choice of `g|s` there is at most one edge. Indeed `q|(t′c−tc′)(t′c+tc′)` for two such edges by (14); `t′c+tc′≤Y Z^.75<q`, so `t′c=tc′`. Both fractions are reduced by (14), hence c,t,h agree. The number of other g′ choices is bounded by the subset count `2^{j_g+j_t+j_h+3}`. **This bound alone is too large**; we charge joint splitting at P without making any equidistribution assertion at an arriving b.

For fixed `g,t,h,P` we can upper bound the count of base edges admitting a companion with different g′ by counting **all** its edges once for each subset `g′|s` with `g′≠g`, of the required form with one large prime, satisfying both split tests at P. Indeed each such g′ contributes at most one companion at the given b,q. The count of base edges is `≪(Y/T) T^{o(1)} 2^J/(g t h P)` by (W′). The harmonic sum over the double tests saves a further factor `2^−J T^{o(1)}` per subset compared to the mass calculation in §8.2. To see the indexing precisely, order the small primes within each of g,t,h and divide by their factorials, fixing a subset of positions among these and the three distinguishable large-prime slots.

* If g′ uses a different large prime, the two class requirements at P fall on two independent large-prime variables. Sum as in §8.2 at each variable, dropping distinctness of the large-prime values for an upper bound. This costs `2^{−2J}` instead of `2^−J`.
* If g′ uses the same large prime l, write `g′=g′₀ l`. The positive odd `g₀g′₀` is nonsquare since the small primes are distinct and the subsets differ. At fixed small-prime choices first restrict P by `(g₀g′₀/r)=1` at all primes `r|P`. This costs `2^−J T^{o(1)}` on the P mass: the character is nonprincipal of conductor at most `4Z²`, and on `r>T^{100}` GRH and harmonic summation cost `O(T^{−50} T²)` in the bias, with negligible additional error from the excluded small-prime choices. Thus the split mass is at most `(W+o(W))/2` before powering and factorial division. Then sum the common l with the first split test as in §8.2. **The p-character has canceled** in the comparison between g and g′.

Restoring the subset count and including identical edges, the weight at common b,q of all ordered pairs is at most

    M_i T^{(2−1.2)log 2+o(1)}.                                       (20)

No GRH input at a product depending on the arriving history has been used. In both (19),(20) the edge weights and the comparison of unweighted counts to `M_i` cost at most powers of W.

### 8.4. Telescoping and limits

The first-order screen of §7 applies here with `B=T_i^*` (neighboring logarithms differ by `log 4`): the corrected model squared mismatch `o((T_i^*)^−2.05)` alone need not be summable with the weight in (F′), but the displayed model residuals in §7 are `O((T_i^*)^−9)` or smaller in relative size, hence sufficient for the bias alone. This is not a pair estimate. In the expansion of `∑(u_i−v_i)²` one may discard the negative equal-q term for an upper bound. The two missing positive terms multiplied by `Y_i` are at most

    (T_i^*)^{−D+.8 log 2+o(1)} ≤ (T_i^*)^−2.11

by (18)–(20), since the neighboring scales differ by 4 and `D−.8 log 2>2.119`. Thus after weighting by `(T_i^*)^1.05` and summing they are `o(1)`: the `T_i^*` are spaced by `log 4`, ending above `1000 log L`. From (F′) and Cauchy,

    ∑_{1≤i<m} ∑_z |u_i(z)−v_i(z)|
       ≪ (∑_{1≤i<m} (T_i^*)^−1.05)^{1/2} ≪ (log L)^−.025.

The path and cut proof of §7 now applies verbatim. This proves the theorem. ∎

For scale, even the discarded equal-q mixed pairs are rare. If z receives via `g,t` and sends via `s′` with the same q, then `q|1+64pgt²(s′)²` by (14). At fixed multiplier and P data on both edges there are `O(L/T)` such q, each determining the entering b, hence at most one z by `4zs′−1=P′q` and at most two final roots (q exceeds the interval length). The choices of multiplier and P data cost `Y^{o(1)}` in total, so this gives `≤Y^{.001+o(1)}` mixed pairs before normalization using `Y≥L^{1000}`. This does not treat the distinct-giant term.

### 8.5. Only one signed linear test of root positions before (F′)

In fact (W′) can be replaced by one *pooled* lower estimate per scale, with no test of a c-prime apart from the necessary gcd condition in (14). Use the actual P,g,t,h,q of §8.1 before seeing c, so q lies in the `k₁=1` class and `b=(Pq+1)/(4s)`. Define

    C = #{g′|s of the specified form with every prime of P split for −p g′}
        + #{h′∈ℕ : h/2<h′≤2h, h′|b h},
    R_q = #{Y/4<c≤Y/2 : (c,t)=1, Pq|c²+4pgt²},
    μ_q = Y 2^J (1+(−pg/q)) φ(t)/(4P q t).

The symbol at q is Legendre; `R_q,μ_q` depend on the whole tag e. Here `μ_q` is the continuous count (length times exact density by CRT), not an asymptotic at a given q. All sums here are over these tags including q at fixed Y. In place of (W′) require at **each** `0≤i<m` (retaining (F′) with fixed `C_F`) the open inequality

    ∑ a_e (1−C/T^.60) (R_q−μ_q) ≥ −(1−T^−.01) ∑ a_e μ_q.             (E)

This test permits the loss of almost all of the continuous comparison, but penalizes realizations with numerous candidate companions **before** checking any of those companions' roots.

Indeed, without any root-location estimate,

    M₀′=∑ a_e μ_q=Y T^{D+o(1)},      ∑ a_e C μ_q≤M₀′ T^{.8 log 2+o(1)}.

For fixed `g,t,h,P` the sum of `μ_q` on the `k₁=1` progression is `≍Y λ(P)/(T φ(4s))` by Dirichlet GRH and Mertens: `φ(t)/t∼1`, `log Q∼T`, and the `−pg` twist is ramified at p after projection (on this class it equals a fixed sign times `(q/p)` by reciprocity since `g|s`). The dyadic log-weighted error `O(√Q log²(p Q Z^{10}))` is negligible compared with `Q/φ(4s)` by `Q≥Y≥L^{1000}`, `s=Y^{o(1)}`. The upper bound with additional `k₁|b` uses just Brun–Titchmarsh when compatible, as `4s k₁=Y^{o(1)}`. These comparisons give exactly the harmonic sums of §§8.2–3: the h′ term costs `≤T^{.5 log 2+o(1)}` relatively by the companion calculation (also `2h≤Z` eventually), the g′ term `≤T^{.8 log 2+o(1)}` by both split tests including the identical choice. This proves the displays; it also shows by the same upper arguments with `R_q` in place of `μ_q` that (W′) would imply (E), using `M_i/M₀′≥T^{-o(1)}` from (18).

Consequently (E) yields, using `M_i=∑ a_e R_q` and `T^{.8 log 2−.60+o(1)}=o(T^−.01)`,

    M_i − T^−.60 ∑ a_e C R_q ≥ ½ T^−.01 M₀′.

In particular `M_i≥Y T^{D−.01−o(1)}` and the total weight of same-q pairs on either side is at most `3 M_i T^.60`: for each base edge the number of possible companions is bounded by the appropriate term of C, by the uniqueness proofs in §8.3, and their weights are at most 3. Thus the missing positive terms times `Y_i` in §8.4 are `≤(T_i^*)^{−D+.61+o(1)}≤(T_i^*)^−2.06`, still summable with the factor `(T_i^*)^1.05`. This proves the same conclusion under (E),(F′). Neither estimate requires a joint positional bound for two roots at one giant.

**Onset in the auxiliary variable.** In §8 any fixed `α>4` may replace 1000, requiring the corresponding open tests through the changed m. The q-sum comparison just used still has relative error `≪L² Y^{−1/2+o(1)}=o(1)` uniformly. The optional discarded mixed-pair count becomes `Y^{1/α+o(1)}`, and the minimum local logarithm remains `≫log L`; nothing else in the estimates depends on 1000. This is not a uniform assertion as α approaches 4.

### 8.6. Scale check and a real limit of this family

For the q-sum comparison in §8.5 one can use the single-log smoothed GRH estimate instead. Thus the same conditional result, now stopping at the largest m with `Y_m≥Y_*`, holds for

    Y_* = L² exp(10 w exp(−2(log w)^.98)) = L^{2+o(1)},

with (W′) or (E) at every stage and (F′) on the full range **assumed all the way down to this stopping index**, with the same fixed-constant convention, number of drops `(.05L−log Y_*)/log 4+O(1)` and terminal scale `[Y_*,8Y_*]`. Indeed, for the lower bound on `M₀′` use a nonnegative fixed smooth function supported in `(1,2)` with positive integral and bounded by 1, applied to `q/Q` with prime weight `log q`. As in [z128 WILD2](../z128/WILD2.md) at the single-log prime estimate, the progression character expansion times the sign projector has bounded absolute coefficient sum, the p-twists are nonprincipal, and the explicit formula costs `O(√Q log(2pQZ^{10}))` by rapid Mellin decay and the unit-interval zero count. Imprimitive omissions and the prime powers `O(√Q log² Q)` fit `O(√Q (L+T²))`. The relative error against the principal term at `k₁=1` is therefore

    ≪ (L+T²) √(sP/Y) ≤ (L+T²) exp(2A−T/2) = o(1).

For the L term, `T/2−2T exp(−3(log T)^.98)` is increasing for large T and exceeds w by an amount tending to infinity already at `T=log Y_*`. This margin is purely asymptotic: even `w exp(−2(log w)^.98)>1` on the large branch needs `log w>2^{50}`. Divide the smoothed lower bound by `O(T)` to count primes; upper bounds still use Brun–Titchmarsh. All other estimates in §§8.1–5 remain uniform (in the optional mixed-pair count replace `.001` by `.5`).

The height limit is the existing [z57 BFII](../../Z57_BFII.md) witness barrier (Lemma 2.1, Prop 2.2, Cor 2.4), not a new one. Here n is the corresponding Type II label for an **unpaid** lift, not itself a certificate of a solution of BFII (2.15). The same reciprocity proof applies: `g|bs`, `n=4bs−1` imply `(g/n)=1` by Lemma 2.1, while `−pg` is a unit square modulo n by (14) and `(n,4pgt)=1`. Therefore `(n/p)=−1`. Reaching a terminal dyad Y by this rule forces the least nonresidue to be `≤Y^{1+o(1)}` since the entering label is at most `O(Y Z³)` with Z computed on the preceding dyad. Thus already a continuation to any fixed exponent below 2 for every hard p would require a correspondingly smaller least-nonresidue bound. And **no** continuation in this family down to exponent `α<1`, `α>0`, can work at every large hard p. Take `M=840·lcm(1,…,H)` and by Linnik choose a prime `p≡1 mod M` with `log p≪log M≪H` (PNT). These p grow, and every positive integer up to H is a quadratic residue by reciprocity and the 2 supplement. At terminal scale `Y≍L^α`, the last `n≤Y^{1+o(1)}<H` cannot occur. This does not address jumps using much larger multipliers at a small debt.

The tests (W′), (E) and (F′) fix p throughout. All three are **open**. Already (W′) with `k₁=d=1` asks for a distribution of lifted roots far beyond the translated-grid range, and (F′) requires control of a signed difference, not just separate upper bounds of the expected order for pair counts. These inputs are proposed to isolate the missing terms for a sustained transfer, not as standard conjectures. Neither the tied exit at a small debt nor a lower bound for paid levels follows.
