# FILL — how many different triples realize the least popular local request?

## §0

Result: For almost all primes on dyads, the residue and valuation supplies in [RELAY](RELAY.md) §§4,5,7, with the exception rates below, can be taken from **one family of mutually denominator-disjoint Type II solutions**. The first possible miss is beyond `log^{3/2}p/(log₂p)^{2+ε}` for locally liftable residues, and beyond `log³p/(log₂p)^{4+ε}` for exact valuation height. Below this, even the worst residue triple has multiplicity on the scale `log³p/M²` up to iterated log factors, with a gain at common zeros. Here `log₂` denotes the iterated log.

Label: PROVED relative to RELAY §§2–7 (integrated `611d23906` after Opus A–K, especially (5), (8)–(12), including maximal-endpoint Bombieri–Vinogradov, Brun–Titchmarsh, Mertens, divisor bound, Bernstein's inequality and elementary CRT counting), Hensel lifting, Markov, PNT and for sharpness Elsholtz–Tao Thm 1.1 and [SCARCITY](../z128/SCARCITY.md) §§1–2 with the z80 EXTREME moment. No GRH; ineffective. No external priority claim.

Scope: Almost all only. The disjoint families in both ranges have `O(H/(log H)^{A₀})` exceptions for any fixed `A₀>0`, not the rate of RELAY's stretched-exponential assertion at a fixed smaller log exponent. A *single* triple is not required to realize incompatible requests. No fixed-p approximation or ES proof.

Review: Cross-lab Opus at `6086cd697`, all ACCEPT-WITH-FIXES. [A](../../data/z129/xreview/REVIEW_FILL_OPUS.md) `c4019f9a2`, [B](../../data/z129/xreview/REVIEW_FILL_OPUSB.md) `d3952c974`, [C](../../data/z129/xreview/REVIEW_FILL_OPUSC.md) `eed2877f6`, [D](../../data/z129/xreview/REVIEW_FILL_OPUSD.md) `31223f200`. Hand checks of §2's W losses and progression estimates, §3's exponents, disjointness and §4's local count; C focused on the last two. Earlier BV and transfer arguments taken from RELAY. Small arithmetic replays only: B matched nine modulus counts, D's truncated lifting search reached 808 of 810 mod 27. A separate director check via the normalized unit equation at full common precision gave 810 there for each of p=13,17,23. No numerical certification of the asymptotics. The revised RELAY text, `d08f9eaf3`, clarifies the index list used below; A and D compared the versions. Exposition fixes not separately re-audited.

Triage: RECORD (repository comparison, merge with RELAY).

STATUS delta: Merge into §1D local data (`notes/z129/FILL.md` §§1–4, PROVED rel. §0 incl. RELAY). With `U=log H, V=log U`, least missed modulus between `U^{3/2}/V^{2+ε}` and `O(U^{3/2}V)`, least missed exact valuation height between `U³/V^{4+ε}` and `O(U³V⁵)` in prime probability on dyads. Lower sides with `O_{A₀,ε}(H/U^{A₀})` exceptions per H consecutive integers (weaker rate than RELAY); Type II witnesses from a common family sharing no denominators. See §1 for multiplicities.

|Screen|Where|
|---|---|
|F1 odd squares|At a hit `m=4Gdj−1`, `(−p/m)=1` by `m|p+4Gd²` and reciprocity. Impossible at a unit square.|
|F2 numerator eight|The numerator 4 is used in this square test and the sorted-slot identity; no even multiplier.|
|F3 composite|The transfer counts over integers, but uses the small unit digits of primes for the lower bound. No claim at 4545.|
|F4 restricted|A growing Type II table, no implication for ★ or II₁ and no individual prime prediction.|

## 1. Two simultaneous ranges

Logarithms are natural and subscripts mean iteration. V,W below override RELAY's dyadic and radical notation, b in §3 is a mean bound, not a local exponent. C is an absolute log-loss exponent except in the displayed ES identities, where C is the cofactor `x/(Gd)`. Section 4 resets U,V on a dyad. Write `U=log H, V=log U, W=log V`. Let H consecutive positive integers be given, `H` sufficiently large. Fix any `A₀>0` and `0<ε<1`. Outside `O_{ε,A₀}(H/U^{A₀})` odd prime inputs p, the following holds simultaneously. As in RELAY the count is absolute, not scaled to the number of primes in the interval.

There is a family of strictly sorted Type II solutions `(x,y,z)` at p, with **no shared denominator between distinct triples**, satisfying both lower bounds below for an absolute constant C:

* For every `M≤U^{3/2}/V^{2+ε}`, `(M,p)=1`, every locally liftable triple `a=(a₁,a₂,a₃)` modulo M occurs at least

      ≫_{ε,A₀} U³ gcd(a₁,a₂,a₃,M)/(M² V³ W^C)                         (1)

  times. Locally liftable means that at each `l^u∥M` the three named residues can be lifted to nonzero l-adic integers satisfying the reciprocal equation. In particular zero **residues** are allowed. Fewer than `c_{ε,A₀} U³ gcd(a₁,a₂,a₃,M)/(M² V³ W^C)` forbidden denominators cannot block this request even when selected after seeing p and the solutions, with `c_{ε,A₀}>0` the lower-bound constant.
* Every finite specification of exact valuation columns at primes other than p with height `D_*≤U³/V^{4+ε}` occurs at least `≫_{ε,A₀} U³/(D_* V³ W^C)` times. Here the maximum e per column occurs at least twice, exactly twice at 2; the height is `D_*=∏_{l∈S}l^{max(1,e_l)}` on the set S of marked primes, as in RELAY §4.

In addition, separately with a possibly different disjoint family, for **fixed** `0<δ<1` one can remove `V³` from the multiplicity denominators in the ranges `M²≤U^{3−δ}`, `D_*≤U^{3−δ}` (constants also depend on δ). This refines multiplicity with `O_{δ,A₀}(H/U^{A₀})` exceptions, a weaker rate than RELAY's stretched-exponential one at the same range.

## 2. A more uniform mean

We keep the RELAY proof, changing scale and recording losses. Its `L=log Z` will satisfy `U/V²≤L≤U` and its data `A,D,B,J,T,P` are each bounded by `U^{10}` in our applications. Here J denotes the arithmetic ownership factor. Use the same terminal indices as RELAY §6, including §4 at depth zero (in this note the small split is `s=n s₀`). Indeed for residues `ADBJ≤2M²`, `T,P≤M`; for valuations `P≤ADBJ·P≤D_*²`, `ADBJ≤D_*` and `T=1`. Use RELAY §6.1's p-independent index list `(κ,(i_l),(w_l),a,g,s₀,r)` with the activity and κ-alternative read from the small digits. Impose `a/φ(a)≤W³` on the entire list before sampling, in both bounds and the moment. Narrow the ranges by taking

    Z^.01≤a≤Z^.019,     Z^.011≤g≤Z^.02,     Z^.001≤s₀≤Z^.002.

Recall `G=A g`, `d=D a`, `m=s r=4Gd j−1`, `Z<r≤Z²` prime, `p≡−4Gd² mod m`. For the K allowed extensions of one request let `R=A D B J T²/K`. We use K=1 for exact valuation data and the CRT product of extension counts in RELAY §7 for residues. Off inactive digits the conditional mean of hits has bounds

    L³/(R W^C) ≪ Λ ≪ L³ W^C/R.                                      (2)

Only the upper bound is needed away from unit small digits. The improvement over using the stated log losses in RELAY (12) is replacing powers of `log L` by powers of W. Here are details so no uniformity at a varying α is presumed.

The local bookkeeping is unchanged. For one extension, the marked-prime restriction on g leaves density between `1/(T W^{O(1)})` and `W^{O(1)}/T` among integers (counting allowed w tuples with the indicated multiplicities in RELAY §6.2), before the separate `s₀` class. At depth zero this includes the 3-test and exclusion of one unit class at certain odd primes. For each such choice the r weight after replacing reciprocal progression counts by `log 2/φ(q)` per class lies between

    1/(φ(4Gd) T B J W^{O(1)})   and   W^{O(1)}/(φ(4Gd) T B J).

Indeed the relevant products of reciprocal local factors `1+O(1/l)` are at most `W^{O(1)}` by Mertens: their primes divide an integer ≤`U^{O(1)}`; split at `log U` and use the number of factors above that threshold. The progression modulus q is the one in RELAY §6.2. The small-prime factors 2 and 3 use the explicit positive local cases there. Each other marked-prime density correction is `1+O(1/l)`, not a fixed loss per prime. The lower bound presupposes admissibility and unit digits. The class for g modulo `s₀` is always unique on unit digits, at most one otherwise, because `(s₀,2Ad)=1`. If a prime of `s₀` divides the sampled input, the test would contradict `(g,s₀)=1`. Nonunit digits at P likewise void the index; other nonunit digits do not change this upper estimate.

**Free factors, lower bound.** For a retain only integers coprime to `6P` with `a/φ(a)≤W³`. This has harmonic mass `≫L/W`: inclusion–exclusion gives `≫L/W` before the ratio bound and `Σ_{a≤Z} 1/φ(a)≪L` removes `O(L/W³)`. The latter estimate follows by writing `n/φ(n)=Σ_{v|n} μ²(v)/φ(v)`. For each such a retain `s₀` coprime to `6Pa` at harmonic cost bounded by a power of W by the same inclusion–exclusion: the dyads are at least `Z^.001` against rounding `τ(6Pa)=Z^{o(1)}`. For the g progression sieve out common factors with a and impose squarefreeness, exactly as in RELAY §2. Use reduced classes at all marked primes and 2,3 (including the condition of being a unit even when no depth is requested). The extra coprimality density `φ(a)/a` costs at most `W³`. Primes of `s₀` already have unit digits. For each progression the elementary squarefree main term therefore costs at most powers of W beyond the reciprocal progression modulus; the error per dyad of size Y is `O(√Y τ(a))`, negligible since the modulus is `≤s₀ U^{O(1)}`. Finally `1/φ(4Gd)≥1/(4Gd)`. This proves the asserted lower scale.

**Free factors, upper bound.** Use `1/φ(4Gd)≪W^{O(1)}/(AD φ(a)φ(g))`. At every eligible index g is a unit modulo the progression modulus Q, even for the upper estimate on nonunit small digits: g is prime to `6P s₀`, and the added classes are unit classes there. On a g dyad of size Y in one such class modulo `Q≤s₀ U^{O(1)}`, the mean of `g/φ(g)` is bounded absolutely. For the terms `v|g` with `v≤Z^.002` in the identity above, `(v,Q)=1`, so each such event costs `O(1/v)` of the class. Sum `1/(vφ(v))`. Larger terms cost `Z^{−.002+o(1)}` pointwise by the divisor bound. For a use the preceding unrestricted `Σ 1/φ(a)` estimate. Thus we lose no power of V in this step either.

**Errors.** The BV error is `O_N(L^{−N})` for every fixed N as in RELAY §2 and §6.2. Indeed the additional multiplicities are polynomial in U, hence polynomial in L, `q≤Z^.11`, and the four-s moment needs only `s₀^4≤Z^.008` against `g≥Z^.011`. Fewer dyads do not affect the mean estimates: each free interval still has logarithmic width comparable to L. The argument for the small-digit information, the at-most-one successful index per private r including the K alternatives, and the periods of the centered factors in RELAY §6.2 requires only `U^{O(1)}=Z^{o(1)}` and the unchanged order inequalities. In particular there are `Z^{O(1)}` summands with periods `Z^{O(1)}` per request. This proves (2) with the same Bernoulli and interval-transfer conclusions.

## 3. Multiplicity and disjointness

For valuations `R≤D_*`. For residues RELAY §7 actually gives, with `d₀=gcd(a₁,a₂,a₃,M)`,

    R ≤ 2 M²/d₀ · M/φ(M) ≪ M² W/d₀.

Indeed at a non-all-zero column `l^u∥M` of minimum valuation γ, the cost is at most `l^{2u−γ}/(1−1/l)`. At all zeros use valuation u everywhere for odd l, and `u+1,u+1,u` at 2. Hence the extra factor 2. The displayed upper estimates hold for every active choice, and all data and the number of requests over all M and heights are polynomial in U.

For the first ranges take moment order `2I` with `I=⌈V⌉` and `L=c U/I`, with c a sufficiently small fixed positive constant. Use the lower and upper estimates b and B′ in (2), respectively. Conditional on the small digits, the centered `2I` moment is at most `[C₁(I B′+I²)]^I` as in RELAY §3. Transfer over H with error `Z^{O(I)}/H≤H^{−.8}` before division by `(b/2)^{2I}`. At prime inputs `p>Z^{100}` all small digits in use are units; discard primes `p≤Z^{100}` at cost `≤H^{.1}` by the choice of c. On active requests a hit count below `b/2` gives a centered deviation `≥b/2`, with

    (I B′+I²)/b² ≪ V^{−ε} W^{O(1)}.

In applying this formula the cost R is fixed for the request, independent of the small digits on which it is active, as in RELAY §7. On inactive digits take zero summands. Markov therefore gives `≤exp(−(ε−o(1)) V W)` per request after transfer, enough for the polynomial union and hence `O_N(U^{−N})` for every fixed N. For the second ranges choose I sufficiently large **fixed** in terms of δ, the polynomial union cost and A₀, and again `L=c U/I`. The ratio is now `≪U^{−δ}W^{O(1)}`, sufficient. This proves the counts of hits in §1.

Take the union of the successful sorted triples over all requests at this one scale, removing duplicates. For any one request distinct hits have distinct r, hence distinct `m=4y/p−1` (as `s<Z<r`). In the entire union not even a single denominator is shared between distinct triples:

    k=(p+4Gd²)/m,    x=(p+k)/4=Gd C,    y=pGd j,    z=pG C j.

Here x is below p, y is between p and `p Z³`, z exceeds `p Z³` since `p>Z^{100}` and `C=x/(Gd)`. The same x implies the same k, hence the same m by `0<4Gd²<k`; the same y implies the same m, hence the same k by `4Gd²<m`. Two fixed slots fix the third. For z use

    4z/p² = (j/d)(1+k/p),     0 < (j/d)(k/p) ≤ 1/(Gd²).

The last inequality follows from `m=4Gdj−1` and `4Gd²=o(p)`. For either triple the error times `d₁d₂` is `≤max(d₁,d₂)/(min(d₁,d₂) min(G₁,G₂))≤Z^{−.002+o(1)}` by our narrowing. Thus equal z forces equal rational `j/d` by spacing, hence equal k. The ranges `x<p≤y<p Z³<z` exclude cross-slot equality as well: any integer occurs in at most one family triple. ∎

## 4. Upper comparisons

For `(M,p)=1` the number of locally liftable residue triples is **exactly**

    M² ∏_{l|M, l odd prime}(1+1/l²).

Indeed for `l^u∥M` count the solutions of `wxyz=xy+xz+yz` with coefficient `w=4/p` over the l-adics. Mod l the nonzero triples (excluding only the origin) are smooth: with one unit coordinate only, a derivative in either of the other directions is nonzero; with all units, use inverse coordinates. Two units alone are impossible. There are `3(l−1)` with one unit and `(l−1)²−(l−2)` all-unit solutions when w is a unit, `(l−1)²−(l−1)` when not. Each nonsingular triple gives `l^{2(u−1)}` lifts modulo `l^u` and each lifts further. At one unit one can take a free second coordinate nonzero and then solve for the third, also nonzero. At the origin divide all slots by l, changing w to `l w` and reducing depth by one. With nonunit coefficient this recurrence gives exactly `l^{2u}` by induction (at depth zero at least one triple lifts, e.g. two equal sufficiently small nonzero slots and solve for the last, taking their valuation ≥2). With unit coefficient the count is `l^{2u}+l^{2u−2}`. Multiply by CRT. This also explains why using only solutions of the cleared congruence without liftability would miscount.

For primes in `(X,2X]` take `U=log X,V=log U`. Outside `o(π(X))` exceptions Elsholtz–Tao Thm 1.1 and Markov bound the total number of solutions by `U³ V²` (their prime sum upper bound is `≪X U² V`). Thus for **every** M prime to p, the least multiplicity over liftable triples is at most `U³ V²/M²` even using **all** solutions. In particular the least missed modulus is `≪U^{3/2} V` in prime probability in this sense. For valuations, outside an additional `o(π(X))` primes each solution's least denominator has `O(V)` distinct prime factors by SCARCITY §2. Hence marking a single prime in `(U³ V⁵,2U³ V⁵]` with column `(1,1,0)` gives some miss, since there are `≫U³ V⁴` candidate primes and only `O(U³ V³)` incidences. Thus the least missed valuation height is `≤2U³ V⁵`. Compared with §1 the multiplicative gaps are `O(V^{3+ε})` for residues and `O(V^{9+ε})` for valuations. These upper sides have only density-one scope. No pointwise exit follows.