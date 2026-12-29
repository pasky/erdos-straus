# ONE — locking the other type with a small rational residue

## §0

Result: An elementary Type I lock at a large direct level gives the **unrestricted** minimum and excludes Type II ties (§1); two strict whole-debt drops ending there on a worked example (§2).

Result (§§3–4): Two further locked Type I drops by factors `≥√log Y` occur at relative density 1 among primes in each specified incoming progression, even conditioning on all the original BIT signs being unfavorable.

Label: PROVED relative to [z129 CHARGE](../z129/CHARGE.md) §3 for the Type II steps and elementary arithmetic. The Type I lock adapts that proof, but is proved here. §§3–4 also use Dirichlet GRH (external Lean check reported in [z84 LIT_SCOUT](../z84/LIT_SCOUT.md) §2; unrefereed; deductions here not formalized), the classical GRH prime-character estimate, Mertens, CRT and elementary divisor bounds.

Scope: At each selected level the minimum ranges over both types, all credits and all lifts. Not a minimum over levels or a compactness assertion. The example is separate from the asymptotic results. §§3–4 vary p after fixing the incoming data; no second drop at a prescribed prime is forced. No ES proof or disproof.

Review: none.

Triage: NULL (partial transfer).

STATUS delta: none.

|Screen|Where|
|---|---|
|F1 odd squares|No split Type II launch prime 3 mod 4 for a unit square. No exit asserted from a lock.|
|F2 numerator eight|The numerator 4 enters the lifts and complementary labels; no even-factor condition, numerator-eight exit or conclusion at 131,241.|
|F3 composites|Prime p throughout; no extension to 4545.|
|F4 restricted|Not even an integral triple, much less ★, López or II₁. No restricted prediction at 409,2521,3361.|

The lock uses the actual divisors of one x at fixed p including near squares. It neither finds an ES divisor in a moving class nor infers one from parity. The final tied divisor problem remains.

## 1. An unrestricted Type I lock

Fix a prime `p≡1 (4)`. At a direct `k≡3 (4)`, `0<k<p`, set `x=(p+k)/4`. Minimize the debt over

    T=1 (I) or p (II),     G|x,   u>0,    k|T+4Gu²,
    D=(u,x/G),   credit GD,   debt h=u/D.

All coordinates are positive integers. Debt 1 suffices for ES as in [z128 SWAP](../z128/SWAP.md) §1. Credit is for the exhibited lift, not every minimizer.

**Theorem.** Suppose `d y|x`, y odd, `H>1`, `(H,x)=1`, and

    q=d H²,       k | p q+y,
    1+16q³ x² H²/k² + y < k,
    16q² y² H⁴ x²/k² + y² H² < k.                                 (1)

Then `G=x/(d y), u=d H` gives a Type I lift of credit `x/y`, attaining the unrestricted minimum H. Every minimizer is Type I. In particular these conditions are automatic **as to the size inequalities only** if `d,y,H,x/k≤p^.05` and p is sufficiently large.

**Proof.** Multiplication of `1+4Gu²` by y gives `y+p q` modulo k, and `(x,k)=1`. Also `D=d` for this lift. For a competitor with debt `h≤H` write `x=G D V, u=D h`, reusing G now for the competing coefficient. Multiplication by V shows

    I: k | q V−y D h²,           II: k | V+D h²,                     (2)

using `p q≡−y (k)` in I. Equality `qV=yD h²` in I forces `H²|h²` since `yD` is coprime to H, so it only gives ties. Otherwise either `V≥k/(2q)` or `D≥k/(2y H²)`.

In the first case `4Gu²=4xD h²/V ≤16q²x²H²/k²`, excluding I by size. In II use `k|4qGu²−y`; by (1) equality is required, impossible by oddness of y.

In the other case `G V²=xV/D ≤4y² H⁴ x²/k²`. Multiplying (2) by `4qGV` yields

    I: k | 4q² G V² + y² h²,      II: k | 4q G V² − y h².

Again (1) excludes I. In II equality implies `H²|h²`, hence `h=H`, giving `4d G V²=y`, impossible. Finally the size check follows from `q≤p^.15`, `k≥p^.95/4` and left sides `O(p^.7)`. ∎

Unlike CHARGE §3, the numerator in the small rational residue `−p≡y/q (k)` is not a multiple of the square of the debt. The **denominator** contains this square, with H absent from x. The coefficient, not the root, now holds most of x. In the case `d=y=1` the credit is all of x, so this configuration can absorb any of its divisors.

## 2. A two-drop check

Use the prime from [z130 FAN](../z130/FAN.md) §4:

    p = 61160948997075243844593554620623245978519108195450881.

For replay `840·2^140|p−1`, `11^((p−1)/2)≡−1 (p)` and `p<2^280`, proving primality by the order at any prime divisor. Take

    k₀=(p+4·26²)/163,   k₁=(p+4·26²·22²)/103,   k₂=(p·13²+1)/470.

All are integral direct levels. At `k₀,k₁` use II with `G=1`, `u=26,26·22` respectively. The two gcds are 1 and 26; substitution in CHARGE §3 (2) with `R=u², W=26,22` gives the two locks. At `k₂` use (1) with `d=y=1, H=13`:

    x₂ = 20788216175069723838667702873711837329932824540900592,
    22|x₂,     (13,x₂)=1.

Both size inequalities follow directly. Thus the (credit, minimum debt) pairs are `(1,26)→(26,22)→(x₂,13)`. The preceding debt enters the next credit in full on both steps. No earlier credit retention is required.

## 3. A conditional population at an actual incoming debt

Here **p varies** in a specified population, in contrast to BIT's theorem for each fixed p. Put

    Y large,   L=log Y,   w=log L,   Z=Y^.05.

Use primes in any interval `I⊂(Y,2Y]` of length `≥Y/3`. Take

    Z/L² < v ≤ 2Z,    lcm(8v,840)|M ≤ Y^.27,
    p≡a mod M,    (a,M)=1,    a≡1 mod 24.                          (3)

Allow also any prescribed signs `(p/n_i)=±1` (Jacobi), at most `L/w` tests with odd `1<n_i≤Y^.2`. Each `n_i` must have a prime `r_i` of odd valuation which divides neither M nor any other `n_j`. Write `R=∏r_i`; empty products and no tests are allowed. Call this the population. Relative proportions are among its primes, with all constants uniform in these data. We use Dirichlet GRH throughout §§3–6.

**Lemma.** Except for proportion `O(w⁴/√L)` of this population, there are `≫√L/w⁴` distinct direct levels with Type I minimizers of credit x divisible by v and minimum debt H, where

    U=v/√L,   U/2<H≤U,   k=(p H²+1)/(2J),   v^2.02<J≤v^2.08.         (4)

The next prescription is allowed to depend on the entering debt v and its entire old prime progression. No distribution of v is needed. The powers 2.02 and 2.08 allow a second application below. This is a calculation with large coefficients `G=x`, not the short-price refit `U|C+4g u², g u≤U^.62` in [PIVOTS](../z129/PIVOTS.md) §§3,5.

### 3.1 Transfer to primes

Use weights `log p`; returning to unweighted exceptional proportions costs at most an absolute factor. For any compatible refinement to one reduced class modulo `M'` a multiple of M, coprime to R and `M'≤Y^.48`, the log weight is

    |I|/(2^s φ(M')) · (1+O(Y^−.018)),                             (5)

where s is the number of signs. Expand the progression by characters modulo `M'` and the signs by products of Jacobi characters. Every nonempty product of signs is nonprincipal even after twisting by a character modulo `M'`, by one of the `r_i`. The classical GRH prime-character error `O(√Y log²(DY))` for modulus D suffices, including the principal term after subtracting the main term: `log D=O(L²)` and `2^s=Y^o(1)`. This gives (5) at both the original and the refined modulus. Compare the projections in [BIT](../z129/BIT.md) §2. In particular the population always exists under the assumptions. We never use GRH to supply a sign at a *fixed* p.

### 3.2 Trials and the lock

Take all pairs `(H,J)` in the bands (4) such that

* H and J are both free of primes `≤L`, coprime to `MR` and to one another;
* `2J≡−H²−a⁻¹ mod 8v`, with inverse taken on units.

For H the second condition requires avoiding `H²≡−a⁻¹ mod l` at every odd prime `l|v`; then J is in a unit class modulo `4v` (it is 3 mod 4 since H is odd). At 3 those extra exclusions are empty by (3). There are `≫U/w³` eligible H. Indeed exclude 0 at primes dividing MR or ≤L, also the at most two forbidden classes at each odd `l|v`. There are `O(L/w)` primes involved by the elementary maximal order bound for ω and the count of `r_i`. Inclusion-exclusion thus costs `exp(O(L/w))=Y^o(1)` in rounding; the main fraction is `≫w^−3` by Mertens through `L²`, with the larger primes costing `1−o(1)`. For each such H and on each full dyad `(V,2V]` within J's band, there are `≫V/(v w)` eligible J: start from its class mod `4v`, then exclude 0 at the remaining primes by the same count. These arguments also work if one additionally requires `(J,H²−1)=1`.

For one such pair the event is just

    p≡−H^−2 mod J.                                                  (6)

This ensures `8vJ | p(2J+H²)+1` by CRT with (3), hence k in (4) is integral and `x=(p+k)/4` is divisible by v. We have `k≡3 mod 4`, `0<k<p`. Require also `(H,x)=1`. Then §1 with `d=y=1` applies: `H≤p^.05` and `x/k≤p^.005` eventually, by (4). Thus H is the unrestricted minimum, and the lift with `G=x,u=H` gives the credit. Distinct successful pairs give distinct k: equality of levels forces equality of the minima, then J is determined.

### 3.3 Second moment

Write `λ_J=1/φ(J)` and `μ=∑_{H,J} λ_J` over trials. The counts in §3.2 and `≫L` full dyads imply

    μ ≫ U L/(v w⁴) = √L/w⁴.

Let N count (6) before the extra gcd requirement. Its mean is `(1+O(Y^−.018))μ` by (5). For two trials put `g=(J,J')`. The joint weight relative to the population is zero unless `g|H²−H'²`; when compatible it is

    (1+O(Y^−.018)) λ_J λ_J' φ(g).

Indeed `M J J'≤Y^(.478+o(1))`. For the second moment the `g=1` terms are bounded in total by `(1+O(Y^−.018))μ²`. The identical trials contribute the mean. We bound all other terms with `g>1` as follows.

* For `H=H'` and `J'>J`, fix the first trial and sum over divisors `g|J`. For a given g one has `4vg|J'−J`. Thus `∑_{J'} λ_J' ≪ w L/(v g)` for these larger J', using `t/φ(t)≪w` at all relevant sizes and summing the harmonic series over the positive differences. With the φ(g) weight and all divisors of J this costs `v^−1+o(1)` per first trial before its own weight. Double for the reversed ordering.
* For `H≠H'`, every possible `g>1` exceeds L. For fixed g,H, the total `λ_J` over `g|J` is

      ≪ w (L/(vg) + v^−2.02),

  since `(g,4v)=1` and the two congruences give at most one class modulo `4vg`. When `g>v`, fix H,H' first. There are `v^o(1)` divisors of their nonzero square difference, all `≤v²`. Multiplying the preceding bound twice and then by g costs `≪v^(−2.04+o(1))` per H,H' after summation; the total is `o(1)`.
* For `L<g≤v`, the second summand of that bound is absorbed. The number of pairs of H,H' with `H²≡H'² mod g` and `(H H',g)=1` is `≪U τ(g)(1+U/g)` by the odd prime-power root count. Summing now over all such odd g costs

      ≪ (w L/v)² U ∑_{L<g≤v} τ(g) (1/g + U/g²)
      ≪ (w L/v)² U (L² + U w/L) ≪ μ² w^11/L,

  by the elementary divisor mean and partial summation.

This proves `Var N ≪ μ + μ² w^11/L`, so the relative loss from `N<μ/2` is `O(w⁴/√L)`. Discarding `(H,x)>1` costs little as well. A prime `l|H` dividing x requires `2Jp≡−1 mod l`; it is coprime to `MJR`, so (5) at `M J l` gives a cost `≪λ_J/l`. For each H the total `λ_J` is `≪wL/v`. Summing the additional cost over `l>L` gives

    ≪ (wL/v) ∑_{l>L} U/l² ≪ μ w⁵/L.

Here the sum can even run over all integers beyond L. Markov's inequality at `μ/4` proves the lemma. ∎

## 4. Two more strict drops, even with no favorable BIT sign

**Theorem.** Under (3) with `Z<v≤2Z, M≤Y^.11`, at all but proportion `O(w⁴/√L)` of the population one can make **two** moves

    v → H → H',

both of form (4), with the entire incoming debt dividing the displayed new credit and the strict drop between unrestricted minima if v itself is a minimum. In fact there are `≫√L/w⁴` distinct first levels with `≫√L/w⁴` distinct next levels **per first level**. There is no disjointness claim across different parents.

**Proof.** For every trial `(H,J)` in §3, refine (3) by (6) and each possible reduced class modulo H. The new modulus `M J H≤Y^(.264+o(1))` is coprime to R and divisible by `8H`; also `H>Z/L²`. Thus the lemma with `v=H` applies uniformly to each such refinement, keeping the very same sign tests. The initial condition `(H,x)=1` is decided already modulo H. Hence the expected number of first successes failing the next supply is `O(μ w⁴/√L)`, by summing over trials with (5). Markov at `μ/8` and the proof of §3 leave the claimed number of first levels. ∎

In particular the theorem applies when the entering debt is an actual b in [BIT](../z129/BIT.md) §1 with the two locks there, in a progression fixing those locks as detailed below. It even applies **inside** the population where **every** BIT sign `(4bs−1|p)` is positive (here the vertical bar denotes the Legendre symbol). By [SIGN](../z129/SIGN.md) §4 there is then no Type II lift at *any* of those complementary labels, regardless of credit or lift. The two Type I steps do not need those labels. The cost of this conclusion is variation of p. In particular it does not resolve BIT §3's correlation problem for a prescribed prime.
