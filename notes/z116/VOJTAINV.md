## §0

Result: Xu's inverse sieve cannot be fed by seven-chart profinite avoidance even with arbitrary tail signs: a single avoided profile defeats concentration for **all** arrays of size `k^(1−o(1))` with small vertical fibres, for every fixed nonconstant rational-function centre in the profile.
Label: PROVED rel. z111 BLIND, Mertens and Bézout (§1, adapting Xu's determinant; no dependence on the new AP theorem).
Scope: A concentration obstruction, not ES; in particular this does not model all the shifts of one size-constrained prime.
Review: none
Triage: BARRIER-SCOPED
STATUS delta: none

# VOJTAINV — inverse lines and reverse approximation

| Screen | Use |
|---|---|
| F1 odd squares | The obstruction is not a positivity argument. A constant square profile can give a genuine line (§1.4); this does not give a witness. |
| F2 8/131, 8/241 | No inference from mere avoidance to unusual clustering or high multiplicities. Such an inference would need to distinguish these full failures. |
| F3 4545 | No inference from a sign to a hit on Type II; 4545 is not a prime and misses that entire family. |
| F4 14 (★) prime zeros, 3361 | The trial graph below is not asserted to pay a mark. `data/z58/screens/star_prime_zeros.txt` and 3361 also rule out treating (★) or `II₁ ∪ I_q` respectively as universal at primes. |

## 1. Xu gate

### 1.1 What the input really is (source audit, Assessment)

[Shisong Xu, arXiv:2612.26206v1](https://arxiv.org/html/2612.26206v1), Dec 16, unrefereed, §4 Prop. 4.1. Fix `0<κ≤1, B≥1`. There are effective `δ₀>0,k₁,H₀,Z₀` depending on those two parameters. At `k≥k₁` one needs **one** set `P` of at least `κk` integer pairs `(f,i)` in `[1,k] × [0,k−1]`, at most `B` per f. At **every** prime `q≤k` except a set of total weight `∑(log q)/q ≤ B`, one needs

    i+τ_q = λ f  in F_q,   λ ∈ Λ_q,    1 ≤ m_q = |Λ_q| ≤ B(δ₀+q^(−1/14))q.       (X)

The centre `(0,−τ_q)` can vary freely with q, **not** per point. If `q|f` the centre itself is compulsory. The quantifier is containment, not avoiding `m_q` slopes, and `δ₀` need not tend to zero: the proof uses `(m_q+1)/q≤10^(−8)` above a fixed bound, then shrinks `δ₀` further in the final step. The conclusion is a line `i=v+αf`, `v=c/D` reduced, supporting `≥k/H₀` points with `0<D≤2H₀`, `|c|≤4H₀k`. At all retained `q>Z₀` both denominators are units, `v=−τ_q` and `α∈Λ_q` modulo q.

I checked the §4 argument: divisibility of a monomial determinant gives low-degree support, translation and Bézout remove nonlinear components, and a larger sieve in **short intervals of length H²** for lines with ≥k/H points gives common compatible primes of weight ≥(log H)/8. At `H=k^(1/5)` this forces equality of rich-line intercepts over ℚ; running again over the slopes at varying H gives `J(H)≤√H` such rich lines and hence one with bounded H. The final reduction at every retained large prime uses `(m_q+1)(k/q+1)` as an upper bound on the population of an incompatible line. I found no gap in those steps; I did not verify the entire AP theorem.

The substantive input **before** §4 in Xu is not the privacy of large prime factors alone. With `N_i=n+id`, primitivity gives privacy above k; a perfect-power hypothesis then forces each large valuation to be a multiple of the same prime exponent ℓ. Xu §§2–3 extract dense groups with `N_{i+s_j f}=f β_j x_j^ℓ` for fixed small coefficients and offsets. For large ℓ the Frey curves lower to bounded level. A common residual trace class, the trace-class bound and a degree-six j-map give (X) with `τ_q=n/d` and `m_q/q ≪ 1/ℓ+q^(−1/14)`. In contrast on the (★) trial graph `i=−p mod f`, `f≡3 (4)`, prime p, `f≠p`, `p∤f`, failure just says `i ∤ (f+1)/4`. The natural slope at `q∤f` is `(p+i)/f mod q`. Even taking f itself prime only forbids `τ((f+1)/4)` of the `f−1` unit classes of p (`τ` here is divisor count). This does **not** establish a common trace class or a width bound on the quotients.

### 1.2 A width test even after selecting the pairs (PROVED)

Here is a version avoiding dependence on the tiny unspecified constant and allowing thin selections and sparse prime bands. Write `ω(Q)=∑_{q∈Q}(log q)/q`. Fix `0<a<b<s<t<1/4` and `0<η≤1`. Inside `k^a≤q≤k^b` take **any** prime set Q and centres `τ_q`. Suppose

    max_{0<D≤k^t, |c|≤k^(1+t)} ω{q∈Q : c+Dτ_q=0 mod q} = o(log k).               (NC)

Here c,D are integers. For any P in Xu's box with `|P|≥k^(1−o(1))`, vertical multiplicities `≤k^o(1)`, and any slopes of sizes `m_q≥1` covering it as in (X) (not assuming Xu's width bound),

    ∑_{q∈Q} log q / max(m_q,ηq) ≤ (2+o(1)) log k.                                   (1)

In particular the primes with `m_q≤ηq` have weight at most `(2η+o(1)) log k`. Thus even a positive weighted band of *sufficiently* concentrated primes is impossible. The array can depend arbitrarily on the centres and on k.

**Proof.** Adapt Xu §4. Put `R=⌊k^s⌋`, `N=(R+1)(R+2)/2`, `S=∑_{j=0}^R j(R−j+1)`. A nonzero N-row evaluation minor of the monomials of total degree ≤R has absolute value ≤`N! k^(2S)`. For each q replace each column `X^i Y^j` by `X^i Y^(j−m_q h) F_q^h`, with `h=⌊j/m_q⌋`, `F_q=∏_{λ∈Λ_q}(Y+τ_q−λX)` lifted integrally. This is unitriangular in Y-degree. Its q-divisibility gives valuation at least `S/m_q−N`, which is `≥(1−o(1)) S/max(m_q,ηq)` uniformly as `m_q≤k^b=o(R)` (use sets without repeats). This proves (1) if the rank is full.

Otherwise P is on a curve of degree ≤R. For an irreducible nonlinear component over ℂ of degree r not fixed under conjugation up to scale, there are ≤r² real points. For a real one, divide the box into squares of side `w=⌈k^(1/4)⌉`; grid intersections and the leftmost point of each component wholly inside a square (`G=G_Y=0`) give `O(rk/w+r²)` occupied squares. Mark one point in each. For each nonzero displacement of sup norm ≤w there are ≤r² pairs by Bézout with the translate: invariance would force a line. Nonlinear components in all thus cost `O(Rk/w+R²w²)=O(k^(1−Ω(1)))`. Vertical lines cost `≤R k^o(1)`. Some nonvertical line therefore contains `n≥k^(1−s−o(1))` points with distinct f. Spacing gives `Di=c+Af` in integers with `0<D≤k^t, |A|≤k^t/2, |c|≤k^(1+t)` for large k (the primitive direction `(D,A)` has sup norm `≤k/(n−1)`). Except on the primes in (NC) for this c,D, each slope gives at most one class of f. Counting ordered pairs of distinct first coordinates coinciding modulo q and charging divisibility to their differences gives

    ∑_{q not excepted in Q} (1/m_q−1/n) log q ≤ log k.

The subtracted term is `o(1)` since `b<1−s`. The excepted contribution to (1) is `≤η^(−1)o(log k)`. This proves the assertion. ∎

### 1.3 Simultaneous seven-chart avoidance (PROVED rel. `notes/z111/BLIND.md` Thm A and Mertens)

There is **one** profinite unit x avoiding every ET class in all seven charts at every period, with arbitrary prescribed tail quadratic signs after the BLIND square prefix, for which (NC) holds for **every** fixed nonconstant `F∈ℚ(T)` at `τ_q=F(x_q) mod q`, whenever defined. Poles can be omitted; their weight on these bands is negligible. Thus the array needed in (X) cannot follow just from the corresponding profile misses and signs, even for arbitrarily chosen pairs, including the direct shifts and the reciprocal shifts. For instance take `a=1/20,b=1/10,s=3/20,t=1/5`: Mertens gives weight `(1/20+o(1)) log k`, and (1) contradicts Xu's `10^(−8)` for all but bounded omitted weight.

**Proof.** On the branching tree of BLIND sample each coordinate conditionally by normalized Haar measure on the permitted choices intersected with the required sign. Above a large enough prefix this intersection has measure ≥1/4 among units. The tree from BLIND §3 uses measurable exclusions and budget inequalities. For `F=U/V` in coprime integral polynomials, outside fixed bad primes, `U,V` are linearly independent modulo q. For each *primitive* `(c,D)` the conditional probability of `cV+DU=0 mod q` is `O_F(1/q)` by the polynomial root bound. This includes poles by using `(1,0)`. Up to k the probability of at least `L=⌈log k⌉` such primes beyond the fixed initial exceptions is at most

    (C_F ∑_{q≤k} 1/q)^L / L! = k^(−ω(1))

by summing over increasing tuples, with no independence assumption. Union bound over all pairs of size ≤k², then Borel–Cantelli and countability of F. Nonprimitive pairs cost at most `O_a(1)` additional prime divisors of the content in the band. Even `O(log k)` primes there have weight `o(1)`. ∎

### 1.4 Height lock and scope (PROVED consequences; Assessment of the gap)

* For an actual prime p, (NC) is automatic, e.g. `τ_q=p` when `k^(1+t)<p≤k^C` for fixed C, by counting primes in the band dividing `0≠c+Dp`. Likewise `τ_q=1/p` using `cp+D`. But this fact **alone cannot exclude a proof by contradiction**: deriving concentration from failure using the actual size and factors would be exactly the missing new input. The adversarial theorem concerns profiles, not that derivation.
* Conversely concentration at a small scale may not contradict anything. With p replaced by the all-1 profile (a unit square), `i=f−1` gives `λ=1, τ_q=1` for the whole graph. For any fixed k, primes `p≡1 mod lcm(1,…,k)` reproduce this graph and miss all ET periods ≤k. Xu's line is genuine. No assertion concerning larger periods.
* Replay: the proofs use no computations. Source locations are Xu v1 §§2–4 (especially (3.4)–(3.5), (4.1)–(4.5)) and the branching estimate in BLIND §§1,3. Nothing here rules out nonlocal centres chosen using the full factorization, or producing a Frey packet using a new 4-specific constraint.
