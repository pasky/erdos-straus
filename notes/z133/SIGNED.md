# SIGNED — one marked prime against an avoidance weight

## §0

Result: Two one-sided estimates (A) below, at b and at c, would give four strict whole-debt decreases at every sufficiently large hard prime. The first would give `≥X L^{−.13−o(1)}` distinct b with a **profiled rough** multiplier-prime exit, hence `≥X L^−.486` distinct receivers c, with a second bank planted. Each test has just one distinguished primality comparison. The other shifts occur only through avoidance of inert factors; their simultaneous splitting is **not** known to be independent.

Label: CONDITIONAL on (A) and the stated inputs. The one-arm transfer (§2) is elementary. The unsigned and spacing estimates (§3) are PROVED relative to [z132 HUB](../z132/HUB.md) §6's unsigned estimates and adaptations below, [z131 MANY](../z131/MANY.md) §§3–5, and [COLLISION](COLLISION.md) §4.1 (`959d362a8`, links on integration): Dirichlet GRH (external Lean verification reported in [z84 LIT_SCOUT](../z84/LIT_SCOUT.md) §2; unrefereed), Mertens, PNT, Stirling, CRT, elementary moments, lower linear sieve, bounded differences and the cited spacing argument. §4 also uses HUB §§1–4, COLLISION §§1–2 and [z129 CHARGE](../z129/CHARGE.md) §3 with their inputs (including Brun–Titchmarsh and [z131 REACH](../z131/REACH.md) §2). The fourth drop additionally assumes [z132 TAIL](../z132/TAIL.md) §3's adaptation, **including** [z131 INTERSECT](../z131/INTERSECT.md) (9) and [SIDESTEP](../z131/SIDESTEP.md) (4), Hughes arXiv:2612.15815v1 proof internals and Dirichlet GRH there, unrefereed. Earlier waves at `64dabdfcc`. No adoption or independent review of these inputs here. The first three drops in this conditional deduction do not use those determinant inputs. Neither HUB (5) nor TAIL (10) is assumed.

Scope: At fixed sufficiently large p, unrestricted minima per chosen level, not over levels. No payment, iteration to one, or ES claim. Ineffective and numerically vacuous (`w^.98=o(w/(log w)^4)` is used). The one-arm estimate is OPEN, not a quoted consequence of a two-point estimate or of GRH. No comparison of difficulty or novelty claimed.

Review: none.

Triage: NULL (conditional analytic reduction).

STATUS delta: none.

|Screen|Where|
|---|---|
|F1 odd squares|No split `3 mod 4` launch prime for `−p`. At a unit square on unit labels, the prime arm vanishes and all-splitting is impossible by reciprocity; with the same unsigned supply the test fails.|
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

Here `log T=((2/3)log 2+o(1))m`; see §3. Use **one** signed estimate per row:

    𝔼_a ∑_s (Y_s−P_s) U_s ≤ T L^{−A}.                              (A)

The unmarked part of each summand tests only small digits and **absence of inert prime factors** at the other activated labels. Equivalently `U_s` is the conditional probability of seeing no all-split success in an independent random sample of the other shifts at inclusion rate `1−e^{−τ}`. There are no simultaneous primality conditions in (A); there is also no arbitrary weight, prescribed history, register at `a²+4pf`, or supremum in τ. But this is a many-shift mask, not a single prime sum on a progression. In particular it observes rough factors of all the other labels, outside the medium-register hypotheses of INTERSECT. One should not infer a separation in difficulty from HUB (5).

## 2. Why a single mark would suffice

By Mertens `0≤P_s≤2w² B_s` eventually. On `N≥T/w³` one has

    ∑_s (Y_s−P_s) U_s ≥ e^{−τB}(N−2w² e^τ B).

For `B≤T/(8w⁵)` this is nonnegative, and if `B≤T/w⁷` it is `≥T/(2e w³)`. For `B>T/(8w⁵)` the negative contribution on **any** input is at most `O(T exp(−w²/9))` by monotonicity of `B exp(−τ B)` there. On any exceptional input it is at most `O(w²/τ)=O(T)` by the global maximum of the same function. The unsigned estimate in §3 therefore turns (A) into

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

For spacing, the switch grid failure per fixed successful d in the independent-digit model is `≤exp(−c m log w)` for some absolute c by MANY §5. Indeed `w−Nj₀=o(m)` with `N=⌈w^.1⌉` here the number of blocks and `j₀=⌊hw⌋`. The small-overlap ratio `100w^.9/m=o(w^−.04)` and `log(w/m)=O(log log w)` still hold. Multiplying the grid by `E⁻¹` at the medium primes permutes the punctured digits; all primes of E are below S, hence `E` is a unit modulo a successful label. Use normalized arc length `2^{−w+m/6}`; `E n_s 2^{−w+m/6}≤8X 2^{−m/42}<X/16` eventually. Conditional on the exact disjoint lists for j shifts, their second digits at the hits are independent and uniform off zero. All other shift classes at these hit primes were already excluded by the first digits. Thus for the number of defects, its jth factorial moment, even allowing any successful d at a defective index, is at most

    (2T)^j exp(−c j m log w) + O(L^{−10k}),    j≤k,

using the upper disjoint-list comparison before summing d and the same Boolean transfer. At `j=k` Markov at `T/(2w⁷)≫k²` gives the claimed cost since `k m log w≫w log w`. This establishes the spacing assertion for the actual integer intervals.

## 4. Composition

Subject to (A) in both rows and the inputs in §0, the following are Type II minimizers at five selected direct levels, for `≥X L^−.486` distinct c:

    (1,H) → (H,b) → (bs,c) → (cj,z) → (zi,y),
    H>4b,    X<b<2X,   X/4<c<X/2,   X/16<z<X/8,
    X L^−.00005<y<2X L^−.00005.                                    (4)

Here j and i denote the second-row and final multipliers. There is no assertion of distinct z or y across c, and neither the first nor the last step is a descent from a minimum over levels.

First use HUB §1 at `B=D₁, Z=1, v=0`, yielding the initial arrow at `≥(X/D₁)L^−.13` distinct b. Under the first (A), (1)–(2) and the spacing assertion yield a nondefective all-split candidate except on relative mass `L^{−.132+o(1)}` on the same progression, independently of selection of H. This is negligible. CRT and Hensel at every factor give an actual c with `D₂|c`, using §1. Select one per remaining b and thin to `X L^{−.13+o(1)}` units. COLLISION §§1–2 apply at `α=.355` with d in the divisor list of `D₁` and **rough** remaining factor. The surviving second moment at c is at most

    X L^{max(.355−.13, .58046−.355)+o(1)} = X L^{.22546+o(1)}.

Thus the first (A) alone supplies `≥X L^{−.48546−o(1)}` distinct c by Cauchy. No individual choice of c has been forced to be typical conditional on arrival.

Keep one history per distinct c. At most `X L^{−.49+o(1)}` c in the second-row progression lack a nondefective success, by that (A) and §§2–3. Thus there are still `≥X L^{−.48546−o(1)}` distinct c with a choice of z. Finally apply TAIL §3 with `δ=.0001, t=1` at z. For each fixed `g|D₂`, in each profile of `z²+4pg` of cost `I≤3` with at most `100w` medium hits, the number of z lacking the last move is `≤X L^{−I−.4999+o(1)}+O(X L^−6)`, as in COLLISION §5 (9). The interval `(X/16,X/8)` changes only fixed factors: the products of two multipliers and the interval scale still give determinant lengths `p^{.05+o(1)}` in the prescribed dyadic window, the period and list transfers use length `≍X`, and the spacing target fits for large p. The last correction is a squarefree divisor of z, not from either planted bank.

Inverting the second row at fixed g uses TAIL §2 (4) or REACH §2: with `Δ` the maximum prefix of `∑h(t_i log 2−1)` for that profile, there are at most `L^{Δ+o(1)}` preimages per z after negligible deletions, `Δ≤I`, `2Δ≤I+1`. The inverse proof needs only `n_j|z²+4pg`, `j≤L`, with the same squarefree-part and outer-divisor deletions; changing the input and output lengths by constant factors leaves these bounds unchanged (the label is longer than the output interval). Profiles `I>3` thus cost at most `X L^{−1+o(1)}` preimages. For the other profiles the preceding exception estimate costs `≤X L^{−.4999+o(1)}` preimages, even summed over all `L^{o(1)}` g and profiles. This is negligible, proving (4). ∎

**Exact compatibility with [COLLISION](COLLISION.md) `c94688a63` §§6–7.** Alternatively take its two m's `.002 w/log w`, `.00001 w/(log w)²` rounded down, its `α=.357` and `A=.131,.494`. Use its T (`S max_s a_s^*`, a factor `1+o(1)` change). Formula (A) and the §2 proof are unchanged. Use COLLISION §6.1 for the unsigned `N≫T/w²` and spacing (`≤T/w⁸` defects) off probability `L^{−min(.6,γ_i)+o(1)}`, `γ₁=.4 log 2, γ₂=(4/3) log 2`. Thus the same two exception exponents as its (12) hold, now with arbitrary all-split rough cofactor instead of a giant prime. Its §7 gives its (14), `≥X L^{−.49146−o(1)}` distinct c: use §2 there on the first row and the REACH inversion above on the second row to allow rough cofactors. No claim that its (11) gives (A), or conversely.

**Gap.** Even on shifted labels with many prescribed factors, a fixed-p comparison for one prime arm after weighting by `U_s` has not been proved here. The unobserved shift information is exactly where the extra input would enter. In particular, conditioning only on the small-prime digits in (3) loses these rough-factor tests; and ordinary two-point second moments with typical row mass `T=L^{o(1)}` do not give the savings in (A).
