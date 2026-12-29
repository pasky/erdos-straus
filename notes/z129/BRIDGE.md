# BRIDGE — can a whole local cylinder transfer?

## §0

Result: On the terminal tables behind RELAY §§4–7, at a **fixed** p, even one favourably chosen table solution per donor q transfers by a bounded-degree algebraic reading at only `O(H exp(−c (log H)^β))` inputs per H, unless all three returned slots are already donor-independent algebraic candidates (§§1–3).

Label: PROVED (elementary, including a plane-curve determinant estimate in §2; uses PNT for auxiliary primes). The comparison with the available supply is relative to [RELAY](RELAY.md) §§4–7 at `397dfcfb6` and its inputs; no dependence of the upper bound on the lower bound. No priority claim.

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

In particular, at `β=(1+α)/4` the saving is superlogarithmic. Whenever RELAY supplies a requested active local cylinder on almost all primes in a donor dyad, even reading the best solution among its actual tables cannot give a positive-relative-density transfer except via the old candidates. This does **not** preclude finding one rare transfer among all the inputs: the upper count still grows almost linearly.
