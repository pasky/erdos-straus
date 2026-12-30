# SWITCH — using the complementary factors at a small direct level

## §0

Result: At each large hard prime, all but `O(X L^−.14)` integers `X<b<2X` transfer their entire debt b to a **Type I** lift of credit x and debt `c≍X L^−.84`. The same coefficient admits **no Type II lift at any height**. The supply permits arbitrary short progressions and prescriptions on the actual factors, §§1–5. In particular one may start with the actual strict `H→b` arrivals of [HUB](../z132/HUB.md) §1.

Label: PROVED relative to Dirichlet GRH (external Lean check reported, unrefereed; deduction not formalized), its prime-character estimate, Mertens, PNT, standard van der Corput derivative and discrepancy bounds, [COVER](../z131/COVER.md) §1, and for the incoming application HUB §§1–4 with their §0 inputs. The elementary cluster argument adapts [MESH](../z131/MESH.md) §4; the rank count adapts [DUAL](../z131/DUAL.md) §3 and [SWAP](../z128/SWAP.md) §4. Compare especially [FLIP](../z131/FLIP.md) §§2–4 and [DILATE](../z131/DILATE.md) §2 for the small direct level, two-digit distribution, concentration, rank and Type II roots. No Hughes input. No effective onset or priority assertion.

Scope: At **fixed p**. The first two HUB lifts attain unrestricted minima, **the new lift need not**. Changing its coefficient is allowed in the unrestricted minimum and can restore Type II. No claim about every arrival, iteration, or payment. All powers of logs below are asymptotic.

Separate result: On [CUSP](CUSP.md)'s linked small-gcd Type II population one can **halve** c to the exact Type I debt at the same k, preserving the local-profile lower supply in §6. The Type I credit drops to g. On the very same support there is a size barrier to retaining the credit and sharing that debt, and no transfer can credit even one prime of the halved debt while retaining the first or either second denominator in place (§7).

Label: §§6–7 PROVED relative to [CUSP](CUSP.md) §§1–4 at `7c57852c3` incl. its inputs (not an independent audit), §2's elementary digit estimate and classical prime estimates as above, [COVER](../z131/COVER.md) §1, and elementary arithmetic. Not a third minimum or an integral exit. Screens as above; CUSP has its own split launch prime, not HUB's.

Review: none.

Triage: NULL (partial switch; no ES result).

STATUS delta: none.

|Screen|Where|
|---|---|
|F1 odd squares|No p-inert prime at an odd unit square. The complementary obstruction in §4 needs a nonprincipal twist at p.|
|F2 numerator eight|The selected k is `3 mod 4`, the numerator is the square 4 and no extra parity condition is imposed. No assertion for numerator 8 at 131 or 241.|
|F3 composites|Prime p enters the sign twists and all levels are coprime to p. No assertion at 4545.|
|F4 restricted|Not an integral exit or a prediction of ★, López or II₁ at 409,2521,3361.|

The step here is to select unusually rich complementary factors **and** unusually many switches on the same small level by taking a short list of successive quotients after the first reciprocal rounding. We use the actual columns from the cofactor as well as b, but count obstructions in the **level**, with the multiplicity of the contributing b charged by local divisor concentration. This does not beat B2 at payment (§5). Neither the location of p near a square nor an average over p enters the argument.

## 1. Interface

Let p be prime in `{1,121,169,289,361,529} mod 840`, `L=log p, w=log L, X=p^.05, ℓ=log 2`. At a direct `0<k<p`, `k≡3 mod 4`, `x=(p+k)/4`, the lifts are

    T=1 (I) or p (II),     G|x,    k|T+4G u²,
    d=(u,x/G),   v=x/(Gd),   credit Gd,   debt c=u/d,

in positive integers. Put `M=[L¹⁰⁰, X^(1/w²)]` on primes; `ω_M` counts distinct M-primes. Let

    J=⌊L^.16⌋,   V_j=⌈p/(4b)⌉+j,   k_j=4b V_j−p,   1≤j≤J.

**Theorem.** Outside a single set of `O(X L^−.14)` integers `b∈(X,2X)`, for each `1≤D≤L^.84` there are at least `L^.015` choices of j with `k=k_j` coprime to D and `x=b V_j`, as follows. On the M-primes of x prescribe inclusion or exclusion in G at any `≤.001w` of them. There exists a squarefree product G on these primes, respecting the prescriptions, such that

* no lift of type II at k has coefficient G;
* **every** residue class modulo D and every open interval inside `(0,k)` of length `X D L^−.84` contain some common c giving a Type I lift

      u=(x/G)c,     credit x,     debt c.                              (1)

In particular at D=1 one can take `X L^−.84<c<2X L^−.84`. Earlier denominators and credit are released. For each fixed D the class and interval may be chosen **after** j and G. The conclusion even works simultaneously at the given j with **every** coefficient G meeting the support condition and `−G` a square modulo k. At this last level neither the displayed c nor the resulting gcd is selected by minimizing over other coefficients.

Indeed `4Gu²≡p² c²/(4G)` modulo k, so (1) requires

    p² c² ≡ −4G mod k.                                                (2)

If a prime `r|k` has `(p/r)=−1`, the same G cannot give `4Gu²≡−p mod k` in any lift. We will force this together with enough roots of (2). All these levels have `4b<k<4b(J+1)` and are direct. The counts in §§2–4 normalize by X or by `XJ` as indicated. In particular a pair `(b,j)` counts once per j, never once per lift.

## 2. Many labels using the actual complementary factor

Write `D₀(z)=1−z+z log z`, with `D₀(0)=1`. Take

    ρ=1.48,    a=1.30,    d₀=D₀(ρ)=.10022…,    e₀=D₀(a)=.04107… .

Outside `O(X L^−.14)` b, simultaneously for each `D≤L^.84`, there are `≥L^.017` j with

    (k_j,D)=1,      ω_M(k_j)=⌊ρw⌋,      ω_M(V_j)=⌊aw⌋,
    ω_M(x)≥1.79w,   some r in M dividing k_j has (p/r)=−1.             (3)

We can insist that all M-primes of x and k occur just once.

**Digit estimate.** At any modulus `m=p^{o(1)}`, each pair of classes of `(b,⌈p/(4b)⌉)` mod m has normalized count `1/m²+O(p^−δ)` for an absolute δ>0. Restrict b to its class and use the fractional part of `p/(4bm)` for the other. The phase at any frequency `1≤h≤p^.001` has magnitude `H=p^{.95+o(1)}h` on a progression of length `N≍X/m`. Its derivative of order 20 in the progression index has constant sign and magnitude comparable to `H N^−20`, between `N^−1.01` and `N^−.97`. Apply 18 van der Corput differences with positive shifts at most `N^.01`. By repeated integration each final second derivative has size comparable to `H N^−20` times the product of the shifts, between `N^−1.02` and `N^−.78`. The normalized second derivative bound is `O(N^−.38)`. Taking square roots back with loss `O(N^−.01)` inside each squared bound saves a fixed power, and Erdős–Turán proves the estimate. The rational endpoint is not integral. In what follows we can transfer any `p^{o(1)}` linear combination of residue tests of this size with coefficients `p^{o(1)}`, at power-small total error.

In particular the b with `ω_M(b)<.5w` cost `L^{−D₀(.5)+o(1)}≪ L^−.15`, by listing the hits and excluding others by Bonferroni, as detailed below. M-squares at b, `V_j`, or `k_j`, or shared M-primes of b and `V_j`, cost `O(J∑_{r≥L¹⁰⁰} r^−2)+p^{−δ+o(1)}≪L^−98` by the digit estimate. Indeed `k_j` vanishing modulo `r²` requires b a unit and then prescribes the other digit. We may ignore these deletions until after the moment argument.

**Profiles at many j.** Condition on the two digits mod D; the digit estimate still has power-saving error. There are `J_*≥L^{.16−o(1)}` indices with `(k_j,D)=1`: for each prime of D either there is no restriction or one forbidden class, so use Mertens and inclusion-exclusion with rounding `≤2^ω(D)=L^{o(1)}`. For the J_* indices test just the two equalities of (3) and the inert-prime condition, writing N for the number of successes. For any fixed `i≤400` distinct such indices the joint probability is

    μ^i (1+O(L^−80)) + O(L^−500),     μ=L^{−d₀−e₀+o(1)},             (4)

where μ is the **exact** probability for one label in the independent-prime two-digit model. All large-constant cutoffs here are fixed before taking p sufficiently large.

Indeed, for `r∈M`, with two uniform digits, the two hits `r|V_j`, `r|k_j` are disjoint, of probabilities `1/r`, `(1−1/r)/r`. Across distinct indices there are no two hits of the same kind at r since `r>J`; a pair of different kinds costs `1/r²` by solving for b; three hits are impossible. Thus the joint law of these hit indicators at r differs from the product of single-label laws by `O_i(1/r²)` in total variation (single-hit and no-hit probabilities follow by subtraction). Across primes the sum of errors is `O(L^−99)`; the inert status is a fixed predicate of r. In the single-label model the no-hit product is `L^{−2+o(1)}`. The two exact hit lists, relative to no hit, have masses `w+o(w)` per list by Mertens, each atom `O(L^−100)`. The first list for k includes an inert prime with probability `1−o(1)` conditional on its size, by the GRH estimate for `χ_p` on M giving half the harmonic mass (partial summation from `L¹⁰⁰`), and the list sizes are `O(w)`. More explicitly, form ordered independent draws proportional to the masses: repeats across both lists cost `O(w² L^−100)`; then divide by the factorials of the two lengths. Stirling gives μ. The b-only estimate above is the identical calculation with one list and no inert condition, summing over `m<.5w`.

To transfer these model calculations, list all hit primes with their exact nonempty patterns at all i indices, then exclude any further hit by upper and lower Bonferroni through consecutive orders just above `10⁷w`. There are `O_i(w)` listed primes for the specified tests. The total model remainder for the no-hit test on unlisted primes is `≤(1000w)^h/h!` at order h, since the total hit mass is at most `1000w`. Summing the listed patterns without fixing counts costs at most `exp(1000w)` by the product of one plus the hit probability. Thus the remainder is `O(L^−500)`. Every truncated term concerns `O(w)` primes, so both the product of the primes and the number of terms and digit pairs are `p^{o(1)}`. The digit estimate applies. This proves (4).

With `E=J_* μ≥L^.0186` eventually, expand the centered 400th moment of `N−E`. Its binomial analogue is `O(E^200)` by grouping repeated indices (no singletons). By (4) the difference is `≪L^−80 E^400 + L^−500 (2J)^400`: for the relative errors expand the product absolutely, with total binomial cost `O(E^400)` by grouping repetitions. This gives `Pr(N<E/2)≪ L^−3`. The union over D still suffices. Restoring the preliminary deletions gives (3), since `.5+a>1.79`.

## 3. Multiplicity by local divisor concentration

For odd `k≡3 (4)` through `Y=16XJ`, put `x=(p+k)/4`. Different pairs leading to k can only arise from different divisors `b|x` in `(X,2X)`: b and k determine j. We need a bound **under a rare sign test**, not the global maximum of `τ(x)`.

Split M into `N₀=⌈w^.1⌉` blocks of equal width h from 0 to `log log(X^(1/w²))/w` in coordinate `(log log r)/w`. Restrict the first block to M. Let

    m_i=# M-primes of x in block i,     z_i=m_i/(hw),
    z=∑ m_i/w,      I=∑ h D₀(z_i).

We work with `z≤100` and M-primes of x to exponent one. Outside exceptions contributing `≪XJ L^−5` **pairs**, one has

    #{b|x : X<b<2X} ≤ L^{I+.005}.                                     (5)

The `z>100` tail can be removed at the same pair cost. Here and below Y and XJ differ by an absolute factor.

First, `∑_{k≤Y} τ(x)^2≪Y L^C` on the indicated k, for an absolute C. For the part `x_out` on primes outside M we have `∑ τ(x_out)^A≪_A Y L^{o(1)}` for each fixed A. To see both, use the elementary block argument of [SCALE](../z131/SCALE.md) §3 (divisor moment): primes above `p^.01` have bounded total multiplicity, the others group greedily into ≤102 blocks of product `≤p^.02` (end each on first reaching `p^.01`). Bound the A-th power by a constant times `∑_{d|x, d≤p^.02} τ(d)^{102A}`, using only allowed primes. Each d costs `O(Y/d)`; the Euler product costs at most `exp(O_A(1+∑1/r))` over allowed primes. This is a fixed log power for all primes, `L^{o(1)}` outside M by Mertens. Thus we can assume `τ(x_out)≤L^.002` at the stated pair cost by taking a sufficiently large moment (use Cauchy with the all-prime second moment to count pairs).

For the remaining primes let W be the maximum number of squarefree products of the M-primes of x in any one dyad. The normalized second moment of `2^{ω_M(x)}` is `≤L^{3+o(1)}` by expanding `4^{ω_M(x)}` on `ω_M(x)≤100w` via subsets and counting multiples. For the large-count tail without truncation one may instead apply the preceding all-prime bound and the unordered-list probability `(2w)^j/j!` at `j=⌊C₁w⌋` for a sufficiently large fixed `C₁>100`. For `100w<ω_M(x)≤C₁w`, the same subset expansion truncated at `C₁w` gives the same second moment, and the unordered-list tail at `100w` costs `O(L^−200)`. These expansions cost `p^{o(1)}` terms. This justifies the tail deletion after the `x_out` bound.

On the retained profiles, (5) follows from `W≤L^{I+.002}` since the outside part is fixed in at most `L^.002` ways. Here is the adaptation of MESH §4. Put `n=⌈w^.1⌉`; at a given profile count n ordered subsets on one maximizing dyad. Order each list of `m_i` hits with factorial division, recording their n binary membership rows (no quotas). After listing distinct primes one needs only divisibility by their product in the upper bound. The cost normalized by Y is `O(∏1/r)` by interval counting. Subtract the first row and let `d_i` be the dimension of the real span of all projected columns in block i and later, appending zero after the last block. There are `exp(O(N₀ n²))` possible sequences of spaces, since each has a basis from at most n projected binary columns. For fixed spaces there are at most `∏_i 2^{(d_i+1)m_i}` matrices by injection on a choice of `d_i+1` coordinate rows in the unprojected space. Choose pivot columns greedily from later blocks first. For fixed nonpivot primes the condition of log-products within ℓ of the first confines each pivot log to an interval of length `≤2n!` by solving a nonsingular integer minor. By the prime-count upper bound on unit log intervals its harmonic cost is `≪ (1+n!) L^{−(i−1)h}` in block i. Nonpivots cost at most `exp(2w)` including the factorials by the full-block masses padded to at least 1, dropping distinctness only in these bounds. Thus, writing

    Δ=max_{prefix} ∑_{i in prefix} (ℓ m_i/w−h) ≤ I,

where `ℓ y−1≤D₀(y)` and the empty prefix is allowed, the normalized nth moment on that profile is at most

    exp(100w+n w(Δ+h)).

Indeed `∑(i−1)h(d_i−d_{i+1})=h∑_{i≥2}d_i` and `∑d_i(ℓ m_i/w−h)≤nΔ` by summation by parts. The omitted constants cost `O(N₀ n²+n² log n)=o(w)` in the log. Markov at `L^{Δ+.002}` saves `L^−200` eventually, and the `≤(101w)^{N₀}=L^{o(1)}` profiles and second moment suffice for the pair bound.

## 4. Rank on the actual support

At each `k=k_j` form a binary column for each M-prime r of x with entries the signs `(r/q)` at the **distinct** primes q dividing k, interpreting minus as one. We claim the columns span the whole binary space, even after deleting `≤.001w` arbitrary columns, except for `XJ L^{−.29+o(1)}` pairs satisfying the two counts `ω_M(k)=⌊ρw⌋`, `ω_M(x)≥1.79w` of (3) and its square deletions.

Failure gives a squarefree divisor `f₀>1` of k such that `(r/f₀)=1` for every surviving column. By `k≡−p mod 4x` reciprocity gives `(r/k)=χ_p(r)`. Thus for `f=min(f₀,k/f₀)≤√k`, at all but the deleted columns we have one of two profiles:

    (r/f)=1    (if f=f₀),      or       (r/f)=χ_p(r)    (if f=k/f₀).

In the first case f is nonsquare; in the second **even f=1 or a square is permitted**. The test on the prime variable r is a nonprincipal character in either case: in the second case the twist retains ramification at p. At fixed odd f, among primes in each block the harmonic mass of allowed signs is `hw/2+O(log w)` and total mass `hw+O(log w)`, with aggregate errors `o(w)` (in fact only the lower cutoff costs `O(log w)`, other endpoint errors `O(1)` apiece). This follows from partial summation of the GRH estimate `O(√u log²(up²))` for log weights on the nonprincipal character and Mertens; factors of f have negligible mass since the primes are ≥`L¹⁰⁰`.

For each profile of §3, put `m=⌊ρw⌋, l=ω_M(f)`. Necessarily `l≤m`. In multiples of f in the k-range, outside its primes the two hits `r|x` and `r|k` cost one disjoint class each. Use the same exact-list and upper Bonferroni count as in §2 (one digit for k), now with no-other-hit factor `L^{−2+o(1)}`. Counting `k≡3 (4)` only changes an absolute constant. Uniformly at fixed f, profile and choice of sign test, normalized by Y, the cost is at most

    f^−1 L^{−2+.014+o(1)} (w^{m−l}/(m−l)!) ∏_i (hw/2)^{m_i}/m_i!    (6)

plus rounding errors totaling `p^{−.025+o(1)}` after summing f and profiles. Indeed the lists have `O(w)` primes with at most `p^{o(1)}` choices even including Bonferroni; each expanded term costs `O(1/Y)` rounding. The sign exceptions allow a factor `∑_{i≤.001w} binom(⌊100w⌋,i)≤L^.014` by the binomial bound. No conditions from b beyond (5) are assumed in (6).

The harmonic sum of `1/f` for `ω_M(f)=l` in this range is `≤L^{o(1)} (w+O(log w))^l/l!` by allowing powers and the outside Euler product. Convolution over l therefore costs `2^m` on the k-list. Stirling in (6), and then (5), give the bound in pairs, normalized by XJ, of

    L^{−d₀−I−(z−ρ)ℓ+.014+o(1)} L^{I+.005} ≤ L^−.29

for large p since `z≥1.79`, `d₀+.31ℓ−.019>.296`. The rounding errors survive multiplication by `L^{I+.005}=p^{o(1)}` since `I=O(log w)`. Summing the `L^{o(1)}` profiles and adding §3's deletions proves the claim.

The b losing `≥L^.017/2` indices to these rank exceptions therefore cost `X L^{.16−.29−.017+o(1)}≪X L^−.14`. The deletion is independent of D.

## 5. Spacing and the endpoint

We apply [COVER](../z131/COVER.md) §1 with `γ=1.02<ρℓ`. Except on `O(X L^−5)` b we may do this for every retained j, G and D as follows. For fixed j specify the product F of m distinct M-primes dividing k exactly once, and any squarefree product G of `≤100w` M-primes of x. The upper cost in the digit model is `1/F` times `2^{ω(G)}/G`: a hit on x requires b or `V_j` zero, one on k prescribes `V_j` once b is a unit. The lists are disjoint. At `r|F`, condition on k vanishing to exponent exactly one. The second digits make the integer quotients `k/r mod r` uniform nonzero and independent across r, since `4b` is a unit there. If `−G` is a square modulo k, fix local roots of (2). Changing their orientations at `r|F` alone translates the normalized CRT representative of `D^−1 c mod k` by subset sums of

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

The `o(1)` lower convention and profile deletions of CUSP (7) still hold. In particular at the new I debt z, for `L^{o(1)}` prescribed keys `1≤f≤L` the local counts for `z,z²+4pf` on any fixed finite partition in the stated log-log coordinate are simultaneously typical up to any fixed `εw` tolerance, with the same lower count after deletion. Indeed these are respectively the classes `c≡0, c²+16pf≡0`. Common hits with `1+gc²≡0` require a prime dividing the nonzero `1−16pfg`. Apply CUSP §4: the upper bound for the excluded count is `Y L^{1−δ+o(1)}` for some fixed δ>0, since the same independent-digit exponential moments apply with square multiplier 4. More generally one may use CUSP's three-class rule with c-digits obtained from z-digits by multiplication by 2. These are counts of triples, not a claim that the set of distinct z has inverse-log density.

**Proof of supply.** Fix an arbitrarily small ε as in CUSP §3. We detail the modifications.

1. In its initial-level count require b and `V=⌈p/(4b)⌉` to have no prime factors `<L²⁰`. Use the same `X<b<1.5X` and `1−{p/(4b)}∈(.25,.27)` and the same prime t and root class for b. In the digit estimate of §2 add the indicated fractional-part restriction: in each V-class it just shortens the interval on the circle by a constant factor. The b-class at t already gives a unit, and V must avoid zero there. At each other small prime require both b and V nonzero. This also takes care of `(b,(t+1)/4)=1`. By Mertens the model probability is `≫1/(t w²)`. For a lower bound use Bonferroni through an odd order just above `100w` in the forbidden events off t (mass `O(log w)`); the first omitted sum is negligible and all moduli and digit costs are `p^{o(1)}`. For the upper pair estimate ignore the exclusions as in CUSP, obtaining `O(1/(tt′))` at distinct t. Since their reciprocal sum is `≍1`, Cauchy gives `≫X/w⁴` launches. The fixed-power-of-log exceptional costs of CUSP §3's good-b assertions and spacing test still fit. So does requiring an inert prime of k in its smaller band `M₀=[L²⁰,exp(L^{1−η})]`: by the same two-digit calculation the no-hit mass is `L^{−(1−η)/2+o(1)}` (sum `(1−1/r)/r` over inert primes in that band, using GRH and Bonferroni as in §2). No independence among selected launches is used.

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

The Type II second denominator is `p x h`. Consequently **no next lift of either type can retain x as first, pA as second, or `p x h` as second, and credit even one prime of z**: every such credit divides x, A or xh respectively. The obstruction does not require the next lift to be a payment. For a transfer without a credit requirement, an integral solution retaining pA asks for `r s|A`, `h|r+s`, since the residual `h/A` is reduced. Thus even this shared reading does not provide the tied divisor. These conclusions concern the specified slot, not a prohibition on arbitrary transfers.
