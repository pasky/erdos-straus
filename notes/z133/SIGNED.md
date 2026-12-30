# SIGNED — the all-split lower tail and a two-point comparison

## §0

Result: Four strict whole-debt decreases would follow from two open all-split lower-tail estimates (A0), equivalent in order to (A); the two-point loss `O(w/T)` matches a model obstruction, and on the separate MESH population one gets `≫T/w³` distinct children per retained parent.

Label: CONDITIONAL for four drops on (A0) in both rows and the inputs below; neither HUB (5) nor TAIL (10) assumed. All earlier waves at `64dabdfcc`; [COLLISION](COLLISION.md) at **`4fee831dd`** throughout, including its corrected §6.1 (links on integration). Dirichlet GRH as in [z84 LIT_SCOUT](../z84/LIT_SCOUT.md) §2 (external Lean verification reported), and Hughes arXiv:2612.15815v1 **proof internals as adapted**, both unrefereed.

* §§1–2 elementary transfer and equivalence relative to §3. §3 PROVED relative to [z132 HUB](../z132/HUB.md) §6's unsigned estimates, [z131 MANY](../z131/MANY.md) §§3–5, COLLISION §4.1, and the adaptations sketched here: order `2⌈4(log w)^4⌉`, rough cofactor, `α=.355`. Inputs include Dirichlet GRH, Mertens, PNT, Stirling, CRT, elementary moments, lower linear sieve, bounded differences and the cited spacing argument. §4 also uses HUB §§1–4, COLLISION §§1–2 and [z129 CHARGE](../z129/CHARGE.md) §3 and their inputs including Brun–Titchmarsh and [z131 REACH](../z131/REACH.md) §2. The fourth drop additionally assumes [z132 TAIL](../z132/TAIL.md) §3's conditional adaptation including [z131 INTERSECT](../z131/INTERSECT.md) (1),(9) and [SIDESTEP](../z131/SIDESTEP.md) (4); the first three in this deduction do not require those determinant inputs. The compatibility variant uses COLLISION §§6.1,7.
* §5 CONDITIONAL `O(w²/T)` for the normalized positive part in (A) on unmasked SIDESTEP §5 (4), its §7 Perron separation ([CORREL](../z131/CORREL.md) §3) and their inputs, plus §3 (2),(3) here or COLLISION §6.1 (13) in the compatibility variant. §7 improves this to **`O(w/T)`**, even bounding the normalized mark-free mean, CONDITIONAL instead on the **unmasked** case of INTERSECT (1) at its stated band parameters, §3 inputs, MANY §2 separation (coefficient placement, classes and share formula), and CORREL §3 truncated Perron. The §7.2 adaptation using bounded `2^{−h_s}`-weighted coefficients instead of MANY's `L⁵` truncation and cofactor moment (4) is a sketch. Neither INTERSECT (9) nor SIDESTEP (4) is needed in §7.
* §§6,8 PROVED relative to §§2–3, the unsigned §7.1 for §8, and elementary finite-field linear algebra: artificial conditional sign laws cost `≫1/T` (§6) and **`≫w/T`** (§8) even with exact pairwise independence. These are not lower bounds at the actual integer.
* §9 CONDITIONAL on full INTERSECT (1) including MANY's (H), §7 inputs, COLLISION §§4.1–4.2 (sieve (8) and transfer), MANY §6, [MESH](../z131/MESH.md) §§1–5 (especially §5's conversion of surviving weight), and TAIL §7 including the classical derivative test and Erdős–Turán. The third-move extension additionally assumes COLLISION §5 and its TAIL inputs. This improves the count **per b** at `≥X L^{−(2 log 2−1)−o(1)}` distinct b, not any distinct global c exponent.

Scope: At fixed sufficiently large p, unrestricted minima per chosen level, not over levels. No payment, iteration to one, or ES claim. Ineffective and numerically vacuous (`w^.98=o(w/(log w)^4)` is used). No comparison of difficulty or novelty claimed. Full independent review of the adaptations sketched in §§3,7.2 and COLLISION §§4.2,6.1 (used in §9 and the §4 compatibility variant), and of TAIL §3's adaptation, remains owed.

Review: Independent hostile cross-lab Opus reviews, all ACCEPT-WITH-FIXES (links on integration).

* [A](../../data/z133/xreview/REVIEW_SIGNED_OPUS.md) `0acacb0a1` at `7125fd5de`: §§1–2 arithmetic and transfer, §3 exponent bookkeeping, §4 composition and COLLISION compatibility exponents at `959d362a8`/`c94688a63`; 8,000 sign and 2,524 toy transfer checks. A identified the mark-free equivalence now explicit in §2. No rederivation of structural unsigned, spacing, pool or lock inputs.
* [B](../../data/z133/xreview/REVIEW_SIGNED_OPUSB.md) `2d16fc3ba` at `344fddd8c`: §§5–6 line by line, including determinant parameter fit and model law, not SIDESTEP (4) or §§1–4; finite-field replays over orders 8,16 and 2,000 weight identities. Predates §§7–9.
* [C](../../data/z133/xreview/REVIEW_SIGNED_OPUSC.md) `4046d3e79` at `7689cef79`: §§7–9 line by line including band sieve, signed separation and bootstrap, profile transfer, same-parent collision deletion and §6 multi-d consistency; spot checks only in §§1–5. Replayed Bonferroni, binomial second moments and order-16 field tests. Took the cited determinant, MESH, MANY, HUB and TAIL inputs at their interfaces.
* No independent re-audit of these fixes or the repinned COLLISION adaptations, reproof of Hughes or GRH inputs, asymptotic-scale test or priority check.

Triage: NULL (conditional reduction and counts); §§6,8 BARRIER-SCOPED (model only, merge with any existing low-order sign-law line).

STATUS delta: none.

|Screen|Where|
|---|---|
|F1 odd squares|No split `3 mod 4` launch prime for `−p`. At a unit square on unit labels, the prime score vanishes and all-splitting is impossible by reciprocity; with the same unsigned supply the test fails. The INTERSECT twist loses the required ramification; with `Z=0` and the same lower bound `C≫M/w` on typical rows, (11) would fail too.|
|F2 numerator eight|`4bs−1` and square coefficient 4 used literally, no further even factor, onset unspecified, no implication at 131,241.|
|F3 composites|Prime p used for character projections and exact gcds. No prediction at 4545.|
|F4 restricted|Not an integral exit or a prediction for ★, López or II₁ at 409,2521,3361.|

All sampling, also at near squares, fixes p. The change to HUB is a **tilted one-sided test**, not the use of its unweighted `.13` in place of its missing second move. The power counts concern unpaid lifts; no lower bound for a divisor in the final tied class is inferred.

## 1. Two applications of one test

Let p be prime in `{1,121,169,289,361,529} mod 840`, `L=log p`, `w=log L`, `X=p^.05`. For `0<k<p`, `k≡3 mod 4`, put `x=(p+k)/4`. Minimize the debt over positive integers

    T′=1 or p,    G|x,    k|T′+4Gu²,    d′=(u,x/G),    credit Gd′,    debt u/d′.

**Arithmetic first.** Suppose a current minimum debt a admits `n_s=4as−1 | v²+4pg` with `g|as` odd squarefree and `1<v<a`, both debts of order X and `s≤L`. Then take

    G=g,   T′=p,   u=(as/g)v,   k=(p+4gu²)/n_s.

Integrality follows from `4as≡1 mod n_s`; `x=as·J`, `n_s J=p+(as/g)v²`, `(v,J)=1` by primality of p. Thus the credit is `as` and the debt v. The direct level is `3 mod 4`, `p^{.95−o(1)}≤k<p`, with `x/k≤p^{.05+o(1)}`, `gu²≤p^{.2+o(1)}`. Both left sides of CHARGE §3 (2) are `≤p^{.7+o(1)}`, so v is the unrestricted minimum. Previous credit and denominators may be released. The calculation also works for the final `v=X L^{−.00005+o(1)}`.

Take `m_i=⌊w/(log w)^{2i}⌋` for `i=1,2`; choose disjoint banks `D_i`, each the product of `m_i` distinct primes in `(w²,2w²]`, fixed before sampling. Set `D₃=1`. At stage i write `m=m_i`, `D=D_i`, `E=D_{i+1}`, `S=2^{w−m/3}`, `Z₀=X^{1/w²}`. Thus `D=L^{o(1)}`, `E≤2^{m/7}`. Average uniformly over **all** integers a in the indicated input interval with `D|a`, not over arrivals:

|i|a|v|multipliers s in `(S/2,S]`|`r(s)`|A|
|---|---|---|---|---|---|
|1|`b∈(X,2X)`|`c∈(X/4,X/2)`|those with a prime divisor in `(L^.355,2L^.355]`|least such prime|.132|
|2|`c∈(X/4,X/2)`|`z∈(X/16,X/8)`|all|1|.49|

For each s use corrections `g=r(s)d` for `d|D`. In both rows `g|as`, `g≤L`, squarefree. Use the same medium set as COLLISION §4 throughout: from the primes in `[L^{10⁹},exp(L/exp(w^.98))]` delete all factors of `1+64pf j²`, `1≤f,j≤L`, and the `K=⌈w^.3⌉` bands `(exp(w_t),exp(2w_t)]` of MANY §1 (`w₁=exp(w^.7)`, `w_{t+1}=16w_t`). Divide by `(log log l)/w` into `⌈w^.1⌉` consecutive equal blocks of width h on `[0,1−w^−.02]`. We require **exactly** `⌊hw⌋` hits per block, plus one per band, all to exponent one and split for `−pg`, and no other primes through `Z₀`. Here a hit is a prime factor of `n_s`. Split means Legendre symbol `+1`.

Write `I_s` for avoidance through S, `M_{sg}` for this small test above S through `Z₀`, `Y_s=I_s 1[∃d|D : M_{sg}]`. If `Y_s=1`, fix the least such d, put `g_s=r(s)d` and let `Q_s` be the cofactor after removing the observed primes. Thus `Q_s=X^{1−o(1)}` on the log scale (that is, `log Q_s∼log X`). Set

    B_s = Y_s 1[every prime of Q_s splits for −p g_s],
    P_s = Y_s (log Q_s) 1[Q_s prime] (1−(n_s/p))/c_Z,
    c_Z = ∏_{l≤Z₀ prime} (1−1/l)⁻¹,    N=∑_s Y_s,    B=∑_s B_s.

Take both scores zero for `Y_s=0`. On `P_s>0` we have `B_s=1`: each odd prime l of `g_s` divides as, so `(l/n_s)=1` by quadratic reciprocity using `n_s≡−1 mod 4l`. Hence `(−p g_s/n_s)=−(n_s/p)=1`; the sole remaining prime splits since the observed primes do. No claim follows from the bit alone at composite `Q_s`.

Let `a_s^*` be the sum over `d|D` of the probabilities of `M_{sg}` for independent uniform digits mod `l²` above S through `Z₀` (no `I_s` factor). Write

    T = S min_s a_s^*,    τ = w⁷/T,    U_s = exp(−τ ∑_{u≠s} B_u).

Here `log T=((2/3)log 2+o(1))m`; see §3. The **open input per row** is the mark-free all-split lower tail (A0). We also record an equivalent signed form (A), with arbitrary fixed implied constants:

    𝔼_a ∑_s Y_s U_s ≪ T L^{−A},                                     (A0)
    𝔼_a ∑_s (Y_s−P_s) U_s ≪ T L^{−A}       (upper bound only).       (A)

`U_s` is the conditional probability of seeing no all-split success in an independent random sample of the other shifts at inclusion rate `1−e^{−τ}`. Since `e^{−τB}≤U_s≤e^τ e^{−τB}`, (A0) asks for `𝔼_a N e^{−τ B}≪T L^{−A}`. Its exponential weight observes the rough factors on all the other shifts, outside the medium-register hypotheses of INTERSECT. Writing a prime score in (A) does **not** make this a lower-order or single-shift hypothesis. No comparison in difficulty with HUB (5) or COLLISION (11) follows.

## 2. The prime mark can be removed: (A) ⇔ (A0)

By Mertens `0≤P_s≤2w² B_s` eventually. On `N≥T/w³` one has

    ∑_s (Y_s−P_s) U_s ≥ e^{−τB}(N−2w² e^τ B).

More precisely, for `N≥T/w³` and `B≤T/(8w⁵)`,

    ∑_s P_s U_s ≤ 2w² e^τ B e^{−τB} ≤ (1/4+o(1)) N e^{−τB}
                ≤ (1/4+o(1)) ∑_s Y_s U_s.

For `B>T/(8w⁵)` the P contribution on **any** input is at most `O(T exp(−w²/9))` by monotonicity of `B exp(−τ B)` there. On the exceptional `N<T/w³` inputs it is at most `O(w²/τ)=O(T/w⁵)` by the global maximum of the same function. Their probability is `o(L^{−A})` by §3 (or the compatibility bounds in §4). Thus, writing `J₀,J` for the left sides of (A0),(A),

    (3/4−o(1)) J₀ − o(T L^{−A}) ≤ J ≤ J₀.

In particular (A) yields (A0) with factor `4/3+o(1)` and negligible additive error; the reverse implication uses only `P_s≥0`. This is an equivalence **in order**, not an assertion about the same leading constant. The prime score cannot cancel most of the unsigned mass on the rows that matter. For `B≤T/w⁷`, `N≥T/w³`, the signed sum is `≥T/(2e w³)`. Either input therefore gives

    Pr(B≤T/w⁷) ≪ L^{−A+o(1)}.                                      (1)

There is no high diagonal moment of `2^{ω(Q_s)}` here. It is important that `P_s>0` implies the same s is counted by B: replacing B by an unrelated model count does not give the bound for large B. The argument only bounds the lower tail. Even an unweighted abundance of prime activations need not say anything on the small set emphasized by `U_s`.

## 3. Unsigned supply and spacing costs

We record the details at the **smaller** second bank. In both rows

    Pr(N<T/w³) ≪ L^−.55.                                           (2)

Also except on mass `O(L^−.55)`, fewer than `T/(2w⁷)` active s have defective switch grids for their selected g. A nondefective grid means that varying the signs at just the medium primes in the roots of `v²≡−4pg mod n_s`, with all other signs fixed, gives a point in the required interval with `E|v` whenever all other roots exist. This statement concerns the switch grids, **not** independence of their translations at unobserved primes.

Condition on the full residue at primes through S, including D. The period is `exp(O(S))=X^{o(1)}`. By COLLISION §4.1 in the first row and MANY §4 in the second, except on probability `O(L^−100)` at least `≫ S/w²` of the s survive `I_s`: the sieve through `S^.02` uses `D<S^.02` and the bounded-differences and period argument applies also to the second interval of length `X/4`.

Uniformly in s,

    log a_s^* = (−w+m)log 2 − (1−log 2)w^.98 + O(w^.3+w^.1 log w).

This is MANY §3 (5) with no Q-pair mark, as in HUB §6. Each twist is ramified at p; two distinct d at the same s give a nonsquare product after removing `r(s)²`, so their joint split cost is `L^{−2 log 2+o(1)}`. The s-dependence of g is fixed before sampling. In particular `w^.98=o(m)` even in row 2. Moreover `max_s a_s^*/min_s a_s^*=1+o(1)`: all s have identical prime ranges and quota counts; the changes in the single-split masses come only from the prime-character error and negligible exceptional primes. On medium blocks these errors are `O(L^{3−10⁹/2})` per block by the GRH log-weighted prime bound and partial summation; the bands give `O(L³ exp(−w₁/2))`. The repeated-draw correction for each block is `O(w²/L^{10⁹})`, since its mass is bounded below. These estimates apply also at primes dividing the correction, which are below S and omitted from the test.

Take `k=2⌈4(log w)^4⌉`. For any j distinct surviving shifts, `1≤j≤k`, the joint success probability conditional on the fixed period residue is

    (∏_s a_s^*) (1+O(L^−.6)) + O(L^{−20k}),                          (3)

where the product uses those j shifts. This is HUB §6 (6): the lists transfer by subset inversion truncated below `⌈w^{3/2}⌉`, since `O(kw)` expected hit primes give a tail bounded by `(1+3^{⌈w^{3/2}⌉})(2kw)^{⌈w^{3/2}⌉}/⌈w^{3/2}⌉!≪L^{−20k}`. Even with second digits the total terms, coefficients and period cost are `X^{o(1)}`, since `Z₀^{O(w^{3/2})}=X^{o(1)}`. On disjoint lists the joint no-hit ratio differs from one by `O(k²/S+k²w/L^{10⁹})`; intersections in independent copies cost relatively `O(k²w²/L^{10⁹})` by ordered split draws. Overcounts for a second d at one s cost relatively `≤k 2^m L^{−log 2+o(1)}`. These comparisons give (3).

For fixed period residue let `M=∑_{s:I_s=1} a_s^*`. On the good residues `M≫T/w²`, always `M≤2T`. Expand `𝔼(N−M)^k`, using (3) and comparing with independent indicators of the possibly unequal means `a_s^*`. The absolute comparison error is `O(L^−.6 (5T)^k+L^{−10k})`: the all-positive expansion in the independent model costs at most `(2M+k)^k` by exposing one further index (repetitions cost at most k), and each absolute remainder in (3) is multiplied in total by at most `(S+M)^k`. The independent centered moment is `≤exp(O(k log k))(2T)^{k/2}` by grouping repetitions; singletons vanish, and every higher absolute centered moment costs at most twice its single mean. Since `(k/2)log T≥(1.8+o(1))w` and `k log w=o(w)`, Markov at `M/2` gives (2).

For spacing, the switch grid failure per fixed successful d in the independent-digit model is `≤exp(−c m log w)` for some absolute c by MANY §5. Indeed `w−N_blk j₀=o(m)` with `N_blk=⌈w^.1⌉` the number of blocks and `j₀=⌊hw⌋`. The small-overlap ratio `100w^.9/m=o(w^−.04)` and `log(w/m)=O(log log w)` still hold. Multiplying the grid by `E⁻¹` at the medium primes permutes the punctured digits; all primes of E are below S, hence `E` is a unit modulo a successful label. Use normalized arc length `2^{−w+m/6}`; `E n_s 2^{−w+m/6}≤8X 2^{−m/42}<X/16` eventually. Conditional on the exact disjoint lists for j shifts, their second digits at the hits are independent and uniform off zero. All other shift classes at these hit primes were already excluded by the first digits. Thus for the number of defects, its jth factorial moment, even allowing any successful d at a defective index, is at most

    (2T)^j exp(−c j m log w) + O(L^{−10k}),    j≤k,

using the upper disjoint-list comparison before summing d and the same Boolean transfer. At `j=k` Markov at `T/(2w⁷)≫k²` gives the claimed cost since `k m log w≫w log w`. This establishes the spacing assertion for the actual integer intervals.

## 4. Composition

Subject to (A) in both rows and the inputs in §0, the following are Type II minimizers at five selected direct levels, for `≥X L^−.486` distinct c:

    (1,H) → (H,b) → (bs,c) → (cj,z) → (zi,y),
    H>4b,    X<b<2X,   X/4<c<X/2,   X/16<z<X/8,
    X L^−.00005<y<2X L^−.00005.                                    (4)

Here j and i denote the second-row and final multipliers. For (4), `y<z` requires `L^.00005>16` even for some pair in the indicated intervals; `L^.00005≥32` suffices for the entire intervals to be ordered. This is purely asymptotic. There is no assertion of distinct z or y across c, and neither the first nor the last step is a descent from a minimum over levels.

First use HUB §1 at `B=D₁, Z=1, v=0`, yielding the initial arrow at `≥(X/D₁)L^−.13` distinct b. Under the first (A), (1)–(2) and the spacing assertion yield a nondefective all-split candidate except on relative mass `L^{−.132+o(1)}` on the same progression, independently of selection of H. This is negligible. CRT and Hensel at every factor give an actual c with `D₂|c`, using §1. Select one per remaining b and thin to `X L^{−.13+o(1)}` units. COLLISION §§1–2 apply at `α=.355` with d in the divisor list of `D₁` and **rough** remaining factor. The surviving second moment at c is at most

    X L^{max(.355−.13, .58046−.355)+o(1)} = X L^{.22546+o(1)}.

Thus the first (A) alone supplies `≥X L^{−.48546−o(1)}` distinct c by Cauchy. No individual choice of c has been forced to be typical conditional on arrival.

Keep one history per distinct c. At most `X L^{−.49+o(1)}` c in the second-row progression lack a nondefective success, by that (A) and §§2–3. Thus there are still `≥X L^{−.48546−o(1)}` distinct c with a choice of z. Finally apply TAIL §3 with `δ=.0001, t=1` at z. For each fixed `g|D₂`, in each profile of `z²+4pg` of cost `I≤3` with at most `100w` medium hits, the number of z lacking the last move is `≤X L^{−I−.4999+o(1)}+O(X L^−6)`, as in COLLISION §5 (9). The interval `(X/16,X/8)` changes only fixed factors: the products of two multipliers and the interval scale still give determinant lengths `p^{.05+o(1)}` in the prescribed dyadic window, the period and list transfers use length `≍X`, and the spacing target fits for large p. The last correction is a squarefree divisor of z, not from either planted bank.

Inverting the second row at fixed g uses TAIL §2 (4) or REACH §2: with `Δ` the maximum prefix of `∑h(t_i log 2−1)` for that profile, there are at most `L^{Δ+o(1)}` preimages per z after negligible deletions, `Δ≤I`, `2Δ≤I+1`. The inverse proof needs only `n_j|z²+4pg`, `j≤L`, with the same squarefree-part and outer-divisor deletions; changing the input and output lengths by constant factors leaves these bounds unchanged (the label is longer than the output interval). Profiles `I>3` thus cost at most `X L^{−1+o(1)}` preimages. For the other profiles the preceding exception estimate costs `≤X L^{−.4999+o(1)}` preimages, even summed over all `L^{o(1)}` g and profiles. This is negligible, proving (4). ∎

**Exact compatibility with [COLLISION](COLLISION.md) `4fee831dd` §§6–7.** Alternatively take its two m's `.002 w/log w`, `.00001 w/(log w)²` rounded down, its `α=.357` and `A=.131,.494`. Use its T (`S max_s a_s^*`, a factor `1+o(1)` change). Formula (A) and the §2 proof are unchanged. Use COLLISION §6.1 with the repaired spacing factorial order `j=min(k_i,⌈(log w)²⌉)` for the unsigned `N≫T/w²` and spacing (`≤T/w⁸` defects) off probability `L^{−min(.6,γ_i)+o(1)}`, `γ₁=.4 log 2, γ₂=(4/3) log 2`. Thus the same two exception exponents as its (12) hold, now with arbitrary all-split rough cofactor instead of a giant prime. Its §7 gives its (14), with final interval `((X/16)L^−.00005,(X/8)L^−.00005)` rather than the interval in (4), and `≥X L^{−.49146−o(1)}` distinct c: use §2 there on the first row and the REACH inversion above on the second row to allow rough cofactors. No claim that its (11) gives (A), or conversely.

## 5. How close is a two-shift estimate?

For both parameter sets, assuming **unmasked** SIDESTEP §5 (4) with the inputs there, one gets

    𝔼_a [∑_s (Y_s−P_s) U_s]₊ ≪ w²,                              (5)

where `x₊=max(0,x)`. Since `T=L^{o(1)}` this is a saving `T^{−1+o(1)}` after normalization by T, **not** the saving `L^{−A}`. Neither the masked (FR) nor INTERSECT (9) is used for (5).

Write `V=∑_s(Y_s−P_s)`. We have `𝔼 V²≪w⁴ T`. The single-index diagonal costs this by `|P_s|≤2w²Y_s` and `𝔼 N≤2T`. Here are details of the pair estimate, as the location of the mask matters:

* For each fixed label s we can replace the existential d by a sum over d **in the unweighted pair calculation only**. In the actual b- or c-interval the event of two successful d's at any one label has probability `≤S 4^m L^{−2 log 2+o(1)}+O(S 4^m L^{−20k})=L^{−log 2+o(1)}` by §3's single-label comparison and double-split estimate. Charge the change in the squared sum by the actual number N of active labels, not the full number of multipliers: the change is at most `O(w⁴ 4^m N²)` on that event and zero elsewhere. By (3), `𝔼 N⁴≪T⁴`, so Cauchy makes the total error negligible. Diagonal terms after replacement obey the old bound up to the same error.
* At distinct `s,u` and fixed corrections, apply the **unmasked** argument of SIDESTEP §7. In its notation set `mk′=u n_s`, `mk′+u−s=s n_u=A′ h′`, with `k′=Q_s` and `m/u` exactly the small part of `n_s` (here m is local). On the u side `A′` is its product of band primes. Test the prescribed m-factor list and splitting on the m coefficient. On a given unit class of `k′ mod 4suD`, require `mk′≡−u mod 4suD` in the m coefficient, forcing the progression for the parent a; the allowed k′ are units since `P⁻(k′)>Z₀`. The two separated comparisons in the long variable are `P₁(k′)−Λ_{Z₀}(k′)` and `χ(k′)P₁(k′)` up to signs and normalizations, with the factor `χ(m/u)` on m in the latter (`χ=(·/p)`). On the other side put `s|h′`, all non-band tests on `h′/s`, absence of further band factors included, and the band splitting and if necessary `χ(A′)` on `A′`. This coefficient is independent of every other label; there are no registers. The factorization on each side is unique, and the no-hit requirements above S are exactly enforced by roughness and the lists. No parity or primality of a complementary *third* label is being used.
* The last medium block gives the upper-subinterval hit `>exp(L/exp(2w^.98))` as in HUB §6. The small lengths therefore satisfy the short dyad inequalities in SIDESTEP §5, the product lengths are `≍Xsu`, and `4suD≤L³`. The same truncated Perron interval separation as SIDESTEP §7 (cost `O(L)`, box error `O((Xsu)^{−2}L^{O(1)})`), unmasked (4) (SIDESTEP's `τ` is the Perron frequency, not our damping parameter, and its `T` is an arc cutoff, not our mean scale) and Cauchy over `h′` give `≪Xsu L^{−499}` per separated sum before external costs. As there `L^{30}` covers all dyads, classes, normalizations, interval-length conversion, Perron and both correction lists. This holds also on the second interval, with the same `Z₀` fixed. Dividing by `≍X/D` parents and summing over at most `S²` pairs thus costs `≪S⁴ D L^{−469+o(1)}=o(1)` in absolute normalized value.

One can sharpen the diagonal without a new prime estimate. Put `e_i=2` in row 1 and `e_i=1` in row 2. In (2) we actually have `N≫T/w^{e_i}` off the stated exception (in row 2 use the `≫S/w` survivor estimate in MANY §4). Also `𝔼 N≪T/w^{e_i}`. Indeed the expected `I_s` is `≪(sD)/φ(sD)·w⁻¹` by the period and Mertens, since each prime through S not dividing `2sD` forbids one digit. Here `D/φ(D)=O(1)`. Sum `s/φ(s)` over the multipliers: for all s through S the bound is `O(S)` by expanding `s/φ(s)=∑_{d|s} μ²(d)/φ(d)` and summing the convergent `∑ μ²(d)/(dφ(d))`. In row 1 write `s=rj` and sum the same bound at `S/r` over the prime dyad for r, costing `O(S/w)` by PNT. Now use (3) at one shift and `max a_s^*≪T/S`, or (13) of COLLISION in the compatibility variant. The preliminary second moment gives `𝔼 ∑P_s≤𝔼 N+O(w²√T)≪T/w^{e_i}` since T exceeds every fixed power of w. As `P_s²≤2w²P_s`, the diagonal is now `≪w² T/w^{e_i}` and hence so is `𝔼 V²`.

For the positive part in (5), `U_s≥e^{−τ B}` and `U_s≤1`, but it is more useful that on `B_s=1` it equals `e^τ` times the common weight. Hence

    ∑ (Y_s−P_s)U_s = e^{−τ B} [ V + (e^τ−1)∑_{B_s=1}(Y_s−P_s) ].

The second term on the right is bounded above by `e^{−τ B}(e^τ−1)B=O(1)`. For `B≤T/(8w⁵)` and `N≫T/w^{e_i}`, one has `V≥N/2`; there bound `V₊≪w^{e_i} V²/T`. For larger B use `V₊≤N`, `e^{−τB}≤exp(−w²/8)`, and `𝔼 N≤2T`. On the exceptional small-N event the cost is at most `T` times its probability, negligible by §3 (or the compatibility version). This proves (5).

## 6. A conditional sign-law control

**Model only.** Fix the actual parent a and keep every small-prime list, coefficient choice, grid, label and even every prime factor of each `Q_s`. Replace just the signs at primes of these rough cofactors by artificial signs. Here and only here the artificial marks are not Legendre symbols. On active labels set the artificial bit `χ(n_s)` equal to minus the product of those signs with multiplicity; thus the product reciprocity relation used in §1 is imposed exactly, also on squares of factors. Use these signs to define B and the prime score. If another d also passes at the same s, assign its rough sign at l by multiplying the selected sign by the actual symbol `(g_s g/l)`, a fixed unit sign; the ratio has product one with multiplicity on the rough part since both corrections have symbol one on the whole label and their ratio is a square at all small hits. This keeps the same product bit, and independent fair rough signs marginally for each such correction. This is a law on one row at a time: it need not give the same sign at a prime used for different parents. It does not purport to be induced by any integer p.

For any even `j≥2` there is such a law, conditional on **every** fixed parent and factorization, agreeing with independent fair signs on the **entire rough parts of any j distinct labels** (or fewer), under which

    Pr(B=0 | a) ≥ (4N)^{−j/2}       when N≥1.                       (6)

Indeed every active `Q_s` has a prime, and different labels cannot share one: it would divide `u−s` by eliminating a, but exceeds S. Mark one such prime per active label. With `j=2h`, take a field F of order `q=2^r` with `N+1≤q<2(N+1)` and assign different nonzero `x_s∈F` to the N labels. Choose a uniform vector `z∈F^h`. At the marked primes use a fixed nonzero binary linear functional on F applied to

    ∑_{i=1}^h z_i x_s^{2i−1},

with 0 read as the inert sign. These output bits are j-wise independent: otherwise some nonempty subset of size `t≤j` has all odd power sums through `2h−1` zero (vary each `z_i`, and use surjectivity of multiplication by a nonzero field element). Squaring repeatedly gives zero power sums through t. But the matrix of the first t positive powers at t distinct nonzero points is invertible by Vandermonde, so its product with the all-ones vector cannot vanish. Supply the other signs independently. At `z=0` all N labels miss, proving (6) by `q≤4N`.

Let `J` denote the expectation on the left of (A), now over a and these signs. Use `1≤N≤4T`, of probability bounded below by §3 and `𝔼 N≤2T`. On `B=0` the summand total equals N exactly, hence these rows contribute `≫4^{−j/2}(4T)^{1−j/2}`. The possible negative contribution on **all** rows is at most `O(T exp(−w²/9)+T Pr(N<T/w³))` by §2. Thus for any fixed `0<ε<2A`, whenever

    2≤j≤(2A−ε) w/log T,    j even,

we have `J/T≥exp(−(j/2)log T−O(j))` eventually. Here A must be below the exception exponent for small N: `.132,.49<.55` in the main rows; `.131<.4 log 2` and `.494<.6` in the compatibility rows. This makes the subtracted costs negligible throughout the displayed j range. In particular the model violates (A); for pairs `J≫1`. The two-point comparison in §5 is compatible with the model to its stated precision: conditionally independent fair signs at the two prime remainders kill every term in the unweighted pair expansion with a twisted prime, and the two untwisted comparisons are unchanged. Sign changes have not modified any unsigned law. This gives a model floor for using only such laws, not a lower bound for J at the actual integer. The transition order `2A w/log T` at the main parameters is asymptotic to `(3A/log 2)(log w)^{2i}`, about `.57(log w)²` and `2.12(log w)⁴` respectively. At the COLLISION §6 parameters the corresponding scales are `log w` and `(log w)²`. Thus the basic pair model matches §5's `O(w²/T)` up to a factor `w²`; the refined model in §8 matches the improved §7 bound `O(w/T)` up to constants. These are comparisons of estimates with model costs, not lower bounds for the arithmetic mean.

## 7. Reciprocal orientation weights: a two-point bound sharp for the pairwise sign model of §8

Use either parameter set in §§1–4. Here we give a different route, using the **unmasked** case of INTERSECT (1), with the twist by `−pg` as there, but **not** the single-prime comparison of SIDESTEP. We prove

    𝔼_a N exp(−τ B) ≪ w,                                            (7)

and hence `𝔼_a [∑_s (Y_s−P_s) U_s]₊ ≪ w` by `U_s≤e^τ exp(−τ B)`. In particular (1) holds with exceptional proportion `O(w^{e_i+1}/T)` in place of `L^{−A+o(1)}`, `e_i=2,1` in the respective rows, by the lower bound on N in §5. This is still only `L^{−o(1)}`. In this section we use just §5's elementary estimate `𝔼 N≪T/w^{e_i}`, not its prime comparison. In either row, the survivor count `≫S/w^{e_i}` in §3 and (3) also imply `𝔼 N≫T/w^{e_i}`.

The reason for changing weights is that if `Q_s` has h distinct primes, a fair-sign model gives probability `2^{−h}` of splitting, rather than a constant. Keeping this factor avoids a high-moment loss on rough cofactors. To see the saving at the diagonal we need not just an upper mean but a concentrated **lower** bound of the right order for the resulting unsigned sum.

### 7.1. A two-sided unsigned calculation

Fix a residue in the period through S as in §3, and write `M=∑_{s:I_s=1} a_s^*`, with `M≤2T`. The following estimates apply also with the maximum convention for T. Let

    h_s=ω_{>Z₀}(n_s),    J_s=binom(ω_𝒬(n_s),2),    𝒬=(X^.18,X^.19] on primes,
    W_{sg}=I_s M_{sg} J_s,     C=∑_{s,g} W_{sg} 2^{−h_s}.

Here `ω` counts distinct primes. The pair count is bounded by an absolute constant; its role is in the determinant length in §7.2. We prove, uniformly conditional on this residue,

    𝔼 C ≪ M/w + O(L^−20),      𝔼 ∑_s Y_s 2^{−h_s} ≪ M/w + O(L^−20),
    Pr(C<c M/w) ≪ w/M    when M≫T/w^{e_i},                           (8)

for some fixed `c>0`. The first line holds with the `O(L^−20)` terms added to the bounds; if `M=0` the sums vanish. The estimates on nontrivial M refer to the full conditional interval, not to an arriving set.

**Band polynomials.** On each label use the primes in `(Z₀,X^δ]`, `δ=.0001`. Subdivide into the nonempty intersections with `(X^{δ/2^{j+1}}, X^{δ/2^j}]`, `j≥0`; there are `O(log w)` bands here, distinct from the earlier K bands. Let `b_j` count hits in band j. There are at most `2/δ` prime factors of `n_s` above `X^δ` since `n_s<X²`. Therefore

    2^{−2/δ} ∏_j 2^{−b_j} ≤ 2^{−h_s} ≤ ∏_j 2^{−b_j}.

Take `r_j=40+2j`, and put

    u_j=∑_{a=0}^{r_j} (−1/2)^a binom(b_j,a),    e_j=2^{−r_j−1} binom(b_j,r_j+1),
    U=∏ u_j,       H=U−∑_j e_j ∏_{i≠j} u_i.

By Bonferroni, `0≤u_j−2^{−b_j}≤e_j` (apply to independent fair choices on the hits). By telescoping, `H≤∏2^{−b_j}≤U`. H need not be positive. **Per monomial** of H or U the product of tested primes is at most

    X^{δ ∑_{j≥0}(41+2j)2^{−j}} = X^.0086.                            (9)

Thus the lower polynomial sees a constant fraction of the full rough log-log mass without consuming the two-label period budget.

In the independent-digit model for one label let `μ_j=∑_{l in band j}1/l≤1` eventually by Mertens. For `t=r_j+1` the second moment obeys

    𝔼 e_j² ≤ 4^{−t} ∑_{a=0}^t μ_j^{t+a}/((t−a)! a!²)
           ≤ (μ_j(1+μ_j)/4)^t / t! .

Indeed two t-subsets with `t−a` common hits have two private sets of size a. The mean of `2^{−b_j}` is `∏(1−1/(2l))≥1−μ_j/2≥1/2`. The sum of `‖e_j‖₂` is below `.01` by the displayed factorial bound (`≤∑_{t≥41}2^{−t/2}` suffices). Thus by independence, the product of upper means differs from the product of true means by at most a fixed factor, and the total relative loss in the lower mean is at most `.02`. Also

    ‖H‖₂ ≤ (∏ ‖u_j‖₂) (1+∑ ‖e_j‖₂/‖u_j‖₂),
    ‖u_j‖₂ ≤ ‖2^{−b_j}‖₂+‖e_j‖₂.

Since the reciprocal mass from `Z₀` through `X^δ` is `2 log w+O(1)`, this proves

    𝔼 H ≍ 𝔼 U ≍ 1/w,        𝔼 H² + 𝔼 U² ≪ w^{−3/2}.                 (10)

For the second bound use `𝔼 4^{−b_j}=∏(1−3/(4l))`. Absolute fourth moments are at most `w^{O(1)}` by `|H|+U≤O(1+log w)(3/2)^{∑b_j}` and the Euler product.

**Transfer and variance.** In any one- or two-label unsigned moment with `M_{sg}` and U or H evaluated on each label, optionally with its `J_s`, we may pass to the joint independent-prime-digit model at absolute error `O(L^−100)` per term. This includes squaring one label. Here are details concerning the longer moduli:

* Expand U,H and any `J_s` exactly. For each polynomial (9) gives at most `O(1+log w) X^.0086` terms: the selected subset determines its squarefree product, and there are at most `O(1+log w)` choices of the distinguished band. Coefficients in each expansion are bounded by one before grouping. Four anchor primes cost `X^.76` terms. All these moduli are disjoint from the period through S and from the medium and original band primes.
* Use the Boolean subset inversion in §3 for the remaining small tests, through `Z₀`, with truncation `⌈w^{3/2}⌉`. Multiply its positive error majorant by `∏ O(1+log w)(3/2)^{∑ b_j}` only **in estimating the model mean**. For the actual transfer bound each polynomial instead by its absolute coefficient expansion (same support (9)), leaving `J_s` positive. The absolute expansions are bounded pointwise by that exponential majorant and have model moments `w^{O(1)}`. Anchor counts have bounded model moments by their bounded total reciprocal mass. Both ranges are independent of the small tests in this model; thus the inversion error is still smaller than `L^−100` by any fixed log power. CRT rounding for both the polynomial calculation and error majorant is `X^{−1+.76+.0172+o(1)}` in total in the conditional progression. This uses the `X^{o(1)}` list and period counts of §3, and handles repeated primes by testing the intersection of their required classes.
* For distinct s,u the digit model above S factors between labels up to absolute error `O(1/S)` in each of these moments. In the small part the total variation bound is `O(∑_{l>S}1/l²)=O(1/S)` since hits at the two labels are disjoint, also when the second digits are recorded on hits. In the new bands the corresponding error `O(1/Z₀)` in variation costs `O(w^{O(1)}/√Z₀)` on the expectations by coupling and Cauchy with the fourth moments, negligible. The anchor terms obey the same comparison or one can use their expanded moments. Within each label these three ranges are independent in the model. In particular the anchor mean tends to `log(.19/.18)²/2>0`.

For the conditional sum `C_H=∑_{s,g} W_{sg} H(n_s)`, the independent mean is `≍M/w` by (10). Its variance on the interval is

    ≪ M/w + S 4^m · O(1) + O(L^−90)

if one only uses the absolute `O(1/S)` two-label error. That estimate alone is useless. In the **small part use instead** the relative no-hit and list comparison in §3 before summing over g: the joint probability of the two indicated small tests, conditional on `I_s=I_u=1`, differs from the product by relatively `O(L^−.6)`, by disjointness and the weighted-draw calculation for fixed corrections. This improves the off-diagonal error to `O(M² L^−.6)+O(L^−90)` by (10) and the negligible new-band and anchor errors. The diagonal is `O(M/w)+O(L^−90)`: the same-g part uses (10) and the bounded anchor second moment, and for different d at one s the double-split probabilities summed over all choices cost `≤L^{−log 2+o(1)}`. This last cost is absorbed for `M≫T/w^{e_i}`. Consequently the lower tail in (8) follows by Chebyshev and `C≥2^{−2/δ} C_H`, taking account of the fixed constant. The upper means in (8) use U with or without the anchors, summing over d even in the existential test. This proves (8).

### 7.2. Bounded signed variables

Let `b_{sg}` indicate that every prime above `Z₀` dividing `n_s` splits for `−pg`, and use

    R=∑_{s,g} W_{sg} (b_{sg}−2^{−h_s}),       Z=C+R=∑_{s,g} W_{sg} b_{sg}.

The off-diagonal of `𝔼 R²` at distinct s,u is `O(L^−30)` **without** conditioning on period residues. This uses MANY §2 (3) with one change: multiply each `R_{sg}−1` there by `2^{−h_s}`, since here `b_{sg}=2^{−h_s} ∏_{l|n_s, l>Z₀}(1+(−pg/l))`. In particular there is still no principal term in the expansion on the distinguished side. We spell out the inputs:

* In the expansion at the first label, for each prime `k′>Z₀` of that label the coefficient on `n_s/k′` is now `2^{−1−ω_{>Z₀}(n_s/k′)} C_g(n_s/k′)` in MANY's notation, bounded by one. This is exact off squares above `Z₀`. Even on squares each coefficient is bounded by one and the number of possible distinguished primes is `≤log n_s/log Z₀≤2w²`, giving the sufficient bound `O(w²)` for the expanded sum. Their exceptional probability `O(D S/Z₀)` per s by counting multiples is negligible, also after allowing bounded anchor counts. On the other label the entire centered factor has absolute value at most one and depends only on the remaining cofactor after removing the bands.
* Use the unmasked case of INTERSECT §1 (1), with `mk′=u n_s`, `mk′+u−s=s n_u=A′ h′` and the `4suD` class separation, here m local. Test the small parts through `Z₀` in the m coefficient on the first side and on `A′,h′` on the second, including exact powers as in COLLISION §4.2. Its band weight on `A′` is the product of the fixed split indicators for the second correction. The first prime `k′` has twist `(−pg/k′)` for the **fixed** correction at s. Split inside and outside 𝒬, adding to the first anchor count the number of other anchor primes if `k′∈𝒬` as in MANY. Thus at least one anchor remains on `m/u`. The variant allowing repeated primes at a square costs the same negligible error.
* The lengths are `≥X^.18/2` and `≥Z₀/2`, with product `≍Xsu`, in the determinant window. Coefficients, sharp interval separation and summation costs obey MANY §2's bounds: in particular `4suD≤L³`, `g≤L`, the two bank choices together cost `4^m=L^{o(1)}` with m here the bank size, and the finite rescaling of the second interval affects neither the dyadic range nor Perron. The `L^{−200}` saving in (1) more than covers these factors and the two s sums, exactly as there. This comparison needs neither an observation on the incoming profile nor a prime-minus-rough term.

For the same-label terms use boundedness rather than the high cofactor moments of MANY. Except on the double-split event of §5, each nonzero label has only one g, so the diagonal is bounded by `O(𝔼 Z+𝔼 C)`. The double-split error is negligible by the same Cauchy argument with `N⁴` as in §5 (all coefficients here bounded and at most `2^m` choices). Now `𝔼 C≪T/w^{e_i+1}` by (8) and `𝔼 M≪T/w^{e_i}` by §5's survivor upper bound. With `𝔼 Z≤𝔼 C+(𝔼 R²)^{1/2}` this gives

    𝔼 R² ≪ T/w^{e_i+1}.                                             (11)

In particular no first moment asymptotic for the actual all-split count has been assumed.

### 7.3. On the same row measure

To prove (7), keep good period residues with `M≫T/w^{e_i}`. The discarded residues cost negligibly by §3's sieve and Cauchy with `𝔼 N²≪T²`. Likewise remove the double-split event. On each good residue `𝔼 (N−M)²≪ M` conditionally by (3), with the comparison and absolute errors absorbed. Hence rows with `N>2M` cost `O(1)` in conditional expected N by `N≤2(N−M)²/M` there.

On the rest charge failures of `C≥cM/w` by (8), at conditional expected cost `O(w)` in N. If `|R|≥cM/(2w)`, bound `N≤2M≪ w² R²/M`, of unconditional expected cost `O(w)` by (11) and `M≫T/w^{e_i}`. Otherwise `Z≥cM/(2w)`, so `B≫M/w` by the bounded anchor count and absence of double splits. This gives `τ B≫w^{6−e_i}`; the resulting `2M exp(−τ B)` is negligible since `log T=o(w)`. This proves (7). ∎

## 8. Matching the two-point model cost

The model in §6 can achieve `J≫w` for `j=2`, keeping all its stated pairwise independence. Draw all artificial signs **except** the one distinguished sign on each active label independently first. Let F be the number of active labels having no inert sign yet. Then

    𝔼 F = 2𝔼 ∑_s Y_s 2^{−h_s} ≪ T/w^{e_i+1}

by (8) and §5's survivor upper bound. Now run the §6 field construction only on these F distinguished signs, conditionally, drawing the others independently. Given all first-round signs, the entire set of distinguished signs still has independent fair law on any pair, so the pairwise law of complete labels is unchanged. With probability bounded below we have both `N≫T/w^{e_i}` and `F≪T/w^{e_i+1}`, by §3 and Markov. On those rows the conditional chance of `B=0` is at least `1/(4 max(1,F))`, giving `J≫w` after subtracting the negligible negative contributions as in §6. All estimates used in this lower construction are unsigned. The signed off-diagonal in §7.2 is exactly zero in this model by pairwise independence. Thus even the normalized scale `w/T` of (7) cannot be improved using only the two-label sign laws of this model.

**Gap.** The equivalence (A) ⇔ (A0) in §2 locates the missing input in the smoothed all-split lower tail. For example `𝔼 N exp(−τB)≤𝔼 [N 1_{B≤T/w⁶}]+O(T/L)` by `τ=w⁷/T` and the first moment of N. Conversely, every `B_s=1` forces `(n_s/p)=−1` by §1's reciprocity, also for composite `Q_s`. By (1), either input would imply

    Pr_a(#{s : Y_s=1, χ_p(4as−1)=−1} ≤ T/w⁷) ≪ L^{−A+o(1)}.

The `o(1)` allows the polynomial loss in w in §2. This would control the quadratic character on the rough cofactors of selected labels of size `p^{.05+o(1)}` (the small part is known), not just an unweighted prime sum. GRH supplies prime-character estimates on ordinary progressions, not this masked lower tail. The rough factors on the other shifts are not inputs to the fixed-pair coefficients in §§5,7. Even the improved `w/T=L^{−o(1)}` scale does not give the needed `L^{−A}` at the actual integer. No fourth arrow without that extra input is claimed.

## 9. Back on actual b arrivals

Use row 1 of §1 at `m=⌊w/(log w)²⌋` but allow any fixed `α∈[.10,.46]` in place of `.355` in the prime divisor restriction, as in COLLISION §4. Keep `E=D₂` or take `E=1`. All prime and length checks above for this row persist: `r(s)D₁<L`, `S/r(s)≫S^.32` and the sieve is precisely COLLISION §4.1. Use T from §1, `M=M(b)` from §7.1. Put `θ₀=2 log 2−1`.

**Result.** At `≥X L^{−θ₀−o(1)}` distinct b with the actual MESH arrow `(1,H)→(H,b)`, `H>4b`, there are

    ≍ M(b)/w ≫ T/w³

choices of **distinct s** with `Y_s=B_s=1`, at least two distinct primes in 𝒬, and a nondefective grid. One can choose distinct `c∈(X/4,X/2)` with `E|c`, one per s at each such b, giving `(H,b)→(bs,c)` as in §1. The count with `≍` is of multipliers passing all the stated tests; it is not an upper bound on the number of possible c. At `α=.113`, conditional also on the inputs of COLLISION §5, one can retain these conclusions with a third strict move available from **each** of the chosen c as in that section. Distinctness across different parents is not asserted. This uses neither (A) nor a growing signed moment. The formula for T in §3 retains the `w^.98` cost but there is no further `exp(−O(m/log w))` loss for truncating cofactor weights, as in MANY §4's lower bound on another support.

**Profile version.** Let Φ specify the incoming MESH counts of `b²+4p` on the common medium set, π its independent-digit probability. On the full progression `D₁|b`, before testing arrivals, the probability of Φ and failure of `M≫T/w²`, unique d on every activation and

    c₁ M/w ≤ Z ≤ c₂ M/w                                             (12)

is `O(π w³/T + L^−20)`, for some absolute `0<c₁<c₂`. Here failure means that at least one condition fails; Z is the weighted count in §7.2. The following details are needed for a relative estimate on rare cells.

* In the CRT argument of §7.1 insert Φ. Its marks are at most two per medium prime, disjoint from the shifted-label hits by the extra deletions. The union of hit primes used in subset inversion still has expected size `O(w)` and each chosen prime leaves boundedly many first-digit classes and at most its order many second digits. The error estimates with the same truncation, band polynomials and anchors are unchanged. In the digit model the cost of replacing Φ by an independent copy is `O(∑_{l≥L^{10⁹}}l^{−2})` in variation: ignore second digits unless the label hits and use the exact distribution of these digits on such a hit. The register is on primes disjoint from the rough polynomials and anchors, whose absolute moments used here are bounded. Hence the conditional mean and second moment comparisons, **including** the centering at the independent mean on each period residue, acquire the factor π and at most `O(L^−80)` absolute error after summation. The same applies to the double-split cost by the small single-label model. Bad period residues may be discarded absolutely at `O(L^−100)`.
* On good residues both `C_H` and the analogous sum with U concentrate within half their respective independent means, with Φ-weighted failure `O(π w/M+L^−70)` by the variance calculation of §7.1 (for U use the same second moment (10)). Thus `C≍M/w` there. For the signed off-diagonal use now the **full** INTERSECT (1) exactly as in MANY §2, on the variable `t=4su b−u`. The marked classes in t avoid `0,s−u` and are outside the bands; the factor `2^{−h_s}` changes only the endpoint coefficients as in §7.2. The estimates are uniform for the parent interval and `4suD₁≤L³`. For the double-split error to the diagonal one may also bound directly by a constant per ordered pair of corrections at one label and use the Φ-weighted double-split bound. As `𝔼 1_Φ C≪π T/w³+O(L^−70)` and `Pr(Φ)≤π+O(L^−80)`, the same bootstrap, using `|𝔼 1_Φ R|≤(Pr(Φ)𝔼 1_Φ R²)^{1/2}`, gives `𝔼 1_Φ R²≪π T/w³+O(L^−30)`. Chebyshev at a sufficiently small multiple of `T/w³` proves the profile version.

**Arrival and thinning.** Apply MESH as in COLLISION §4.2 (with `g₀=1`). Its W is an upper weight on the entire progression. On each retained profile of cost `I≤10`, `W≤exp(w I+O(w^.9))`, `π≤exp(−w I+O(w^.4))`. The number of profiles is `exp(O(w^.1 log w))`, and the `I>10` tail costs `O(L^−2+o(1))` by MESH's second moment. Thus the loss in W-weight from (12)'s exceptions is `exp(−Ω(m))` or less, and the MESH launch gives `≥X L^{−θ₀−o(1)}` distinct b after it, since `w^.98+w^.9=o(m)` and `D₁=L^{o(1)}`. On those b, Z counts each successful anchored multiplier with weight between one and an absolute constant. Discard §3's spacing exception only **now**, after the distinct count; it costs `O(X L^−.55)` b. At most `T/(2w⁷)` multipliers per remaining b are defective, so (12) proves the stated count.

For different s,u at one b the labels satisfy `s n_u−u n_s=u−s≠0`. Any shared c supplies a second relation `c−c=0`. Thus TAIL §7 (11)–(12), with corrections squarefree `≤L`, gives `O(X^{1−10^−9/2})` such pairs of label-root triples. There are at most L ways to recover the parent from one label. Removing all these parents costs negligibly. CRT and the grid condition now give the required distinct c. At `α=.113` the deletion in COLLISION §5 for a c lacking its next move costs `≤X L^{−.3869+o(1)}` b: if **any** of the chosen c at a parent is bad, select one such tuple there and apply that deletion to the resulting one-unit-per-parent family. The inverse cap (4) and its exceptions in COLLISION require no lower mass and permit this selection. Since `.3869>θ₀`, removing all these parents retains the count. ∎
