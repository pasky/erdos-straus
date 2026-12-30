# MATCH — costs at the next credit, even after changing both slots

## §0

Result (§§1–3): For each fixed `a<.37` and `ε>0`, at each sufficiently large prime p in the six Mordell classes, outside `o(X L^−.13)` integers `X<b<2X` (exceptional set depending on p, a and ε), every lift covering b has `A z > X L^a` in I and `C^(2/3) z > X^(1−ε)` in II (credit A, new debt z, second slot pC). These deletions fit the **actual** two-drop HUB population at b. At a Type II payment (`z=1`), orient the two p-slots so that the credit for pC contains b. That slot cannot stay within a subpower factor of the old second slot on the surviving population, even if the old credit is entirely released. The bound does not constrain the other p-slot unless its own credit also covers b.

Label: PROVED, (2) by the elementary divisor bound alone; (3)–(5) also use CRT, Mertens, Chebyshev (including prime counts in bounded log-intervals), Stirling, Bonferroni, Hölder, Cauchy–Schwarz, Markov, Euler products, partial summation and the elementary bound `0<Lχ(σ)≪1+log q` for nonprincipal real characters of modulus q at `σ>1`. The W-moment adapts [FLIP](../z131/FLIP.md) §§3.1–3.2's pivot and packing method (FLIP reviewed at `c34429bf1` and `5adf09fca`; the single-root weights and normalization here were checked separately in reviews A–C below). Application relative also to [HUB](../z132/HUB.md) §§1–5 with its §0 inputs, including Dirichlet GRH and Hughes v1 proof internals as adapted there (unrefereed). Pre-z133 repository inputs at `64dabdfcc`. No effectiveness or priority claim.

Result (§4): Near the entropy limit with fixed slack, CRT switches give relative counts in every arc and simultaneous coprimality exclusions against **any** `O(w²)` primes chosen after the switch data. Label: PROVED relative to elementary moments, Sperner's inequality, Mertens, CRT and the three-row idea in [ONETAG](ONETAG.md) §5 (`1f8b93247`); the grid assertion is separate from the arithmetic transfer.

Result (§§5–6): At each sufficiently large hard prime, for any prescribed prime `L^.04<g≤2L^.04` the two middle minima `2g a` and `a` with common second slot and **full common credit H** can be placed between the same two unrestricted minima, with a final credit covering **both**, for `≥X L^−.20` distinct a. At the last slot the companion has minimum debt `c/2` and maximum credit `as/e` with `e≥exp(w^{3/2})`, so it covers neither a nor `2g a`. Label: PROVED relative to §4, Brun–Titchmarsh, [CHARGE](../z129/CHARGE.md) §3, [HUB](../z132/HUB.md) §§1–5, [MESH](../z131/MESH.md) §§2–3, [COVER](../z131/COVER.md) §§1–2, [DUAL](../z131/DUAL.md) §§1–4 and [CORREL](../z131/CORREL.md) §§1–5 (all at `64dabdfcc`) and their §0 inputs as adapted below, including unrefereed Dirichlet GRH and Hughes v1 proof internals. No external verification. The companion positions use [SMALL](../z131/SMALL.md) §§1–3's first rational drop, not a new identity for integral solutions. Numerically vacuous: already the grid proof takes a fixed moment q far larger than `2^(2K)` with K of order the desired saving divided by the entropy slack; the switched primes must exceed a correspondingly large fixed power of L.

Result (§7): On the surviving terminals, among all strict moves keeping **any one** denominator with quotient `h≤X^θ` and debt change of affine height `≤X^β`, `θ+6β<1`, only that half-debt companion is possible; it cannot cover a. The `O(X^{1−η})` deletion depends on fixed `(θ,β)` and is uniform over s, e, y and the affine coefficients. Label: PROVED relative to §§1,5–6, including (2) at z=1, the [CHARGE](../z129/CHARGE.md) §3 lock via §5, the classical two-unit-fraction criterion and the elementary divisor bound.

Scope: §§1–3 are absolute upper bounds on **distinct incoming debts**, not sharp price laws. Type I's limiting exponent `.37` sits **below** the old `H>8X L^.47`: Type I payments at or below H remain open. No lower bound on payment incidence; even one discarded b could pay. The Type I comparison does not simply pass to the thinner distinct terminal debts c. §4 is a grid lemma at fixed slack. §§5–6 give a fixed-p lower-bound count of unpaid minima on a **different** population: two parallel paths each of two strict drops, not three consecutive drops. Ineffective and numerically vacuous (inherited conversion margin about `2·10^−6` in §6.1). §7 is post-deletion only. No ES conclusion.

Review: Five independent cross-lab Opus reviews, all ACCEPT-WITH-FIXES in their respective scopes. Links to reviews and z133 sibling notes resolve on integration.

* At `b93aa04de`, [A](../../data/z133/xreview/REVIEW_MATCH_OPUS.md) `a38ba05d6` and [B](../../data/z133/xreview/REVIEW_MATCH_OPUSB.md) `940feb374` checked §§1–3 including the lift algebra, Type II counting, Type I inert test, divisor-weighted sieve and pivot argument, HUB interface and FORCE price; B also checked the HINGE/FREE comparison at statement level. Toy replays: A 3,380 I and 5,393 II lifts, B 1,974 I and 2,108 II, plus orientation tests.
* At `013465381`, [C](../../data/z133/xreview/REVIEW_MATCH_OPUSC.md) `5cce30a51` checked §§1–4 including the FLIP adaptation, grid moments, ONETAG §5 separation and exclusions, with 9,326 lifts of each type, 2,700 antichain checks and 200 toy CRT cubes. Not the subsequent arithmetic use of §4.
* At `0c47f3c7f`, [D](../../data/z133/xreview/REVIEW_MATCH_OPUSD.md) `0010bd48b` checked §§5–6: companion and diagram arithmetic, supply and transfer interfaces, exponents, constants and rank bookkeeping. Replayed 162 lock cases and 40 diagram examples excluding launch (38 matches; two `y=1` cases outside the hypotheses). Not a re-review of §§1–4.
* At `35aaec2e3`, [E](../../data/z133/xreview/REVIEW_MATCH_OPUSE.md) `f59687992` checked the delta from `0c47f3c7f`, including all of §7, the CHARGE interface and the edited earlier lines. Re-derived the split criterion and replayed (13) on 24,463 toy moves. Not the earlier sections in full.

No independent reproof of the upstream analytic inputs, asymptotic-scale computation, priority check or separate audit of the post-review fixes.

Triage: §§1–3 and §7 BARRIER-SCOPED (next credit; restricted shared-slot moves). §4: lemma/tool, NULL for STATUS. §§5–6: positive construction, NULL for STATUS; propose a WAVES line on (9).

STATUS delta: none.

|Screen|Where|
|---|---|
|F1 odd squares|The upper bounds are not positivity inputs. The HUB supply needs a split prime `3 mod 4` for `−p`, impossible at an odd unit square.|
|F2 numerator eight|The label `4C−1` and square coefficient 4 enter literally, with no claimed numerator-eight supply or payment at 131,241.|
|F3 composites|Primality gives the unit cancellations and enters HUB. No prediction at 4545.|
|F4 restricted|No positive solution, in particular none asserted on a restricted line at 409,2521,3361.|

Near squares are not excluded. All counts fix p, also in the auxiliary progressions; the input and comparison sizes both refer to integers, not to uniform residues at one chosen divisor. This is a restriction on shortcuts past B2, not a way around B2.

## 1. Two output tests

Let p be a sufficiently large prime in the six Mordell classes, `X=p^.05`, `L=log p`, `w=log L`. At any direct `k≡3 mod 4`, `0<k<p`, let `x=(p+k)/4`. Write a lift in either type as

    x=F d v,    u=d z,    (v,z)=1,    A=F d,    k | T+4F u²,
    T=1 (I) or p (II),       A credit,    z debt.

Thus `d=(u,x/F)`. Covering b means `b|A`. The lift need not minimize. Debt one is a payment: in II, `k h=v+d z²` gives

    4/p = 1/x + 1/(p h A) + z²/(p h F v),                            (1)

and in I, `k h=v+p d z²` gives `4/p=1/x+1/(p h A)+z²/(h F v)`. The respective congruences follow by multiplying the lift test by v, using `4x≡p mod k` and `(p,k)=1`. We test all new data, not a specified choice of F or an assumption of minimum debt on arrival.

**II.** Put `C=h A`, `n=4C−1`. For any `1≤Y≤p`, the number of positive integers b covered anywhere by a Type II lift with `C^(2/3) z≤Y` is at most

    Y p^{o(1)}.                                                     (2)

Use the three pair tests

    (F,d):    n k = p + 4F d² z²,
    (d,h):    n v = p h + d z²,
    (F,h):    n | 4p F h² + z².

The first two follow from (1)'s lift equations; multiply the second by `4Fh` for the third. Among `Fd,dh,Fh` one product is `≤C^(2/3)≤Y/z`. Choose z, the pair making that product, and a divisor n of the corresponding positive integer in these three tests. Then `C=(n+1)/4` determines the third factor, `A=Fd=C/h` is fixed and there are at most `τ(A)` choices of b. All integers have polynomial size in p. Summing `O((Y/z) log(2Y))` pairs for each z proves (2). In the payment case swap d and v with h unchanged to relabel the two p-slots *before* testing the credit; the swapped credit is `Fv`. At fixed small C even dropping coverage does not give a large supply of payable C: the same proof at z=1 counts C themselves.

**I.** For any fixed `0≤a<.5`, the number of `X<b<2X` covered anywhere by Type I with `A z≤X L^a` is

    ≤ X L^{a−1/2+o(1)}.                                            (3)

Here the choice of smaller side must be made before counting. Put

    k l=1+4F d² z²,    r=min(k,l) ≤ 3X L^a/√F.

Since `k≡−p mod 4A` and `kl≡1 mod 4A`, we have `A | N(r)` for one of

    N(r)=p+r,          N(r)=pr+1.

In particular both `F|N(r)` and `b|N(r)`. At every odd prime t dividing r, `−F` is a unit square by the product identity. This is a **condition on r**, not on the prime factors of b or on p. Fix `F≤L²`; apply §2 in the progression `F|N(r)` up to `R=3X L^a/√F`, with forbidden primes the odd t inert for `−F`. The bound is `(R/F) L^{−1/2+o(1)}` covering **all** eligible divisors b, without paying for `A/b` or z. Summing over F costs only `∑ F^−3/2=O(1)`. When `F>L²` use `r≤3X L^{a−1}` and §2 without any progression or inert screen, costing `≤X L^{a−1+o(1)}`. This proves (3).

## 2. Short divisor intervals with a simultaneous exclusion

For either N above, `X/L²≤R≤X L²`, integer `1≤f≤L²`, take the progression `1≤r≤R, f|N(r)`. Its size is `(1+o(1))R/f`. Let M consist of primes from `L²⁰` to `Z=exp(L/w²)` and let S be **any fixed subset** of M, possibly depending on p and f. Write `s₀=∑_{t∈S}1/t`. Then

    ∑_{r in progression, no t∈S divides r} #{b|N(r) : X<b<2X}
         ≤ (R/f) exp(−s₀+o(w)).                                     (4)

Errors are uniform; the exponent means that for every fixed ε>0 one may use `εw` for all sufficiently large p. For the inert set in §1, `s₀≥w/2−o(w)`. Indeed the real character `χ(t)=(−4F/t)` (Kronecker symbol) modulo `4F` is nonprincipal even when F is square, since it is odd. At `σ=1+1/log Z`, periodicity and partial summation give `0<Lχ(σ)≪1+log(4F)`, where Lχ denotes the Dirichlet function. Hence

    ∑_{t≤Z prime} χ(t)/t ≤ log Lχ(σ)+O(1) ≤ O(log(2w)).

Use the absolutely convergent Euler product: prime powers beyond the first cost `O(1)`, and replacing the σ weights by truncated reciprocal weights costs `O(1)` by Chebyshev, using `∑_{t≤Z}(log t)/t≪log Z` and `∫_Z^∞ u^(−σ)/log u du=O(1)`. Removing primes below `L²⁰` costs `O(log w)`. Mertens gives `∑_{t∈M}1/t=w+O(log w)`, and M contains no conductor primes. This is only an upper bound on the signed sum, sufficient in this direction.

Here are details of the divisor loss in (4). Average uniformly over the progression **before** the exclusion. Factor `N=N_M N_o` by support on M and its complement. For each fixed `B≥1`,

    𝔼 τ(N_o)^B ≤ L^{o(1)},      𝔼 τ(N)^2 ≤ L^{O(1)}.               (5)

To check the first inequality directly, pack prime factors with multiplicity up to `X^.05` into successive maximal blocks of product `≤X^.1`. There are `O(1)` blocks since `N<X^22`; larger primes have bounded total multiplicity. Thus for an absolute integer J₀ large enough, `τ(N_o)^B ≪_B ∑_{d|N_o, d≤X^.1} τ(d)^{J₀B}` by submultiplicativity and taking a maximum block, allowing d=1. The probability of `d|N` is `≤2(f,d)/d` from the progression count (all the moduli are coprime to p). In the harmonic Euler product the factors at primes not dividing f cost in log `O_B(∑_{t≤X^.1, t∉M} 1/t)=O_B(log w)`. At `t^j∥f`, the factor is `≤(1+j)^{O_B(1)}` by summing also the geometric tail above j. Their combined cost is `τ(f)^{O_B(1)}=L^{o(1)}`. Including M gives the second inequality.

Delete the event that `N_M` is nonsquarefree or `ω(N_M)>100w`: its probability is `O(L^−18)` by summing `O(t^−2)` and using the unordered `⌈100w⌉`-prime bound `2(w+O(log w))^{⌈100w⌉}/⌈100w⌉!`. To justify deletion at the divisor weight, choose the fixed tail constant T₀ sufficiently large **after** the very large absolute exponent in the second bound of (5). On the event `Ω(N_M)≤T₀w` counting with multiplicity, expand `τ(N_M)^2=∑_{d|N_M}g(d)`, `g(t^j)=2j+1` multiplicative; all such d are `≤Z^{T₀w}=X^{o(1)}` and the resulting mean is `≤2∏_{t∈M}(1+3/t+O(t^−2))≤L^{3+o(1)}`. The probability of `Ω(N_M)>T₀w` is at most `2·2^{−⌈T₀w⌉}∏_{t∈M}(1−2/t)^−1` by counting divisors with `⌈T₀w⌉` prime factors, including repetitions, again at most `X^{o(1)}`. Thus the tail contributes `O(L^−10)` even at weight `τ(N)` by (5) and Cauchy. On `Ω(N_M)≤T₀w` use Hölder with exponents `2,4,4` on `τ(N_M), τ(N_o)` and the indicator of the deleted event. Its contribution is `O(L^−2)`.

Partition the coordinate range `[0,1−2 log w/w]` into a fixed number of successive blocks of equal width h₀, arbitrarily small. Use only M-primes in each block: the first actual coordinate `(log log t)/w` is at least `log(20w)/w`, so the missing initial interval costs `O(log w)` in harmonic mass. For a profile of distinct hits on N put `m_i=ω_i(N)`, `v_i=m_i/(h₀w)`,

    I=∑ h₀ D(v_i),     D(v)=1−v+v log v,     D(0)=1,
    Δ=max_{prefix} ∑ h₀ (v_i log 2−1),

including the empty prefix. The probability of this profile with the exclusion is at most `exp(−s₀−wI+o(w))`. Indeed `t|N` and `t|r` are distinct classes at each `t∈M`; each has cost `1/t`. A specified list of N-hits has the product of those costs times at most `exp(−∑_{t∈M}1/t−s₀+o(1))` for avoiding all other N-hits and the forbidden r-hits. Use upper Bonferroni to an even order above `10⁴w`: the independent-model remainder `≤(3w)^j/j!` at that order is negligible even relative to the no-hit product. All lists and expansions have `O(w)` primes `≤Z`, so summing the progression rounding over `p^{o(1)}` terms costs `p^{−.05+o(1)}` in total. The listed primes alter the unused mass by `o(1)`. Sum the lists with factors `∏_i (h₀w+O(log w))^{m_i}/m_i!` by Mertens; Stirling gives the stated bound. There are `L^{o(1)}` profiles.

Let W be the maximum number of squarefree M-divisors on N in any interval `(y,2y]`. As in FLIP §3.1, for each fixed `ε>0` and sufficiently small h₀ one has

    W ≤ L^{Δ+ε}

outside probability `O(L^−100)` on retained profiles, **without** conditioning on the exclusion. Here is the moment check. Count q ordered subsets (q arbitrarily large but fixed) with all log products within `log 2` of the first on the ordered hit lists, dividing by `∏ m_i!`. The cost of the listed primes is at most `2∏ 1/t`. For their q-row binary membership matrix project each column by subtracting its first entry and deleting the first row. Let `d_i` be the dimension over the reals spanned by projected columns in blocks i and later, appending 0. For fixed subspaces (finitely many), each block has `≤2^{(1+d_i)m_i}` matrices by coordinate projection. Choose independent pivot columns greedily from later blocks first; fixing all nonpivots confines each pivot log to an interval of bounded length depending only on q, by inverting a nonsingular minor with nonzero integral determinant. By Chebyshev its harmonic sum on block i is `O_q(L^{−(i−1)h₀})`. All nonpivot sums cost `≤L^{1+o(1)}` including the factorial division by the exponential series, padding each mass to at least 1. The saving exponent from pivots is `∑ h₀ d_{i+1}`; subtracting it from `∑ h₀ d_i v_i log 2` leaves at most `q(Δ+h₀)` by summation by parts. The mean of W to the qth power times the profile indicator is therefore `≤L^{100+q(Δ+h₀)+o(1)}` since `∑ m_i≤100w`. Markov with `h₀<ε/2` then q sufficiently large proves the assertion. This exceptional set costs `O(L^−2)` at divisor weight by the same tail split as above.

By (5) we may also discard `τ(N_o)>L^ε` at negligible divisor cost using arbitrarily high fixed moments. Each divisor of `N_o` translates the interval in W, so the remaining divisor weight is `≤L^{Δ+2ε}`. Finally `Δ≤I` since `D(v)−(v log 2−1)=2−v+v log(v/2)≥0` and D is nonnegative. The discarded `O(L^−2)` in normalized divisor weight lies below target since `s₀≤w+O(log w)` gives `exp(−s₀)≥L^{−1−o(1)}`. Summing the profile bounds and letting ε be arbitrarily small proves (4). ∎

## 3. Application and gap

At each sufficiently large fixed prime in the six Mordell classes of HUB §1 take the b of [HUB](../z132/HUB.md) §5: ≥`X L^−.13` distinct b with `(1,H) → (H,b) → (bs,c)`, `H/b>4 L^.47`, `s≤L^.27` and `c∈(X L^−.09,2X L^−.09)` (or the other row). Each level has an exhibited Type II unrestricted minimizer; coverage means divisibility of the preceding minimum into the exhibited credit. Old b has second slot `pH`, since `m=4H−1` and `m k₁=p+4H² b²/g`. It has **large** shift price `v=x₁/H=p^{.95+o(1)}`, not [HINGE](../z132/HINGE.md) §6's small height.

For each fixed `0≤a<.37` and `0<ε<1` the exceptional set depends on p, a and ε: deleting all b in (3) and (2) with `Y=X^(1−ε)` costs `o(X L^−.13)`, independently of how H, s, c and every target are selected. Thus on all but that absolute loss, paying b (`z=1`) in I requires credit `>X L^a`, paying it in II requires `C>X^{(3/2)(1−ε)}` in the covering orientation. The Type I comparison stops **below** the old `8X L^.47<H≤16X L^.47+1/4` by HUB §1 at `Z=L^.47`. It does not exclude matching H or even undercutting it, for instance with credit in `(X L^.37,H)`. In I with a new debt z just require `A z>X L^a` instead. In II even a next slot as small as `C=X^{1+o(1)}` requires new debt at least `X^{1/3−o(1)}` in the sense of each fixed power margin. The latter is compatible with the supplied c. Bound (2) also fits any `X^{1−o(1)}` **distinct** terminal c: in HUB §5's second row divide the count of distinct `(c,e)` by the number of possible e, at most `exp(100w L^τ)=X^{o(1)}` from the stated medium prime count. This division does **not** justify (3) on that population.

For orientation-specific retention the obstruction is even simpler, independently observed by [RELEASE](RELEASE.md) §4 (`2a483f9d0`; see also its §6 for the z=1 small-C count). Write `C₀=H` or `bs`, incoming debt `y=b` or c, coefficient `e=g` or e respectively, so `4C₀−1 | y²+4pe`. In the orientation keeping `pC₀` second, a Type II payment covering y forces `y|C₀` even with no nesting of old credit. Then `j=C₀/y=L^{O(1)}` and `4C₀−1 | 1+64pe j²`, leaving only `p^{o(1)}` possibilities by the divisor bound. Indeed for `y=b`, `e=g≤2L^.0679` runs over HUB §1's Γ and `j≤16L^.47+1`, giving `≤#Γ·(16L^.47+1)` pairs. For `y=c` use HUB §5's `ω_{M′}(b)≤100w`, `τ=1−10^−7`: `e≤exp(100wL^τ)=X^{o(1)}` and `j≤2L^.37`, giving `≤exp(100wL^τ)·2L^.37` pairs. Each c and j recovers `b=jc/s` with only `L^{O(1)}` choices of s, so the count at b is still `X^{o(1)}`. This uses actual coefficient bounds, not an independence assumption.

The tests differ from [FORCE](../z132/FORCE.md) §1: its shift price is `hv` at our output, not `Az=Fu` or `C=hA`. For example at `A=X^{1+o(1)}` one automatically has `hv≥v=x/A=p^{.95+o(1)}` in the sense of a lower power bound. In particular neither (2) nor (3) uses a controlled list of active low-price shifts. [FREE](../z131/FREE.md) §§1–5 rules out large overlaps of the **new level k** with old cofactors such as `c²+4pe` at almost all distinct odd COSINE landings. Here there is no assumption on that gcd or on sharing an old label, no oddness requirement, and a different cost cutoff. The Type I comparison is at the first b, not at FREE's landing. HINGE §6's rigidity has neither our deletion nor our price range and also needs nesting. No strengthening of those results on their full domains is meant.

Assessment: the thresholds are not expected to be sharp. They rule out cheap payments on a non-negligible fraction of these arrivals, not an argument targeting a single exceptional b. The unrestricted next level is still free. No test above precludes larger credits, the opposite payment type where its own cost allows it, or a single exceptional b. These populations consist of unpaid arrivals, not an average of ES solutions.

## 4. A reusable root sieve at fixed slack

This gives more than existence in one selected progression (compare [COVER](../z131/COVER.md) §§1–3). **All** the exclusions below may depend on the CRT shift, including one induced by large primes outside the model. The relative count is useful at small primes; for large primes [ONETAG](ONETAG.md) §5 has a much simpler separation argument than a many-row rank test, and we give its version here.

Fix `ρ,γ,δ,𝒜>0`, `γ+2δ<ρ log 2`. Take `m=⌊ρw⌋` distinct prime orders `t_i≥L^B₀` for a sufficiently large **fixed** B₀ depending on the parameters. Let `U_i` be independent, uniform on the **nonzero** grids of these orders. The statements below hold off probability `O(L^−𝒜)`.

**Arcs.** For every integer `1≤j≤L^J`, J fixed with B₀ also sufficiently large in terms of J, form the subset sums of the `j⁻¹ U_i` (inversion on each individual grid). For every arc of length `λ≥L^(−γ−2δ)` the count among `2^m` subsets is

    (1+O(w^−10)) 2^m λ.                                              (6)

Translations cost nothing. Endpoints may be chosen either way.

**Arithmetic reading.** Suppose that n is an integer `≤p^2`, that these primes divide n exactly once, and that actual integer roots in `[0,n)` run through one CRT cube, with all other digits fixed. Require that the roots are units modulo n and that the normalized orientation changes are the `U_i`, as in COVER (2). In the probability statement, n, the translation, and the other digits may depend on the shifts; the sufficient good event is on the grids alone. In particular no independence of the other local root conditions is required. Then for any interval I in `[0,n)` of length `nλ` with `λ≥L^−γ`, any `D≤L^δ`, `(D,n)=1`, and **any** list of at most `O(w²)` primes not dividing D, one can take a root in I divisible by D whose quotient by D is coprime to the entire list. More generally one can take the root in any class modulo D and avoid divisibility by the list. There are

    ≫ 2^m λ / (D log w)                                               (7)

such roots. Here we may take J a sufficiently large fixed constant depending on the parameters, then B₀ large in terms of J. The constants for sufficiently large L may depend on the implied list-size constant.

### 4.1. Proof of the arc estimate

For fixed j the grids retain their law. First use independent Haar shifts on the circle. Fix an arc of length `λ≥L^(−γ−2δ)/2`, put `N₀=2^m` and take the centered sum of its indicators over the **nonzero** binary rows. For its qth moment, q even and fixed even if very large, consider a q-tuple of rows as a binary matrix with rank d over the reals. The corresponding product of centered indicators has mean of magnitude at most `(2λ)^d`: any d independent rows have independent uniform circle sums (the integer map on tori is onto), and the other factors are bounded by 1. Its mean is zero if any row is outside the span of the others, by independence from all of them (equivalently, no character relation can involve this row).

There are `O_q(1)` possible column spaces, and a d-dimensional space contains at most `2^d` binary columns by coordinate projection. Thus after normalizing by `(N₀ λ)^q`, the total for `q−d≥K` is `O_q((N₀ λ)^−K)` for any fixed K. In the remaining nonvanishing tuples there is a row relation with all coefficients nonzero: the space of relations is not contained in any one coordinate hyperplane, hence not in their finite union. Complementing the binary entries at negative coefficients reduces the allowable columns to subsets with equal weighted sum for strictly positive weights. They form an antichain, of size `≤binom(q,⌊q/2⌋)≤C 2^q/√q` by Sperner. Combining with the previous column bound, for `q−d<K` we gain the extra factor `(C 2^K/√q)^m` over `2^{md}`.

So the normalized moment saves any fixed power of L: first choose K large using `N₀ λ≥L^{ρ log 2−γ−2δ+o(1)}`, then q large in terms of K and the desired saving. To return to the grids couple each Haar shift to the nonzero grid with error `≤2L^−B₀`. A nonzero row sum is Haar-uniform before rounding, so the error on each product mean is `O_q(mL^−B₀)` by the endpoint test. After normalization the total error is `O_q(mL^−B₀ λ^−q)`, small enough by the last choice of B₀. Markov at relative error `w^−10` costs `L^{o(1)}`. Use a union bound over j and both endpoints on a fixed mesh of step `≤L^(−γ−2δ−1)` with `O(L^{γ+2δ+1})` points, then sandwich arbitrary arcs. Add the zero row at unit cost. This proves (6).

### 4.2. Large moduli

For all primes `r>L^J` coprime to n, at most **two** cube roots can lie in the same class modulo r. This assertion costs `O(L^−𝒜)` in the grid law, for J and B₀ sufficiently large. Here “cube roots” means members of the CRT cube, not roots of a cubic equation.

Indeed fix three distinct binary rows. Group the differing coordinates by the singleton row, writing `B_i` for the product of the orders at which row i is the singleton. At least two groups are nonempty; permute so `B₂,B₃>1`. If the three integers agree modulo r, both `(y₂−y₁)/(rn)` and `(y₃−y₁)/(rn)` have distance to zero at most `1/r`. Modulo one these fractions are sums `Z₁+Z₂, Z₁+Z₃`: divide the differences by r by modular inversion on n and use the orientation changes with signs. Group 1 contributes equally in both. At fixed r the Z are independent, with a uniform reduced numerator over the corresponding `B_i` by CRT (zero at empty group). This necessary event can be tested using only the selected grids with `r∤∏t_i`, regardless of unobserved divisibility or translation outside them.

The first sum has a uniform reduced numerator over `B₁B₂>1`. Since zero is excluded, its probability of lying within `1/r` is `O(1/r)` without a rounding term, as `B_i/φ(B_i)≪1`. Given both first groups the other test costs `O(1/r+1/B₃)`. Union over at most `8^m` ordered triples and primes `L^J<r≤p²` costs

    ≪ 8^m (L^−J + w L^−B₀)

by Mertens. This proves the claimed adaptive bound. It is the difference trick in ONETAG §5 with a fixed outside orientation, without a prime-distribution step.

### 4.3. Exclusions

For an integer `j≤L^J` coprime to n the roots in I in any specified residue modulo j are counted by (6) on a translated arc of length `λ/j`, via `y=v+j u`. The arc for u is the reduction modulo n of `(I−v)/j`; for unit-modulus j=1 take I itself. There is no rounding in this correspondence. Even when `λ/j<L^(−γ−2δ)` the count is

    ≪ N₀ (λ/j + L^(−γ−2δ))

by enlargement. Ignore list primes dividing n (all roots are units). To impose the D-class and avoid every remaining list prime through `w⁴`, take upper and lower Bonferroni at consecutive orders near `100 log w`. Every product f tested satisfies `f=exp(O((log w)²))≤L^δ`; apply (6) at `j=D f` with the simultaneous class. The main terms are the independent product model with scale `N₀λ/D`: the truncation error relative to this scale is `≤(O(log log w))^i/i!` at order i by Mertens, and the summed errors from (6) are `O(w^−10 ∏_{r≤w⁴}(1+1/r))=O(w^−10 log w)` in the same units. The surviving fraction is `≫1/log w` by Mertens.

For larger primes `w⁴<r≤L^J/D` use the upper bound at `j=Dr`. The loss relative to `N₀λ/D` is `O(w²(w^−4+L^−δ))`. For `L^J/D<r≤L^J` ignore the D-condition and use the upper bound at j=r instead; the relative loss is `O(w²(L^{2δ−J}+L^−δ))`. For `r>L^J` use §4.2, losing only `O(w²)` individual roots. This proves (7). For the divisibility prescription one can even avoid **all** primes in the list on `y/D`, including primes dividing D: for squarefree product f the test `f|y/D` is simply `Df|y`, and for the largest primes `r>D` this distinction disappears. ∎

## 5. The same second denominator, with an exact price of release

Here the input is a label, not a prime-distribution statement. Take

    C=e d=X^{1+o(1)},      e squarefree, e=X^{o(1)},
    n=4C−1 | p e+y²,       y=X^{1+o(1)},      V=(p+4d y²)/n.

This notation means `C=X^{1+o(1)}`. Since `4ed≡1 mod n` and `(e,n)=1`, V is integral; `(V,y)=1` by primality. There are two direct Type II lifts with the same second denominator pC:

|direct level|x|coefficient, root|
|---|---|---|
|`k₊=V+4d y²`|`C V`|`e,2d y`|
|`k₋=V`|`d(eV−y²)`|`d,y`|

Indeed `n k₊=p+16 e d² y²`, `n k₋=p+4d y²`; the levels are `3 mod 4` and `p^{.95+o(1)}<p`. In particular x is integral as given. The second row is the first position `R/(4C)` in SMALL §2. Here is the full **minimizer** calculation at this companion level, including square factors. Write `d=f t²` with f squarefree and `a₀=(y,t e)`, `b₀=(y,e)`. At the upper level k₊ the displayed credit and unrestricted minimum debt are C and `2y` (also `(V,2)=1`). At k₋,

    minimum debt = y/a₀,     maximum credit among minimizers = d b₀.   (8)

In particular the companion can retain the **entire** credit iff `e|y`. Square factors in d can lower its debt further but cannot replace this divisibility. This does not claim optimality over other levels sharing pC.

For the proof use [CHARGE](../z129/CHARGE.md) §3 at both levels, at k₋ with reduced coefficient f and root `U=t y`. The congruence parameter `R=F u²` is at most `p^{.2+o(1)}` at either level, `x/k≤p^{.05+o(1)}`, the debt at most `p^{.05+o(1)}` and both left sides in CHARGE (2) at most `p^{.7+o(1)}`. In the reduced row the gcd `D=(U,x/f)=t a₀`, giving the stated debt, strictly above 1 by size. Every minimizer at k₋ is Type II with coefficient `f l²`, root `U/l`, and credit `f l D` for some

    l | (D, x/(fD)) = (t a₀,t(eV−y²)/a₀) = t b₀/a₀.

Here `(a₀²,eV−y²)=(a₀²,e)=b₀` since e is squarefree. Conversely every such l works: `D/l` divides both `U/l` and `x/(f l²)`, with residual factors coprime since `(U/D,x/(fD))=1`. The product `F u²` has not changed. This proves (8); all these minimizers have the same second slot pC because the level and the label are unchanged. The unreduced entry `d,y` of the table need not itself minimize in general; when `(y,C)=1` or `y=e a` with `(a,C)=1`, it does, of credit d or C respectively.

## 6. Rejoining two companion arrivals with one actual next credit

Fix a prime `L^.04<g≤2L^.04`, chosen **before** the auxiliary sampling. The bounds are uniform in g; the exceptional sets depend on g. At each sufficiently large hard p there are `≥X L^−.20` distinct `X<a<2X` with the following diagram in (exhibited credit, unrestricted minimum debt) notation:

    (1,H) → (H,2g a) → (a s,c)
    (1,H) → (H,   a) → (a s,c)                                     (9)

where the first and last levels in the two lines are identical, the middle levels share the second denominator pH, and

    8X L^.47<H≤17X L^.47,    g|H,   (a,H)=1,
    L^.37/2<s≤L^.37,         2g|s,  X L^−.005<c<2X L^−.005.

Thus **both** middle debts are covered by the same final credit. Neither shared-slot direction between the middle levels is asserted to be a whole-debt move; indeed `(a,H)=1` rules it out. At the final level one may in addition prescribe `c=2y` with y coprime to `H a s` and any list of `O(w²)` further primes after the label and correction have been fixed. With `e|a` the final squarefree correction, `e≥exp(w^{3/2})`, the corresponding half-debt companion (8) at the same second slot has maximum credit `as/e`: it cannot cover even a. This last result is a statement about one specified companion, not all exits.

**Arithmetic first.** Use HUB §1's first label `m=Pq=4H−1`, its split prime t for the first level, and the changed divisibility

    m | F(a)=p+g a².                                                (10)

At `k₀=(p+4H²)/t` the lift `F=1,u=H` (F here a coefficient) gives the first entry as in HUB §2. Apply §5 with `C=H`, `e=g`, `y=g a`. Its hypothesis `m|pg+g²a²` holds by (10), and `(a,H)=1` gives the middle entries with their exact credits. At `n_s=4as−1` use `n_s|4pe+c²` with `e|a`, `c=2y`; the upper row of §5 with `C=as` gives exactly the last entry. The lower row gives the last assertion; `e>s` implies `a∤as/e`. Sizes show all indicated arrows strictly decrease the minimum. The launch, middle and terminal labels are separated in size.

### 6.1. Supply at the *inverse* quadratic

Keep HUB §§1–4's block widths, quotas, `S=1−10^−8`, prime interval M, δ there (`δ_H<.061733`) and `Z=L^.47`. Our g is **fixed**, so (unlike HUB) there is no summation over small coefficients. For F of (10) let W be the maximum number of profiled divisors P in one dyad and one unit class modulo g, as in HUB. Write `μ` for counting a in `(X,2X)` divided by X, `ν(E)=∫_E W dμ`. The set A of a realizing the first two levels in **both** lines of (9) through (10) satisfies

    ν(A) ≥ L^{−.04−δ_H+o(1)}.                                      (11)

Here and below the same bound applies if a single admissible g is prescribed for each p. The changes from HUB are as follows.

* In the lower bound take P split for `−pg`, avoiding all primes below `L^B₀` for the large fixed B₀ in §4. The mass removed from the first block is `O_{B₀}(1)`; the factorial calculation in HUB §2 is unchanged on the log scale. Require q split for `−pg`, `32ZX/P<q≤64ZX/P`, `Pq≡−1 mod 4g`. At each prime of `Pq` the two roots of F are units, with the same splitting condition as `a²+4pg`. [MESH](../z131/MESH.md) §2 / HUB §2 therefore gives `≫ZX/(P g L)` such q, relatively uniform among units modulo P, separately with proportion `≫w^−4` satisfying the old t test. The uniformity is **before** imposing t. It uses moduli `p^{o(1)}` coprime to p, and projection by the twist ramified at p; the old t restriction excludes `t≡−1 mod g` as in MESH.
* Discard H with `ω(H)>w²`. Indeed among that many prime factors the smallest `⌈100w⌉` distinct ones have product `D≤H^{O(1/w)}=p^{o(1)}`. They force q in at most one class modulo D since `4H=Pq+1` and `(P,D)=1`. Counting all integers in place of primes, the cost is `≪(ZX/P) (w+O(1))^{⌈100w⌉}/⌈100w⌉! + p^{o(1)}` by Mertens. This is negligible even against the proportion `≫w^−4` above.
* Apply §4 to a cube varying `⌊.68 w⌋` primes in P, present since the number J of profile primes satisfies `J log 2/w→.472948…` (in particular `>.4729`). Use `ρ=.68`, `γ=.4703`, `δ=.0001` in §4, with fixed large failure saving, say 20. The normalized root switches of F have precisely the grid law over uniform units q modulo P: the inverse of `Pq/r` at each varied prime r gives the independent nonzero grid, as in COVER (2). The remaining orientations affect only translation. The target length `X/m≥1/(64Z)` suffices. Outside the exceptional q, after imposing t and the H cutoff, (7) with `D=1` and the primes of H gives `≫2^J/(Z log w)` actual a coprime to H, summing over disjoint fixed choices of the other orientations.
* Sum over P with the split-prime factorial weights of HUB §2; `w^{−4}/log w=L^{o(1)}`. For each a only `O(1)` primes `q≥p^{.05−o(1)}` divide F. For each such q all P are in a single dyad and one class `−1/q mod g`; hence the incidence weight at a is `O(W(a))`. This proves (11).

**Conversion.** Every set `μ(E)≪L^−.20` has `ν(E)≪L^−.101734`. Use HUB §§3–4's `I,Δ` for F with the unchanged quotas, not the higher prime floor imposed just for (11). The one-g bounds there give profile masses `≤L^{−I+o(1)}` and

    W ≤ L^{max(0,Δ−.04)+o(1)}

outside negligible ν-cost. To see the adaptation: F has two or zero roots of the same splitting type at each M-prime, so all single-profile CRT and second-moment estimates are unchanged, including the tail `∑m_i>100w`. In HUB (3)'s pivot proof `g` is prime of size `L^{.04+o(1)}`, so Brun–Titchmarsh at primes `≥L²⁰` gives `.04` instead of `.0679` per independent pivot. Nothing uses simultaneous profiles at different g. For `Δ≤.04` the cost follows from μ alone. For `Δ>.04` the exponent is at most

    −.04 + min(Δ−I, Δ−.20) + o(1) ≤ −.04−.061736+o(1)

by HUB §4's same tangent bounds at `I*=.19775`, using `.20>I*`. Summing the `L^{o(1)}` profiles proves the conversion. In particular an arbitrary such μ-deletion or `O(L^−.101734)` ν-deletion leaves `≥X L^−.20` distinct a by (11), also charging any putative smaller survivor set. The small numerical slack `−.04−δ_H=−.1017321…>−.101734` is inherited, not an effective statement.

### 6.2. The common next credit

Use `S₀={s:L^.37/2<s≤L^.37, 2g|s}`, fixed before a varies, of size `L^{.33+o(1)}`. Require `ω_M(n_s)=⌊.55w⌋` and negative label bit `(n_s/p)=−1`. As in HUB §5 apply [CORREL](../z131/CORREL.md) §§1,5 with its `A=B=1` and the Boolean test for exactly `⌊.55w⌋−K` hits in `P₀∩M`, none in `P₀∖M`. Its independent probability is `L^{−D_S(.55)−(1−S)+o(1)}` with `D_S(v)=S−v+v log(v/S)`. Thus except on μ-mass `O(L^−.20)` each a has `≥2L^.208` such s, since `.33−D_S(.55)−(1−S)>.2087`. The K bands lie in M eventually. CORREL §1 permits an arbitrary fixed multiplier set, so the restriction `2g|s` is included in this count.

We detail the rank charge since the **unweighted** HUB deletion alone is not enough here. Delete all a with any M-square dividing `n_s` or a common M-prime of `n_s,F(a)` for any of these s: the latter primes divide `16ps²+g` and each prescribes one class; the two losses together are `O(L^−17)` in μ by summing reciprocals or reciprocal squares over the indicated primes. As in HUB §5 one can require `ω(n_s)≤.551w` at every tested label, off μ-cost `O(L^−2)`. Indeed the untested primes through `L¹⁹` and above `X^{1/w²}` have reciprocal mass `O(log w)`; count products of `⌊.0003 w⌋` such divisors in each range, using the smallest primes if there are `>.0006w` in the upper range so that the products are `≤X^.51`. The unordered list bound saves arbitrary log powers. Likewise `ω(a)≤100w` and `ω_M(a)>.554 w` can be required. The former follows even by the same factorial bound on all primes up to `2X` (each product dividing a costs at most `2/D` for product D). For the latter the **joint** `F,a` profile mass is `≤L^{−I−D_S(v)+o(1)}` for `v=ω_M(a)/w`, by the same CRT proof as HUB §3 with disjoint lists (`F(0)=p`), and `W≤L^{I+o(1)}` off negligible ν-cost. Thus the loss is `≤L^{−D_S(.554)+o(1)}≪L^−.11` in ν.

For fixed s, failure of the sign columns of all M-primes of a to span the valuation-parity hyperplane on `n_s` at this profile costs

    ≤ L^{−D_S(.55)−.115}  in ν.                                    (12)

Indeed apply the proof of [DUAL](../z131/DUAL.md) §3, retaining F's full profile. Here are details for the changed F and growing block count. Failure gives a nonsquare `1<f≤√n_s` dividing `n_s`, with `(r/f)=1` at every M-prime r of a. This follows by taking a squarefree annihilator different from 1 and the squarefree part of `n_s`, then the smaller of it and its complement; the column products are positive by reciprocity. Fix f, costing a progression `1/f`, and let `j=ω_M(f)`, `m₀=⌊.55w⌋`. Outside f the lists `a` positive, `a` negative, `n_s`, F have masses `S w/2+O(log w), S w/2+O(log w), S w+O(log w), S w+O(w^.1 log w)` respectively by the same GRH prime-character estimates and Mertens; each F-block has mass `h_i w+O(log w)`. Here F uses `−pg`, and `(·/f)` is nonprincipal. Primes of f omit negligible reciprocal mass. The no-other-hit factor is `≤L^{−3S+o(1)}` since overlaps are confined to the primes just deleted. As in DUAL (5) use ordered lists and Bonferroni of order `10⁴ w` rounded up to even; each progression rounding is `O(1/X)`, with `p^{o(1)}` terms per f and `f≤p^{.025+o(1)}`. The F-block factorials give `L^{S−I+o(1)}` since there are `O(w^.1)` blocks of sizes `h_i w≫w^.9` up to constant factors. For a the list factor at `vw` hits is `(S w/2+O(log w))^{vw}/(vw)!`. For the label use `(S w+O(log w))^{m₀−j}/(m₀−j)!`. Summing `1/f` at j costs `≤L^{1−S+o(1)}(S w)^j/j!` by the harmonic Euler product. Convolution and Stirling therefore give the μ-cost at each joint profile

    ≤ L^{−I−D_S(v)−D_S(.55)−(v−.55)log 2+(1−S)+o(1)}

apart from the rounding errors. Multiplying by W above and summing proves (12) since `D_S(v)+v log 2≥S/2` and `.5−.55 log 2>.1187`. Losing `L^.208` labels thus costs at most `L^{.33−.208−D_S(.55)−.115+o(1)}≪L^−.11` in ν. All these losses fit §6.1.

At a remaining good label, reciprocity and negative bit put `−p` in the target hyperplane. Hence at least `2^{.003w−O(1)}` squarefree products e of M-primes of a give `−pe` square modulo `n_s`, by the column surplus and odd-prime lifting. Products below `exp(w^{3/2})` use `O(√w)` of at most `100w` primes and number `L^{o(1)}`. Keep any larger e.

Finally use §4 with `ρ=.549`, `γ=.376`, `δ=.001`, `𝒜=20` (failure exponent). The required `⌊.549w⌋` switches above its fixed floor `L^B₀` exist after deleting μ-mass `O(L^−2)`: the primes of M below that floor have reciprocal mass `O_{B₀}(1)`, so having even `.0005w` of them on a label costs arbitrary log powers by unordered lists. The transfer is COVER §2's CRT count. Specify the product J of the switched primes and e, each with `O(w)` prime factors and disjoint. The conditions `e|a`, `J|n_s` with exact first powers on J cost at most `1/(eJ)` in the residue model modulo `eJ²`. The second digits there make `n_s/r mod r` independent uniform units at primes of J, so the orientation changes for the roots of `y²≡−pe mod n_s` have the §4 law. Sum `1/(eJ)≤1` with total `≤∏_{r∈M}(1+1/r)^2≤L^{2+o(1)}` over the lists, and then over s. Rounding over `p^{o(1)}` choices and classes is negligible. Thus the failure costs `O(L^−16)` in μ without conditioning on any earlier choice. The y-interval has length `X L^−.005/2≥n_s L^−.376`. Apply (7) with D=1 to avoid the primes dividing Has and the extra list. This proves (9) and the companion loss. ∎

## 7. Sharpness against affine changes on the terminals

Fix `θ,β≥0` with `θ+6β<1`. In (9) discard at most `O(X^{1−η})` a for some η>0 depending on these constants. At **every** remaining terminal of §6 (including any of the permitted s, e and chosen y), consider a next direct lift of either type in §1 notation, with quotient h and debt z. Assume

* one denominator of its rational triple equals any one of the old denominators, **including the rational third slot**. The upper triple is `(CV, pC, peV/c²)` and its companion is `(d(eV−y²), pC, pC(eV−y²)/y²)`, with `C=as`, `d=C/e` and V as in §5;
* `0<z<c`, `h≤X^θ`, and for integers `1≤Q≤X^β`, `|T|,|U|≤X^β` one has `Q z=T c+U` (here T is a slope numerator, not a lift type).

Then its triple is exactly the companion in §5 at `k₋`, with `z=c/2` and maximum credit `as/e`. In particular **no** such step can again cover a. Starting at that companion there is **no** strict move of the same kind at these bounds (replace c by `c/2` in both the inequality and the relation). The classification survives fixed constant multiples in the height and quotient bounds. With `θ>0` and `β>0` the half-debt move itself is included for all large p. For zero intercept alone one may take `θ+4β<1`.

**Only the second slot can work.** Put `C=as`, `d=C/e`, `n=4C−1`. First discard all C admitting an ES solution containing pC. The fraction `n/(pC)` is reduced; the classical split criterion as in [EIGHTH](../z132/EIGHTH.md) §5 supplies `r t|C` and `n|p t+r`, since without p the factors sum to at most `C+1<n`. With `F=C/(rt)` the three divisibilities of (2) hold with d there equal to r, h=t and z=1. Hence at most `X^{2/3+o(1)}` such C, and each fixes a up to divisor-many choices. At either starting triple the direct x admits no ES completion by the CHARGE lock. Thus neither integral slot can be the new third slot (that would be integral), nor can they exchange roles since the direct one is below p. The same x cannot strictly drop, by the unrestricted minimum. In the upper triple the rational third slot `p e V/c²` has reduced denominator exactly `c²`, by `(c,eV)=1`; the analogous lower one has reduced denominator `y²` since the credit-d representation has `F=d, h=e, v=eV−y²` and `(y,C)=1`. Sharing it requires the old debt to divide z, precluding strict decrease. This leaves pC only.

**Elimination.** A new I lift sharing pC in the second position would have `n k=p(1+4F d′² z²)` by §1 (`d′` its gcd), impossible since `n,k<p`. A new II lift has

    C=F d′ h,       n | z²+4p F h²,        n | c²+4pe.

For the first congruence multiply `n k=p+4F d′² z²` by `4Fh²`. We can write `Fh²≡B/D mod n` at either

    (B,D)=(Fh²,1)     or     (h,4d′).

In particular `D` is a unit. Substituting the relation and eliminating c gives

    n | [D U²+4p(Q² B−D T² e)]² + 16pe D² T² U².                     (13)

Use the first pair if `F≤d′`, the second otherwise. At each h it costs `≤X^{1/2+o(1)}/√h` choices of the smaller factor since `F d′=C/h`. The e range costs `X^{o(1)}`. If the integer on the right is nonzero it has only `X^{o(1)}` divisors. Hence these cases cost at most

    X^{(1+θ)/2 + 3β + o(1)}

values of a since `a|C`. Omit one β for zero intercept. This is a fixed-p deletion even when all the coefficients are chosen adversarially. It also handles a move from the lower companion by doubling Q and U in the test on c.

At `T=0` the integer in (13) is `≥(DU²+4pQ²B)²>0`. For `T≠0`, vanishing forces `U=0` and `Q²B=D T² e`. Reduce the positive ratio `T/Q=z/c` to lowest terms, permitted by homogeneity. Then `Q>T` and `Q|c`. The first pair is impossible since `Q²|e` and e is squarefree. In the second pair `Q² h=4 d′ T² e`. Thus `Q²|4 d′ e`. Since `c=2y` and `(y,2C)=1`, necessarily `Q=2`, `T=1` and `h=d′e`. Consequently `F d′²=C/e=d`, so `k=(p+4d y²)/n=V`, the half-debt companion. Its first two slots determine the third. There is no strict move left starting from that companion under the stated tests. ∎

This controls a different aspect from [LAST](../z132/LAST.md) §§8–10 (whole components at special splits of `p+16`, with p varying), [SMALL](../z131/SMALL.md) §2 (all smaller debts under a small-debt hypothesis), or [FREE](../z131/FREE.md) §6 (small projective changes). Here c and C are both `X^{1+o(1)}`. The shorter of F and d′ is what allows an affine test even when the new coefficient itself is not small. Strict pC-sharing moves with unconstrained z are not excluded and may be plentiful (heuristically, look at roots of `z²≡−4pFh² mod n` below c). Only low-height affine changes are classified, after a power-saving deletion; even such correlations are common at toy sizes in [review E](../../data/z133/xreview/REVIEW_MATCH_OPUSE.md). No restriction is proved here for arbitrary debt changes, very large h, or a move sharing none of the denominators.
