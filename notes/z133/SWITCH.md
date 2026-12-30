# SWITCH — using the complementary factors at a small direct level

## §0

Result: At each sufficiently large hard prime, all but `O(X L^−.14)` integers `X<b<2X` transfer their entire debt b to a **Type I** lift of credit x and debt `c≍X L^−.84` at a level admitting **no Type II lift with that coefficient at any height** (§§1–5).

Label: §§1–5 PROVED relative to Dirichlet GRH ([z84 LIT_SCOUT](../z84/LIT_SCOUT.md) §2; external Lean check reported, unrefereed; deduction not formalized), its prime-character estimate, Mertens, PNT, Chebyshev's upper bound, van der Corput differencing and second derivative test, Erdős–Turán, quadratic reciprocity, Hensel, CRT, Bonferroni, Stirling, Markov and Cauchy–Schwarz. §3 adapts [MESH](../z131/MESH.md) §4 and [SCALE](../z131/SCALE.md) §3's elementary divisor moment; §4 adapts [DUAL](../z131/DUAL.md) §3 and [SWAP](../z128/SWAP.md) §4. §5 uses [COVER](../z131/COVER.md) §1 and, for the incoming application, [HUB](../z132/HUB.md) §§1–4 at `74171cbb2` with their §0 inputs. Compare especially [FLIP](../z131/FLIP.md) §§2–4 and [DILATE](../z131/DILATE.md) §2 for the small direct level, two-digit distribution, concentration, rank and Type II roots. No Hughes input. No effective onset or priority assertion.

Scope: At **fixed p**. The supply permits the progression and support prescriptions of §1 and can follow the strict `H→b` arrivals of HUB §1. The first two HUB lifts attain unrestricted minima, **the new lift need not**. Changing its coefficient is allowed in the unrestricted minimum and can restore Type II. No claim about every arrival, iteration, or payment. Numerically vacuous: the §2 margin over `.0186` is only about `.000104` in the L-exponent, and the §3 Markov calculation with its mesh requires `w^.1` of order hundreds of thousands or more. All estimates are asymptotic.

Separate result: On [CUSP](CUSP.md)'s linked small-gcd Type II population one can **halve** c to the exact Type I debt at the same k, preserving the local-profile lower supply in §6. The Type I credit drops to g. On the same support there is a size barrier to retaining the credit and sharing that debt; no next lift (I or II) retaining x as first or `pA` or `pxh` as second can credit even one prime of the halved debt (§7).

Label: §§6–7 PROVED relative to [CUSP](CUSP.md) §§1–4 at `7c57852c3` incl. its inputs (not an independent audit), §2's digit estimate, Dirichlet GRH for `χ_p` in the new inert-prime test and the GRH `L(1,χ)` bound in the extension of CUSP (5), the classical prime estimates above, [COVER](../z131/COVER.md) §1 and elementary arithmetic. Not a third minimum or an integral exit. Screens as above; CUSP has its own split launch prime, not HUB's.

Main strengthening (§§8–10): On the same size of b-population at a different small direct level, an interval of credits `b|credit|A` admits **only Type I**, all at its top A, and the minimum there lies between `X^{1/2−o(1)}` and `2X L^−.82`. This uses large coefficients, not the full-credit family in (1). Nearby larger credits using few extra indicated primes also exclude Type II and payment.

Extension (§11): After a further deletion within the b budget, at `≥L^.018` selected levels, for `b|credit` and `credit/b≤p^{10^−22}` the coefficient must contain `>.001w` M-primes of V outside each prescribed S to odd exponent. With `S={r∈M:r≤exp(L^.5)}` in the list, **every** lift covering b has `credit/b > exp(.001 w L^.5)`. With a shorter first drop the HUB b and hence A can be squarefree, making the interval minimizer unique.

Application (§12): For the old HUB uncredited factor W there exist choices of `j,(B,F),z` giving joint gcd with the product of the new first denominator, exhibited debt and Type I complementary factors at most `exp(O(L^.982))=p^{O(L^{−.018})}` (subpower, not polylog), in either orientation of a refit. This is not a bound for all choices or for the interval minimizer.

Label: §§8–12 PROVED relative to the inputs of §§1–5, the elementary maximal divisor bound and [MATCH](MATCH.md) §4 at `013465381` including [ONETAG](ONETAG.md) §5 at `1f8b93247` ([MATCH review C](../../data/z133/xreview/REVIEW_MATCH_OPUSC.md) `5cce30a51`, ACCEPT-WITH-FIXES, form/links/labels). §11 extends the digit estimate internally to moduli `p^{10^−22+o(1)}`. Its squarefree variant adapts HUB §§1–4 (`74171cbb2`, HUB modulus 1, `Z=L^.16`, prime floor `L^C`), using MESH §2 q-uniformity and MATCH §4 (6),(7), §4.3 in place of the DENSE §4 root count in HUB §2. HUB's own reviews do not cover this re-run. §12 adapts MATCH §4.2 (one-coordinate deletion, modulus P); [CROSS](CROSS.md) §1 at `9659e33aa` is notation only, with the identities reproved. Not a minimum over arbitrary credits. No assertion that this restriction can be iterated.

Review: Internal hostile cross-lab Opus, all **ACCEPT-WITH-FIXES**, scoped as follows. Sibling z133 note and review links resolve on integration.

* [A](../../data/z133/xreview/REVIEW_SWITCH_OPUS.md) `0940b6057` on `1a72abb59`: §§1–5 by hand incl. the profile, moment, rank and spacing arguments; analytic inputs at exponent/interface level, not termwise Bonferroni or independent upstream proofs. Margins and 1,200 toy levels replayed. The original relative-error comparison in (4) was subsequently replaced by an absolute one; see E.
* [B](../../data/z133/xreview/REVIEW_SWITCH_OPUSB.md) `9aaaca485` on `e3a0cbccf`: §0 additions and §§6–7 line by line incl. the position-count extension and both readings; CUSP `7c57852c3` at interfaces, §2 digit exponents only. Replayed 69 toy triples; no independent CUSP/FLIP/COVER proof.
* [C](../../data/z133/xreview/REVIEW_SWITCH_OPUSC.md) `e32ab309d` on `7ef1b43cb`: §§8–11 incl. §9 guard and support extension re-derived, MATCH §4 interface and §4.1 checked, squarefree adaptation against HUB §§1–2. Replayed margins and 31,148 toy lifts. Not §§1–7 beyond interfaces, MATCH §4.2 in detail or HUB §§3–4.
* [D](../../data/z133/xreview/REVIEW_SWITCH_OPUSD.md) `51b94a25e` on `7ef1b43cb`: §11 line by line and §§8–10 deductions it uses incl. sign and lower-bound tests, MATCH and HUB interfaces; digit chains and moment reuse at exponent level. Replayed margins and 306,240 toy lifts. Not the upstream proofs, §4 rank proof or later commits.
* [E](../../data/z133/xreview/REVIEW_SWITCH_OPUSE.md) `56e116892` on `b3f650a8f`: diff from `7ef1b43cb` line by line, including §12 (`7b086c170`), §§2–3 absolute total-variation repair and tail clarification (`b3f650a8f`), and the change to floor `L¹⁰⁰⁰` throughout. Checked MATCH/CROSS interfaces, margins, 2,000 gcd products and 308 toy instances. Not a re-audit of §§4–11 or the MATCH proofs.

These are internal checks, not independent audits of GRH, asymptotic-scale tests or priority checks. The present post-review fixes have not been separately reviewed.

Triage: NULL (partial switch; no ES result).

STATUS delta: none.

|Screen|Where|
|---|---|
|F1 odd squares|No p-inert prime at an odd unit square. The complementary obstruction in §4 needs a nonprincipal twist at p; §9.2's Type II test uses odd p-valuation of the quotient character's radicand.|
|F2 numerator eight|The selected k is `3 mod 4`, the numerator is the square 4 and no extra parity condition is imposed. No assertion for numerator 8 at 131 or 241.|
|F3 composites|Prime p enters the sign twists and all levels are coprime to p. No assertion at 4545.|
|F4 restricted|Not an integral exit or a prediction of ★, López or II₁ at 409,2521,3361.|

The step here is to select unusually rich complementary factors **and** unusually many switches on the same small level by taking a short list of successive quotients after the first reciprocal rounding. We use the actual columns from the cofactor as well as b, but count obstructions in the **level**, with the multiplicity of the contributing b charged by local divisor concentration. This does not beat B2 at payment (§5). Neither the location of p near a square nor an average over p enters the argument.

## 1. Interface

Let p be prime in `{1,121,169,289,361,529} mod 840`, `L=log p, w=log L, X=p^.05, ℓ=log 2`. At a direct `0<k<p`, `k≡3 mod 4`, `x=(p+k)/4`, the lifts are

    T=1 (I) or p (II),     G|x,    k|T+4G u²,
    d=(u,x/G),   v=x/(Gd),   credit Gd,   debt c=u/d,

in positive integers. Put `M=[L¹⁰⁰⁰, X^(1/w²)]` on primes; `ω_M` counts distinct M-primes. Let

    J=⌊L^.16⌋,   V_j=⌈p/(4b)⌉+j,   k_j=4b V_j−p,   1≤j≤J.

**Theorem.** Outside a single set of `O(X L^−.14)` integers `b∈(X,2X)`, for each `1≤D≤L^.84` there are at least `L^.015` choices of j with `k=k_j` coprime to D and `x=b V_j`, as follows. On the M-primes of x prescribe inclusion or exclusion in G at any `≤.001w` of them. There exists a squarefree product G on these primes, respecting the prescriptions, such that

* no lift of type II at k has coefficient G;
* **every** residue class modulo D and every open interval inside `(0,k)` of length `X D L^−.84` contain some common c giving a Type I lift

      u=(x/G)c,     credit x,     debt c.                              (1)

In particular at D=1 one can take `X L^−.84<c<2X L^−.84`. In the HUB application we do not require retention of H or any earlier denominator. For each fixed D the class and interval may be chosen **after** j and G. The conclusion even works simultaneously at the given j with **every** squarefree G supported on the M-primes of x with `−G` a square modulo k. The retained pairs have `ω_M(x)≤100w` by §§3–4, so all these G are `p^{o(1)}`. At this last level neither the displayed c nor the resulting gcd is selected by minimizing over other coefficients.

Indeed `4Gu²≡p² c²/(4G)` modulo k, so (1) requires

    p² c² ≡ −4G mod k.                                                (2)

If a prime `r|k` has `(p/r)=−1`, then any G with `−G` a unit square modulo r has `(−pG/r)=−1`, excluding `4Gu²≡−p mod k` for that G. We will force this together with enough roots of (2). All these levels have `4b<k<4b(J+1)` and are direct. The counts in §§2–4 normalize by X or by `XJ` as indicated. In particular a pair `(b,j)` counts once per j, never once per lift.

## 2. Many labels using the actual complementary factor

Write `D₀(z)=1−z+z log z`, with `D₀(0)=1`. Take

    ρ=1.48,    a=1.30,    d₀=D₀(ρ)=.10022…,    e₀=D₀(a)=.04107… .

Outside `O(X L^−.14)` b, simultaneously for each `D≤L^.84`, there are `≥L^.017` j with

    (k_j,D)=1,      ω_M(k_j)=⌊ρw⌋,      ω_M(V_j)=⌊aw⌋,
    ω_M(x)≥1.79w,   some r in M dividing k_j has (p/r)=−1.             (3)

We can insist that all M-primes of x and k occur just once.

**Digit estimate.** At any modulus `m=p^{o(1)}`, each pair of classes of `(b,⌈p/(4b)⌉)` mod m has normalized count `1/m²+O(p^−δ)` for an absolute δ>0. Restrict b to its class and use the fractional part of `p/(4bm)` for the other. The phase at any frequency `1≤h≤p^.001` has magnitude `H=p^{.95+o(1)}h` on a progression of length `N≍X/m`. Its derivative of order 20 in the progression index has constant sign and magnitude comparable to `H N^−20`, between `N^−1.01` and `N^−.97`. Apply 18 van der Corput differences with positive shifts at most `N^.01`. By repeated integration each final second derivative has size comparable to `H N^−20` times the product of the shifts, between `N^−1.02` and `N^−.78`. The normalized second derivative bound is `O(N^−.38)`. Taking square roots back with loss `O(N^−.01)` inside each squared bound saves a fixed power, and Erdős–Turán proves the estimate. The rational endpoint is not integral. In what follows we can transfer any `p^{o(1)}` linear combination of residue tests of this size with coefficients `p^{o(1)}`, at power-small total error.

In particular the b with `ω_M(b)<.5w` cost `L^{−D₀(.5)+o(1)}≪ L^−.15`, by listing the hits and excluding others by Bonferroni, as detailed below. M-squares at b, `V_j`, or `k_j`, or shared M-primes of b and `V_j`, cost `O(J∑_{r≥L¹⁰⁰⁰} r^−2)+p^{−δ+o(1)}≪L^−98` by the digit estimate. Indeed `k_j` vanishing modulo `r²` requires b a unit and then prescribes the other digit. We may ignore these deletions until after the moment argument.

**Profiles at many j.** Condition on the two digits mod D; the digit estimate still has power-saving error. There are `J_*≥L^{.16−o(1)}` indices with `(k_j,D)=1`: for each prime of D either there is no restriction or one forbidden class, so use Mertens and inclusion-exclusion with rounding `≤2^ω(D)=L^{o(1)}`. For the J_* indices test just the two equalities of (3) and the inert-prime condition, writing N for the number of successes. For any fixed `i≤400` distinct such indices the joint probability is

    μ^i + O(L^−500),     μ=L^{−d₀−e₀+o(1)},             (4)

where μ is the **exact** probability for one label in the independent-prime two-digit model. All large-constant cutoffs here are fixed before taking p sufficiently large.

Indeed, for `r∈M`, with two uniform digits, the two hits `r|V_j`, `r|k_j` are disjoint, of probabilities `1/r`, `(1−1/r)/r`. Across distinct indices there are no two hits of the same kind at r since `r>J`; a pair of different kinds costs `1/r²` by solving for b; three hits are impossible. Thus the joint law of these hit indicators at r differs from the product of single-label laws by `O_i(1/r²)` in total variation (single-hit and no-hit probabilities follow by subtraction). Across primes the sum of errors is `O(L^−999)`; the inert status is a fixed predicate of r. We use this **absolutely**. In particular at the longer list `J≤L^.946` of §8.1 we need the error still negligible after multiplication by `(2J)^400`; this motivates the large lower cutoff in M. In the single-label model the no-hit product is `L^{−2+o(1)}`. The two exact hit lists, relative to no hit, have masses `w+o(w)` per list by Mertens, each atom `O(L^−100)`. The first list for k includes an inert prime with probability `1−o(1)` conditional on its size, by the GRH estimate for `χ_p` on M giving half the harmonic mass (partial summation from `L¹⁰⁰⁰`), and the list sizes are `O(w)`. More explicitly, form ordered independent draws proportional to the masses: repeats across both lists cost `O(w² L^−100)`; then divide by the factorials of the two lengths. Stirling gives μ. The b-only estimate above is the identical calculation with one list and no inert condition, summing over `m<.5w`.

To transfer these model calculations, list all hit primes with their exact nonempty patterns at all i indices, then exclude any further hit by upper and lower Bonferroni through consecutive orders just above `10⁷w`. There are `O_i(w)` listed primes for the specified tests. The total model remainder for the no-hit test on unlisted primes is `≤(1000w)^h/h!` at order h, since the total hit mass is at most `1000w`. Summing the listed patterns without fixing counts costs at most `exp(1000w)` by the product of one plus the hit probability. Thus the remainder is `O(L^−500)`. Every truncated term concerns `O(w)` primes, so both the product of the primes and the number of terms and digit pairs are `p^{o(1)}`. The digit estimate applies. This proves (4).

With `E=J_* μ≥L^.0186` eventually, expand the centered 400th moment of `N−E`. Its binomial analogue is `O(E^200)` by grouping repeated indices (no singletons). By (4) the difference is `≪L^−500 (2J)^400`, by expanding the product and merging repeated indicators before comparison. This gives `Pr(N<E/2)≪ L^−3.7`. The union over D still suffices. Restoring the preliminary deletions gives (3), since `.5+a>1.79`.

## 3. Multiplicity by local divisor concentration

For odd `k≡3 (4)` through `Y=16XJ`, put `x=(p+k)/4`. Different pairs leading to k can only arise from different divisors `b|x` in `(X,2X)`: b and k determine j. We need a bound **under a rare sign test**, not the global maximum of `τ(x)`.

Split M into `N₀=⌈w^.1⌉` blocks of equal width h from 0 to `log log(X^(1/w²))/w` in coordinate `(log log r)/w`. Restrict the first block to M. Let

    m_i=# M-primes of x in block i,     z_i=m_i/(hw),
    z=∑ m_i/w,      I=∑ h D₀(z_i).

We work with `z≤100` and M-primes of x to exponent one. Outside exceptions contributing `≪XJ L^−5` **pairs**, one has

    #{b|x : X<b<2X} ≤ L^{I+.005}.                                     (5)

The `z>100` tail can be removed at the same pair cost. Here and below Y and XJ differ by an absolute factor.

First, `∑_{k≤Y} τ(x)^2≪Y L^C` on the indicated k, for an absolute C. For the part `x_out` on primes outside M we have `∑ τ(x_out)^A≪_A Y L^{o(1)}` for each fixed A. To see both, use the elementary block argument of [SCALE](../z131/SCALE.md) §3 (divisor moment): primes above `p^.01` have bounded total multiplicity, the others group greedily into ≤102 blocks of product `≤p^.02` (end each on first reaching `p^.01`). Bound the A-th power by a constant times `∑_{d|x, d≤p^.02} τ(d)^{102A}`, using only allowed primes. Each d costs `O(Y/d)`; the Euler product costs at most `exp(O_A(1+∑1/r))` over allowed primes. This is a fixed log power for all primes, `L^{o(1)}` outside M by Mertens. Thus we can assume `τ(x_out)≤L^.002` at the stated pair cost by taking a sufficiently large moment (use Cauchy with the all-prime second moment to count pairs). The all-prime exponent C here can be enormous (of order `2^204` from the 102-block bound); take the outside moment order A large in terms of C. We use that all-prime second moment only against arbitrarily strong savings, including the extreme tail below, not against a fixed `L^−200`.

For the remaining primes let W be the maximum number of squarefree products of the M-primes of x in any one dyad. The normalized second moment of `2^{ω_M(x)}` restricted to `ω_M(x)≤100w` is `≤L^{3+o(1)}` by expanding `4^{ω_M(x)}` via subsets and counting multiples. To delete pairs in the extreme tail use Cauchy with the preceding all-prime bound on `τ(x)^2` and the unordered-list probability `(2w)^j/j!` at `j=⌊C₁w⌋` for a sufficiently large fixed `C₁>100`. For `100w<ω_M(x)≤C₁w`, the same subset expansion truncated at `C₁w` gives the same second moment, and the unordered-list tail at `100w` costs `O(L^−200)`. These expansions cost `p^{o(1)}` terms. This justifies the tail deletion after the `x_out` bound.

On the retained profiles, (5) follows from `W≤L^{I+.002}` since the outside part is fixed in at most `L^.002` ways. Here is the adaptation of MESH §4. Put `n=⌈w^.1⌉`; at a given profile count n ordered subsets on one maximizing dyad. Order each list of `m_i` hits with factorial division, recording their n binary membership rows (no quotas). After listing distinct primes one needs only divisibility by their product in the upper bound. The cost normalized by Y is `O(∏1/r)` by interval counting. Subtract the first row and let `d_i` be the dimension of the real span of all projected columns in block i and later, appending zero after the last block. There are `exp(O(N₀ n²))` possible sequences of spaces, since each has a basis from at most n projected binary columns. For fixed spaces there are at most `∏_i 2^{(d_i+1)m_i}` matrices by injection on a choice of `d_i+1` coordinate rows in the unprojected space. Choose pivot columns greedily from later blocks first. For fixed nonpivot primes the condition of log-products within ℓ of the first confines each pivot log to an interval of length `≤2n!` by solving a nonsingular integer minor. By the prime-count upper bound on unit log intervals its harmonic cost is `≪ (1+n!) L^{−(i−1)h}` in block i. Nonpivots cost at most `exp(2w)` including the factorials by the full-block masses padded to at least 1, dropping distinctness only in these bounds. Thus, writing

    Δ=max_{prefix} ∑_{i in prefix} (ℓ m_i/w−h) ≤ I,

where `ℓ y−1≤D₀(y)` and the empty prefix is allowed, the normalized nth moment on that profile is at most

    exp(100w+n w(Δ+h)).

Indeed `∑(i−1)h(d_i−d_{i+1})=h∑_{i≥2}d_i` and `∑d_i(ℓ m_i/w−h)≤nΔ` by summation by parts. The omitted constants cost `O(N₀ n²+n² log n)=o(w)` in the log. Markov at `L^{Δ+.002}` gives exceptional mass `≤exp(100w−nw(.002−h))=L^{−Ω(w^.1)}≤L^−200` eventually per profile. Sum the `≤(101w)^{N₀}=L^{o(1)}` profiles. For these exceptions the pair weight is at most `L^.002·2^{ω_M(x)}` after the outside deletion, so Cauchy with the **restricted** `L^{3+o(1)}` second moment above gives the pair bound.

## 4. Rank on the actual support

At each `k=k_j` form a binary column for each M-prime r of x with entries the signs `(r/q)` at the **distinct** primes q dividing k, interpreting minus as one. We claim the columns span the whole binary space, even after deleting `≤.001w` arbitrary columns, except for `XJ L^{−.29+o(1)}` pairs satisfying the two counts `ω_M(k)=⌊ρw⌋`, `ω_M(x)≥1.79w` of (3) and its square deletions.

Failure gives a squarefree divisor `f₀>1` of k such that `(r/f₀)=1` for every surviving column. By `k≡−p mod 4x` reciprocity gives `(r/k)=χ_p(r)`. Thus for `f=min(f₀,k/f₀)≤√k`, at all but the deleted columns we have one of two profiles:

    (r/f)=1    (if f=f₀),      or       (r/f)=χ_p(r)    (if f=k/f₀).

In the first case f is nonsquare; in the second **even f=1 or a square is permitted**. The test on the prime variable r is a nonprincipal character in either case: in the second case the twist retains ramification at p. At fixed odd f, among primes in each block the harmonic mass of allowed signs is `hw/2+O(log w)` and total mass `hw+O(log w)`, with aggregate errors `o(w)` (in fact only the lower cutoff costs `O(log w)`, other endpoint errors `O(1)` apiece). This follows from partial summation of the GRH estimate `O(√u log²(up²))` for log weights on the nonprincipal character and Mertens; factors of f have negligible mass since the primes are ≥`L¹⁰⁰⁰`.

For each profile of §3, put `m=⌊ρw⌋, l=ω_M(f)`. Necessarily `l≤m`. In multiples of f in the k-range, outside its primes the two hits `r|x` and `r|k` cost one disjoint class each. Use the same exact-list and upper Bonferroni count as in §2 (one digit for k), now with no-other-hit factor `L^{−2+o(1)}`. Counting `k≡3 (4)` only changes an absolute constant. Uniformly at fixed f, profile and choice of sign test, normalized by Y, the cost is at most

    f^−1 L^{−2+.014+o(1)} (w^{m−l}/(m−l)!) ∏_i (hw/2)^{m_i}/m_i!    (6)

plus rounding errors totaling `p^{−.025+o(1)}` after summing f and profiles. Indeed the lists have `O(w)` primes with at most `p^{o(1)}` choices even including Bonferroni; each expanded term costs `O(1/Y)` rounding. Freeing i signs can cost `2^i` relative to the half-mass factors. The sign exceptions thus allow `∑_{i≤.001w} binom(⌊100w⌋,i) 2^i≤L^.0133≤L^.014` eventually by the binomial bound. No conditions from b beyond (5) are assumed in (6).

The harmonic sum of `1/f` for `ω_M(f)=l` in this range is `≤L^{o(1)} (w+O(log w))^l/l!` by allowing powers and the outside Euler product. Convolution over l therefore costs `2^m` on the k-list. Stirling in (6), and then (5), give the bound in pairs, normalized by XJ, of

    L^{−d₀−I−(z−ρ)ℓ+.014+o(1)} L^{I+.005} ≤ L^−.29

for large p since `z≥1.79`, `d₀+.31ℓ−.019>.296`. The rounding errors survive multiplication by `L^{I+.005}=p^{o(1)}` since `I=O(log w)`. Summing the `L^{o(1)}` profiles and adding §3's deletions proves the claim.

The b losing `≥L^.017/2` indices to these rank exceptions therefore cost `X L^{.16−.29−.017+o(1)}≪X L^−.14`. The deletion is independent of D. The `.14` allowance accommodates this `.147` saving and the `.153…` saving on the low b-count tail in §2.

## 5. Spacing and the endpoint

We apply [COVER](../z131/COVER.md) §1 with `γ=1.02<ρℓ`. Except on `O(X L^−5)` b we may do this for every retained j, G and D as follows. For fixed j put `m=⌊ρw⌋` and specify the product F of m distinct M-primes dividing k exactly once (the full M-part of k on the retained indices), and any squarefree product G of `≤100w` M-primes of x. The upper cost in the digit model is `1/F` times `2^{ω(G)}/G`: a hit on x requires b or `V_j` zero, one on k prescribes `V_j` once b is a unit. The lists are disjoint. At `r|F`, condition on k vanishing to exponent exactly one. The second digits make the integer quotients `k/r mod r` uniform nonzero and independent across r, since `4b` is a unit there. If `−G` is a square modulo k, fix local roots of (2). Changing their orientations at `r|F` alone translates the normalized CRT representative of `D^−1 c mod k` by subset sums of

    [2 D^−1 c_r (k/r)^−1]_r / r,

where `c_r` is one fixed root at r and brackets are least residues. For each specified F,G,D with D a unit there, these are independent uniform nonzero grids in the model; requiring roots at other primes is **not** part of that model test. COVER §1 gives failure probability `O(L^−30)` for meeting every arc of length `L^−γ`, hence for every translate. The transfer uses the digit estimate of §2 on `G F²=p^{o(1)}`; all lists and classes together have `p^{o(1)}` size. The sum of the upper costs over F,G is `≤∏_{r∈M}(1+1/r)(1+2/r)≤L^{3+o(1)}`. Take the union over j and D. This proves the claimed spacing deletion.

At any surviving j of (3), prescribe the desired columns of G, subtract their contribution and solve for the rest by §4, with target the signs of `−1`. Thus `−G` is square at every prime of k and hence modulo k by lifting. The inert r in (3) excludes Type II with this G. For the requested class write `c=v₀+D i`. The possible i mod k meet every arc of length `k L^−γ` in unnormalized units; `k L^−γ≤16 X L^{.16−1.02}<X L^−.84` eventually. This completes the proof of §1.

**Application and limits.** [HUB](../z132/HUB.md) §1 at `B=1,Z=L^.47` allows this deletion at the same fixed p. Thus at `≥X L^−.13` distinct b one can start with `(1,H)→(H,b)` at two unrestricted Type II minima, `H>4L^.47 b`, then take (1) with no slot-retention requirement. This does not identify a third unrestricted minimum. In particular one cannot conclude a switch at such a minimum just by minimizing the new level: other coefficients remain available and a minimizer need not absorb b. In (1) the remaining denominator in [ISLAND](../z132/ISLAND.md) (1) is `G h/c²`, with `kh=1+p(x/G)c²`. Since `(h,c)=1` and G is squarefree this is nonintegral when `c>1`. For this very lift the missing payment is **c=1**, not a negative bit or the existence of roots up to `k L^−γ`.

## 6. Sharing the CUSP debt across types

Here the input and the scales change. Fix `0<γ<ℓ`, `Y=X L^−γ`, and use the exact setup and notation of [CUSP](CUSP.md) §§1–4 at `7c57852c3`. In particular `𝓜=[L²⁰,R]` on primes, `R=exp(L/exp(w^.98))`, and g is squarefree on 𝓜 with `ω(g)≤100w`. The **linked triples** `(k,g,c)` in that note satisfy

    X<k≤2X,    g|x=(p+k)/4,    Y<c≤2Y,    k h=1+g c²,
    k=4b⌈p/(4b)⌉−p,   X<b<2X,

with b a locked Type II launch as in CUSP (2). The claim below is a subpopulation of those triples, not of §1 here. We make **no** additional incoming-payment requirement on g.

**Shared-debt claim.** At least `Y L^{1−o(1)}` distinct linked triples have c even,

    z=c/2,       (z,x)=1,      (x,∏_{r<L²⁰ prime}r)=1,                  (7)

and a prime `r|k` with `(p/r)=−1`. Here the product in (7) means the product of primes `<L²⁰`. For these triples the following readings are simultaneous:

|type|G|u|credit|debt|
|---|---|---|---|---|
|II|`x/g`|`g c`|x|c|
|I|g|z|g|z|

Indeed the first reading is CUSP's, and `k|1+4g z²` and (7) give the second, including its **exact** credit. An inert r excludes the opposite type at either coefficient. There is also no issue of c being counted in a different sign or root system: the same integers k,g,c give both. The I reading does **not** cover b, since `g=p^{o(1)}`. This is a partial change of type, not a further whole-debt decrease.

The `o(1)` lower convention and profile deletions of CUSP (7) still hold. In particular at the new I debt z, for `L^{o(1)}` prescribed keys `1≤f≤L` the local counts for `z,z²+4pf` on any fixed finite partition in the stated log-log coordinate are simultaneously typical up to any fixed `ξw` tolerance, with the same lower count after deletion. Indeed these are respectively the classes `c≡0, c²+16pf≡0`. Common hits with `1+gc²≡0` require a prime dividing the nonzero `1−16pfg`. Apply CUSP §4: the upper bound for the excluded count is `Y L^{1−δ+o(1)}` for some fixed δ>0, since the same independent-digit exponential moments apply with square multiplier 4. Fix ξ and hence `δ=δ(ξ)>0` first, then choose the construction ε below small enough that the `O(ε)` loss in Step 4 is less than δ. More generally one may use CUSP's three-class rule with c-digits obtained from z-digits by multiplication by 2. These are counts of triples, not a claim that the set of distinct z has inverse-log density.

**Proof of supply.** Fix an arbitrarily small ε as in CUSP §3. We detail the modifications.

1. In its initial-level count require b and `V=⌈p/(4b)⌉` to have no prime factors `<L²⁰`. Use the same `X<b<1.5X` and `1−{p/(4b)}∈(.25,.27)` and the same prime t and root class for b. The §2 digit estimate works on this fixed subinterval of b with the same derivative exponents. The V-class mod m and the fractional-part restriction together specify one arc of length `.02/m` for `p/(4bm) mod 1`. The b-class at t already gives a unit, and V must avoid zero there. At each other small prime require both b and V nonzero. This also takes care of `(b,(t+1)/4)=1`. By Mertens the model probability is `≫1/(t w²)`. For a lower bound use Bonferroni through an odd order just above `100w` in the forbidden events off t (mass `O(log w)`); the first omitted sum is negligible and all moduli and digit costs are `p^{o(1)}`. For the upper pair estimate ignore the exclusions as in CUSP, obtaining `O(1/(tt′))` at distinct t. Since their reciprocal sum is `≍1`, Cauchy gives `≫X/w⁴` launches. The fixed-power-of-log exceptional costs of CUSP §3's good-b assertions and spacing test still fit. So does requiring an inert prime of k in its smaller band `M₀=[L²⁰,exp(L^{1−η})]`: by the same two-digit calculation the no-hit mass is `L^{−(1−η)/2+o(1)}` (sum `(1−1/r)/r` over inert primes in that band, using GRH and Bonferroni as in §2). No independence among selected launches is used.

2. Choose `γ<ρℓ<γ+ε`, and also `ρ<ρ′<(1−ε)(1−η)`; take ε,η sufficiently small for this. Put `m=⌊ρw⌋, n=⌊ρ′w⌋`. At a remaining k the good-b block counts give at least n primes of `M₀` exactly dividing k. Use m of them for spacing as in CUSP §3, but on roots of `1+4g z²≡0 mod k` in `Y/2<z≤Y`, yielding even c. This works unchanged: 2 is a unit at k, and rescaling each orientation at a chosen prime by its inverse permutes the uniform nonzero grid. The normalized interval length is at least `L^−γ/4`. Thus each eligible k,g gives at least `2^{ω(k)−m}` choices of z here, retaining the convention of fixing all outside orientations and then using the m switches.

3. To exclude a prime `r>R` of x from z, use n of the exact factors instead. Their product P satisfies `P≤exp(n L^{1−η})<R` eventually because `ηw−w^.98−log n→∞`. Freeze the root orientations at all other prime powers. The remaining roots in the interval agree modulo `k/P`, and differences of distinct ones are nonzero multiples of this integer by multipliers of absolute value `<P`. As `(r,k)=1`, at most one is divisible by r. Thus this exclusion, summed over all large primes, costs at most

       (log x/log R) 2^{ω(k)−n} = o(2^{ω(k)−m}).

   This is the subcube argument of [CHARGE](../z129/CHARGE.md) §5.2. It does not need any prediction about the factorization of x. The larger subcube is for an upper bound on losses; no spacing conditional on avoiding these primes is used.

4. The retained count is now `≥Y L^{1−O(ε)−o(1)}` by CUSP §3's k-multiplicity, rank-nullity and orientation counts: as there, `≥X L^{1−2ℓ−O(ε)−o(1)}` distinct k, each contributing `≥L^{2ℓ−γ−O(ε)}` triples up to a constant. For `r∈𝓜` with `r∤g`, use CUSP (4) on the **whole ambient set** to impose `r|c` and `k≡−p mod 4gr` simultaneously. The count at fixed g,r is

       ≪ Y L^{o(1)}/(g r²) + O(X^.995).

   Indeed the hyperbola proof of CUSP (5) with `d=1` works for the unit class modulo `4gr` in place of `4g`: the character is still fixed on this class, and removing r from the harmonic sum on the two halves costs at most a factor 2 plus the periodic tail error, by subtracting the terms divisible by r. Equivalently use the character induced to modulus `4gr`, still nonprincipal and with only one additional Euler factor. The `O(√X)` rounding error fits. For `r|g` impose just `r|c` in CUSP (4), with k in the original progression: the count is `≪ Y L^{o(1)}/(gr)+O(X^.995)`, but the sum of `1/g` over the indicated g multiples is `≤L^{1+o(1)}/r`. Thus the loss over this band is `≪ Y L^{−19+o(1)}+O(X^{.995+o(1)})` by CUSP's harmonic sum over g and the subpower number of pairs. Together with the tiny-prime preparation and large-prime exclusion this gives (7). Taking ε arbitrarily small proves the claim. ∎

## 7. What the shared reading cannot retain

**Full credit and small support.** On the same k as §6, suppose a Type I lift has full credit and debt z. Write its coefficient F and gcd d, so `Fd=x`. By (2) and the original `k|1+4g z²`, this requires

    k | p²−16Fg,       k | p d−4g.                                    (8)

The second follows also from `k|1+p d z²`. Thus for every fixed `0<δ<1`, except at most `X^{1−δ+o(1)}` triples in §6, **both** `F,d>X^{1−δ}` are necessary. Indeed for any `F≤X^{1−δ}` or `d≤X^{1−δ}` and any g of the subpower menu, the indicated dividend is nonzero for large p. It has `p^{o(1)}` divisors. At fixed k,g there are `≤2^{ω(k)}=p^{o(1)}` values of c since `2Y<k`. The same proof holds for preserving c rather than z (replace 16,4 by 4,1 respectively). In particular the other full-credit row (1) with a small G cannot simply be matched on this c or z at the same k. This bound allows F and d to depend on **all** the data of the incoming triple. It does not rule out a large factor on each side, changing k, or a fresh debt.

**Retaining the Type I second denominator.** Write `A=(ph+1)/4`, integral since `kh=1+4g z²` and `k≡3 mod 4`. In (7) the Type I second denominator is `pA`. Indeed `h x=A+g z²` and `g|A`; for `v=x/g` one has `k(A/g)=v+p z²`, so this is precisely the denominator in [ISLAND](../z132/ISLAND.md) (1). Also

    (z,h)=1,        (z,A)=(z,h x−g z²)=1.

The Type II second denominator is `p x h`. Consequently **no next lift of either type can retain x as first, pA as second, or `p x h` as second, and credit even one prime of z**: every such credit divides x, A or xh respectively. The obstruction does not require the next lift to be a payment. For a transfer without a credit requirement, an integral solution retaining pA asks for positive `(r,s)=1` with `r s|A`, `h|r+s`, since the residual `h/A` is reduced (two-unit criterion in [ISLAND](../z132/ISLAND.md) §2). Thus even this shared reading does not provide the tied divisor: those actual factors of A must meet the class condition modulo h. These conclusions concern the specified slot, not a prohibition on arbitrary transfers.

## 8. Forcing Type I on a credit interval

Return to the input b of §1, **not** to the triples in §6. Use the same `M,V_j,k_j` but a different length J. Write `rad_M(n)` for the product of the M-primes of n and `sf(n)` for its squarefree part, so `n/sf(n)` is a square.

**Theorem.** For all sufficiently large hard primes p, outside `O(X L^−.14)` integers `X<b<2X`, one can select at least `L^.018` indices `j≤L^.95` as follows. At `k=k_j, V=V_j, x=bV`, choose

    B | rad_M(b),      F | rad_M(V),      G=(b/B) F,      A=bF.        (9)

The M-primes of x occur just once. One can prescribe inclusion or exclusion at **any** `≤.001w` of these primes in B or F (according to which of b,V they divide), after selecting j. The choice satisfies:

* A Type I lift has coefficient G, credit A, gcd B, debt `z∈(X L^−.82,2X L^−.82)` with `(z,x)=1`. In fact any open subinterval of `(0,k)` of length `X L^−.82` works for placing z.
* For **any** product U of `≤.001w` distinct M-primes of `V/F`, every lift of either type with credit `A′|AU` is Type I with coefficient `G′` satisfying `sf(G′)=sf(G)`. No limit on root, debt or gcd. This includes `U=1`.
* Thus for `b|A′|AU` necessarily `A|A′`, since `F|sf(G)` and `(F,b)=1`. Every such lift has debt `>X^{1/2−1/√w}`. In particular with `U=1`, **all** transfers in the interval use A, at which the minimum is strictly less than b, of type I only and still unpaid. Also one can require `F>1` (e.g. prescribe one column), so no lift at all has credit dividing b.

Here `G,A=X^{1+o(1)}`, far below x, unlike (1). The old denominator slots are not fixed. By HUB §1 the choices can follow a strict `H→b` between its unrestricted Type II minima on at least `X L^−.13` distinct b. Each new j and its data may depend on the arriving b; a joint exception with §§1–5 still fits. We do **not** claim the exhibited root achieves the interval minimum, nor that any unrestricted minimizer at k lies in the interval. See also [MATCH](MATCH.md) §§1–3 for lower costs when one leaves this interval.

The new step is to count **pairs of representations** of the two sign targets on the *allowed support*. An arbitrary rival coefficient can use all of b, even its very large factors. Use the smaller of the b-part and its complement in the rival squarefree kernel; one sign test then involves the b-digit, the other or their quotient a character on primes. This is not a rank assertion on every divisor of x.

### 8.1. Profiles and margins

By the b-count argument of §2 drop `β=ω_M(b)/w` outside `[.5,1.6]` at cost `O(X L^−.15)` (both endpoint rates `>.152`, with `D₀(1.6)=.1520058…`; beyond `100w` use the unordered-list bound). Round β **down** to β₀ at mesh .001. Use, for each of the finitely many β₀,

    a=1.30,    ρ=1+β₀,     σ=D₀(ρ)+D₀(a)+.020,     J=⌊L^σ⌋.

Thus `1.5≤ρ≤2.6`, `σ<.946`, `ρℓ−σ>.856` by concavity and the endpoints. Use §2 on the whole b interval at each choice, then restrict β. There is no D-prescription here. We have at least `L^.019` indices with

    ω_M(k)=⌊ρw⌋,    ω_M(V)=⌊aw⌋,    ω_M(x)=(β+a)w+O(1),             (10)

and no M-square at x,k except for `O(X L^−.14)` b. Indeed the mean exponent in §2 is .020 and the 400th moment still suffices (`L^−500(2J)^400` is negligible even at `σ=.946`); we do not need the inert-prime test. The square deletions cost `O(X L^−97)`.

We can insist on all of the following at a cost `O(XJ L^−5)` in pairs, before the next rank deletion:

1. `ω(k)≤(ρ+.001)w`, and `ω(x)≤w²`.
2. At least `⌊(ρ−.003)w⌋` of the M-primes on k exceed `L^C` for any fixed sufficiently large C chosen below.

Indeed, for `k≤16XJ`, §3's outside-prime divisor moment applies also to k and to the larger outside set obtained by raising the floor to `L^C` (extra harmonic mass `O_C(1)`). Markov at `2^{.001w}` with a sufficiently high fixed moment gives arbitrary log savings, and `τ(x)` with §3's second moment bounds the pair multiplicity. Likewise `τ(x)≥2^{w²}` is negligible even at the pair weight.

The full rank of §4, with up to `.001w` deletions, fails on at most

    XJ L^{−D₀(ρ)−(β+a−ρ)ℓ+.019+o(1)} + O(XJ L^−5)                    (11)

pairs on (10) at each β. This is (6) and (5) with `z=β+a+O(1/w)`; no b-hit distribution **conditional on the labels** is needed. The number of possible β is `O(w)`. Since `β+a−ρ≥.30`, removing b that lose `≥L^.019/4` indices this way costs

    ≤ X L^{D₀(a)+.020−.019−.30ℓ+.019+o(1)} + O(X L^−4)
      ≪ X L^−.14,

using `.30ℓ−D₀(a)>.1668`. All displayed numerical margins can also be checked by the log series in HUB §4.

For each remaining pair the Type I sign condition on (9) is `−b B F` square on k. By rank-nullity the number of ordered choices `(B,F)` satisfying it after any of the prescribed column tests is at least

    2^{(β+a−ρ−.002)w+O(1)}.                                         (12)

Indeed b supplies a fixed twist; multiplication by B instead of division differs by a square, and each eligible product gives a liftable unit square at every prime power. We will discard some of these choices **before** choosing the root.

## 9. Two targets on the actual support

At each `(b,j)` on (10) count tuples `(B,F,E′,H,T)` with B,F as in (9), `E′|b` squarefree, `H|rad_M(V)`, `ω(H/(H,F))≤.001w`, and `T=1` or p. Discard the diagonal `T=1, E′H=sf(G)`. Require the two tests

    (−b B F/r)=1,          (−T E′ H/r)=1                            (13)

at **every M-prime r of k**. The first is necessary for the candidate, the second is necessary for any rival with coefficient of squarefree part `E′H`. Indeed taking the sign in `k|T+4G′u²` gives the second condition because the entries are units. Every coefficient dividing `AU` has squarefree part of the indicated form: primes outside b in that coefficient come only from F and U. Accounting for prime powers on b by the squarefree kernel loses no case.

**Pair bound.** At fixed β, summed over these b and j, the tuple count normalized by XJ is at most

    L^{−D₀(β)−D₀(a)−D₀(ρ) + 2βℓ + a log 3 + .009 − 2ρℓ + o(1)}.       (14)

We prove this bound without treating the factors above M as random.

### 9.1. A fixed small divisor

Set `E=min(E′,b/E′)≤√(2X)`; separate `E′=E` and `E′=b/E` (an overlap is harmless). Condition on `E|b`, of normalized cost `O(1/E)`. Require E squarefree on M since x is such. The digit count of §2 applies to the pair `(b/E,⌈p/(4b)⌉)` at all moduli `p^{o(1)}`, uniformly even for this E. For clarity write `s=b/E`; in a class of s mod m the length is `N≍X/(Em)`, at least `p^{.025−o(1)}`. The phase at frequency `1≤j′≤p^.001` has magnitude `Φ≍j′ p/(Xm)`. If `R₀=log Φ/log N`, choose an integer n in `[R₀+.55,R₀+1.55]` (eventually `19≤n≤40`). The n-th derivative in the progression index is comparable to `Φ N^−n` with constant sign. After `n−2` differences of shifts at most `N^.005` the second derivative has size between `N^−1.56` and `N^−.35` by integration. Its normalized estimate is `O(N^−.15)` and taking back the differences still saves a fixed power. This proves the claimed uniformity by Erdős–Turán.

At M-primes outside E, the digits of b and V are therefore modelled by two independent uniform digits, with power-small errors for the truncated lists below. If `l=ω_M(E)`, count `βw−l` further hits on b, `⌊aw⌋` hits on V and `⌊ρw⌋` on k, disjoint. At primes of E the b-hit was automatic, V must avoid these primes and k cannot have them. We drop the V exclusions there in the upper bound. At each prime in the other b or V lists use the upper probability `1/r`. Given the b,V lists (including the automatic factors), the B choices number `2^{βw}`. The F,H choices number at most

    3^{⌊aw⌋} ∑_{i≤.001w} binom(⌊aw⌋,i) ≤ L^{a log 3+.009+o(1)},

by specifying the outside-F positions of H first; each other position has at most three possibilities. All B,F,H are now fixed from genuine lists.

### 9.2. The two sign costs

At a prime r on the k-list we have b nonzero and then one prescribed V. Conditional on the k-hit, b is uniform nonzero. We show the harmonic cost of a new k-list prime is `≤w/4+o(w)` uniformly, including both tests in (13).

* If `E′=E`, then `−T E H` is a fixed negative integer. Its sign is positive on half the harmonic mass of M by the GRH estimate of §4. The b-digit in the first test supplies another factor `1/2`. For this upper bound we have dropped the diagonal exclusion in this branch, not conditioned on it.
* If `E′=b/E`, the quotient of the two signs is the character of `T B F E H`. For `T=p` it has odd valuation at p. For `T=1` it is still nonprincipal: a square here is exactly equality of the square classes of `G=(b/B)F` and `(b/E)H`, the discarded diagonal since `E′H` is squarefree. This test is decidable from the listed data even when we upper bound by dropping other restrictions on `b/E`. Again it costs half the harmonic mass by GRH. Where it holds the b-digit costs another factor `1/2`.

All conductors are polynomial in p, and deleting the primes of the fixed lists and E from the harmonic sums costs `o(1)`. These counts use independent digits only on the disjoint lists. In particular they do not condition on bare Legendre data of a large factor.

At the remaining primes exclude all b,V,k hits. Exactly as in §2, upper Bonferroni gives `L^{−3+o(1)}`: their union probability is `3/r+O(1/r²)` and the listed primes have negligible reciprocal mass. The first omitted term through order `10⁷w` is negligible even relative to this factor. All CRT costs use `O(w)` primes, total `p^{o(1)}` choices and digit pairs per E,j, including the orders of the lists and sign assignments. Thus the power errors of §9.1 are summable with the `O(1/E)` weight. In the main term sum over k-list primes first at fixed b,V lists, with mass `w/4+o(w)` and factorial division; then V and b with masses `w+o(w)`. Summing the E-weight for each l costs at most

    L^{o(1)} (w+O(log w))^l/l!

by the outside Euler product through `√(2X)` and the inside harmonic sum. Convolution in l gives the second `2^{βw}` in (14) from the b list, not the cost of summing unrestricted E harmonically. The k list gives `4^{−ρw+O(1)}`. Stirling with the no-hit factor proves (14).

### 9.3. Removing competitors

Use the common **post-prescription** lower bound in (12), explicitly `R=2^{βw+⌊aw⌋−⌊(ρ+.001)w⌋−⌊.001w⌋}`. Discard any pair whose tuple count is at least `R/2`. On a retained pair, for **each** allowed prescription there are at least R sign representations, of which fewer than `R/2` can have a rival. Thus at least `R/2` are rival-free; the choice may depend on the prescription. By (14) the discarded proportion of pairs on each β, normalized as there, is at most

    L^{−D₀(β)−D₀(a)−D₀(ρ) + (β−ρ)ℓ + a log(3/2)+.009+.002ℓ+o(1)}.

After summing j and deleting b losing `≥L^.019/4` indices, the exponent of the b-cost relative to X is at most

    .001 − .999ℓ + 1.30 log(3/2) + .009 + .002ℓ + o(1) < −.15

since `β−ρ≤−.999`. This has already counted both choices of T, both choices of the small side and every allowed set of extra V letters; the `O(w)` choices of β are harmless. The surviving representation excludes every rival of (13), proving the support assertion once a lift has been made.

## 10. Exact credit and the lower barrier

**Root.** Use [MATCH](MATCH.md) §4 at `013465381` with parameters `ρ′=ρ−.003`, `γ′=ρℓ−.01`, `δ=.002`. Denote MATCH's `A,B,D,J,U_i` by `𝒜,C,D_M,J₀,𝒰_i` respectively, distinct from the credit, divisor B and level count J here. Set `𝒜=40`, `D_M=1`; `γ′+2δ<ρ′ℓ`. First choose the fixed multiplier exponent `J₀≥3` sufficiently large for MATCH and §12, then the prime floor exponent `C≥max(1000,J₀)` sufficiently large in terms of `J₀` for both. Take these uniformly over the finitely many parameter choices and use this C in §8.1. For **every** compatible pair B,F we need a root of

    1+4b B F z² ≡ 0 mod k,      (z,x)=1.                              (15)

At fixed j, specify B,F and `⌊ρ′w⌋` exact M-primes exceeding `L^C` on k, product P. In the digit model the upper cost is `1/(B F P)`. Conditional on the k hits and their exact powers, first fix the b-digits at those primes. The local roots in (15) now have fixed values, while `k/r mod r` are still independent uniform nonzero units: the second V-digit is free except for the one forbidden class. Thus the normalized orientation changes are exactly the grids required by MATCH, with the remaining orientations arbitrary. As in §5 the good event needs no assumptions on outside data. Sum over the disjoint lists with `∑1/(B F P)≤L^{3+o(1)}` and transfer by §2's digit estimate; removing all bad b for all j costs `O(X L^−30)`. Here all B,F lists have `O(w)` entries by (10), and the digits at the chosen primes need only modulus `P²`. No distribution of b under the rival tests of §9 is assumed.

Every interval in §8 has relative length `≥L^−γ′` since `ρℓ−σ>.856` and `k≤16 X L^σ`. Use the coprimality part of MATCH with `D_M=1` and the primes of x (`≤w²` in number). We get (15); hence `G=(b/B)F, u=Bz` has exactly gcd B since `x/G=B(V/F)`. This is the required Type I lift. Discard also b losing `≥L^.019/4` indices to §8.1 items 1–2. The three losses (rank, §9 guard, these items) leave at least `L^.019−3L^.019/4=L^.019/4` indices, exceeding `L^.018` eventually.

**Lower bound for all allowed credits.** Remove b whose largest square divisor exceeds `X^{2/w}`, at cost `O(X^{1−1/w})` by summing multiples. Then

    G′≥sf(G)≥b/(B X^{2/w}),       A′≤b F U,

because F is squarefree and coprime to b, and because of §9. Here `B≤X^{1.6/w}`, `F U≤X^{1.301/w}`. If such a Type I transfer has debt y and `b|A′|AU`, then

    h′=(1+4 A′² y²/G′)/k ∈ ℕ,       b|p h′+1.

Indeed the first numerator equals `1+4G′(A′ y/G′)²`, is 1 mod b since `G′|A′` and `b|A′`, and `k≡−p mod b`. Since `k>4b`, this implies `h′≤X^{8/w} y²` eventually. At `y≤X^{1/2−1/√w}` it gives `h′≤X^{1−1/√w}` for large p. Each possible h′ leaves at most `τ(ph′+1)≤X^{O(1/w)}` possible b. This costs `o(X L^−.14)` further b at fixed p, irrespective of how all data were chosen. This proves §8. ∎

The last step is also a limitation: even the actual debt-one question **in this credit interval** is lost on the surviving population. In `G′=G t²` one must allow rational t; the argument only uses `G′≥sf(G)`. The Type-I-only and fixed-squarefree-part assertions require `A′|AU` with U as in §8; the debt lower bound requires `b|A′` as well. Enlarging the V support beyond those letters, dropping coverage of b or choosing another direct level escapes the combined exclusion. For larger supports §11 gives only a necessary condition in its stated range; it excludes neither Type II nor payment in general.

## 11. Which outside factors have to be used?

**Support extension.** At the selected levels of §8 (after a further deletion within the stated b budget), prescribe in advance `L^{o(1)}` subsets S of M, possibly depending on p, each with reciprocal sum `≤(.5+o(1))w`. For *every lift* on such a level whose credit covers b with `credit/b≤p^{10^−22}`, its coefficient has more than `.001w` primes to **odd exponent** in

    {r∈M∖S : r|V},

for each S. In particular take `S={r∈M:r≤exp(L^.5)}`: **every** lift covering b then has `credit/b>exp(.001w L^.5)`, since larger multiples above the power ceiling already do. This is a restriction on the selected levels, not the all-k cost of MATCH. It holds for both types, even at unbounded debt. One can also take the complementary half in the same list. For clarity the reciprocal-sum bound is uniform over the chosen list.

**Proof.** Write a rival coefficient's squarefree part `E′ H H₀` with the b-part `E′|b` taken first (including primes shared with V), `H|rad_M(V)` and H₀ supported outside M dividing V. Then `(H₀,b)=1`, so `H₀|credit/b` and `H₀≤p^{10^−22}` by the credit ceiling. Repeat §9 with only the second test, now

    (−T E′ H H₀/r)=1,

and count H with at most `.001w` factors outside S. No diagonal exclusion is needed. Fix H₀, pay `1/H₀` for `H₀|V` in the digit model and sum this weight at cost `L^{o(1)}` by Mertens outside M. At the k primes the sign costs half the harmonic mass when `E′=E` (a fixed negative integer), and exactly half the nonzero s-digits (`s=b/E`) when `E′=b/E`.

To check the larger modulus, in §9.1 allow `m≤p^{10^−22+o(1)}` throughout: `R₀` still lies between 18.9 and 38.1 and the derivative argument is unchanged. The normalized discrepancy is `O(p^{−(10^−18)})`: taking a conservative 38 square roots for the loss from shifts leaves exponent `≥.005·.024/2^38>10^−16` in p. Each unrestricted residue-pair count, normalized by the number of b multiples of E, has this absolute error as well. Even paying `m²` for all digits and summing over H₀ and all `p^{o(1)}` other expansions is harmless, with the original `O(1/E)` weight. No primality or sign average over H₀ is required.

The V-list sum with the choices of H is bounded by

    L^{.009} ((1.5+o(1))w)^{⌊aw⌋}/⌊aw⌋!.

Indeed mark at most `.001w` positions outside S for the same binomial cost as §9 and otherwise allow either inclusion at each S-hit, giving weights `(1+1_S(r))/r` throughout. Thus instead of (14) the normalized bad cost at fixed β is at most

    L^{−D₀(β)−D₀(a)−D₀(ρ) + (β−ρ)ℓ + a log(3/2)+.009+o(1)}.

There is only one b-divisor choice now (the E convolution), and no division by (12). The same subtraction as §9.3 fits, even summing over S. Perform the extra deletion at `L^.019/8` labels per b; this leaves at least `L^.019/4−L^.019/8=L^.019/8` indices, exceeding `L^.018` eventually. ∎

**Squarefree variant on HUB.** In HUB §§1–4 take `B_H=1` for HUB's progression modulus (not the divisor B of (9)) and `Z=L^.16`. The conclusion `≥X L^−.13` distinct b after the SWITCH deletions still holds with b **squarefree**. Consequently §8's A is squarefree since F is squarefree and coprime to b. At credit A, `G′|A` is squarefree and `G′=sf(G′)=sf(G)=G`; hence the gcd is B. For each debt z this specifies `u=Bz`, so the minimum in the credit interval has a unique lift.

Here are the changes in the HUB supply. In its profiled P use a prime floor `L^C` with C sufficiently large for MATCH §4, instead of `L²⁰`. This only costs `O_C(1)` reciprocal mass in the first block; use HUB's original larger lists for its multiplicity upper bounds. The orientation count still exceeds `.68w` since `Jℓ/w>.4729` eventually in HUB's notation. At each P take `⌊.68w⌋` of the orientations in HUB §2. Use MATCH §4 at `ρ=.68`, `γ=.17`, `δ=.145`, `𝒜=40`. The roots of `b²≡−4pg mod Pq` are units modulo Pq, so `(b,Pq)=1`. The interval for `b/(Pq)` has length `λ≥L^−.16/64≥L^−.17`. The grid law transfers just as in HUB: before the extra t test the split q give uniform units mod P with power-small relative error in the prescribed class mod `4g`, so the bad fraction `O(L^−40)` fits the `≫w^−4` supply. Fix all other orientations; their translation may be arbitrary.

First take b coprime to all primes through `w²` by MATCH (7), keeping `≫2^{⌊.68w⌋}λ/log w` roots per cube. For `w²<r≤L^.14`, MATCH (6) with multiplier `r²` bounds the count divisible by `r²` by `O(2^{⌊.68w⌋} λ/r²)`; indeed `λ/r²≥L^−.46` eventually and all these moduli are coprime to Pq. The sum costs `O(1/w²)` relative to `2^{⌊.68w⌋}λ`. Thus HUB §2's lower bound loses only `L^{o(1)}`, preserving the fixed exponent gap of about `1.9·10^−6` in HUB §4. The two HUB minima remain unrestricted at `Z=L^.16` by the unchanged size checks of HUB §2. Finally the b divisible by any `r²` with `r>L^.14` number `O(X L^−.14+√X)`, fitting the deletion in HUB §1 jointly with ours. This proves the variant. It does not assert squarefreeness at the stronger `Z=L^.47` of the unrestricted b application.

## 12. CROSS on the selected support

At an actual arriving HUB b let W be the **old uncredited factor** (`v` in [CROSS](CROSS.md) §1 at `9659e33aa`), so `(W,b)=1`. In fact take any one `1≤W≤p` coprime to b, after b but before j. We can make the choices of §8 with

    (W, x z D*) ≤ exp(O(L^.982)),     (z,D*)=1,                       (16)

where `D*` denotes the new second denominator divided by p. This uses the **exhibited** `z∈(X L^−.82,2X L^−.82)`, not the interval minimum. There is no upper bound asserted for all possible choices. Here and below parentheses between two integers denote their gcd.

Indeed, for `v=V/F`, `x=A v` and `A=GB`, write the exact factors of CROSS (2) as

    k h*=v+p B z²,      k t=1+4A B z²,     D*=A h*=(p t+1)/4.

These follow by multiplying (15) by v and using `4x≡p mod k`, then substituting. In particular `(z,x)=1` implies `(z,h*)=1` by the first equality. Therefore no lift can retain `pD*` as second slot and credit even one prime of z. Without this coverage condition, any integral refit retaining `pD*` requires an actual split

    D*=E* r₁ r₂,      r₁+r₂=c₀ t,      (r₁,r₂)=1,

by the two-unit test on the reduced fraction `t/D*` ([ISLAND](../z132/ISLAND.md) §2). Both orientations are covered by (16): the **joint** overlap with `E* r₁ r₂` is small. This is not a proof of nonexistence of such a split.

**Choosing j.** Over any set S of available indices, `∏_{j∈S}(W,x_j)≤W (J−1)!`, where `x_j=bV_j`. For each prime power dividing W there are at most `1+⌊(J−1)/(prime power)⌋` hits, by `(W,b)=1`. Since `J≤L^.95` and `|S|≥L^.018`, some j gives `log(W,x_j)≪L^.982`. We may choose the column prescriptions of §8 and (9) after j.

**Choosing z.** We give details because the other factor `h*` is **not free**, even after the level and credit have been chosen. Use the same grid event as §10: choose MATCH's multiplier exponent `J₀≥3` first, then its prime floor exponent `C≥max(1000,J₀)` sufficiently large in terms of `J₀`. Neither exponent is the label count J. Require its large-prime assertion §4.2 also for each grid with one coordinate deleted. This costs only `O(w)` times its failure probability by that proof: the bound `≪8^m (L^−J₀+w L^−C)` still applies with `m−1` coordinates instead of m, taking `J₀,C` sufficiently large, and still fits §10's union bound. The assertion used is at most two cube members in a single residue mod any prime `r>L^J₀` coprime to the product of the selected orders. It depends only on the changes of coordinates, not on the origin or unit status of the cube members (MATCH §4.2 uses their differences).

Let P be the product of the m selected primes of k, `m=⌊ρ′w⌋` from §10. Freeze all other root orientations. Then

    z=z₀+(k/P)u,     0≤z₀<k/P,     0≤u<P.

The `N*=2^m` values `u/P` are a translate of the same subset sums: the normalized changes `Δu/P=Δz/k` give the same grids `𝒰_i`. The target interval in u has relative length `λ=X L^−.82/k` (it stays inside `[0,P)` for large p since `k/P=o(X L^−.82)`). We have `N*λ≫L^.03` and `L^(−γ′−.004)/λ≪L^−.029`, by `ρℓ−σ>.856`. Use the `≫N*λ/log w` roots there with `(z,x)=1` from MATCH (7) on the original z-cube.

For `W=p` the bound is immediate: x,z are smaller than p and `p∤D*`. Otherwise, for any prime power `r^e|W`, the condition `r^e|z` at these roots gives at most one class of u modulo `r^e` or is impossible (z is a unit at k). The test `r^e|h*` requires

    v+p B z² ≡ 0 mod r^{e+ν_r(k)}.

Here `r∤B` by `B|b` and `(W,b)=1`, `r≠p` since `W<p`, and a factor of v is impossible by `(z,x)=1`. Thus in possible cases there are at most four unit z-classes, including powers of 2. Each fixes one class of u modulo `r^e` by the displayed affine formula, even when r divides k. If `r|P`, each actually fixes a class modulo `r^{e+1}` since `r∤k/P`.

For `r∤P`, `r>L^J₀`, apply MATCH §4.2's difference argument to the **u-cube with `n=P`**: at most two u per class occur. Using `n=k` here would wrongly require `r∤k`, since r could divide `k/P`. For `r|P`, freeze also the orientation at r, so `u=u₀+r u′` in standard representatives. The fixed class modulo `r^{e+1}` fixes `u′ mod r`. Apply the one-coordinate-deleted MATCH §4.2 test to the **u′-cube with `n=P/r`**: now r is a unit there and `Δu′/(P/r)=Δu/P` keeps all other grids. Summing the two orientations again costs `O(1)` roots.

Finally for `r≤L^J₀` (thus `r∤P`) reduce to the largest `r^d≤L^J₀` with `d≤e`. Then `r^−d≤r^−e+L^{−J₀/2}`. Apply MATCH §4.3's class-count argument to the **u-cube with `n=P`**, not `n=k`: (6) there, inverting `r^d` modulo P and enlarging short arcs, bounds the count in each class by

    ≪ N* ( λ/r^d + L^(−γ′−.004) ).

Thus the mean of `log(W,z)+log(W,h*)` over the coprime roots is

    ≪ (log w) [ ∑_{r≤L^J₀ prime} log r/(r−1) + L ( L^−.029 + 1/(N*λ) ) ]
    ≪ L^.972,

by summing over powers with weight `log r`. Choose one such root at or below the mean. As `A|x`, we have `(W,x z D*)≤(W,x)²(W,z)(W,h*)`, proving (16).

**Full-credit contrast.** For §1 with `c≍X L^−.84` the second denominator cannot be retained in any integral solution even without coverage. In CROSS (7) the coefficient is `G=p^{o(1)}`, the gcd is `x/G`, and `k,c=p^{.05+o(1)}`. Thus the p-slot `p x(1+p(x/G)c²)/k` has size `p^{4.05+o(1)}`. This is already too big: in any sorted integral triple the first denominator is `≤3p/4`, the second at most twice p times the first by the positive residual, and the third at most p times their product. This is the small-coefficient regime, not the credit A of (16).
