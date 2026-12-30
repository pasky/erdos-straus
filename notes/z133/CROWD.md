# CROWD — a large common factor already inside the labels

## §0

Result: Force an entire common suffix and use either prime or composite factors of that suffix for [RECIP](RECIP.md)'s test. With [MOMENT](MOMENT.md)'s joint transfer, a single **open** list test suffices for both inverse jobs with reciprocal exceptional mass `exp(−C T_{i−1})` (§6); one can require simultaneous list membership at **all** subproducts (§7). No extra prime in the forward supply.

Label: PROVED (inverse reduction and list size, relative to [z132 QUADRATIC](../z132/QUADRATIC.md) §§2–3,5, [z132 SMOOTH](../z132/SMOOTH.md) §§2–3, [z131 MESH](../z131/MESH.md) §§3–5 at `64dabdfcc`, [RECIP](RECIP.md) §2 at `911640503`, elementary Fourier orthogonality, divisor estimates, CRT, Mertens, Brun–Titchmarsh and Erdős–Turán). The iteration handoff is CONDITIONAL on the new test in §4 and the remaining inputs of [REFRESH](REFRESH.md) `d1473cfc5` §§0–4, including its **open** single-tag input, the z131 adaptations of Hughes arXiv:2612.15815v1 and Dirichlet GRH as there (unrefereed). §5 instead uses [MOMENT](MOMENT.md) §§1–3,5 at `c35893769`, with (S−) still **open**, and the indicated versions of (B₀) or (RL₀). §§6–7 use MOMENT §§1–6 at `b5074d9cb`, with (RL₁) or (RL∩) instead of (RL₀), and **no separate one-tag assumption**. See also its `1caa8dd6e` §7, which obtains the same deletion estimate independently with `σ_i=o(A_i)` and permits a choice of one root. No independent audit of those inputs.

Scope: At one sufficiently large prescribed hard prime, in the unmodified label populations. A replacement for the **use** of (B), not a deduction of its pointwise upper bound for every original tag list. Not a new supply theorem, no payment or ES. No numerical onset or priority claim.

Review: none.

Triage: NULL (conditional analytic handoff).

STATUS delta: none.

|Screen|Where|
|---|---|
|F1 odd squares|No split launch prime in class 3 mod 4 at an odd unit square. The inverse upper bound alone need not fail there.|
|F2 numerator eight|The label `4bs−1` and coefficient 4 are literal; no even subfamily or result at 131,241.|
|F3 composites|Primality in the inherited twists and locks. No prediction at 105,4545.|
|F4 restricted|Not even an integral triple, much less ★, López or II₁ at 409,2521,3361.|

Also near squares, there is no averaging of p. B1–6: the growing auxiliary families are unpaid; a joint divisor count at a final payment is not inferred. The new ingredient for this **intermediate** count is to convert a large common factor into a varying modulus with small residual tests, not to discard the actual root.

## 1. Interface and two easy ranges

Use REFRESH §§1–4, in particular `L=log p, w=log L, X=p^.05`, step `i≥2`, preceding and next banks `D,E`, previous key f, `g|D`, `F_g(c)=c²+4pg`. We write `n=⌈w^.1⌉` for moment order and `T_i=wδ_i²` for the step budget. The arguments also apply at fixed length with SMOOTH (1)–(5), `T_i=w^{α_i}`, using the good-profile test of REFRESH §3 (see below). In either case `w^.98≤T_{i−1}=o(T_i)`, `T_i=o(wδ_i)`. All comparisons at growing length are uniform in the indicated steps.

Actual tags `(P,s)` at `(c,q)` have `b∈V_{i−1}`, `D|b`, `c∈V_i`, `E|c`, `Pq=4bs−1 | F_g(c)`, q prime `p^{.05+o(1)}`, `S/2<s≤S`, `ω(s)≤w^.7`; P has the quota j in each medium block and one prime in each band. At a direct level `0<k<p, k≡3 mod 4`, set `x=(p+k)/4`. In a lift `G|x, k|T+4Gu²` for `T=1` or p, credit and debt are `Gd,u/d` with `d=(u,x/G)`. Here use `A₀=bs, T=p, G=g, u=(A₀/g)c, k=(p+4gu²)/(4A₀−1)`. It is integral by `4A₀≡1 mod 4A₀−1`, and `x=A₀ V` with `(4A₀−1)V=p+(A₀/g)c²`, `(V,c)=1`. Thus credit `bs` covers b and debt is `c<b`; earlier credit can be released. The direct-level and unrestricted-minimum checks are REFRESH (2) via [z129 CHARGE](../z129/CHARGE.md) §3 (`gu²≤p^{.2+o(1)}`, `x/k≤p^{.05+o(1)}`, `k≥p^{.95−o(1)}`). This arithmetic uses the actual intervals **before** the upper-bound enlargements below.

In original (B), write `R=lcm P_a, Q≍X_{i−1}S/P_a`, `Λ(W)=∏_{l|W}ρ_g(l)/l` with `ρ_g(l)` the root count modulo l. For q tested in a unit class modulo K, `M(R)=XΛ(R)/(E L φ(K))`. Counting c first by CRT and the `O(1)` giant factors of `F_g(c)` gives `H(R)≪M(R)L φ(K)`; counting q first by BT gives `H(R)≪M(R)(1+ERQ/X)`. These suffice separately if `K≤exp(.5 w^1.05)` or `RQ/X≤exp(.5 w^1.05)` since `E=L^{o(1)}`. We do **not** assume either inequality in what follows.

## 2. Compress the crowd, not individual labels

Call the last `⌈9w^.98/(hw)⌉` medium blocks high, where `h=(1−w^−.02)/n`. Write `P=H B` with H the product there, B the remaining medium product **including also** the band part. Put

    Z = exp(L exp(−8w^.98)),     Y = exp(L exp(−2w^.98)).

Even the last block alone consists of primes `>Y`, by SMOOTH (5). The low medium primes have logs `≤L exp(−10w^.98)`; the bands are below this cutoff too. Any product of `O(w²)` such factors is smaller than `Z^.01` eventually. All H are `p^{o(1)}`.

For an incoming profile t write `I=I(t)=∑ h𝒟(t_v)` as in SMOOTH §2; for the chosen output profile u write `I′=I(u)`. We use

    w I_high(t) ≪ T_{i−1},       w I_high(u) ≪ T_i,                 (1)

where the subscript restricts the sum. At launch this follows from `I−Δ≪w^−.02` and the maximizing-prefix identity MESH §5: on the prefix use `𝒟(a+y)≪1+𝒟(y)` uniformly for `a∈[.5,2]`, and off it use the identity directly. Later it follows from `w∑h𝒟(u_v−a)≤.001T_i` in REFRESH §3 and the same elementary inequality. For fixed r one can use this latter good-profile test in place of QUADRATIC (4)–(5): the proof of REFRESH (6)–(7) works with `k_*=⌊(σ_i T_i)^{1/2}⌋`, since `σ_i=o(k_*)`, `k_*=o(T_i)`, `k_* log w=o(w^.99)` for fixed r, and QUADRATIC (A) permits that order. This does require the single-tag hypothesis, not (B).

At fixed c,q there are `≤exp(O(T_i))` possible H by (1), since `x≪1+𝒟(x)` bounds the total high hits of `F_g(c)` by `O(T_i)`. Group the incoming tags by H. The passage to one cell thus costs `exp(O(T_i))` in multiplicity, within the step budget. Inside a cell write

    m=qH,         B_a m=4b_a s_a−1,        W=lcm B_a,
    M<m≤2M,       M≍X_{i−1} S/B_a,        Wm|F_g(c).                 (2)

For a fixed B there are only boundedly many dyads, and m uniquely determines q as its largest prime factor. The B's are comparable. The progression conditions `B_a m≡−1 mod 4Ds_a` are compatible and all B's agree modulo D. The **low** incoming tests are hits of

    (B_a m+1)²+64pf s_a²                                               (3)

at low medium primes. Here m is a unit. Apply QUADRATIC §3's positive expansion on just these blocks, in the m-coordinate. Its sum of coefficients weighted by `1/φ(K)` over unit classes `m≡v mod K`, including `k₀=4D lcm s_a`, is at most

    exp(−nwI+O(n T_{i−1}))/φ(k₀).                                    (4)

Indeed the low marks cost the low part of I up to `O(n w^.6)` in log; (1) absorbs the omitted part. The nonconstant polynomials for distinct `(B_a,s_a)` have distinct complex-root pairs; at primes dividing B the constant is nonzero by the omissions in SMOOTH §2. The same exceptional resultant and truncation estimates as there in QUADRATIC apply. In particular `K,EW≤Z`, even with `100nw` marks. If choosing only c with no medium prime shared between `F_f(b)` and `F_g(c)`, every surviving class has `(K,W)=1` after omitting terms with a marked prime in W. Otherwise allow shared primes. The implications here do not rely on that extra choice.

A sufficient replacement for (B) is the following. Retain the actual form `m=qH` in (2), allowing **all** such m with the high quota, `(m,W)=1`. For the indicated dyads and classes let

    J(W)=∑_{M<m≤2M, m≡v (K)} #{0<c≤2X : E|c, m W|F_g(c)}.

Require, with `ω(W)≤100w+n⌈w^.3⌉`,

    J(W) ≤ exp(w^1.05) X Λ(W)/(E φ(K)).                             (B₀)

Here and only in this test m ranges over the just specified set, including the coprimality. There is no `1/L` needed on the right. Even the stronger version allowing **all integers** m coprime to W would suffice. These are not assertions about prime m. In contrast to an arbitrary list of comparable P's, the common H can now supply a free large factor, of size far above **both** the residual lcm and K.

## 3. Multiplicity transfer

Write `C(c,m)` for the number of actual tags in a cell with c of profile u and incoming profile t, irrespective of past arrivals. Assuming (B₀),

    ∑_{c,m} (C(c,m))_n exp(−nw I′)
      ≤ X/(E D^n) exp(−nw I+O(n(T_{i−1}+w^.96))).                   (5)

For n distinct tags in a cell, W's low profile y satisfies `a≤y_v≤u_v`; retain this restriction and drop all other c restrictions apart from (B₀). The coefficient bound (4) and (B₀) apply. The multiplier sum of `1/φ(k₀)` is `≤exp(O(n w^.7 log w))` by QUADRATIC §5. For the product sum with weight `Λ(W)` use QUADRATIC §5 (7) before multiplying by its penalty, now on the **prefix** of low blocks. Band partitions still cost `exp(o(w))`; the ratio congruences, pivot intervals and factorial costs are unchanged. The tail spaces now stop at the end of the prefix. Thus this sum is bounded by

    exp(O(w)) max(1, exp(nw(Δ_low(y)+h)) φ(D)^{−n}),
    Δ_low(y)=max_{low prefixes} ∑ h[H_a(y_v)−1] ≤ I′.

The inequality uses monotonicity of 𝒟 above 1 and `H_a(z)−1≤𝒟(z)`. Since `I′>.3`, `log D=o(w)` and `nwh=O(w)`, the penalty in (5) absorbs the maximum, leaving `D^{−n} exp(O(w))`. Summing the `exp(o(w))` profiles proves (5).

At each c there are `exp(O(T_i))` cells including the `O(1)` possible q. Use the actual tuple supply after the one-label deletion, REFRESH (11) up to the profile pigeonhole cost. If at least half the tuples have `C<2n`, divide by `2n exp(O(T_i))` and use REFRESH (12). Otherwise apply Hölder on the cells with `C^n≤2^n(C)_n` and (5), dividing the resulting cell count by `exp(O(T_i))`. This gives at least

    (X_i/E) exp(−wI′−O(T_i))

**distinct c**. Indeed the `D^n` cancels as in REFRESH §4, `w/n≪T_i`, `B_i≤T_i`, `σ_i=o(T_i)`. The implied constant in the new deficit can be taken fixed, larger than in REFRESH (8): the old one enters only through `(C₁+2)T_{i−1}=o(σ_i)`. Thus this substitution is compatible also with its cuts and growing r, conditional as in §0.

## 4. A list bound on the unmodified labels

Take a prime l of H from the last block and put `d=m/l`. Overcount by all such choices. The two dyads `D₀<d≤2D₀, U<l≤2U` have `D₀U≍M`, `D₀=p^{.05+o(1)}`, `Y/2≤U≤exp(L exp(−w^.98))`. Put `A=EW`; we have `2X≤dAU` eventually since `W≥B_a` and `S X_{i−1}/X=L^{log 2+o(1)}`. The c-classes tested modulo A are y with `E|y, W|F_g(y)`. At a given d use the actual roots `z²≡−4pg mod d`.

**List lemma.** For each base dyad, g and p there are lists `𝔈_d⊂ℤ/d`, defined using roots modulo l but **not** using the roots modulo d, with

    ∑_d |𝔈_d| ≤ D₀ exp(O(L exp(−6w^.98))).                           (6)

Here d runs over `q H/l` as above, over all eligible l; count each d once. For `z∉𝔈_d`, uniformly in `A,K≤Z`, classes `y mod A, v mod K`, `(d,A K)=1`, and the l-dyads above with `2X≤d A U`, one has

    ∑_{l} #{0<c≤2X : c≡z (d), c≡y (A), l|F_g(c)}
      = ∑_{l} 2X ρ_g(l)/(d A l) + O(U Z^−110),                        (7)

summing primes l in the dyad and last block with `l∤d`, `d l≡v mod K`, optionally in an initial segment. No q-root is replaced by a uniform digit.

**Proof.** Apply RECIP §2 with its q replaced by d, auxiliary prime m by l, T by Z. We give the changes for composite d. The CRT phase at nonzero frequency `1≤j≤Z^260` is

    e_d(j z overline{A l}) e_A(j y overline{d l}) e_l(j r overline{d A})

for `r²≡−4pg mod l`, `e_t(x)=exp(2πi x/t)`. Sum over r with the l-mask; the last two factors give coefficients of absolute value ≤2. Take `k=⌈log D₀/log U⌉`. Orthogonality over all z mod d in the `2k`-th absolute moment enforces `d|j N`, where N is the numerator of the signed sum of the `2k` reciprocals of l after clearing distinct primes. Only tuples with `l∤d` enter. A zero N requires identical prime multisets by `k<U`; charge `k!(2U)^k` tuples at each d. Otherwise `0<|j N|≤Z^260·2k(2U)^{2k}` has log `O(L)`. It has `O(1)` possible prime factors q at the required scale, and at most `O(L)` distinct primes in all. Hence there are at most `exp(O(w²))` possible d dividing it: besides q, d has only `O(w)` prime factors and is squarefree. **No invertibility of j at d is required.**

Consequently RECIP (6) for the moment holds here with an additional `exp(O(w²))` in the off-diagonal term. The same binary-prefix argument costs `(C log(2U))^{2k}`. Use the same list threshold `U Z^−260` and union over `≤Z^{265}` parameter choices per dyad. As `U^k≥D₀` and `k≪exp(2w^.98)`, the log cost beyond `log D₀` is

    O(w²+k(log Z+log(2k)+log log(3U))) = O(L exp(−6w^.98)).

This absorbs also `O(L)` dyads. It gives (6); rounding the monotone lengths `2X/(d A l)` on the mesh of RECIP §2 and applying Erdős–Turán to the prefixes gives (7). The zero-length boundary is harmless with the half-open interval `(0,2X/(d A l)]`. ∎

**Remaining sufficient test (open).** On each such base dyad, for the sets defined in this proof, require

    #{d : ∃z∈𝔈_d, d|F_g(z)} ≤ D₀ Z^−120.                            (RL₀)

This would give (B₀). Indeed `ρ_g(d)≤2^{O(w)}`, and there are `WΛ(W)` classes y. For d meeting a list at an actual root, in (7) count at most `2` c per l per z,y by the interval length. Thus the total error from these d and (7), over the dyads and roots, is `≪X Z^−100` by `D₀ U≍M≪XL`, the bound on `ω(W)`, and `O(L²)` dyad pairs. This is negligible at nonzero density since `A,K≤Z`. For the main term in (7), even the elementary progression count on l gives `∑_l ρ_g(l)/l≪1/φ(K)` since `U≫Z`. Summing over d and dyads thus costs `exp(O(w)) X Λ(W)/(E φ(K))`, fitting (B₀).

This proof only confines the exceptions. The bound (6) can be much larger than the **entire** number of actual roots. The sparsity is among all translations, not among roots of a fixed discriminant. I cannot infer (RL₀) from (6).

## 5. When only sparse landings have a lower-tail hypothesis

There is a way to dispense with the output half of (1) **before** applying the crowded argument. It recovers that estimate **after** it. All the measures in this section are of actual records as in MOMENT (1). We give two versions of the handoff:

* Use (B₀) as stated (or (RL₀)), and MOMENT (S−) widened to the sparse cutoff `R_*=exp(w^.98(log w)²)`. In the growing schedule this is a larger sparse range than the `log R_*=O(T_i)` of MOMENT §2 at early steps. The only size comparison needed for the sparse deletion is `log R_*=o(wδ_i)`.
* Keep MOMENT (S−) at its original cutoffs, `log R_*≥w^.97`, `log R_*=O(T_i)`. Use (B₀) with a shorter high suffix of `⌈w^.96/(hw)⌉` blocks, and replace Z,Y throughout by

      Z′=exp(L exp(−w^.98−.5 w^.96)),  Y′=exp(L exp(−w^.98−2w^.9)).

  Indeed the last block starts above `Y′`, and every `O(w²)`-factor low product lies below `(Z′)^.01`. Again (RL₀), with this Z′, suffices: in (6) the new list size is `D₀ exp(O(L exp(−.4 w^.96)))` by the same `k log Z′` estimate.

For **either**, (B₀) is needed only for n tags whose low-medium incidence rows are affinely independent over **every** prime field of characteristic dividing `φ(D)` (over the reals if `φ(D)=1`); one can also require the same band part. Nothing about such rank is assumed of single tags. Do not mix the two choices of test ranges and conclusions on the lists.

**Extracting rank.** Start with the actual supply MOMENT (4) and its §3 deletions. Thus u is retained and at fixed `(c,q)` the band choices cost `exp(O(w^.3 log w))`. We can omit the tags there with more than `⌈w²⌉` distinct prime factors through L in `Pq+1`, at cost `O(X L^−20)` individual records by the same §3 estimate. Drop the whole pair if at least half the tags are of this kind, still at that order. On the other pairs there are `≤exp(O(w^.7 log w))` s per P,q by `ω(s)≤w^.7` and `s|Pq+1`. The sparse loss is negligible just as in MOMENT §5: (S−) permits keeping only `N(c)≥(1−η)w−wδ_i/2` on that part, and then `I(u)≥I₀+.30δ_i` by the tangent bound, so even `O(R_*)` records per c there have negligible total count by CRT. Nothing in that argument needs the new profile to be good on the crowded part.

Pigeonhole a single retained u, at cost `exp(o(σ_i))`. At c let `A(u)` be the product over high blocks of `binom(hw u_v,j)`, an upper bound on the number of suffixes H. Without (1) on u we still have

    log A(u) ≪ w^.98 log w   (second option: ≪w^.96 log w),
    log A(u) ≤ .5 w I_high(u)+O(w^.98).                              (8)

The crude estimates follow by the number of mandatory high primes and the `100w` cutoff. For the last estimate use `H_a(z)≤z log 2≤.5𝒟(z)+C` on `z≥a`, by growth of 𝒟. At a surviving crowded pair the number of tags counted **without** its exceptional s's above is still at least `R_*/2` (we count the entire available family, not only forward selections). Thus some H-cell has at least this number divided by `A(u)`, exceeding `exp(2w^.9)` eventually. If `K(c,q)` denotes the original record count as in MOMENT, some H-cell has at least `K(c,q)/(2A(u))` of the nonexceptional tags.

Within any cell with `C_*≥exp(2w^.9)` such tags, fix a most popular band part, keeping at least `C_* exp(−O(w^.3 log w))` tags. Choose n ordered tags greedily. After any previous choices exclude the affine span of their low-medium rows over each of the indicated fields. In each field at most `2^n` binary rows lie in this span: projection on a suitable set of at most n coordinates is injective there. At most `O(1+log D)` fields occur; fixing the row and band part fixes P. The s bound therefore leaves at least half of the same-band family available at every draw. Each cell has at least `C_*^n exp(−O(n w^.3 log w))` such ordered tuples. No conditional probability on earlier history is used in this extraction.

**Cost and reset.** Apply (4) and (B₀) to these full-rank tuples. Use only incoming (1), justified inductively below. In the matrix argument in §3 the minimum projected rank is now exactly `n−1`. Thus the product bound is

    exp(O(w)) exp(nw(Δ_low(u)+h)) φ(D)^{−(n−1)},

**without** a maximum with 1. In detail the prefix variable contribution is bounded by `(n−1)w(Δ_low(y)+h)`, and its unit assignment fraction by `φ(D)^{−(n−1)}`. Also `Δ_low(y)≤Δ_low(u)` since `H_a` is increasing above a. The one spare `φ(D)` costs `exp(o(w))`. This proves (5) with `I′` replaced by `Δ_low(u)` for the count of full-rank tuples. In particular at small Δ there is no `log D` floor on the exponent. The same implication would follow by a suitably modified actual-integer small-Δ deletion as in MOMENT §3; the rank restriction here additionally **narrows the raw root tests**.

On the selected profile, it follows that the sum of `K(c,q)^n` over surviving crowded pairs is bounded by

    X/(E D^n) exp(nw(Δ_low(u)−I) + n log A(u) + O(n(T_{i−1}+w^.96))).

Indeed use the largest cell above at each pair and note that `(c,m)` determines `(c,q,H)` on the original labels. Hölder against MOMENT (4) gives at least

    (X_i/E) exp(−w Δ_low(u)−log A(u)−O(T_i))

reached c, since `log A(u)≪w` and q multiplicity is bounded. Comparing with the actual CRT count on u forces

    w(I(u)−Δ_low(u)) ≤ log A(u)+O(T_i).

Now `I(u)−Δ_low(u)≥I_high(u)`; hence (8) gives `w I_high(u)=O(T_i)` and `log A(u)=O(T_i)`. This establishes (1) for the next input. Its constant can be fixed independently of i: the previous one only enters (4) with `T_{i−1}=o(T_i)`. We also obtain `w(I(u)−Δ(u))≪T_i`, so the same maximizing-prefix comparison as MOMENT §5 gives `I(u)≤I₀+O(δ_i)`. The support lower bound now resets the invariant, starting with MESH at launch. This is the claimed alternative conditional handoff. ∎

## 6. Thin the supply, not the raw root estimate

MOMENT `b5074d9cb` §6 uses **one** (RL₀) to charge both the sparse and the crowded cost. Here is a quantitative weakening, using that proof at the original 9-block-width constant of §2 here and the widened sparse cutoff in §5. In this section choose l to be the **largest** prime of H; it is in the last block. Hence `m=qH` determines both l and `d=m/l`. Any restriction on d applies to entire cells, before seeing c, and at fixed d the additional restriction that l exceed every other high prime is an interval condition in (7).

Call d bad if **any** of its actual roots lies in the list (6), and let `ℬ_g` be the set of such d among all actual possible `d=q(H/l)` at this step, using the quota on the remaining high primes. It is harmless to use every `q∈[p^.049,p^.051]` and every such product with one fewer prime in the last block. Use disjoint ordinary dyads for d, and lists for g simultaneous in all the other tests as in §4. Assume at this p, uniformly in the steps and g, for sufficiently large fixed C,

    ∑_{d∈ℬ_g} 1/d ≤ exp(−C T_{i−1}).                                (RL₁)

In particular `≤D₀ L^−1 exp(−2C T_{i−1})` bad d per dyad suffices by `O(L)` dyads. This is a relative `L^{−o(1)}` allowance compared with `D₀/L`, **not** a statement that `D₀/L` candidates exist or are typical in any dyad. Even (RL₁) is open. It is much less demanding numerically than (RL₀), which certainly implies it. The comparison here uses only the actual p.

**Conditional claim.** In MOMENT §6 one may use (RL₁) in place of (RL₀), at either schedule. We do not obtain its full unpruned raw estimate (5) or our full (B₀) this way. The estimates hold as needed on the **retained** cells.

**Forward normalization.** Write `X₋=X_{i−1}`. In REFRESH (10) (or SMOOTH (8) with QUADRATIC's multiplier cut), the exponent `−B_i−O(σ_i)` can be kept as `−B_i−σ_i−O(w^.98)`. Indeed in the proof there, `S m̄=(2^{d_{i−1}}/E) exp(−B_i−σ_i+O(w^.98))≥exp(.65d_{i−1})` eventually. On the lower-sieve set `∑I_s≫S/log S`, Chebyshev on each of the two centered sums at a sufficiently small fixed multiple of `S m̄/log S` gives the stated exception budget (9) in REFRESH: the variance is `≪π S m̄ w^{O(1)}+O(L^−40)`, `π≤exp(−wI+O(w^.6))`, `d_{i−1}≫σ_i` with ratio tending to infinity. The multiplier on a successful offer is `O(w²)`. Thus only a factor `w^{O(1)}` was spent on the pre-spacing lower bound. The spacing deletion on this profile costs `π S m̄ exp(O(w^.98)−Ω(σ_i log w))+O(L^−60)` in expected failed offers, still within the same exception budget at half this lower bound. This uses exactly the forward mean, variance and spacing inputs in §0, not independence on an arriving set.

Thus after any allowed parent and list cuts and **one c per retained offer**, then pigeonholing g, one has at least

    X₋/(DE) exp(−wI−B_i−σ_i−O(T_{i−1}))                              (9)

records, by the incoming invariant and `w^.98≤T_{i−1}`. Keeping `X₋` in both (9) and the upper bound below avoids an extra comparison at growing i. The forward list is the one supplied in the construction, before the cuts.

**Bad-cell upper bound.** For any fixed g and incoming profile as in MOMENT §6, the number of these selected records in bad cells is at most

    X₋/(DE) exp(−wI−B_i−σ_i+O(T_{i−1})) ∑_{d∈ℬ_g} 1/d.               (10)

Only here use the selection of **one** c: discard its root condition entirely while keeping that B splits. For fixed `d,B,s`, sum over primes `l≍X₋ S/(d B)`, `l>Y`. Impose `B d l≡−1 mod 4Ds` and the low tests on the incoming b. The single-row version of (4) applies to these l: d is a unit modulo every K, so divide the m-class by d. By BT in `O(1)` dyads, summing the weights gives at most

    ≪ X₋ S/(d B L φ(4Ds)) exp(−wI+O(T_{i−1})).

Indeed `log l≥L exp(−2w^.98)`, `K≤Z`, and the loss `exp(O(w^.98))` from the prime density fits. There is no assumption about the root modulo l. Summing s costs `≪w^{O(1)}/D` in the totient term. Further,

    ∑_{B split} 1/B ≤ 2^{−J} L exp(−B_i+O(w^.98)).

Use the block factorials of SMOOTH (17) on the low blocks only; removing high blocks changes that log bound by `O(w^.98)`, and `BΛ(B)=2^{J+O(w^.98)}` for split B. The bands are as there. Now `S=2^J exp(−σ_i)/E` proves (10). This is an upper bound **before** any division by the sparse or crowded multiplicities, with no factor for counting every possible c at a label. Thus (RL₁) makes (10) negligible in (9). The implied constants can be fixed uniformly: the population and high-profile constants carried from the previous step are reset as in §5 and MOMENT §6, independently of C once the deletion costs at most half the supply. Choose C large after these constants.

**Inverse estimates after pruning.** In all enlarged upper counts keep only `d∉ℬ_g`. Then in MOMENT §6.1 (5), using (7), the m-sum has exactly this restriction and remains identical for all low extra products. One applies Bonferroni to this restricted population, **not** by summing absolute bad-cell errors over the extra products. The final BT upper bound there drops the restriction by positivity. This gives the sparse negative tilt on the pruned population; that proof even permits all multiplicities in the tilt. For (B₀) likewise there is no exceptional d error, so the restricted upper estimate follows by §4. Classify sparse and crowded using the remaining cells only, counting all tags within them. The deletions and the small-sparse contribution under the tilt in MOMENT §§3,5–6 are still negligible in (9), since `log(X/X₋)=o(σ_i)` and `T_{i−1}=o(σ_i)`. The comparison (8) and the full-rank argument in §5 now apply. Equivalently use MOMENT §6.2 with this same m restriction in the low-prefix moment. This proves the claimed joint substitution. ∎

**Remaining gap.** The proof of (6) saves nearly all translations, but there can still be `exp(O(L exp(−6w^.98)))` listed per d on average against only `2^{O(w)}` actual roots. It gives no corresponding bound at these latter residues. In particular (10) identifies the tolerable **arithmetic** exception weight, not a way to bound it under (6).

## 7. A simultaneous exceptional-root test

Keep the original suffix of §2 here and the low tests of MOMENT §6. The reciprocal argument need not use a **prime** moving factor. In particular one may retain the original **prime q alone** as base modulus and move the entire composite high part, or choose either side of a split adaptively. We give the simultaneous form.

**Composite-anchor lists.** Take any subproduct V of the high part H such that `H/V` contains at least one last-block prime. Use

    m=qH=d′ a′,      d′=qV,       a′=H/V,

with the prescribed per-block quotas of H, `d′,a′` coprime. In a base dyad of length `D′` as in §4 let `d′` range over all such values; its largest prime determines q and hence its partial quotas. For this `d′` use the complementary quotas on `a′`. Restrict `U<a′≤2U`, `Y/2≤U≤exp(O(w L exp(−w^.98)))`. For fixed g there are simultaneous lists `ℱ_{d′}` as in (6) with `D′` replacing `D₀`. For `z∉ℱ_{d′}`, the conclusion (7) holds with `d′` replacing d and `a′` replacing l, summing over these entire products with `(a′,d′)=1`, `d′a′≡v mod K`, optionally in an initial segment. The root count in the main term is `ρ_g(a′)`. We use the same domain `2X≤d′ A U`, `A,K≤Z`, `(d′,AK)=1`. We may and do take ℱ equal to the original §4 lists on the shape in which only one last-block prime remains. The construction uses the roots on the **moving factors**, not the roots on the base.

**Proof.** Each coefficient before the additive character in z now has absolute value `≤exp(O(w))` by CRT at `a′`. Use `k=⌈log D′/log U⌉` and the proof of (6); raising to `2k` thus costs `exp(O(kw))`. The nonzero-numerator argument is unchanged with `a′` in place of l, by clearing the union of their prime factors. For a rational zero, a prime occurring in exactly one of the `2k` products is impossible: reduce the cleared relation modulo that prime. Hence the union product is at most `(2U)^k`. Each possible integer union product has at most `O(kw)` prime factors for the tuples under consideration; to specify the tuple from it, each of `O(kw)` prime positions has `O(kw)` options. Thus the rational diagonal costs at most

    (2U)^k exp(O(kw log(2kw)))

per modulus **before** orthogonality and coefficient factors. This estimate does not require the two multisets to agree. The additional logarithmic costs are absorbed in `O(L exp(−6w^.98))` as `k≪exp(2w^.98)`. All masks and quotas in this argument may depend on `d′` but not on z. The mesh and Fourier cutoff errors in §4 can likewise absorb `exp(O(w))`. This proves the assertions. ∎

**Compatibility test.** For the largest prime l of H put `H′=H/l`, `d=qH′` as in §6, and form

    ℱ∩_d = {z mod d : z mod (qV) ∈ ℱ_{qV} for every V|H′}.

These are conditions on **one and the same** residue. Restrict to split d and put d in `ℬ∩_g` precisely if `ℱ∩_d` contains some root of `F_g` mod d. In place of (RL₁) it suffices to have

    ∑_{d∈ℬ∩_g} 1/d ≤ exp(−C T_{i−1}).                               (RL∩)

The intersection uses `2^{ω(H′)}` projections including V=1 and V=H′; it is contained in the original ℰ-list at d. No statistical independence of these projections is claimed.

Indeed remove these d by (10), counting one c per offer. Every remaining selected record has **some** V with `c mod qV` outside the corresponding list. For all inverse comparisons count the union of these good events. In bounding a positive observation from above one may sum over all such decompositions before doing anything signed. In particular this works for the one-tag negative exponential, which is positive, and for **each** n-tag test at fixed c and m (all B's share this m and c). There is no need to specify a different V for each tag. The split in this upper sum no longer has to identify the largest prime; allow all `V|H` with at least one last-block prime left. It depends only on the common m.

For each base `d′` and its admissible root z, keep its complementary quotas in (7) and the restriction on `m=d′a′` by differences of prefixes. In MOMENT §6.1 (5) the new main-term sum is over `q,H,V`, with `ρ_g(qH)` replaced at this decomposition by

    #{z mod qV : qV|F_g(z), z∉ℱ_{qV}} · ρ_g(H/V) ≤ ρ_g(qH).

It is still identical for every low extra product U of that expansion (not the dyad variable U here). Thus the signed avoidance calculation is unchanged. For the errors there are `O(L²)` dyad pairs; count the bases as integers, one cofactor quota per base, at most `exp(O(w))` roots each. This gives the same `O(X Z^−100)` by the proof of §4. In the main-term upper bound `≤2^{ω(H)}=exp(O(w^.98))` decompositions per m cost `exp(o(T_i))`, acceptable in the sparse estimate. The same count is acceptable in the crowded estimate **once** per common m. There the bound on the main term follows for example by BT in q at fixed H as in MOMENT §6.1, with `∑_H Λ(H)≤exp(O(w^.98))` by the high-block factorials. Apply the positive pressure argument and compare support as in §§5–6. This proves sufficiency of (RL∩).

As a special alternative it suffices that the prime-base bad q alone have reciprocal mass `≤exp(−C′ T_{i−1})` with sufficiently large fixed `C′`: sum `1/H′` over the high split quotas at cost `exp(O(w^.98))`. If the constructor chooses c after the cuts, one can instead mark d only when **every** actual root there lies in `ℱ∩_d`, by MOMENT `1caa8dd6e` §7.3. Indeed fix a root outside the intersection; the remaining low signs have expected grid count `≍exp(σ_i) (X_i/X₋) 2^{-O(w^.98)}≥exp(.9σ_i)` in the arc, and the same exceptional-progression deletion there applies uniformly in the translate. The upper sum over nonlisted residues above still contains the selected record. This version does not allow adversarial c.

**Assessment.** This does not yet turn list sparsity into an arithmetic saving: the projected tests are related by CRT, and even with many base choices a compatible residue need not be excluded by cardinality. The unproved input concerns simultaneous exceptional locations of roots of the fixed `c²+4pg`. No control of a last tied divisor or of a chain to debt one follows.
