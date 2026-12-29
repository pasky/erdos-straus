# INTERSECT — an extra sieve on the two-shift determinant

## §0

Result (§§1–5): The signed large-prime estimate (1) allows a Boolean mask on **another polynomial**, e.g. the block counts of prime divisors of `b²+4pg₀`, at primes in `[L^{10⁹},exp(L/exp(w^.98))]` outside the K bands (≤3 marks per prime avoiding `0,−ν`).

Label (§§1–5): PROVED relative to Hughes [arXiv:2612.15815v1](https://arxiv.org/abs/2612.15815v1) §§4–9 **proof internals**, as adapted in [CORREL](CORREL.md) `5b03c1cca`, [WIDE](WIDE.md) `eab23f878` §§2,7 and below, and their inputs including Dirichlet GRH (external Lean check reported in [z84 LIT_SCOUT](../z84/LIT_SCOUT.md) §2; both unrefereed). In conventional terms conditional on those inputs and the correctness of these adaptations. Also elementary finite probabilities, CRT, Mertens, Cauchy, Schur. §2 reruns the estimates at new parameters: WIDE's separate reviews A–C and F–I (its §0) concern the previous regime. Hughes PDF and text at `/home/pasky/projects/math/erdos-straus-claude/.pi/side-agents/campaign-z131/h.{pdf,txt}`; hash in WIDE §0. Not a quotation of Hughes's theorems as stated or an invocation of a formalization.

Result (§§6–10): The centered raw estimate (9) gives (FR) of [SIDESTEP](SIDESTEP.md) `c8f7eced4` §6. At `p^.049≤x=MN′≤p^.051`, `0<|ν|≤L`, `exp(L/exp(3w^.98))≤M≤exp(L/exp(.5w^.98))`, it allows arbitrary bounded dependence on `m,m′,a,b`, the two ordinary records and shared `−ν` hits, subtracting the independent-record mean; β,β′ are 1-bounded and rough as in §6.

Label (§§6–10): PROVED relative to Hughes v1 raw-part internals (p. 30, (4.2)–(4.3), (6.1), Lemmas 27, 31, 35, arithmetic graph and trace steps of (8.3)–(8.12)), elementary estimates as above and the one-coordinate argument of [REACH](REACH.md) `e19625138` §4 rederived by symmetrization. No Theorem 24, major arcs, GRH, twist at p or input from SIDESTEP in (9).

Scope: Absolute errors, not relative to rare masks; (1) does not give a sign conditional on a large prime divisor of `b²+4pg₀`. In (9) no further dependence on h, no shorter M, no unmasked mean estimate. This supplies (FR); using it for (H) still takes SIDESTEP §§5,7 and the third strict drop needs the other inputs of the separate composition in THREE. No such drop from either estimate alone, no ES result. No effective onset: numerically vacuous. For example `w^.02>3` to make `w−3w^.98` positive requires `w>3^50`; in §2 even the comparison of `exp(−w^{1.1}/2)` to `U^{−950}` needs `w^.1>570000` (`w>10^57`), not a sufficient threshold.

Review: Internal cross-lab Opus, all ACCEPT-WITH-FIXES. Pins identify the reviewed texts, not subsequent edits. Sibling and review links resolve upon integration; original input pins were CORREL `48288297a`, WIDE `643c46606`.

* §§1–5 at `23d29bcd8`: [A](../../data/z131/xreview/REVIEW_INTERSECT_OPUS.md) `1ddaadda8` checked the architecture against Hughes at sketch level, [B](../../data/z131/xreview/REVIEW_INTERSECT_OPUSB.md) `1e8c116dd` and [D](../../data/z131/xreview/REVIEW_INTERSECT_OPUSD.md) `023796247` checked the main deductions including the frame, Schur, truncation and transfer steps line by line; all three checked §2 parameter arithmetic and confirmed the §3 correction at `92b2e8b0c`. [C](../../data/z131/xreview/REVIEW_INTERSECT_OPUSC.md) `2bbf5f77d` focused on §§3,4.2,5, including the original error; [E](../../data/z131/xreview/REVIEW_INTERSECT_OPUSE.md) `b4d006bef` checked the local repair and propagation at `92b2e8b0c`. All replayed small finite-field counts. No full re-audit of WIDE/CORREL or the major arcs at these parameters.
* §§6–10 at `d08044a7f`: [F](../../data/z131/xreview/REVIEW_INTERSECT_OPUSF.md) `df2c44332`, [G](../../data/z131/xreview/REVIEW_INTERSECT_OPUSG.md) `34510a0cb`, [H](../../data/z131/xreview/REVIEW_INTERSECT_OPUSH.md) `3cdcfdc9d`, [I](../../data/z131/xreview/REVIEW_INTERSECT_OPUSI.md) `58a7f3011` checked the star, shear, centered norm and trace steps against Hughes and checked applicability to SIDESTEP (FR); G at order-of-magnitude level on repeated-line constants and cube boundaries. F/G/I replayed local shear tests, F also the norm inequality on a toy product, H/I exponent checks. G/H glanced at `22980de09` adding the explicit implication. No audit here of SIDESTEP's unmasked estimate or the full composition, no reproof of Hughes or external inputs, no asymptotic-scale computation. Post-review edits not independently re-audited.

Triage: NULL for STATUS as a standalone method input; (9) is an input to a candidate partial-descent record, not a separate record.

STATUS delta: none.

|Screen|Where|
|---|---|
|F1 odd squares|The distinguished prime twist must stay nonprincipal at p; a unit square does not provide it.|
|F2 numerator eight|The analytic result is not 4-specific; the intended labels `4bs−1` use the square coefficient 4 and its product parity. No prediction at 131,241.|
|F3 composites|Prime p used to retain the large conductor. No prediction at 4545.|
|F4 restricted|Not even an integral solution, much less ★, López or II₁ at 409,2521,3361.|

All sampling, also at near squares, fixes p. We count correlations of partial tests, not hits in the final tied divisor class.

## 1. Statement

Let p be a large prime, `L=log p`, `w=log L`. Use the variables of WIDE §7 with

    x=MN′ ∈ [p^.049,p^.051],   M,N′≥x^{1/(2w²)},   0<|ν|≤L,
    J=⌊exp(w^.8)⌋,   R=⌈exp(w^.86)⌉,   K=⌈w^.3⌉,
    w₁=exp(w^.7),   w_{i+1}=16w_i,    f=exp(w₁),    U=L^300.

Let `𝒜` be products of one prime from each of the K bands `(exp(w_i),exp(2w_i)]`. Use arbitrary 1-bounded α,γ, and `ξ(a)=∏_{r|a} ξ(r)` with arbitrary `|ξ(r)|≤1` on band primes. On `(N′,2N′]` take β supported on primes in an interval and one class modulo `d≤L^10`, equal there to `(−pg/k) k^{−σ+iτ}`, where `g≤L^10` is a positive integer, `0≤σ≤1, |τ|≤x⁵`. As in WIDE the sum is over `M<m≤2M, N′<k≤2N′`.

Let 𝓛 be **any** primes in

    [L^{10⁹}, exp(L/exp(w^.98))] outside the K bands.

For each `r∈𝓛` mark at most three distinct residues C modulo r with `C(C+ν)≠0 mod r`. Write `F(t)` for **any Boolean function** of the list of marks met by t (prime and class, not just counts). Then

    ∑_{a∈𝒜,h≥1} ξ(a) γ(h) ∑_{mk+ν=ah} α_m β_k F(mk) ≪ x L^{−200}.     (1)

For example take `u,s≤L` different positive integers, `ν=u−s`, `mk=u(4bs−1)` so `mk+ν=s(4bu−1)`. To test the prime lists in 𝓛 dividing b and `b²+4pg₀` for one fixed `1≤g₀≤L^10`, use the at most three residues `C=4su b−u` from those equations. Exclude factors of `1+64pg₀s²` and `1+64pg₀u²`; if using all these multipliers one may exclude the union in advance. The marks are distinct since `r∤4pg₀su` at every tested prime r. Primes below the first band are allowed starting at `L^{10⁹}`, not below that floor. An individual progression of b of large modulus would not be covered: the number of marks allowed at a prime and the absolute error matter.

## 2. Reduction to a raw operator with a centered edge factor

Here and below references like (8.3), Lemma 31 and §5 without a note name are to Hughes. In particular **b in the rest of the proof denotes a second band product**, not an arrival. We use `a,b` as in his Cauchy square, and write `m,k,m′,k′` for the two pairs. All estimates on the real root are uniform.

|Notation here|Meaning|
|---|---|
|`J,K,R,U`|§1 list parameter, band count, trace order, saving scale; not WIDE's numerical choices.|
|`P,Q`|Positions in §§2–3,7–8; constant and orthogonal projections locally in §4. `Q_Y` is the Cauchy square.|
|`B`|New degree cutoff in §§4–5,9–10; Hughes's old cutoff is always written `KR`.|
|`J₁,I`|In §§3–4 a set of extra primes and (in §4.1) its intersection with the active set; not the old list parameter J or the old sector indices `(S,I)`.|

First the **unweighted** Cauchy square `Q_Y` of p. 30 on every dyad `Y` of a (with the normalizing `∏V_i^{-2}`) is `≪xY U^{−210}`. This uses WIDE §§2,7 at the moment parameters above. We record the uniformity checks to avoid assuming variable-exponent uniformity of a fixed-parameter theorem:

* `log Y≫exp(w^.7)`, `log Y≤exp(w^.75)`, `log d₀≪J exp(w^.75)` on auxiliary product dyads. The ordered-list factors in WIDE §2.1 still cost `exp(O(K))=U^{o(1)}`. With `T=U^1000` the clean bound is `U^{−1000+o(1)}` as there, and `K log(J+1)∼w^{1.1}≫log U+log R`, `K log(KR)=o(log f)` give the dirty bounds there. In particular the **raw** dirty sectors of Hughes (5.2) compressed at `KR` have absolute Schur norm bounds smaller than any fixed inverse power of L in the line-basis lift (5.5)–(5.6), by Lemma 27 with the `2^K` factors detailed in WIDE. The raw clean sector has absolute Schur bound `O(1)` by (7.2),(4.2). These absolute bounds need no comparison term.
* `k>exp((log x)^.95)` automatically. For the arithmetic trace, `K(J+1+2R)exp(w^.75)` and the log absolute path-mass bound of WIDE §2.2 are `o((log x)/w²)`, as are the logs of the boundary counts and derivative bounds there. In particular `K log(J+1)=o(log f)` leaves the `w_{i_*}/6` cutoff unchanged. Use WIDE §7's cube side `x^{−1/(2000w²)}`. The saving `x^{−1/(3000w²)}` is still negligible against `U^{−1900R}`. Also `log(d₀Y)+K(J+1)w=o(R)` as needed in (8.11).
* For WIDE (7), with `j=⌊log(x²)/log(4Y)⌋`, the losses in the logarithm are `O(log Y+j(log U+K w))=o((log x)/w²)`; the large-prime saving there is unchanged as χ twisted by `−g` and the small-modulus characters is still ramified at p. The remaining major-arc argument costs fixed powers of U as in WIDE, with arbitrary U-power savings. This proves the claimed unweighted bound using the estimates **before** the last Cauchy step of WIDE. We may also assume ξ unimodular in the coprime part by the randomization on p. 31; shared-prime terms are negligible by p. 30 for any bounded mask.

Let μ be the mean of F on independent uniform residues at the primes of 𝓛. Take Cauchy in h exactly as for `Q_Y` and subtract `μ² Q_Y` from the masked square. Thus on the **raw** equation only we have the extra factor

    H=F(mk) F(m′k′)−μ².                                               (2)

It is enough to bound this difference by `≪ xY L^{-1000}`: Cauchy costs `x/Y` on squaring, dyads cost `O(L)`, and `∏V_i^{±1}=L^{o(1)}`. No weighted major arcs will be needed.

Use the arithmetic operator on pp. 31–35 with raw kernel times (2). For joined states at positions `P=(Dbm,k′), Q=(Dam′,k)` the two arguments of F modulo a marked prime are

    t=P₁Q₂/(Db),        t′=Q₁P₂/(Da),       b(t+ν)=a(t′+ν).           (3)

The quotients use field inverses, possible since the marked primes are outside the bands. Formula (3) defines the extra kernel at every raw edge, whether or not its endpoints carry nonzero coefficients. The endpoints (8.3) themselves do not change. Bad states cost less than every fixed log power, using (8.7) absolutely on raw entries since `|H|≤1`.

The model at a real root now has **extra independent variables** `g_r` uniform in `SL₂(𝔽_r)`, one at each marked prime r, independent also of all band lines. For model edge `z,z′` in (8.2) evaluate (3) using `P=g_r E z, Q=g_r E z′`, `E=diag(1,−ν)`. Use only the reduced position set of Lemma 31 as on p. 33. Define the model operator by multiplying the good raw kernel by H, acting by multiplication on these new variables. We will prove

1. the model moment, summed over individual starting lists as in (8.8), is `≪L^{−8000R}`;
2. (8.6) transfers with additional normalized error `≪L^{−8000R}`.

These imply (1): in (8.10) take `L^{-7000R}` in place of `L^{-2RE*}`, then (8.11) gives `≪d₀Y x L^{-3400}` including the `O(L)` overlap loss. The passage through (8.12) to the raw sum loses only `O(L)` dyads and a negligible error: the auxiliary harmonic list avoids repeats and the primes of a,b except for `O(K(J+1)²/f)`, and the absolute raw sum is `≪xY L^{O(1)}` by p. 30. Primitivity is unchanged as `0<|ν(a−b)|≪LY`. Thus the desired difference estimate follows.

## 3. Local estimates

For fixed edge, say r **hits** if t or t′ meets any mark there. The probability is `≤12/r`. The count in `23d29bcd8` was wrong when `t′=0`; see [REGISTER](REGISTER.md) `01dc06d31` §3 (original observation at `bb6b9af85`), corrected here at `92b2e8b0c`. The quantities `D,a,b,ν` are units modulo r. If `Dν(a−b)≠0 mod r`, the pair `(P,Q)` is uniform among the `r(r²−1)` matrices of this determinant. For a mark `t=C≠0` there are `r−1` choices of `P₁`, each fixing `Q₂=Db C/P₁`, and

    P₂Q₁=D[b(C+ν)−aν].

Thus there are `(r−1)²` matrices if the right side is nonzero, but `(r−1)(2r−1)` if it vanishes, i.e. `t′=0`. The probabilities are `(r−1)/(r(r+1))=1/r+O(1/r²)` and `(2r−1)/(r(r+1))<2/r` respectively. If `r|a−b`, both z and z′ reduce to nonzero vectors by primitivity, and E is invertible. Thus Q is a fixed nonzero multiple of the uniform nonzero vector P, giving probability `(r−1)/(r²−1)=1/(r+1)` for each nonzero mark. Then `t=t′` and the class `b≡a` is exceptional below via `(C,C)` whenever a mark is present. Interchanging P,Q and a,b gives the corresponding counts for t′. The union bound over the six possible marks gives the asserted `12/r`, including on exceptional edges.

For the clean old-band sector (both S and I empty in (5.2)), use the positive Schur weights of (7.1). Fix the input `z′,G′` and an omission a (thus D) in the forward sum (7.2). The possible b lie in `[Y,4Y]` with individual weight `≪2^K/Y` from `m(b)`, and there are at most 16 positions per b by (4.2). The omission sum is an average. We need two estimates, also valid backwards by interchanging endpoints.

**Mean.** The clean positive Schur row or column sum with extra factor `|𝔼 H|` is

    ≪ 2^K ∑_{r∈𝓛} (1/r²+1/(Yr)) ≪ L^{-10⁸}.                         (4)

Indeed compare the two lists to independent uniform digits. Call a class exceptional if `b(C+ν)=a(C′+ν)` modulo r, where each of C and C′ is either a mark **or zero**, and at least one is a mark. This includes both a simultaneous hit and either exceptional one-point case above. There are at most 15 classes of b for fixed a, or of a for fixed b, since neither shifted value can vanish. Outside them each one-point mark probability differs from `1/r` by `O(1/r²)` and simultaneous hits are impossible, versus total probability `≤9/r²` in the independent model. Thus the local mark-pair total variation error is `O(1/r²)` there; on exceptional classes it is `O(1/r)` by the hit bound. The exceptional classes have total Schur weight `≪2^K(1/r+1/Y)` by counting b in the interval, also in reverse. Summing and using the product-law total variation bound proves (4). Zero is not itself a mark in the observation, so (5) and the later `12/r` hit estimates are unchanged.

**Fixed fields.** If `g_r` is fixed for all r in a nonempty set J₁ of marked primes, the same positive Schur row or column sum restricted to hits at every r in J₁ is

    ≪ 2^K 6^{|J₁|} (1/∏_{r∈J₁}r + Y^{−.1}).                        (5)

Indeed write `z=h z′+D(a−b)w_{z′}` as in Hughes p. 28 (`det(z′,w_{z′})=1`). At fixed r put `Q=g_r E z′`, `W=g_r E w_{z′}`. Each test in (3) becomes a nontrivial affine linear congruence in `(h,a−b)`. For t, `Q₂=0` is impossible on a hit; if `Q₁≠0` the coefficient of h is nonzero. If `Q₁=0` the constant term from `Db C` at `a−b=0` is nonzero, so there is either no solution or a genuine restriction. For t′, `Q₁=0` is impossible, and when `Q₂=0` the coefficient of `a−b` is nonzero by invertibility. In reverse, fix z instead and exchange `(P,b,t)` with `(Q,a,t′)`, so the corresponding constant in the vanishing-coordinate case is `−Db C′≠0`. By the reduction (6.1) at the good position `z′`, the pairs `(h,a−b)` lie after a unimodular change in a box of sides `A′,B′` with product `≍Y`, each in `[Y^.1,Y^.9]` up to constants. Each nontrivial congruence remains nontrivial. Group primes whose second-coordinate coefficient vanishes into modulus d, the others into e. The count is `≪(1+A′/d)(1+B′/e)`, by first fixing the first coordinate. Summing the at most six choices at each r proves (5).

## 4. The extra registers in the model

Use the old register isometry of Lemma 25, tensored with identity on the new independent variables. Call the resulting operator with mask H, on the good raw edges, A. Compress the old sectors at `KR` as in (5.3); this never affects a word of length at most R from the vacuum. On each dirty old sector term one can just bound the new multiplication operator at a given edge by 1. Indeed (5.5) becomes a matrix of blocks on the new space with operator norms bounded by the absolute raw entries, so the same Schur bound works. The sum of the dirty bounds is negligible to any fixed log power, even charging `4^K` times their maximum. We use the conservative norm bound `exp(O(K))` per step on **old KR-compressed space tensored with the full new space**, by block Schur, equally for the absolute raw kernel without H. This is not a bound on the uncompressed norm or the supremum over fixed old line assignments. Lemma 25 identifies the line-variable norm of words from the vacuum with their register-space norm; those words through length R are unchanged by the old compression.

In the new space `⊗_{r∈𝓛} L²(SL₂(𝔽_r))` use normalized uniform measures. Decompose each factor into the constants P and their orthogonal complement Q. Call the set of factors in Q the active set; degree is its cardinality. Write Π for the projection through degree

    B=⌈10⁸ R w⌉.

We show that on the clean old sector the operator sandwiched by Π has norm `≪L^{−10000}`. Work separately at each fixed old excited set, where the old matrix is scalar tensored with an identity, with old lists restricted to avoid that set (§6 of Hughes). We use only positive old Schur row and column estimates, no Fourier diagonalization on the new variables.

### 4.1. Polynomials in hits

At each prime the local observation is the pair of mark outcomes (blank allowed); call the pair of blanks the zero outcome. For any bounded function with absolute value ≤1 of the observations, subset inversion gives an expansion by sets J₁ of primes. The summand depends only on `g_r` at `r∈J₁`, so has product degree `≤|J₁|`. It vanishes unless each prime there hits, and has absolute value `≤2^{|J₁|}`: alternate over erasing subsets to the blank outcome, always an allowed input (extend boundedly to impossible records if necessary). Write Ht for the number of hit primes on the edge. Then truncation through order `<T₁=⌈10⁶ w⌉` is exact for `Ht<T₁`, otherwise the absolute error is at most

    (1+3^{T₁}) binom(Ht,T₁).                                       (6)

Indeed `binom(Ht,j)≤binom(Ht,T₁)binom(T₁,j)` for `j≤T₁≤Ht`.

We detail the matrix estimates for these truncated sums. Besides the original clean old edges, the estimates hold with **both ends placed at the input state**, weighting each loop by the positive forward Schur summand of that edge, or with both at the output using the backward one. In either loop case one sums over the omitted neighbor. The forward and backward Schur bounds for such a loop sum both use the same fixed-end neighbor count (5).

Use the frame in Hughes (5.5)–(5.6) also on the new Q factors: at r these are `Q|g_r⟩` where `|g_r⟩` is the normalized point vector. Give each active r the additional Schur weight `|SL₂(𝔽_r)|^{-1/2}`. This is a Parseval frame on Q, so compression of the matrix lifted to these labels cannot increase norm. For a summand on J₁, coordinates not in J₁ are unchanged (identity in the frame lift, including on common active coordinates). On J₁, evaluate the multiplication function at the point labels of the active coordinates at **either** end, requiring agreement when both active; average on the coordinates constant at both ends. The factor at each change between active and constant is `|SL₂(𝔽_r)|^{-1/2}`. These entries follow by taking matrix elements before applying Q at each active side, precisely as in the line-basis lift; the Q's are restored by the frame maps. This description uses a simultaneous average for the whole summand and does not assume factorization of its values.

For the forward Schur sum let I be the intersection of J₁ with the active set of the fixed input. At a prime of I the input point is fixed and one must have a hit there; the output may retain it or release it, with net weight 1 either way. At the other primes of J₁ we pay at most `12/r` whether the output is constant (average) or active (sum over its points with net weight the uniform probability). Thus including the subset coefficient and both output choices costs at most

    4^{|I|} ∏_{r∈J₁∖I} (48/r)

besides requiring the hits on I. The same bound holds backwards, with I referring to the fixed output. For all terms with `I≠∅` the total in that direction is

    ≪ L^96 2^K ∑_{i=1}^{T₁} binom(B,i) 24^i (L^{−10⁹ i}+Y^{−.1})
    ≪ L^{−10⁸}.                                                      (7)

Here use (5), `log B=o(w)`, and `T₁ log B=o(log Y)`. The factor `48/r=2·2·12/r` accounts for the subset coefficient, output choices and hit probability. Thus `∏(1+48/r)≤exp(48∑1/r)≤exp(96w)=L^96`. When `I=∅` this gives absolute sum `O(L^96)` by the clean raw row bound, or `≪(96w)^{T₁}/T₁!` for just order `T₁` by summing ordered tuples and dividing by the factorial. These estimates apply to the summands of `binom(Ht,T₁)` as well, even after multiplying that order by `1+3^{T₁}` (in this last case multiply the stated bounds by this factor).

Separate terms meeting an active input, and of the rest terms meeting an active output. In each part one Schur direction has (7) and the other costs at most `O(L^96)`: in that other direction use its own (7) for all terms meeting its fixed active set, and the empty-intersection bound for the rest. Their geometric mean is negligible even after the last factor in (6). In the remaining part **neither end** has active coordinates on J₁, so we obtain exactly the mean of that summand on the edge, with the same active set at both ends, provided it avoids J₁. Including also J₁ meeting this common active set in the mean costs negligibly: for any such set the extra sum is bounded by `O(L^96 B L^{−10⁹})` using `12/r` for every required hit, and the same optional multiplier for order `T₁`.

In particular the positive **loop operator** with coefficient (6), compressed at Π, has norm `≪L^{−20000}` in either direction by the frame lift: for the order-`T₁` sets in the binomial meeting active coordinates use (5) in (7), and for the mean use `(1+3^{T₁})(96w)^{T₁}/T₁!`. Explicitly, let `c_{st}` be the old edge magnitude from t to s, `Z_{st}` its error majorant (6), g the old positive weights. Set `Φ_t=∑_s c_{st} Z_{st} g(s)/g(t)` and `Ψ_s=∑_t c_{st} Z_{st} g(t)/g(s)`. The loop bound gives `‖Π M_Φ Π‖,‖Π M_Ψ Π‖≪L^{−20000}` for their diagonal multiplication operators. By weighted Cauchy, the truncation error paired against input v and output u in the range of Π is bounded by

    ⟨v,M_Φ v⟩^{1/2} ⟨u,M_Ψ u⟩^{1/2} ≪ L^{−20000} ‖v‖ ‖u‖.

No degree assertion for the absolute values of the vectors is required. For the truncated operator the preceding estimates leave just the mean of the truncated H, up to negligible error. Its difference from `𝔼 H` is uniformly `≪L^{−20000}` by (6) and independence across primes. Now (4) proves the claimed bound on `Π A Π` including the dirty old terms.

### 4.2. Why degree B suffices

Let the start be the individual list vector of (8.8) with constants on the extra space. The old band-line representation **before** Lemma 25 is convenient. Along any fixed path of length `j≤2R` the product of H factors has absolute value at most 1. For a marked prime the observation is now the vector of all its outcomes along this path; the probability of a nonzero observation is `≤12j/r`. Different primes are independent, with no assertion of independence between edges. Write N for the number of primes with nonzero observations. Subset inversion on the **union** through order `<B` has absolute error at most `(1+3^B)binom(N,B)` as in (6). Since `binom(N,B)≤2^N 1_{N≥B}`, the squared mean is at most

    4 (9/1000)^B 𝔼 4000^N ≤ 4 (9/1000)^B exp(4000·48 R w)
       ≤ L^{−10⁷ R}.                                                 (8)

The polynomial has degree `<B` in the extra sectors. In particular projecting any such path product above B has `L²` norm `≤L^{−5·10⁶ R}`.

For each word of length `≤R` applied to the start, the norm of the component above B is thus at most `L^{−5·10⁶ R}` times the norm of the corresponding word with **absolute raw** kernels and no H, applied to the positive start. Indeed at each endpoint and fixed old lines apply the triangle inequality over paths in the extra `L²` space, then take the remaining norm. The absolute word costs `exp(O(KR))` times the starting norm by Lemma 25 and the old compression bound. If `v_k=A_k v_{k−1}` is the unprojected word and `u_k=Π A_k u_{k−1}` from the same start (`A_k` is A or its adjoint), then

    v_k−u_k=(1−Π)v_k+Π A_k(v_{k−1}−u_{k−1}).

Thus the tail estimate is applied only to unprojected words: `(1−Π)` kills the union polynomial. Iterating costs at most `R exp(O(KR)) L^{−5·10⁶R}≪L^{−10⁶R}` times starting norm since `K=o(w)`. The projected word has norm at most `(O(L^{−10000}))^R` times that norm. Squaring, then summing the starting norms squared as on p. 35 (sum at most one), proves claim 1 of §2.

## 5. Arithmetic transfer of the marked trace

Use (8.8)–(8.9) on closed paths with the same position, goodness and list-coherence tests. Transfer the union polynomial of §4.2 **and** the positive error majorant `(1+3^B)binom(N,B)`. For each set of at most B extra primes this is a function of the additional `SL₂` residues of the root matrix of p. 31. By (8.2) the arithmetic positions are exactly `gEz` at that root. Modulo these primes the function is consequently exactly the one in our model, whether or not intermediate positions have nonzero endpoint coefficients. At band primes only the original line conditions are needed, disjoint from all extra primes. By CRT the model gives precisely the product of the uniform extra matrix laws and the old line laws. No estimate for a shift of the root box or for isolated short intervals of these residues is required.

More explicitly, expand into individual classes at the extra primes, including for the error majorant. The log of the joint modulus, the log of the number of choices including subsets and residue classes, and the log absolute coefficients added by this expansion are

    O(B log(2 max(𝓛∪{2}))) = o((log x)/w²),

since `log B=w^.86+O(log w)`. These are additional to the old costs checked in §2. Thus the same Lemma 35 and cube count still give total normalized error `≪x^{−1/(3000w²)}`. The bounds for intervals and boundary cubes are used with the same goodness tests as before: the new factors impose only residue conditions. In the model the positive majorant has mean `≤L^{−5·10⁶ R}` at each path by (8). Its total cost including absolute weights is `≤exp(O(KR)) L^{−5·10⁶ R}` since the sum with absolute raw edge weights is the corresponding unmasked absolute model trace, bounded by the old-sector argument of §4. Use this same positive comparison in transferring the majorant from model to arithmetic. This proves claim 2. ∎

**Limit.** The extra observation is evaluated on actual integers only through the specified residues. In particular (1) does not give arbitrary dependence of `α_m,β_k,γ_h` on the observed list. The use of a bounded edge function independently of those coefficients is essential to this proof. A zero mark can make (5) false (fixed `Q₂=0`); a `−ν` mark makes the two hits simultaneous on all edges, so comparing to independent copies in (4) would fail. Also, the term count in §5 breaks down at a cutoff `x^c` for fixed `c>0`; we do not claim a counterexample there since a hit list does not generally determine k.

## 6. Extension: short m, shared hits, and arbitrary coefficients at the upper coordinates

**Star lemma (separate proof; raw inputs in §0, no GRH).** Keep §1's parameters except

    exp(L/exp(3w^.98)) ≤ M ≤ exp(L/exp(.5w^.98)),   N′=x/M.

Keep the set 𝓛 and its at most three marks per prime. In addition observe the class `−ν` at each prime, as a **shared** hit. On a raw pair

    mk+ν=ah,   m′k′+ν=bh,       a,b∈𝒜,    m,m′∈(M,2M], k,k′∈(N′,2N′],

let C,C′ be the two ordinary mark records of `t=mk,t′=m′k′`, and W the record of shared hits (`t=−ν`, equivalently `t′=−ν`). Let `F=F_{m,m′,a,b}(C,C′,W)` be any complex function of absolute value ≤1 with the indicated dependence. Its mean `F₀` uses **independent** uniform residues for C and C′ and independent Bernoulli `1/r` hits for W, independent over primes and between all three records. Specify F also on unattainable observations. Take any 1-bounded β,β′ supported on integers free of prime factors through `exp((log x)^.95)`. On any band-product dyad Y,

    (∏ V_i^{-2}) ∑_{raw pairs} ψ₀(a/Y)ψ₀(b/Y) β(k) β′(k′) (F−F₀)
         ≪ xY L^{-1000}.                                             (9)

**Corollary: (FR) of [SIDESTEP](SIDESTEP.md) `c8f7eced4` §6.** The lengths in its §5 agree exactly, including `p^.049≤x≤p^.051`; both β choices there are 1-bounded and supported above the required roughness cutoff since `log Z=.05L/w²>(log x)^.95` eventually. Use β′ the conjugate, and `F=α_m(C) ξ_a(C,W)` times the conjugate second copy with `m′,b,C′,W`. Use 𝓛 **only** on its §1 medium set: `L^{1−η}=L/exp(w^.98)` for `η=w^{−.02}`. Omission of the bands makes `r∤ab`, hence W records `r|h` on both copies. Omitting factors of `1+64pgs²` and `1+64pgu²` excludes ordinary marks at `0,−ν` by our §1 example. In the Single convention its §7 gives `exp(L/exp(2w^.98))≤m≤L exp(O(w L/exp(w^.98)))`, so all dyadic lengths meeting this range lie inside (9)'s window. Its mean law, drawing C and C′ independently **conditional on W**, can replace ours in (9): at each r the two laws differ by `O(1/r²)` in variation, since a W hit suppresses C,C′ at cost `O(1/r)` conditional on that hit, and otherwise each marked probability changes by `1/(r−1)−1/r`. Sum over primes; the resulting `O(L^{1−10⁹})` error per edge is negligible against the absolute raw mass `≪xY L^4` of Hughes p. 30 (including `L^{o(1)}` normalizations). This proves (FR) by expansion of the squares. It removes that hypothesis from SIDESTEP's deduction of (H) **relative also to** its §§5,7, not proved here. In particular (9) does not give the unmasked mean estimate. No arbitrary dependence on h in F. The screens of §0 still apply to the intended application; (9) alone does not require the twist at p and cannot distinguish squares.

The key is to freeze the upper row and vary the long coordinate by integral shears (suggested by the director). We first prove local degree bounds on the **arithmetic** graph, before making any change of the lower coordinates.

## 7. Star bounds on the arithmetic graph

Use the raw arithmetic operator on pp. 31–35 as in §2, initially without any extra mask. Ignore `(a,b)>1` by p. 30 as before. Use the same `d₀` dyads, same state normalization `C_*²` and the same good tests. Absolute degree means the sum of absolute raw edge weights at the state: on a joined edge satisfying the raw determinant and `d₀≤D<2d₀`, the magnitude is `(d₀/D)|ψ₀(a/Y)ψ₀(b/Y)|∏_i (V_i(J+1))^{-1}`; otherwise zero. The weighted count of states is `O(d₀Y x)` by (8.4) with unit endpoint coefficients. For the degree tests only, allow neighbors **any integral second coordinate**, keeping their first coordinate in the old range, primitivity, determinant and list conditions; ignore goodness at neighbors. A state `(Q,G′)` has `Q=(u,v)`, its normalized inverse `c/u` as in Lemma 31, `G′` of product `Da`. Write a neighbor as `P=g E (h,j)^t`, with g the root matrix there and E as in §2. Here h is a local coordinate unrelated to (9). Thus

    j=D(a−b),    1/16≤h−ν(c/u)j≤16,    Db=∏G′−j.                   (10)

The ratio bound relaxes the actual first-coordinate test `d₀Y M≤P₁=uh−νcj≤16d₀Y M`. The enlarged degree depends only on `(u,c,G′)`: `g` is unimodular, so primitivity is tested on `(h,−νj)`, and the first coordinate reads only its upper row. All these tests, including the two good tests at the source and the local coordinates `(h,j)` themselves, are invariant on replacing `(u,v)` by `(u,v+l u)` for any integer l (the entire neighbor set is sheared). The absolute edge weights are symmetric. Call a filter **any** one nontrivial affine linear congruence on `(h,j)` modulo a prime `r≥L^{10⁹}` outside the bands; constant false filters are allowed too. Except at good source states of total normalized count `≪d₀Y x L^{−10^5 R}`, the following hold:

* total absolute degree at most L;
* absolute degree through **each** filter at most `L^{−10⁸}`.

**Proof.** One source-independent family of `exp(o(R))` filters suffices for upper bounds. Indeed `|j|,|h|≪L d₀Y` by (10). On this box congruence lines for primes greater than a sufficiently large constant times `(L d₀Y)²` have all their points on one rational line, by the three-point determinant. Any two points determine it; it can be replaced by its reduction at a single prime just above this bound (take a primitive equation, whose two linear coefficients are coprime). Singleton patterns are covered by a coordinate line. The replacement prime can be taken above all bands: `4Y≥exp(∑ w_i)` gives `Y²>exp(2w_K)` eventually. All smaller primes and all coefficients also fit this count by §2's `log(d₀Y)+w=o(R)`.

Take the `n=⌈exp(w^.90)⌉`-th moment of degree, separately with each such filter or without one. First compute in the old line model at fixed continuous root as for (8.8). Condition on the root list lines, of total weight at most one after summing lists with `C_*²` by the elementary inequality `(J+1)! ∑_{|G_i|=J+1} ∏_{r∈G_i}(r+1)^{-1}≤V_i^{J+1}` in each band. Expand the n neighbors in sequence. Previous neighbors have specified the values of at most `n K` other lines; inconsistent specifications have zero weight. At each step fix which arriving primes of b are among these (they are never in the root list). If none, the fresh primes cost precisely `∏_{r|b}1/(r+1)` by Lemma 31(iv). Hence, with `m(b)=∏_{r|b}1/(V_{i(r)}(r+1))` for band index `i(r)`, the unfiltered contribution is at most a cutoff constant times `∑_{omissions}(J+1)^{−K} ∑_b 16 m(b)≤16` by (4.2). This is a direct count, not a frame lift. With a filter it is

    ≪ 2^K (L^{−10⁹}+Y^{−.1}),

by (6.1) exactly as for (5): for fixed omission use the congruence in `(h,j/D)` with `r∤D` since r is outside the bands. If a nonempty I of arriving primes has specified lines (including any repeated neighbor), each must match `[z]_{b_i}`. The other primes still cost their fresh probabilities. This is bounded by the raw forward estimate of Lemma 27 with the specified primes as `E′`, of size `≤nK`: (4.3) fixes at most one omission and complementary excited product after fixing the largest excited prime and the fresh primes outside the exceptional set. Thus summing the nonempty choices costs

    ≪ exp(O(K)) (nK (J+1)^{-K} + (nK)^K f^{-1/4}),

smaller than every fixed inverse power of L. Only (10), primitivity, line conditions and source goodness are used on p. 28 in this bound. This proves conditional moment upper bounds `O(1)^n` and `L^{−5·10⁸ n}` respectively, by induction. The fixed continuous root uses the same range (10) even if the second coordinate of a neighbor is outside the original box.

Transfer these **star** sums to actual roots by Lemma 35: as in (8.9), the required lines are exactly those for each prime of `G′` and each new b-prime in the n neighbors. They involve log modulus `O((J+n) K exp(w^.75))`. The logarithm of the number of terms including choices of all lists, h,j, residue classes, and the log absolute coefficients including `C_*²` are bounded by

    O((n+1) K(J+1)(exp(w^.75)+w)+n log(Ld₀Y)) = o(log M).

The position tests reduce to first-coordinate inequalities (10) and the original source box. The two goodness tests depend only on `c/u` and have `exp(o(log M))` boundary and derivative costs as in WIDE §2.2 (only the source is tested). More explicitly (10) is linear in `c/u` and the test for the neighboring first coordinate divides by u as on p. 34, with ratio in `[1/16,16]`. Thus one can use cubes of side `M^{−1/1000}` in the three normalized coordinates; Lemma 35 costs `M^{−1/100+3/1000+o(1)}` and boundaries `M^{−1/1000+o(1)}` relatively. This error is negligible even after the `L^{10⁸ n}` Markov loss and summing the filters. Here `n≫R` and `w−3w^.98` eventually dominates `w^.90`, purely asymptotically (already `w^.02>3` needs `w>3^50`). Markov and the union bound prove both assertions (with filters outside the bands). The same transfer for the first unfiltered moment at bad sources gives `O(d₀Y x(f^{−1/3}+M^{−1/2000}))` by (8.5) and the unfiltered fresh bound, which needs no goodness.

Delete vertex-wise all states failing goodness or either degree test, and every incident edge. This covers the reverse tests as well since the absolute weights are symmetric; every retained state has both in- and out-degree bounded. Their total absolute edge cost is smaller than `d₀Y x` times every fixed inverse log power: for good sources failing a degree test one may even charge the crude degree `O(2^K Y)` from (10) and the omission average. At a retained source the degree through one congruence specifying a class of b modulo r is also `≤L^{−10⁸}` **when stated as a class of the ratio b/a**, since `b/a=1−j/∏G′`. We only use this ratio version.

## 8. Upper zeros and the sheared graph

Work on this graph restricted back to the original box. Keep the two m ranges as endpoint conditions, since they depend only on first coordinates and lists. On every edge use the shears `P₂↦P₂+l P₁, Q₂↦Q₂+l Q₁`; in (3) the slopes for t and t′ are `P₁Q₁/(Db)` and `P₁Q₁/(Da)`. Replace the scalar l by independent uniform residues `l_r` for `r∈𝓛`. All ordinary mark tests and the W test are now functions of these extra variables.

If r divides either upper coordinate, one of t,t′ is identically zero; neither can give W. Delete the edge if the other meets an ordinary mark there. Indeed for `r|Q₁` we have `t′=0`; a hit means `b(C+ν)=aν` modulo r. This costs `O(L·L^{−10⁸})` in degree at Q by §7 since there are `O(L)` prime factors of `Q₁`. For `r|P₁` charge at P instead: this controls total mass, not necessarily the row at Q. In the arithmetic pairing of bounded endpoints this deletion is negligible by summing the two degree estimates. This deletion too is invariant under integral shear. At every retained edge with `r|P₁Q₁` all observations at r are blank for **every** shear, so that §9's `Z_{str}=0` there.

At all remaining edges the probability of any observation at r is `≤7/r`. For fixed input, fixed r and **fixed** `l_r`, the absolute degree of edges with any observation there is `≤7 L^{−10⁸}`. Indeed apply (10) after shear, replacing the second row of the root matrix by itself plus `l_r` times its first row. With `v′=v+l_r u, d′=d+l_r c` for bottom row `(v,d)` of g, the tests in the **unsheared** coordinates are

    (uh−νcj)v′ ≡ C(∏G′−j),         u(v′h−νd′j) ≡ C′∏G′   (mod r).

These are **independent of the omission** since `Da=∏G′, Db=∏G′−j`. On hits `r∤u`. The first test has a nonzero h-coefficient or, if `v′=0 mod r`, a nonzero j-coefficient. The second is nontrivial by `ud′−v′c=1`. W is just the nonzero class `−ν` of t. The same argument applies backwards.

The expectation under shear differs from `F₀` by a matrix of small absolute row and column sums (`≪L^{2−10⁹}+w L^{−10⁸}` after multiplying by raw weights). To see this, at upper zeros the error in local total variation is `O(1/r)` and their aggregate over the prime factors of `P₁Q₁` is `≪L·L^{-10⁹}` pointwise. Else t and t′ are individually uniform; W cannot coincide with either ordinary hit. The local error is `O(1/r²)` except for `b(C+ν)=a(C′+ν)` at ordinary marks, when it is `O(1/r)`. Use §7's ratio bound for each such class and `∑1/r≤2w`. This proves the assertion even for edge-dependent F. We can subtract the shear expectation instead in the arithmetic sum, at negligible cost. Call the resulting edge mask H, of absolute value at most 2.

## 9. A one-coordinate estimate for the centered operator

We use a symmetrized version of [REACH](REACH.md) `e19625138` §4 (8), with unweighted Schur test. §§7–8 supply the actual fixed-coordinate bounds in both directions, not just model expectations; H is centered at every edge. Let A be the resulting matrix (raw weights times H), acting on state vectors with values in `L²` of the product of shear variables. Its norm is `≤2L` by the degree bound. Let Π project on degree `≤B=⌈10⁸Rw⌉` in these variables, using the constant/orthogonal decomposition of §4. Write `a_{st}` for the absolute raw weights after deletions, from state t to s. For a vector v of degree ≤B,

    ∑_r ‖v−𝔼_r v‖² ≤ B ‖v‖²,

where `𝔼_r` integrates only coordinate r. This counts each sector with multiplicity its degree. Use independent copies l,y of the whole assignment. Put `Z_{str}` equal to the sum of the two hit indicators at r on edge st, using `l_r,y_r` respectively. The hit event here includes shared hits. Then

    ∑_{s,t,r} a_{st} 𝔼 Z_{str} |v_t(l)|² ≪ (Lw+B L^{−10⁸}) ‖v‖²,
    ∑_{s,t,r} a_{st} 𝔼 Z_{str} |v_t(l)−v_t(l^{(r)})|² ≪ B L^{−10⁸} ‖v‖²,     (11)

where `l^{(r)}` replaces just coordinate r by `y_r`. For the first bound split off `𝔼_r v_t`; this part is independent of both digits and uses `𝔼 Z_{str}≤14/r` and degree L. In fact the `y_r` hit is independent even of the unsplit vector. For the other part use §8's fixed-coordinate degree bound pointwise, then the sector inequality. For the second bound use this same fixed-coordinate bound and integrate the squared difference, equal in mean to twice the squared centered norm. Either vector argument may be swapped with its r-replacement, and we have the same bounds for output vectors by the reverse degree bounds.

To pair A against two vectors of degree ≤B, replace `H(l)` on each edge by `H(l)−H(y)` in expectation, using centering. Telescope by replacing the coordinates in order. The r-th difference is bounded in absolute value by `2 Z_{str}` since the observation is unchanged if both digits miss. It is antisymmetric on swapping `l_r,y_r`. We may therefore replace the product of input and conjugate output values at l by half its difference from that product at `l^{(r)}`. Split this difference by the product rule and apply Cauchy over edges, coordinates and assignments, using (11) once each way. This gives

    ‖Π A Π‖ ≪ ((Lw+B L^{−10⁸}) B L^{−10⁸})^{1/2} ≪ L^{−10000}.

This step requires only one affine filter at a time; it does not count large sets of active registers.

For a path of length `q≤2R` the product of its H factors, divided by `2^q`, has the union approximation of §4.2 with error bounded by `(1+3^B)binom(N,B)` and squared error-majorant mean `≤L^{−10⁷ R}` as in (8); the nonzero probability at r is now at most `7q/r`. This applies also to adjoint steps. Thus from each unit state vector with constant extra coordinate the part above degree B after `≤R` steps has norm `≤(2L)^R L^{−5·10⁶R}` by the same path triangle inequality, using the absolute graph norm ≤L. Insert Π after each step by telescoping as in §4.2. The resulting bound on each diagonal of `𝔼_l (A(l) A(l)^*)^R` is `≪L^{−10000R}`, by taking the norm squared of the alternating word of length R from that state. All these estimates are on the **fixed arithmetic graph**, not after any assumption of independent line variables at its vertices.

## 10. Back to the original graph

For the arithmetic trace we need `l=0`, not a random shear. First average over **integral** shears `1≤l≤⌊x^.2⌋`. Compare the two boxes in the graph defined for **all** primitive positions with the given first-coordinate range, with tests and deletions as above. Left multiplication `g↦S_l g`, `S_l=[[1,0],[l,1]]`, fixes the upper row `(u,c)`, hence `−νc/u` and both goodness tests. Translating every position by this shear preserves the raw weights, lists, m data, enlarged degree tests and upper-zero deletions. At each edge e we have

    H(S_l e,0) = H(e,(l mod r)_{r∈𝓛}),

including the subtracted mean since translation preserves the independent uniform shear law. Thus in comparing the trace at zero with that at an integral shear, the only cost comes from the two boundaries of the second-coordinate range. Indeed on the common graph the translation gives an exact correspondence. In the original box any lost path touches a position within `16x^.2 d₀Y M` of a boundary, and similarly for the inverse translation. These positions have total normalized state count `≪d₀Y x·x^{−.8+o(1)}` by the count of (8.4) (even without primitivity), since `x^.2 d₀Y M/N′=x^{−.8+o(1)}`. Charge each of the `2R` possible locations as start of the closed path, with absolute path mass at most `(2L)^{2R}` there. This is negligible.

For each fixed path the integer average agrees with the independent shear average for the union polynomial and its positive error majorant up to `x^{−.2+o(1)}`. Indeed expand through B primes as in §5; the number of terms including residues, moduli and absolute coefficients is `exp(O(B log(2 max(𝓛∪{2}))))=x^{o(1)}` and each CRT class has error `O(x^{−.2})`. The majorant mean is at most `L^{−5·10⁶ R}` by §9. These errors, restoring `2^{2R}`, can be summed against the absolute raw graph of degree ≤L and normalized state count `O(d₀Y x)`. Hence the normalized arithmetic trace at zero is `≪d₀Y x L^{−8000R}`.

Apply the slope partition and trace Hölder argument of (8.10)–(8.11) just as in §2. It needs only the trace bound, absolute endpoint suprema ≤1, (8.4) and `log(d₀Y)+K(J+1)w=o(R)`. Take the endpoints to supply the β factors on the second coordinates and the m ranges on the first, with conjugations as needed (the two endpoints need not be the same vector). The pairing is `≪d₀Y x L^{−3400}`. Restoring deletions and removing the auxiliary list by the same harmonic average as in §2 proves (9). ∎
