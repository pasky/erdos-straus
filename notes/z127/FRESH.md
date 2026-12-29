# FRESH — reciprocal exits with opposite signs at the two universal walks

## §0

Result: Outside `O(X exp(−c √(log X / log log X)))` primes `p≡1 (8)` in `(X,2X]`, the moduli q of `≫ √(log X / log log X)` classical congruence payments of each type have compatible index classes and divide one common adjacent pair on each walk (§2); at a different scale almost every prime `p≡1 (840)` with no `3 mod 4` prime factor of `3p+2` has this compatibility for both types at every h of §6.

Label: §§1–1.1 PROVED (elementary; walks from [UNROLL §§1,7](../z126/UNROLL.md)); examples at 583689289 and 3361 CERTIFIED (author Python and independent Opus A/B/C replays of both, below). §2 CONDITIONAL on Dedekind ERH, relative to effective Chebotarev and the prime ideal theorem under ERH, the prime number theorem in progressions under Dirichlet GRH (a consequence of ERH), classical upper-bound sieve, Mertens in fixed progressions, divisor bound and UNROLL §11's Kummer calculation. §6 CONDITIONAL on Dedekind ERH with the same inputs plus Brun–Titchmarsh, the classical lower semilinear sieve and Bombieri–Vinogradov as in [WILD §7](../z126/WILD.md). §§3,5,6 are proof sketches without tracked sieve or Chebotarev constants; not formalized. We have not verified the scope of the reported Lean check of ERH ([z99 LIT_UPDATE §1](../z99/LIT_UPDATE.md), [z113 LIT §3](../z113/LIT.md)).

Scope: The sieve is **over inputs**, not a transfer to every prescribed prime. No assertion of ES or either type at all large primes and no improvement of the general ES exceptional bound. For fixed q,h the §1 payment criterion uses only `p mod 8q`. At the full-order primes used here, the extra walk condition after arranging coprime odd parts of `q+1` is alignment of j modulo 4 (§4). On `W=(hp+a)/q` both classical divisor tests apply without the walks; at 3361 only the single test `(q,a,h)=(11,1,9)` is shown to miss II and pay I, not a failure of II at p (§1.1). No priority claim.

Review: cross-lab Opus on `a00e2e83d`, all ACCEPT-WITH-FIXES. [A](../../data/z127/xreview/REVIEW_FRESH_OPUS.md) `8a8c6a24f` checked §§1–1.1 line by line and §§3–6 budgets, replayed recurrences at five primes, sign algebra for q<400 and 14 lifted §4 examples. [B](../../data/z127/xreview/REVIEW_FRESH_OPUSB.md) `0a9a5ab20` checked §§1–5 line by line and §6 bounds, replayed §4 at full-order q<400, one joint CRT example and §6 densities for primes 5…59. [C](../../data/z127/xreview/REVIEW_FRESH_OPUSC.md) `77dbdd24e` checked §§1–6 with emphasis on §§4–6, replayed §4 on ten q and 122 class-tests (30 hits). All three independently verified both numerical examples. No audit of the full upstream inputs, ERH verification, priority, §7 search or these edits. A fixes 1–7, B F1–6 and C 1–7 addressed, using the conservative CONDITIONAL label.

Triage: NULL

STATUS delta: none.

|Screen|Application|
|---|---|
|F1 odd squares|At a common prime `q≡3 (8)` the norm walk forces `−p` to be a unit square modulo q, so `(p/q)=−1`. This fails for square units. No claim about scaled solutions.|
|F2 numerator eight|The denominator `8q` in the cofactor is `4·2q`, not `8·2q`. Neither reciprocal test supplies the extra 2. No inference to `8/241`; `131≢1 (8)`.|
|F3 composite zeros|The launch is at prime p via its norm representation. The count of lattice points overcounts primes and is not an existence assertion for composites such as 4545.|
|F4 restricted|In §2 the ratios are `2:q` and h grows; §1.1 allows other ratios and §6 includes fixed h. There is no assertion of universal success on the hard classes, or on ★, `II₁` or the López lines at their zeros. No minimum (global, symmetric, exact at a label, or otherwise) is used. The paired-positive winding-one criterion concerns Type II, not all ES; it is not used here.|

**Screen.** For the fixed-p part there is no estimate on an average, relaxation-to-integrality assertion, character-to-class inference or use of a shared large prime at two different shifts. For the almost-all part, all exclusions are measured against the population in a dyadic interval; the argument remains one-sided and does not infer a hit on any near-square subsequence. Compare [TRACE §§7–11](../z126/TRACE.md) (schedules without a row selector) and UNROLL §§7–12 (joint schedules, exact II at one ray under a digit hypothesis, and approximations). Here both directions come from the **same arithmetic test up to inversion**. The order and timing restrictions are imposed on the primes actually used to pay, not on some other collection of available factors.

## 1. Pointwise switch

Fix a prime `p≡1 (8)`. Write `P=p+1`, `λ=3+2√2`, and take

    v_j+u_j√2=(v+u√2)λ^j,       v²−2u²=−p,   u>0,
    C_m+S_m√p=(√P+√p)^m,

where `C_m=(z^m+z^(−m))/2`, `S_m=(z^m−z^(−m))/(2√p)`, `z=√P+√p`. For odd m write `C_m=√P A_m`, so `A_m,S_m` are integers and `P A_m²−p S_m²=1`. For the first equation use splitting at p in the norm-Euclidean ring `ℤ[√2]` and the unit of norm −1 as in UNROLL §1. We can take `√p ≤ v+u√2 < λ√p` by a shift; no minimum on the walks is assumed.

Use the two *adjacent* slots at `2j,2j+1` of the `N=2` walk and at `m,m+1` of the `N=P` walk. They are, by UNROLL (10) and §7.2,

    u_j(2u_j−v_j),  u_j(2u_j+v_j);       √P C_{m−1} C_m /2,  √P C_m C_{m+1}/2.

In particular every odd common divisor of `u_j,A_m` divides all four slots. For such a divisor Q the two adjacent sums `4u_j², P² A_m²` are both multiples of `(2Q)²`.

For a prime `q≡3 (8)` dividing this gcd, `q≠p`, the actual coordinates satisfy

    V² ≡ −p,    −p S² ≡ 1,    VS ≡ ±1     (mod q²),     V=v_j, S=S_m.       (1)

The signs can differ between the prime factors. On this q choose **any**

    h≡3 (8),   h | q+2,      e=(q+2)/h.                                     (2)

Thus `e≡7 (8)`, `0<h,e<q` for `q>3`. In what follows use only `q>3` and `q<p`. Here are two exact exits:

|sign of VS|cross test mod q|equivalently mod q|cofactor D|denominators|
|---|---|---|---|---|
|+|`h V = 2 S`|`p = −2/h`|`(p+e)/(8q)`|`2qD, 2phD, pqhD` (II)|
|−|`2 V = −h S`|`p = −h/2`|`(pe+1)/(8q)`|`2hD, qhD, 2pqD` (I)|

Indeed `V/S≡−p VS mod q`. Since `e≡2/h mod q`, the cross test and `e≡7 (8)` give integral D. Both triples follow by adding the reciprocals, with no test of *any* prime factor of D. Here D is a p-unit since `0<e<p`. The two denominators prime to p in I or the two multiples of p in II have ratio `2:q`. Thus different q give distinct unordered payments in their respective types. Neither payment requires that an old denominator survive.

**Selecting the sign.** For a potential q, (2) gives `(h/q)=−(−2/h)=−1` by quadratic reciprocity with Jacobi symbols. Both residue classes for p then have `(p/q)=−1`. But if `σ=((h−2)/q)`, then

    (P/q)=−σ  on II,       (P/q)=σ  on I.                                 (3)

Thus exactly one of the reciprocal targets belongs to the elementary odd-index tie schedule `(p/q)=(P/q)=−1` of TRACE (10): II when `σ=+1`, I when `σ=−1`. For `h=b²+2` this is the II rule of UNROLL §7.3. We allow both signs, in particular h need not be of that form. In the growing ranges below, **not one** of the paying q divides `3p+2` or `2p+3`: substituting the two residue classes would imply `q|h−3` or `q|3h−4`, with both positive and smaller than q.

For one `q≡3 (8)` with `(p/q)=(P/q)=−1` and λ of full order, appearances on both walks with either prescribed sign are automatic (§4). Thus for fixed q,h satisfying (2) the arithmetic payment test uses only `p mod 8q`: it is the classical congruence `p≡−2/h` or `−h/2 mod q` at `p≡1 (8)`. What may need alignment across q is the index class j.

At a prescribed prime this gives a constructive test: factor the common gcd, split q by the sign (1), and try (2) in the indicated cross test. Equivalently, test the least positive representative of `2 S/V` or `−2 V/S` modulo q as h. The simultaneous absence of I and II forbids **both** signed tests at every such pair. It does not force any new sign choice to meet (2). In particular once one has eliminated V and S there is still a moving-modulus problem, even though no fixed side integer `3p+2` is required.

**Example (integer certificate; not a census).** At `p=583689289≡169 (840)`, both `3p+2` and `2p+3` are prime. Take `(u,v)=(20735,16619)`, `j=5227, m=19045`. Use h=19 on **both** signs. The table gives residues modulo `q²`, not just modulo q.

|q|V|`u_j`|S|`A_m`|sign|e|D|
|---|---|---|---|---|---|---|---|
|587|75042|203689|162293|39916|+|31|124295|
|131|8967|14410|111|17030|−|7|3898688|

Check primality by trial division through the square root. To replay the residues by repeated squaring, use multiplication `(a,b)(c,d)=(ac+n bd,ad+bc)` with n=2 for the first walk and n=`pP` for the second. For the latter take `(a,b)=(2p+1,2)^((m−1)/2)`, giving `S=a+Pb`, `A_m=a+pb`. In particular `VS` is neither global sign modulo `(587·131)²`. This example illustrates §1, not the sizes or index normalizations of the asymptotic theorems.

### 1.1. Two classical divisor tests on the cofactor `(hp+a)/q`

The walks are unnecessary here: for any positive a and prime `q∤pa`, `q|hp+a` is just the always solvable class `h≡−a/p mod q`. Any such q can be absorbed into the factor b below. To see the walk notation, keep a common q as in (1) (`q≡3 mod 4` suffices), with `p∤a`. Orient m so `VS≡+1 mod q²`. Reversal is just the relabelling `S↦−S`: it preserves `A_m` and reverses the order of the adjacent slots since `C_{−i}=C_i`. Take any positive p-unit h in the class

    h V ≡ a S  (mod q),      so      W=(hp+a)/q  is integral.             (T)

In particular the least representative works. On reversing m once, the negative sign test for the **swapped** coefficients is automatic: `h V ≡ −a S_{−m}`. Keep the whole integer W, including any repeated q's. Neither `a` nor `h` has to be a walk factor.

For **any** positive factorization `W=b f` we can now try either row:

|orientation|criterion|D|denominators|
|---|---|---|---|
|m, II|`f≡−1 mod 4ah`|`(f+1)/(4ah)`|`a q b D, p a h D, p q b h D`|
|−m, I|`f≡−p mod 4ah`|`(f+p)/(4ah)`|`a h D, a q b D, p h q b D`|

These are exact, in both directions for the displayed shapes: multiplying through in the ES equation gives `hp+a=qb(4ahD−1)` and `hp+a=qb(4ahD−p)` respectively. Here `p∤qb` since `p∤a`, and `p∤D` since otherwise all three denominators would be multiples of p and their reciprocals would sum to at most `3/p`. Thus at a failure of both types, **every** divisor of the same W avoids both classes. The walk notation supplies no information about this factorization. For `b=1`, `(a,h)=(2,h₀)` in II and `(h₀,2)` in I give the §1 tests when (2) holds for `h₀`. Here the two orientations need **not** use the same coefficient 2. After eliminating the walks these are the two classical divisor tests on `hp+a`; compare [EXTRACT §14](../z88/EXTRACT.md) on `pU+2`, [CRITICAL §§7–9](../z93/CRITICAL.md) on `pd+2`. The walk does not ensure the remaining class, and changing orientation alone without swapping the coefficients would not give (T).

**One cofactor with no II divisor and an I divisor.** At `p=3361`, take `q=11`, `(u,v)=(41,1)`, `j=m=5`. Modulo 121, `(V,u_j,S,A_m)=(40,22,118,88)` by the same powering rule as above. With `a=1`, the least h in (T) is 9. Then `W=2750=2·5³·11`. Its divisors modulo 36 comprise

    {1,2,5,7,10,11,14,17,19,22,23,25,34}.

There is no II exit in this entire test at `(q,a,h)`. But `−p≡23`, and `f=275, b=10` give I with `D=101`, triple `(909,11110,336066390)`. In particular `b=1` fails both ways. This is not a failure of II at p: it is the `II₁ ∪ I_q` exception in [GEOM_LATTICE §§7,12](../z84/GEOM_LATTICE.md), with q the least nonresidue. The gcd of the three displayed denominators is `D=101`, not 11.

## 2. Multiplicity of classical congruences with compatible indices

**Theorem (CONDITIONAL on Dedekind ERH, inputs in §0).** Put

    R = √(log X / log log X),   L = b √(log X log log X),   Y=exp L,

for a sufficiently small fixed `b>0`. Except for `O(X exp(−c R))` primes `p≡1 (8)` in `(X,2X]`, there are `≫ R` distinct prime moduli q for each of the classical congruence payments `p≡−2/h` (II) and `p≡−h/2` (I) in §1. The selected `(q+1)/4` are pairwise coprime, and the prescribed signs align at `j≡0 (4)` as in (7). Thus all these q divide one common adjacent pair on each walk, with positive `j,m ≤ X^(1/4)`, `4|j`, `m≡1 (4)`. One can require `Y≤q≤Y²` and `q^.0005 ≤ h ≤ q^.003` for every payment. In particular these are not fixed h, bounded windows, or the large-q size band of UNROLL §12. No restriction is imposed on the factorization of D.

The key to the proof is to sieve the two **norm coordinates**, not assume that CRT for p alone controls which fourth of the norm orbit is being used. We first construct the lists to sieve against.

## 3. Weighted order sieve with either sign

Put `K=L^8`. Use disjoint dyadic intervals `(T,2T]⊂[Y,Y²]`, starting at T=Y, and assign alternating intervals to the two signs σ. There are `≫L` intervals per sign. In each, use pairs `(q,h)` with

    T<q≤2T prime,   T^.001 < h ≤ T^.002,   h≡3 (8),  h−2 nonsquare,
    q≡3 (8),       q≡−2 (h),      ((h−2)/q)=σ,
    no odd prime ≤K divides q+1,  ord_q(λ)=q+1.                         (4)

The order is in the norm-one torus over `𝔽_q` (`(2/q)=−1`). We claim that there are

    ≫ T / log K                                                        (5)

such pairs in each interval. For what follows one may retain only h with `h/φ(h)≤C₀`, for a sufficiently large absolute constant `C₀`. Before the cutoff the indicated h have `∑1/h ≫ log T` by the fixed progression and the bounded reciprocal sum of the values `b²+2`. The loss is at most `C₀^(−1)∑_{h≤T^.002} 1/φ(h) ≪ (log T)/C₀`, so the lower bound persists. Indeed `∑_{h≤x} 1/φ(h)=c log x+O(1)` follows by expanding `h/φ(h)=∑_{d|h} μ²(d)/φ(d)` and summing first over multiples of d, with `c=∑_{d≥1} μ²(d)/(dφ(d))` and `∑_{d≥1} log(2d)/(dφ(d))<∞`.

**Before the order test.** At each retained h we have `≫ T/(φ(h) log T log K)` primes. Indeed count `q≡3 mod 8, −2 mod h` by the GRH prime number theorem for progressions, requiring `q+1` free of the small odd primes. Those dividing h are already avoided. In the main term the remaining exclusions cost the product `∏(1−1/(r−1))` over odd primes `r≤K, r∤h`, which is `≫1/log K` by Mertens. This calculation survives imposing **either** sign: `h−2≡1 (8)` so the sign reads `(q/(h−2))`. There is a prime `l≥5` with odd valuation in `h−2`, since its squarefree part is `1 mod 8` and exceeds one. On fixing every other prime-power digit, both signs occur on at least a third of the permitted units modulo the l-part, even if `−1 mod l` is excluded. We used `(h,h−2)=1`. Coprimality at the factors of `h−2` is automatic for the primes counted.

For explicit error control first impose all small-prime exclusions at divisors of `h−2` by enumerating the allowed classes modulo `h−2` with the requested sign. On the remaining odd primes through K not dividing `h(h−2)` use the lower Bonferroni truncation through the first odd integer `≥(log log T)²` in the number of factors. The main term differs from the product by `o(1/log K)` by the exponential tail with argument `∑_{r≤K, r odd}1/(r−1) ≪ log log K`. There are `T^o(1)` squarefree products in the truncation and each is `T^o(1)`. With the at most `h−2` classes the total GRH error for this h is `≪T^(.502+o(1))`, using `O(√T log² T)` per progression. Thus before the order test we have (5).

**Order test.** As in [UNROLL §11](../z126/UNROLL.md), `λ^((q+1)/2)=−1`, by taking the norm of `1+√2`. A failure therefore requires an odd prime

    r>K,    r | q+1,     λ^((q+1)/r)=1  (mod q).

Crucially `r∤h` since `h|q+2`. We give the weighted deletion argument since ordinary positive density of full-order primes does not yield (5).

* `K<r≤T^.01`. Use UNROLL §11's Kummer field `ℚ(√2,ζ_r,λ^(1/r))` and the fixed field of its central involution sending `√2↦−√2` and the root of unity and the radical to their inverses. The fixed field is Galois of degree `r(r−1)`, unramified outside `{2,r}`, with normalized log discriminant `O(log r)`; the bad primes split completely there. These are precisely the field calculation and implication of §11, not a full-order conjecture. This field and `ℚ(ζ_h)` are disjoint by ramification. For each h the two conditions of splitting and `q≡−2 mod h` therefore cost at most

      O(T/(φ(h) r(r−1) log T) + √T (h r²)² log² T).

  Indeed the compositum has degree `≤hr²` and normalized log discriminant `O(log T)` by the discriminant inequality for composita, and effective Chebotarev under ERH with even the coarse degree-squared error suffices. Summing the main terms over r and h costs `O(T/K)` and the errors `O(T^.56)`.
* `T^.01<r≤T^(.5−η)`, with η small and fixed in `(0,.01)`. Ignore h. The GRH prime ideal theorem in the same fixed field, divided by its degree because of complete splitting, costs `O(T/(r(r−1) log T) + √T log² T)` per r as in UNROLL §11. The total is power-smaller than T, even weighting each q by `τ(q+2)=T^o(1)` as an upper bound.
* `r>T^(.5+η)`. Again ignore h. Each q divides one of the nonzero integer norms of `λ^i−1` for `1≤i≤3T^(.5−η)`. Their total logarithmic size is `O(T^(1−2η))`, still a power saving with the same divisor weight.
* `T^(.5−η)<r≤T^(.5+η)`. Here keep h and the small-prime exclusions. For fixed r,h the count is

      ≪ T / (h r log T log K),                                       (6)

  with constant independent of η. In the single class modulo `hr` given by `q≡−1 mod r, −2 mod h`, the progression has length `N≍T/(hr)≥T^.48`. Sieve the progression variable at odd primes `l≤T^.01`, omitting the primes of `hr`: forbid `q≡0 mod l`, and also `q≡−1 mod l` when `l≤K`. This is an upper-bound sieve of dimension at most two with one or two distinct forbidden residues. The usual dimension condition follows from Mertens (at 3 the local density is at most 2/3). For instance use level `T^.2`; the error from counting the forbidden classes modulo squarefree d is at most `2^ω(d)` per d, negligible after summing through the level with bounded sieve weights. The product is `≪1/(log T log K)` by Mertens and `h/φ(h)≤C₀`; omitting primes of h changes it by a bounded factor since `1/(1−2/l) ≤ (1−1/l)^(−2)(1+O(1/l²))` at odd primes. This proves (6). Since the sum of `1/r` over the indicated primes is `log((.5+η)/(.5−η))+o(1)`, the total deletion here costs `O((η+o(1))T/log K)`.

Choosing η sufficiently small preserves (5). This completes the weighted sieve.

## 4. Local events including the sign of the lift

At each q use the h's in (4), with II for σ positive and I for σ negative. For each h let `p₀` be its specified nonzero class modulo q from §1, and write `ε=+1` for II, `−1` for I. These are distinct `p₀` as h varies at the same q. By (3), `p₀` and `1+p₀` are nonsquares. At any p in this class the tie walk has

    i=(q−1)/2 ≡1 (4),        A_i ≡0 (q),     −p S_i² ≡1 (q).

Indeed over `𝔽_{q²}` both square roots in z change sign under Frobenius, so `z^(2i)=−1` and `C_i=0`. Also `S_i mod q` is determined by `p₀` alone (expand in powers of `p,P`). Whenever m is a multiple of i with `m≡1 (4)`, `m/i≡1 (4)` and hence `z^m=z^i` in this field: the same zero and the **same sign** of S work.

For the norm walk consider all ordinary integer pairs `(u,v)` and put `p*=2u²−v²`, without imposing primality in the count. At q require `p*≡p₀` and

    v+u√2 ∈ (ε/S_i) · ⟨λ⁴⟩    in 𝔽_{q²}.                            (7)

The norm of the right side is `−p₀`, so (7) alone includes the first requirement. For **every** pair of this norm, full order of λ gives a unique j modulo `q+1` sending `v+u√2` to `ε/S_i`, for either specified ε. Event (7) imposes just `j≡0 (4)`: it selects `(q+1)/4` out of the `q+1` residue pairs of that norm, conditional probability exactly `1/4` in the uniform local model given `p*≡p₀`. For a successful pair `u_j≡0, v_j≡ε/S_i (q)`. Thus given a family of successes with the odd parts `(q+1)/4` pairwise coprime, take a **single j** by CRT and a **single m** multiple of all i with `m≡1 (4)`. Both indices can be chosen positive at most `4∏(q+1)`. For actual prime p represented by the pair, (1) now holds with the desired sign even modulo `q²`, and the cross tests pay. This use of the order test concerns the norm unit, not the order of the tie unit.

For each q the union of (7) over h is one event, of exact density

    ρ_q = #{h at q} · (q+1)/(4q²).

Different q are independent in uniform residue pairs by CRT. By (5) each sign list has total density `≫ L/log K`. Thin each list, if needed, to have total density in `[M,2M]` for `M=κ L/log L` with sufficiently small fixed `κ>0` (`ρ_q≤1`). We need only existence of the thinned lists, fixed before examining any pair.

## 5. Selecting both types at once

Join two distinct q's by a conflict if their odd parts `(q+1)/4` have a common prime. Each list has negligible density in the neighborhood of **any** `≤2M` selected primes, even if they are selected after seeing the pair. To verify this, a single odd divisor prime r from a selected `q′+1` is `>K`. For `r≤Y^.1`, ignoring primality of q, the number of pairs in one dyadic interval with `r|q+1` is at most

    ∑_{h≤T^.002, (h,r)=1} (2T/(hr)+1) ≪ T log T/r + T^.002.

Here the dyadic interval is for q; h ranges as in (4). Thus the density lost over all T is `O(L²/K + Y^(−.9))`. For `r>Y^.1` there are `O(T/r+1)` q in a block and each has `≤T^o(1)` h's, giving total `O(Y^(−.09))`. There are `O(ML)` possible r's from the selected primes, so the claimed lost mass is `o(1)` since `K=L^8`. The selected vertices themselves also cost `o(1)` by `ρ_q≤q^(−1+o(1))`.

Take `J=⌊.01M⌋`. Greedily choose successes from each list until J of each have been selected, never using a vertex conflicting with an earlier one. If this fails, some set B of at most `2J` successes leaves **no** success in one list after deleting B and its neighbors. The undeleted part of that list has density sum at least `.9M` and at most `2M`. In the independent model the cost of this event at fixed B and specified list is at most

    e^(−.9M) ∏_{q∈B} ρ_q.

The union bound over B loses at most `∑_{k≤2J} (4M)^k/k! ≤ exp(.2M)` for all sufficiently large M, by the factorial bound. This accounts for the dependence of the choice of B on the observed successes.

**Transfer to integer inputs.** Every prime in the theorem has at least one normalized pair `(u,v)` in a fixed box `|u|,|v|≤C√X` by §1. For products of events on a set of primes of product D, the box count divided by the number of integer points in the box is

    (1+O(D/√X))∏ρ_q          for D≤X^(1/4),

by counting each coordinate in each residue class. To bound the event at fixed B, multiply the indicator of success on B by the upper Bonferroni truncation of avoidance through the first even integer `≥30M` for the undeleted list. Under independence the truncation adds at most `(2M)^k/k! ≤ exp(−10M)` times `∏_{q∈B}ρ_q` with k the next integer. Each product used has `D≤(Y²)^(32M)≤X^(1/4)` for all large X by choosing b sufficiently small (`L M=κ L²/log L ≍ κ b² log X`). The total absolute error in box probability at fixed B is therefore `≪ X^(−1/4) exp(2M)∏_{q∈B}ρ_q`. Summing as above leaves `O(exp(−c₁M))` probability of failure. Normalization of the norm representation need not preserve uniform residue distributions: we counted **all** pairs in the box, and different primes cannot use the same pair.

This proves the theorem since `M≍R`, and the CRT bound of §4 with `2J` primes gives the asserted index bound. The selected primes are all below p. The claim is about the number of q's actually paying; no counting of giant walk terms as distinct solutions is involved. ∎

## 6. The same h on both sides when the old ray is impossible

There is another regime in which the switch is more constrained. Let `𝒫(X)` consist of the primes `X<p≤2X`, `p≡1 mod 840`, for which **every prime factor of `3p+2` is `1 mod 4`**. Thus even a composite divisor `3 mod 4` of that integer is unavailable. In particular the entire `h=3` exit of UNROLL §7.3 is impossible, not just its approximation band. We have `|𝒫(X)| ≫ X/(log X)^(3/2)` as recalled below. So already §2 applies at relative density one here.

**Same-quotient theorem (CONDITIONAL on Dedekind ERH, inputs in §0).** Put `W=log log X`. For every fixed `B≥1`, outside

    O_B(X / ((log X)^(3/2) W^B))

members of `𝒫(X)`, there is **one** choice of j,m as in §2 (now `≤X^o(1)`) such that for **every**

    11 ≤ h ≤ H=c_B W/(log W)²,     h≡3 mod 8,      h−2 nonsquare,         (8)

the two actual coordinates pass **both** cross tests, one on each sign, with distinct q throughout. Here `c_B>0` is sufficiently small. The first admissible h is 19: 11 and 27 are both excluded because `h−2` is square. The q's are in `[exp((log X)^(.25)), exp((log X)^(.5))]`. This is a different scale and pair than in §2. The h-range is not a truncation in a pointwise proof.

**Size of the reference set.** We give the adaptation of [WILD §7(a)](../z126/WILD.md) to avoid any conjectural input on the simultaneous factorization of linear forms. Sieve `n=3p+2` for the forbidden primes `l≡3 mod 4` up to `z₀=X^(.5−δ)` at level `X^(.5−δ/2)` for small fixed `0<δ<.01`. Neither 3 nor 7 divides n here. The other forbidden primes have density `1/(l−1)` in the sieve, with the dimension 1/2 product condition by Mertens in fixed progressions. The lower semilinear sieve gives `≫√δ X/(log X)^(3/2)` with the constant independent of small δ: the lower coefficient at `s=(.5−δ/2)/(.5−δ)` is `≫√(s−1)` as in WILD, and each squarefree sieve divisor prescribes one reduced class modulo 840 times the divisor, so Bombieri–Vinogradov suffices. The onset may depend on δ.

Since `n≡1 mod 4`, any surviving forbidden factors occur exactly twice with multiplicity counted (three exceed n). Write `n=d r t`, with r,t the two primes above `z₀` and `d≤8 X^(2δ)` supported on primes `1 mod 4`. The case `r=t` costs `O(∑_{r>z₀} X/r²)=O(X/z₀)` by counting d. For distinct r,t and fixed d,r sieve t and `drt−2` outside the primes of `6dr` through `X^.01`. Since t and `(drt−2)/3` are prime and large, the upper sieve as in (6) costs

    ≪ X/(d r log² X) ∏_{l|6dr} (1+C/l)

with absolute constants (use interval length `8X/(dr)≥z₀` when relevant). Sum r in `[z₀,8X/z₀]` with reciprocal cost `O(δ)` by Mertens. Sum d with the weights by the split-prime Euler product up to `8X^(2δ)` at cost `O(√(δ log X))`. This tail is smaller than the lower bound for sufficiently small δ, proving the assertion.

**Individual list sizes.** Use alternating dyadic intervals as in §3 inside the stated q-range. Take `K=W^(B+10)` and use **each** h in (8) instead of the h-range in (4). For every such h and either sign there are

    ≫ T/(φ(h) log T log K)                                             (9)

primes per assigned block. To check uniformity in this variant, the pre-order count in §3 actually includes the factor

    U_h = ∏_{l|h, l≤K, l odd} (1−1/(l−1))^(−1) ≥ 1

on the right of (9), because those exclusions are automatic. Here `h<K`. In (6) the cost of omitting all primes of h in the product is exactly `(h/φ(h)) U_h` since `1−2/l=(1−1/l)(1−1/(l−1))`. Thus the middle-range error **at fixed h** is `O((η+o(1))U_h T/(φ(h) log T log K))`. The first Chebotarev range costs `O(T/(K φ(h) log T)+T^.56)`; both global power savings absorb the subpower h. The small-prime Bonferroni proof still applies since `log K=O_B(log W)` and `log log T ≍ W`. This proves (9) with no bound on `h/φ(h)`.

Use a separate list for each `(h,sign)`. By (7), (9) and `∑_T 1/log T ≫ W` on each parity of blocks, each has mass `≫ W/(φ(h) log K)`. Choose `c_B` small and thin each to mass between `(B+10)log W` and twice that. In any one list each event has weight `(q+1)/(4q²)`. Events at the **same q** in different lists are disjoint: the type is fixed by the block and h is recoverable from the p-class. Let `w_q` be their summed weight.

**Sieving prime inputs and the old obstruction.** Work in the same box of norm coordinates as §5. It is necessary for membership in `𝒫(X)` that for every prime `5≤l≤z=X^(1/(1000W))`,

    p*=2u²−v² ≠ 0 mod l,     and if l≡3 (4) also  3p*+2 ≠ 0 mod l.

The local excluded density is

    δ_l = [1+(l−1)(1+(2/l)) + 1_{l≡3 (4)}(l−(2/l))] / l².

Indeed the split norm is a product and the nonsplit norm has kernel size `l+1` on units. By Mertens in fixed progressions `∑δ_l=(3/2)log log z+O(1)` and `∏(1−δ_l)≪(W/log X)^(3/2)`. Every q is below z for large X. Its local successes are disjoint from these exclusions by §1 (`3h−4,h−3` are nonzero and below q).

Hence in the box, with the necessary conditions imposed, the fraction missing one specified list is at most

    O_B((W/log X)^(3/2) W^(−B−10)),

and the fraction with specified successes at two distinct q's is at most `O((W/log X)^(3/2))` times the product of their local weights. Here fractions have the **whole box** as denominator. For the first bound combine the list events with the exclusions at each prime, for the second apply the exclusions off the two specified primes. In both, use upper Bonferroni through the first even integer `≥100W`, as in §5. The summed local densities are `≤3W` for large X. Thus under independence the tail is `≤exp(−100W)` by the factorial bound, and for the box transfer each product modulus is `≤z^(102W)≤X^(1/4)`, giving total error `O(X^(−1/4) exp(3W))`. Both errors carry the two specified weights in the second application. The claimed bounds follow.

**Compatibility.** This time we can discard even a single conflict among successful vertices. For odd primes r put `m_r=∑_{r|q+1} w_q`. For `K<r≤T₀^.1`, `T₀=exp((log X)^(.25))`, Brun–Titchmarsh at `−1 mod r` and `w_q≪ H/q` give `m_r≪HW/r` by summing blocks. For larger r trivial progression counting gives `m_r≪ H(√(log X)/r+1/T₀)`. Also `∑_r m_r≪√(log X)∑_q w_q` by the size of `q+1`. Consequently `∑_{r>K} m_r²≪ H²W²/K+o(W^(−B−10))`. The preceding two-success bound and a union bound for missing lists show that the total fraction lost is `O_B((log X)^(−3/2) W^(−B))`. Indeed there are `≤2H` lists, and the sum of products of weights over conflicting distinct vertices is bounded by the displayed sum of squares. A surviving prime thus has one compatible success on every list. The CRT of §4 needs indices at most `4(2 exp(√(log X)))^(2H)=X^o(1)`. This proves the theorem. ∎

## 7. Pointwise gap

The estimates give actual simultaneous hits, not just partial classes, but they discard entire inputs. The lattice average cannot be rerun at a prescribed p by taking longer unit orbits: at a fixed q the norm `2u_j²−v_j²` never changes. In particular varying j cannot move a missed p-class into an event (7). The sign test (T) still needs a divisor of W in one of two moving classes. I do not have a contradiction from their simultaneous absence.

**Next test.** At a given hard prime use all prime `q≡3 (4)` below p with `(p/q)=(P/q)=−1`. Require the actual norm orbit to hit `u_j=0 mod q` (enumerate one period of length dividing `q−(2/q)`, not just the full-order primes); the tie hit at `m=(q−1)/2` is automatic by §4's Frobenius calculation. Orient to +. For every `1≤h<p` use all positive a in the class (T) with `a≤p(h+q)/(4qh−1)`, and **all** divisions of W on both sides. The cutoff loses nothing at that h: even the smaller lower bound `f≥4ah−p` and `f≤W` give it. In particular allow the genuine lifts `h↦h+tq`, `W↦W+tp` at fixed a. A useful falsifier would be a hard prime where no such q occurs even as a factor of *any* solution denominator; a sharper one is where some do occur but no division above pays. This is a finite test of how much support the transfer loses, not a conjecture that one common prime suffices.
