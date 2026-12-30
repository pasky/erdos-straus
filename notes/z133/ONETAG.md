# ONETAG — a common-mark deletion at the actual roots

## §0

Result: In [z132 QUADRATIC](../z132/QUADRATIC.md) the conditional descent only needs (A) for **`(U,K)=1`** on a narrow strip of **large** `ω(U)` (§7), and (B) only for `(R,K)=1`. At all but a small exceptional count of q in the prescribed progression, **simultaneously every prime off the label above the medium cutoff puts at most four actual outputs in each residue**. This permits adaptive exclusions and pairwise disjoint medium hit lists throughout a history, also on the growing scales of [REFRESH](REFRESH.md). Not a proof of the required two-sided discrepancy.

Label: PROVED relative to Brun–Titchmarsh (BT), Mertens and CRT in §§2,5; §3 uses QUADRATIC §2's grid lemma, [z132 SMOOTH](../z132/SMOOTH.md) (17) and its inputs including Dirichlet GRH. The selection implication in §§3–4,6 is CONDITIONAL on the forward and other inputs of those notes (§0 of each, at `64dabdfcc`, including their unrefereed analytic adaptations), (A) restricted as above and (B); the growing variant uses the corresponding scales and hypotheses of REFRESH §§1–4 at `d1473cfc5`, with (A′) likewise restricted. §7 proves the further restriction on (A)/(A′) using elementary moments, binomial interpolation and the cited model bounds.

Scope: Each prescribed sufficiently large hard prime, each fixed length or §6's growing length. One exhibited Type II minimizer at each selected level, not every minimizer of that level or a minimum across levels. No integral triple, effective onset or priority claim.

Review: none.

Triage: NULL (conditional-input reduction; no record).

STATUS delta: none.

## 1. Input and output

Take precisely the setting of QUADRATIC §§1–4 at a fixed prime `p mod 840 ∈ {1,121,169,289,361,529}`. Write `L=log p, w=log L, X=p^.05`; the length is fixed. At step `i≥2` take the incoming and next banks D,E, keys f and `g|D`, `F_g(c)=c²+4pg`. Use its medium set 𝓜, lower cutoff `L^{10⁹}`; there are `N=⌈w^.1⌉` blocks. Take a single profiled tag `(P,s)`: P has j distinct primes per block, `J=Nj∼w`, and one prime from each of the `⌈w^.3⌉` omitted bands, no others. Thus `2^{ω(P)}=L^{log 2+o(1)}`. Use its multiplier `S/2<s≤S`, `S=2^J exp(−σ_i)/E`, `σ_i=w^{(α_{i−1}+α_i)/2}`, `α_i=.99−.01/2^{i−1}`. Other restrictions, including `ω(s)≤w^.7`, stay in force. Let

    Q≍XS/P,   Q<q≤2Q prime,    q≡v (mod K),   (v,K)=1,
    Pq≡−1 (mod 4Ds),    b=(Pq+1)/(4s),
    C(q)={0<c≤2X : E|c, Pq|F_g(c)}.

Here K,v are as in QUADRATIC §1 including the base class modulo `4Ds` and up to `100w` extra medium q-marks. In particular `(P,K)=1`. We have `Q=p^{.05+o(1)}` and `KP=p^{o(1)}`. Put `C_l(q)={c∈C(q):l|F_g(c)}` for a medium prime `l∤P`. These are **actual** integer c and prime q. Define `H(P)=∑_q |C(q)|` and `H(Pl)=∑_q |C_l(q)|` on this same progression. We use both `0<c≤2X` and the smaller `c∈V_i=(X/4^{i−1},2X/4^{i−1})` below.

**Arithmetic transfer before averaging.** On an actual tuple with `b∈V_{i−1}`, `c∈V_i`, put `A=bs`, `u=(A/g)c`, `k=(p+4gu²)/(4A−1)`. It is integral by `4A≡1 (mod 4A−1)` and `4A−1=Pq|F_g(c)`, with `k≡3 mod 4` and `0<k<p`. Then `x=(p+k)/4=A V` where `(4A−1)V=p+(A/g)c²` and `(V,c)=1`. This gives Type II (`T=p,G=g`), credit `g(u,x/g)=A`, debt c. [CHARGE §3](../z129/CHARGE.md) (2) applies by SMOOTH §7: `gu²≤p^{.2+o(1)}`, `x/k≤p^{.05+o(1)}`, `k≥p^{.95−o(1)}`, both test left sides `≤p^{.7+o(1)}`. It gives an unrestricted minimum at k. The preceding whole debt b is covered; earlier credit and slots need not be kept. The additional output requirement is

    no l∈𝓜 divides both F_f(b) and F_g(c).                              (1)

## 2. At most four, with the progression kept

For each l, even if `l|K`, we have

    #{q: |C_l(q)|>4} ≪ Q/(L φ(K)) · 3^{ω(P)}/(ES l).                     (2)

In fact it suffices to count a repeated pair of signs at q and l, i.e. two distinct `c,d∈C_l(q)` with `c≡d` at both these primes. There are at most four residue pairs, and we may suppose that every prime of P splits; otherwise there are no c. All roots on P are nonzero and opposite in pairs.

Let B be the product of primes of P at which the two roots differ. Then `B>1`: otherwise `E q P l|c−d` is impossible by size. Since E is coprime to `qPl`,

    c−d = E q l (P/B) m,      0<|m|≪ B/(ES l).

For fixed B there are `2^{ω(B)}` choices of the **difference** modulo B, each a unit at every prime divisor. For each such difference and each m this determines q modulo B or is impossible. The class remains combined with `v mod K`, since `(K,B)=1`. BT costs `≪ Q/(L φ(K) φ(B))` per class, with `B/φ(B)≪1` by the sizes and number of the primes. There is no `+1` loss when summing over m because it is nonzero. Sum `2^{ω(B)}` over `B|P` to prove (2). In particular, as `|C(q)|≤2·2^{ω(P)}` by `E q P>2X`,

    H(Pl) ≤ 4 #{q} + O( Q/(L φ(K)) · 6^{ω(P)}/(ES l) ).                  (3)

This controls the high multiplicity contribution, **not** the occurrence of even one hit. For example, with `Λ(P)=2^{ω(P)}/P` when split, the model scale `M(Pl)=X Λ(P)ρ_g(l)/(l E L φ(K))` at a splitting l is of order `Q/(L φ(K)) · exp(σ_i) 2^{⌈w^.3⌉}/l`; (3)'s first term is far larger.

**Simultaneous adaptive version.** Except for `≪ L^{−100} Q/(L φ(K))` primes in the original progression, `|C_l(q)|≤4` for **every** `l∈𝓜` dividing `F_f(b)` at this q. Indeed no such prime divides P: multiplying by `16s²` gives the polynomial

    (Pq+1)²+64pf s²,                                                     (4)

whose constant is nonzero modulo each prime of P in 𝓜 by the omissions in SMOOTH §2. Use (2) directly on the `≤100w` marked primes of K. At an unmarked l the polynomial (4) gives at most two q-classes; impose each unit class in (2) by increasing K to Kl, with the same BT proof. This costs a further factor `≤2/(l−1)` and the sum of `1/(l(l−1))` is `O(L^{−10⁹})`. All moduli stay `p^{o(1)}`. The proof uses the congruence at the actual q in the difference step; it needs no distribution hypothesis for the location of that root.

## 3. Deletion on the forward population

Take just the base class `K=4Ds` in the adaptive version. When the incoming profile t is retained, there are `≤100w` primes to avoid. At most `400w` members of `C(q)` are then forbidden, unless q is exceptional in §2. By QUADRATIC §2's grid lemma on `V_i`, if q and P split, outside `O(L^{−20} Q/(L φ(K)))` further primes, that interval contains `≫exp(σ_i)` members of `C(q)` (it suffices to use one q root and one fixed band orientation). This is more than `400w`. The proof of the cited grid lemma tolerates the actual translation. Therefore on such tuples we may select c **after** the incoming t, the label and the correction g, with (1).

Here is the cost in the forward, unweighted exceptional-b measure of SMOOTH (7). For each `(P,s,g)` a q fixes at most one b and we need only boundedly many dyads. Dropping `φ(K)` in the denominator, summing over the splitting P by `∑1/P≤∑Λ(P)≤L exp(O(w^.98))` from SMOOTH (17), and then over at most `S 2^{d_{i−1}}` choices of `s,g` (`2^{d_{i−1}}=L^{o(1)}`), the new exclusions cost `≪X L^{−17}`. This fits (7), decreasing its absolute constant if needed since `I(t)<1` eventually. Thus (8) still holds with (1); as in QUADRATIC §6, after choosing one such c per offered pair and pigeonholing g the lower count is

    X/(DE) exp(−w I(t)−B_i−O(σ_i)),      B_i=(1−w^{−.02})w 𝒟(j/(hw)),

in the notation of SMOOTH §§2,4. The launch remains unchanged.

## 4. Why shared tests can be removed from (A)

In QUADRATIC §4 bound only nonregular tuples satisfying (1). Expand the positive q-majorant of its §3. For each resulting class K,v use the signed deviation `Z_ε` there with the primes of K removed as well as those of P. On a counted tuple this changes the statistic by `O(w L^{−10⁹})`: each medium prime of K marks a hit of (4), hence **not** of `F_g(c)` by (1). The threshold `T=wδ_i/(2(log w)²)` in that proof is unchanged, since the total centering error is still `O(w^.4)=o(T)` and the initial deviation exceeds `2T`. Now take the upper even moment over **all** `H(P)` pairs in that class, forgetting (1) after applying the threshold. In its expansion the nontrivial U satisfy `(U,KP)=1`. The independent centered-moment estimate and absolute coefficient bound of QUADRATIC §4 apply without change to this sublist. Thus its (5) for tuples satisfying (1) follows from (A) only off K. For the crowded bound (6), keep (1) for every counted tag up to the positive q-mark expansion in QUADRATIC §§3,5. A prime of R already divides `F_g(c)`, so it cannot be a medium q-mark for **any** of these tags. Discard marked terms with `(K,R)>1` as identically zero (`k₀` has primes below the medium and band ranges). Now drop (1) and use (B) only with `(K,R)=1`. The q-mark cost can only decrease since the expansion is positive. QUADRATIC §6 proves the claimed conditional iteration. In particular this does not charge a relative `exp(−w^.99)` error for an individual shared test: we changed the selection before taking moments.

**Screens.** F1: launch splitting at `3 mod 4` fails on odd unit squares; §2 is only an upper bound and need not fail there. F2: the lock uses `4bs−1` and the literal square coefficient 4, not a numerator-8 lift at 131 or 241. F3: prime p enters the gcd and inherited twists, no conclusion for 4545. F4: no payment on ★, López or II₁, in particular none predicted at 409, 2521 or 3361. All averaging is over auxiliary labels, primes and roots at this p, also for near-squares. This removes a prime-overlap cost in an unpaid descent, not the terminal B2 condition.

## 5. All extra primes simultaneously, without a q-mark

Here and in §6 also allow the REFRESH scales: `Q≍X_{i−1}S/P`, `X_i=X exp(−(i−1)w^.98)`, `2≤i≤⌊.009 log w/log log w⌋`, j, S, D, E, `σ_i` as in its (3)–(4). The c-range for an upper bound stays `0<c≤2X`. In the fixed-length version put `X_i=X/4^{i−1}` as before. In both cases write `A₀=X/(E Q P)≍X/(ES X_{i−1})=L^{−log 2+o(1)}`. All primes of P exceed `Y=L^{10⁹}` eventually (also in the omitted bands).

**Simultaneous separation.** For all but `≪L^{−100} Q/(L φ(K))` of the q in §1, the following holds for *every prime* `l≥Y, l∤Pq`, chosen even after finding the integer outputs. At most four members of `C(q)` lie in **any one** class modulo l. In fact at most two with any one prescribed q-root lie in any such class. No q-digit at l is needed; l may also divide K.

**Proof.** It suffices to take `l≤2X`. Fix three distinct outputs `c₁,c₂,c₃` in one class modulo l, all with the same q-root. Their sign rows on the prime divisors of P must be pairwise distinct since `E q P>2X`. Fix these three binary rows (at most `8^{ω(P)}` choices). Group the primes of P by which row differs from the other two. Call the product in group j `B_j`, ignoring primes where all agree. At least two groups are nonempty; permute rows to have `B₂,B₃>1`.

Consider the normalized differences `(c₂−c₁)/(E q l P)` and `(c₃−c₁)/(E q l P)` modulo one. They equal

    Z₁+Z₂,     Z₁+Z₃,

respectively, by CRT applied to `(c_j−c₁)/(E q l)` modulo P. Indeed at each prime t in group j the corresponding difference of residues is a fixed nonzero `d_t` (row 2 minus row 1 in groups 1 and 2, row 3 minus row 1 in group 3). The group-1 contribution is identical in the two differences. Here Z_j sums the terms `([d_t (E q l (P/t))⁻¹]_t)/t` on group j, modulo one. Both differences must have distance at most `2A₀/l` from zero.

Under uniform unit digits q modulo P the `Z_j` are independent uniform reduced residues divided by `B_j`, with zero for empty group. Thus `Z₁+Z₂` has a uniform reduced numerator over the denominator `B₁B₂>1`. As zero is excluded, the first distance condition has probability `≪A₀/l`, without a rounding term. Conditional on the full first two groups, the second has probability `≪A₀/l+1/B₃`. All ratios `B/φ(B)` for `B|P` are bounded. Hence the overall exceptional fraction modulo P, with the union taken **before** BT, is at most

    ≪ 8^{ω(P)} ∑_{Y≤l≤2X prime} (A₀/l) (A₀/l + 1/Y) ≪ L^{−100}

by Mertens. This calculation sums over l, not its residue classes: the class used by the three c's disappeared on subtraction. Transfer by BT in the unit classes modulo `KP`, using `(K,P)=1`. Finally there are at most two q-roots. ∎

In particular the worst mass that any one residue can capture among the `≫exp(.9σ_i)` genuine candidates below is `O(exp(−.9σ_i))` relatively. This is a maximum load, not a relative asymptotic on the much smaller model scale `1/l`.

## 6. History, adaptive exclusions, growing length

**Allowed extra choices.** At each step ending at `b_i`, `i≥2`, after seeing the retained incoming b and its chosen history, ban any set of `≤exp(.5σ_i)` medium primes from `F_g(c)`. The set is common to the offers for this parent; it may depend on the full offer list. Then, separately for each surviving offer, ban any `≤exp(.5σ_i)` pairs `(l, residue)` from c with `l≥Y` prime off `Pq`, even after seeing all the possible c. Select a c meeting the bans and (1) per retained offer. In REFRESH use its parent and offer cuts, making the list bans before the offer cut and the individual bans afterwards. Its conditional conclusion, including the final count of distinct debts, still follows with (A′) restricted to `(U,K)=1` and (B) to `(R,K)=1`. The fixed-length result of §§3–4 likewise permits the additional bans. In particular use the first bans to include the union of **all preceding** retained medium lists of `F_f(b)` along this history, of size `≤100rw`. Every two lists on the resulting history are then disjoint. No promise of disjointness between different histories.

**Proof.** On either scale use §5 and the grid lemma for `V_i`: the length times `2^J` is `≍exp(σ_i)X_i/X_{i−1}≥exp(.95σ_i)` eventually, since `w^.98=o(σ_i)` uniformly at the REFRESH steps. In that case the same grid proof applies as in its §2: `m²=o(w)`, arc length `L^{−log 2+o(1)}`, after rounding `2^J δ_arc≥exp(.7σ_i)`. Hence require `≥exp(.9σ_i)` candidates on the shorter interval and the simultaneous separation property, at the same `≪XL^{−17}` unweighted exceptional-b cost as in §3. It fits REFRESH (9) too since `X_{i−1}=XL^{−o(1)}` and `I(t)≤I₀+o(1)` with `I₀=2 log 2−1`.

We must not assume a banned label prime destroys only one correction. First exclude b admitting two different keys `g,g′|D` at the same s on the offered labels. For fixed `s,g,g′` the normalized count of such b in the full `D|b` progression is `≤L^{−2 log 2+o(1)}`. Indeed `4bs−1` then has **exactly** j distinct primes in each medium block (the other factors are in the bands and a giant prime), all split for both keys. Use the double-splitting estimate SMOOTH (9), retaining the small tests of its construction, and its unsigned CRT transfer, with the uniformities detailed in REFRESH §4. Equivalently, on the medium primes alone in the independent model the no-hit factor is `exp(−w+O(w^.98))`, and the both-split harmonic mass per block is `hw/4+O(w^.4)` by the three nonprincipal twists for distinct squarefree keys. Thus the factorial bound with j choices per block gives log cost `−2J log 2−B_i+O(w^.98)`, using `J=Nj`. Exact first powers are allowed as in the original labels. To transfer an upper bound use even Bonferroni at `10⁴ w+O(1)` on unlisted primes as in MESH §3; all moduli and numbers of terms are `p^{o(1)}` and the normalized rounding is `p^{−.05+o(1)}`. The mandatory lists and exclusions are evaluated on `4bs−1`, a bijective digit at the medium primes. Summing over `S 4^{d_{i−1}}` choices leaves normalized cost `≤L^{−log 2+o(1)}`, negligible in both forward exceptional budgets because `I₀<log 2`.

Now each medium prime divides `4bs−1` for at most one s, since `s≤S<Y`. Thus the parent bans delete at most `exp(.5σ_i)` offers in order to have them off P, before making any c choice. This is negligible in the offer bound `(2^{d_{i−1}}/E) exp(−B_i−O(σ_i))`, which still exceeds `exp(.6d_{i−1})` by the scale comparisons of SMOOTH (4) or REFRESH §2. All medium primes are below q. Each parent ban now forbids at most two classes of c; the same holds for each of the `≤100w` primes used for (1), off P by (4). By §5 these and the separate individual bans cost `O(exp(.5σ_i)+w)` candidates per remaining offer. Thus at least one choice survives on each, also if arbitrary offers were discarded under REFRESH's rule. No independence of the bans is used.

For the growing variant replace `Z_c` in REFRESH §3 by its sum off K. As in §4 this changes its value on (1) by `O(w log w/Y)`, since `max|z_v|≪log w`. The threshold can be decreased from `G_*/2` to `G_*/3` without changing the order in its (6). The independent moment and coefficient estimates of its (7) remain valid on the reduced list, so (A′) off K suffices for (6) **on (1)**. Equivalently one can assume (7) itself with the sum off K. Use this in the inverse-step upper bound with (1), dropping the further bans. In the crowded-label calculation use the same zero-term deletion as in §4. Thus all these selections incur no new logarithmic cost order in the induction. ∎

## 7. A narrow strip of high factorial orders suffices

There is a different way to remove **all** the one-extra-prime tests, not to prove them. In fact one can leave a gap at the bottom of the factorial expansion whose width is much larger than the width of the retained strip. The main obstacle to simply padding by extra hits is that tuples with few such hits could vanish under the new weight. We account for these tuples by an interpolation polynomial which is identically 1 at the low integer counts. This argument works in a single fixed q-progression, with no change to the actual observations.

**Claim.** In §§4,6 assume (A) or (A′) only for `(U,K)=1` and

    b₀ ≤ ω(U) ≤ b₀+2k,                                                   (5)

where `b₀=⌊w^.99⌋` and `k=⌊w^{(α_{i−1}+3α_i)/4}⌋` in the fixed-length case, `b₀=⌊w^.985⌋` and `k=⌊T_i/√τ⌋` in REFRESH (`T_i=wδ_i²`, `τ=log log w` there). Keep (B) off K. The corresponding conditional conclusions still follow. The bounds in (5) are within the original ranges since `k log w=o(b₀)`. There is no claim of comparability with other sufficient tests on *pooled* observations.

Write `m=m(c)` for the total distinct medium hits of `F_g(c)` off KP, `μ=∑_{l∈𝓜, l∤KP} ρ_g(l)/l=(1−w^−.02)w+O(w^.4)` by SMOOTH §2. Use `δ=δ_i` on the respective scale. In either case

    b₀²/μ + b₀δ = o(k),         k=o(wδ²),          log(1/δ)=O(log w).        (6)

For instance in the fixed case the exponent of `b₀δ` is `.49+α_i/2`, smaller than that of k by `(α_{i−1}+α_i)/4−.49>0`; `b₀²/μ≪w^.98`. In REFRESH `b₀δ=w^{.975+o(1)}`, `b₀²/μ≪w^.97`, `k≥w^.98` eventually and `k=w^{.98+o(1)}`.

Use the independent c-model on primes off KP with Bernoulli means `θ_l=ρ_g(l)/l`, denoting its expectation by 𝔼. Let `𝒮` be the sum over all actual pairs in `H(P)` in this q-progression. For a multilinear polynomial B in the hit indicators let `B⁺` be obtained by taking absolute coefficients. The consequence of (5) is simply

    |𝒮 B − H(P) 𝔼 B| ≤ M(P) exp(−b₀) 𝔼 B⁺                              (7)

when every nonconstant monomial has degree in (5), using the idempotence of the indicators. The constant term cancels, even when it is 1. We also use `H(P)≪M(P)` from the grid lemma as before. If P does not split there is nothing to show.

### 7.1. Low totals without a low-degree test

Let `f(x)=(1−x/μ)^{−2k}` for `0≤x<μ`. Use the forward difference operator `Δ` and put

    T(x)=∑_{0≤j<b₀} binom(x,j) Δ^j f(0),       B(x)=(1−x/μ)^{2k} T(x).

The coefficients `Δ^j f(0)` are positive: they are integrals of the positive jth derivative over sums of j unit intervals, or one may expand at zero. Thus B is nonnegative on nonnegative integers. Newton's finite difference identity gives `B(m)=1` for `0≤m<b₀`. In particular B as a polynomial of the indicators has **no terms of degrees 1 through `b₀−1`**: its coefficient on any set of d indicators is `Δ^d B(0)` by inclusion-exclusion. Its degree is at most `b₀−1+2k`.

Moreover `B(m)` is nonincreasing on integers `0≤m<μ`. Indeed the full sum through `j=m` in T is `f(m)`. Form probabilities given by these summands divided by `f(m)`. When m increases by one, the old summands are multiplied by `(m+1)/(m+1−j)`, increasing in j, and a new last term is added. Thus the probability of `j<b₀` cannot increase: this probability is B(m). For `m₀=⌊μ−.4wδ⌋` we have `m₀>b₀` eventually. On `m≤m₀`,

    B(m) ≥ B(m₀) ≥ (.3δ)^{2k} T(μ) exp(−O(b₀δ)).                         (8)

Indeed `binom(m₀,j)/binom(μ,j)≥exp(−O(b₀δ))` uniformly for `j<b₀` by product comparison. Here and below `binom(μ,j)` uses real μ and is positive.

In the model `𝔼 exp(t(m−μ))≤exp(O(μt²))` for `|t|≤1`, by independence. For `Z(m)=T(m)/T(μ)`, or `Z(m)=binom(m,b₀)/binom(μ,b₀)`, we have

    0≤Z(m)≤exp(O(b₀²/μ)) max(1,(m/μ)^{b₀}),     𝔼 Z(m)² ≤ exp(O(1+b₀²/μ)).

The first follows termwise by factorial comparison and the second from `log x≤x−1` and the exponential bound. The same exponential bound gives `𝔼 |m−μ|^{4k} ≤ (C k μ)^{2k}` by using cosh at `t=√(k/μ)`. Hence by Cauchy

    𝔼 B(m) ≤ T(μ) exp(o(k)) (C k/μ)^k.

For the absolute cost `𝔼 B⁺`, the coefficients of `T(m)` in the indicators are nonnegative (`binom(m,j)` is the jth elementary symmetric sum). Expand the other factor with `+` instead of `−` before making the indicators idempotent. This bounds `𝔼 B⁺` by `𝔼[(1+m/μ)^{2k} T(m)]≤T(μ) exp(O(k))`, using the same exponential and square-mean bounds. Consequently (7), (8) give

    𝒮 1_{m≤m₀} ≪ M(P) [ exp(o(k))(C₁ k/(wδ²))^k + exp(−b₀/2) ].          (9)

Here the division by `(.3δ)^{2k}` costs `exp(O(k log w))` against the absolute error. In the fixed case (9) is `≪ M(P) exp(−Ω(k log w))`, with the constant allowed to depend on the fixed length; in REFRESH it is `≪ M(P) exp(−Ω(k log τ))`. Thus even if *only* a lower tail on total extra hits is needed, this part works separately (also for any other fixed positive constant in place of `.4`, adjusting `.3`).

### 7.2. Pad the remaining profile moment

Now suppose `m>m₀`. Put `W(m)=binom(m,b₀)/binom(μ,b₀)≥exp(−O(b₀δ))=exp(−o(k))` in this range. For the centered sums Z of §4 or §6 (off KP), use

    B=W(m) Z^{2k}.

Every term has degree in (5) after idempotence, regardless of repeated indices. In the fixed case `𝔼 B ≤ exp(o(k))(C₂ k w)^k` by Cauchy, the square-mean bound on W, and the same centered moment at order `4k` as in QUADRATIC §4. In REFRESH it is `≤exp(o(k))(C₂ k G_*)^k` by the identical argument from its §3 with `4k` (the exponential parameter `√(2k/G_*)≤1/2` eventually). The absolute polynomial cost in both cases is `𝔼 B⁺≤exp(O(k log w))`: as W has nonnegative coefficients use `W(C log w)^{2k}(m+μ)^{2k}` before collecting, then Cauchy and the moment bound for `m−μ`. Thus (7) again costs `≪ M(P) exp(−b₀/2)` in absolute error.

After dividing by the lower bound for W, Markov at the thresholds of §§4,6 gives the same reductions as there. Explicitly, in the fixed case the main bound per sign vector is `M(P) exp(o(k))(C₃ k(log w)^4/(wδ²))^k`; in REFRESH per test it is `M(P) exp(o(k))(C₃ k/G_*)^k`, `G_*≫wδ²` on the tested profiles. The number of tests is `≤exp(O(w^.1 log w))` on either scale; the error and the loss `exp(o(k))` fit inside the savings of (9). This proves the claim. ∎
