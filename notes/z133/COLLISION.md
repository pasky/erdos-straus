# COLLISION — pooling multiplier primes across all shifts

## §0

Result: For a modified family, take a prime r of prescribed size **out of the varying multiplier** s, set the correction to `r d`, and pool *all* differences `4b′s′−4bs` at a common receiver. With one giant prime per label and the §1 profile, at input cost `.134` and `r≈L^.357` the **full second moment** after deletion is `≤X L^.22346+o(1)` (the `o(1)` is in the exponent), enough for the budget `.5−2·.134=.232` in [TAIL](../z132/TAIL.md) (10). No restriction on the incoming set other than its mass and at most one unit per parent. This changes the supports, **not** an estimate for TAIL's actual variable-column (10).

Label: §1 PROVED internally relative to [HUB](../z132/HUB.md) §3's AP-pivot argument, [TAIL](../z132/TAIL.md) §§2,4's profile inequalities, and their applicable inputs (in particular [MESH](../z131/MESH.md) §§3–4, Dirichlet GRH as in [LIT_SCOUT](../z84/LIT_SCOUT.md) §2, external Lean check reported, unrefereed; Mertens, Stirling, CRT, Bonferroni, Brun–Titchmarsh, elementary moments). The lock uses [CHARGE](../z129/CHARGE.md) §3. Sources at `64dabdfcc`. No supply at this cost asserted in §1.

Result: §§2–3 keep arbitrary composite multiplier factors of prescribed log-size, and the same bounds if the giant prime is replaced by a rough part. Off a negligible extra input deletion, the profile envelope (6) improves (2) in the high-input-cost regime. Label: PROVED internally relative additionally to [SMOOTH](../z132/SMOOTH.md) §3's matrix method (not (Q)), PNT and the divisor bound.

Scope: At fixed sufficiently large hard prime p, upper bound for repeats of unfinished lifts, not payment, a minimum across levels, or ES. No numerical onset or priority claim.

Review: none.

Triage: NULL (partial transfer).

STATUS delta: none.

|Screen|Where|
|---|---|
|F1 odd squares|The inverse upper bound needs no positive supply there. A split launch prime `3 mod 4` for `−p` and a negative unit label bit would both fail at squares.|
|F2 numerator eight|The square coefficient 4 and label `4bs−1` give the Jacobi sign; no extra even factor or prediction at 131,241.|
|F3 composites|Prime p used for the twists, unit checks and locks. No claim at 4545.|
|F4 restricted|Not an integral exit or a prediction for ★, López or II₁ at 409,2521,3361.|

All sampling, also at near squares, fixes p. The change relative to the privacy and B2 screens is to price **repeats** via the small part of each label in a common class, not to infer sufficiency from disjointness of the large primes or to transport sign to a paid divisor. No final tied divisor is forced.

## 1. Second moment on a multiplier-prime support

Let p be prime in `{1,121,169,289,361,529} mod 840`, `L=log p`, `w=log L`, `X=p^.05`, `V=(X/4,X/2)`. At a direct `k≡3 mod 4`, `0<k<p`, put `x=(p+k)/4`. Minimize the debt `u/(u,x/G)` over positive integers `G|x, u`, `k|T+4Gu²` for `T=1` or p; credit `G(u,x/G)`.

Use the growing partition and common medium set of TAIL §2: `N=⌈w^.1⌉`, `h=(1−w^−.02)/N`, blocks of width h in `(log log l)/w` on primes `L^(10⁹)≤l≤exp(L/exp(w^.98))`, omitting MANY's `K=⌈w^.3⌉` bands and optionally fixed further deletions of reciprocal sum `o(1)`. Let `j₀=⌊hw⌋`. Use a fixed `0<α<.8` and a list of `L^{o(1)}` positive odd squarefree d below `L^.1` fixed before counting, all prime to the r's used below. Take any family with nonnegative weights on

    X<b<2X,   1≤s≤L,   r prime, L^α<r≤2L^α,   r|s,   d|b,
    g=r d,    c∈V,    n=4bs−1=P A q | F_g(c)=c²+4pg,                   (1)

where P is squarefree with exactly `j₀` factors from each block and no other primes, A the product of one prime from each of the K bands, and q a prime `≥X^.9`. There is at most one unit in total for each b. In particular selection may depend on the entire population. No distribution or initial lift hypothesis on b is needed.

**Arithmetic transfer.** From any attained debt b this yields a Type II whole-debt strict move to c. Set `G=g, u=(bs/g)c, k=(p+4gu²)/n`. This k is integral by `g|bs`, `4bs≡1 mod n` and (1); `k≡3 mod 4` and `p^{.95−o(1)}≤k<p`. Then `x=bs V′`, `nV′=p+(bs/g)c²`, `(V′,c)=1` by primality of p. Thus credit `bs` and debt c are exact. As in TAIL §3, `gu²≤p^{.2+o(1)}`, `x/k≤p^{.05+o(1)}`, `1<c≤p^.05` bound both left sides of CHARGE §3 (2) by `p^{.7+o(1)}`, proving unrestricted minimality at k. No old denominator is required to remain fixed.

**Pool lemma.** Given total mass M, remove `O(X L^−10)` or less mass. Write `R_g(c)` for remaining weight and `R(c)=∑_g R_g(c)`. Then

    ∑_{c∈V} R(c)² ≤ M L^{α+o(1)} + X L^{.58046−α+o(1)}.               (2)

Thus at `M=X L^{−.134+o(1)}`, `α=.357`, (2) gives `≤X L^{.22346+o(1)}`. In particular there are `≥X L^{−.49146−o(1)}` distinct c by Cauchy. These bounds cover different corrections at a common integer c without summing a one-shift estimate. This is a different position in the chain and a different correction from TAIL (2): we use `g|bs`, not `g|b`.

**Proof.** A nuisance at fixed n is the number of s. Discard n with more than `⌊w/√(log w)⌋` distinct prime factors of `n+1` through L: at most `O_C(X L^−C)` such n up to `8XL` for any fixed C, by counting multiples of unordered products of this many small primes in the initial interval (their harmonic mass before taking products is `O(log w)`). Each costs at most L units since s determines b. Otherwise `s|n+1` has `L^{o(1)}` choices by the exponent-vector count in TAIL §5: total exponent `≤w/log 2` in `o(w)` places. This deletion only needs the one-unit cap on b.

At fixed `c,g` there are `O(1)` q because `F_g(c)≤X²²`. With q fixed, A costs `L^{o(1)}` except for negligible tails: discard c for which `F_g(c)` has more than `100w` distinct prime factors in the bands. Their harmonic mass is `O(K)=o(w)` so the unordered-list root bound costs `O_C(X L^−C)` c for every fixed C (`X^{o(1)}` total list and modulus costs). Otherwise there are `≤binom(⌊100w⌋,K)=L^{o(1)}` choices for A. To justify charging these and all subsequent exceptional c before the multiplicity estimate, one can bound the number of tuples per `c,g` by

    L^{O(1)} · #{squarefree PA | F_g(c) of the stated shape}.

Here even L choices of s, L of r and a bounded number of q suffice. The second moment of the divisor count in this display is `≤X L^{6+o(1)}`: expand two subsets with `O(w)` primes, use at most two roots per prime and the upper Euler product `∏_l(1+6/l)` on the block and band primes. All CRT rounding costs together are `X^{o(1)}`. Consequently sets of `O(X L^−100)` exceptional c per g cost `O(X L^−10)` total mass even summed over g by Cauchy.

With q,A fixed, P lies in `O(w)` dyads since `4X−1<n<8XL`. Crucially P lies in **one unit class mod r**, namely `−1/(Aq)`, as `r|s`. Write

    t_i=ω_i(F_g(c))/(hw),   I=∑_i h D(t_i),    D(y)=1−y+y log y,
    a=j₀/(hw),   H_a(y)=y log y−a log a−(y−a) log(y−a),
    Δ=max_{prefix} ∑ h(H_a(t_i)−1),                                      (3)

using distinct-prime counts, `0 log 0=0`, only `t_i≥a` and including the empty prefix. By TAIL §4,

    Δ≤I,     2Δ≤I+.58046+o(1).

Indeed `H_a(y)−1=D(y)−D(a)−D(y−a)` and the maximum of `2(H_1(y)−1)−D(y)` occurs at `(3+√5)/2`. Outside another `O(X L^−100)` exceptional c per g we may require `∑hw t_i≤100w` by the list bound, leaving `L^{o(1)}` profiles, and have

    R_g(c) ≤ L^{max(0,Δ−α)+o(1)}.                                     (4)

This is HUB §3 (3) applied to (3), with the **prime** modulus r, not necessarily g. For precision, its `⌈w^.1⌉`-row moment prices the log-dyad and residue conditions simultaneously on independent pivot columns. The residue constraint on a pivot leaves at most `⌈w^.1⌉!` classes by the adjugate on a nonsingular minor; Brun–Titchmarsh on unit log intervals saves `1/r` per pivot since `L^(10⁹)≫r²`. Neither the correction d nor the extra band choices affect this price. The row counts use `binom(hw t_i,j₀)` with the single block quota here; `h=o(1)` gives the same block-boundary loss `o(1)` in the exponent after taking the root. Bare root counts `≤2` suffice in that moment. Thus HUB's argument is uniform here, and all other costs just counted are `L^{o(1)}` outside the deletions.

Now the light terms `Δ≤α` give the first term of (2) up to constants: `≤L^{α+o(1)}` total per c, and mass at most M. For each heavy profile `Δ>α` let `N_t(c)` count g with that profile. The total `∑_c N_t(c)²` is at most

    X L^{α−I+o(1)} + X L^{2α−2I+o(1)} ≤ X L^{α−I+o(1)}.              (5)

Indeed `I≥Δ>α`, and at two distinct corrections the same c must realize both profiles, with disjoint prime-hit lists because `0<|g−g′|<L` for large p. The one- and two-profile costs `L^{−I+o(1)}`, `L^{−2I+o(1)}` in the full interval follow as in HUB §3: use the independent-digit model at the common medium primes, upper Bonferroni of order `O(w)` for the union no-hit factor and ordered hit lists divided by their block factorials. The individual root masses are `hw+O(K+log w)` per block by Mertens and the GRH prime twist for `−pg` (ramified at p); the total error in log weights is `o(w)` as in MANY §1. The union masses add and the disjointness restrictions may be dropped after extracting the no-hit factor. The list and truncated Bonferroni rounding costs are `X^{o(1)}` for these fixed two tests. No estimate at q or pair of giant primes has been used.

The heavy profile contribution to the square sum is therefore at most `X L^{2Δ−I−α+o(1)}` by (4)–(5). Sum by Cauchy over the `L^{o(1)}` profiles and include the light part, proving (2). ∎

**Limit.** The relevant parameter is the log-size of the correction menu. For TAIL's `e|c` made of freely varying medium columns that size need not be `O(w)`; also `e` can exceed many of the pivot primes. The light-profile term already prohibits simply inserting that family into (2). A separate supply of (1) is needed.

## 2. Composite multipliers and rough labels

The counting conclusions of §1 hold if `r` is **any integer** dividing s with `r=L^{α+o(1)}`, uniformly, not necessarily prime or squarefree. Also we may allow `d` to share factors with r (so `g|bs` still), and replace q by an arbitrary integer with all prime factors `>Z₀=X^{1/w²}`. For the latter change keep all other factors of n as specified in (1). In particular there is no (Q) or large-root hypothesis here. **For the unrestricted lock at debt c** require `g` squarefree or, writing `g=g₁ a₁²` with `g₁` squarefree, require `(c,a₁)=1`. Indeed the squarefree normalization for CHARGE is `G=g₁,U=a₁(bs/g)c`, for which `gcd(U,x/g₁)=a₁(bs/g)(c,a₁)` by §1. Thus the original displayed lift attains the unrestricted minimum under this condition; without it the same c is not minimal. If r is allowed to be even, the displayed Jacobi-sign interpretation applies to odd g, or when `(2/n)=1`; indeed `2|g` here implies `2|bs`, whence `n≡7 mod 8`.

**Proof.** There may now be more than one `r,d` producing a g. Sum over d for a given g, at cost `L^{o(1)}`. For two **different** g's the disjoint-list comparison of (5) still applies: the twists ramify at p even when g is nonsquarefree, and we never use independence of those two characters. All g are below L eventually. For the dyadic AP bound (4), use [SMOOTH](../z132/SMOOTH.md) §3 with D there replaced by r. Here is why the full `L^{−α}` on an active row survives:

* In the projected binary matrix, choose a field `𝔽_l` with l prime dividing `φ(r)` that minimizes its rank, say k. There are `O(w)` possibilities for l. Count the projected column spaces from the last block down in this field: their bases consist of projected binary columns, giving the same `exp(O(w^.3))` upper bound for the number of sequences as in HUB. The preimage of a tail space of dimension j under row subtraction has dimension `j+1`, so `j+1` rows determine that block and contribute at most the same binary quota entropy. Greedy independent columns in this field are also independent over the reals, and the pivot-log price is unchanged.
* Assign **all** the unit residues of the listed primes modulo r. The multiplicative row equations have at most a `φ(r)^{−k}` fraction of these assignments: on each cyclic primary factor of the unit group the matrix has an invertible k-minor modulo its prime, hence at least the kth power of that factor's order as image size. Multiply over factors. Fix arbitrary admissible residue assignments, then actual nonpivot primes, then sum the pivot primes by Brun–Titchmarsh in their log intervals. Sum nonpivots in their assigned classes by Brun–Titchmarsh in unit log intervals as well. This gives a factor `O(1)/φ(r)` per prime in the harmonic bound, with pivot saving also `O(1+n₀!) L^{−u_i}` for moment order `n₀=⌈w^.1⌉` and preceding width `u_i`. The order of summation allows the actual pivot intervals to depend on nonpivot primes. Total constant losses `exp(O(w))` fit the moment bound, and `φ(r)=L^{α+o(1)}`. This proves (4) without a loss per prime of r after summing assignments. This application on the actual interval is valid because every list test in this upper moment involves only `O(w)` small primes: the termwise CRT rounding costs `X^{o(1)}` in total, even with `2^{O(n₀ w)}` matrices. No q-digit or root at q is being tested.

For rough q, first discard n with more than `m=⌊w/√(log w)⌋` primes `>Z₀`. Their reciprocal mass through `8XL` is `O(log w)` by Mertens. Count multiples in the initial interval of products of m distinct such primes; this costs `O_C(X L^−C)` for every fixed C and at most L units per n. At given c,g the rough part of `F_g(c)≤X²²` has total multiplicity at most `22w²`, but choosing m primes from this many would **not** give `L^{o(1)}`. Instead also discard `c,g` for which that total multiplicity exceeds `100w`.

To justify this latter discard, split primes above `X^{1/4}` (at most 88 with multiplicity). If the total exceeds `100w`, the primes in `(Z₀,X^{1/4}]` can be packed greedily into at most 90 blocks of product `≤X^{1/2}`; every block but the last has product `>X^{1/4}`. Thus for large p some integer `m′≤X^{1/2}` on these primes, with `Ω(m′)≥w`, divides `F_g(c)`. All local roots are simple, so counting c by CRT costs

    ≪ X ∑_{m′} 2^{ω(m′)}/m′ ≪ X A₀^{−w} exp(O_{A₀}(log w))

for each fixed `A₀>1`, by inserting `A₀^{Ω(m′)−w}` and using the Euler product. This is `O_C(X L^−C)` for arbitrary fixed C. To charge the tuples regardless of q multiplicity, for fixed `c,g` their number is `≤L^{O(1)}τ(F_g(c)_{(2pg)′})`, where τ is the ordinary divisor count and the subscript keeps only the part coprime to `2pg`. This is sufficient since `n|F_g(c)` and `n=4bs−1` is coprime to `2pg`. The restricted divisor count has second moment `≪X L^{C_*}` for some absolute `C_*` as in [REACH](../z131/REACH.md) §2. Pack that part as above, bound the squared divisor count by a constant times the sum over its divisors `m′≤X^{1/2}` of `τ(m′)^180`, and use `2^{ω(m′)}` roots in the CRT bound and the Euler product through `X^{1/2}`. Cauchy with C sufficiently large pays the discard. Hence the number of q is at most

    ∑_{j≤m} binom(⌈100w⌉,j)² = L^{o(1)}

by counting supports and exponents separately. The §1 argument applies from this point, including its second-moment charges for exceptional c via the small part `PA`. ∎

## 3. Tilt the cutoff using the actual mass

Suppose `M=X L^{−θ+o(1)}` for fixed `0≤θ<1`. Put

    B(y)=D(y+1)−D(y),        y_θ≥1,    D(y_θ)=θ.

After an additional `o(M)` deletion, §§1–2 give

    ∑_c R(c)² ≤ M L^{max(α,B(y_θ)−α)+o(1)}.                          (6)

In particular the number of distinct c is at least `X L^{−θ−B(y_θ)/2−o(1)}` at `α=B(y_θ)/2` if this choice is supported. This sharpens the second term of (2) when the worst profile there would contribute too little mass. It is an upper envelope for this argument; no optimality claim about the actual labels.

**Proof.** On each heavy profile the mass is `≤X L^{Δ−I+o(1)}` by (4) and the one-profile bound summed over g. Keep only heavy profiles with `I−Δ≤θ+o(1)`, choosing the tolerance to tend to zero slowly enough to absorb the uniform `o(1)` terms, number of profiles and supply tolerance. This deletes `o(M)`. On a maximizing prefix in (3) write `y_i=t_i−a`, putting `y_i=1` on the rest of the unit interval (including the omitted top). Then `∑ h D(y_i)≤I−Δ` there, since all other costs are nonnegative, with each y viewed as constant on its block. The function B is concave increasing, since `B′(y)=log(1+1/y)` for `y>0`. Thus

    Δ ≤ ∫ B(y) + o(1) ≤ B(∫ y)+o(1) ≤ B(y_θ)+o(1).

Indeed `H_a(a+y)−1` differs from B by `o(1)` on the prefix uniformly for `0≤y≤100/h`, since `1−a≤1/(hw)` and the relevant derivative in a is `log(1+y/a)`; filling the complement with `B(1)>0` only enlarges the bound. The last inequality uses Jensen for D and its increasing branch. By (5) the heavy square contribution on each retained profile is `≤X L^{2Δ−I−α+o(1)}`. To get (6) even when `I−Δ` is small, bound `N_t(c)≤L^{o(1)}` after one more deletion: for each fixed j its jth factorial moment is `≤X L^{j(α−I)+o(1)}≤X L^{o(1)}` by the same proof as (5), using the disjoint hit lists. For any fixed `ε>0` take `j>200/ε` and discard c with `N_t(c)>L^ε`. This costs `O(X L^−100)` c across all profiles and hence negligible tuple mass by §1. Then `R(c)` on the heavy part is `≤L^{B(y_θ)−α+ε+o(1)}`. Apply successively for `ε=1/k`, k a positive integer, taking the starting points to infinity so the discard and exponent tolerances hold; no growing-j uniformity is needed. The light part retains its cap `L^{α+o(1)}`. Multiplying the resulting pointwise bound by M proves (6). ∎
