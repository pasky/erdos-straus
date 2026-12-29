# BRIDGE — can a whole local cylinder transfer?

## §0

Result: Fix `2≤p≤H^b` and H consecutive integers in `[1,H^b]`. With `U=log H, Z=exp(U^β)`, each bounded-degree polynomial-root reading of `(G,d,j,k)` on RELAY terminal tables succeeds at p on only `O(H Z^{−c})` donors q, even choosing the best answer, except for triples of **old** roots (identically constant before specialization; §§1–3).

Result: For a shared menu of `≤Z^ε` readings (ε sufficiently small in terms of b, degree D and β), deleting all non-old successes still leaves supply for every active local request (§4). Exceptions depend on p and the menu: RELAY's count plus `O(H^{1−c₂})`, absorbed even for α<1. In a class modulo `M≤Z^C`, §5 bounds non-old successes over **integers**, per reading, except for an explicit resonance list.

Result (§6): The common-divisor transfer works iff k has a divisor in `Lev_p(G,d)`, a level of p's own family (1) with the same G,d. For `0<α<1−2η` the tables can be pruned, keeping supply off RELAY-size exceptions depending also on the fixed M, so every such divisor on retained answers satisfies (4).

Label: §§1–3 PROVED (elementary, Chebyshev for auxiliary primes); §5 PROVED from the elementary deletion estimates and RELAY's table shape `m=sr` with r prime. §§4,6 supply PROVED rel. [RELAY](RELAY.md) §§2–7 at `397dfcfb6` (machinery unchanged at `d08f9eaf3`, reviews incl. I/J there): maximal-endpoint BV, BT, Mertens, divisor bound, conditional moments and interval transfer. Ineffective; no priority claim.

Scope: The menu may depend on p but cannot see extra donor data such as the private factorization `m=sr` except via its bounded list. §4 concerns what RELAY's guarantee alone can supply, not all answers at any given q. No exclusion of one specially chosen q, other witnesses or general donor arithmetic. ES remains open.

Review: Cross-lab Opus, all ACCEPT-WITH-FIXES. At `d4b891c39`, [A](../../data/z129/xreview/REVIEW_BRIDGE_OPUS.md) `284771b08` and [B](../../data/z129/xreview/REVIEW_BRIDGE_OPUSB.md) `f37c704fd` checked §§0–3 and RELAY ranges. At `f14f0984b`, [C](../../data/z129/xreview/REVIEW_BRIDGE_OPUSC.md) `24b852b09` checked §§4–5 including the RELAY interface and supporting steps of §§1–3; [D](../../data/z129/xreview/REVIEW_BRIDGE_OPUSD.md) `6cce09b53` checked §§1–5. At `197668234`, [E](../../data/z129/xreview/REVIEW_BRIDGE_OPUSE.md) `55fbd3045` checked §6, (1) and §4's deletion-1 path, not deletion 2 or §5. Hand proofs and toy replays (E: 20,001 prime pairs); no full re-audit of RELAY's analytic inputs, priority, onset or subsequent edits.

Triage: BARRIER-SCOPED (§6 METHOD-CX)

STATUS delta: none

|Screen|Disposition|
|---|---|
|F1 odd squares|Upper bound only; positivity in the reciprocal identity, not a local-to-global inference. Even a soluble square would not give the needed transfer.|
|F2 numerator eight|No assertion of positivity at 131 or 241; the scarcity argument itself would work for 8.|
|F3 composite|The target p can be composite in §§1–5. No strict-type solution asserted at 4545.|
|F4 restricted|All target triples allowed; no assertion on ★ at 409, López at 2521 or a split family at 3361.|

**Screen.** This is not a fixed-tree induction with adversarial witnesses as in [z126 WILD3](../z126/WILD3.md) §5: all table answers and an interval's worth of inputs are available simultaneously. Nor is it the counting loss of [z91 AMPLIFY](../z91/AMPLIFY.md) §8 for two specified shared slots. Here fibres may be large, the map may change all slots, and we need **no upper bound on the number of ES solutions** as a function of p. B2 remains at p in the donor-independent candidates or in finding a rare favourable donor; no average over p, near-square assumption, signed transport, lifting of an inactive local request or inference of a prescribed divisor from solvability.

## 1. Inputs and statement

Set `U=log H`, `Z=exp(U^β)` for fixed `0<β<1`, and allow `2≤p≤H^b`, `1≤q≤H^b` for fixed b. The donor q lies in a fixed interval of H integers. Use positive integers `G,d,j,k` with

    Z^.009 ≤ G,d,j ≤ Z³,    m=4Gd j−1,     q=m k−4Gd²,
    C=j k−d>0,               (x_q,y_q,z_q)=(Gd C, q Gd j, q G C j).          (1)

These give `4/q=1/x_q+1/y_q+1/z_q`. At RELAY's terminal `h=1`, `k=(q+4Gd²)/m` and `C=(q j+d)/m=j k−d`; the bounds on `G,d,j` hold for all the tables in §§4–7 at their `β=(1+α)/4` (using §7's enlarged α′ there), including all polynomial-in-U marked factors, by `m=s r`, `Z<r≤Z²`, `s≤Z^{.002+o(1)}`. We drop **every** extra condition, even primality. Thus no simultaneous summation cost for different local requests is needed. The variables are now genuinely free, including k; q is an output.

A reading specifies per slot a polynomial `F(G,d,j,k,Y)` over ℚ of total degree ≤D and integer coefficients bounded by `H^b` after clearing denominators and substitution. At **each** tuple require each specialized polynomial nonzero in Y, else no success. Choose any integer root per slot. This includes rational readings and readings of q and its slots by (1) (degree at most eight times the original; enlarge D,b accordingly). No independent `s,r,a,g,A,D₀` or ownership data are inputs: polynomial-in-U normalizations fit the menu, but enumerating all `s≤Z^.002` is not covered in general. Coefficients may depend arbitrarily on p and the interval. Any branching or search selecting answers is allowed. Call a root **old** if `F(G,d,j,k,Y)` already has that constant integer root as an identity before specialization. Each reading offers at most `D³` all-old triples, testable without knowing a donor.

**Theorem.** For one reading, at most `O_{b,D,β}(H Z^{−c})` distinct q admit **any** tuple (1) on which the reading gives a positive integral ES triple at p with at least one root not old. Here `c=c(b,D,β)>0`. Multiply by menu size: e.g. `≤Z^{c/2}` still saves a power, `≥Z^c` gives a vacuous bound. Unrestricted readings chosen per q are excluded: adding `k−k_q` to a known constant slot equation makes its root non-old but unchanged at the chosen tuple.

Partition `G,d,j` into dyadic intervals with lower endpoints `W₁,W₂,W₃`, enlarging end pieces to full dyads of length `≥Z^.009/2`. The k interval may move with the triple; its length is `≍H/(W₁W₂W₃)` before positivity restrictions.

## 2. A line test

Let x vary over an arbitrary interval of N consecutive integers, `Z^.008≤N≤H^{O_b(1)}`, `|x|≤H^{O_b(1)}`. The three polynomials `F_i(x,Y)` have bounded degrees and heights `≤H^{O_{b,D}(1)}`. Factor each over ℚ. All factors have the same kind of height bound: substitute distinct powers of one variable by Kronecker substitution with radix larger than the total degree, use Gauss' lemma, and bound coefficients of the resulting univariate factors by the elementary root bound and symmetric functions. Ignore factors independent of Y (they cannot vanish at valid specializations). For a fixed choice of one irreducible factor per slot the following alternatives hold.

* **Y-degree `e≥2`.** For one such factor F there are `O(√N log²H)` possible x with an integral root `|Y|≤H^a` for fixed a. Use the determinant method (Bombieri–Pila 1989; ℓ-adic version Heath-Brown, *Ann. of Math.* 155, 2002). Ignore `F_Y=0` at points on the curve, costing `O_D(1)` x by the nonzero resultant. Put `n=e t`, `t=⌈K log H⌉` for a sufficiently large constant K. Use primes `ℓ∈[4√N,8√N]`; a list of `O(log H)` distinct primes there suffices so that at every remaining point one of them does not divide `F_Y`, by its height bound and Chebyshev. For each such prime at most `eℓ` classes `(x,Y)` mod ℓ are possible with nonzero derivative. In any one class the determinant on n points of the monomials `(x−x₀)^i Y^h`, `0≤i<t,0≤h<e`, is divisible by `ℓ^{n(n−1)/2}`, with `x₀` the interval start. Indeed at a point of the class expand Y as an integral ℓ-adic power series in the difference of x from that point, recursively solving coefficients since the derivative is a unit. The series converges throughout the class and gives the unique lift there by the simple-root test. In the multilinear expansion columns of equal power give zero; distinct powers contribute at least the displayed valuation, also seen by truncation. Yet the absolute determinant is at most

      n! N^{n(t−1)/2} (H^a)^{n(e−1)/2} < ℓ^{n(n−1)/2},

  since `e≥2` and `4^{n(n−1)/2}` beats the height and factorial for `K>a/log 4`. Thus there is a nonzero rational polynomial in the indicated span vanishing at every point of the class (also if fewer than n). Its Y-degree is less than e, so the resultant with F in Y is nonzero and of degree `O_D(t)` in x. Summation gives the bound.
* **A nonpolynomial rational function** `A(x)/B(x)` in lowest terms, `deg B>0`. At `B(x)=0` there is no root since `A(x)≠0`. At integral values `B(x)` divides a fixed nonzero integer R of size `≤H^{O(1)}` by the polynomial Bézout identity. This alone need not save against N, which can be much smaller than the crude divisor bound. Instead set `δ=1/2` and divide out the common content of B, obtaining primitive `B₀`; then `B₀(x)|R` as well. If `|B₀(x)|>N^δ`, either it has a prime divisor of R above `N^{δ/2}`, or a divisor v of R in `[N^{δ/2},N^δ]`, by accumulating prime factors. In the former case the union costs `O_D((log H)(N^{1−δ/2}+1))` x, by primitivity. In the latter use the following estimate:

      Σ_{v|R} v^σ ρ(v)/v ≤ exp(O_{b,D,σ}(U^{Dσ} log(2U))) = N^{o(1)},       (2)

  for fixed `0<σ<β/(2D)`, where `ρ(v)` counts roots of `B₀ mod v`. Indeed `ρ(l^a)/l^a≤D l^{−⌈a/D⌉}` at any prime l: more than D root classes mod `l^{⌈a/D⌉}` would give `D+1` representatives, and interpolation at these points gives all coefficients divisible by l (each denominator loses at most `D(⌈a/D⌉−1)<a` powers). Multiply the geometric-series bounds over `l|R`; the log is `O_{D,σ}(Σ_{l|R} l^{−1+Dσ})`, bounded as displayed even using the first `O(log H)` integers. Thus the latter union costs `O(N^{1−σδ/2+o(1)})` by counting full periods. For `|B₀(x)|≤N^δ` there are only `O_D(N^δ)` x. In all, `O(N^{1−c₁})`, some fixed `c₁>0`.
* **Three polynomials** `A_i(x)` over ℚ. Except at boundedly many x the reciprocal equation requires the rational identity `Σ 1/A_i=4/p` by degree; identically zero slots cannot work. If the identity holds, let x tend to infinity. The constant slots alone must already sum reciprocally to `4/p`. Hence **no positive triple** is possible if any polynomial is nonconstant.

For ES at p all slot sizes are indeed `H^{O(1)}`: in increasing order `X₁≤3p/4`, `X₂≤2pX₁`, `X₃≤pX₁X₂` by clearing positive residuals. Consequently except at `O(N^{1−c₁})` values of the parameter every successful output is constant on the line, in the sense that all three selected integer roots annihilate their equations identically in x.

## 3. From lines to the whole table

Factor the equations over ℚ before specialization. Assign an old root u to its linear factor `Y−u` even at coincidences. Fix one selected irreducible factor per slot with at least one non-old root among the three; hence every variable-dependent selected factor carries a non-old root. If a factor depends on a variable, say x, then as a polynomial in x its coefficients in the other variables and Y have no common nonconstant factor in Y over the function field of the other variables (irreducibility). By Bézout, away from a fixed proper hypersurface in those other variables there is **no** common root after specialization. One can take a polynomial of bounded degree for the exceptional hypersurface by clearing a bounded-size linear system, or taking a resultant of two coprime linear combinations. If the irreducible factor depends on none of the variables it cannot have a non-old integer root. Apply §2 to the **selected factors** along x off this hypersurface, and the elementary polynomial zero bound on it (fraction `O_D(1/min W)` in the remaining box, by induction).

Use x=k first whenever a selected factor depends on k: its translated line has length `≍H/(W₁W₂W₃)`. Otherwise count exceptional `G,d,j` triples by the same argument along a variable on which a selected factor depends, then multiply by the uniform k bound. Sum over bounded factor choices and `O(U^{3β})` boxes of `O(H)` tuples each, reducing c to absorb logs. ∎

The small saving (we may take `c<.008c₁`) relies on all three index floors, even for k-free readings such as recomputing (1) at p with `C_p=(p j+d)/m`. Non-old does not imply useful: given a known solution `(u,v,w)` at p, take `Y−u+(G−G₀)²+(d−d₀)²+(j−j₀)², Y−v, Y−w`. Fix the three indices just above `Z^.009`. On that fibre there are `≍H/m₀≫H Z^{−.03}` distinct successes in the enlarged family (1), e.g. for `H≤q<2H`.

## 4. Prune before the donor moment

Set `0<α<3`, `0<η<(3−α)/4`, `β=(1+α)/4`, `γ=(3−α)/4−η`, `E=H exp(−U^γ)`. Then `E=o(H/Z^C)` for **every** fixed C iff `η<(1−α)/2`. Here §1 alone leaves room for rare donor families. For α≥1 its upper bound already gives `o(E)`.

**Pruning theorem.** Fix `2≤p≤H^b`, a donor interval of length H inside `[1,H^b]`, and a menu of `≤Z^ε` readings of §1, ε sufficiently small in terms of b,D,β. In RELAY §§4–7 (each separately; §7 uses its enlarged α′ and adjusted η′ preserving γ), discard **all** table answers (1) on which any reading can return a positive integral ES triple at p with a non-old slot. All indicated local supply conclusions still hold off `O(E)` exceptional donor primes, depending on p and the menu. Thus in any prime family F with `|F|/E→∞`, even selected afterwards, at almost every member each active request on the simultaneous list has an answer without non-old transfer. Other answers may transfer.

**Proof.** From §3, for each fixed selection of irreducible factors involving k, first remove from the indices the exceptional hypersurface in `G,d,j` for a k-dependent factor. Off it, a k-dependent selected factor has no k-constant root. By §2, `H^{1−c₂}` donor inputs suffice to cover all such successes, for some fixed `c₂>0`: k-length `H^{1−o(1)}`, only `H^{o(1)}` possible triples of index parameters and readings. Set these **inputs** aside at the end. If all three selected factors are independent of k, remove from the indices every `G,d,j` giving any success with a non-old slot for the selection. Both index deletions depend only on `G,d,j`, not q. We delete a superset of the required successes, including whole hypersurfaces.

We need the size of these index deletions in the conditional **intensity**, not just in a box. For each reading either deletion is contained in the union of:

1. a set of `G,d` of relative size `O(Z^{−c₃})` per dyadic rectangle, with every j allowed;
2. for each remaining `G,d`, a set of j of relative size `O(Z^{−c₃})` **in any fixed progression** of step `s≤Z^{.003}` on each full dyad in the RELAY j range, with some fixed `c₃>0`.

Indeed a hypersurface has this property by viewing its equation first in j. For a k-free selection involving j use §3 first with j, i.e. §2 after `j=j₀+s t`, whose line length is still `≥Z^.008` since `j=(sr+1)/(4Gd)≥Z^.9` in RELAY. For the remaining selections apply §§2–3 to the two variables G,d. Enlarge to full dyads throughout. The number of dyads costs only powers of U.

Here are details on returning to [RELAY §6](RELAY.md), which covers all the local columns. At fixed small digits, disregard the local restrictions except that `G=A g`, `d=D₀ a` (RELAY's D is denoted by D₀), `s=n s₀`,

    s₀|q+4Gd²,      (s₀,2d)=1,      s₀≤Z^.002,      m=s r=4Gd j−1.

The possible n cost at most powers of U. At fixed digits and index the w-tuples and K-list alternatives do not multiply the mass (RELAY §6 disjointness). For fixed `G,d,s` the last requirement restricts j to one progression mod s or is impossible. Dropping primality, sum over `O(U^β)` j dyads: a full dyad with lower end `J_dy` costs `O(1/(Gd))` in reciprocal r weight by `O(J_dy/s)` choices of weight `O(s/(Gd J_dy))`. For deletion 2 this gains `Z^{−c₃}`. Put `V(G,d)=#{s₀}` satisfying the two small tests and bound above. Uniformly in the digits,

    Σ_{G,d} V(G,d)²/(Gd) ≪ U^{O(1)}.

Indeed enlarge G,d to all integers in their ranges. For fixed d two s₀'s force at most one class of G modulo their lcm `l≤Z^.004` since `4d²` is invertible. This costs `O(U/l)` harmonically since `G≥Z^.009`; sum `τ(l)²/l` as in RELAY §2. For deletion 1 sum over **all** integer pairs in its exceptional set `E₁`, a superset of the relevant `(Ag,D₀a)` pairs. Cauchy gives

    Σ_{E₁} V/(Gd) ≤ (Σ V²/(Gd))^{1/2} (Σ_{E₁} 1/(Gd))^{1/2}
                   ≪ U^{O(1)} Z^{−c₃/2}.

Deletion 2 costs `U^{O(1)} Z^{−c₃} Σ V/(Gd)` with the sum polynomial in U by the same estimate. This also applies to RELAY §§4–5 (`n=1` in §4). Thus the menu loss `U^{O(1)} Z^{ε−c₃/2}` for `ε<c₃/2` is negligible versus the lower intensity `b₀≫U^{(3−α)/4}(log U)^{−O(1)}` (RELAY (4),(12), using α′ in §7). Uniformly at active unit digits `b₀/2≤Λ′≤Λ_max`; the upper bound holds at arbitrary digits. These fixed deletions preserve disjointness at a private prime and the periods. Use the actual **pruned** centering Λ′ and `b₀/2` in RELAY §3; the moment condition, interval transfer and simultaneous union are unchanged. Add back the `O(H^{1−c₂})` inputs set aside as exceptions. This proves the claim. ∎

## 5. Even the best answer on a progression

For the actual terminal tables of RELAY §§4–7 restrict q to **any** one residue modulo `M≤Z^C`, C fixed. Count q having a non-old success whose output triple is **not** among the `≤C·U^{O(1)}·D³` k-constant candidates at resonant indices below. Per reading this costs `O_{b,D,β,C}((H/M) Z^{−c₄})`, with `c₄>0` independent of C. This is an upper bound over **integers**; to compare with available primes one must separately check the prime population.

Indeed k-dependent successes not on an exceptional hypersurface already cost `O(H^{1−c₂})` by §4. Otherwise count exceptional `G,d,j` with weight `gcd(m,M)`: the number of k in the q progression per triple is `O(H gcd(m,M)/(M Gd j))`, by solving the linear congruence and `M Gd j=H^{o(1)}`. Since r is prime in the actual tables, if `r∤M` then `gcd(m,M)≤s≤Z^.003`; majorize the weight by the sum of v over divisors `v|M`, `v≤Z^.003`, `v|4Gd j−1`. For fixed G,d and divisor v the j count in a full dyad `J_dy` is `O(J_dy/v)` by the single progression, cancelling v, with the extra saving `Z^{−c₃}` for deletion 2. For deletion 1 take the saving in the G,d count instead. Summing over `τ(M)=Z^{o(1)}` possibilities and the dyads gives the bound.

**Resonance.** For `r|M` one must allow extra candidates. There are at most C possible private primes r. For each, the AP fixes `4Gd²` by `q≡−4Gd² mod r` and `0<4Gd²<r`. For each local table normalization `G=A g, d=D₀ a` with g squarefree and `(g,a)=(g a,A D₀)=1`, divide by `4A D₀²`, then take the squarefree part of `g a²` (product of primes to odd exponent) to recover g, hence a. Also `s<4Gd` is fixed by `s r≡−1 mod 4Gd`, so j is known. There are only polynomially many normalizations in U. Substitute the resulting `G,d,j` into each reading. All integer roots identical in k (for nonzero equations) are the extra candidates, at most `D³` triples per specialization, testable from the progression before seeing any donor. By §2 the other successes cost `O(H^{1−c₂})` inputs as before, adjusting `c₂` for log factors. This proves §5. The exclusion matters: fix any eligible unmarked index `G₀,d₀,j₀`, set `M=m₀` and `q≡−4G₀d₀² mod m₀`. For `q≍H` the §3 example with these indices succeeds on the whole class (at all prime members if requiring primes), with a k-constant output.

## 6. A gcd selection is the target's tied test

Take primes `p≍H` and `p/2<q<p` (ordering only for sizes). Then `q>4Gd`, so `(q,4Gd)=1`. For (1) put

    h|gcd(k,p−q),   t=k/h,   Lev_p(G,d)={v≥1 : v|p+4Gd², 4Gd|p+v}.   (3)

**Actual implication.** Since `k≡−q mod 4Gd`, both h and t are units there. Thus `q≡pt mod 4Gd` iff `4Gd|p+h`. For `h|k`, (1) gives `q≡−4Gd² mod h`, so `h|p−q` iff `h|p+4Gd²`. Hence **some common divisor transfers iff `Div(k)∩Lev_p(G,d)≠∅`**: the difference condition adds nothing. Each hit gives positive integers

    C′=(p+h)/(4Gd),        j′=(C′+d)/h

since `h|4Gd(C′+d)` and h is coprime to `4Gd`. This gives the family-(1) solution `(GdC′, pGdj′, pGC′j′)` at p, with new level h (no index size constraints). For fixed h this is itself a k-free rational reading; selecting h by divisibility can exceed §4's menu limit.

**Pruning.** Assume `β<γ` in §4, i.e. `0<α<1−2η` (use α′ close enough in RELAY §7). Fix `1≤M≤H^b` before sampling q. Even simultaneously with §4's pruning one can keep its local supply and ensure that on **retained RELAY terminal-table answers** every divisor in the intersection satisfies

    h/gcd(h,M) > Z^δ,               h < exp(K U^γ),                    (4)

for some fixed `δ>0`, `K>0`. Exceptions depend on p, M and the menu. A progression selecting donors is constrained via §4 only if its active prime count dominates E; even its integer count requires `M=o(exp(U^γ))` for that comparison. No assertion for arbitrary answers.

*Proof.* First remove all `G,d` with `gcd(p+4Gd²,M)>Z^δ`. For fixed d in its range the fraction of G removed on a dyad is `O(Z^{−c(δ)})` for sufficiently small δ: the linear polynomial `p+4Gd²` in G is primitive since `d<p`. Apply §2's large-prime/small-divisor split to divisors of M at threshold `Z^δ`, using (2) with degree one and `Z^δ` shorter than the G interval. Next remove all pairs with `4Gd|p+h` for some `h≤Z^{2δ}`. For one h the count of possible G on a dyad of length W is

    ≤(2W)^{1−σ} Σ_{v|p+h} v^{−1+σ} ≤ W^{1−σ} Z^{o(1)} O(1)

for fixed `0<σ<β/2`, by the same Euler product as (2). Take `2δ<.008σ`. These two deletions satisfy §4's deletion 1 and prove the first bound of (4).

For the other end simply count all k divisible by some `h|p+4Gd²` above `exp(K U^γ)`. On any k interval of length N as in §4 this costs at most

    N exp(−σ K U^γ) Σ_{v|p+4Gd²} v^{−1+σ} + τ(p+4Gd²).

The sum is `exp(o(U^γ))` by `σ<β<γ`; the divisor bound gives `H^{o(1)}` for the last term. Sum over `G,d,j` (total k lengths `O(H U³)`) and take `σ K>2`. These discarded inputs fit the full exception allowance. ∎

**Remaining gap (Assessment).** Window (4) reflects the deletion estimate and the exception allowance, not a sharp or intrinsic threshold. An argument using the supply alone cannot plant h in M and force this transfer. One could still seek one favourable q after exposing all solutions, but would need extra information, e.g. from averaging over donors, to force a divisor of the realized k in `Lev_p(G,d)`. This already exhibits a point of p's own family (1): B2 at p.
