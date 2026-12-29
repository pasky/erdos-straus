# ONE — locking the other type with a small rational residue

## §0

Result: An elementary Type I lock at a large direct level gives the **unrestricted** minimum and excludes Type II ties (§1). The two drops in §2 illustrate credit tracking only: the same p has direct locks at smaller debts 3 and 5.

Result (§§3–4, rel. Dirichlet GRH): For `L=log Y, w=log L`, two locked Type I drops by factors `≥√L` occur outside proportion `O(w⁴/√L)` of the primes (counting or log weight) in each §4 population: `Y^.05<v≤2Y^.05`, (3) with `M≤Y^.11, a≡1 (24)`, ≤`L/w` sign tests with private odd-valuation primes outside M. This includes all BIT signs unfavorable for the particular data of §5, not for arbitrary BIT progressions.

Result (§§5–6): At genuine BIT arrivals with every tested Type II sign blocked, a thin part reaches 1 by two Type I steps despite no direct unit exit (8) from b. The classical `k|p+1, k≡3 (4)` family is expected to be generic without credit conditions (assessment); this counts credit links, not new ES coverage.

Result (§7, separate thin family): At `≥Y^(.976−o(1))` primes `p≡1 (840)` in `(Y,2Y]`, a BIT arrival with all S signs blocked can continue through Type I to a classical `k|p+1` solution already supplied by `p≡−1 (r)`, but **no** direct level with `b|x` has a Type II lift of debt `≤Y^.0001`. Hard primes here mean the Mordell classes `1,121,169,289,361,529 mod 840`.

Result (§8): Varying p in §5's population with b carrying a marker, outside proportion `O(w⁴/√L)` both new Type I levels can be chosen so the pure II minimum at each exceeds `Y^.002 v/√L>v` for its incoming v. This concerns the selected levels only. In the modified thin family of proportion `b^(−1+o(1))` the separation holds at the first new level, and the terminal II minimum is 2.

Label: PROVED. §1, §7.2, (14) and §8.1 are elementary and unconditional. §2 and the incoming Type II locks use [z129 CHARGE](../z129/CHARGE.md) §3; the exact tie count in §2 also uses PARI `isprime`. §§3–6, §7.1 and §§8.2–8.3 use Dirichlet GRH (external Lean check reported in [z84 LIT_SCOUT](../z84/LIT_SCOUT.md) §2; unrefereed; deductions here not formalized), the classical GRH prime-character estimate, Mertens, PNT, CRT, reciprocity, elementary divisor bounds and the necessary sign test of [z129 SIGN](../z129/SIGN.md) §4. §4's application uses [z129 BIT](../z129/BIT.md) §1 and SIGN §4; §5 adapts BIT §§1–2. No effective onset or priority claim. Numerically vacuous at accessible sizes: even `S≥1` needs `J₀≥10⁵`, hence `log p≥4·10⁸ log log p` (of order `10¹⁰` or more).

Scope: At each selected level the minimum ranges over both types, all credits and all lifts. Not a minimum over levels or a compactness assertion. The example is separate from the asymptotic results. §§3–8 vary p after fixing the incoming data; no second drop at a prescribed prime is forced. The modulus budget caps §4's method at two post-arrival drops; the debt remains `Y^(.05+o(1))`. The integral witnesses in §§6–8 are an elementary Type I subfamily. No general ES proof or disproof.

Review: Five independent cross-lab Opus reviews, all ACCEPT-WITH-FIXES.

* [A](../../data/z131/xreview/REVIEW_ONE_OPUS.md) `f64147059` on `59c12d9bd`: §0, §1 line by line, §2 primality, locks and enumeration of the minima (exhaustiveness subject to BPSW on three cofactors), and the smaller-lock comparison.
* [B](../../data/z131/xreview/REVIEW_ONE_OPUSB.md) `a1e471d32` on `75a7820b3`: §0 changes, §§3–4 by hand including (5), counts, second moment and iteration, 60 toy minima. The private-prime condition in §4 is made explicit below; the later realization was not in this pin.
* [C](../../data/z131/xreview/REVIEW_ONE_OPUSC.md) `969dc4f2f` on `074bf4032`: §§5–6 by hand, §1 recheck, §2 replay, §§3–4 as used, toy sign, realization and path checks. §5 optional rank deletion checked for plausibility only.
* [D](../../data/z131/xreview/REVIEW_ONE_OPUSD.md) `685b6d22d` on `32cdc090e`: §7 supply, dependencies and incidence count by hand, nine toy primes, symbolic identity and reduction (12) on 3,993 lifts. Only full audit of §7.
* [E](../../data/z131/xreview/REVIEW_ONE_OPUSE.md) `f6ab32940` on `c32a71246`: §8 by hand including the modifications to §§3–6, (15) at 141 levels and 15 trial constructions. §7 corollary as an implication only.

The replays do not certify the asymptotics. No independent audit of external inputs, priority or the edits after review.

Triage: NULL (partial transfer, including §8); §7 METHOD-CX (direct low-debt Type II only).

STATUS delta: none.

|Screen|Where|
|---|---|
|F1 odd squares|No split Type II launch prime 3 mod 4 for a unit square. At a square, `p+1` has no divisor 3 mod 4 as required by (8).|
|F2 numerator eight|The numerator 4 enters the lifts and complementary labels; no numerator-eight exit or conclusion at 131,241. In §6 the terminal j has exactly one factor of 2.|
|F3 composites|Prime p throughout, including in §§3–4's sign projections in `a≡1 (24)`; no extension to 4545.|
|F4 restricted|§§3–4 give no integral exit. §§6–8 use the classical Type I `p+1`-divisor family, not ★ or II₁; the thinness is in the credit conditions. No restricted prediction at 409,2521,3361.|

The lock uses the actual divisors of one x at fixed p including near squares. It does not infer a divisor from parity. §§6–8 count a tied divisor only by varying p; the pointwise problem remains.

## 1. An unrestricted Type I lock

Fix a prime `p≡1 (4)`. At a direct `k≡3 (4)`, `0<k<p`, set `x=(p+k)/4`. Minimize the debt over

    T=1 (I) or p (II),     G|x,   u>0,    k|T+4Gu²,
    D=(u,x/G),   credit GD,   debt h=u/D.

All coordinates are positive integers. Debt 1 suffices for ES as in [z128 SWAP](../z128/SWAP.md) §1. Credit is for the exhibited lift, not every minimizer.

**Theorem.** Suppose `d y|x`, y odd, `H>1`, `(H,x)=1`, and

    q=d H²,       k | p q+y,
    1+16q³ x² H²/k² + y < k,
    16q² y² H⁴ x²/k² + y² H² < k.                                 (1)

Then `G=x/(d y), u=d H` gives a Type I lift of credit `x/y`, attaining the unrestricted minimum H. Every minimizer is Type I. The size inequalities in (1), not the divisibility `k|pq+y` or `(H,x)=1`, hold automatically when `d,y,H,x/k≤p^.05` and p is sufficiently large.

**Proof.** Multiplication of `1+4Gu²` by y gives `y+p q` modulo k, and `(x,k)=1`. Also `D=d` for this lift. For a competitor with debt `h≤H` write `x=G D V, u=D h`, reusing G now for the competing coefficient. Multiplication by V shows

    I: k | q V−y D h²,           II: k | V+D h²,                     (2)

using `p q≡−y (k)` in I. Equality `qV=yD h²` in I forces `H²|h²` since `yD` is coprime to H, so it only gives ties. Otherwise `max(qV,yD h²)≥k` in I or `V+D h²≥k` in II, so in either case `V≥k/(2q)` or `D≥k/(2y H²)`.

In the first case `4Gu²=4xD h²/V ≤16q²x²H²/k²`, excluding I by size. In II use `k|4qGu²−y`; by (1) equality is required, impossible by oddness of y.

In the other case `G V²=xV/D ≤4y² H⁴ x²/k²`. Multiplying (2) by `4qGV` yields

    I: k | 4q² G V² + y² h²,      II: k | 4q G V² − y h².

Again (1) excludes I. In II equality implies `H²|h²`, hence `h=H`, giving `4d G V²=y`, impossible. Finally the size check follows from `q≤p^.15`, `k≥p^.95/4` and left sides `O(p^.7)`. ∎

**Ties and credit.** The minimizers are exactly the I lifts with `h=H, dV=yD`: the proof gives necessity, and conversely these factorizations `x=G D V` give `u=D H`, `(H,V)=1` and `Gu²=xdH²/y`, the same value as for the exhibited lift. The credit is `x/V`. For `d=y=1` this means `D²|x, G=x/D², u=DH`, with credit `x/D`. The exhibited lift (`D=1`) absorbs every divisor of x; all minimizers absorb a given divisor only if it divides every such `x/D`.

Unlike CHARGE §3, the numerator in the small rational residue `−p≡y/q (k)` is not a multiple of the square of the debt. The **denominator** contains this square, with H absent from x. The coefficient, not the root, now holds most of x.

## 2. A two-drop check

Use the prime from [z130 FAN](../z130/FAN.md) §4:

    p = 61160948997075243844593554620623245978519108195450881.

For replay `840·2^140|p−1`, `11^((p−1)/2)≡−1 (p)` and `p<2^176`, proving primality by the order at any prime divisor. Take

    k₀=(p+4·26²)/163     = 375220545994326649353334690924068993733246062548795,
    k₁=(p+4·26²·22²)/103 = 593795621330827610141684996316730543480768040745239,
    k₂=(p·13²+1)/470     = 21991915703203651510077256874224103341212189968151487.

All are integral direct levels. At `k₀,k₁` use II with `G=1`, `u=26,26·22` respectively. The two gcds are 1 and 26; substitution in CHARGE §3 (2) with `R=u², W=26,22` gives the two locks. At `k₂` use (1) with `d=y=1, H=13`:

    x₂ = 20788216175069723838667702873711837329932824540900592,
    22|x₂,     (13,x₂)=1.

Both size inequalities follow directly. Thus the (credit, minimum debt) pairs are `(1,26)→(26,22)→(x₂,13)`. The preceding debt enters the next credit in full on both steps. No earlier credit retention is required. At k₂ the three minimizers have `(G,D)=(x₂,1),(x₂/4,2),(x₂/16,4)` by §1: `x₂=2⁴·11·118114864631077976356066493600635439374618321255117` (PARI `isprime` returns 1 on the final factor). All three credits contain 22.

This illustrates credit bookkeeping, not a descent measure. At this p, direct locks with exact debts 3 at `k=(9p+1)/139246` and 5 at `k=(25p+1)/65206` already exist without the chain (review A; substitute in §1 with `d=y=1`). Even the latter has `22|x`.

## 3. A conditional population at an actual incoming debt

Here **p varies** in a specified population, in contrast to BIT's theorem for each fixed p. Put

    Y large,   L=log Y,   w=log L,   Z=Y^.05.

Use primes in any interval `I⊂(Y,2Y]` of length `≥Y/3`. Take

    Z/L² < v ≤ 2Z,    lcm(8v,840)|M ≤ Y^.27,
    p≡a mod M,    (a,M)=1,    a≡1 mod 24.                          (3)

Allow also any prescribed signs `(p/n_i)=±1` (Jacobi), at most `L/w` tests with odd `1<n_i≤Y^.2`. Each `n_i` must have a prime `r_i` of odd valuation which divides neither M nor any other `n_j`. Write `R=∏r_i`; empty products and no tests are allowed. Call this the population. Relative proportions are among its primes, with all constants uniform in these data. We use Dirichlet GRH for the population estimates throughout §§3–8. ES at almost all primes is classical. For earlier p-varying chains, including longer ones and stronger exception estimates on different populations, see [SIGN](../z129/SIGN.md) §5 and [RELAY](../z129/RELAY.md) §§1–3. Here the point is to accommodate a specified incoming progression and sign tests; private primes allow the latter by character independence under GRH. Compare BIT §§1–3 for the distinct fixed-p sign problem.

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

  by the elementary divisor mean and partial summation: `(wL/v)² U·Uw/L=w³≪μ²w^11/L`, and the other term is smaller.

This proves `Var N ≪ μ + μ² w^11/L`, so the relative loss from `N<μ/2` is `O(w⁴/√L)`. Discarding `(H,x)>1` costs little as well. A prime `l|H` dividing x requires `2Jp≡−1 mod l`; it is coprime to `MJR`, so (5) at `M J l` gives a cost `≪λ_J/l`. For each H the total `λ_J` is `≪wL/v`. Summing the additional cost over `l>L` gives

    ≪ (wL/v) ∑_{l>L} U/l² ≪ μ w⁵/L.

Here the sum can even run over all integers beyond L. Markov's inequality at `μ/4` proves the lemma. ∎

## 4. Two more strict drops, even with no favorable BIT sign

**Theorem.** Under (3) with `Z<v≤2Z, M≤Y^.11`, at all but proportion `O(w⁴/√L)` of the population one can make **two** moves

    v → H → H',

both of form (4), with the entire incoming debt dividing the displayed new credit and the strict drop between unrestricted minima if v itself is a minimum. In fact there are `≫√L/w⁴` distinct first levels with `≫√L/w⁴` distinct next levels **per first level**. There is no disjointness claim across different parents.

**Proof.** For every trial `(H,J)` in §3, refine (3) by (6) and each possible reduced class modulo H. The new modulus `M J H≤Y^(.264+o(1))` is coprime to R and divisible by `8H`; also `H>Z/L²`. Thus the lemma with `v=H` applies uniformly to each such refinement, keeping the very same sign tests. The initial condition `(H,x)=1` is decided already modulo H. Hence the expected number of first successes failing the next supply is `O(μ w⁴/√L)`, by summing over trials with (5). Markov at `μ/8` and the proof of §3 leave the claimed number of first levels. ∎

**Limit of this iteration.** At these scales each refinement consumes a factor `JH≥Y^(.151−o(1))` in the modulus, while the debt after both steps is still `Y^(.05+o(1))`. Even starting with only `M≥8v`, two refinements exceed the `Y^.27` budget for another application of §3 (itself using (5) through `Y^.48`). Thus the argument supplies two more drops, not iteration to 1.

**BIT application, restricted to the specified population.** In §5 we take `v=b∈(1.2Z,1.8Z)` and (7) modulo `M=lcm(840,8b m t)=Y^(.1+o(1))`, fixing the two locks of [BIT](../z129/BIT.md) §1. We require each `n_s=4bs−1` to have a private odd-valuation prime outside M, not merely to be nonsquare. §5 verifies this by pairwise coprimality and `(N₀,M)=1`. We do **not** assert this hypothesis, or nonemptiness of the all-positive population, for arbitrary BIT arrival progressions. A class forcing a negative bit already gives the BIT drop at an arrival satisfying BIT's one-bit criterion.

For this choice, impose every `(n_s/p)=(p/n_s)=+1` by Jacobi reciprocity at `p≡1 (4)` and (5). By [SIGN](../z129/SIGN.md) §4 there is then no Type II lift at any of those complementary labels, regardless of credit. This is not an exclusion of Type II at the new levels: by (14) each §3 lift also supplies II debt `2H` with credit x. The two Type I steps avoid the labels, but vary p; this does not resolve BIT §3's fixed-p correlation problem.

## 5. Realizing the population with the original BIT parameters

Here is one choice for **every** sufficiently large Y. It has `p≡1 mod 840`. All bits in BIT's entire range will fail at the entering b. The primes are not prescribed before setting up the population.

Take an interval I as in §3 on which the integer `J₀=⌊log p/(4000 log log p)⌋` is constant (at most one jump on `(Y,2Y]`). Put `A=⌊J₀/10000⌋, B=lcm(1,…,A)³, S=⌊A/10⌋` as in BIT. Choose

    1.2Z < b < 1.8Z,   B|b,     n_s=4bs−1  (1≤s≤S).

Even one tested sign needs `J₀≥10⁵`, numerically vacuous at accessible sizes. For sufficiently large Y we have `1≤S≤L/w` and `n_s≤Y^.2`. These labels are pairwise coprime, since a common prime divides the difference of the multipliers and all primes through A divide b. Each is `3 mod 4`, hence nonsquare. Put `N₀=∏ n_s`.

**Optional rank check.** We can even require the simultaneous full rank up to parity used in [SIGN](../z129/SIGN.md) §3 and BIT §2. For each n the Legendre columns for primes `r≤A` at primes of n annihilate the valuation parity vector by reciprocity, including 2 since `n≡7 mod 8`. A further independent annihilator gives a squarefree divisor e other than 1 and the squarefree part of n, with `(r/e)=1` for all r. Then `f=min(e,n/e)` is nonsquare, `f≤√n`, and `(r/f)=1` throughout. As in BIT, `f≤exp(L^.07)` is impossible by the GRH estimate `O(√A log²(fA))=o(A)` for this nonprincipal symbol on primes through A. Above that bound test `⌊L^.04⌋` odd primes through A; their product has log `o(L^.07)`. After fixing f modulo 4, CRT and reciprocity bound the proportion of qualifying f on each dyad by `O(2^−⌊L^.04⌋)`. For each such f with `(f,Bs)=1` the cost of `f|4bs−1` is `O(Z/(B f))` b including rounding since `B=Y^o(1)`; if not coprime it costs zero. Thus deletion over all s and dyads is `o(Z/B)`. Fix a remaining b. This optional comparison with BIT's full rank condition had only a plausibility check in review C. No later proof uses it: only the necessary sign is needed.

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

of the following shape and has **no unit exit directly from b at any direct level**. In particular b does not divide the terminal x. The first step is the fixed arrival of §5. The second uses a trial of §3.2 with `v=b` and `(J,H²−1)=1`, (6) and `(H,x)=1`. The last is a unit exit from H with `j=2r` for a prime `V<r≤2V`, `V=b^2.06`. All steps are between unrestricted minima. The estimate is for this shape only, with the density taken over p. It counts credit links to a classical `p+1`-divisor solution, adding no ES coverage and giving no way to shrink H to 1 at each prime in §4.

**Proof.** Use the mean count of paths, then bound multiplicities. Keep the indicated trials, whose total weight μ is still `≫√L/w⁴` by §3.2. After (6), refine once more to a reduced class c for p modulo H. Require

    (c+1,H)=(2Jc+1,H)=1.

This ensures the second-step gcd since `8J x=p(2J+H²)+1`. The cost is negligible in relative terms: every prime divisor l of H exceeds L, so the forbidden fraction is at most `∑_{l|H} 2/(l−1)=O(1/w)` by the size of H. Call the combined class `a₁` modulo `M₁=M J H≤Y^(.264+o(1))` (using §4's `M≤Y^.11`). Then `(a₁+1,M₁)=2` by (7), `(J,H²−1)=1` and the choice of c.

For this class seek primes r in the stated dyad with

    2r≡−1−a₁⁻¹ mod 8H,     r∤M₁R.                                   (9)

This is one unit class mod `4H` by the restriction on c and `a₁≡1 (8)`. There are `≫V/(H L)` such primes by GRH, since `√V=b^1.03` and `H≤b`. Exclude further those admitting `1≤z'≤b^.9` with

    r z'≡−1 mod 4b       or       r z'≡−2 mod 8b.                    (10)

For each z' each alternative requires at most one class of r mod `4b` (in the second case `(z',8b)=2` is necessary). As `(H,b)=1`, combining with (9) excludes `O(b^.9(1+V/(bH)))=o(V/(HL))` candidates. Thus the same lower count remains.

Finally require `p≡−1 mod r`, giving a class `a₂` modulo `M₂=M₁ r≤Y^(.367+o(1))`. By (5) the relative cost given `a₁` is `(1+o(1))/(r−1)`. Formula (9) ensures `8Hr | p(2r+1)+1`, hence a unit exit at `k=(p+1)/(2r)`, which is in `(0,p)` and `3 mod 4`. The credit there is the whole new x, a multiple of H. This completes the third strict drop.

**No shortcut.** Even after this last prescription only a vanishing fraction of the refined population has (8) from b. Indeed at such a shortcut put `j₀=(p+1)/k₀'`, where `k₀'` denotes its direct level. Then `k₀'≡−1 mod 4b` by (7). Also `j₀` is even and `4b j₀ | p(j₀+1)+1`, so `j₀≡−2 mod 8b`. Therefore some divisor `z≤√(2Y+1)` of `p+1` lies in one of these two classes. Since `(a₂+1,M₂)=2r`, its gcd with `M₂` divides `2r`. For each z count **integers** in `a₂ mod M₂` and `−1 mod z`: there are `O(Y (z,M₂)/(M₂ z))` since `M₂ z=o(Y)`. When `r∤z`, sum using `z≥4b−1` and steps ≥`4b`. When `r|z`, write `z=r z'`; by (10), `z'>b^.9`, again in at most two classes with steps ≥`4b`. Together the bound is `≪Y L/(M₂ b^.9)`, negligible against `≫Y/(2^S M₂ L)` primes by (5). This comparison is why we avoided small representatives in (10).

**Path count.** Summing the cost of the last choice over r gives `≫1/(HL)`. Sum over the accepted c and the trials to get expected number of paths with no shortcut `≫μ/(U L)≫1/(b w⁴)` in the original population (`U=b/√L`). For each p, r divides `p+1`; once r is known H divides the last x; then J divides `pH²+1`. All choices have at most `Y^o(1)` multiplicity together by the divisor bound. This proves the claimed lower proportion.

For the upper bound count all paths in the stated shape. Given a trial with (6) and a class modulo H, (9)'s congruence is necessary; even counting integers gives `O(V/H)` choices. A terminal prime r cannot divide M or R by size, or H, and if `r|J` then (6) gives `r|H²−1`, impossible. Thus (5) applies to each r, costing `O(1/H)` altogether in conditional proportion. Sum over classes and trials: `μ≪U w L/b` by §3.3, so the proportion is `≪w L/b`. This completes the estimate. ∎

**Limit.** Unlike the last equality at PIVOTS §4's prescribed R, the terminal label here can vary even after the earlier arithmetic conditions. The last line still requires an actual divisor of `p+1` in a specified class. We paid for that divisor by varying p. Without `v|x`, any `k≡3 (4)` dividing `p+1` already supplies this elementary solution, expected to be generic even in §5's population (assessment, not a density estimate here). §6 adds no ES coverage and says nothing at primes for which `p+1` has no such divisor. It concerns transfer of b into the H-level credit and H into an integral exit, not a last step from a general debt, an integral completion at any earlier level, or even a second locked drop for every input prime.

## 7. Excluding Type II debt ≤Y^.0001 at direct levels with b dividing x

Unlike SIGN §4's use at the BIT labels `4bs−1`, the exclusion here is not restricted to any list of complementary labels. This uses a **different** progression at b. In particular (7) is not maintained.

**Theorem.** For every sufficiently large Y there are at least `Y^(.976−o(1))` distinct hard primes (here `p≡1 mod 840`) in `(Y,2Y]`, each with an actual BIT arrival `H₀→b` as in §5 (original parameters, all S signs positive) and a continuation

    b → H → 1,            H ≍ Y^.001,

through Type I, again with unrestricted minima and full transfer of the previous debt. The classical `k|p+1` endpoint is available independently from `p≡−1 (r)` in (11); the transfer `H|x′` is imposed by congruences. The assertion of interest is that for the indicated b:

1. At **every** direct level with `b|x`, every Type II lift has debt `>Y^.0001`. The exclusion covers every Type II lift at those levels, whatever its credit or coefficient, and in particular rules out every Type II direct payment of b reaching 1.
2. There is no unit exit (8) from b. Every Type I lift at any of the same levels has price `Gu ≥ Y^(.0175−o(1))`.

The theorem does not exclude other Type I exits. The supply is again relative to Dirichlet GRH; the count removing the low-debt (`≤Y^.0001`) Type II transfers (§7.2) is elementary. There is no assertion at a prescribed prime.

### 7.1 Build the family

Keep I, `J₀,A,B,S` from §5. Choose **fixed** primes on the following dyads (lower endpoints shown):

    H ≍ Y^.001,     H≡1 mod 8B,
    J ≍ Y^.015,     J≡−1 mod 4B,     2J+1≢0 mod H,
    r ≍ Y^.003,     r≡−1 mod 4H.

The GRH progression estimate applies with room in each case (`B=Y^o(1)`; an extra forbidden class modulo H in the second line). Set `T=2J+H²`, so `T≡−1 mod 8B` and `T≍Y^.015`. Here T denotes this integer and not the type parameter of §1.

Allow **all** `b=B l` in the band of §5 with l prime, hence `l=Y^(.05+o(1))`. There are at least `Y^(.05−o(1))` choices by PNT. For each, the labels are again pairwise coprime nonsquares; no optional rank condition is needed, since all signs will be obstructed. Choose t and P as in §5. Take **all** Q there, thus at least `Y^(.045−o(1))` choices per b, retaining the coprimalities in §5. All of `H,J,r` are coprime to `8b m t` by size and the prime ranges. For the signs at n we also want every `n_s` coprime to `H J r`. We may delete b violating this: for each prime e of `H J r` and each s the possible l lie in one class modulo e, so `O(S(1+Z/(B Y^.001)))` b are lost. Retain the same orders of counts.

Impose the progression

    p≡−T^−1 mod 8b,     p≡−b²/4 mod m,      p≡−4H₀² mod t,
    p≡−H^−2 mod J,      p≡1 mod H,           p≡−1 mod r.             (11)

It is reduced, in `1 mod 840` since `840|8B`, and its modulus `M*=8b m t J H r` is `Y^(.119+o(1))`. Impose all signs `(p/n_s)=+1` as before. By (5) there are at least `Y^(.881−o(1))` primes for each pair `(b,Q)`. Both original locks and the sign obstruction follow as in §5; at the new direct level `k=(pH²+1)/(2J)`, `8b J | pT+1` and `(H,x)=1` by (11) and `H∤2J+1`. The lock §1 applies with `d=y=1` since `x/k≪Y^.013`. The terminal `k=(p+1)/(2r)` gives (8) from H by `r≡−1 mod 4H` and `p≡1 mod H` (with `p≡1 mod 8`); explicitly `8H r | p(2r+1)+1`.

Write `a*` for the class in (11). Then `(a*+1,M*)=2r`: at b use `T≡−1 mod 8B`, `1<T<l`; at J use `H²−1<J`; at t,m use the exclusions from §5. A unit exit from b would again give a divisor `z≤√(2Y+1)` of `p+1`, this time satisfying

    T z≡1 mod 4b       or       z≡T−1 mod 8b.

In either class `z≫Y^.015`, as `T≍Y^.015` and `b≍Y^.05`. The same integer CRT count as in §6, now even using the crude bound `(z,M*)≤2r` throughout, costs `≪(Y/M*) r L Y^−.015`, negligible against the population. At any direct level with `b|x` we also have `kT≡1 mod l`, hence `k>l/T`. For Type I, `1+4(Gu)²≥1+4Gu²≥k`, proving the price claim.

Summing gives at least `Y^(.976−o(1))` primes: the multiplicity at any one p is `Y^o(1)`, since b divides `pT+1` with **fixed** T, then Q divides `4p+b²`. It remains to remove affordable Type II lifts at any of these b.

### 7.2 The incidence estimate

Count primes p from (11) admitting a Type II lift at some direct x divisible by a qualifying b, with debt `h≤Y^.0001`. Forget almost all the restrictions on p, keeping

    J | T p+1,          l | T p+1,     l | x,     l prime ≍ Z/B.

Take `x=G D V` as in §1. Then `k|V+D h²`. We may divide D and V by their common gcd, moving its square into G, since `(k,x)=1`. We arrive at

    x=G a c ≍ Y,    (a,c)=1,      p=4G a c−k,
    j k=α a+β c,    {α,β}={1,h²},   (k,h)=1,    l|T k−1.           (12)

Here j is positive and the order of a,c is free with their coefficients. Any prime dividing both k and h would divide V by `k|V+D h²`, contradicting `(k,x)=1`. Write `D₀=Z/B=Y^(.05+o(1))` for the scale of l. All divisor counts below are `Y^o(1)`; we allow factors of that size for dyadic partitions too.

If `l|G`, fix `a,c,h,α,β`, then choose `k|α a+β c` and `l|T k−1`. There are `O(Y/(a c D₀))` multiples G of this l. Thus this case costs `Y^(1+.0001+o(1))/D₀` by harmonic summation.

Otherwise order so `l|a`. Use dyads with `a≍A₁,c≍C₁,G≍G₁`, so `A₁ C₁ G₁≍Y`. For `k≤2β c`, fix k and `l|T k−1`. There are `O(A₁/D₀)` choices for a, then `O(1+C₁/k)≪β C₁/k` for c by (12), then `O(G₁)` for G. Summing costs `Y^(1+.0003+o(1))/D₀` including all h.

For `k>2β c` we have `j k≤2α a`, and `l|T β c−j`. On a k-dyad of scale K fix c and `j≪h² A₁/K`. If `j≠T β c` this gives `Y^o(1)` choices for l. The class `T k≡1 mod l` then gives `O(1+K/D₀)≪K T/D₀` choices for k since `k>l/T`. Now a is fixed. With G and h included, this case costs at most

    Y^(1+.0003+o(1)) T/D₀ = Y^(.9653+o(1)).

**Identity.** At `j=T β c`, (12) gives `α a=β c(T k−1)`. Thus `c|α`; write `D=α/c≤h²`. Substitution gives

    D a=β(T k−1),       D(T p+1)=(4G c β T−D)(T k−1).

In particular `G k≪Y h²/T` from `G a c≍Y`. The prime J divides `T p+1`, and `J∤D` since `D≤h²<J`. Hence J divides one of the last two factors. Since `T≡H² mod J`, this requires either

    J | H² k−1      or      J | 4G c β H²−D.                        (13)

Both dividends are strictly positive (`H²>h²≥D`). Thus k in the first case, G in the second, runs in one class modulo J with first allowed value at least `J/(4 h⁴ H²)`. The respective coefficients are units since `J>4h⁴ H²`. The reciprocal sum of that variable through `O(Y²)` is `O(L h⁴ H²/J)`, by summing the first term and the subsequent harmonic tail. The product bound on G k therefore costs `≪Y h⁶ H² L/(T J)` pairs per h,c and order. The pair determines a and p. Even allowing `h²` choices of c for each h the total is

    ≪ Y^(1+.0009) H² L/(T J) = Y^(.9729+o(1)).

This is smaller by a power than §7.1's supply. The exclusion follows without any upper bound on the complementary label or the competing price. ∎

The exclusion is an exceptional-set count over p, not a structural obstruction at each prime; the exponent margin is `.976−.9729=.0031`. For example the identity `T p+1=(4GT−1)(T k−1)` with `b|T k−1` would actually pay in II at a direct k: take `a=T k−1, c=h=1` in (12), so `x=G a`. The displayed estimate with cutoff `h≤H` would instead give exponent `.981>.976`. We do not exclude an intermediate Type II debt such as H or a different Type I mark. The terminal solution is classical from `p≡−1 (r)` alone since `r≡3 (4)`, and `H|x′` is congruence-imposed. The contribution of §7 is the exclusion at `b|x` levels, not additional ES coverage or a lower bound at a prescribed p.

## 8. Two levels at which Type II cannot even lower the incoming debt

There is a distinction between avoiding the failed labels at b and **needing** Type I at the new level. In §§3–4 we used `G=x`, so there is a Type II alternative of debt `2H` on that level if we forget attainment of the unrestricted minimum. In general

    (I, G,u)  →  (II, x/G, 2G u)                                     (14)

is a valid change at the same k: the new polynomial is congruent to `p(1+4Gu²)` modulo k. The new gcd is G, credit x and debt `2u`, not necessarily twice the old debt. Given §7 item 1 (the incidence estimate in §7.2), this also excludes every I lift with `u≤Y^.0001/2` at its indicated levels, subsuming the no-unit-exit clause. In general the II minimum is at most twice the least Type I u. Hence to have II minimum above v, a Type I minimizer of debt h must have `D>v/(2h)`; the `G=x` choices of §§3–4 cannot separate the minima by more than a factor two.

### 8.1 Exact separation at one level

Take §1 with `y=1` and d prime or 1. Keep `q=dH²`, and suppose for some `W≥2dH` that

    2+16q³ x² W²/k² < k,       16q² W⁴ x²/k² + W² < k.              (1′)

Then among lifts of debt `≤W`, every Type I debt is a multiple of H and every Type II debt a multiple of `2dH`. In particular

    unrestricted minimum = Type I minimum = H,
    Type II minimum = 2dH.                                         (15)

Indeed rerun (2) with the competitor bounded by W. The only possible I case is `qV=D h²`, implying `H|h`. The only possible II case is `4d H² G V²=h²`, implying `2dH|h` by squarefreeness of d. The exhibited I lift and (14) realize both minima. At equality for II necessarily `G V²=d`, so `G=d,V=1` and that lift is unique. This argument also works at `H=1`, where the I minimum is automatic. No ceiling is imposed on the competing credits.

### 8.2 Population and claims

Call a prime in `(Y^.002,Y^.003]`, `1 mod 24`, a marker. Require the entering b in §5 to contain one, d, fixed once b is chosen. This extra condition leaves a positive fraction of the available b before the optional rank check: the markers have reciprocal sum bounded below by the PNT in the fixed class and partial summation, choices divisible by each are counted in the progression `B|b`, and b has at most 26 such prime factors. Thus §5 including the rank check still works. Keep **the same population** (7) with every BIT sign unfavorable.

**Theorem.** Outside a relative proportion `O(w⁴/√L)` we can require **both** moves of §4 to have the following stronger property, at the same order of multiplicity. For incoming v equal to b and then H, output an unrestricted minimum in `(v/(2√L),v/√L]`, by a Type I lift of credit x divisible by v. At **each** new level the pure Type II minimum, even without the transfer requirement, is greater than `Y^.002 v/√L`. Thus a Type II lift at the selected level cannot even lower v. This is not a statement about all possible levels paying v.

Moreover a proportion `b^(−1+o(1))` has the delayed exit of §6 in the **modified shape** below, with the same separation at the first new level and no unit exit directly from b. At the terminal level Type I pays and the pure Type II minimum is 2. This does not impose §7's exclusions at other levels. The endpoint remains the classical `k|p+1` solution; it adds no ES coverage.

### 8.3 Trial and proof

For one application take (3) with `M≤Y^.264` and a marker d dividing v. Use (4) with these changes:

    k=(p d H²+1)/(2J),      d v^2.02<J≤d v^2.08,
    2J≡−d H²−a⁻¹ mod 8v,      p≡−(d H²)⁻¹ mod J.                   (16)

Require H to contain some marker (needed for the first output only; harmless to retain on the second). Keep all the coprimalities and roughness in §3.2; also impose `(J,d H²−1)=1`. As before `8vJ|p(2J+dH²)+1`, so `v|x`. Require `(H,x)=1`. Then `G=x/d, u=dH` has gcd d and credit x. Here `x/k≤Y^.005`, `q=dH²≤Y^.103`, `W=2dH≤Y^(.053+o(1))`, using `H≤2Z/√L`. The left sides of (1′) are `≤Y^(.43+o(1))`, much smaller than `k≥Y^.995/4`. Thus (15) applies and `2dH>Y^.002 v/√L`.

Here are the changes in the estimates, to check that no density is being claimed on an unexamined sparse subset.

* For H avoid the roots `dH²≡−a⁻¹ mod l` at odd `l|v`; still at most two, none at 3 by `d≡1 (24)`, also none at d. At 2 we use `d≡1 (8)` as well as `a≡1 (8)` and H odd: `2J≡−2 (8)`, hence `J≡3 (4)`. Thus J has a unit class modulo `4v`; odd d alone would not ensure this (`d≡3 (4)` would force J even). In counting H in the specified band, for each marker e not dividing MR count `e|H` by §3.2's inclusion-exclusion. It leaves `≫U/(e w³)` possibilities, since `U/e≥Y^(.047−o(1))` and e exceeds L. The excluded markers dividing MR number `O(L/w)`, negligible in reciprocal sum; summation and bounded multiplicity still give `≫U/w³`. The additional coprimality for J deletes only `O(L/w)` primes, none forced to divide J, so the count `≫V/(vw)` per full J-dyad of scale V is unchanged. There are still `≫L` dyads.
* `J≤Y^(.107+o(1))`, so `M J J'≤Y^(.478+o(1))` and `M J l≤Y^(.421+o(1))` for primes `l|H`. The GRH errors in (5) remain valid. The covariance congruence is still `g|H²−H'²` because `(d,g)=1` and d is fixed in a trial family. Equal-H spacing `4vg`, the weight bound `≪w(L/(vg)+v^−2.02)` and both ranges of different-H costs in §3.3 apply verbatim (the larger J lower endpoint only helps). Since gcd losses still require `2Jp≡−1 mod l`, both conclusion and exceptional bound in §3 follow for (16).
* Initially `M≤Y^.103` by §5. In §4's second application `M J H≤Y^(.260+o(1))`, in range. For each incoming H choose one of its markers deterministically as new d. The same conditional expectation and Markov argument applies; the first progression, trial, and class modulo H are fixed before the choice of the next trial.

For the thin assertion use §6's shape with the first trial replaced by (16) with the fixed d. The next level still uses `j=2r` exactly as there. To see the count, refine by c as in §6, avoiding `c≡−1` and `2Jc≡−1` at each prime of H. The class at J now uses the last congruence of (16), so `(a₁+1,M₁)=2` follows using `(J,dH²−1)=1`. The bounds on `M₁,M₂` in §6 still hold. Neither the r progression (9) nor (10) nor the no-shortcut count changes. The lower path weight is still `≫μ/(U L)`; for multiplicity, once r and H are specified, J now divides `p d H²+1`. For the upper count a terminal r dividing J would force `r|dH²−1`, excluded. Hence the same `≪w L/b` proportion bound holds. At the last `k=(p+1)/(2r)` apply §8.1 with `H=d=1,W=2` (local variables in (15)); `x/k≪b^2.06` gives (1′) immediately. This proves both claims. ∎

Thus (14) is a real obstruction to asserting scarcity of *all* Type II alternatives by the first construction alone; the large gcd in (16) is what makes a genuine Type I improvement necessary at the two new levels. We still choose p by counting in progressions rather than finding such levels at a given p.
