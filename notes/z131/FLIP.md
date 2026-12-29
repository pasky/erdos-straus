# FLIP — a second strict whole-debt transfer to an exhibited lift, not necessarily a minimizer

## §0

Result: At each sufficiently large hard prime, one can take a strict transfer between two unrestricted direct minima, then pay the entire second minimum b at **one** small direct level k by lifts of **both** types of strictly lower debt. The three unrestricted minimum values strictly decrease. Only the exhibited lifts at k are guaranteed to carry b; they are not asserted to minimize there. The small-level sign matrix stays surjective even after deleting any `10⁻⁶ log log p` columns.

Result (§6): For fixed `K>0`, `0<γ<.60 log 2`, `L=log p`, the exhibited final lifts can have debt `≪ b/L^γ`. At `X^{1−o(1)}` arrivals, simultaneously for all compatible g of §6, a lift with credit x (not locked) has debt exactly c for **some** c in every open interval inside `(0,b)` of length `DkL^{−γ}` and every class mod D, `1≤D≤L^K`, `(D,k)=1`.

Label: PROVED relative to Dirichlet GRH (external Lean check reported in [z84 LIT_SCOUT](../z84/LIT_SCOUT.md) §2; unrefereed; deductions not formalized), its classical prime-character estimate, PNT, Chebyshev's upper bound for primes, Mertens, Stirling, CRT, Jacobi reciprocity, Hensel, Dirichlet approximation, the iterated Weyl–van der Corput inequality and second derivative test, Erdős–Turán, Bonferroni, Cauchy–Schwarz, Markov, summation by parts and elementary divisor bounds. The weighted rank theorem (1) does **not** use DENSE. The F-only variant of §3.1, including its progression version, needs only elementary CRT counts, the prime upper bound, Mertens and the moment argument there.

Inputs for actual arrivals: [DENSE](DENSE.md) §§1–3, in particular (1) and §1 definitions at `76f61b8d4`, including [CHARGE](../z129/CHARGE.md) §3. Opus [A](../../data/z131/xreview/REVIEW_DENSE_OPUS.md) `a3aeb2754` and [B](../../data/z131/xreview/REVIEW_DENSE_OPUSB.md) `10d970796` accepted with fixes; `a2037c810` and corrected `265005188` retain (1), W and the partition. No use of DENSE's optional comparison citing FLIP. For §6 also [COVER](COVER.md) §1 at `d0f247406` (random shifts including Cauchy–Davenport); Opus [A](../../data/z131/xreview/REVIEW_COVER_OPUS.md) `2708dcfcf` and [B](../../data/z131/xreview/REVIEW_COVER_OPUSB.md) `f7b6a218c` accepted with fixes, corrected `34d59edc1`. No effective onset or priority claim.

Scope: Jointly selected levels at fixed p. Not a favorable BIT bit, not a third unrestricted lock or an improvement on the known minimum-debt bounds **over** levels. The last credit need not retain the first one. In §6 the guaranteed windows have length `≥p^.04`; no individual c is prescribed, no minimum at k is identified, and debt one is not forced. No ES conclusion.

Review: Independent cross-lab Opus, all ACCEPT-WITH-FIXES. [A](../../data/z131/xreview/REVIEW_FLIP_OPUS.md) `169a9ec56`, [B](../../data/z131/xreview/REVIEW_FLIP_OPUSB.md) `e26ba6cfd` and [C](../../data/z131/xreview/REVIEW_FLIP_OPUSC.md) `f2dcaabf5` checked §§1–5 at `c34429bf1`: lift, pivot moment, packing, rank tests and final exponents by hand; A checked the arc in detail, B and C at exponent/sketch level, with varying coverage of Bonferroni/CRT errors. C also inspected DENSE's main deductions, not the underlying locks. Toy lift replays: A 1,479, B 957, C 3,072, plus reciprocity and constants. [D](../../data/z131/xreview/REVIEW_FLIP_OPUSD.md) `a5860798a` at `5adf09fca` checked the F-only variant (`56f6ae5e3`, `B|b`), §6 and COVER §1 line by line, spot-checked §§1–5, replayed 2,408 lifts and 458 CRT switches. No audit of GRH itself, asymptotic-scale computation, downstream uses or priority. Post-review edits, including the explicit arbitrary-class F-only corollary, not separately reviewed.

Triage: NULL for STATUS (pointwise partial descent).

STATUS delta: none.

|Screen|Where|
|---|---|
|F1 odd squares|No split auxiliary prime 3 mod 4 at launch. In the new test the product signs of the columns would also be positive at a unit square.|
|F2 numerator eight|The coefficient 4 is square, `4H−1` is used at launch, and reciprocity uses `k≡3 mod 4`; no even factor imposed or prediction at 131,241.|
|F3 composites|Prime p used for the sign projections and units. No prediction at 4545.|
|F4 restricted|Not an integral triple, let alone ★, López or II₁. No restricted prediction at 409,2521,3361.|

The counts do not require completed payments; all estimates hold with p fixed, including near squares. The last step of [SWAP](../z128/SWAP.md) §§3–4 also frees signs at a small direct level. Here there is already a strict drop to the incoming b, so one must both pay b and keep its actual arrival. At a large complementary label the product bit remains unknown. Instead we use a new denominator `x=bV` with **all** its prime factors in the range M below, including those of V. The rank estimate is charged at the same local-divisor weight that DENSE supplies. A final root would still have to divide the residual cofactor; no tied divisor is inferred from rank.

## 1. Statement and transfer

Let p be prime in the six Mordell classes. At a direct `0<k<p`, `k≡3 mod 4`, set `x=(p+k)/4`. For positive integers

    T=1 (I) or p (II),     G|x,     k|T+4Gu²,
    d=(u,x/G),     credit Gd,     debt u/d,

an unrestricted minimum is over both types, all G and all lifts at k. Debt one suffices for ES. Put

    L=log p,   w=log L,   X=p^.05,   S=1−η,   h=S/N,
    M=[L²⁰,exp(L^S)],   F=b²+4p,   V=⌈p/(4b)⌉,   k=4bV−p,   x=bV.

For `X<b<2X` the rest of the proof uses **this** small level k, so `0<k<4b<p` and `(x,k)=1` since `4x−k=p`. For §§1–5 first fix `σ=10⁻¹⁴`, then `C=⌈10/σ⌉=10¹⁵`, `Q₀=10⁵` in §3.2, then `0<η<2^{−(C Q₀+1)}` and `η≤.001`, then `N≥2000` (`h≤.0005`), then p sufficiently large. These are qualitative, numerically vacuous choices. Use the same η and N in DENSE (`η≤.005`); §6 may shrink η and increase N further. Use [DENSE](DENSE.md) §1's partition of M into N blocks by `β=(log log r)/w` in `((i−1)h,ih]`. A profiled P is squarefree, supported on M with exactly `⌊.60 h w⌋` primes in each block. Write

    W(b)=max_{y>0} #{profiled P dividing F : y<P≤2y}.

At k, take columns indexed by primes `r∈M` dividing x. The entries are the binary signs of `(r/l)` at the **distinct primes l of k**, including those outside M. All these symbols are nonzero since `(k,x)=1`. Call b good if there are at most `100w` columns and they span the full binary space **after deletion of any ≤10⁻⁶w columns**.

**Weighted rank theorem.** Uniformly for integers `1≤B≤L` at all sufficiently large p,

    ∑_{X<b<2X, B|b, b not good} W(b)  ≪  X/(B L^.13).               (1)

**Consequence.** Take `A=⌊.05w⌋`, `B=lcm(1,...,A)²≤L^.15` by PNT. By DENSE (1), at least `X/(2B L^.10)` total W remains at good **arrivals**. Thus there are `X^{1−o(1)}` distinct such b: even the crude bound `W(b)≤τ(F)=p^{o(1)}` suffices. For each, the first two Type II lifts of DENSE exhibit `(credit, unrestricted minimum debt)`

    (1,H) → (H,b),         H>4b.

At the common third level k, for **each** T, we now obtain a lift with

    b|credit,      debt ≤ 4b/(A+1),      Gu² ≤ p^(.2+o(1)).           (2)

Indeed choose a squarefree product g of the columns with `−Tg` square at every prime of k. We may prescribe in/out status for any `≤10⁻⁶w` columns first by subtracting their contribution and using the others. Write `g₁=(b,g)`, `g₂=g/g₁|V`. Lift square roots to get a unit z with

    z² ≡ −T g₁²/(4g b²) mod k.

Take `1≤λ≤A` and an integer ν with `c=|λz−νk|≤k/(A+1)` by Dirichlet approximation. Since `λ²|B|b` and `(b,k)=1`, `(λ,k)=1`; indeed every prime of k exceeds A. Thus `c≥1`. Put

    G=g λ²,        d₀=b/(g₁λ²),        u=d₀ c.

Here `(g,B)=1`, `Gd₀=b g₂|x`, and `k|T+4Gu²` by the displayed congruence. Hence `d=d₀(c,V/g₂)`, the credit is `b g₂(c,V/g₂)`, and the debt is `c/(c,V/g₂)`. Since `log g≤100w L^S=o(L)`, (2) follows. The two large levels are of size `≥p^{.95−o(1)}` and this one is `O(p^.05)`. The three minimum values fall strictly: `H>b>4b/(A+1)≥min debt at k` once `w≥80`. What we do **not** show is that a minimizing lift at k carries b in its credit or has the debt of the exhibited lift. Even the freedom to prescribe columns does not give `c|V/g₂`.

## 2. Two counting rules

We prove (1). All counts of b are normalized by `X/B`, with `X<b<2X, B|b`. Define

    D_λ(z)=λ−z+z log(z/λ)      (z≥0, 0 log 0=0),     ℓ=log 2.

### 2.1. Reciprocal arc

Fix `σ=10⁻¹⁴`. For every modulus `m≤p^{2σ}` the residues of `(b/B,V)` have the uniform law with absolute error `O(p^{−10⁻¹⁰})` per pair, in this normalization. Here and below the small exponents are just convenient slack. To verify this as in SWAP §3, restrict `t=b/B` to a progression of step m, length `Z≍X/(Bm)`. For frequencies `1≤j≤p^{10⁻⁹}`, the phase `jp/(4Bm t)` has size `Y` with `18.99<log Y/log Z<19.01` eventually. On the progression its derivatives of each fixed order i have constant sign and magnitude comparable to `Y Z^{-i}`. After 18 differencings with positive shifts at most `Z^.01`, the second derivative has magnitude between `Z^{-1.02}` and `Z^{−.80}` eventually, comparable throughout the summation interval for each choice of shifts, by repeated integration of the twentieth derivative. The normalized second derivative test gives `O(Z^{−.4}+Z^{−.49})`, in particular `O(Z^{−.3})`. The iterated Weyl–van der Corput inequality takes 18 square roots with loss `O(Z^{−.01})` inside each squared bound, giving `O(Z^{−.01/2^{18}})≪p^{−1.9·10⁻⁹}` since `Z≥p^.0499` eventually. Erdős–Turán through `⌊p^{10⁻⁹}⌋` gives discrepancy `≪p^{−10⁻⁹+o(1)}`. V modulo m corresponds to an interval of length `1/m` in fractional parts of `p/(4Bm t)`; the normalized pair error is at most discrepancy divided by m plus `O(B/X)` for progression rounding. In particular every CRT computation with moduli `p^{o(1)}` below has power-small error even after `p^{o(1)}` terms. With an extra divisor `f≤p^σ`, summing over all such f and all residue pairs still leaves a power saving.

### 2.2. Profiles

Use the counts of distinct M-primes of `x,k,F` in each block divided by `h w`, denoted respectively by `a_i,j_i,t_i`. We may discard the following exceptional sets at total W-cost `O(L^{-1})` in the normalization:

* A square of an M-prime divides one of `x,k,F`, or an M-prime divides two of the three. The arc probabilities are `O(1/r²)` per prime r, by `x=bV`, `k=4bV−p`, and the two or zero simple roots of F. The sum is `O(L^{-19})`.
* The total count of M-primes in the three lists exceeds `100w`. Off the preceding exceptions the event requires `⌊100w⌋` distinct prime hits. Summing unordered choices, their probability is at most `(5w)^{⌊100w⌋}/⌊100w⌋!` plus power-small error: the local hit probability is `≤5/r` and Mertens gives `∑_{r∈M}1/r≤w` eventually.

Indeed the second moment of W is `≤L^{6+o(1)}`: expand two profiled divisors but ignore their locations in log intervals. Their lcm is `p^{o(1)}`, and for each prime used there are three choices of membership and arc cost `≤2/r`; use `∏_{r∈M}(1+6/r)`. By Cauchy–Schwarz an exceptional set of normalized mass δ costs at most `L^{3+o(1)}√δ` in normalized W-mass. Here the two respective mass bounds are `O(L^{−19})` and `L^{−199+o(1)}` or better, more than sufficient for `O(L^{−1})`.

For fixed retained profiles, the normalized count of b is at most

    L^{−E₀+o(1)},      E₀=∑_i h [D₂(a_i)+D₁(j_i)+D₁(t_i)].          (3)

The three local probabilities at r are `2/r+O(1/r²), 1/r+O(1/r²), (1+(−p/r))/r`. Their block masses are `(2,1,1)h w+o(w)` by Mertens and GRH: the nonprincipal prime-character sum with log weights through Y is `O(√Y log²(pY))` here, so partial summation from `L²⁰` gives negligible reciprocal bias. The same holds for any nonprincipal character of modulus `≤p²` in this range. Intersections cost `O(1/r²)`.

Here is the counting rule used in (3) and again below. Prescribe disjoint lists of hit primes with local probabilities `O(1/r)` and require no other hits. By CRT the cost is at most the product of the listed probabilities times `exp(−μ+o(1))`, with μ the sum of local union probabilities over M, **plus summable power-small errors**. Indeed use upper Bonferroni on unlisted primes through the next even order after `10⁴ w`. In the independent model the first omitted absolute sum is `≤(6w)^d/d!` at that order d, negligible relative to `exp(−μ)` since `μ≤6w`. The listed primes remove `o(1)` reciprocal mass. Each term uses `O(w)` primes `≤exp(L^S)`, so the number of terms including list choices, and the moduli, are `≤exp(O(w L^S))=p^{o(1)}`. Even with the extra `f≤p^σ` in §4.1 the moduli are therefore `≤p^{2σ}` eventually, and the arc estimate applies termwise. Summing the main bounds over ordered choices and dividing by the within-list factorials thus gives one factor `μ_i^n/n!` for n hits of a specified kind with block mass `μ_i`, besides the common exponential. This gives (3) by Stirling. All `o(1)` in powers of L are uniform for the `O(w)` counts here, at fixed η and N. The rule also holds for two free long integer intervals instead of the arc, by the elementary residue counts, and after imposing a fixed extra congruence when checked below.

## 3. Multiplicities at two different integers

The cost of passing from b to k involves the number of divisors of `x/B` in `(X/B,2X/B)`. The supply, independently, is weighted by W at F. Both require a bound on local concentration, not the unrestricted number of divisors. We give the moment argument for both here.

For `z≥.60` put

    H(z)=z log z−.60 log(.60)−(z−.60)log(z−.60).

For the rounded profile use `H_p(z)` with `.60` replaced by `⌊.60 h w⌋/(h w)`. In statements involving W we can assume `t_i≥⌊.60 h w⌋/(h w)` in every block; otherwise `W=0`. Define

    Δ_x = max_{0≤s≤N} ∑_{i≤s} h (a_i ℓ−1),
    Δ_F = max_{0≤s≤N} ∑_{i≤s} h (H_p(t_i)−1).                       (4)

**Claim.** For `h≤.0005`, η sufficiently small, except for b of total normalized W-cost `O(L^{-1})`,

    W(b) ≤ L^{Δ_F+.002},   #{d|x/B : X/B<d<2X/B} ≤ L^{Δ_x+.003}.    (5)

### 3.1. Near subsets

For the M-part of x allow all subsets of its distinct prime factors. For F allow only profiled subsets. In either case let R be the largest number of allowed products in any `(y,2y]`, and Δ the corresponding expression in (4). In the retained range of §2, we prove for any fixed integer `q≥2` that the normalized sum of `R^q` at given profiles is

    ≪_{q,N} L^{200 + q(Δ+h)+o(1)}.                                  (6)

Indeed `R^q` is bounded by the number of ordered q-tuples of allowed subsets with log-products differing from the first by at most `ℓ`. For each block i order the `m_i` hit primes arbitrarily, dividing by `m_i!` when summing. We may forget all other hitting and avoidance constraints, counting just these distinct primes dividing x or just these dividing F, with harmonic weight at most `∏ 2/r` by the arc. Transfer errors remain power-small even with all ordered lists and binary matrices, as q is fixed. Each column of the q-row membership matrix projects to `q−1` integers by subtracting its first entry from all others. Let `d_i` be the dimension over the reals spanned by projected columns from block i and all higher blocks, `d_{N+1}=0`. Their spaces have only finitely many possibilities depending on q since all projected columns come from the finite binary cube.

Fix these spaces. On block i the columns before projection lie in a space of dimension `d_i+1`, so some `d_i+1` coordinate rows determine that whole block. Hence the number of matrices is at most

    ∏_i R_i^{d_i+1},       R_i = 2^{m_i}  or  binom(m_i,⌊.60 h w⌋),

respectively. This row projection uses the **per-block** profile of each subset, not just its total number of letters. Write `e_i=h a_i ℓ` or `h H_p(t_i)` respectively; then `R_i≤L^{e_i}` and `∑ e_i≤100ℓ`.

Now fix a matrix. Scanning blocks from largest to smallest, choose `d_i−d_{i+1}` independent pivot columns in each block extending the previous basis. Fix all nonpivot primes. The log-nearness conditions constrain each pivot log to an interval of length `O_q(1)`: take a nonsingular minor of the pivot matrix and invert, using its nonzero integral determinant. On block i each pivot thus costs `O_q(L^{−(i−1)h})` in harmonic weight by the ordinary upper bound for primes in an interval of bounded log-length at log-height `≥L^{(i−1)h}`. This includes the first block. The nonpivots have full block harmonic mass `≤2hw+o(w)` for weight `2/r`. Even allowing each nonpivot the whole block and ignoring distinctness, the product of their mass bounds divided by `∏ m_i!` is `≤L^{2+o(1)}` (one may use the exponential series, padding each mass to at least 1). The pivot saving exponent is

    ∑ (i−1)h(d_i−d_{i+1}) = h∑_{i≥2} d_i.

Since the `d_i` are nonincreasing and at most q, `∑ d_i(e_i−h)≤qΔ` by summation by parts. The omitted first-block charge costs at most `qh`; including `∑ e_i` proves (6). In particular `q=10⁶` and Markov give `R≤L^{Δ+.002}` except on normalized mass `≪L^{-100}` after summing the `L^{o(1)}` profiles. This remains negligible with weight W by §2.

**Remark — uniform F-only variant (PROVED; not needed in this generality for (1)).** For comparison to DENSE and COUNT, one may replace `.60` by any fixed `α∈[.5,1]` in P, W and the entropy. The range is chosen for these comparisons, not as a threshold. For any fixed `ε,A₀>0`, any fixed partition of `[0,S]` with positive widths `h_i≤ε/2` and fixed `0<η≤.01`, use `h_i` in place of h in the profiles, rounding and `Δ_F`. Uniformly for integers `1≤B≤L` we have `W≤L^{Δ_F+ε}` except for `O((X/B)L^{−A₀})` integers `X<b<2X` with `B|b` (trivial for `W=0`). One may use the unrounded entropy at `max(t_i,α)` instead, shrinking the tolerance for the `o(1)` rounding cost without changing the assumed mesh: in the proof take q so the Markov loss at `3ε/4` suffices.

Indeed for F alone no preliminary deletion of squares or shared primes is needed: the moment counts distinct primes and only needs the upper bounds for CRT divisibilities. Discard `ω_M(F)>Cw` at normalized cost `O(L^{−A₀})` by §2.2's unordered-choice bound with sufficiently large fixed C. Then `∑ e_i≤Cℓ`, so (6) holds with `200` replaced by `200+C`. The pivot saving becomes `∑ d_i h_i` up to a loss of at most `q max h_i`: the exact charge is `∑ (d_i−d_{i+1})∑_{j<i} h_j`. Thus take `qε/4>300+C+A₀` and apply Markov. This proves the claimed variant.

**F-only progression corollary (PROVED, post-review clarification).** The same bound holds separately on **any** one class `b≡v mod B`, uniformly in v and `1≤B≤L`, without a unit condition. For every product J of `O(w)` distinct M-primes in the argument, `(B,J)=1` and `J|F` selects at most `2^{ω(J)}` classes modulo J. Thus the normalized cost on the progression is at most `∏_{r|J}(2/r)+O(2^{ω(J)}B/X)` by CRT, with power-small total error across `p^{o(1)}` terms. This suffices for both the large-count deletion and (6) without using V or the reciprocal arc. No change of progression or α for the rank estimate (1) is asserted.

### 3.2. Other primes of the denominator

We need `τ(Y)≤L^.001` for Y the part of `x/B=(b/B)V` supported outside M, again outside normalized mass `≪L^{-10}`. Here it matters that B was divided out. The following crude moment suffices and explains the small η.

Use `Q₀=10⁵`. Factors `>p^{σ/8}` have bounded total multiplicity since `x/B<p`. Pack the remaining primes with multiplicity into consecutive maximal blocks of product `≤p^{σ/3}`. Each pair of consecutive blocks has product `>p^{σ/3}`, so their number is bounded by `C=⌈10/σ⌉`. Hence

    τ(Y)^{Q₀} ≪ ∑_{d|Y, d≤p^{σ/3}} τ(d)^{C Q₀}.

This follows by taking a block of maximum divisor count, including 1 if empty. For `d` supported outside M the arc cost for `d|(b/B)V` is at most `τ(d)/d` plus `O(d²p^{−10⁻¹⁰})` by summing residues. The errors are negligible by `τ(d)^{C Q₀}=p^{o(1)}`. The normalized moment is thus bounded by the Euler product for `τ(d)^{C Q₀+1}/d` on primes outside M up to `p^{σ/3}`, which is `≪ L^{2^{C Q₀+1}η+o(1)}` by Mertens and convergence of the terms of degree ≥2 in the logarithm, with fixed constants. This exponent is `<1` by §1's choice `η<2^{−(10²⁰+1)}`. Markov at `L^.001` gives `≪L^{−99}`. Each outside divisor merely translates the interval in the count of M-divisors; M-squares were deleted in §2. This and §3.1 prove (5).

## 4. Detecting failure of sign rank

If rank fails after a permitted deletion, some nonempty parity of the rows annihilates all but `≤10⁻⁶w` of the original columns. Thus for some squarefree `d>1` dividing k, all but that many M-primes r of x have `(r/d)=1`. We do not assume d is coprime to `k/d`. Write `f=min(d,k/d)≤√k`. Since `k≡3 mod 4` and `k≡−p mod r`, reciprocity gives the crucial flip

    (r/k)=(−k/r)=(p/r)=(r/p)=χ(r).

Consequently one of the following tests must hold at all but the permitted number of r:

    (r/f)=1        (f=d>1 squarefree),
    (r/f)=χ(r)     (f=k/d, possibly 1).                              (7)

Write `ε₀=.0001` for the slack in counting near-agreement. Whenever both signs have equal main masses, allowing exceptions increases the powers of L in the upper bounds by at most `ε₀`: with `n≤100w` tester primes the list factorials cost the binomial sum `∑_{i≤10⁻⁶w} binom(n,i)≤L^{ε₀}` eventually, by `binom(n,i)≤(en/i)^i`. This also holds with the n positions split into blocks, by the binomial identity. The `o(w)` local mass errors only give `L^{o(1)}`.

We count b of given profiles that satisfy (7), in addition to the unconditional profile bound (3). These next counts **forget F** but not the `x,k` profiles. All estimates are before multiplying by W. Write

    E=∑_i h [D₂(a_i)+D₁(j_i)+(a_i−j_i)ℓ].

### 4.1. Small f by the arc

For `f≤p^σ`, fix f and one of (7). The cost of `f|k` in the arc model is `≤1/f` (zero unless `(f,4B)=1`, otherwise `φ(f)/f²`). At M-primes dividing f a k-hit is forced and there is no x-hit; the sum of their reciprocal masses is `o(1)` since `r≥L²⁰`. Elsewhere, primes giving the required sign and those giving its opposite each have half the harmonic mass of their block, up to `o(w)`, uniformly in f. Indeed the tested character on r is nonprincipal of modulus at most `p²`, by squarefreeness and `f>1` in the first case and ramification at p in the second. Use §2.2's GRH estimate. Thus the x-hit mass for each sign is `hw+o(w)` per block (total both signs `2hw+o(w)`). The k-hit mass off f is `hw+o(w)`.

For clarity put `n_i=hwa_i`, `m_i=hwj_i`, `s_i=ω_i(f)` (distinct primes in block i). Using §2.2 with this extra modulus f, for `s_i≤m_i` the probability is bounded by

    f⁻¹ L^{−3S+ε₀+o(1)} ∏_i (hw)^{n_i}/n_i! · ∏_i (hw)^{m_i−s_i}/(m_i−s_i)!,

plus summable power-small errors. The local no-hit exponential uses **both** signs. For fixed `s_i` we have

    ∑_{f≤p^σ, ω_i(f)=s_i ∀i} 1/f  ≤  L^{η+o(1)} ∏_i (hw)^{s_i}/s_i!.

Indeed the harmonic Euler product off M up to `p^σ` is `L^{η+o(1)}`, and for each prime used in a block all its powers cost `1/(r−1)`. Convolution in each `m_i` therefore replaces the k-masses by `2hw` in the numerator. The resulting normalized bound is

    L^{−E+η+ε₀+o(1)}.                                                (8)

### 4.2. Large f by two free factors

For `p^σ<f≤√k` count k first, writing `k=f z`. On a dyad `Y<f≤2Y` enlarge the possible cofactors to `1≤z≤8X/Y`. Both intervals have length `≫p^σ` and product of lengths `O(X)`. Split f modulo 4 and require `fz≡−p mod 4B`. This has density `O(1/B)` (at most `φ(4B)` pairs of classes); the primes of M are coprime to `4B`. On a pair of such classes the counting rule of §2.2 applies to f,z by ordinary residue counts: even after `O(w)` M-prime restrictions the modulus is `p^{o(1)}` against both lengths. Summing the rounding errors over `p^{o(1)}` terms and residue pairs costs at most `p^{−σ+o(1)}` in the normalization.

At `r∈M`, `r|x` means `fz≡−p mod r`: f is any unit, z is determined. For positive odd f in a fixed class `f₀ mod 4`, reciprocity gives `(r/f)=(−1)^{((f₀−1)/2)((r−1)/2)}(f/r)`. Thus exactly half the possible units f give each sign in the chosen test (7). Hence the x-hit masses for the two signs are each `hw/2+o(w)`. The k-hit mass is `2hw+o(w)` since a hit means `r|fz`. Counting lists and applying (7) costs per dyad, normalized by `X/B`,

    ≪ L^{−3S+ε₀+o(1)} ∏_i (hw/2)^{n_i}/n_i! · ∏_i (2hw)^{m_i}/m_i!.

Sum over `O(L)` dyads. By Stirling this is at most

    L^{−∑_i h[D₁(a_i)+D₁(j_i)+(a_i−j_i)ℓ] + η+ε₀+o(1)}

for the total number of k in this normalization. Here the dyad cost 1 in the exponent is `S+η`. Each k fixes x and thus `x/B`; possible `b/B` are counted by (5). Using `D₁(a)=D₂(a)+aℓ−1`, the resulting bound for b is

    L^{−E + Ψ + η+ε₀+.003+o(1)},
    Ψ = max_{0≤s≤N} ∑_{i>s} h(1−a_i ℓ) ≥ 0.                        (9)

Indeed `Ψ=Δ_x−∑_i h(a_iℓ−1)`. The multiplicity bound is needed only for x arising from at least one retained b of the given profiles, so no change of measure is implicit in this step. Formula (9) also dominates (8).

## 5. Why the two multiplicities fit together

For each profile take the weighted geometric mean of the upper bounds (3) and (9), using `min(U,V) ≤ U^{.7} V^{.3}`. Multiply by W via (5). The saving in the exponent of L, up to losses `≤.002+.3(η+ε₀+.003)+o(1)`, is

    ∑_i h [D₂(a_i)+D₁(j_i)+.3(a_i−j_i)ℓ + .7D₁(t_i)] − .3 Ψ − Δ_F.  (10)

To see the margin, take a cutoff attaining Ψ. Before it the first three terms in brackets are ≥

    2(1−2^{−.3}) + 1−2^.3 > .1443.

After it include `−.3(1−a_iℓ)`; the minimum is

    2(1−2^{−.6}) + 1−2^.3 −.3 > .1493.

Both follow by minimizing `D_λ(z)+cz` at `z=λ exp(−c)`. Also

    H(t)−.7D₁(t)<.966      for every t≥.60.

For example this strictly concave function has derivative `log(t/(t−.60))−.7 log t`, positive and `<.001` at `1.79`, negative at `1.8`, and value `<.9652` at `1.79`. The decimal bounds here can be checked by the series `log y=2∑_{j≥0} z^{2j+1}/(2j+1)`, `z=(y−1)/(y+1)`, bounding the tail by a geometric series (or the exponential Taylor series for the powers of two). Rounding `.60` in the entropy changes this upper bound by `o(1)` by continuity on the bounded profile range, also at the lower endpoint. Therefore `Δ_F≤.7∑ h D₁(t_i)` regardless of the possibly different maximizing cutoff in (4). This is why a local **profiled** divisor weight, rather than a count of all divisors of F, can be afforded here.

It follows that (10) is `≥.1443 S`. Take η as in §3.2 and `≤.001`, `h≤.0005`. Even after the stated losses the saving is at least `.1443·.999−.002−.3·.0041−o(1)>.13` for large p. Summing over `L^{o(1)}` profiles and restoring the exceptional sets proves (1). ∎

**Limit.** At the small level we have no analogue of the large-quotient lock CHARGE (2). The credit assertion is for the constructed lifts, not any cheaper competitor. Nor does the determinant identity determine the final gcd `(c,V/g₂)` at this lift. In particular a third step would have to work with the actual new debt, not with b again.

## 6. Near-entropy spacing at the small direct level

We apply [COVER](COVER.md) §1 to the arc of §2.1, **not** to the complementary labels of COVER §2. The level now depends on a quotient V, and so may the primes of the coefficient. We retain both types, including the column prescriptions of §1, and give two versions of the final lift. One keeps `Gu²` small. The other pays the whole new denominator x into the credit and fixes the gcd exactly, but uses a much larger price.

**Theorem.** Fix `K>0` and `0<γ<.60 log 2`. For sufficiently small fixed η and then sufficiently large fixed N, at each sufficiently large hard p, uniformly for `1≤B≤L^.15` there are `X^{1−o(1)}` distinct good DENSE arrivals `X<b<2X, B|b` with the following simultaneous properties. Use `V,k,x` from §1, `T=1` or p, and **any** squarefree g supported on the M-primes of x such that `−Tg` is a unit square modulo k. Again `g₁=(b,g)`, `g₂=g/g₁|V`.

For **each** `1≤D≤L^K`, `(D,k)=1`, each class v modulo D and any open interval inside `(0,b)` of length `D k L^{−γ}`, one may take `c≡v mod D` in that interval in either row, possibly with different c:

|`G`|`u`|credit|debt|root congruence mod k|
|---|---|---|---|---|
|g|`(b/g₁)c`|`b g₂(c,V/g₂)`|`c/(c,V/g₂)`|`c²≡−Tg₁²/(4g b²)`|
|g|`(x/g)c`|x|c|`c²≡−4Tg/p²`|

Indeed both rows give `k|T+4Gu²` by substitution, using `4x≡p mod k` in the second. The first gcd formula is as in §1 with `λ=1` (no condition on B needed for it), the second is exactly `x/g`. Thus `D=1` and the interval starting at `b L^{−γ}` give exhibited debts `≤c<5bL^{−γ}<b` eventually since `k<4b`. In the first row `Gu²≤p^(.2+o(1))`; in the second `Gu=x c` and `Gu²=x² c²/g` can be very large. The framework puts no ceiling on this price; we obtain neither a compact reading nor a lock at k from the second row. Only there do the interval and class apply to the actual debt, not merely a multiple of it. In particular to use one predetermined `D≤L^{min(K,.15)}` one may take `B=D`, so the unit condition is automatic.

**Enough letters of k.** Choose `γ/log 2<ρ<.60`, let `m=⌊ρw⌋`. We may require that at least m primes in M divide k to exponent exactly one. Indeed choose a small fixed `ζ>0` so that, for sufficiently small η,

    S D₁(ρ/S) − ζ  >  η + S D₁(.60) + ζ.

This is possible since `D₁(ρ)>D₁(.60)`; take η small enough that `ρ/S<.60`. The `.60` threshold here is set by the chosen supply and weight, not asserted intrinsic. Excluding the earlier deletions, failure requires `∑ h j_i≤ρ`, which costs exponent at least `S D₁(ρ/S)` in (3) by convexity and monotonicity on `[0,1]`. Use §3.1 with `h≤ζ/2` so that `W≤L^{Δ_F+ζ}`; the F cost `∑ h D₁(t_i)` absorbs `Δ_F` by §5. Thus the loss is negligible against DENSE §1's first bound `L^{−η−S D₁(.60)+o(1)}` in the normalization of §2. The same holds for all earlier deletions and (1). We can also require `k≥X^.9`: each smaller k has `≤τ(x)` choices for b, each of weight `≤τ(F)`.

**Arc transfer of the shifts.** We prove simultaneous coverage off normalized mass `O_A(L^{−A})` for arbitrary fixed A before the W-weight (requiring `ω_M(x)≤100w` and at least m eligible primes of k). Taking `A>7` makes the normalized W-cost `≤L^{(6−A)/2+o(1)}` by §2.2, negligible against DENSE. Fix T, one row and D. Specify disjoint products `g₁,g₂,Q` of M-primes with `ω(g₁g₂)≤100w`, `ω(Q)=m`, `(Q,D)=1`. Count

    g₁|b,    g₂|V,    r||k for each r|Q.

These requirements have probability at most `1/(g₁g₂Q)` in the uniform model for `(b/B,V)` modulo `g₁g₂Q²`. They cover all the necessary cases; no exclusion of extra divisors is needed. Conditional on them and on b modulo Q, the residues of the integer quotients `k/r mod r` are independent uniform **nonzero** residues. Indeed at each such prime b is a unit, and fixing even b modulo `r²` the bijection `V↦4bV−p mod r²` gives the assertion. This local law can be transferred by §2.1, since all moduli, residue counts and products of `O(w)` M-primes here are `p^{o(1)}`.

At each `r|Q` fix a local root `z_r` of the congruence in the chosen row as a function of `b mod r` and the specified parameters only. If none exists the implication about g is vacuous. Given existence elsewhere, choose the remaining local orientations arbitrarily. For the circle of fractions `[D⁻¹(c−v)]_k/k` (brackets mean least residues), switching the independent orientations at Q gives, up to translation, subset sums of

    U_r = [2 D⁻¹ z_r · (k/r)⁻¹]_r / r,       r|Q.

This is CRT, using exponent exactly one. The shifts are therefore independent uniform nonzero grid points in the conditional uniform model. By COVER §1 (`C=19` there), failure to meet every open arc of length `L^{−γ}` costs `O_J(L^{−J})` for arbitrary fixed J. Necessity of this **local** failure for a global miss avoids conditioning on any other signs, the choice of g using the full data, or on the translation, which can depend on all the data. In particular all v are covered at once. To read the assertion on an interval, write `c=v+D t`; the allowed real interval for t has length `k L^{−γ}`, and we may use any integer representative in it by lifting periodically modulo k.

Finally the sum of `1/(g₁g₂Q)` is bounded by `∏_{r∈M}(1+3/r)≤L^{3+o(1)}`. Take J large compared to `A+K`, sum over D and the two rows and types, and absorb the power-small transfer errors. This proves the claimed coverage. The remaining arrivals still have W-mass at least `(X/B)L^{−η−S D₁(.60)+o(1)}`, giving the asserted count of distinct b as in §1. ∎

Thus for each fixed T the full-credit row realizes many **distinct** debts of exhibited lifts in each requested interval and class: at least `2^{⌊10⁻⁶w⌋}` by independently assigning `⌊10⁻⁶w⌋` binary columns and solving on the remainder (when `k>1` robust rank ensures enough columns). The resulting different g are below k by `k≥X^.9` and `log g=o(L)`, and any one c in that row determines g modulo k. No individual c, in particular not 1, is guaranteed. In either row `DkL^{−γ}≥X^.9 L^{−γ}≥p^.04` eventually.
