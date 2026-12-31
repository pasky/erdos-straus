# NETWORK — what returns from many smaller primes in the same progression?

## §0

Result: At a prescribed prime, with valuations pooled by **lcm within a draw, product across draws**, except with probability `≤Y^−.001` the §2 samples buy no hit on six ET rows (including (1) on X or Y and the X p-letter when the respective periods `4uv, 4uvR` have purchased part `n>1` and old part `h≤n^.99`); only I1 escapes the bound, only via (4) under its smaller cap.

* For II1, I4 and I1 at `f(p)≤Y^.9` the direct union bound needs **no cap on h** (§2). This includes typical primes. The period estimates give uniformity even at high multiplicity.
* For (1) with `h≤H`, a common pin `W|W_i` and least required largest new prime `Q_*≤P^(η/2)` as in §5, success probability `≥1/2` needs `K≫Q_*/(f(p)L²J²)` draws under the per-draw rules; `⌈Q_*L³⌉` suffice for exposure. These give `Y^(1±o(1))` on the calibration family (`≫1/log Y` of its class, `f(p)≤L⁸`). Deliberate postselection can also expose (11) in a genuine pair with full two-coordinate coverage.

Label: PROVED unconditionally for the algebraic implications of §§1,6 and deterministic counts of §§3–4 (elementary divisor bounds, geometry of numbers, quadratic ideal theory, Elsholtz–Tao (ET) Thm 1.1 and Prop. 1.7). Sampling bounds, postselection (11), bare exposure, (12) and calibration PROVED rel. also Dirichlet GRH (external Lean verification reported in [z84 LIT_SCOUT](../z84/LIT_SCOUT.md) §2; unrefereed), its classical progression PNT and least-nonresidue bound, fixed-class PNT, reciprocity and elementary probability. **CONDITIONAL** for §5's additional many-label and actual donor-spending assertions on the [LENS](LENS.md) §§2–4 coverage and transfer argument at `cf66cc8c0` with the modified trial band below (also Mertens; three LENS reviews at `9718ff758`, see its §0). Neither the sampling obstruction nor the exposure threshold requires LENS.

Scope: Typical samples at fixed p, **not** all suppliers. Only valuations in selected affine forms, not every denominator of every smaller-input solution. See §2 for per-draw and total limits and the large-pin cutoff. The §5 threshold concerns exposing factors for a target test (1), not transferring arbitrary triples or requiring the supplier to spend them. Purely asymptotic; no numerical application, effective onset or priority claim. No contradiction at a least failure. ES open.

Review: Four hostile cross-lab Opus reviews, all ACCEPT-WITH-FIXES. These fixes have not been separately reviewed.

* [A](../../data/z136/xreview/REVIEW_NETWORK_OPUS.md) `acce3d59e` on `63db67798`: §§0–6 by hand including the original six-row counts, full I1 geometry, common pin and deliberate construction; replays of 1,060 ET tuples, 5,148 transports, 8,319 collisions, (10) symbolically and 3,257 links. Only numerical exponent arithmetic for the LENS change.
* [B](../../data/z136/xreview/REVIEW_NETWORK_OPUSB.md) `1ca9fa7f7` on `63db67798`: §§0–6 including adaptive exposure, original row counts, I1, ET statements, postselection and LENS parameter interface, not the LENS prime transfer or exact exception. Replayed 1,114 ET witnesses, 117 I2 payments, 345 cofactor cases and 7,441 links.
* [C](../../data/z136/xreview/REVIEW_NETWORK_OPUSC.md) `537678360` on `63db67798..dfe5078c2`: all changes including §5 sampling costs, single-label truncation interface, (12), calibration and earlier-scope edits; spot checks of §§1–2, not the original §§3–4 proof. Replayed 295 calibration triples, 75 gcd cases and exponent arithmetic.
* [D](../../data/z136/xreview/REVIEW_NETWORK_OPUSD.md) `a3660d3be` on `dfe5078c2..71ac5da2c`: all changes including larger supplements, exposure once per n, five square-root counts, II2, low-multiplicity and converse clauses; replays of 1,702 bounded tuples, branch checks at seven primes. Not a re-audit of I1 geometry, LENS or §6.
* No independent reproof of ET, GRH provenance, full LENS internals or asymptotic onset in these reviews.

Triage: BARRIER-SCOPED

STATUS delta: none.

|Screen|Check|
|---|---|
|F1 odd squares|The linked construction needs a nonsquare digit. ET counting at p uses prime input. No support conclusion implying positivity at squares.|
|F2 numerator eight|The receiving shifts and constructed triples use 4. No automatic extra factor two or solution at 8/131 or 8/241.|
|F3 composite zeros|No assertion that the strict types exhaust composite solutions, in particular at 105 or 4545.|
|F4 restricted primes|No universal ★, López or single-field claim at 409, 2521 or 3361. The target count permits both types.|

## 1. Exit before abundance

A least ordinary failure would be prime by scaling. Every smaller input then has some triple, not necessarily one using a prescribed divisor. Let the target p be prime, `p≡1 (8)`. At a positive `R≡3 (4)` write

    X: N=(p+R)/4,  R<p;            Y: N=(pR+1)/4.

It suffices that a single positive reduced ratio `u/v` have

    R | u+v,             uv | N.                                      (1)

Indeed with `d=N/(uv)`, `c=(u+v)/R` the denominators are `(N,pcdu,pcdv)` or `(pN,cdu,cdv)` respectively. X also admits the test `R|pu+v`, `uv|N`, giving `(N,pcdu,cdv)` with `c=(pu+v)/R`. For a ratio w let `B(w)` be numerator times denominator in lowest terms. On a prime-power R the LENS pair `r²≡s²≡−M`, `B(M)B(r)B(s)|N` pays (1) via `r/s` or `rs/M` according as `r≡−s` or `r≡s`. Only the cost **after** cancellation has to survive if one transports the final ratio. See [VEER §6](../z134/VEER.md), [ALLOY §§1–2](../z135/ALLOY.md).

Here is the exact valuation accounting for keeping R. For a smaller prime `p′≡1 (4)`, take R coprime to both primes. At any prime q, common exponent in the two row integers is

    min(ν_q(N′), ν_q((p′−p)/4))      on the same face,
    min(ν_q(N′), ν_q((pp′−1)/4))     on opposite faces.                (2)

The first identity is immediate on X; on Y the extra factor R is a unit at every divisor of the row. For example `pN′_X−N_Y=(pp′−1)/4`; if q divides `N′_X` and `pp′−1` then `q∤p`. The opposite order follows by symmetry. Thus (1) at the donor pays again with the same ratio and R exactly when `4uv` divides the indicated difference or product-minus-one, assuming the target label is in range. For transporting the pair itself in these p-free budgets replace `uv` by `B(M)B(r)B(s)`. Substituting p for a donor p′-letter additionally requires rechecking the congruence, not just the budget. The familiar ET transports with fixed arms are in [AMPLIFY_EXCEPTION](../../AMPLIFY_EXCEPTION.md) §2; see also [z91 AMPLIFY](../z91/AMPLIFY.md) §§5–8 and [z128 WILD2](../z128/WILD2.md) §4.

The harder question here releases the label and split altogether. Say that a **period hits** at p if it occurs in positive integers `a,b,c,d,e`, `ce=a+b`, with `4abd=p+e` in II or `4abd=pe+1` in I. In I put `f=4acd−p`, so `ef=4da²+1`; in II put `f=4acd−1`. Use both orders of the arms. These are the seven periods of [z78 WILD_ES §6](../z78/WILD_ES.md), with actual positive witnesses. Every one pays. The columns on the right list consequences sufficient for our upper counts.

|row|period m|necessary data|
|---|---|---|
|II1, I4|`4ab`|`e` divides `a+b`; `4ab` divides `p+e` or `pe+1` respectively|
|II2|`f`|`f` divides each of `pc+a, p+4a²d, 4c²dp+1`|
|II3|`4ade`|`ad` divides `p+e`; `e` divides `p+4a²d`|
|I2|`4acf`|`ac` divides `p+f`; `f` divides `ap+c`|
|I3|`4cdf`|`cd` divides `p+f`; `f` divides `p²+4c²d`|
|I1|`4ad`|`f≡−p, pe≡−1 (4ad)`; `ef=4da²+1`|

For example in II, `bf=pc+a, ef=p+4a²d`; multiply the first congruence by `4cd`. In I, `bf=pa+c`, and `f(4bcd−p)=p²+4c²d`. Test (1) at **any R** hits II1 or I4 with `m=4uv`. The X p-letter test hits I2 with `m=4uvR`: set `a=u`, ET `c=v`, `b=(pu+v)/R`, `f=R`. Indeed `v(4du²+1)≡pu+v≡0 (R)` and `(v,R)=1`, so `e=(4du²+1)/R` is integral and `a+b=ve`, `4abd=pe+1`. Here `b` is the sum quotient, not one of the purchased arms. In particular its denominators are `N=duv, p d u b, d v b`.

## 2. Sampling theorem

Use `P<p≤4P` with P sufficiently large, `L=log P`, and write (Y as a number is distinct from the face Y)

    Y=exp(L^.02),       H=Y^.0001,       J=exp(L^.01).

These are asymptotic statements only: even `H≥4` for the basic cap in (3) needs `L≥(10⁴ log 4)^50`, and the bound `Y^−.001=exp(−.001 L^.02)` is below `1/2` only for `L>(1000 log 2)^50`. One may replace J throughout by any larger `J=Y^o(1)`. Take `0<η<.1` fixed. At most J times, sample a prime `p_i∈(P/2,P]` as follows (equivalently one may use `(P,2P]` when `p>2P`).

* Before the draw, choose any reduced pin modulo `W_i≤P^(1/2−η)` and at most J primitive integral affine forms `At+B`, `(A,B)=1`. All choices may depend on p and the entire previous history. Sample uniformly among the primes in the pin, or in **any** subset of them of relative size at least `1/J` specified before this draw.
* Take the lcm of all the nonzero absolute values of the specified forms there, retaining only prime powers on primes `q>Y`, `q∤W_i`. Call the result `Z_i`. For example take the input, `p_i−p`, `p_i p−1`, and **all** `p_i+R, R p_i+1` through any fixed power of L. On these X and Y rows with labels `3 mod 4` all unpinned large-prime occurrences are retained: a shared prime would divide a difference of labels or `RS−1`, impossible by size. Use the **maximum**, not the sum, of the valuations within a draw: e.g. `p_i−p` and `p_i+R` can share a prime of `p+R` at the cost of just one congruence. A deliberate pin of q before the draw is not a new random purchase of q.
* Test **all** periods

      m=h n,       1≤h≤H,       n=∏ n_i>1,       n_i|Z_i.              (3)

  Here h and the `n_i` are positive integers. Valuations **add across draws**. Any reassignment and cancellation leaving these costs is allowed, and h can be chosen last. Under this basic cap no prime in `(H,Y]` can occur in m; a prime above Y needs exposure at an unpinned draw, not merely membership in a pin. The larger supplements below relax the h restriction only. At the largest pins impose `n_i≤P^(1/2+η/2)` per draw. **No cutoff** is required if every `W_i≤P^(2/5−η)`, or if `f(p)≤P^.5` where `f(p)` is the number of ordered ES triples (distinct notation from the ET parameter f). For Type II alone no cutoff is needed at any of the stated pins.

**Theorem.** Uniformly for each prescribed p, except with probability `≤Y^−.001`, no period (3) hits on any row, with the following sole possible exception:

    I1:   n=q  a single prime,   a=a₀q,    4a₀d=h,
          min(e,f)>q^.95,         ef=4da²+1,    f≡−p (4ad).            (4)

**Larger supplement.** In this same conclusion allow `h≤n^.99` on II1, II3, I2, I3 and I4, and `h≤n^.49` on II2. In particular no p-free (1) is obtainable with **any** target label or split whose `4uv` has form (3), even with `h≤n^.99`; this conclusion has no I1 exception. For the X p-letter the same holds if `4uvR` has form (3), not at arbitrary uncharged R. The probability bound includes the union over **all** adaptive recombinations after sampling, not just a bounded arithmetic tree. This differs from [z126 WILD3 §5](../z126/WILD3.md) (adversarial replies) and [z129 BRIDGE §§1–5](../z129/BRIDGE.md) (bounded-degree maps on specific tables).

**Low multiplicity.** If `f(p)≤Y^.9`, II1, I4 and I1 (including (4)) are excluded with the stated probability bound even with **arbitrary h** and no per-draw product cutoff. A prime above Y in any of `4ab,4ad` divides a denominator, so there are `O(L f(p))` candidates by the heights in §3. Per prime per draw the conditional cost is `O(LJ²(1/Y+W_i/P))` by §3; sum over at most J draws. Thus the h cap for these rows matters only for uniformity at larger multiplicity. Among all dyadic primes the larger multiplicities have proportion `≪L³ log L·Y^−.9` by Markov and ET Thm 1.1 (retaining ET's `log log P` loss); this need not be small inside a large pin. The other rows involve e or f, not necessarily denominator factors.

**Extra conclusion for a common pin.** Fix any reduced class `a* mod W`, `W≤P^(1/2−η)`. For all but a proportion `≤Y^−.001` of the target primes in that class in `(2P,4P]`, every sampling scheme as above with `W|W_i` has the same probability conclusion **without (4) and without any size cutoff**. This additional assertion is not for every target. It permits a full least-nonresidue pin as in LENS.

These are upper bounds for transfers, not lower bounds for p. In particular if p is actually insoluble the exclusions are automatic. The point of the uniform statements is that even success at p need not produce a usable network of donors by abundance alone; §5 contrasts deliberate selection.

## 3. Proof: exposure, and the six rows

**Exposure.** Call a number fresh if all its prime factors exceed Y (including 1 by convention). Write `Ω` with multiplicity. For a fixed allocation of a fresh n, at draw i each prime power in `n_i` must occur in one form. A primitive form has at most one root modulo that power. If the prime divides `W_i` the event is impossible. Otherwise use CRT; at most `J^Ω(n_i)` classes, each containing `O(1+P/(W_i n_i))` possible integers. The GRH progression estimate gives `≫P/(W_i L)` available primes before restriction; selecting a subset costs at most a factor J. Conditional on any past, the per-draw bound for `n_i>1` is `O(LJ)·J^Ω(n_i)(1/n_i+W_i/P)`, hence `O(LJ)·J^Ω(n_i)/n_i` when `n_i≤P/W_i`. The bound applies also to the event with the size restriction included if `W_i` varies.

For allocations with `n_i≤P/W_i` throughout, iterate this estimate and charge at most `J^Ω(n)` choices of allocation. Thus it suffices to sum over the distinct fresh numbers `n>1` arising in (3) at actual hit periods the weight

    b(n)/n,          b(n)=J^(5Ω(n))=n^o(1)                             (5)

just once per n, even if several old multipliers h work. The little-oh is uniform by `log J=o(log Y)`. It will matter that a **single** new prime costs only `b(q)=J⁵` in the numerator, however large q is.

**Large allocations.** All periods here are `≤P^20` eventually. Indeed sorting a triple gives successive upper bounds `3p/4`, `2p` times the first, and p times the product of the first two, by clearing positive residuals. The ET parameters `a,b,c,d` divide denominators, `e≤a+b` and f is bounded by four times a denominator. The number of distinct hit periods per triple is `P^o(1)`: even allowing nonprimitive tuples there are only divisor-many choices of `a,b,c,d` and the others follow. By ET Prop. 1.7 there are at most `P^(.6+o(1))` hit periods, `P^(.4+o(1))` for II. See [the text](../../sources/lit2026/audit-elsholtz-tao-1107.1010.txt) at lines 287–299.

If `n_i>P/W_i` for any i, that single draw costs `O(LJ)J^Ω(n_i) W_i/P` by the same count. Sum over `i`, hit periods and their divisors `n_i`; the numerator factors apart from the period count are `P^o(1)`. This is `O(P^(−η/2))` in each no-cutoff case of §2. For the other case the cutoff already ensures the small-allocation hypothesis.

**Elementary divisor observation.** For any nonzero integer of size `P^O(1)`, its fresh divisors up to `2U` number `U^o(1)` uniformly for `U≥Y/2`. There are `O(L)` prime occurrences in the integer and one uses at most `log(2U)/log Y` of them. A fixed cofactor attached to the fresh divisor does not affect the bound. Everywhere below sum over dyadic intervals `[U,2U)` and use separate cases for the value 1, assigning scale 1. There are only `L^O(1)=Y^o(1)` choices of scales.

**Five square-root counts.** On `n∼N`, if every period considered is `≤M`, the number of possible n is at most `M^(1/2+o(1))` on five rows. Indeed in each case below we determine a **nonzero multiple of n** from a single integer `≤√M` or two integers with product `O(√M)`. Then use the elementary harmonic sum and divisor observation; h need not be specified.

* On II1 and I4, for `e≤√M` use `p+e` and `pe+1` respectively. Otherwise take `a≥b`. Then `bc=b(a+b)/e≤2ab/e≤√M`. Given b,c use `4b(pc+b)` and `4b(pb+c)` respectively, by reducing modulo a first.
* On II3 for `e≤√M` use `e(p+e)`. Otherwise `ad≤√M`; use `4ad(p+4a²d)`.
* On I2 and I3 for `f≤√M` use `f(p+f)`. Otherwise `ac≤√M` or `cd≤√M` respectively; use `4ac(ap+c)` or `4cd(p²+4c²d)`.

On II2 choose the two smallest of `a,c,d`. Their product is `O(M^(2/3))`. Each pair fixes a nonzero multiple of n by the table in §1, so the count is `M^(2/3+o(1))`. With `M=(2N)^1.99` on the first five and `(2N)^1.49` on II2, (5) thus costs `O(N^(−.005+o(1)))`. The same argument allows any powers strictly below 1 and 1/2 respectively in the larger supplements, with a corresponding change of probability exponent. These cap limits are limits of this count, not claimed sharp thresholds.

## 4. Proof: the I1 collision

Here `h≤H` as originally, so fix h and its allocation at cost `H^(1+o(1))` by the divisor bound. Since n is odd, `4|h`. Write `a=a₀s, d=d₀t, n=st` with `4a₀d₀=h`, `s∼A, t∼D`. In I1 all of

    ef=4da²+1,       f≡−p (4ad),       e≡−1/p (4ad)                     (6)

hold. In particular p is a unit at the modulus. Even when using the larger arm we have `ad≪p²`: with `a≤b` temporarily, `x=acd` is the smallest of the two p-free slots and is `≤3p/4` since the other slot `pabd≥p`. Then `bf=pa+c` gives `bcd≤px+x²`.

First, for fixed a there are `O(√(HD) D^o(1))` choices of t when `D>1`. Indeed the smaller of e,f is `O(a√(HD))` and lies in one of two classes mod `4a`. Then t divides `pe+1` or `p+f`, so use the divisor observation. Thus if `D>1` and either `D≥A^.01` or s is 1 or prime, (5) costs at most

    ≪ √H D^(−1/2+o(1)).                                                (7)

For a single prime s even of unrestricted relative size use `b(s)=J⁵=Y^o(1)`. If `t=1` and `s=q` is prime, one of e,f at most `q^.95` costs `A^(−.05+o(1))` in (5), using `q|pe+1` or `q|p+f`. The other case is precisely (4).

**Splitting s.** Now s has at least two prime occurrences. Choose `s=uv`, `u≥v>Y`, with either

* `v≥s^.1`, hence `u≤v⁹`, or
* u prime and `u>v⁹`.

Indeed if a prime exceeds `s^.9` take it for u. A prime in `[s^.1,s^.9]` gives the first split, and otherwise accumulate occurrences until crossing `s^.1`. Write `u∼U, v∼V`. For `D≥V` the first split is already handled by (7) for sufficiently large P; for the second apply the same fixed-a bound, summing `b(u)/u` over primes on this dyad at cost `O(J⁵)` and `b(v)/v` at cost `V^o(1)`. This also gives (7).

We can thus take `D<V`. Fix d temporarily, put `B=a₀u`, `T=4dB`, so `a=Bv`. For fixed u, modulo T **both** e and f are prescribed. Also

    e∼E,   f∼F,      EF ≍ d B² V²,      ef≡1 (TB).                   (8)

We show the absolute count of `(u,v)` on these dyads admitting (6) is `≪UV·V^(−1/4+o(1))`; fractions below divide by `UV` even when u is restricted to primes. This is enough: in the first split `b(u)≤V^o(1)` by `U≪V⁹`, and in the second use `J⁵`; the other weights `b(v),b(t)` are also `V^o(1)`. Summing the reciprocal t factor on its dyad costs a constant.

**One short coordinate.** If `E<T/2` or `F<T/2`, that entry z is fixed at given u. For `z≤√V`, count u first by `u|pz+1` or `u|p+z`, costing at most `O(√V U^o(1))` possible u even if the choice of short side varies. For `z>√V`, use `z|4dB²v²+1`. If `z>4V²` there is at most one v, by subtraction. Otherwise there are `≤2^ω(z)` root classes modulo odd z (the coefficient is a unit), hence `O(V^(1/2+o(1)))` possible v at each u.

**Two long coordinates.** Suppose `E,F≥T/2`. At the same u two pairs give integer differences

    i=(f′−f)/T,       j=(e′−e)/T,        B | i+p²j.                   (9)

Indeed `B|ei+fj` by (8), and use (6). The number of possible difference vectors, even over the u-dyad, is `O(EF/T²)=O(V²/d)` since T varies by at most a factor two. For `U≥V^(3/2)` a nonzero difference has `i+p²j≠0`: `|i|≪V²`, and `V^(5/2)≤UV≤a≪p²`. Thus there are only `U^o(1)` possible u per such difference, by the divisor observation.

* For `U≥V³` discard every u with two different v. This costs a fraction `O(V² U^(−1+o(1)))`. The rest cost at most `1/V`.
* For `V^(3/2)≤U<V³`, upon fixing the difference and u there are `≤V^(1+o(1))` ordered pairs of solutions: choose v, then a divisor of `4dB²v²+1≤V^O(1)`, then v′ is determined. Thus if `l_u` counts admissible v, `∑ l_u(l_u−1)≤V^(3+o(1))`. Cauchy gives `∑ l_u≪ U + √U V^(3/2+o(1))` as required.

**Comparable factors, `U<V^(3/2)`.** The previous count need not save when `U≍V`; here use lines. The differences in (9) lie in a lattice of determinant B. Scale the i and j axes by `T/F` and `T/E` respectively. The translated solution points now lie in a box of bounded sides, on a translate of a lattice of determinant

    Δ=B T²/(EF) ≍ d B/V².

A shortest vector has length `λ≪√Δ` by Minkowski. The lines parallel to it containing lattice points are spaced at least `Δ/λ` by the determinant. Thus `O(1+1/√Δ)=O(√V)` lines suffice, since `B≥U≥V`.

Each line has `V^o(1)` solutions. On a line with at least two, use a solution as origin and the primitive lattice step, so the entries are `f=f₀+αr, e=e₀+βr` for integral r. All coefficients and parameters used here are `V^O(1)` by the size range, (8) and the existence of two points. For a zero step in one entry that entry is fixed and `≥T/2≫V`; the same root count as in the short case gives `V^o(1)` choices for v, which determines the other entry. Otherwise

    (2αβr+e₀α+f₀β)² − 16αβd B² v² = (e₀α−f₀β)²+4αβ.               (10)

The right side is positive, also for `αβ<0` since `e₀f₀>1`. If the coefficient of v² being subtracted is a square, factor directly. Otherwise in the maximal quadratic order the principal ideal of the corresponding element divides the nonzero right side, with at most its divisor count squared possibilities by prime ideal factorization. Each ideal gives `O(log V)` possible generators of the stated size: units in an imaginary quadratic field are bounded in number, and in a real one distinct absolute sizes differ by a factor at least the golden ratio by the integral trace and norm; both conjugates have polynomial upper bounds and hence reciprocal polynomial lower bounds. The ordinary divisor bound gives the claim. This proves the required fraction bound, in fact `O(V^(−1/2+o(1)))` in this range.

Combining the cases in §4, even with `H^(1+o(1))` old choices the bound is `O(Y^−.04)` for I1 apart from (4). Every q in (4) divides a denominator, so there are at most `O(L f(p))` possible q by the height bounds. If `f(p)≤Y^.9`, summing (5) over these primes costs `≤Y^(−.1+o(1))`, the larger allocations already handled in §3. This proves the fixed-p theorem. Conversely a positive probability bounded below of any new hit in §2 would require, at some dyad `Q≥Y/2`, **at least** `Q Y^−o(1)` different primes q in (4), by the same weight bound and `O(L)` dyads. In particular `f(p)≥Y^(1−o(1))` would be necessary by the candidate count. No such abundance is asserted.

**Removing (4) for most targets in a pin.** Use the target population of §2's extra conclusion. By ET Thm 1.1 (`∑_{p≤4P} f(p)≪P L^3` suffices) and the GRH progression estimate, `f(p)>P^.5` costs relative `P^(−η+o(1))`. For (4) with `q>P^(1/2+η/2)` use the large-allocation count with the cutoff `P^(1/2+η/2)` in place of `P/W_i` (the class cost is now `O(L J² P^(−1/2−η/2))`), on the remaining targets. For smaller q the contribution is bounded at each p by the sum of `b(q)/q` over all potential (4) with `q∤W` regardless of the sampling scheme. Given `a₀,d,q`, each `f|4da₀²q²+1` requires `p≡−f mod q`. Its target fraction is `≪L/q` by counting integers with the pin (`Wq≤P^(1−η/2)`). There are `q^o(1)` divisors. Hence the mean bound is at most

    H^(1+o(1)) J⁵ L ∑_{q>Y} q^(−2+o(1)) ≤ Y^(−.99).

Markov proves the extra conclusion. Here the pin W is fixed before sampling targets; uniformity in subsequent refinements is by **upper bounds** independent of their selection, not a simultaneous intersection over all W.

## 5. Real supply and deliberate postselection

**Compatibility with LENS (CONDITIONAL as in §0).** Take `2P<p≤4P`, `p≡1 (840)`, and an odd prime `10^−5 L≤ℓ≤2·10^−5 L` with `(p/ℓ)=−1`. Use the donor dyad `(P,2P]`, `840ℓ|W_i`, and the class of p. This includes the case of pinning every digit making ℓ the least nonresidue when it is such at p. The sample theorem permits conditioning each draw on many **actual** pairs. The roots within each pair use disjoint primes above Y outside `W_i`; the reserve is ℓ.

For this additional coverage use LENS §§2–4 (revision `cf66cc8c0`) with `a=2, τ=.97, β′=.02` and the trial interval

    Y<q≤exp(L^.97),       q∤W_i.

The change in §3 there is `Λ=.95 log L+O(1)` by Mertens since `log log Y=.02 log L`; thus use `I_.95(x)=x log(x/.95)−x+.95` in (7) there and its consequences. Take x just above `4/log 5`, below 2.5. Then `1−I_.95(x)>.13>β′`, while `τ+β′<1`. The per-class equidistribution error at the new lower endpoint is smaller, and the CRT term count uses the same upper endpoint. Hence that proof gives at least `L^.12` linked prime labels on each face in `(L²(log L)⁸,2L²(log L)⁸]`, each supplying **every ordered pair** of unit residues by two fractions made from distinct primes occurring exactly once, with all four entries nontrivial. The exceptional fraction per pin is `≤exp(−L^.02/3)` eventually. The restrictions can thus be included before drawing, not inferred after seeing a successful transfer. A single such marked pair uses a product `≤exp(O((log L)L^.97))=P^o(1)`. It pays at its own input, with `M=ℓ`; for the negative sign the cost omits ℓ. The probability bound for recycling all the selected pairs survives this conditioning.

**Prescribing the purchase first (PROVED rel. §0, without LENS).** Conversely there is a direct construction at **every** prescribed large `p≡1 (8)` and prime nonresidue `ℓ≤L^C` for any fixed C (such an odd prime with C=3 exists by the GRH least-nonresidue bound). Take `2P<p≤4P`, pin the class of p modulo `W≤P^(1/2−η)`, `4ℓ|W` (only `p′≡1 (4)` is needed, as in (2)). On either face choose **any** linked prime `R≡3 (4)` of size `≤L^C′` with fixed C′, meaning `ℓ|N` there at p. Such an R exists for C′ large enough by GRH applied to the reduced class `−p` or `−1/p` at ℓ and `3 mod 4`. The link gives `−ℓ` square at R by reciprocity. Fix any

    F=F₊F₋≤P^(η/2),      (F₊,F₋)=1,      (F,W)=1,
    all primes of F above Y.                                         (11)

There are `P^(1−o(1))/(W F)` or more smaller primes `p′∈(P,2P]` in the pin, with the following simultaneous properties at the specified R:

* The valuation of the donor row `N′` at every prime of F is **exactly** its valuation in F.
* Even after preassigning `F₊/F₋` in the first root, every ordered pair of unit residues modulo R is represented by genuine fractions `r,s`, all four entries nontrivial, with `ℓ B(r)B(s)|N′`. All additional primes in the fractions are `>Y`, outside W and F, and occur exactly once in `N′`. One may delete `⌈log L⌉` of the additional primes first. Taking opposite roots of `−ℓ` gives a paying ratio retaining **all** the prescribed exponents, with their specified signs.

Indeed, put `g` a primitive root at R. For each of the two ratios choose one numerator prime and one denominator prime `≡1 mod R`, and additional numerator primes `≡g^(2^j) mod R` for `0≤j≤⌈log₂ R⌉` (here base 2). Choose `1+⌈log L⌉` disjoint copies of this list; all primes distinct outside WF in `(Y²,2Y²]`, possible by the GRH progression estimate. These cost `P^o(1)` in total product T. One intact copy after the deletions gives arbitrary residues by binary expansion, compensating for the prescribed factor. Require `FT|N′`. This is one reduced class modulo `WFT≤P^(1/2−η/3)` together with the pin, because the new primes exceed R and are odd. GRH gives `≫P/(WFT L)` primes. For each `q|FT` a higher exponent specifies a single class at modulus `WFTq`, costing an additional relative fraction `O(L/q+L WFT/P)` by counting integers. Their sum is negligible. The link automatically contributes ℓ. This proves the assertions including the lower count. Under the LENS hypotheses one can additionally require its preceding many-label conclusion by applying it on the **enlarged** pin before removing the higher exponents. The constructed label itself does not rely on LENS.

Thus any proposed moderate fresh subproduct can be exposed even inside the roots of **one** genuine smaller-input payment. Counting all these suppliers while allowing choice after seeing which product is needed is quite different from sampling, even adaptively. At the same label (2) still charges each power on return. For example a preselected F dividing the target row does survive; no condition on the other newly bought primes follows from it.

### Sampling cost of a return

**Bare exposure (PROVED rel. §0, without LENS).** Use the p, ℓ and dyads at the start of this section with a **fixed** initial pin W, `840ℓ|W`, `W≤P^(1/2−η)`. Fix either donor face and **one** linked prime R in the indicated label interval. Take `Y<Q≤P^(η/2)`. In `⌈Q L³⌉` independent uniform draws from W, use just the form `p_i+R` or `Rp_i+1`. This uses the §2 **per-draw** rules but exceeds its J total. Each prime `Y<q≤Q` outside W is exposed when `q|N′`, one reduced refinement modulo `Wq≤P^(1/2−η/2)`. By the GRH progression estimate this has probability `∼1/(q−1)`; the refinement counts draws, it is not imposed before drawing. The expected number per q is `≫L³`. A binomial lower tail and a union bound over `≤P` choices show that with probability `1−o(1)` every such prime is available in at least `100L` draws. Thus every product `n≤P^20` supported on them is purchasable, one prime occurrence per draw if desired, by greedy selection of distinct draws (`Ω(n)≤20L/log Y`). This is for each request separately. No donor solution is needed.

**Additional donor spending (CONDITIONAL as in §0).** In the same assertion, q can actually be spent in an opposite-root pair at R, with all four entries nontrivial. On the enlarged pin `Wq`, **for this one R**, the trial band above gives full two-coordinate coverage with probability `≥2/L` eventually: the single-label estimate of LENS §3 with Λ as above is `L^(−I_.95(x)+o(1))`, `I_.95(x)<.87`. To see the transfer in that invocation, take one test in the subset expansion there: the bound `≤(1+3^m) binom(|S|,m)` for the omitted terms with `m=⌈C₀ log L⌉` has digit mean `≪L^−3` for large fixed `C₀` since the mark mean is `O(log L)`. Both truncation and majorant involve `P^o(1)` terms/classes at moduli `≤Wq P^o(1)`, so the relative GRH error is `≤P^(−η/2+o(1))`. The trial primes omit q. Discarding `q²|N′` costs `O(L/q+L Wq/P)=o(1/L)` conditionally. Insert q in the numerator of the first fraction, requesting residues `ψ/q,−ψ` from the coverage, `ψ²≡−ℓ (R)`. This gives the pair and uses q in the final ratio. For that ratio to pay, `r≡−s` alone suffices. One may require the many-label conclusion as well by its exponentially small conditional exceptions in the enlarged pin. Hence the expected number of draws per q is `≫L²`; a binomial lower tail and a union bound over `≤P` choices prove the assertion. The draws are also distinct primes with probability `1−o(1)` by the size of the pin population.

**Exposure threshold for (1) only (PROVED rel. §0, without LENS).** Define `Q_*(p,W)` as the least `P⁺(n)` on returns (1) at p with `4uv=h n`, `1≤h≤H`, `n>1` fresh, `(n,W)=1`; take infinity on an empty set. When `Q_*≤P^(η/2)` the bare-exposure sample with `Q=Q_*` supplies such a payment with probability `1−o(1)`. Conversely for **any** number K of draws obeying the per-draw rules in §2 and `W|W_i`, the probability of any such funded return is at most

    ≪ K f(p) L² J² / Q_* .                                           (12)

Here still `Q_*≤P^(η/2)`. Indeed any success needs a purchased prime `q≥Q_*` dividing a denominator of a solution at p, since `uv|N` there. All target triples together give at most `O(f(p)L)` candidates by their polynomial heights. Each costs `O(L J²(1/q+W_i/P))` per draw. No size cutoff is needed for (12).

**Calibration.** At `W=840ℓ`, take any compatible class with `p≡1 (840)` and `(p/ℓ)=−1`. On `≫P/(W L log Y)` target primes in this class, `Y<Q_*≤2Y` and `f(p)≤L^8`, so the necessary and sufficient sample counts for success probability at least `1/2` agree to `Y^o(1)`. Indeed for primes `Y<q≤2Y`, `q≡−1 (3)`, ask for `q|p+3`. These give (1) at the **target** label 3, with `u=q,v=1`. Their reciprocal mass is `≍1/log Y` by fixed-class PNT. The GRH progression count with one and two such primes adjoined gives union proportion `≫1/log Y` by Bonferroni (`P^o(1)` classes); discard the larger f by ET Thm 1.1. The target label need not be linked. These targets are explicitly soluble; the threshold concerns fresh payments under this sampling rule, not the complexity of ES or the need for any samples in an unrestricted proof.

## 6. One unsplit cofactor, and the gap

The period obstruction allows some extra freedom on the target side. On either target row take `N=F G`, `F=Auv`, with positive integers, F made from a purchased divisor of the pool plus an old factor `≤H/4`. Allow G **regardless of its size or factors**, with one sign or unused. In addition to (1), consider

    Y:  Gu/v≡−1 (R),             X:  Gu/(pv)≡−1 (R).

These are the I1 cases in [MESHES §§5–6](../z135/MESHES.md). In Y use `a=v,b=Gu,d=A,e=R`; in X use `a=v,c=Gu,d=A,f=R` by the X p-letter calculation in §1. Both require the period `4Av`, with no charge for R. Thus even when reselecting R freely, if `Av` spends **two** new prime occurrences the transfer fails off the same exceptional samples, with the size convention of §2 on the purchased part. With one occurrence it requires (4): q must occur in v, A is old with `A≤H/4`, and **both** `e,f>q^.95`, including R. If `Av` spends none, all purchased factors in F can be swallowed in the single block `Gu=N/(Av)`: there is no new price in this period. In the p-free (1) test the obstruction already applies with **one** new occurrence in `uv`. All these implications only require the stated integral products, not a prescribed ordering of the arms.

**Gap (Assessment).** A least failure would prohibit the paid returns even on the rare, deliberately chosen smaller inputs, not merely for the samples of §2. Their complete absence does not contradict LENS or leastness by anything shown here. In §3 the allocation factor `J^Ω(n)` requires `log J=o(log Y)` for the stated subpower cost. By contrast `⌈QL³⌉` draws with `Q>Y` already suffice for bare exposure through Q in §5. Only for the restricted (1) test does (12) compare the draw counts; no matching threshold for the other rows or the X p-letter is claimed. In fact (11) makes a shortage of *exposed* products an untenable explanation in that range: what is missing is a product that can be charged at the destination, not at a supplier. The theorem does not restrict new factors obtained by arbitrary arithmetic on the donor solutions, large old or pinned supplements, all smaller inputs pooled together, or a distant X p-letter refit with uncharged R in I2. No inference from sign, coverage at a different prime, or an exceptional-set estimate to ES at the prescribed p.
