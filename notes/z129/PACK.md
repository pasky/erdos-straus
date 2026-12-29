# PACK — pairwise prime separation and three squarefree denominators

## §0

Result: At almost all primes p there are `(log p)^{3+o(1)}` distinct Type II solutions with **all three denominators squarefree** whose prime supports are pairwise disjoint between triples outside `{2,p}`. Every odd prime factor other than p can simultaneously be required to exceed any fixed power of log p.

Label: PROVED relative to the private-prime construction of [RELAY](RELAY.md) §§2–4 at `397dfcfb6` (maximal-endpoint Bombieri–Vinogradov, Brun–Titchmarsh, Mertens, divisor bound, CRT), PNT and for sharpness Elsholtz–Tao Thm 1.1. Ineffective. No priority claim.

Scope: In prime probability on a dyad, not at every p. Log exponent for the maximum packing; not an asymptotic constant or a new ES exceptional-set estimate. A prime may divide multiple slots in one triple, as the reciprocal equation requires. The normalized middle and last slots are even. No claim for an arbitrary local target at the same time.

Result (§4, PROVED rel. §§1–3 and Elsholtz–Tao): At almost all primes p it takes `(log p)^{3+o(1)}` other odd primes to block **all** ES solutions by forbidding them in the denominators. The forbidden set can be chosen after seeing all solutions; no restriction on its largest prime.

Review: pending.

Triage: RECORD (repository comparison).

STATUS delta: In §1D, almost all primes have a family of `(log p)^{3+o(1)}` Type II triples all slots squarefree, pairwise disjoint prime supports outside 2,p, other primes larger than any preassigned fixed power of log p.

|Screen|Where|
|---|---|
|F1 odd squares|The negative sign at m in §1 fails on squares: `m≡−1 mod 4g`, `m|p+4gd²` imply `(−p/m)=1`.|
|F2 numerator eight|The numerator 4 is used in the square congruence and the parity of the exact solutions. No numerator-eight implication.|
|F3 composite|Counts transfer over integers; the lower conditional mean uses unit digits, guaranteed at the intended primes, not arbitrary composites.|
|F4 restricted|Not a prediction of ★ or II₁, or at specific small primes.|

**Idea.** [FILL](FILL.md) prevents repeated *denominators* by spacing. Here we first forbid small odd primes by a sieve **inside** the conditional mean. The resulting full primorial need not be a short period. We therefore truncate only in transferring the low moments. A different estimate for large primes uses the fact that a prime common to two moving factors must divide a small determinant. All tests are in one actual triple; the price is averaging over inputs.

## 1. A rough table

Write `H<p≤2H`, `U=log H`, `V=log U`. Fix `K≥100` arbitrarily large, `Y=U^K`. Take `L=c U`, `Z=exp L`, for a sufficiently small fixed positive c (say `10^{−5}`). Use the terminal case of RELAY:

    Z^.01≤g,d≤Z^.02,     Z^.001≤s≤Z^.002,      Z<r≤Z² prime,
    m=sr=4gdj−1,          p≡−4gd² mod m,         C=(p j+d)/m,
    x=g d C,               y=p g d j,              z=p g C j.              (1)

Here g,d,s are pairwise coprime odd integers, g squarefree, with no odd prime factor through Y. Require `j≡2 mod 4` and exclude odd primes through Y from j and C as well. At a hit, C is integral since `4gdj≡1 mod m`; C is odd, and `p∤gdCj` by size (`x=(p+k)/4<p` where `k=(p+4gd²)/m`; `j<Z³`). Equation (1) gives `4/p=1/x+1/y+1/z`, `x<y<z` since `C>d` and `x<p<y`. Distinct successful r give distinct triples since `4y/p−1=m` and `s<Z`. By the size bounds here and below, the comparison with p holds even as c is decreased.

**Conditional count.** Use independent uniform CRT digits for the input at all relevant prime powers. Expose all digits at primes ≤Z. An index `(g,d,s,r)` is eligible if the conditions in (1) hold except possibly the private event `p≡−4gd² mod r`. Test C at small odd primes l via `p j+d` since m is a unit there. At a fixed private r, successes are disjoint: its residue determines the positive `4gd²<r`, then g,d by squarefreeness, then s since `s<4gd` and `sr≡−1 mod 4gd`. Let N be the count of hits and Λ the sum of `1/r` over eligible indices. Thus `E[(N−Λ)²|small digits]≤Λ`. We claim, for an absolute B,

    U³/V^B ≪_K Λ ≪ U³ V^B,                                            (2)

where only the upper bound is required on nonunit small digits. The upper bound follows directly from RELAY §2 with the additional restrictions dropped: for fixed d,s the g progression costs `O(L/s)` in harmonic weight, for fixed g,d,s the reciprocal r sum costs `O(1/φ(4gd))` by BT, then sum over d,s.

For the lower bound assume unit digits. In addition require `p+4gd²≡0 mod 3`, fixing one unit class of g. For fixed d,s the condition `s|p+4gd²` fixes one unit class mod s. These classes are independent. In the stated ranges, d has allowed harmonic mass `≫_K L/V`; for each such d, s has mass `≫_K L/V`; then g has mass `≫_K L/(sV)`. Here and below a fixed power of V in place of V would suffice. To see the three estimates, sift each dyad by odd primes `≤Y` excluding 3 if a class there is already given, and include the oddness test. Ordinary inclusion–exclusion through an odd order just above `100V` suffices: the sum of the densities is `O_K(log V)`, the next omitted elementary symmetric tail is `≤U^{−100}` eventually, and the total number and size of divisor terms are `exp(O_K(V²))=Z^{o(1)}`. Mertens gives product `≫_K1/V`. For the extra coprimalities, primes above Y of a preceding factor remove fraction `O(U/Y)` plus `O(U)` rounding errors per dyad in the base progression. For g the squares of primes above Y cost `O(1/Y)` relatively plus `O(√D)` errors on a dyad of size D; primes dividing the modulus cannot occur. This proves the claimed harmonic lower bounds.

Now `j≡2 mod 4` fixes a unit class of r modulo `16gd`. At each odd `l≤Y`, j runs over all residues except `1/(4gd)` in the unit classes of r. Exclude j equal to zero or `−d/p`; at 3 the latter coincides with the already missing class. Thus the product of surviving fractions is `≫_K V^{−2}` by Mertens, since each factor for `l≥5` is at least `1−2/(l−1)`. Apply odd Bonferroni as above on these prime exclusions. Each term costs at most `2^{ω(a)}` reduced classes modulo `16gd a` for squarefree a supported through Y, `a≤exp(O_K(V²))`. The reciprocal-prime main term is `log 2/φ(16gd)` times at least the indicated product minus negligible truncation error.

For clarity the BV error remains `O_{K,N₀}(U^{−N₀})` for any fixed N₀ **after summing**. The reciprocal progression errors `E(q)` satisfy `Σ_{q≤Z^.11} E(q)≪_{N₀}L^{−N₀}`, `E(q)≪1/φ(q)` as in RELAY §2. For `q=16gd a` the total multiplicity at this q is at most

    T(q)=τ(q) Σ_{16gd a=q} F(g,d),    F(g,d)=#{s≤Z^.002 : (s,2d)=1, s|p+4gd²}.

The large number of sieve coefficients does not occur outside the divisor weight. Indeed `Σ T(q)²/φ(q)≪ U^{O(1)}`: Cauchy over the `≤τ(q)²` factorizations, `1/φ(q)≪V/q`, then Cauchy separating the fixed divisor powers from `F⁴` with measure `1/(g d a)`. Fixed divisor moments have polylogarithmic harmonic sums by Euler products. For `F⁴`, each four-tuple fixes at most one class for g modulo the lcm `w≤Z^.008`, hence costs `O(L/w)` harmonically; sum `τ(w)^4/w` as in RELAY. Cauchy with BV proves the error claim. Combining main terms proves (2).

## 2. Transfer despite the large small-prime product

The full periods for `l≤Y` are too big to transfer directly. Expand `(N−Λ)²` as a sum over two indices, each containing its small tests and `1[p≡−4gd² mod r]−1/r`. For the **product** of the two small tests, retain the two s congruences, all index-only tests (notably j rough) and any mod-3 conditions, and bracket the remaining C roughness indicators jointly by Bonferroni through consecutive orders just above `100V`. We apply this separately after expanding the two centered factors into four terms with signed coefficients. The case `r=r′` is included.

In the CRT model, conditional on the s and private congruences of any one such term, the remaining primes `5≤l≤Y` are independent; each has at most two forbidden residues, since j,j′ are units there. Thus the total bracketing gap in expectation is at most `U^{−100}` times the sum of the absolute base weights, for large H. That sum is `O(U⁶ V^{O(1)})`: ignoring all marked primes, the unrestricted count with only the s and private tests has first and second moments of this order or smaller by the upper bound of (2) and the conditional Bernoulli argument. The same applies to the mixed terms with a `1/r` in place of the private indicator. This argument uses disjointness for the **untruncated base** count, not independence of two arbitrary indices at the same r.

Each truncated term transfers to the H integers with error at most twice its period divided by H. There are fewer than `Z⁶` ordered pairs of indices, all base periods ≤`Z⁵` up to an absolute constant, and the truncation uses `Z^{o(1)}` terms of additional period `Z^{o(1)}`. Thus the total error is `O(H^{−.8})`, and the two brackets give

    E_interval (N−Λ)² ≪_K U³ V^B.

Consequently outside `O_K(H V^{3B}/U³)` prime inputs we have `N≫_K U³/V^B` by (2). We used all integers in the transfer, and only at the end used that these prime inputs have unit small digits. This leaves `o(π(H))` exceptions.

## 3. No collisions at large primes

We show that on almost every input prime **all** the surviving hits can be kept. In upper bounds below retain the original ranges and g squarefree but we may drop the small-prime exclusions. Constants are absolute. Write `A=gdj` for the index-only part. A fixed index occurs with probability `1/m+O(1/H)` in the integer interval, ignoring roughness of C, by its one congruence. A pair occurs with probability at most `1/[m,m′]+O(1/H)` when compatible, with brackets denoting lcm. The sum of the compatible weights `1/[m,m′]` is `≪U⁶ V^{O(1)}` by the same CRT second moment. We use pairs of **distinct** indices; those with the same r cannot be compatible.

**Squares in A.** Even over all positive `g,d,j≤Z³` with `4gdj−1>0`, the harmonic weight of `A` divisible by an odd square of a prime `l>Y` is `O(U³/Y)`: either one factor is divisible by `l²` or two by l. This bounds the expected number of hits with such a square since `1/m≪1/A` and the tuple determines at most one private r in range. The sum of rounding errors is negligible. At 2, `v₂(A)=1` by construction.

**Two A's.** For later clarity here is an explicit uniform bound on the conditional reciprocal mass of hits with `l|A`, `l>Y`, given the small digits. If l divides g, at fixed d,s the g-class modulo s has harmonic cost

    ≪ L/(sl) + O(Z^{−.009})

by progression counting, with no solutions if `l|s`. For `l|d` use the ordinary harmonic sum on multiples of l, then the g-class as usual. For `l|j`, fixing g,d,s requires one progression for j of step sl (the index requires `s|4gdj−1`); `l|s` again impossible. On any j dyad starting at R, `R≫Z^.95`, its reciprocal r weight is at most `O((1/l+s/R)/(gd))`, since `r=(4gdj−1)/s`. Sum over the `O(U)` dyads, then over g,d with the s test as above. These estimates, dropping primality of r in the j bound, give conditional mass

    ≪ U^6(1/l+Z^{−.006}).                                             (3)

Here the `Z^{−.009}` errors in the first case are summed over at most `Z^.002` choices of s, using the BT bound in §1. Given the digits, a hit at one private prime is independent of every event at the other private primes. For each first hit there are `O(U)` possible l dividing its A. Thus by (3) the expected number of pairs sharing such a prime between A and A′ is `≪ U^{10} V^{O(1)}(1/Y+Z^{−.006})` in the CRT model, hence in the interval up to negligible rounding by the compatible-pair count. This treats also large factors that are private primes of other indices: divisibility of A by l is an index test only.

**Moving factors.** If `l>Y` divides C then `p j+d≡0 mod l`. If it divides j it divides d as well, already covered by the square test on A. Otherwise the extra condition `l|C` fixes one input class modulo `l^{1+v_l(m)}`. For the square test `l²|C` it fixes one modulo `l^{2+v_l(m)}`. Thus, outside A squares, the expected number of hits with a square in C is

    ≪ Σ_indices (1/(mY)+√H/H)=o(1/U),

summing the rounding error over `l≤√H` since `C≤H` here. For a common prime of A and C, `l∤m` automatically. Sum over the `O(U)` prime factors of A, gaining `1/l` on the base weight `1/m` (plus negligible rounding).

For an A–C′ collision between distinct indices `l∤m` by `l|A`, so even if `l|m′` the extra digit on the C′ side gains a factor `1/l` on the compatible-pair mass. Again there are only `O(U)` possible primes per pair. For a C–C′ collision the common l must divide

    d j′ − d′ j.

If nonzero this gives `O(U)` candidates. Use the extra digit on the side with **larger** `v_l(m)` (either if equal), gaining `1/l` even when l divides both labels. The total cost in these cases is `O(U⁷ V^{O(1)}/Y)` plus `O(U Z⁶/H)` in rounding.

If the determinant is zero, count the whole pair instead. At fixed ratio `j/d` the conditional reciprocal mass is `O(Z^{−.8})`: for each g,d,s there is at most one j, of weight ≤`1/Z` and at most `Z^.042` triples of parameters. Condition on the first private hit, then bound distinct-r companions by this estimate as for (3). Transfer again by the compatible-pair count.

All collision and large-square losses are `o(1/U)` in integer probability, hence negligible compared to the primes. We retain `≫_K U³/V^B` hits, with `gdjC` squarefree and with no odd prime shared by two such products. This gives the asserted disjointness outside 2,p and squarefree denominators. Elsholtz–Tao Thm 1.1 and Markov bound even the total number of Type II solutions by `U³ V` on almost all primes, completing the log-exponent comparison. ∎

## 4. Adversarial prime avoidance

At a prime p, let the blocking number of a collection of solutions be the minimum cardinality of a set of odd primes other than p meeting the prime support of **each** triple in the collection; take infinity if no such set exists and zero for the empty collection. No size or independence assumptions on the primes. At almost all p this number is `(log p)^{3+o(1)}` for all ES solutions and even for the subcollection of squarefree Type II solutions with no other odd prime through `(log p)^K`, K fixed. The same holds for any intermediate collection. In particular even forbidding an adversarial set of `⌊(log p)^{3−ε}⌋` primes in all slots at once leaves a solution of the restricted kind, for any fixed ε>0 and almost all p.

Indeed the packing forces the lower bound. For the other direction, apart from `O(log³ H)` primes in `(H,2H]`, no solution has support contained in `{2,p}`. In sorted order `x≤3p/4`, `y≤2px`, `z≤pxy` by bounding the successive positive remainders below. Thus each slot supported on `{2,p}` is `2^a p^b` with `0≤a≪log H` and `0≤b≤5`. Each of the `O(log³ H)` patterns forces a nonzero polynomial of bounded degree at p: in `4=Σ 2^{−a} p^{1−b}` even the constant terms alone total at most 3. Away from this exceptional set, choose one other odd prime per solution; by Elsholtz–Tao Thm 1.1 and Markov even all solutions number at most `U³ V²` at almost all primes. ∎

**Limit.** The packing separates the prime supports outside 2,p, not the inputs. In particular it does not guarantee a single private hit at a prescribed prime.
