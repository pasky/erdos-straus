# ONE — locking the other type with a small rational residue

## §0

Result: An elementary Type I lock at a large direct level gives the **unrestricted** minimum and excludes Type II ties (§1); two strict whole-debt drops ending there on a worked example (§2).

Result (§§3–4): Two further locked Type I drops by factors `≥√log Y` occur at relative density 1 among primes in each specified incoming progression, even conditioning on all the original BIT signs being unfavorable.

Result (§§5–6): At genuine BIT arrivals with every tested Type II sign blocked, a thin part of the prime population even reaches debt 1 by two Type I steps despite absence of the corresponding direct shortcut.

Label: PROVED relative to [z129 CHARGE](../z129/CHARGE.md) §3 for the Type II steps and elementary arithmetic. The Type I lock adapts that proof, but is proved here. §§3–6 also use Dirichlet GRH (external Lean check reported in [z84 LIT_SCOUT](../z84/LIT_SCOUT.md) §2; unrefereed; deductions here not formalized), the classical GRH prime-character estimate, Mertens, PNT, CRT, reciprocity, elementary divisor bounds and the necessary sign test of [z129 SIGN](../z129/SIGN.md) §4. §5 adapts [z129 BIT](../z129/BIT.md) §§1–2. No effective onset or priority claim.

Scope: At each selected level the minimum ranges over both types, all credits and all lifts. Not a minimum over levels or a compactness assertion. The example is separate from the asymptotic results. §§3–6 vary p after fixing the incoming data; no second drop at a prescribed prime is forced. The integral witnesses in §6 are an elementary Type I subfamily. No general ES proof or disproof.

Review: none.

Triage: NULL (partial transfer).

STATUS delta: none.

|Screen|Where|
|---|---|
|F1 odd squares|No split Type II launch prime 3 mod 4 for a unit square. At a square, `p+1` has no divisor 3 mod 4 as required by (8).|
|F2 numerator eight|The numerator 4 enters the lifts and complementary labels; no numerator-eight exit or conclusion at 131,241. In §6 the terminal j has exactly one factor of 2.|
|F3 composites|Prime p throughout, including in the sign projections; no extension to 4545.|
|F4 restricted|The §6 exit is Type I on a thin family only, not ★ or II₁. No restricted prediction at 409,2521,3361.|

The lock uses the actual divisors of one x at fixed p including near squares. It does not infer a divisor from parity. §6 counts a tied divisor only by varying p; the pointwise problem remains.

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

## 5. Realizing the population with the original BIT parameters

Here is one choice for **every** sufficiently large Y. It has `p≡1 mod 840`. All bits in BIT's entire range will fail at the entering b. The primes are not prescribed before setting up the population.

Take an interval I as in §3 on which the integer `J₀=⌊log p/(4000 log log p)⌋` is constant (at most one jump on `(Y,2Y]`). Put `A=⌊J₀/10000⌋, B=lcm(1,…,A)³, S=⌊A/10⌋` as in BIT. Choose

    1.2Z < b < 1.8Z,   B|b,     n_s=4bs−1  (1≤s≤S).

These labels are pairwise coprime, since a common prime divides the difference of the multipliers and all primes through A divide b. Each is `3 mod 4`, hence nonsquare. Put `N₀=∏ n_s`.

**Optional rank check.** We can even require the simultaneous full rank up to parity used in [SIGN](../z129/SIGN.md) §3 and BIT §2. For each n the Legendre columns for primes `r≤A` at primes of n annihilate the valuation parity vector by reciprocity, including 2 since `n≡7 mod 8`. A further independent annihilator gives a squarefree divisor e other than 1 and the squarefree part of n, with `(r/e)=1` for all r. Then `f=min(e,n/e)` is nonsquare, `f≤√n`, and `(r/f)=1` throughout. As in BIT, `f≤exp(L^.07)` is impossible by the GRH estimate `O(√A log²(fA))=o(A)` for this nonprincipal symbol on primes through A. Above that bound test `⌊L^.04⌋` odd primes through A; their product has log `o(L^.07)`. After fixing f modulo 4, CRT and reciprocity bound the proportion of qualifying f on each dyad by `O(2^−⌊L^.04⌋)`. For each such f with `(f,Bs)=1` the cost of `f|4bs−1` is `O(Z/(B f))` b including rounding since `B=Y^o(1)`; if not coprime it costs zero. Thus deletion over all s and dyads is `o(Z/B)`. Fix a remaining b. No later proof uses this rank.

Choose a product P of `J₀` distinct primes in `(1.3L²⁰,1.6L²⁰]`, avoiding divisors of `b(b²−4)∏_{s≤S}(16b²s²−1)`. Also choose a prime `t≡3 mod 8` in `(2L⁸,3L⁸]` avoiding `bN₀`. Only `O(L²)` primes are excluded. If desired take `∑_{l|t+1, l odd prime} 1/(l−1)≪1` as in BIT: the prime mean on this dyad is bounded by the GRH progression bound at `l≤L` giving proportions `≪1/(l−1)`, and `O(1)` larger prime divisors per t. These choices exist by the prime number theorem in fixed progressions.

Take a prime Q with

    40Z < m=P Q ≤ 60Z,     m≡3 mod 8,     H₀=(m+1)/4,
    (H₀,(t+1)/4)=1,    t∤H₀(4H₀²−1),    Q∤ b N₀ (b²−4).

Indeed prescribe one unit class for Q modulo `8t rad((t+1)/4)` by avoiding `m≡−1` at the odd primes of `(t+1)/4`, and `−1,1,−3` at t. Here P is a unit modulo this modulus, `P=Y^(.005+o(1))`. The GRH prime estimate leaves many choices even after excluding the indicated divisors.

Take `v=b`, `M=lcm(840,8b m t)=Y^(.1+o(1))` and the reduced class

    a≡1 mod lcm(840,8b),   a≡−b²/4 mod m,   a≡−4H₀² mod t.          (7)

In particular `(a+1,M)=2` by the exclusions. Use **all** the tests `(p/n_s)=+1`; `N₀` is coprime to M and the distinguished primes exist by nonsquareness and pairwise coprimality. Thus (5) supplies `Y^(.9+o(1))` primes in this population. Each has `(n_s/p)=+1` by reciprocity.

At every one of them P is admissible in BIT §1: all primes of m split for `−p`, and P avoids `1+64p s²` by construction. We have `b∈Ω`, `32p^.05<m≤32p^.05 exp(.001J₀)`, and t split in BIT's range. Take the actual incoming levels

    k₀=(p+4H₀²)/t,       k₁=(p+4H₀² b²)/m.

Both are integral by (7), the second using `4H₀≡1 mod m`; both are `3 mod 4` and in `(0,p)`. At the first, `t x₀=p(t+1)/4+H₀²` gives `(H₀,x₀)=1`. At the second, `x₁=H₀ V`, `m V=p+H₀ b²` gives `(b,V)=1`. CHARGE §3 with `G=1`, `u=H₀,H₀ b` applies as in SIGN §4 (`x/k≤Y^(.05+o(1)), u²≤Y^(.2+o(1)), k≥Y^(.95+o(1))`, both left sides `≤Y^(.7+o(1))`). Hence the unrestricted (credit of exhibited minimizer, minimum debt) pairs are `(1,H₀),(H₀,b)`. This is the actual strict arrival in BIT's statement, not an assertion about whether Q survives every intermediate thinning of BIT's proof.

Combining with §4 gives **three consecutive strict drops** `H₀→b→H→H'` at relative density 1 in this population. At b the failed signs exclude all II lifts with the listed complementary labels, not arbitrary II lifts at larger multipliers. Both new steps are Type I.

## 6. A thin part reaches 1 without the corresponding direct shortcut

Stay in §5's population. In this section a **unit exit from v** means a Type I step of the specific form `G=x, u=1, v|x`, hence debt 1. Equivalently a direct k has

    k | p+1,       k≡−p mod 4v.                                     (8)

It is an ES solution: for `j=(p+1)/k`, use denominators `x, jx, pjx`. This is an elementary subfamily. Absence of (8) does **not** preclude a general Type I or II payment of v, even one with credit x but `G<x`.

**Theorem.** A proportion `b^(−1+o(1))` of the population has a path

    H₀ → b → H → 1

of the following shape and has **no unit exit directly from b**. The first step is the fixed arrival of §5. The second uses a trial of §3.2 with `v=b` and `(J,H²−1)=1`, (6) and `(H,x)=1`. The last is a unit exit from H with `j=2r` for a prime `V<r≤2V`, `V=b^2.06`. All steps are between unrestricted minima. The estimate is for this shape only, with the density taken over p. In particular it gives integral solutions on a thin family, not a way to shrink H to 1 at each prime in §4.

**Proof.** Use the mean count of paths, then bound multiplicities. Keep the indicated trials, whose total weight μ is still `≫√L/w⁴` by §3.2. After (6), refine once more to a reduced class c for p modulo H. Require

    (c+1,H)=(2Jc+1,H)=1.

This ensures the second-step gcd since `8J x=p(2J+H²)+1`. The cost is negligible in relative terms: every prime divisor l of H exceeds L, so the forbidden fraction is at most `∑_{l|H} 2/(l−1)=O(1/w)` by the size of H. Call the combined class `a₁` modulo `M₁=M J H≤Y^(.264+o(1))`. Then `(a₁+1,M₁)=2` by (7), `(J,H²−1)=1` and the choice of c.

For this class seek primes r in the stated dyad with

    2r≡−1−a₁⁻¹ mod 8H,     r∤M₁R.                                   (9)

This is one unit class mod `4H` by the restriction on c and `a₁≡1 (8)`. There are `≫V/(H L)` such primes by GRH, since `√V=b^1.03` and `H≤b`. Exclude further those admitting `1≤z'≤b^.9` with

    r z'≡−1 mod 4b       or       r z'≡−2 mod 8b.                    (10)

For each z' each alternative requires at most one class of r mod `4b` (in the second case `(z',8b)=2` is necessary). As `(H,b)=1`, combining with (9) excludes `O(b^.9(1+V/(bH)))=o(V/(HL))` candidates. Thus the same lower count remains.

Finally require `p≡−1 mod r`, giving a class `a₂` modulo `M₂=M₁ r≤Y^(.367+o(1))`. By (5) the relative cost given `a₁` is `(1+o(1))/(r−1)`. Formula (9) ensures `8Hr | p(2r+1)+1`, hence a unit exit at `k=(p+1)/(2r)`, which is in `(0,p)` and `3 mod 4`. The credit there is the whole new x, a multiple of H. This completes the third strict drop.

**No shortcut.** Even after this last prescription only a vanishing fraction of the refined population has (8) from b. Indeed at such a shortcut put `j₀=(p+1)/k₀'`, where `k₀'` denotes its direct level. Then `k₀'≡−1 mod 4b` by (7). Also `j₀` is even and `4b j₀ | p(j₀+1)+1`, so `j₀≡−2 mod 8b`. Therefore some divisor `z≤√(2Y+1)` of `p+1` lies in one of these two classes. Since `(a₂+1,M₂)=2r`, its gcd with `M₂` divides `2r`. For each z count **integers** in `a₂ mod M₂` and `−1 mod z`: there are `O(Y (z,M₂)/(M₂ z))` since `M₂ z=o(Y)`. When `r∤z`, sum using `z≥4b−1` and steps ≥`4b`. When `r|z`, write `z=r z'`; by (10), `z'>b^.9`, again in at most two classes with steps ≥`4b`. Together the bound is `≪Y L/(M₂ b^.9)`, negligible against `≫Y/(2^S M₂ L)` primes by (5). This comparison is why we avoided small representatives in (10).

**Path count.** Summing the cost of the last choice over r gives `≫1/(HL)`. Sum over the accepted c and the trials to get expected number of paths with no shortcut `≫μ/(U L)≫1/(b w⁴)` in the original population (`U=b/√L`). For each p, r divides `p+1`; once r is known H divides the last x; then J divides `pH²+1`. All choices have at most `Y^o(1)` multiplicity together by the divisor bound. This proves the claimed lower proportion.

For the upper bound count all paths in the stated shape. Given a trial with (6) and a class modulo H, (9)'s congruence is necessary; even counting integers gives `O(V/H)` choices. A terminal prime r cannot divide M or R by size, or H, and if `r|J` then (6) gives `r|H²−1`, impossible. Thus (5) applies to each r, costing `O(1/H)` altogether in conditional proportion. Sum over classes and trials: `μ≪U w L/b` by §3.3, so the proportion is `≪w L/b`. This completes the estimate. ∎

**Limit.** Unlike the last equality at PIVOTS §4's prescribed R, the terminal label here can vary even after the earlier arithmetic conditions. But the last line still requires an actual divisor of `p+1` in a specified class. We paid for that divisor by varying p. The population estimate does not give a last step from a general debt, an integral completion at any of the earlier levels, or even a second locked drop for every input prime.
