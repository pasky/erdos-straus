# NECK — half of every slot and a sharp eighth still missing

## §0

Result: Perfect half-use within one cubic fibre bounds the number of excess prime occurrences by `Ω(L)/8`, sharply even against arbitrary signed words with p kept to one copy; simultaneous misses can include every first-layer Jacobi-forced or least-nonresidue-linked label through any fixed multiple of the least nonresidue.

Label: PROVED §§1–6 relative to quadratic reciprocity, fixed-progression PNT, elementary divisor bounds, factorization of ideals and the unit theorem in real quadratic fields, Dirichlet, Mertens, Brun–Titchmarsh, Bombieri–Vinogradov and the fixed-dimensional fundamental lemma and upper-bound sieve. §7’s extension to **all** labels in that interval CONDITIONAL on affine Dickson. Internal, no priority or effective onset claim.

Scope: Ordinary ES at primes `p≡1 (8)`. Sufficient tests at a given p; obstruction on selected **soluble** primes, not over unrestricted labels. No prescribed-p supply theorem.

Review: none.

Triage: BARRIER-SCOPED (triple overlap / fractional budgets).

STATUS delta: none.

## 1. What would actually pay

At the prescribed prime p take any positive `R≡3 (4)`, with `R<p` on X and S. Write `B(w)` for numerator times denominator of a reduced positive ratio. Use [VEER §6](../z134/VEER.md):

|face|C|μ|budget Z|denominator|
|---|---|---|---|---|
|X|`p+R`|p|`pC/4`|`C/4`|
|Y|`pR+1`|1|`C/4`|`pC/4`|
|S|—|—|`p(R+1)/4`|Z|

One `w≡−1 mod R`, `B(w)|Z` pays: the residual `R/Z` splits at `Z(1+w)/R,Z(1+1/w)/R`. Conversely a split at y and t gives `(Ry−Z)(Rt−Z)=Z²` and `w=(Ry−Z)/Z`. A *miss* is failure of this full budget test, including the p-letter when present.

On X or Y with `C=16L`, try **any three** phases `z_i mod R` with product −1. Use actual divisors `D_i|L`, `4D_i≡z_i`. Put `P=D₁D₂D₃`. As in [AXLE §§2–3](../z135/AXLE.md),

    w = 4μ P/L ≡ −1,       B(w) | Z   iff   P | L².                    (1)

Indeed `16L≡μ` and `p∤C`. Even `4 B(4/w)|Z` holds on success, funding repeated root 2. At **variable** height, take `R=g h`, `h|g` and `z_i=−1+g a_i`: only `a₁+a₂+a₃≡0 mod h` is needed, *not* full coverage or individual cubes. The height of `4D_i` is `R/(R,4D_i+1)=h/(a_i,h)`. More generally, for `2m+1` factors whose phases multiply to −1, try `4μ^j P/L^m` with P the full product. Take `j=0` on Y; on X require `j∈{−1,0,1}`, `p^{m−j}≡1 (R)`. This last condition is essential for the indicated residue. The exact repeated-two budget is `|v_l(P)−m v_l(L)|≤v_l(L)` for each prime l of L, since the reserve is `4/w`.

Call a phase **half supplied** if a probability law on its actual D has `𝔼 v_l(D)=v_l(L)/2` at every l. Measure overdraw on the full budget by

    E(w)=Ω(B(w)/gcd(B(w),Z)),          Ω counts with multiplicity.

**Rounding.** Three half-supplied phases with product −1 give some (1) with `E(w)≤Ω(L)/8`. More generally for arbitrary independent laws on the three fibres, the expected overdraw vanishes off L and at each prime `l|L` is at most

    v_l(L) ∏_{i=1}³ (𝔼 v_l(D_i) / v_l(L)).                           (2)

This controls every nonnegative linear price on the excess, one price system at a time; e.g. the numerical excess factor can be made `≤L^{1/8}` under half supply. Indeed overdraw at l is exactly `(v_l(P)−2v_l(L))₊`, even at two. Use `(x+y+z−2)₊≤xyz` for numbers in `[0,1]`.

If all three half-supply laws can be the **same** (one fibre with `z³≡−1`), a miss requires `Ω(L)≥14`. Distinguish the `v_l(L)` slots at each l, choosing the indicated number uniformly among them. On the support of this law each slot is present half the time, and any three sets (with repetition) meet: otherwise (1) pays. Any two intersect in at least three slots. Indeed their intersection meets a random third set in at least one slot, on average half the intersection size; size two is impossible since one can take the first set again with positive probability. Similarly each set has size at least seven: the mean intersection with another is half its size, at least three, with equality at size six ruled out by the diagonal. Take expectations. This uses no covering of the residue group. It does not force such a law at any p.

## 2. Obstruction and quantifiers

**Theorem.** Fix an integer `K≥9`, `0<ε<1/8` and an integer `N≥1`. For arbitrarily large prime b there are infinitely many primes `p≡1 (840)` with ★ and least quadratic nonresidue b, having the following properties simultaneously. Look at `R≡3 (4)`, `1≤R≤K b`.

* All X,Y,S miss whenever `b | R(R+1)(p+R)(pR+1)`. The labels with `(p/R)=−1` are exactly `R=b d`, `1≤d≤K`, `d≡1 (4)`.
* At **each** `R=b d` with `1<d≤K`, `d≡9 (16)` (including 9), each moving row has `C=16L` with its own L. For every unit phase `z≡−1 mod b`, `z≠−1 mod R`, the full fibre `{D|L:4D≡z (R)}` has at least N members. **Uniformly in each fibre**, every prime power of L is used in full in exactly half the members and not at all in the others. Yet *any* positive ratio with

      w≡−1 (R),       rad B(w) | Z,       |v_p(w)|≤1

  costs `E(w)≥(1/8−ε) Ω(L)`. There is no cap on other prime exponents. The p restriction is automatic on Y. In particular this counts excess even if the construction changes the reserve, uses different phases, arbitrary length, cancellation, or no phase rule at all.

**Dyadic convention.** We choose `b≡7 (16)` and `p≡1 (16)`. Thus the second assertion includes every forced label with both rows balanced.

For example at `d=9` the two height-three phases `−1±3b` both have cube −1 and negative Jacobi sign, hence the corresponding labels have negative sign at p by reciprocity. This proves sharpness of the eighth by (1)–(2). For any prescribed odd `h>1`, choose `K≥h²` and the dyadic class `b≡−h^{-2} mod 16` instead to include `d=h²`; all the nonidentity corrections `a mod h` in §1 are then present at `g=b h`. The proof works with either dyadic choice; in the variant the second bullet applies to `d>1` in the corresponding class `d≡−1/b mod 16`, not necessarily to 9. We use that formulation below.

The strategy is to encode **all** those projected phases on the *same* inventory, with an incidence constraint on every signed product, then to realize that inventory even after splitting the last cofactor into its actual primes. The switch is adapted from [QUOTIENT §3](../z135/QUOTIENT.md) and [COSTS §6](../z135/COSTS.md); the prefix extension from COSTS §7. Here linked labels can also see a negative small prime in a moving budget, so simply imposing positive Jacobi signs off the selected labels would not suffice.

## 3. The balanced array at one forced label

Take a large prime `b≡7 (8)`, `b≡1 (3)`, and a class for p of order **six** modulo b, equal to 1 modulo d. Fix `R=b d`, `d>1` as in the balanced assertion. We describe the residues of factors of `L=C/16` in either row. The total must be `μ/16 mod R`. Allow a bounded list of **fixed columns**, each an entire power of a different small prime, bounded independently of b, coprime to R. All other columns will be odd prime slots except for one residual product. At first that product counts as one slot. All constants for this array, including the eventual exponent bound, are fixed *before* taking b sufficiently large.

Take n a large multiple of `12φ(d)`, `k=n/2`. Use one axis for every unit phase `z≡−1 mod b`, `z≠−1 mod R`. There are `φ(d)−1` axes. The columns are all tuples

    A=(A_z)_z,       A_z ⊂ {1,…,n},       |A_z|=k,

with the same number of copies of every tuple, enough that after assigning the fixed columns at least one free copy of each tuple remains. Denote the number of columns including copies by M. Prescribe column residues `x_A` (copies may differ) by

    ∏ x_A = μ/16,           ∏_{A:i∈A_z} x_A = z/4   for every z,i         (3)

in the unit group mod R. The second products are the **rows**. These prescriptions are consistent: on each axis the product of its n row targets equals the kth power of the total (`z^n=μ^k=1`, `4^n=16^k`). These are the only requirements, even after arbitrary fixed columns. Indeed swaps of a single index on a single axis, by multiplying one free column and dividing another by the same unit, adjust any pair of row targets inversely without changing the others or the total. First correct the total in one free column.

**Generic choice on b.** For any fixed exponent cutoff we can require that every monomial in the columns, p and 2, allowing also the prime factors of the fixed columns separately, with bounded integer exponents and value `−1 mod b`, has its exponents on the free columns of the form

    e(A)=u+∑_z ∑_{i∈A_z} t_{zi}                                     (4)

with integer coefficients, the same on copies. Indeed the integral column vectors `(1,(1_{i∈A_z})_{zi})` for the free copies span the lattice in which every axis sums to k times the first entry: take one vector and the index differences from swaps. This lattice has the basis of the first entry and all but the last coordinate on each axis (in coordinate projection). Thus a functional killing all integral relations between the columns factors through it, giving (4). Otherwise choose a relation with nonzero pairing v. Multiplying the free columns on b by a common unit raised to the respective relation entries preserves (3); under uniform assignments the probability of the indicated value is at most `|v|/(b−1)`. The finitely many exponent tests can be avoided simultaneously. Prescribe the other component modulo d independently by (3). Bounds here are uniform in b: tuple types and lists are fixed, and the relations depend only on the free positions.

Normalize (4) by subtracting an integer median on each axis and adjusting u. Its spread over all tuples is then `∑|t_{zi}|`, by taking the upper and lower halves. Write `T=∑ t_{zi}`. Extend e by (4) to the fixed columns. Suppose that a word `w≡−1 mod b` uses `p^j`, `|j|≤1` (j zero on Y), and arbitrary allowed exponents on 2 and the fixed odd primes. Put

    A₀ = w / (p^j ∏ x_A^{e(A)})

as an actual rational, using actual column integers in this expression. It involves only 2 and the fixed primes and takes values in a finite set: u and the normalized coefficients are bounded by the cutoff and the array dimensions. By (3),

    w ≡ A₀ · p^j μ^u · 2^{−4u−2T} · ∏_z z^{∑_i t_{zi}}    (R).         (5)

Modulo b each z is −1. Raising to the sixth power, positivity and the finite set force `A₀=2^{4u+2T}` **over the rationals** for sufficiently large b. In particular all fixed odd prime exponents are exactly those of the corresponding powers raised to e.

If e takes only values in `[-1,1]`, the spread is at most two and `|u|≤1` (choose all zeros within each axis, possible since `k≥2`). Hence `p^j μ^u` cannot equal −1 modulo b; to give `w≡−1` it must equal 1 and T must be odd. Then just one coefficient is `±1`, and the p factor is also 1 modulo d. Thus w reduces to a single `z^{±1}` modulo R, **not −1**. This rules out a payment. For the fibre itself use `w=4D` and the congruence only on b, **not** assuming a payment. Free entries are now 0 or 1. The single coefficient gives a row (`u=0`) or a complementary row (`u=1`, Y only). In both cases `4u+2T=2`, so `A₀=4`, and D uses exactly those columns, including the fixed ones. Conversely all rows qualify, and on Y complements have inverse phase. Rows and complements are distinct by the complete tuple list (`k≥2`). Thus each projected phase has n members on X, `2n` on Y, with half use at every column, even if a phase is its own inverse. This analysis for bounded words uses the residual product as one column; §6 ensures that splitting it cannot give another such test.

## 4. Counting the necessary overdraw

Under the uniform law on columns, each axis is independently a uniform k-subset. If (4) leaves `[-1,1]` anywhere, the proportion of columns outside is at least `1/8−o(1)` as `n→∞`, uniformly in the integer coefficients.

To see this, on each axis pair largest with smallest, second largest with second smallest, etc., retaining only unequal pairs. Write s for the total retained over all axes. If `s≥100`, the expected number of pairs with exactly one index selected exceeds `s/2`. Thus the probability that at least 16 split is at least `(s/2−15)/(s−15)`. Conditional on the counts selected in each pair, the split orientations are independent fair bits. On any 16 of them (fix the others), the probability of any given sum is at most `binom(16,8)/2^16`: orient each choice to increase the sum, so equal sums form an antichain, and count random maximal chains. Hence the probability of leaving the three allowed values is at least

    (35/85) (1−3 binom(16,8)/2^16) > 1/8.

Otherwise at most 198 coefficients are nonzero after normalization. If the spread is at least three, retain at most three coefficients of total absolute magnitude at least three, exposing all other nonzero positions. Of the patterns maximizing or minimizing the retained sum at least one leaves the interval. Its conditional probability is at least `(1/2−O(1/n))³` by sampling without replacement. For smaller spread expose the at most two nonzero positions according to any offending pattern. This proves the bound.

All but `O_K(1)` columns will be individual distinct primes of valuation one, and `Ω(L)=M+O_K(1)`. Choose n large so the loss above and the exceptional columns together cost less than ε. To test `E(w)<Ω(L)/8` we need exponents only up to, say, `4M` on any slot, including fixed prime powers and dyadic corrections. Indeed the sum of absolute exponents is at most `Ω(Z)+E(w)`. Use that finite cutoff (enlarged by 4 for `4D`) from the outset. By §3 every such word hitting −1 must leave the interval, so the count just proved forces `E(w)≥(1/8−ε) Ω(L)` as claimed. This is a lower bound for **all** such ratios, not just for products of three row members.

## 5. Selecting b and excluding the other linked rows

We arrange that in the interval through `K b` the **only** prime nonresidue at p is b. The order-six choice makes `−p,−1/p` the two primitive cube roots modulo b, and p a nonsquare there since `b≡7 (8)`. Thus in addition to the forced `R=b d`, the labels to be tested are `R≡−1 mod b` and

    R=r,     b | r²+r+1.                                              (6)

In (6) exactly one moving row has `b|C`. We call it the activated row. There are at most `4K` labels in all, hence at most `8K` moving rows. All through this proof label and shift ranges retain `R≡3 (4)`.

Fix `A=40K+100`. Take primes `Q<b≤2Q` with residues 1 modulo sufficiently high fixed powers of each odd prime up to A, and `b₀=7` or 15 modulo a sufficiently high fixed power of 2. Powers greater than `16K+1` suffice. There are `≫_K Q/log Q` such primes. We take p congruent to 1 modulo powers of all primes through A exceeding `4K Q+1`. Hence at each label the small part (primes through A) of either C is precisely that of `R+1`. For forced labels this is bounded independently of b, using `d+1` at odd primes and `b₀d+1` at two. In particular these give the fixed columns in §3 after dividing out 16 there.

**Static labels.** If `b∤R`, S misses by Jacobi signs. Indeed every odd prime l of `(R+1)/4` has `(l/R)=(−R/l)=1`, and a slot at two requires `R≡7 (8)`. For `R=b d` a hit needs a p-letter, since the two reduced terms otherwise sum to at most `(R+1)/4+1<R`. So there must be `a<c`, `4acu=bd+1` with positive integers, `b|a³−c³` (the ratio is `−p` or its inverse at b). If `u>Q^{1/4}`, take all `ac≪_K Q^{3/4}` and use the nonzero dividend. Otherwise take all `a≪_K √Q`, `u≤Q^{1/4}` and use `b|(4ua²)³−1`. This costs `Q^{3/4+o(1)}` possibilities for b by divisor bounds. Discard them.

**The activated rows.** After discarding `o(Q/log Q)` further b, every (6) satisfies

    r>Q^.99,    (r+1)_{≤A}≤Q^.01,    P⁺(r)>(log Q)^{3A},

where subscripts denote smooth parts, `P⁺` the largest prime divisor. Indeed each r costs boundedly many b. The second exception costs `O_K(Q^.99 (log Q)^A)` by counting multiples of the possible large smooth parts through `2KQ+1`. For the last, writing `Y=(log Q)^{3A}`, Rankin at `σ=1−1/(6A)` gives `≪_K Q^σ exp(O_A(Y^{1−σ}))` smooth r by the Euler product.

We can also exclude, for `1≤α,β≤Q^.03`,

    r | β b^j + α,        j=1,2.                                     (7)

For `j=1` put `s=(βb+α)/r≪Q^.04`; (6) would imply `b|α²+αs+s²`, impossible. For `j=2` both divisibilities together give

    β b²+α(r²+r+1)=m b r,     1≤m≪_K Q^.04.

Here `Δ=m²−4αβ>0` since `m>βb/r+αr/b`. Completing squares gives

    (Δr−2αβ)² − Δ(2βb−m r)² = 4αβ(Δ+αβ).

For fixed `α,β,m` this costs `Q^o(1)` solutions. For square Δ factor directly. Otherwise in the real quadratic maximal order the element on the left in norm form generates an ideal dividing the nonzero right side, with at most the square of its divisor count choices. Its embeddings are polynomially bounded above and inversely polynomially below; each ideal gives `O(log Q)` generators by the absolute golden-ratio lower bound for a real quadratic unit of absolute value greater than one (use its trace and norm). Thus (7) costs only `Q^{.10+o(1)}` discarded b. Fix a surviving b and either order-six class for p.

**Constant tail tests.** We will use one residual product V on each row. Here suppose all its primes have the same exponent in an attempted hit, so contribute `V^η`, `η∈{−1,0,1}`. For the activated row take `C/4=F b V` with F the small part of `C/4`, requiring b exactly once. A hit would require modulo r

    p^i b^j a ≡ −1,       |i|,|j|≤2,       a=w₀/(4F)^η,   B(w₀)|F.     (8)

Indeed eliminate V using `C≡μ`. Here `B(a)≤4F²≤Q^.03`, so `i=0` is impossible by size or (7), inverting if needed. For `i≠0` avoid (8) already modulo `P⁺(r)` in choosing p. At each such prime the additional restrictions across all rows exclude `O_K((log Q)^A)` classes: the exponents on the primes through A have `O_K(log Q)` choices each and each equation excludes at most two classes. This leaves ample square classes there.

On any remaining moving row with `b∤R` use `C/4=F V` with F the small part. The primes of F are Jacobi positive at R: for odd `l|C`, `(l/R)=(−R/l)=(p/l)` by reciprocity on either row, and at two use the supplement as above. The total `C/4` is positive in sign since `C≡μ` and `(p/R)=1`; hence so is V. There is no constant-tail hit. Finally for forced rows **not** using §3 (including `d=1`), again write `C/4=F V`. A constant-tail hit requires modulo b a bounded positive rational times `p^i` with `|i|≤2` to equal −1. Taking sixth powers forces that rational to be 1, impossible. These arguments leave only nonconstant exponents on the tails, treated next.

## 6. Actual primes in all slots

Here are details of the simultaneous realization, so no random-cofactor assumption is needed. We have `m≤8K` moving rows with forms `C_i=a_i p+c_i` (the subscript i here labels a row). Write `C_i=D_i V_i`, where `D_i` includes the entire small part, b once in activated rows only, and the prescribed primes below in array rows only. This `D_i` is a fixed divisor, not a phase representative. All prime factors of the residual `V_i` will exceed the pinned primes.

Choose a sufficiently small fixed `δ=δ(K)>0` for the sieve below. In §§3–4 take `n≥N` large enough allowing `⌈2/δ⌉` residual primes and the bounded fixed columns, then Q sufficiently large for all tests. For each array row assign the fixed prime powers, and choose residues by §3. Designate one free column as the residual V. Plant each other free column as a **distinct** prime in its prescribed unit class modulo R, using Dirichlet, above `10(K b+1)²`. The residual automatically has its prescribed residue by (3), since the entire product is correct modulo R.

Take a progression `p≡p₀ mod W` containing the following pins, where the primes of W are those through `10(K b+1)²`, the planted primes and one further prime `π≡3 mod 4` above all those primes. Use `p≡−1 mod π`; this provides ★ with `u=1`, `B=(p+1)/π`, `C=(π+1)/4` in `p=4uBC−u−B`. None of the moving forms vanishes there. At each planted prime require the intended form divisible exactly once by prescribing its value to equal that prime modulo its square. No other form, even among labels through `K b`, vanishes there, by the nonzero pair determinants of the affine forms. Use the small pins of §5; at b lift the order-six class modulo `b²` to keep every activated valuation one (only boundedly many exclusions). At the other primes q of W through `10(K b+1)²` choose square units for p avoiding the at most m roots of these m forms and the additional restrictions (8) if applicable. This is possible by §5 and `q>A`. Take W divisible by every label through `K b`, with powers high enough that every `V_i` is integral and a unit at every prime of W, with `a_i W/D_i` divisible by every prime of W. Thus the progression is reduced with the required signs through `K b`; by reciprocity b is indeed the least nonresidue, and the forced list is exact.

**Lower sieve.** Fix W and all pins before letting X tend to infinity (X is now a size parameter). For `X<p≤2X` on the progression, at least `≫_K U` primes have all tails squarefree with no prime factor `≤X^δ`, where

    U = X/(W (log X)^{m+1}) · (W/φ(W))^{m+1}.

Off W there are m distinct nonzero roots modulo each prime l, density `m/(l−1)` on prime inputs. Use the lower fundamental lemma at level `X^{1/4}` with δ small enough for all these dimensions. Mertens gives the displayed normalization, uniformly in W for sufficiently large X depending on W: the local ratios to `(1−1/l)^m` are `1+O_K(1/l²)`. For squarefree `d′≤X^{1/4}` prime to W the errors cost at most `m^{ω(d′)}` times the maximal prime-AP error modulo `W d′`. These distinct moduli allow Bombieri–Vinogradov with arbitrary logarithmic saving and Cauchy, using the trivial `O(X/d′)` bound and `∑ m^{2ω(d′)}/d′≪_K(log X)^{O_K(1)}`. Squares of primes above `X^δ` cost `O_W(X^{1−δ}+√X)` even over integers by the linear forms. Each surviving tail has at most `⌈2/δ⌉` primes.

**Excluding nonconstant exponents.** For any one tail V write `V=u l`, l its largest prime, u the product of the preceding ones. With u fixed there are `≪_K U/u` possibilities for l: in the progression parameter, `u|V` selects one class modulo u (all prime factors of its slope divide W). On that class the interval length is `X/(Wu)+O(1)`, at least a constant depending on W times `X^δ` when feasible. Upper-sieve l, p and the other `m−1` forms V to `X^η`, with `η≪_K δ` and level `X^{δ/3}`. All are units at primes of W. Off W below the cutoff the slopes are units since `P⁻(u)>X^δ` for `u>1`; the roots remain distinct by the determinants in W, with l taking the old V-root. Mertens gives the stated bound with constants depending only on K; the interval rounding error `O_K(X^{δ/3}(log X)^{O_K(1)})` is absorbed.

On array rows test `w≡−1 mod b` up to the §4 exponent cutoff, including `w=4D` for the fibre. On other rows test ordinary hit words modulo R. The total residue of V is fixed in each case by the pins (W includes R, and the removed factors are units at R). In a nonconstant test eliminate l by that total. At least one prime of u has an exponent differing from that of l. With all other residues and exponents fixed, this prime must lie in `Q^o(1)` classes: the nonzero difference is bounded independently of Q, and unit groups at odd prime powers are cyclic, giving at most `O_{K,N,ε}(1)^{ω(R)}` classes. The modulus is at least `Q^.99` (use §5 or `R≡−1 mod b` for the nonforced labels). Thus its harmonic sum on `[X^δ,X²]` costs `≪_K Q^{−.99+o(1)}` by Brun–Titchmarsh and partial summation; the other harmonic sums cost `O_K(1)` each. Here the modulus is fixed before X. The number of tests is `Q^o(1)`: all lengths, array sizes and exponents are bounded in terms of the fixed parameters, and on other rows the small parts offer at most `O_K((log Q)^A)` signed choices. Summing `U/u` excludes `o_{Q→∞}(U)` in the iterated range. For Q sufficiently large this leaves infinitely many p as asserted. In particular no nonconstant division of the last column adds even one extra projected row of the fibre. ∎

## 7. Every label in the prefix, conditionally

**Assume affine Dickson.** Keep all pins through the first part of §6. For every other label through `K b` take both moving forms. At each prime of W lift the progression to fix all valuations on these additional forms, retaining a digit beyond them: finitely many exact zeros can be avoided. Remove these fixed prime powers, and retain the original tails on the tested labels. Ask Dickson for p and **all** residual forms to be prime. They are integral affine with positive slopes and distinct roots (`0,−R,−1/R`); all are units at primes of W. Any other prime exceeds the number of forms and the slopes are units there. Thus they are admissible. For large such p a single residual prime gives §§3–5 directly.

At each additional label neither b nor the planted primes nor π divide either form. Hence all removed odd primes see p as a square. As in §5 all factors remaining in the budget from these powers are Jacobi positive at R. The total sign is positive, so the final prime has positive sign too. The p-letter and every S factor also have positive sign. Thus every budget there misses, proving the conditional extension. It does **not** exclude levels above `K b`.

**Screens and gap.** F1: A paid word needs the negative Jacobi sign, impossible at an odd unit square kept intact, by the reciprocity calculation in §5 (no claim against scaling). F2: the residue normalization `4D` and the dyadic cost use four; no common halving of the output, no assertion for 8 at 131 or 241. F3–4: primality and the single p-letter matter; no conclusion at 4545, and neither ★ nor López nor a fixed field is required at 409, 2521 or 3361. The separate ★ in §6 certifies solubility of the method counterexamples only. The estimates over varying primes serve only to construct those examples. At an arbitrary prescribed prime I do not know how to force an **integral** overlap at some moving label, or how to turn failure on all labels into a fresh paying level. Even a supply theorem giving all the individual projected phases in §2 and perfectly balanced marginal use would leave that problem.
