# SIGNED — one marked prime against an avoidance weight

## §0

Result: Two one-sided estimates (A) below, at b and at c, would give four strict whole-debt decreases at every sufficiently large hard prime. The first would give `≥X L^{−.13−o(1)}` distinct b with a **profiled rough** multiplier-prime exit, hence `≥X L^−.486` distinct receivers c, with a second bank planted. Each test has just one distinguished primality comparison. The other shifts occur only through avoidance of inert factors; their simultaneous splitting is **not** known to be independent.

Label: CONDITIONAL on (A) and the stated inputs. The one-arm transfer (§2) is elementary. The unsigned and spacing estimates (§3) are PROVED relative to [z132 HUB](../z132/HUB.md) §6's unsigned estimates and adaptations below, [z131 MANY](../z131/MANY.md) §§3–5, and [COLLISION](COLLISION.md) §4.1 (`959d362a8`, links on integration): Dirichlet GRH (external Lean verification reported in [z84 LIT_SCOUT](../z84/LIT_SCOUT.md) §2; unrefereed), Mertens, PNT, Stirling, CRT, elementary moments, lower linear sieve, bounded differences and the cited spacing argument. §4 also uses HUB §§1–4, COLLISION §§1–2 and [z129 CHARGE](../z129/CHARGE.md) §3 with their inputs (including Brun–Titchmarsh and [z131 REACH](../z131/REACH.md) §2). The fourth drop additionally assumes [z132 TAIL](../z132/TAIL.md) §3's adaptation, **including** [z131 INTERSECT](../z131/INTERSECT.md) (9) and [SIDESTEP](../z131/SIDESTEP.md) (4), Hughes arXiv:2612.15815v1 proof internals and Dirichlet GRH there, unrefereed. Earlier waves at `64dabdfcc`. No adoption or independent review of these inputs here. The first three drops in this conditional deduction do not use those determinant inputs. Neither HUB (5) nor TAIL (10) is assumed.

Additional result: §5, CONDITIONAL on the **unmasked** SIDESTEP §5 (4) and its inputs (including the adaptation of Hughes and Dirichlet GRH), the normalized left side of (A) is `≤O(w²/T)`; §6, PROVED rel. §3 and elementary finite-field linear algebra, an artificial conditional sign law still costs `≫1/T` with even exact pairwise independence. It quantifies how many shifts one would need if using only conditional low-order laws of this kind. Not a barrier to exploiting the actual arithmetic of the signs.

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

## 5. How close is a two-shift estimate?

For both parameter sets, assuming **unmasked** SIDESTEP §5 (4) with the inputs there, one gets

    𝔼_a [∑_s (Y_s−P_s) U_s]₊ ≪ w²,                              (5)

where `x₊=max(0,x)`. Since `T=L^{o(1)}` this is a saving `T^{−1+o(1)}` after normalization by T, **not** the saving `L^{−A}`. Neither the masked (FR) nor INTERSECT (9) is used for (5).

Write `V=∑_s(Y_s−P_s)`. We have `𝔼 V²≪w⁴ T`. The single-index diagonal costs this by `|P_s|≤2w²Y_s` and `𝔼 N≤2T`. Here are details of the pair estimate, as the location of the mask matters:

* For each fixed label s we can replace the existential d by a sum over d **in the unweighted pair calculation only**. In the actual b- or c-interval the event of two successful d's at any one label has probability `≤S 4^m L^{−2 log 2+o(1)}+O(S 4^m L^{−20k})=L^{−log 2+o(1)}` by §3's single-label comparison and double-split estimate. To bound errors to a squared sum we need more than the maximum number of indices: the change is at most `O(w⁴ 4^m N²)` on that event and zero elsewhere. By (3), `𝔼 N⁴≪T⁴`, so Cauchy makes the total error negligible. Diagonal terms after replacement obey the old bound up to the same error.
* At distinct `s,u` and fixed corrections, apply the **unmasked** argument of SIDESTEP §7. In its notation set `mk′=u n_s`, `mk′+u−s=s n_u=A′ h′`, with `k′=Q_s` and `m/u` exactly the small part of `n_s` (here m is local). On the u side `A′` is its product of band primes. Test the prescribed m-factor list and splitting on the m coefficient. On a given unit class of `k′ mod 4suD`, require `mk′≡−u mod 4suD` in the m coefficient, forcing the progression for the parent a; the allowed k′ are units since `P⁻(k′)>Z₀`. The two separated comparisons in the long variable are `P₁(k′)−Λ_{Z₀}(k′)` and `χ(k′)P₁(k′)` up to signs and normalizations, with the factor `χ(m/u)` on m in the latter (`χ=(·/p)`). On the other side put `s|h′`, all non-band tests on `h′/s`, absence of further band factors included, and the band splitting and if necessary `χ(A′)` on `A′`. This coefficient is independent of every other label; there are no registers. The factorization on each side is unique, and the no-hit requirements above S are exactly enforced by roughness and the lists. No parity or primality of a complementary *third* label is being used.
* The last medium block gives the upper-subinterval hit `>exp(L/exp(2w^.98))` as in HUB §6. The small lengths therefore satisfy the short dyad inequalities in SIDESTEP §5, the product lengths are `≍Xsu`, and `4suD≤L³`. The same truncated Perron interval separation as SIDESTEP §7 (cost `O(L)`, box error `O((Xsu)^{−2}L^{O(1)})`), unmasked (4) and Cauchy over `h′` give `≪Xsu L^{−499}` per separated sum before external costs. As there `L^{30}` covers all dyads, classes, normalizations, interval-length conversion, Perron and both correction lists. This holds also on the second interval, with the same `Z₀` fixed. Thus even summing over the `S²` pairs costs `o(1)` in absolute normalized value.

One can sharpen the diagonal without a new prime estimate. Put `d₀=2` in row 1 and `d₀=1` in row 2. In (2) we actually have `N≫T/w^{d₀}` off the stated exception (in row 2 use the `≫S/w` survivor estimate in MANY §4). Also `𝔼 N≪T/w^{d₀}`. Indeed the expected `I_s` is `≪(sD)/φ(sD)·w⁻¹` by the period and Mertens, since each prime through S not dividing `2sD` forbids one digit. Here `D/φ(D)=O(1)`. Sum `s/φ(s)` over the multipliers: for all s through S the bound is `O(S)` by expanding `s/φ(s)=∑_{d|s} μ²(d)/φ(d)` and summing the convergent `∑ μ²(d)/(dφ(d))`. In row 1 write `s=rj` and sum the same bound at `S/r` over the prime dyad for r, costing `O(S/w)` by PNT. Now use (3) at one shift and `max a_s^*≪T/S`, or (13) of COLLISION in the compatibility variant. The preliminary second moment gives `𝔼 ∑P_s≤𝔼 N+O(w²√T)≪T/w^{d₀}` since T exceeds every fixed power of w. As `P_s²≤2w²P_s`, the diagonal is now `≪w² T/w^{d₀}` and hence so is `𝔼 V²`.

For the positive part in (5), `U_s≥e^{−τ B}` and `U_s≤1`, but it is more useful that on `B_s=1` it equals `e^τ` times the common weight. Hence

    ∑ (Y_s−P_s)U_s = e^{−τ B} [ V + (e^τ−1)∑_{B_s=1}(Y_s−P_s) ].

The second term on the right is bounded above by `e^{−τ B}(e^τ−1)B=O(1)`. For `B≤T/(8w⁵)` and `N≫T/w^{d₀}`, one has `V≥N/2`; there bound `V₊≪w^{d₀} V²/T`. For larger B use `V₊≤N`, `e^{−τB}≤exp(−w²/8)`, and `𝔼 N≤2T`. On the exceptional small-N event the cost is at most `T` times its probability, negligible by §3 (or the compatibility version). This proves (5).

## 6. A conditional sign-law control

**Model only.** Fix the actual parent a and keep every small-prime list, coefficient choice, grid, label and even every prime factor of each `Q_s`. Replace just the signs at primes of these rough cofactors by artificial signs. Here and only here the artificial marks are not Legendre symbols. On active labels set the artificial bit `χ(n_s)` equal to minus the product of those signs with multiplicity; thus the product reciprocity relation used in §1 is imposed exactly, also on squares of factors. Use these signs to define B and the prime score. This is a law on one row at a time: it need not give the same sign at a prime used for different parents. It does not purport to be induced by any integer p.

For any even `j≥2` there is such a law, conditional on **every** fixed parent and factorization, agreeing with independent fair signs on the **entire rough parts of any j distinct labels** (or fewer), under which

    Pr(B=0 | a) ≥ (4N)^{−j/2}       when N≥1.                       (6)

Indeed every active `Q_s` has a prime, and different labels cannot share one: it would divide `u−s` by eliminating a, but exceeds S. Mark one such prime per active label. With `j=2h`, take a field F of order `q=2^r` with `N+1≤q<2(N+1)` and assign different nonzero `x_s∈F` to the N labels. Choose a uniform vector `z∈F^h`. At the marked primes use a fixed nonzero binary linear functional on F applied to

    ∑_{i=1}^h z_i x_s^{2i−1},

with 0 read as the inert sign. These output bits are j-wise independent: otherwise some nonempty subset of size `t≤j` has all odd power sums through `2h−1` zero (vary each `z_i`, and use surjectivity of multiplication by a nonzero field element). Squaring repeatedly gives zero power sums through t. But the matrix of the first t positive powers at t distinct nonzero points is invertible by Vandermonde, so its product with the all-ones vector cannot vanish. Supply the other signs independently. At `z=0` all N labels miss, proving (6) by `q≤4N`.

Let `J` denote the expectation on the left of (A), now over a and these signs. Use `1≤N≤4T`, of probability bounded below by §3 and `𝔼 N≤2T`. On `B=0` the summand total equals N exactly, hence these rows contribute `≫4^{−j/2}(4T)^{1−j/2}`. The possible negative contribution on **all** rows is at most `O(T exp(−w²/9)+T Pr(N<T/w³))` by §2. Thus for any fixed `0<ε<2A`, whenever

    2≤j≤(2A−ε) w/log T,    j even,

we have `J/T≥exp(−(j/2)log T−O(j))` eventually. In particular this violates (A); for pairs `J≫1`. The two-point comparison in §5 is compatible with the model to its stated precision: conditionally independent fair signs at the two prime remainders kill every term in the unweighted pair expansion with a twisted prime, and the two untwisted comparisons are unchanged. Sign changes have not modified any unsigned law. This gives a model floor for using only such laws, not a lower bound for J at the actual integer. At the COLLISION §6 parameters the necessary scales in this model are `log w` and `(log w)²` respectively. The test (A) avoids explicit prime tuples but **not** the need for information beyond those pairwise data.

**Gap.** A fixed-p comparison for one prime arm after weighting by `U_s` with the full saving in (A) has not been proved here. The other rough factors are not inputs to the m-, band- or cofactor coefficients at a fixed pair in §5. Conditioning only on the small-prime digits in (3) loses those rough-factor tests.
