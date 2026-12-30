# COLLISION — pooling multiplier primes across all shifts

## §0

Result: For a modified family, take a prime r of prescribed size **out of the varying multiplier** s, set the correction to `r d`, and pool *all* differences `4b′s′−4bs` at a common receiver. With one giant prime per label and the §1 profile, at input cost `.134` and `r≈L^.357` the **full second moment** after deletion is `≤X L^.22346+o(1)` (the `o(1)` is in the exponent), enough for the budget `.5−2·.134=.232` in [TAIL](../z132/TAIL.md) (10). No restriction on the incoming set other than its mass and at most one unit per parent. This changes the supports, **not** an estimate for TAIL's actual variable-column (10).

Label: §1 PROVED internally relative to [HUB](../z132/HUB.md) §3's AP-pivot argument, [TAIL](../z132/TAIL.md) §§2,4's profile inequalities, and their applicable inputs (in particular [MESH](../z131/MESH.md) §§3–4, Dirichlet GRH as in [LIT_SCOUT](../z84/LIT_SCOUT.md) §2, external Lean check reported, unrefereed; Mertens, Stirling, CRT, Bonferroni, Brun–Titchmarsh, elementary moments). The lock uses [CHARGE](../z129/CHARGE.md) §3. Sources at `64dabdfcc`. No supply at this cost asserted in §1.

Result: §§2–3 keep arbitrary composite multiplier factors of prescribed log-size, and the same bounds if the giant prime is replaced by a rough part. Off a negligible extra input deletion, the profile envelope (6) improves (2) in the high-input-cost regime. Label: PROVED internally relative additionally to [SMOOTH](../z132/SMOOTH.md) §3's matrix method (not (Q)), PNT and the divisor bound.

Result: §§4–5 supply the multiplier-prime variant, at the larger input cost `θ=2 log 2−1`, on actual chains. At least `X L^−.842` distinct c after two strict whole-debt decreases, or in a separate population at least `X L^−1.183` distinct c admitting also a third strict decrease (compare [THREE](../z131/THREE.md)'s `X L^−1.80`). Neither conclusion needs HUB (5) or TAIL (10).

Label: §4 PROVED relative to MESH, [MANY](../z131/MANY.md) and [INTERSECT](../z131/INTERSECT.md) (1), and the adaptations in §4; §5 CONDITIONAL also on the TAIL §3 supply estimates as adapted and their inputs including INTERSECT (9) and [SIDESTEP](../z131/SIDESTEP.md) (4). These take Hughes arXiv:2612.15815v1 **proof internals as adapted**, not the published statement, and Dirichlet GRH as above, both unrefereed. Use the corrected pins and dependencies in THREE §2 and each note's §0, including the classical prime and character estimates, CRT, elementary moments, PNT, lower linear sieve, bounded differences, Mertens, Stirling, prime-band determinant estimates, Cauchy, and the [COVER](../z131/COVER.md) and MANY spacing arguments.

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

## 4. Supplying the multiplier-prime family

Take fixed `.10≤α≤.46`, `m=⌊w/(log w)²⌋`, D the product of m distinct primes from `(w²,2w²]`, `S=2^{w−m/3}`, `S/2<s≤S`. Thus `log D=o(w)` and `D<S^.02` eventually. Use the common medium set of §1, deleting also all factors of `1+64pg j²`, `g,j≤L` positive integers; the deletion costs `o(1)` reciprocal mass. We will reach at least

    X L^{−θ₀−o(1)}   distinct b,     θ₀=D(2)=2 log 2−1,                (7)

with `D|b` (D without argument denotes the bank), and Type II lifts attaining the unrestricted minima with

    (1,H) → (H,b) → (bs,c),     H>4b,    X<b<2X,   c∈V,

such that (1) holds in the rough-label version of §2 with `g=r(s)d`, `d|D` and r(s) prime in `(L^α,2L^α]` dividing s. This g is squarefree; **it is not required to divide b**. The first arrow is MESH §1 with `g₀=1`, period D, zero class, the second is §1 here. We give the changes needed to MANY §§1–6, in particular because restricting s after counting successful labels would be unjustified.

### 4.1. A fixed subfamily of multipliers

Use all s having a prime divisor in the indicated interval, choosing the least such r(s), before seeing b. With MANY's indicator `I_s` that `4bs−1` has no prime divisor through S, except on relative `O(L^−100)` of the multiples of D in `(X,2X)`,

    ∑_{s in subfamily} I_s ≫ S/w².                                    (8)

For each candidate prime r, sift the interval of integers j with `S/2<rj≤S` by odd primes `≤S^.02` not dividing b, forbidding the one class for `4brj≡1`. The interval length is `≫S^.32` since `α≤.46`; the linear sieve at level `S^.15` has parameter `7.5>2`, errors `O(S^.15)` and gives `≫S/(rw)` such j by Mertens. Thus `≫ S/w²` distinct s survive by PNT, as s has `O(1)` prime divisors that large. Condition on b at the primes through `S^.02` (these include D's factors). At the remaining primes through S each survivor persists with probability `≫1` by Mertens and independence in the period model. Changing the digit at l changes the count by at most `2(S/l+1)` using the entire s interval; the squared costs total `O(S^{2−.02})`. Bounded differences gives failure probability `≪exp(−c S^.02/w⁴)`. The full period `exp(O(S))=X^{o(1)}` transfers this to the stated progression.

**Product option.** One can instead start with any fixed set of `≫L^α/w^C` odd squarefree integers r in `(L^α,2L^α]` coprime to D, for a fixed C. Use the least available such divisor r(s). In the small sieve omit primes dividing r as well; the same lower count applies. Multipliers s have at most `τ(s)` representations. By `∑_{s≤S}τ(s)²≪S(1+log S)^3` (expand by divisors and take their gcd), Cauchy still leaves `≫S/w^{2C+5}` distinct survivors. Bounded differences then works with another fixed power of w. Everywhere (8) is used below a fixed power loss suffices. The resulting labels use the composite variant of §§2–3. This includes fixed-length products from prime dyads of positive fixed log-sizes summing to α, by PNT and bounded representation count, with the harmless constant-width change of the final interval. Nothing is selected using b except whether the fixed s passes the tests.

### 4.2. Retaining full signed and spacing costs

On the b progression use the MESH profile test Φ of `b²+4p`, with π its independent-digit probability. Apply MANY's definitions and weights to just this subfamily, replacing its `g|D` everywhere by `g=r(s)d`, `d|D`. In particular the small test asks for exactly the medium and band lists in (1), all split for `−pg`, no other primes through `Z₀`, and marks a pair of primes in `(X^.18,X^.19]`. The large-prime factor `R_{sg}` is the product of `1+(−pg/l)` over distinct primes `l>Z₀` of the label. Here are the checks for applying the estimates, with equation numbers in this paragraph referring to MANY:

* At distinct s,u and fixed d,d′ the centered signed bound (3) still holds. In the first `R−1` expansion the distinguished-prime coefficient in (H) is now the character of `−p r(s)d`, with `r(s)d≤L`; the second label's band character uses its own `r(u)d′`. Both are fixed before the expansion in `mk+u−s=a h′` (dummy variables of MANY). The `4suD` class, `Q`-pair mark, lengths and truncations there are unchanged. INTERSECT (1) permits the coefficient integer through `L^10`, and the ordinary marks for Φ concern `b²+4p` alone with forbidden overlaps removed. No character need be inferred from the marks. All external losses in MANY §2 still fit since `S≤L^.70`, `D=L^{o(1)}`. The fact that r(s) divides s poses no unit-class issue for primes above `Z₀`.
* `m_g` and the double-split mean in (5) are uniform at each s. For one s and distinct d,d′, the product character has nonsquare part that of `dd′`. For different s,u the small-prime label comparisons only use disjointness of their hit classes above S and fixed character tests on the respective primes. Each individual twist retains ramification at p. The same unordered-list calculation gives

      a_s=∑_{d|D} m_{r(s)d}=2^{−w+m+o(m)},     S a_s=2^{2m/3+o(m)},

  uniformly, since `w^.98+O(w^.3+w^.1 log w)=o(m)`. Here `a_s` denotes the mean, not the cofactor count in MANY. The model-to-interval comparison of §3 there is unchanged (at most four large prime marks, total size `X^{.76+o(1)}`; no new digit on b).
* Consequently, centering the unsigned sum **at `I_s a_s` for each s**, (6) and (8) there bound each of its and the signed sum's Φ-weighted second moments by `π 2^{2m/3+o(m)}+O(L^−35)`. Indeed the unsigned off-diagonal uses `O(a_s a_u/S)` after separation, the same-s double splits have exponentially smaller cost than the one-split terms, and the signed diagonal uses (7) there at fixed q. Uniform exponent errors are `o(m)`. With (8) here, Chebyshev gives a positive total split count except on Φ-mass `≤π 2^{−2m/3+o(m)}+O(L^−30)`. As in MANY §4, discard squares of medium primes in any label at cost `O(L^{1−10⁹})`. We need only one split pair, not a lower count after cofactor-weight truncation.
* Use MANY §5's covering with m in place of its bank size. It applies to each fixed s,d with `Nj₀=w−o(m)`, since `100w^.9/m=o(w^−.04)` and `log(w/m)=O(log log w)`. Thus the failure probability in independent second digits of the mandatory medium hits is `exp(−Ω(m log w))`, uniformly in the remaining orientations. The union over s,d must retain the exact split-list mass: on Φ this costs `π S 2^m 2^{−w+o(m)} exp(−Ω(m log w))+O(L^−80)` by MANY §5's digit transfer. The resulting length `n·2^{−w+m/6}≤8X·2^{−m/6}` fits inside V. One may also require `E|c` for any one fixed `E≤2^{m/7}`, since all primes of E are below S and the same independent switches may be multiplied by `E⁻¹` at the medium primes before testing the interval for `c/E`.

This proves the needed exception bound on each b-profile. To transfer through the *actual* arrivals W of MESH, repeat MANY §6: for `I≤10` multiply the exception estimate by `exp(wI+O(w^.9))`, use `π≤exp(−wI+O(w^.4))` and sum the `exp(O(w^.1 log w))` profiles. The high-I tail costs `O(L^−2+o(1))` by MESH's second moment. Thus the normalized W-loss is `exp(−Ω(m))`. The proof of MESH (4) still applies at this smaller m, since `w^.98,w^.9=o(m)`: the surviving weight is `≥exp(−o(m))`, some profile retains that much, hence `I−Δ=o(1)` and `I≤θ₀+o(1)` by MESH §5. This gives (7), using `D=L^{o(1)}`. On any success `(g/n)=1` by reciprocity since each odd prime of g divides bs; splitting at every prime of n implies `(n/p)=−1`. The prescribed squarefree coefficient and §1 lock apply unchanged. ∎

### 4.3. Two-drop count

At `α=.455`, take one tuple per b on any set of `X L^{−θ₀+o(1)}` distinct successful b, with unit weights. Since `y_{θ₀}=2`, `B(2)=3 log 3−2 log 2−1<.90955`, (6) gives at least

    X L^{−θ₀−.455−o(1)} ≥ X L^−.842

**distinct c**. In particular this counts receivers, not `(c,g)` pairs. The optional fixed progression through `2^{m/7}` does not change the displayed exponent.

## 5. Retaining a further move

Use §4 instead with `α=.113`. We show that (7) still holds after requiring a third drop

    (bs,c) → (cj,z),     X L^−.00005<z<2X L^−.00005,

where `j≤L`, Type II again attains the unrestricted minimum and its coefficient is a squarefree divisor e of c. Use TAIL §3 at `t=1,δ=.0001` for every g of §4. On our common medium set and in each `F_g(c)` profile with `I≤3, ∑ hw t_i≤100w`, the number of c admitting no such extension is

    ≤ X L^{−I−.5+.0001+o(1)} + O(X L^−6).                           (9)

This is the sum of TAIL (6) over the column count v, using `D(v)+min(v,.9)log 2≥.5`, and its spacing and column tails. It uses **no arrival test**. For uniformity: `g≤L` is fixed in each such application. The prime twists on the incoming count are ramified at p and its two marks avoid the forbidden classes by our omissions; the free columns of c use only one further mark. The detector and the determinant comparison do not require g to divide a particular D. The normalized `O(L^−7)` per-cell remainder in TAIL suffices since the profile and v counts are `L^{o(1)}`; any full-interval spacing failure `O(X L^−30)` per g can also be added. In the extra fixed-progression option of §4, we still charge (9) on **all c**. For each actual extension use the transfer proof of §1 with `(b,s,g,c)` replaced by `(c,j,e,z)`, since `e|c`, `e` is squarefree and `n=4cj−1` divides `z²+4pe`. In particular the final move does not presume `r(j)|j` in its correction.

Use the deletion of §§1–2 and the cap (4) on the unit-weight supply (7). Profiles above `I=3` cost negligibly even without (9): for heavy profiles the total is `≤X L^{Δ−I+o(1)}` and `2Δ≤I+.58046+o(1)`; for light ones use `X L^{α−I+o(1)}`. Now multiply (9) by (4) and sum over **all** g and profiles. Light profiles cost `≤X L^{α−.5+.0001+o(1)}` and heavy profiles cost `≤X L^{−.5+.0001+o(1)}` since `Δ≤I`. The absolute remainder is negligible as `I≤3`. In particular the light exponent is `−.3869`, strictly below `−θ₀=−.386294…`. We can therefore keep (7) with the extra move, and (6) now guarantees at least

    X L^{−θ₀−(.90955−.113)−o(1)} ≥ X L^−1.183

**distinct c with that extension available**. We may choose one history per distinct c. All decimal comparisons here follow for example from `.69314718<log 2<.69314719`, `1.09861228<log 3<1.09861229` by the series `log y=2∑_{i≥0}((y−1)/(y+1))^{2i+1}/(2i+1)` with 40 terms and the geometric tail.

The `α=.455` support and `α=.113` support are not being intersected. In the latter the repetition cost is larger but (9) can pay for *every* allowed multiplier correction at once. Neither is a bound for distinct final z with arbitrary columns.
