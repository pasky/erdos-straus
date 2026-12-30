# CROWD — a large common factor already inside the labels

## §0

Result: Grouping crowds by a common high-block suffix and extracting full-rank tuples lets one **open** test of simultaneous exceptional-root membership suffice for both inverse steps on the original labels (§7).

Label: CONDITIONAL for all iteration handoffs. The inherited forward inputs are [z132 SMOOTH](../z132/SMOOTH.md) §§1–4,7 and [REFRESH](REFRESH.md) §§1–2,4 (forward bullets, cuts and lock), including [INTERSECT](../z131/INTERSECT.md) (9), [SIDESTEP](../z131/SIDESTEP.md) (4), the z131 adaptations of Hughes arXiv:2612.15815v1 and Dirichlet GRH as there (unrefereed). Pins: z131–132 at `64dabdfcc`, REFRESH at `d1473cfc5`, [RECIP](RECIP.md) §2 at `911640503`, [MOMENT](MOMENT.md) §§1–6 at `b5074d9cb` unless specified otherwise. No independent audit of the inherited inputs.

* §§1–4: PROVED (list lemma (6)–(7), (RL₀) ⇒ (B₀), and (B₀) plus (1) on the indicated good profiles ⇒ (5)), relative to [z132 QUADRATIC](../z132/QUADRATIC.md) §§2–3,5, SMOOTH §§2–3, [z131 MESH](../z131/MESH.md) §§3–5, RECIP §2, Fourier orthogonality, divisor estimates, CRT, Mertens, Brun–Titchmarsh (BT) and Erdős–Turán. The distinct-c bound at the end of §3 additionally needs the supply, deletion and reserve of REFRESH (6), (11)–(12): CONDITIONAL on the forward inputs, (B₀) or (RL₀), and the open single-tag (A′) (fixed length: QUADRATIC (A)).
* §5: (S−) plus (B₀) restricted to full-rank tuples gives the reset and (1) a posteriori, PROVED relative to MOMENT §§1–3,5, SMOOTH §3 and §§2–3 here. Handoff CONDITIONAL on these open tests and the forward inputs, **not** on (A′); see §5 for the alternative (RL₀) and its ranges.
* §§6–7: PROVED composite-anchor list lemma, relative to the §4 methods. Joint handoff CONDITIONAL on the forward inputs, MOMENT §§1–6 with (RL₁), (RL∩) or its prime-base alternative (RL_q) replacing (RL₀), all **open**. No separate one-tag assumption.

Scope: At one sufficiently large prescribed hard prime, in the unmodified label populations. A replacement for the **use** of (B), not a deduction of its pointwise upper bound for every original tag list. Not a new supply theorem, no payment or ES. No numerical onset or priority claim. The optional every-root version in §7 requires constructor-chosen c, unlike the adversarial choice in REFRESH §1, and is also conditional on the root-constrained spacing and grid-exception transfer of MOMENT `1caa8dd6e` §7.3 (not verified here).

Review: Internal hostile cross-lab Opus, all **ACCEPT-WITH-FIXES** (links resolve on integration).
* [A](../../data/z133/xreview/REVIEW_CROWD_OPUS.md) `a4bc8b252`: §§0–4 at `c4ee8cc52`, including scales, low-prefix pivots, list size and transfer; replayed lift identities, orthogonality and prime diagonals. Inherited forward estimates and resultant details taken at interface.
* [B](../../data/z133/xreview/REVIEW_CROWD_OPUSB.md) `83b69eca7`: §5 and changed §0 at `36c72072c`, MOMENT `c35893769` and interface to `b5074d9cb`; entropy, affine spans and assignment fractions replayed. Relied on A for §§1–4; did not audit MOMENT §6's proof.
* [C](../../data/z133/xreview/REVIEW_CROWD_OPUSC.md) `04a9a4900`: §§6–7 and changed §0 at `9ff965f4b` (includes `f3b1a1c2e`), checking normalization, pruning, composite-list structure and projection tests against MOMENT `b5074d9cb` §6 and `1caa8dd6e` §7. Replayed composite CRT and rational zeros; downstream deletions spot-checked, not the full composite size bound or optional root-constrained grid transfer.
* No independent reproof of the inherited analytic stack, proof of avoidance or priority check. Post-review fixes not re-audited.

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

Use REFRESH §§1–4, in particular `L=log p, w=log L, X=p^.05`, step `i≥2`, preceding and next banks `D,E`, previous key f, `g|D`, `F_g(c)=c²+4pg`. We write `n=⌈w^.1⌉` for the moment order (also the number of blocks N in SMOOTH) and `T_i=wδ_i²` for the step budget. The arguments also apply at fixed length with SMOOTH (1)–(5), `T_i=w^{α_i}`, using the good-profile test of REFRESH §3 (see below). In either case `w^.98≤T_{i−1}=o(T_i)`, `T_i=o(wδ_i)`. All comparisons at growing length are uniform in the indicated steps.

Actual tags `(P,s)` at `(c,q)` have `b∈V_{i−1}`, `D|b`, `c∈V_i`, `E|c`, `Pq=4bs−1 | F_g(c)`, q prime `p^{.05+o(1)}`, `S/2<s≤S`, `ω(s)≤w^.7`; P has the quota j in each medium block and one prime in each band. At a direct level `0<k<p, k≡3 mod 4`, set `x=(p+k)/4`. In a lift `G|x, k|T+4Gu²` for `T=1` or p, credit and debt are `Gd,u/d` with `d=(u,x/G)`. Here use `A₀=bs, T=p, G=g, u=(A₀/g)c, k=(p+4gu²)/(4A₀−1)`. It is integral by `4A₀≡1 mod 4A₀−1`, and `x=A₀ V` with `(4A₀−1)V=p+(A₀/g)c²`, `(V,c)=1`. Thus credit `bs` covers b and debt is `c<b`; earlier credit can be released. The direct-level and unrestricted-minimum checks are REFRESH (2) via [z129 CHARGE](../z129/CHARGE.md) §3 (`gu²≤p^{.2+o(1)}`, `x/k≤p^{.05+o(1)}`, `k≥p^{.95−o(1)}`). This arithmetic uses the actual intervals **before** the upper-bound enlargements below.

In QUADRATIC (B), write `R=lcm P_a, Q≍X_{i−1}S/P_a`, `Λ(W)=∏_{l|W}ρ_g(l)/l` with `ρ_g(l)` the root count modulo l. For q tested in a unit class modulo K let `H_old(R)` be QUADRATIC §1's count and `M_old(R)=XΛ(R)/(E L φ(K))`. Counting c first by CRT and the `O(1)` giant factors of `F_g(c)` gives `H_old(R)≪M_old(R)L φ(K)`; counting q first by BT gives `H_old(R)≪M_old(R)(1+ERQ/X)`. These suffice separately if `K≤exp(.5 w^1.05)` or `RQ/X≤exp(.5 w^1.05)` since `E=L^{o(1)}`. We do **not** assume either inequality in what follows.

## 2. Compress the crowd, not individual labels

Call the last `⌈9w^.98/(hw)⌉` medium blocks high, where `h=(1−w^−.02)/n`. Write `P=Π Ψ` with Π the product there, Ψ the remaining medium product **including also** the band part. These are H and B of the review pins (H and B₀ in MOMENT §6); the entropy cost remains `B_i` and the hypothesis label is (B₀). Put

    Z = exp(L exp(−8w^.98)),     Y = exp(L exp(−2w^.98)).

Even the last block alone consists of primes `>Y`, by SMOOTH (5). The low medium primes have logs `≤L exp(−10w^.98)`; the bands are below this cutoff too. Any product of `O(w²)` such factors is smaller than `Z^.01` eventually. All Π are `p^{o(1)}`.

For an incoming profile t write `I=I(t)=∑ h𝒟(t_v)` as in SMOOTH §2; for the chosen output profile u write `I′=I(u)`. We use

    w I_high(t) ≪ T_{i−1},       w I_high(u) ≪ T_i,                 (1)

where the subscript restricts the sum. At launch this follows from `I−Δ≪w^−.02` and the maximizing-prefix identity MESH §5: on the prefix use `𝒟(a+y)≪1+𝒟(y)` uniformly for `a∈[.5,2]`, and off it use the identity directly. Later it follows from `w∑h𝒟(u_v−a)≤.001T_i` in REFRESH §3 and the same elementary inequality. For fixed r one can use this latter good-profile test in place of QUADRATIC (4)–(5): the proof of REFRESH (6)–(7) works with `k_*=⌊(σ_i T_i)^{1/2}⌋`, since `σ_i=o(k_*)`, `k_*=o(T_i)`, `k_* log w=o(w^.99)` for fixed r, and QUADRATIC (A) permits that order. This does require the single-tag hypothesis, not (B).

At fixed c,q there are `≤exp(O(T_i))` possible Π by (1), since `x≪1+𝒟(x)` bounds the total high hits of `F_g(c)` by `O(T_i)`. In the §3 application this grouping follows the good-profile pigeonhole, which uses the single-tag estimate. Group the incoming tags by Π. The passage to one cell thus costs `exp(O(T_i))` in multiplicity, within the step budget. Inside a cell write

    m=qΠ,         Ψ_a m=4b_a s_a−1,        W=lcm Ψ_a,
    M<m≤2M,       M≍X_{i−1} S/Ψ_a,        Wm|F_g(c).                 (2)

For a fixed Ψ there are only boundedly many dyads, and m uniquely determines q as its largest prime factor. The Ψ's are comparable. The progression conditions `Ψ_a m≡−1 mod 4Ds_a` are compatible and all Ψ's agree modulo D. The **low** incoming tests are hits of

    (Ψ_a m+1)²+64pf s_a²                                               (3)

at low medium primes. Here m is a unit. Apply QUADRATIC §3's positive expansion on just these blocks, in the m-coordinate. Its sum of coefficients weighted by `1/φ(K)` over unit classes `m≡v mod K`, including `k₀=4D lcm s_a`, is at most

    exp(−nwI+O(n T_{i−1}))/φ(k₀).                                    (4)

Indeed the low marks cost the low part of I up to `O(n w^.6)` in log; (1) absorbs the omitted part. The nonconstant polynomials for distinct `(Ψ_a,s_a)` have distinct complex-root pairs; at primes dividing Ψ the constant is nonzero by the omissions in SMOOTH §2. The same exceptional resultant and truncation estimates as there in QUADRATIC apply. In particular `K,EW≤Z`, even with `100nw` marks. If choosing only c with no medium prime shared between `F_f(b)` and `F_g(c)`, every surviving class has `(K,W)=1` after omitting terms with a marked prime in W. Otherwise allow shared primes. The implications here do not rely on that extra choice.

A sufficient replacement for (B) is the following. Retain the actual form `m=qΠ` in (2), allowing **all** such m with the high quota, where `(m,EW)=(m,K)=1` automatically: high primes and q are disjoint from the low, band, bank and multiplier primes. For the indicated dyads and unit classes, with `k₀|K`, let

    J(W)=∑_{M<m≤2M, m≡v (K)} #{0<c≤2X : E|c, m W|F_g(c)}.

Require, with `ω(W)≤100w+n⌈w^.3⌉`,

    J(W) ≤ exp(w^1.05) X Λ(W)/(E φ(K)).                             (B₀)

Here and only in this test m ranges over the just specified set, including the coprimality. There is no `1/L` needed on the right. Even the stronger version allowing **all integers** m coprime to W would suffice. These are not assertions about prime m. In contrast to an arbitrary list of comparable P's, the common Π can now supply a free large factor, of size far above **both** the residual lcm and K.

## 3. Multiplicity transfer

Write `𝒞(c,m)` for the number of actual tags in a cell with c of profile u and incoming profile t, irrespective of past arrivals. Assuming (B₀),

    ∑_{c,m} (𝒞(c,m))_n exp(−nw I′)
      ≤ X/(E D^n) exp(−nw I+O(n(T_{i−1}+w^.96))).                   (5)

For n distinct tags in a cell, W's low profile y satisfies `a≤y_v≤u_v`; retain this restriction and drop all other c restrictions apart from (B₀). Apply (B₀) class by class in the positive expansion, then sum its weights over v and K using CROWD (4). The multiplier sum of `1/φ(k₀)` is `≤exp(O(n w^.7 log w))` by QUADRATIC §5. For the product sum with weight `Λ(W)` use QUADRATIC §5 (7) before multiplying by its penalty, now on the **prefix** of low blocks. Band partitions still cost `exp(o(w))`; the ratio congruences, pivot intervals and factorial costs are unchanged. The tail spaces now stop at the end of the prefix. Thus this sum is bounded by

    exp(O(w)) max(1, exp(nw(Δ_low(y)+h)) φ(D)^{−n}),
    Δ_low(y)=max_{low prefixes} ∑ h[H_a(y_v)−1] ≤ I′.

The inequality uses monotonicity of 𝒟 above 1 and `H_a(z)−1≤𝒟(z)`. Since `I′>.3`, `log D=o(w)` and `nwh=O(w)`, the penalty in (5) absorbs the maximum, leaving `D^{−n} exp(O(w))`. Summing the `exp(o(w))` profiles proves (5).

At each c there are `exp(O(T_i))` cells including the `O(1)` possible q. Use the actual tuple supply after the one-label deletion, REFRESH (11) up to the profile pigeonhole cost. If at least half the tuples have `𝒞<2n`, divide by `2n exp(O(T_i))` and use REFRESH (12). Otherwise apply Hölder on the cells with `𝒞^n≤2^n(𝒞)_n` and (5), dividing the resulting cell count by `exp(O(T_i))`. This gives at least

    (X_i/E) exp(−wI′−O(T_i))

**distinct c**. Indeed the `D^n` cancels as in REFRESH §4, `w/n≪T_i`, `B_i≤T_i`, `σ_i=o(T_i)`. The implied constant in the new deficit can be taken fixed, larger than in REFRESH (8): the old one enters only through `(C₁+2)T_{i−1}=o(σ_i)`. Thus this substitution is compatible also with its cuts and growing r, conditional as in §0.

## 4. A list bound on the unmodified labels

Take a prime l of Π from the last block and put `d=m/l`. Overcount by all such choices. The two dyads `𝔇<d≤2𝔇, 𝕌<l≤2𝕌` have `𝔇𝕌≍M`, `𝔇=p^{.05+o(1)}`, `Y/2≤𝕌≤exp(L exp(−w^.98))`. Put `M_c=EW`; we have `2X≤d M_c 𝕌` eventually since `W≥Ψ_a` and `S X_{i−1}/X=L^{log 2+o(1)}`. The c-classes tested modulo `M_c` are y with `E|y, W|F_g(y)`. Here `𝔇,𝕌,M_c` correspond to `D₀,U,A` at the review pins. At a given d use the actual roots `z²≡−4pg mod d`.

**List lemma.** For each base dyad, g and p there are lists `𝔈_d⊂ℤ/d`, defined using roots modulo l but **not** using the roots modulo d, with

    ∑_d |𝔈_d| ≤ 𝔇 exp(O(L exp(−6w^.98))).                           (6)

Here d runs over `q Π/l` as above, over all eligible l; count each d once. For `z∉𝔈_d`, uniformly in `M_c,K≤Z`, classes `y mod M_c, v mod K`, `(d,M_c K)=1`, and the l-dyads above with `2X≤d M_c 𝕌`, one has

    ∑_{l} #{0<c≤2X : c≡z (d), c≡y (M_c), l|F_g(c)}
      = ∑_{l} 2X ρ_g(l)/(d M_c l) + O(𝕌 Z^−110),                        (7)

summing primes l in the dyad and last block with `l∤d`, `d l≡v mod K`, optionally in an initial segment. No q-root is replaced by a uniform digit.

**Proof.** Apply RECIP §2 with its q replaced by d, auxiliary prime m by l, T by Z. The reciprocal-moment method belongs to the Karatsuba–Korolev and Bourgain–Garaev line of work on Kloosterman sums and reciprocal sumsets (see also [RANK](../z131/RANK.md) §0); no novelty claimed for this technique. We give the changes for composite d. The CRT phase at nonzero frequency `1≤ν≤Z^260` is

    e_d(ν z overline{M_c l}) e_{M_c}(ν y overline{d l}) e_l(ν r overline{d M_c})

for `r²≡−4pg mod l`, `e_t(x)=exp(2πi x/t)`. Sum over r with the l-mask; the last two factors give coefficients of absolute value ≤2. Take `κ=⌈log 𝔇/log 𝕌⌉`. Orthogonality over all z mod d in the `2κ`-th absolute moment enforces `d|ν N`, where N is the numerator of the signed sum (κ plus and κ minus) of the `2κ` reciprocals of l after clearing distinct primes. Only tuples with `l∤d` enter. A zero N requires identical prime multisets by `κ<𝕌`; charge `κ!(2𝕌)^κ` tuples at each d. Otherwise `0<|ν N|≤Z^260·2κ(2𝕌)^{2κ}` has log `O(L)`. It has `O(1)` possible prime factors q at the required scale, and at most `O(L)` distinct primes in all. Hence there are at most `exp(O(w²))` possible d dividing it: besides q, d has only `O(w)` prime factors and is squarefree. **No invertibility of ν at d is required:** the lower high blocks can contain primes below `Z^260`.

Consequently RECIP (6) for the moment holds here with an additional `exp(O(w²))` in the off-diagonal term. The same binary-prefix argument costs `(C log(2𝕌))^{2κ}`. List z when some prefix gives absolute phase sum `>𝕌 Z^−260` for any of the stated parameters. The union over `(M_c,y,K,v,ν)` costs `≤Z^{264}` per dyad pair (two modulus-class pairs and one frequency); the maximum over prefixes is already covered by the binary-block bound. Even allowing `O(L²)` dyad pairs the parameter cost is `Z^{264+o(1)}`. As `𝕌^κ≥𝔇` and `κ≪exp(2w^.98)`, the log cost beyond `log 𝔇` is

    O(w²+κ(log Z+log(2κ)+log log(3𝕌))) = O(L exp(−6w^.98)).

This gives CROWD (6); rounding the monotone lengths `2X/(d M_c l)` on the mesh of RECIP §2 and applying Erdős–Turán to the prefixes gives (7). The zero-length boundary is harmless with the half-open interval `(0,2X/(d M_c l)]`. ∎

**Remaining sufficient test (open).** On each such base dyad, for the sets defined in this proof, require

    #{d : ∃z∈𝔈_d, d|F_g(z)} ≤ 𝔇 Z^−120.                            (RL₀)

This would give (B₀). Indeed `ρ_g(d)≤2^{O(w)}`, and there are `WΛ(W)` classes y. For d meeting a list at an actual root, in (7) count at most `2` c per l per z,y by the interval length. Thus the total error from these d and (7), over the dyads and roots, is `≪X Z^−100` by `𝔇 𝕌≍M≪XL`, the bound on `ω(W)`, and `O(L²)` dyad pairs. This is negligible at nonzero density since `M_c,K≤Z`. For the main term in (7), even the elementary progression count on l gives `∑_l ρ_g(l)/l≪1/φ(K)` since `𝕌≫Z`. Summing over d and dyads thus costs `exp(O(w)) X Λ(W)/(E φ(K))`, fitting (B₀).

This proof only confines the exceptions. The bound (6) can be much larger than the **entire** number of actual roots. The sparsity is among all translations, not among roots of a fixed discriminant. I cannot infer (RL₀) from (6). **Assessment:** RECIP's original (RL) is for a different family with an added prime; no implication in either direction is used or established. Here a split d has `2^{O(w^.98)}` roots. Treating them heuristically as uniform for list membership predicts `∑_d |𝔈_d|ρ_g(d)/d ≤ exp(O(L exp(−6w^.98)))`, far below `𝔇 Z^−120`. This is not a falsifier or a proof: the discriminant has size `p^{1+o(1)}` against `d=p^{.05+o(1)}`, outside the fixed-discriminant comparison in SMOOTH §8.

## 5. When only sparse landings have a lower-tail hypothesis

There is a way to dispense with the output half of (1) **before** applying the crowded argument. It recovers that estimate **after** it. All the measures in this section are of actual records as in MOMENT (1); its floor function `Z(v)` is not the size cutoff Z here. We give two versions of the handoff:

* V1: Use (B₀) as stated (or (RL₀)), and MOMENT `b5074d9cb` §2 (S−) at `R_*=exp(w^.98(log w)²)`, with `log R_*=o(wδ_i)` as needed for the sparse deletion. On these scales MOMENT §6.1 supplies (S), hence (S−), from (RL₀).
* V2: Keep MOMENT `c35893769` (S−) as a separate open input at its original cutoffs, `log R_*≥w^.97`, `log R_*=O(T_i)`. Use (B₀) with a shorter high suffix of `⌈w^.96/(hw)⌉` blocks, and replace Z,Y throughout by

      Z′=exp(L exp(−w^.98−.5 w^.96)),  Y′=exp(L exp(−w^.98−2w^.9)).

  Indeed the last block starts above `Y′`, and every `O(w²)`-factor low product lies below `(Z′)^.01`. Here (RL₀), with this Z′, suffices for (B₀) only: in (6) the new list size is `𝔇 exp(O(L exp(−.4 w^.96)))` by the same `κ log Z′` estimate.

For **either**, (B₀) is needed only for n tags whose low-medium incidence rows are affinely independent over **every** prime field of characteristic dividing `φ(D)` (over the reals if `φ(D)=1`); one can also require the same band part. Nothing about such rank is assumed of single tags. Do not mix the two choices of test ranges and conclusions on the lists.

**Extracting rank.** Start with the actual supply MOMENT (4) and its §3 deletions. Thus u is retained and at fixed `(c,q)` the band choices cost `exp(O(w^.3 log w))`. We can omit the tags there with more than `⌈w²⌉` distinct prime factors through L in `Pq+1`, at cost `O(X L^−20)` individual records by the same §3 estimate. Drop the whole pair if at least half the tags are of this kind, still at that order. On the other pairs there are `≤exp(O(w^.7 log w))` s per P,q by `ω(s)≤w^.7` and `s|Pq+1`. The sparse loss is negligible just as in MOMENT §5: (S−) permits keeping only `N(c)≥(1−η)w−wδ_i/2` on that part, and then `I(u)≥I₀+.30δ_i` by the tangent bound, so even `O(R_*)` records per c there have negligible total count by CRT. Nothing in that argument needs the new profile to be good on the crowded part.

Pigeonhole a single retained u, at cost `exp(o(σ_i))`. At c let `𝒜(u)` be the product over high blocks of `binom(hw u_v,j)`, an upper bound on the number of suffixes Π. Without (1) on u we still have

    log 𝒜(u) ≪ w^.98 log w   (second option: ≪w^.96 log w),
    log 𝒜(u) ≤ .5 w I_high(u)+O(w^.98).                              (8)

The crude estimates follow by the number of mandatory high primes and the `100w` cutoff. For the last estimate use `H_a(z)≤z log 2≤.5𝒟(z)+C` on `z≥a`, by growth of 𝒟. At a surviving crowded pair the number of tags counted **without** its exceptional s's above is still at least `R_*/2` (we count the entire available family, not only forward selections). Thus some Π-cell has at least this number divided by `𝒜(u)`, exceeding `exp(2w^.9)` eventually. If `𝒦(c,q)` denotes the original record count as in MOMENT, some Π-cell has at least `𝒦(c,q)/(2𝒜(u))` of the nonexceptional tags.

Within any cell with `𝒞_*≥exp(2w^.9)` such tags, fix a most popular band part, keeping at least `𝒞_* exp(−O(w^.3 log w))` tags. Choose n ordered tags greedily. After r′≥1 previous choices exclude the affine span of their low-medium rows over each of the indicated fields. In each field at most `2^{r′−1}` binary rows lie in this span: projection on a suitable set of at most `r′−1` coordinates is injective there. At most `O(1+log D)` fields occur; within a cell (Π fixed), fixing the low row and band part fixes P. The s bound therefore leaves at least half of the same-band family available at every draw. Each cell has at least `𝒞_*^n exp(−O(n w^.3 log w))` such ordered tuples. No conditional probability on earlier history is used in this extraction.

**Cost and reset.** Apply CROWD (4) and (B₀) to these full-rank tuples. Use only incoming CROWD (1), justified inductively below. In the matrix argument in §3 the minimum projected rank is now exactly `n−1`. Thus the product bound is

    exp(O(w)) exp(nw(Δ_low(u)+h)) φ(D)^{−(n−1)},

**without** a maximum with 1. In detail the prefix variable contribution is bounded by `(n−1)w(Δ_low(y)+h)`, and its unit assignment fraction by `φ(D)^{−(n−1)}`. Also `Δ_low(y)≤Δ_low(u)` since `H_a` is increasing above a. The one spare `φ(D)` costs `exp(o(w))`. This proves CROWD (5) with `I′` replaced by `Δ_low(u)` for the count of full-rank tuples. In particular at small Δ there is no `log D` floor on the exponent. MOMENT `b5074d9cb` §6.2 obtains the same reset in V1 via a low-prefix actual-integer deletion in place of rank extraction; the rank restriction here additionally **narrows the raw root tests**.

On the selected profile, it follows that the sum of `𝒦(c,q)^n` over surviving crowded pairs is bounded by

    X/(E D^n) exp(nw(Δ_low(u)−I) + n log 𝒜(u) + O(n(T_{i−1}+w^.96))).

Indeed use the largest cell above at each pair and note that `(c,m)` determines `(c,q,Π)` on the original labels. Hölder against MOMENT (4) gives at least

    (X_i/E) exp(−w Δ_low(u)−log 𝒜(u)−O(T_i))

reached c, since `log 𝒜(u)≪w` and q multiplicity is bounded. Comparing with the actual CRT count on u forces

    w(I(u)−Δ_low(u)) ≤ log 𝒜(u)+O(T_i).

Now `I(u)−Δ_low(u)≥I_high(u)`; hence (8) gives `w I_high(u)=O(T_i)` and `log 𝒜(u)=O(T_i)`. This establishes (1) for the next input. Its constant can be fixed independently of i: the previous one only enters CROWD (4) with `T_{i−1}=o(T_i)`. We also obtain `w(I(u)−Δ(u))≪T_i`, so the same maximizing-prefix comparison as MOMENT §5 gives `I(u)≤I₀+O(δ_i)`. Explicitly `−wΔ_low(u)−log 𝒜(u) ≥ −wI(u)−O(w^.98)` by (8) and `Δ_low(u)≤I_low(u)`, so the support lower bound resets the invariant, starting with MESH at launch. This is the claimed alternative conditional handoff. ∎

## 6. Thin the supply, not the raw root estimate

MOMENT `b5074d9cb` §6 uses **one** (RL₀) to charge both the sparse and the crowded cost. Here is a quantitative weakening, using that proof at the original 9-block-width constant of §2 here and the V1 sparse cutoff in §5. In this section choose l to be the **largest** prime of Π; it is in the last block. Hence `m=qΠ` determines both l and `d=m/l`. Any restriction on d applies to entire cells, before seeing c, and at fixed d the additional restriction that l exceed every other high prime is an interval condition in (7).

Call d bad if **any** of its actual roots lies in the list (6), and let `ℬ_g` be the set of such d among all actual possible `d=q(Π/l)` at this step, using the quota on the remaining high primes. Use the candidate population of §4, with one fewer prime in the last block. Use disjoint ordinary dyads for d, and lists for g simultaneous in all the other tests as in §4. Assume at this p, uniformly in the steps and g, for fixed `C≥C₀`, where `C₀` depends only on the population constant C₁ of REFRESH (8), the carried high-profile constant and absolute constants,

    ∑_{d∈ℬ_g} 1/d ≤ exp(−C T_{i−1}).                                (RL₁)

In particular `≤𝔇 L^−1 exp(−2C T_{i−1})` bad d per dyad suffices by `O(L)` dyads. This is a relative `L^{−o(1)}` allowance compared with `𝔇/L`, **not** a statement that `𝔇/L` candidates exist or are typical in any dyad. Even (RL₁) is open. On the same d-population and lists, (RL₀) implies (RL₁), with room. Requiring (RL₁) for an enlargement to every `q∈[p^.049,p^.051]` would also suffice, but is not covered by that implication. The comparison here uses only the actual p.

**Conditional claim.** In MOMENT §6 one may use (RL₁) in place of (RL₀), at either schedule. We do not obtain the full unpruned estimate MOMENT (5) or our full (B₀) this way. The estimates hold as needed on the **retained** cells.

**Sharpening REFRESH (10) / SMOOTH (8).** Write `X₋=X_{i−1}`. In REFRESH (10) (or SMOOTH (8) with QUADRATIC's multiplier cut), the exponent `−B_i−O(σ_i)` can be kept as `−B_i−σ_i−O(w^.98)`. Indeed, in the second forward bullet of REFRESH §4, `S m̄=(2^{d_{i−1}}/E) exp(−B_i−σ_i+O(w^.98))≥exp(.65d_{i−1})` eventually. On the lower-sieve set `∑I_s≫S/log S`, Chebyshev on each of the two centered sums at a sufficiently small fixed multiple of `S m̄/log S` gives the exception budget REFRESH (9): the variance is `≪π S m̄ w^{O(1)}+O(L^−40)`, `π≤exp(−wI+O(w^.6))`, `d_{i−1}≫σ_i` with ratio tending to infinity. The multiplier on a successful offer is `O(w²)`. Thus only a factor `w^{O(1)}` was spent on the pre-spacing lower bound. The spacing deletion on this profile costs `π S m̄ exp(O(w^.98)−Ω(σ_i log w))+O(L^−60)` in expected failed offers, still within the same exception budget at half this lower bound. This uses exactly the two forward bullets of REFRESH §4, not independence on an arriving set. Keeping the explicit `−σ_i` here is the sole reason (RL₁)'s `exp(−C T_{i−1})` can replace the smaller `exp(−A_i)` of MOMENT `1caa8dd6e` §7 (HL), where `σ_i=o(A_i)`; see also MOMENT `a7692376a` §7's pointer to this sharpening.

Thus after any allowed parent and list cuts and **one c per retained offer**, then pigeonholing g, one has at least

    X₋/(DE) exp(−wI−B_i−σ_i−O(T_{i−1}))                              (9)

records, by the incoming invariant and `w^.98≤T_{i−1}`. Keeping `X₋` in both CROWD (9) and the upper bound below avoids an extra comparison at growing i. The forward list is the one supplied in the construction, before the cuts.

**Bad-cell upper bound.** For any fixed g and incoming profile as in MOMENT §6, the number of these selected records in bad cells is at most

    X₋/(DE) exp(−wI−B_i−σ_i+O(T_{i−1})) ∑_{d∈ℬ_g} 1/d.               (10)

Only here use the selection of **one** c: discard its root condition entirely while keeping that Ψ splits. For fixed `d,Ψ,s`, sum over primes `l≍X₋ S/(d Ψ)`, `l>Y`. Impose `Ψ d l≡−1 mod 4Ds` and the low tests on the incoming b. The single-row version of CROWD (4) applies to these l: d is a unit modulo every K, so divide the m-class by d. By BT in `O(1)` dyads, summing the weights gives at most

    ≪ X₋ S/(d Ψ L φ(4Ds)) exp(−wI+O(T_{i−1})).

Indeed `log l≥L exp(−2w^.98)`, `K≤Z`, and the loss `exp(O(w^.98))` from the prime density fits. There is no assumption about the root modulo l. Summing s costs `≪w^{O(1)}/D` in the totient term. Further,

    ∑_{Ψ split} 1/Ψ ≤ 2^{−J} L exp(−B_i+O(w^.98)).

Use the block factorials of SMOOTH (17) on the low blocks only; removing high blocks changes that log bound by `O(w^.98)`, and `ΨΛ(Ψ)=2^{J+O(w^.98)}` for split Ψ. The bands are as there. Now `S=2^J exp(−σ_i)/E` proves CROWD (10). This is an upper bound **before** any division by the sparse or crowded multiplicities, with no factor for counting every possible c at a label. Thus (RL₁) makes CROWD (10) negligible in CROWD (9). The implied constants can be fixed uniformly: the population and high-profile constants carried from the previous step are reset as in §5 and MOMENT §6, independently of C once the deletion costs at most half the supply. Choose C large after these constants.

**Inverse estimates after pruning.** In all enlarged upper counts keep only `d∉ℬ_g`. Then in MOMENT §6.1 (5), using CROWD (7), the m-sum has exactly this restriction and remains identical for all low extra products. One applies Bonferroni to this restricted population, **not** by summing absolute bad-cell errors over the extra products. The final BT upper bound there drops the restriction by positivity. This gives the sparse negative tilt on the pruned population; that proof even permits all multiplicities in the tilt. For (B₀) likewise there is no exceptional d error, so the restricted upper estimate follows by §4. Classify sparse and crowded using the remaining cells only, counting all tags within them. The deletions and the small-sparse contribution under the tilt in MOMENT §§3,5–6 are still negligible in CROWD (9), since `log(X/X₋)=o(σ_i)` and `T_{i−1}=o(σ_i)`. The comparison CROWD (8) and the full-rank argument in §5 now apply. Equivalently use MOMENT §6.2 with this same m restriction in the low-prefix moment. This proves the claimed joint substitution. ∎

**Remaining gap.** The proof of (6) saves nearly all translations, but there can still be `exp(O(L exp(−6w^.98)))` listed per d on average against only `2^{O(w)}` actual roots. It gives no corresponding bound at these latter residues. In particular (10) identifies the tolerable **arithmetic** exception weight, not a way to bound it under (6).

## 7. A simultaneous exceptional-root test

Keep the original suffix of §2 here and the low tests of MOMENT §6. The reciprocal argument need not use a **prime** moving factor. In particular one may retain the original **prime q alone** as base modulus and move the entire composite high part, or choose either side of a split adaptively. We give the simultaneous form.

**Composite-anchor lists.** Take any subproduct V of the high part Π such that `Π/V` contains at least one last-block prime. Use

    m=qΠ=d′ a′,      d′=qV,       a′=Π/V,

with the prescribed per-block quotas of Π, `d′,a′` coprime. In a base dyad of length `𝔇′` as in §4 let `d′` range over all such values; its largest prime determines q and hence its partial quotas. For this `d′` use the complementary quotas on `a′`. Restrict `𝕌<a′≤2𝕌`, `Y/2≤𝕌≤exp(O(w L exp(−w^.98)))`. For fixed g there are simultaneous lists `ℱ_{d′}` as in (6) with `𝔇′` replacing `𝔇`. For `z∉ℱ_{d′}`, the conclusion (7) holds with `d′` replacing d and `a′` replacing l, summing over these entire products with `(a′,d′)=1`, `d′a′≡v mod K`, optionally in an initial segment. The root count in the main term is `ρ_g(a′)`. We use the same domain `2X≤d′ M_c 𝕌`, `M_c,K≤Z`, `(d′,M_c K)=1`. We may and do take ℱ equal to the original §4 lists at `V=Π′`, i.e. `a′=l` prime, with `Π′=Π/l` for the largest prime l of Π. The construction uses the roots on the **moving factors**, not the roots on the base.

**Proof.** Each coefficient before the additive character in z now has absolute value `≤exp(O(w))` by CRT at `a′`. Use `κ=⌈log 𝔇′/log 𝕌⌉` and the proof of (6); raising to `2κ` thus costs `exp(O(κw))`. The nonzero-numerator argument is unchanged with `a′` in place of l, by clearing the union of their prime factors. For a rational zero, a prime occurring in exactly one of the `2κ` products is impossible: reduce the cleared relation modulo that prime. Hence the union product is at most `(2𝕌)^κ`. Each possible integer union product has at most `O(κw)` prime factors for the tuples under consideration; to specify the tuple from it, each of `O(κw)` prime positions has `O(κw)` options. Thus the rational diagonal costs at most

    (2𝕌)^κ exp(O(κw log(2κw)))

per modulus **before** orthogonality and coefficient factors. This estimate does not require the two multisets to agree. The additional logarithmic costs are absorbed in `O(L exp(−6w^.98))` as `κ≪exp(2w^.98)`. All masks and quotas in this argument may depend on `d′` but not on z. The mesh and Fourier cutoff errors in §4 can likewise absorb `exp(O(w))`. This proves the assertions. ∎

**Compatibility test.** For the largest prime l of Π put `Π′=Π/l`, `d=qΠ′` as in §6, and form

    ℱ∩_d = {z mod d : z mod (qV) ∈ ℱ_{qV} for every V|Π′}.

These are conditions on **one and the same** residue. Restrict to split d and put d in `ℬ∩_g` precisely if `ℱ∩_d` contains some root of `F_g` mod d. In place of (RL₁) it suffices to have

    ∑_{d∈ℬ∩_g} 1/d ≤ exp(−C T_{i−1}).                               (RL∩)

The intersection uses `2^{ω(Π′)}` projections including V=1 and V=Π′; it is contained in the original 𝔈-list at d. No statistical independence of these projections is claimed.

Indeed remove these d by CROWD (10), counting one c per offer. Every remaining selected record has **some** V with `c mod qV` outside the corresponding list. For all inverse comparisons count the union of these good events. In bounding a positive observation from above one may sum over all such decompositions before doing anything signed. In particular this works for the one-tag negative exponential, which is positive, and for **each** n-tag test at fixed c and m (all Ψ's share this m and c). There is no need to specify a different V for each tag. The split in this upper sum no longer has to identify the largest prime; allow all `V|Π` with at least one last-block prime left. It depends only on the common m.

For each base `d′` and its admissible root z, keep its complementary quotas in CROWD (7) and the restriction on `m=d′a′` by differences of prefixes. In MOMENT §6.1 (5) the new main-term sum is over `q,Π,V`, with `ρ_g(qΠ)` replaced at this decomposition by

    #{z mod qV : qV|F_g(z), z∉ℱ_{qV}} · ρ_g(Π/V) ≤ ρ_g(qΠ).

It is still identical for every low extra product U of that expansion (not the dyad variable 𝕌 here). Thus the signed avoidance calculation is unchanged. For the errors there are `O(L²)` dyad pairs; count the bases as integers, one cofactor quota per base, at most `exp(O(w))` roots each. This gives the same `O(X Z^−100)` by the proof of §4. In the main-term upper bound `≤2^{ω(Π)}=exp(O(w^.98))` decompositions per m cost `exp(o(T_i))`, acceptable in the sparse estimate. The same count is acceptable in the crowded estimate **once** per common m. There the bound on the main term follows for example by BT in q at fixed Π as in MOMENT §6.1, with `∑_Π Λ(Π)≤exp(O(w^.98))` by the high-block factorials. Apply the positive pressure argument and compare support as in §§5–6. This proves sufficiency of (RL∩).

As a special alternative (RL_q) it suffices that the prime-base bad q (some actual root in `ℱ_q`) alone have reciprocal mass `≤exp(−C′ T_{i−1})` with sufficiently large fixed `C′`: sum `1/Π′` over the high split quotas at cost `exp(O(w^.98))`. If the constructor chooses c after the cuts, one can instead mark d only when **every** actual root there lies in `ℱ∩_d`, by MOMENT `1caa8dd6e` §7.3. Indeed fix a root outside the intersection; the remaining low signs have expected grid count `≍exp(σ_i) (X_i/X₋) 2^{-O(w^.98)}≥exp(.9σ_i)` in the arc, and we assume the uniform exceptional-progression deletion under this root constraint in MOMENT §7.3. The upper sum over nonlisted residues above still contains the selected record. This version does not allow adversarial c.

**Assessment.** This does not yet turn list sparsity into an arithmetic saving: the projected tests are related by CRT, and even with many base choices a compatible residue need not be excluded by cardinality. The unproved input concerns simultaneous exceptional locations of roots of the fixed `c²+4pg`. No control of a last tied divisor or of a chain to debt one follows.
