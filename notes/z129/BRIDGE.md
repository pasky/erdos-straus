# BRIDGE — can a whole local cylinder transfer?

## §0

Result: On the terminal tables behind RELAY §§4–7, at a **fixed** p, even one favourably chosen table solution per donor q transfers by a bounded-degree algebraic reading at only `O(H exp(−c (log H)^β))` inputs per H, unless all three returned slots are already donor-independent algebraic candidates (§§1–3).

Result: **Even when α<1, with the original much smaller RELAY exceptions**, one can delete all table solutions giving any non-old success at p and still supply every active local request (§4). In an arbitrary progression of cost `Z^{O(1)}` even one non-old success still costs a relative power of Z, aside from private-prime resonances reducible to an explicit list (§5).

Result: A nonalgebraic gcd transfer survives the algebraic test. To force this one via a whole cylinder, there is a specific remaining range of **unplanted** divisibility (§6).

Label: PROVED (elementary, including a plane-curve determinant estimate in §2; uses PNT for auxiliary primes). §§4,6 supply relative to [RELAY](RELAY.md) §§2–7 at `397dfcfb6` and its inputs; no dependence of the upper bounds on the lower bound. No priority claim.

Scope: A necessary cost of using a positive fraction of the donor inputs; not a no-go for using **one** specially chosen q, a witness outside the tables, or arbitrary arithmetic on a donor. The bound even allows choosing q and the best answer, all local targets and the reading from a menu after seeing p. The menu must be shared over q. No proof or disproof of ordinary ES.

Review: none

Triage: BARRIER-SCOPED

STATUS delta: none

|Screen|Disposition|
|---|---|
|F1 odd squares|Upper bound only; positivity in the reciprocal identity, not a local-to-global inference. Even a soluble square would not give the needed transfer.|
|F2 numerator eight|No assertion of positivity at 131 or 241; the scarcity argument itself would work for 8.|
|F3 composite|The target p can be composite. No strict-type solution asserted at 4545.|
|F4 restricted|All target triples allowed; no assertion on ★ at 409, López at 2521 or a split family at 3361.|

**Screen.** This is not a fixed-tree induction with adversarial witnesses as in [z126 WILD3](../z126/WILD3.md) §5: all table answers and an interval's worth of inputs are available simultaneously. Nor is it the counting loss of [z91 AMPLIFY](../z91/AMPLIFY.md) §8 for two specified shared slots. Here fibres may be large, the map may change all slots, and we need **no upper bound on the number of ES solutions** as a function of p. B2 remains at p in the donor-independent candidates or in finding a rare favourable donor; no average over p, near-square assumption, signed transport, lifting of an inactive local request or inference of a prescribed divisor from solvability.

## 1. Inputs and statement

Set `U=log H`, `Z=exp(U^β)` for fixed `0<β<1`, and allow `2≤p≤H^B`, `1≤q≤H^B` for fixed B. The donor q lies in a fixed interval of H integers. Use positive integers `G,d,j,k` with

    Z^.009 ≤ G,d,j ≤ Z³,    m=4Gd j−1,     q=m k−4Gd²,
    C=j k−d>0,               (x,y,z)=(Gd C, q Gd j, q G C j).          (1)

These give `4/q=1/x+1/y+1/z`. At RELAY's terminal `h=1`, `k=(q+4Gd²)/m` and `C=(q j+d)/m=j k−d`; the bounds on `G,d,j` hold for all the tables in §§4–7 at their `β=(1+α)/4` (using §7's enlarged α′ there), including all polynomial-in-U marked factors, by `m=s r`, `Z<r≤Z²`, `s≤Z^{.002+o(1)}`. We drop **every** extra condition, even primality. Thus no simultaneous summation cost for different local requests is needed. The variables are now genuinely free, including k; q is an output.

One reading specifies for each of the three slots a polynomial `F(G,d,j,k,Y)` over ℚ of total degree ≤D with integer coefficients of absolute value ≤`H^B` after clearing denominators (enlarge B as necessary). Require that its specialization be nonzero in Y. Choose **any** integer root per slot. This includes rational readings after clearing divisors, and readings in q and its three slots by substitution in (1). Coefficients can depend arbitrarily on p and the interval. Any branching or search selecting answers is allowed. Call a root **old** if `F(G,d,j,k,Y)` already has that constant integer root as an identity before specialization. Each reading offers at most `D³` all-old triples, testable without knowing a donor.

**Theorem.** For one reading, at most `O_{B,D,β}(H Z^{−c})` distinct q admit **any** tuple (1) on which the reading gives a positive integral ES triple at p with at least one root not old. Here `c=c(B,D,β)>0`. Multiply by menu size for more readings. No assumption on how soluble p is. In particular even the union over all possible cylinder choices cannot rescue a bounded algebraic transfer which has no donor-independent output. For q comparable to p and H comparable to p the result applies, for instance, to an entire half-interval of smaller primes.

For the proof partition `G,d,j` into dyadic intervals with lower endpoints `W₁,W₂,W₃`. For fixed three such intervals there are `O(H/(W₁W₂W₃))` possible k **per triple** by interval length, but an interval far from the origin may move with the triple. We prove the theorem first when `q≤B H`, so one common k box of that size suffices; §3 gives the treatment of translated intervals.

## 2. A line test

Let x vary over an arbitrary interval of N consecutive integers, `Z^.008≤N≤H^{O_B(1)}`, `|x|≤H^{O_B(1)}`. The three polynomials `F_i(x,Y)` have bounded degrees and heights `≤H^{O_{B,D}(1)}`. Factor each over ℚ. All factors have the same kind of height bound: substitute distinct powers of one variable by Kronecker substitution with radix larger than the total degree, use Gauss' lemma, and bound coefficients of the resulting univariate factors by the elementary root bound and symmetric functions. Ignore factors independent of Y (they cannot vanish at valid specializations). For a fixed choice of one irreducible factor per slot the following alternatives hold.

* **Y-degree `e≥2`.** For one such factor F there are `O(√N (log H)^{O(1)})` possible x with an integral root `|Y|≤H^{O(1)}`. Here is a uniform determinant proof. Ignore `F_Y=0` at points on the curve, costing `O_D(1)` x by the nonzero resultant. Put `n=e t`, `t=⌈K log H⌉` for a sufficiently large constant K. Use primes `ℓ∈[4√N,8√N]`; a list of `O(log H)` distinct primes there suffices so that at every remaining point one of them does not divide `F_Y`, by its height bound and PNT. For each such prime at most `eℓ` classes `(x,Y)` mod ℓ are possible with nonzero derivative. In any one class the determinant on n points of the monomials `(x−x₀)^i Y^h`, `0≤i<t,0≤h<e`, is divisible by `ℓ^{n(n−1)/2}`, with `x₀` the interval start. Indeed at a point of the class expand Y as an integral ℓ-adic power series in the difference of x from that point, recursively solving coefficients since the derivative is a unit. The series converges throughout the class and gives the unique lift there by the simple-root test. In the multilinear expansion columns of equal power give zero; distinct powers contribute at least the displayed valuation, also seen by truncation. Yet the absolute determinant is at most

      n! N^{n(t−1)/2} (H^{O(1)})^{n(e−1)/2} < ℓ^{n(n−1)/2},

  since `e≥2` and K is sufficiently large. Thus there is a nonzero rational polynomial in the indicated span vanishing at every point of the class (also if fewer than n). Its Y-degree is less than e, so the resultant with F in Y is nonzero and of degree `O_D(t)` in x. Summation gives the bound.
* **A nonpolynomial rational function** `A(x)/B(x)` in lowest terms, `deg B>0`. At integral values `B(x)` divides a fixed nonzero integer R of size `≤H^{O(1)}` by the polynomial Bézout identity. This alone need not save against N, which can be much smaller than the crude divisor bound. Instead set `δ=1/2` and divide out the common content of B, obtaining primitive `B₀`; then `B₀(x)|R` as well. If `|B₀(x)|>N^δ`, either it has a prime divisor of R above `N^{δ/2}`, or a divisor v of R in `[N^{δ/2},N^δ]`, by accumulating prime factors. In the former case the union costs `O_D((log H)(N^{1−δ/2}+1))` x, by primitivity. In the latter use the following estimate:

      Σ_{v|R} v^σ ρ(v)/v ≤ exp(O_{B,D,σ}(U^{Dσ} log(2U))) = N^{o(1)},       (2)

  for fixed `0<σ<β/(2D)`, where `ρ(v)` counts roots of `B₀ mod v`. Indeed `ρ(l^a)/l^a≤D l^{−⌈a/D⌉}` at any prime l: more than D root classes mod `l^{⌈a/D⌉}` would give `D+1` representatives, and interpolation at these points gives all coefficients divisible by l (each denominator loses at most `D(⌈a/D⌉−1)<a` powers). Multiply the geometric-series bounds over `l|R`; the log is `O_{D,σ}(Σ_{l|R} l^{−1+Dσ})`, bounded as displayed even using the first `O(log H)` integers. Thus the latter union costs `O(N^{1−σδ/2+o(1)})` by counting full periods. For `|B₀(x)|≤N^δ` there are only `O_D(N^δ)` x. In all, `O(N^{1−c₁})`, some fixed `c₁>0`.
* **Three polynomials** `A_i(x)` over ℚ. Except at boundedly many x the reciprocal equation requires the rational identity `Σ 1/A_i=4/p` by degree; identically zero slots cannot work. If the identity holds, let x tend to infinity. The constant slots alone must already sum reciprocally to `4/p`. Hence **no positive triple** is possible if any polynomial is nonconstant.

For ES at p all slot sizes are indeed `H^{O(1)}`: in increasing order `X≤3p/4`, `Y≤2pX`, `W≤pXY` by clearing positive residuals. Consequently except at `O(N^{1−c₁})` values of the parameter every successful output is constant on the line, in the sense that all three selected integer roots annihilate their equations identically in x.

## 3. From lines to the whole table

Factor the equations over ℚ before any specialization and fix a selected irreducible factor for each slot, including at least one with a non-old root. If such a factor depends on a variable, say x, then as a polynomial in x its coefficients in the other variables and Y have no common nonconstant factor in Y over the function field of the other variables (irreducibility). By Bézout, away from a fixed proper hypersurface in those other variables there is **no** common root after specialization. One can take a polynomial of bounded degree for the exceptional hypersurface by clearing a bounded-size linear system, or taking a resultant of two coprime linear combinations. If the irreducible factor depends on none of the variables it cannot have a non-old integer root. Apply §2 along x and the elementary polynomial zero bound in the remaining box (fraction `O_D(1/min W)` for shortest side W, by induction). Sum over the bounded factor choices and `O(log^3 H)` dyadic boxes of volume `O(H)`. This proves the claimed saving for intervals near the origin.

For general translated intervals use x=k first. For fixed `G,d,j`, k lies in an interval of length `≍H/(W₁W₂W₃)`, with translated start allowed in §2. All factors depending on k are thus disposed of by the same argument. For the remaining readings **all three selected factors are independent of k**: count the exceptional `G,d,j` triples by the three-dimensional version of the preceding paragraph, then multiply by the uniform upper bound for the number of k per triple. This proves the theorem. ∎

## 4. Prune before the donor moment

For `β=(1+α)/4<1/2` the exception allowance in RELAY is much smaller than `H/Z^C` for **every** fixed C, if η is small. This makes deliberate selection of a rare donor family quite reasonable. The first theorem does **not** rule out using that difference. But even on a family so rare one must use something beyond the local supply guarantee.

**Pruning theorem.** Fix p and a menu of `≤Z^ε` readings of §1, ε sufficiently small in terms of B,D,β. In RELAY §§4–7 (each separately, using the β of its construction), discard **all** table answers (1) on which any of these readings can return a positive integral ES triple at p with any non-old slot. All the indicated local supply conclusions still hold off

    O(H exp(−U^{(3−α)/4−η}))

exceptional donor primes in the interval, under §1's size conditions. The exceptional set can depend on p and the menu. In particular any family fixed for this experiment, of size larger in order than the exception allowance and with the requested cylinder active throughout, still has untransferable answers (except possibly by old candidates) at almost every one of its primes. The statement even allows selecting the request separately at each prime from the simultaneous list.

**Proof.** From §3, for each fixed selection of irreducible factors involving k, first remove from the indices the exceptional hypersurface in `G,d,j` for a k-dependent factor. Off it, a k-dependent selected factor has no k-constant root. By §2, `H^{1−c₂}` donor inputs suffice to cover all such successes, for some fixed `c₂>0`: k-length `H^{1−o(1)}`, only `H^{o(1)}` possible triples of index parameters and readings. Set these **inputs** aside at the end. If all three selected factors are independent of k, remove from the indices every `G,d,j` giving any success with a non-old slot for the selection. Both index deletions depend only on `G,d,j`, not on q. They can be used without knowing whether p is soluble.

We need the size of these index deletions in the conditional **intensity**, not just in a box. For each reading either deletion is contained in the union of:

1. a set of `G,d` of relative size `O(Z^{−c₃})` per dyadic rectangle, with every j allowed;
2. for each remaining `G,d`, a set of j of relative size `O(Z^{−c₃})` **in any fixed progression** of step `s≤Z^{.003}` on each full dyad in the RELAY j range, with some fixed `c₃>0`.

Indeed a hypersurface has this property by viewing its equation first in j. For a k-free selection involving j use §3 first with j, i.e. §2 after `j=j₀+s t`, whose line length is still `≥Z^.008` since `j=(sr+1)/(4Gd)≥Z^.9` in RELAY. For the remaining selections apply §§2–3 to the two variables G,d. Enlarge to full dyads throughout. The number of dyads costs only powers of U.

Here are details on returning to [RELAY §6](RELAY.md), which covers all the local columns. At fixed small digits, disregard the local restrictions except that `G=A g`, `d=D₀ a` (RELAY's D is denoted by D₀), `s=n s₀`,

    s₀|q+4Gd²,      (s₀,2d)=1,      s₀≤Z^.002,      m=s r=4Gd j−1.

The possible n and additional multiplicities from the local data cost at most powers of U. For fixed `G,d,s` the last requirement restricts j to one progression mod s or is impossible. A full admissible-size j dyad with lower end J costs at most `O(1/(Gd))` in reciprocal r weight, even dropping primality: at most `O(J/s)` choices, each of weight `O(s/(Gd J))`. For deletion 2 this gains `Z^{−c₃}`. Put `V(G,d)=#{s₀}` satisfying the two small tests and bound above. Uniformly in the digits,

    Σ_{G,d} V(G,d)²/(Gd) ≪ U^{O(1)}.

Indeed enlarge G,d to all integers in their ranges. For fixed d two s₀'s force at most one class of G modulo their lcm `l≤Z^.004` since `4d²` is invertible. This costs `O(U/l)` harmonically since `G≥Z^.009`; sum `τ(l)²/l` as in RELAY §2. Thus deletion 1 by Cauchy and deletion 2 directly together cost at most `U^{O(1)} Z^{−c₃/2}` per reading. Even after the menu union this is negligible versus RELAY's worst inverse-logarithmic lower intensity. The same computation applies to §§4–5 directly (`n=1` in §4).

Consequently the pruned conditional intensity still has the same upper and lower bounds to log factors. Deleting these fixed indices preserves disjointness at a private prime and the periods of all retained tests; use the **pruned** centering in RELAY §3. The interval moment and simultaneous union over the polynomial-in-U requests are unchanged. Add back the `O(H^{1−c₂})` inputs set aside as exceptions. This proves the claim. ∎

## 5. Even the best answer on a progression

For the actual terminal tables of RELAY §§4–7 restrict q to **any** one residue modulo `M≤Z^C`, C fixed. Excluding the explicit candidates below, the actual count of q with any non-old success is `O_{B,D,β,C}((H/M) Z^{−c₄})`, some fixed `c₄>0` per reading. This is an upper bound over **integers**; to compare with available primes one must separately check the prime population.

Indeed k-dependent successes not on an exceptional hypersurface already cost `O(H^{1−c₂})` by §4. Otherwise count exceptional `G,d,j` with weight `gcd(m,M)`: the number of k in the q progression per triple is `O(H gcd(m,M)/(M Gd j))`, by solving the linear congruence and `M Gd j=H^{o(1)}`. If `r∤M`, `gcd(m,M)≤s≤Z^.003`; majorize the weight by the sum of b over divisors `b|M`, `b≤Z^.003`, `b|4Gd j−1`. For fixed G,d and b the j count in a full dyad J is `O(J/b)` by the single progression, cancelling b, with the extra saving `Z^{−c₃}` for deletion 2. For deletion 1 take the saving in the G,d count instead. Summing over `τ(M)=Z^{o(1)}` possibilities and the dyads gives the bound.

**Resonance.** For `r|M` one must allow extra candidates. There are at most C possible private primes r. For each, the AP fixes `4Gd²` by `q≡−4Gd² mod r` and `0<4Gd²<r`. For each local table normalization `G=A g, d=D₀ a` divide by `4A D₀²`, then take the squarefree kernel to recover g, hence a. Also `s<4Gd` is fixed by `s r≡−1 mod 4Gd`, so j is known. There are only polynomially many normalizations in U. Substitute the resulting `G,d,j` into each reading. All integer roots identical in k (for nonzero equations) are the extra candidates, at most `D³` triples per specialization, testable from the progression before seeing any donor. By §2 the other successes cost `O(H^{1−c₂})` inputs as before, adjusting `c₂` for log factors. This proves §5. In particular one cannot simply assume that all algebraic transfers are rare *relatively* on a chosen progression: planting an entire table index in its modulus can collapse the three parameters.

## 6. A transfer outside the algebraic test

Try smaller donor primes q in a half-interval below the target prime p with `p≍H`. Use (1). Set

    h=gcd(k,p−q),       t=k/h.                                       (3)

**Actual implication.** If `q≡p t mod 4Gd`, then ES(p). Indeed `k≡−q mod 4Gd` makes t a unit there so this is equivalent to `4Gd|p+h`. Now `h|p+4Gd²` by (1), and `h` is coprime to `4Gd` since `h|k`. Hence

    C′=(p+h)/(4Gd),        j′=(C′+d)/h

are positive integers. Reinsert them in (1) with level h in place of k. This shortens the donor's full direct level by t while refitting both large factors. It is not enough that the donor got `k≡−q`; the extra congruence uses the **actual quotient** t. All of this also works for any common divisor h, not just the gcd.

**What can one still force?** Put `γ=(3−α)/4−η`, with `β<γ` (the interesting rare-family case). Fix *any* integer `1≤M≤H^B` before sampling q, e.g. the entire modulus used to select donors. Even simultaneously with §4's pruning one can keep the RELAY supply and ensure that, on the surviving answers, every successful transfer of this form satisfies

    h/gcd(h,M) > Z^δ,               h < exp(K U^γ),                    (4)

for some fixed `δ>0`, `K>0`. The exceptional set can depend on M. The assertion is for **every** divisor in (3) on such an answer, not that every answer is like this.

*Proof.* First remove all `G,d` with `gcd(p+4Gd²,M)>Z^δ`. For fixed d in its range the fraction of G removed on a dyad is `O(Z^{−c})` for sufficiently small δ: the linear polynomial `p+4Gd²` in G is primitive since `d<p`. Apply §2's large-prime/small-divisor split to divisors of M at threshold `Z^δ`, using (2) with degree one and `Z^δ` shorter than the G interval. Next remove all pairs with `4Gd|p+h` for some `h≤Z^{2δ}`. For one h the count of possible G on a dyad of length W is

    ≤(2W)^{1−σ} Σ_{v|p+h} v^{−1+σ} ≤ W^{1−σ} Z^{o(1)} O(1)

for fixed `0<σ<β/2`, by the same Euler product as (2). Take `2δ<.008σ`. These two deletions satisfy §4's deletion 1 and prove the first bound of (4).

For the other end simply count all k divisible by some `h|p+4Gd²` above `exp(K U^γ)`. On any k interval of length N as in §4 this costs at most

    N exp(−σ K U^γ) Σ_{v|p+4Gd²} v^{−1+σ} + τ(p+4Gd²).

The sum is `exp(o(U^γ))` by `σ<β<γ`; the divisor bound gives `H^{o(1)}` for the last term. Sum over `G,d,j` (total k lengths `O(H U³)`) and take `σ K>2`. These discarded inputs fit the full exception allowance. ∎

**Sharp gap / next test (Assessment).** Can one force `q≡p(k/h) mod 4Gd` with an h in (4) by choosing q specially **after** exposing the answers? A selection progression cannot just plant h in M and invoke RELAY, even though its exception exponent allows a progression of cost `Z^C` for arbitrarily large fixed C. And prescribing h only to then seek `G,d` with `4Gd|p+h` and `h|p+4Gd²` is the original tied test again. One would need an extra argument controlling the divisors of the realized k against `p−q`; neither the private-prime concentration nor the local freedom supplies it. No exclusion of one exceptional success among all q, or of using several answers jointly.
