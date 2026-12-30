# BYPASS — the price of leaving two square numerators

## §0

Result: For **every** large prime least nonresidue ℓ, the entire prefix through **any** finite `T=T(ℓ)` can miss all reduced two-square completions of root product `≤ℓ^(1−ε)` and all linked completions of cap `≤c_ε√log₂ ℓ`. This holds on all three faces with one common digit on the large-prime tail; under Dickson it holds with **every actual factor separately**. At `ℓ≡3 (4)`, `p>ℓ²`, the static label ℓ always has reduced completions of root product `ℓ^(1+o(1))` or less.

Label: PROVED relative to elementary divisor estimates, Mertens, quadratic reciprocity, CRT and Dirichlet's theorem (§§1–5); CONDITIONAL on qualitative Dickson for finite admissible affine tuples where stated. Uses the methods of [z86 PAYMENT](../z86/PAYMENT.md) §§1–4 (including the cap dictionary) and [z111 BLIND](../z111/BLIND.md) §§1–3, not just their conclusions. No effective onset or priority claim. All logs natural, `log₂` iterated.

Scope: Ordinary primes. After ℓ, T, choose p arbitrarily large, **not** polynomially bounded in T. The prime examples already have ★ elsewhere. In particular no obstruction to an unrestricted low-debt solution, and no proof or disproof of ordinary ES.

Review: none.

Triage: BARRIER-SCOPED (prefixes of the three tests; profile obstruction).

STATUS delta: none.

|Screen|Check|
|---|---|
|F1 odd squares|An atom already fails on a unit square at its own period (§2). The upper construction requires an actual nonresidue. Not about scaled solutions at squares.|
|F2 numerator eight|The three remainders and the `4D` transfer of signs use four. The planted ★ need not have an even coefficient. No assertion for 8/131 or 8/241.|
|F3 composite zeros|The input prime supplies the face and sign rules. No prediction at 105,4545 or a composite ★ zero.|
|F4 restricted primes|The lower bounds are on selected soluble inputs, not every p. No restricted prediction at 409,2521 or 3361.|

**Approach and gap.** At fixed p take a rational approximation to the actual square root at a negative label. This bypasses the divisor selection for the *two residual square numerators*, not for an integral payment. Their product in root scale, not just the height of one of them, turns out to have a sharp power barrier on whole prefixes. The new lower-bound step is high-order distortion on the **exponent words themselves**, all periods at once; no replacement of the factors by their quadratic signs on the asserted menus. PAYMENT A gives `exp(ℓ^δ)` for fixed cap, B arbitrary cutoffs for small linked roots below exponent 1/9 (1/3 on most auxiliary primes). Here the small roots need not be linked at all. [z116 REMDESC](../z116/REMDESC.md) §22 tests even individual tail factors unconditionally, but only on forced levels of its shorter prefix. No average is used to infer a solution at one prescribed prime. All the arithmetic tests apply unchanged near squares.

## 1. Statement and transfer at the given prime

Let `p≡1 (8)` be prime. Use [PAYMENT](../z86/PAYMENT.md) §2's three faces. Fix one positive integer denominator x with `4/p−1/x=r/N>0` in lowest terms, `r<p`. Then `r≡3 (4)` and

|face|x|N|
|---|---|---|
|X (direct)|`K=(p+r)/4`|`pK`|
|S (static)|`pC`, `C=(r+1)/4`|`pC`|
|Y (inverse)|`pK`, `K=(pr+1)/4`|`K`|

Indeed if `p∤x` cancel nothing; otherwise write `x=pA` and test whether `p|4A−1`. In the table `p∤K C` when `r<p` and `p>3` (including `r+1<p` by parity).

**Theorem.** Fix `0<ε<1`. For every sufficiently large prime ℓ, put `H=⌊ℓ^(1−ε)⌋`, `E=⌊c_ε √log₂ ℓ⌋` with a sufficiently small positive constant. For **any** fixed integer `T≥ℓ`, take `M=10T²`. There are infinitely many `p>M`, `p≡1 mod 840`, of least quadratic nonresidue ℓ, with ★, simultaneously excluding at **every** `r≤T` on all three faces:

1. `r/N=h₀²/U+j₀²/V`, both fractions reduced, all four variables positive integers, `h₀ j₀≤H`;
2. linked cap E of [PAYMENT](../z86/PAYMENT.md) §1: `r/N=1/y+1/z`, y a positive integer, z positive rational, reduced denominator of z equal to `a²`, `(a,2p)=1`, `rad a|y`, every prime exponent of a at most E.

On X,Y this exclusion without further hypothesis is for the common-digit test below: **each** completion must fail that test. If the part of K above M is squarefree this requires different digits on at least two distinct primes above M. On S there is no restriction. Under Dickson one may exclude 1 and 2 **outright**, including X,Y, with K having just one prime above M, occurring once. This includes ordinary integral solutions (`h₀=j₀=1`).

Here are the exact necessary tests. In 1 put `t=(h₀,j₀)`, `h=h₀/t`, `j=j₀/t`. Reduction forces `t²|r` by clearing the fractions since t is coprime to UV. Put `m=r/t²≡3 (4)`. Write `U=g u, V=g v`, `(u,v)=1`. Then `uv|N` by reduction and `m g u v=N(h² v+j² u)`, so

    (hj,m)=1,      (h/j)² v/u = −1 mod m.                            (1)

Coprimality uses `(h,j)=1` and `uv|N`. The digits are the signed exponents of `v/u`. In 2 use `m=r`, `t=h=j=1` and the signed product `W=(my−N)/N` in place of `v/u`. Indeed `W≡−1 mod m`. A prime dividing `my−N` but not N would divide the denominator of z without dividing y. At `s^b∥N`, the digit is at least `−b`; if positive then `v_s(y)=b` and the digit is at most `b+2E`, by `z=Ny/(my−N)`. At p it cannot exceed b. The common-digit restriction on X,Y means that the digits on `s>M` in K are all `w v_s(K)` for **one** integer w with `|w|≤1+2E` (vacuous for an empty tail). In 1 simply `|w|≤1`. When K has only one such prime to exponent one this is automatic.

**Direct lift interface.** At direct k the [CHARGE](../z129/CHARGE.md) test with `x=G d b`, `u=d h`, `(h,b)=1`, credit `Gd`, debt h, reads `k|b+α d h²` with `α=1` (II) or p (I). This is (1) with `m=k`, square factor h, `j=t=1`, word `αd/b` supported in the allowed box on `p x`. The proof excludes **the word**, without requiring the resulting fractions reduced. Hence the Dickson clause forces the unrestricted minimum over both types and all credits to exceed H at every direct `k≤T` where a lift exists. Also let `n=(T₀+4G u²)/k`, `T₀=p/α`. With `λ=(b+α d h²)/k` one has `4Gdλ=1+n` and `nv=pλ+d h²` with `v=b` in II, or `4Gdλ=1+pn`, `nb=λ+d h²` in I. Thus the same exclusion holds for every lift with **complementary** `n≤T` by (1) on S or Y with word `d/(pλ)` or `d/λ`. No gcd change or previous move is required. There is no exclusion for both labels large.

## 2. A menu of atoms

Use a profinite unit P as variable. Fix `J=4+4E`. Take positive integers `t,h,j` with `t² h j≤H` and any `m≡3 mod 4`, `m>0`, `(m,hj)=1`. Write

    L=4^(−w) (h/j)² ∏_{s^b∥D} s^{z_s},
    |z_s|≤J b,      |w|,|i|≤J,      P^i L ≡ −1 mod m.                 (2)

All exponents are integers. Retain the following atoms, splitting into individual unit classes at the period n in the last column. Use only `(m,D)=1`.

|row|extra test|n|
|---|---|---|
|S|`D=(mt²+1)/4`, t odd|m|
|X|`P≡−mt² mod 4D`|`4D` for `i=0`, `4Dm` otherwise|
|Y|`Pmt²≡−1 mod 4D`|`4D` for `i=0`, `4Dm` otherwise|

In S we can use all of (2) even though only `w=0` is needed. There are no S atoms with `i=0`: every prime s of D has `(s/m)=1` by reciprocity from `−m≡1/t² mod 4s`, including 2 by the supplement. In X and Y, square P modulo `4D` also gives `(s/m)=1` for every prime of D. If `i≠0` require P square additionally modulo m. Now (2) is impossible by Jacobi at m. This proves exclusion of **all unit squares at the indicated period**, including X,Y with `i=0`, where P need not even be tested at m.

For X,Y let D be the part of K supported at primes through M. In (1) or its cap variant write the tail as `(K/D)^w`. Modulo m it is `(p/(4D))^w` or `(1/(4D))^w`, respectively. Collect the p exponent into i, and subtract `w b` from each digit on D to get (2), within the stated bounds. The extra test is automatic. This is the same elimination as PAYMENT (1), with a square ratio and possible cancellation of `t²`. There is no bound on D, even at small m. The use of a profile avoiding **every period** in §4 is material.

## 3. Harmonic moments for the enlarged alphabet

Write `N_n` for the number of indexed atoms at n, counting repetitions. Write `P⁺(1)=1`. For every fixed `a≥1` and `0<δ<1/10`, after decreasing `c_ε` sufficiently in terms of these two constants, we have uniformly for `V≥ℓ/2` large

    ∑_{P⁺(n)≤2V} N_n^a / n  ≪_{a,δ} H^a V^δ.                       (3)

Only finitely many a and δ will be requested. It suffices to treat a **fixed** `t,h,j,w,i` with an arbitrarily small exponent loss, since there are `O(J² H log(2H))` choices and we may sum norms. Here and below `H≤2V`.

First restrict to `n≤R`, `R≥2V`. We show for each fixed choice the bound

    V^η exp(exp(O_{a,η}(J²))) · (2 log(3R))^{exp(O_{a,η}(J²))}        (4)

for any fixed small `η>0`. Constants do not depend on V or R. We give details of the large costs in this bound. We use `τ(u)^b≤τ_{2^b}(u)` for integral b, by the prime-power convolution inequality (PAYMENT §2), hence harmonic moments through R at most `(1+log R)^{2^b}`. Also

    τ(u)^a ≤ u^{η/(C J²)} exp(exp(O_{a,η,C}(J²)))                  (5)

for each fixed C: absorb primes above `2^{C a J²/η}` in the power, bounding the local maximum at smaller primes by `O_{a,η,C}(J^{2a})`. We can round exponents up.

* On X,Y with `i≠0`, the factorization `n=4Dm` costs `≤τ(n)` choices. Digits cost at most `∏_{s^b∥D}(2Jb+1)≤τ(D)^{O(log(2J))}`. Unit roots cost at most `J^{ω(m)}` by cyclicity at odd prime powers. This gives (4) by divisor moments.
* On S the extra factor to control is `τ((mt²+1)/4)^{O_a(log(2J))}`. Up to `m≤2V` the ordinary bound `log τ(u)≪log(3u)/log₂(10u)` suffices, since `J=O(√log₂ V)`. For larger m sum on `X≤m<2X` with `X≥V`. The polynomial `mt²+1` is `≪X³` and has at most one root modulo any integer. Strip its bounded number of primes above X and group the rest into maximal consecutive blocks of product ≤X. Two consecutive blocks have joint product >X, so the number is absolutely bounded. Taking the largest divisor count gives, for the indicated exponent b,

      τ(mt²+1)^b ≪ 2^{O(b)} ∑_{d|mt²+1, d≤X} τ(d)^{O(b)}.

  Counting residues and summing harmonically gives (4), with the factor `J^{ω(m)}` separated by Cauchy.
* On X,Y with `i=0`, at fixed D and digits there are at most `τ(F)` choices of m, with F the sum of numerator and denominator of L in lowest terms. This is the essential tail, where m is **not** in the period. Raising to power a and summing over D costs at most

      ∑_{D≤R} τ(D)^{O_a(log(2J))}/D · ∑_{digits} τ(F)^a.

  Here the first factor absorbs the loss of taking the a-th power of the digit sum. Use the core split of PAYMENT §2: put in U all full prime powers with exponent ≥2 in D and all factors supported on `2hj`. Group the rest (distinct primes) by signed digit into `x_b`, `−J≤b≤J`. For given U, core digits and groups the rest of the digits are determined. Put `Z=max_{b≠0} x_b`. The neutral group does not enter F. If `Z≤max(2V,U)` then `F≤max(2V,U)^{O(J²)}`, since the groups contribute at most `O(J²)` total absolute exponent. Use (5) with C sufficiently large, costing `(2VU)^η` times the double exponential.

  Otherwise sum first over a maximizing nonneutral group `x_b∈[X,2X)`, on dyads with `2X>max(2V,U)`. Given all other groups and core digits, `F=A x_b^{|b|}+B` with positive coprime A,B and `(x_b,AB)=1`. Its size throughout the dyad is `(2X)^{O(J²)}`. On these units there are `≤(2J)^{ω(d)}` roots modulo any d (cyclicity for odd powers and the two cyclic factors at powers of 2; at primes dividing AB there are no unit roots). The same block argument as above now uses `O(J²)` blocks and costs

      τ(F)^{2a} ≤ exp(O_a(J²)) ∑_{d|F, d≤X} τ(d)^{O_a(J²)}.

  Count `O(X/d)` integers per root, use `(2J)^{ω(d)}≤τ(d)^{O(log(2J))}`, and remove the extra `τ(x_b)^{O_a(log(2J))}` by Cauchy. The harmonic cost per dyad is at most (4) without the V power. There are `O(J log(3R))` choices of group and dyad. All unused groups, including the neutral group, can be summed independently after discarding restrictions: at most `2J+1` harmonic moments through R of `τ(x)^{O_a(log(2J))}`, absorbed in (4).

  Finally the core sum, allowing `U^η` and the core digits, is bounded by the Euler product for `τ(U)^{O_a(log(2J))} U^{−1+η}` with exponents one permitted only at primes dividing `2hj`. For an explicit estimate put `B₀=2^{⌈O_a(log(2J))⌉}=J^{O_a(1)}` with the exponent large enough. Each full unrestricted factor is at most `(1−s^{−1+η})^{−B₀}`; with exponent one removed, at primes `s>(2B₀)^2` for which `s^{1−η}≥2B₀`, it is `1+O(B₀² s^{−2+2η})` by the binomial series. Thus its log cost, counting smaller primes trivially, is `J^{O_a(1)}(1+∑_{s|2hj} s^{−1+η}) ≪_{a,η} J^{O_a(1)}(1+log V)^η`, using `ω(2hj)≪log(3V)` and comparison with the first integers. This is `o(log V)` and can be absorbed by starting with smaller η.

This proves (4). To pass to smooth n use it first through `log R=(log V)^3`. The double exponential and the power of `log R` cost `V^{o(1)}` once `c_ε` is sufficiently small, since `exp(O_{a,η}(J²))≤(log V)^{1/4}` then. On `z<log n≤2z` with z doubling from `(log V)^3`, apply Cauchy with (4) at `2a` and the smooth harmonic tail `≪(log V)^{O(1)} exp(−z/log(2V))` by Rankin's trick at `1/log(2V)` and Mertens. This is summable with room to spare, proving (3).

## 4. Distortion with more than two copies

We give the change to [BLIND §3](../z111/BLIND.md). Let b be the integer part of `ℓ/2`. The new point is that the cost in (3) is **one H per copy**, whereas a common largest prime saves one full power for **each copy after the first**. Choose a fixed integer `a>4/ε`. At a history revealing whole prime coordinates successively, form a potential on ordered a-tuples of atoms with the **same** unrevealed largest prime q of their periods, `q>b`. Write their periods `q^{e_i} u_i`; put `d=[u₁,…,u_a]` (lcm). Discard incompatible prescriptions on d and any term contradicted by the history. Do not test compatibility on q. Give each remaining term weight

    ∏_{i=1}^a 8/φ(q^{e_i})  ·  ∏_{s^v∥d still unrevealed} 8/φ(s^v).

At empty history, for `V<q≤2V` the sum is

    ≪_a V^{−(a−1)} (log V)^{O_a(1)} ∑_{P⁺(n)≤2V} N_n^a τ(n)^{O_a(1)} / n.

Indeed use arithmetic-geometric mean on the multiplicities of the periods and sum all but the first period freely. Each free q-exponent costs `O(1/q)`. At `s<q` with `s^v∥u₁`, the lcm sum costs `O_a((1+v)^{a−1}/φ(s^v))`: the other exponents through v have `(v+1)^{a−1}` choices, and beyond v the extra cost decays geometrically up to a polynomial. At `s∤u₁` it costs `1+O_a(1/s)`. Use Mertens, absorb constants per prime into divisor powers, and note the first period determines q. By Cauchy, (3) at `2a` and the ordinary smooth harmonic divisor moments (Euler products), the bound is `≪ H^a V^{−(a−1)+1/5}`. The dyadic tail from b (using `V=ℓ/2` first) is `o(1)`.

Draw independent Haar square units through b, conditioning on `1 mod 840`. Their joint cost on any cylinder mod D is `≪8^{ω(D)}/φ(D)` with an absolute constant, since a local square subgroup has index at most four. The expected new potential is `o(1)`; all tests ending through b fail by §2. Choose a starting history with potential at most one. At the next prime q, write w′ for the sum of `1/φ(q^e)` over atoms ending there whose older tests hold. Their part of the potential is **exactly** `(8w′)^a`, so exclude at most `1/8` of the units. Among all later terms those involving q have expected new weight exactly one eighth their current total by Haar averaging, while the others are unchanged. Discard values increasing the former total (measure at most `1/8`). Thus at least `3/4` of the units can be taken at each step. These countable sums are measurable and the invariant persists forever. In particular one may independently require either Legendre sign at every prime beyond b, even adaptively. Choose squares below ℓ and nonsquares at ℓ. One can choose every coordinate avoiding all exact zeros of the affine tests `P+m t², P m t²+1`, since these exclude only countably many local points; in the start this holds almost surely.

**Actual primes.** Fix the resulting path through M to finite precision high enough to keep all valuations at primes through M of the two K's for each `r≤T` (and the desired signs). For each of these r's take D to be its full moving smooth part as in §2. Any hit of the indicated kind would give a true atom supported through M: its period divides `4Dm` or is m. The fixed precision can explicitly include all these periods. Take a new prime `f>M`, `f≡3 mod 4`, and impose `p≡−1 mod f`; this directly pays ★ since `p=4·1·((p+1)/f)·((f+1)/4)−1−(p+1)/f`. Dirichlet gives arbitrarily large primes in the progression, with least nonresidue ℓ by reciprocity. For the stronger version require all moving tails `K/D` prime as well. In the progression parameter these are integral affine forms of positive slope, distinct rational roots `−r,−1/r` and distinct from p's root. They are units at the fixed small primes, also at f since `3≤r<f`. At every other prime there are fewer forms than residues, with invertible slopes. Dickson thus applies and gives exactly the stronger conclusion in §1. ∎

## 5. Upper side at one prescribed prime

**Proposition.** Let q be any prime `3 mod 4` negative at our input p, with q growing and `p>q²`. At the static denominator `pC`, `C=(q+1)/4`, there is a reduced completion with root product `≤q^{1+o(1)}`, even with just one nonunit numerator. There is also one with **both roots >1**, coprime and both growing. At `q=ℓ≡3 mod 4` these are sharp in exponent for the worst-case static prefix of §1, even allowing arbitrary T. No cap linkage is required. The construction is uniform in p.

**Proof.** By reciprocity take `w²≡−p mod q`. Choose coprime positive h,j, both coprime to C, with `h≡±w j mod q` and `h j≤q^{1+o(1)}`. Put `D=(h²+p j²)/q`. Then

    4/p = 1/(p C) + h²/(p C D) + j²/(C D).

These are reduced since `(h,j)=1`, `q∤hj`, `p>h` and neither h nor j meets C. For `j=1` take `h=w+q n` using `q^{o(1)}` trials to avoid the primes of C: one forbidden class per prime. Separately, using the class `w/2 mod q` in this same sieve gives an `h′≤q^{1+o(1)}` coprime to C, and the direct II lift at `k=(p+4h′²)/q`, `G=d=1`, credit 1 and debt h′: `q x=pC+h′²` gives `(x,h′)=1`, and `k<p` for large q. No minimality is asserted.

For two growing roots use Dirichlet approximation to find positive `a,b≤2√q`, coprime, `a≡±w b mod q` (divide out the gcd); fix that sign. Solve

    b h−a j=δ q

with `δ=2` if a,b both odd, 1 otherwise. All solutions have the same slope modulo q except if both entries vanish. Take `1≤j≤b` initially, then increment `(h,j)` by `(a,b)`. For each odd prime s dividing C remove at most two classes of the increment, including none for an entry with zero step modulo s since the determinant is a unit. At 2 if `2|C` or `δ=2`, require both entries odd: this costs one class by the choice of δ. For any interval of `L=2·10^{ω(C)+1}` consecutive increments, inclusion-exclusion has error at most `3^{ω(C)+1}` against main term at least `L/3^{ω(C)+1}`; the same reasoning suffices for the one-entry choice. Use the interval starting at `⌈log q⌉`. Thus `j≤b q^{o(1)}<q` and `h≪(q/b) q^{o(1)}`. Neither vanishes modulo q, and their gcd divides δq, hence is 1. The product and growth assertions follow. ∎

The square coefficient buys a rational approximation at one label. Paying both roots is precisely what this construction does not achieve: `hj=1` would make the final two fractions units, and the adverse profiles already exclude a product saving by any fixed power. Neither changing which old denominator is retained nor switching to the inverse face evades the **conditional** prefix obstruction. Counts or iterative minima with both labels outside it are untouched.
