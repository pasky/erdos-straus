# BYPASS — the price of leaving two square numerators

## §0

Result: For **every** large prime least nonresidue ℓ, the entire prefix through **any** finite `T=T(ℓ)` can miss all reduced two-square completions of root product `≤ℓ^(1−ε)` and all linked completions of cap `≤c_ε√log₂ ℓ`. This holds on all three faces with one common digit on the large-prime tail; under Dickson it holds with **every actual factor separately**. At `ℓ≡3 (4)`, `p>ℓ²`, the static label ℓ always has reduced completions of root product `ℓ^(1+o(1))` or less.

Label: PROVED relative to elementary divisor estimates, Mertens, quadratic reciprocity, CRT and Dirichlet's theorem (§§1–5); CONDITIONAL on qualitative Dickson for finite admissible affine tuples where stated. Uses the methods of [z86 PAYMENT](../z86/PAYMENT.md) §§1–4 (including the cap dictionary) and [z111 BLIND](../z111/BLIND.md) §§1–3, not just their conclusions. No effective onset or priority claim. All logs natural, `log₂` iterated.

Scope: Ordinary primes. After ℓ, T, choose p arbitrarily large, **not** polynomially bounded in T. The prime examples already have ★ elsewhere. In particular no obstruction to an unrestricted low-debt solution, and no proof or disproof of ordinary ES.

Result (§§6–8, separate): At the **same** primes one can prescribe both the first seven-chart ET period f and the least positive rational height g of a negative HJ word of length at most three, `g>f` in the range of §7, for log-prime budget `≪_η(log f)^(4+η)+(log g)^(3+η)`. The tool is a multiscale minorant costing the **sum of mass times log period**, plus maximum log period times log of the number of events. This also answers the two-size question in [z79 WILD_ES §8](../z79/WILD_ES.md) in this range.

Label: §6 PROVED relative to the internal finite energy and local lemma inputs specified there; §§7–8 PROVED relative to §6, [z111 STEER](../z111/STEER.md) §§2–4 (incl. Elsholtz–Tao, Shiu, Pólya–Vinogradov, Landau–Page, smoothed explicit formula, Mertens, log-free density (7) there and fixed-AP PNT), [z110 FREE](../z110/FREE.md) §1, and also Gallagher (G) and Page–Landau as specified in §8 for arbitrary endpoint pairs. No Gallagher (G) needed for the simultaneous infinite sequence. No improvement of either power 1/4 or 1/3 separately. A chosen sequence of soluble primes, **not** a hit criterion for arbitrary p.

Review: none.

Triage: RECORD (proposed, internal joint bound only, §§6–8); BARRIER-SCOPED (§§1–5).

STATUS delta: in §1D seven-chart row retain z110's each fixed least nonresidue qualification. Add: “Simultaneously at primes `p≡1 (840)` one can force `H_ES>exp((log p)^κ)`, `J>exp((log p)^λ)` finite for any fixed `0<κ<1/4, 0<λ<1/3`, with arbitrary Legendre signs on `b<q≤c log p` after a sufficiently long square prefix (z133 `notes/z133/BYPASS.md` §§6–8, PROVED rel. §0 incl. z111 STEER transfer, no (G); exact two-endpoint prescriptions in §7's range rel. (G)).”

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

## 6. A multiscale minorant for the real-prime question

The all-period obstruction above relies on p chosen **after** the cutoff. Can one separate the costs of actual searches at several different scales of the very same p? First we make the ordered-square method pay **each event's own log period**. Notation here is independent of §§1–5.

Work in a finite product of independent uniform prime-adic digits on a fixed unit fibre; an initial string (possibly empty) may already be fixed at each prime. Use prefix cylinders E each prescribing one class mod `n_E≥2` (its absolute period), omitting contradicted tests. Put `l_E=log n_E≤L`, `L≥1`, `s_E` the number of primes with free digits used, `x_E=β^{s_E} Pr(E)` with `β>1`, `ρ=(3/4)log β≤1/4`. Assume no deterministic event and each prime has total incident x-weight at most ρ. Let F be the indicator of avoiding all N events, `δ=𝔼F`, and

    W=∑ x_E l_E.

**Lemma.** On the fibre there is a real linear combination B of cells using only the event primes, with `B≤F`, `𝔼(F−B)≤.01δ`, and each cell of modulus at most D where

    log D ≪ W + L log(2N+2).                                          (6)

In particular `𝔼|B|≤1.03 𝔼B`. Products with the original fixed fibre may also cost its modulus. No norm of the coefficients in this representation is claimed.

**Proof.** Use the local lemma as in [z79 WILD_ES §9.2](../z79/WILD_ES.md): for any deletion of atoms of total x-weight S, avoidance probability increases by a factor at most `exp(4S/3)`. Indeed in every subfamily the conditional probability of an atom given avoidance of any other atoms is `≤x_E`: in the induction first condition on non-neighbours (independent of E) and then pay `∏(1−x)^{−1}≤exp(4ρ s_E/3)=β^{s_E}` for neighbours. Here adjacency means sharing a free prime, and `x_E≤1/4`. This also gives `δ>0` and the deletion bound by multiplication.

Order events by **nondecreasing** `l_E`. At event A put `l=l_A`, and on the additional cylinder A let G be avoidance of all earlier events. Its orthogonal independent-digit components `G_U` are defined on the still free digits there, with `m_U=∏_q q^{1+max U_q}` using absolute digit indices starting at zero, omitting empty prime factors. We claim the relative energy bound

    ∑_U 2^{log(m_U)/(2l)} ‖G_U‖²₂  ≤  δ β^{s_A} exp(C W/l)           (7)

with an absolute constant C. Merely applying the bound 1 in [POINTWISE_OMEGA11](../../POINTWISE_OMEGA11.md) Lemma 1.1 would restore the cost `L∑ x_E`.

Here are the precise imported steps. In that proof put `λ_q=2^{log q/(2l)}`; use digit increments `b_i=λ_q^{i+1}−λ_q^i`, except at the **first** remaining free digit where the increment is `λ_q^{i+1}−1`. For any outcome z under the extra conditioning, form the hypergraph of supports on free digits of the true earlier events. A remaining edge E has weight `w_E=∏_{i∈E}(1+b_i)≤2^{l_E/l}≤2`: after the initial increment each factor is at most `λ_q²`, since `λ_q^{v_q(n_E)}≤√2` at each used prime. By the filtration calculation in OMEGA11 Lemma 1.1 up to `G′_F≤𝔼 Q`, then the **matching** bound of [POINTWISE_OMEGA10](../../POINTWISE_OMEGA10.md) Thm 3.4, the left hand side of (7) is at most

    𝔼_{z|A} ∏_{E∈𝒟(z)} (w_E−1)

for **any** disjoint matching of these true events, chosen after seeing z. Specifically the filtration bounds the energy by the expectation of the sum of squared alternating cover counts weighted by the products of the b's, using at most one tail per prime before adding the other nonnegative summands. Thm 3.4 applies pointwise to this sum, with weights `1+b_i`; there is no global choice of a matching required. These steps allow repeated or empty edges, as well as primes whose first free digit has changed on A.

Take a maximal prime-disjoint matching of true earlier events among just those using no free prime of A. These are untouched by conditioning. For a fixed possible matching 𝒟, all its events must hold, and all earlier events disjoint in primes from 𝒟 and A must fail. These requirements on the matching and its exterior are independent, also on A. The latter avoidance has unconditional probability at most

    δ exp(4W/(3l)) β^{s_A + ∑_{E∈𝒟}s_E},

by deleting A and the later events (cost `≤W/l` by ordering) and the earlier neighbours including the matching. No conditional probability estimate on an earlier neighbour **of** A was assumed. Since `w_E−1≤l_E/l` by convexity, summing over the matchings costs in addition at most

    ∏_E (1+x_E l_E/l) ≤ exp(W/l).

This proves (7). The argument does not drop the avoidance factor δ when conditioning.

Finally for the ith indicator `I_i` truncate its corresponding G on that cylinder to `log m_U≤τ=C′(W+L log(2N+2))` (empty family trivial). Extend the truncation `u_i` by ignoring digits fixed on the cylinder. By (7), for sufficiently large absolute C′ its squared conditional error **times the probability of the cylinder** is at most `.01δ/(N+1)^3`, since `Pr(A)β^{s_A}=x_A≤1/4`. Use the ordered-square expression of [H4_NOT_POLYLOG](../../H4_NOT_POLYLOG.md) Lemma 5,

    B=1−∑_i I_i (1−∑_{j<i} I_j u_j)².

At the first true event the subtracted term is one, so `B≤F`; later subtractions are squares of sums of earlier errors on their cylinders. Cauchy and summation cost at most `N²` times the sum over j of `Pr(I_j=1)` times the conditional squared error, proving the mean estimate. Each component is a combination of cells mod `m_U`, so the resulting log level is at most `3L+2τ`. ∎

## 7. Prescribing two different search minima

Write `H_ES(p)` for the least period in **any** of the seven Elsholtz–Tao charts of [z78 WILD_ES §6](../z78/WILD_ES.md), using their actual periods and both orientations. Write `J(p)` for the least `max(U,V)` over positive integers U,V with `p∤V`, `a≡U/V mod p`, `1≤a<p`, `(a/p)=−1`, and HJ length of `p/a` at most three ([z110 FREE §1](../z110/FREE.md), ceiling divisions). `A_min(p)` is the least such a with length exactly three, all digits at least two ([z79 WILD_ES §9](../z79/WILD_ES.md)). Empty minima are infinite. These are three different definitions, in particular `J≤A_min`. In §7 the function J is not §2's alphabet parameter. No lower bound on *arbitrary* ES grammars is meant.

**Theorem.** Fix `0<η<1`. For any sufficiently large primes

    f≡−1 mod 24,   g≡7 mod 8,   f<g,   L=log f,   L<M=log g≤L²,
    R = L^{4+η} + M^{3+η},

there is a prime `p≡1 mod 840` with

    H_ES(p)=f,          J(p)=A_min(p)=g,          log p ≍_η R.        (8)

One may prescribe **arbitrary** Legendre signs `(q/p)` at primes `b<q≤R`, with squares through b, for any sufficiently large fixed absolute b. The bound for every pair uses (G) as in §8. Without (G) all these conclusions hold for an unbounded sequence with `M≍L^{(4+η)/(3+η)}`. In particular for any fixed `0<κ<1/4, 0<λ<1/3` a single infinite sequence achieves `H_ES>exp((log p)^κ)`, `J>exp((log p)^λ)` finite, with arbitrary prescribed signs through `c log p` after the square prefix, for some constant `c=c(κ,λ)>0`. Take η sufficiently small and use (8).

**Significance.** This is the two-size question posed in z79 WILD_ES §8, with a restricted choice of residue classes for the endpoints and the stronger **rational** height on the HJ side. The individual powers are the old ones, not improved; the earlier every-fixed-least-nonresidue clause down to 11 of FREE is **not** asserted jointly here. At `M≈L^(4/3)` the single-width budget based on `M` times the sum of the two mass bounds would be `L^(13/3+o(1))`, not `L^(4+o(1))`. A terminal digit `p≡−1 (f)` as in STEER would itself give `J≤f` by a negative length-two word. Checking `STATUS.md` §1D and the cited notes and searching the repository I found no previous simultaneous statement at these exponents; no external priority inference.

**Endpoints and their interference.** Prescribe

    p≡−2/3 mod f,               p≡−2 mod g.                         (9)

At f use the II2 chart `a=2, c=3, d=(f+1)/24`, `f=4acd−1`, `p≡−4a²d mod f`. Concretely `B=(pc+a)/f` gives `4aBcd=pc+a+B`; thus `aBd,pacd,pBcd` are actual denominators. At g use `u=2, t=(g+1)/2, v=(p+2)/g`; `p=tuv−u−v`, `p/g=[v,t,u]` in the HJ convention. For `p>2g²` the word is interior, and `(g/p)=(−2/g)=−1`. This gives the upper bounds; the payment at f is not being read as a short HJ word.

Forbid all the ET atoms of period n below f and the following two lists of unit atoms, retaining only residues negative in Jacobi symbol at the odd part of n:

    D:   2≤n<g,     p≡−u mod n,    u|n+1;
    P:   n=xy≥2,    p≡−x−y mod n,  1≤x,y<g,  (x,y)=1.

They exclude every competing positive fraction of height `<g`: this is [FREE §1](../z110/FREE.md) with the actual separate cutoffs. Namely reduce the fraction. A unit denominator or numerator gives D using the HJ recursion (inversion reverses the word); otherwise `(V,U)` is a record of the lattice `y≡ax mod p`, since `UV<p` and a distinct dominating point would give an impossible determinant. The records are precisely the HJ rays between the axes. Thus this must be the sole internal record of a length-three word, `p=Va−U`, `a=tU−1`, giving P. Reciprocity at `p≡1 (8)` gives the sign at the odd part since `(a/p)=(UV/p)`. None of the tested periods is divisible by g, **including P**, even though its periods can exceed g. The use of four to decode negative HJ words does not give an 8-decoder; the two upper bounds in (8) already use actual positive integer data for four or an HJ expansion, with no transfer to 131 or 241. No near-square or composite extrapolation is being made.

Some HJ periods are divisible by f, but the **total unconditioned harmonic mass** of those compatible with (9) is `≪ M²/f²`. In D, `u≡2/3`, `(n+1)/u≡3/2 mod f`, so both variables lie in classes with least positive representative `≫f`; sum their reciprocal weights up to g using `1/n≤2/(n+1)`. In P one variable is divisible by f, the other `2/3 mod f`; use the same estimate, allowing both orientations. This second factor of `1/f` is essential for fixing the f-digit. There is no assumption of independence between ET and HJ solutions.

**Finite illustration only (EVIDENCE).** `f=23,g=31,p=5806081` gives the two equalities by the same tests. Replay: test p by trial division through 2410. It is 1 mod 840 and satisfies (9); the even ET periods below f (`4,8,12,16,20`) see a unit square, the odd ones `n=4acd−1<23` have no `(a,c,d)` with `n|p+4a²d` (loop over `acd≤5`). For D loop `2≤n<31`, `u|n+1`; for P loop `1≤x,y<31`, `(x,y)=1`, `n=xy>1`. Keep negative n by `n^((p−1)/2)≡−1 mod p`: no indicated congruence. This does not check the asymptotic sieve.

## 8. Transfer on the same fibre

Here are details of the selection and prime transfer for (8). They identify the changes needed to [STEER §§2–4](../z111/STEER.md); using its headline result with an extra digit of measure `1/(f−1)` would not be justified.

**Mass inputs.** For either family count the indexed unit atoms with period n by `N_n`. Use size t equal to L on ET, `2M` on D,P. The bounds needed are

    ∑_{n≤exp t} N_n/n ≪ t^d (log t)^C,        d=3 (ET), d=2 (D,P),
    ∑_{n≤exp t} N_n^a/n ≪_a t^{O_a(1)}         (a≥1 fixed).            (10)

ET uses [z78 WILD_ES §6.2](../z78/WILD_ES.md) with its stated inputs including ET Prop. 1.4 and the twisted root mean. For D,P use `N_n≤τ(n+1)+τ(n)` and harmonic divisor moments. Both infinite menus have these bounds under arbitrary truncation, and no atom contains a unit square (ET Prop. 1.6 as used in z78 §6; D,P by the sign filter).

Take `β=1+1/log M`, `ρ=(3/4)log β`, `Y=M^K` with a sufficiently large fixed K. Draw full coordinates through Y from the safe law of [BLIND §§2–3](../z111/BLIND.md) for the union using (10), as in STEER §2. Explicitly start through b with square units and `1 mod 840`, conditioned on initial potential at most one (probability ≥1/2 in those classes for b sufficiently large). Continue by drawing uniformly on the good branches of the prescribed sign, available with ambient measure ≥1/4; beyond R ignore the signs. This applies also to the full D and P lists without the final cutoffs. The law avoids every atom supported through Y. On any modulus d supported there the probability of a specified unit class is

    ≪ 8^{ω(d)} / φ(d).                                               (11)

The constant includes the absolute 840 conditioning. We use `Y>R` and `Y<f` eventually. On the prime f itself fix (9) only to the **first** digit. At g the pin (9) is disjoint from all tested moduli.

**Projection bounds.** For every atom E of modulus n (including f-multiples) put

    Z_E=β^{ω(n)}/φ(n) · ∏_{q^v∥n, q≤Y} ∑_{i=0}^v φ(q^i) [chosen class agrees with E mod q^i].

For any number of fixed digits at each prime through Y (initial segments of the chosen path), before the pins (9) `Z_E` bounds the weight `x_E` in §6 on the **uniform** fibre, since the current depth clipped at v is one of the summands. For f-multiples delete incompatible atoms, and use `(f−1) Z_E` as envelope on the rest. Write `Z′_E` for the resulting envelopes. This handles arbitrarily deep f-powers. Let `n_Y` be the Y-smooth part. For either list of (10) the f-free contribution satisfies, for fixed arbitrarily small `σ>0`,

    𝔼 ∑ Z′_E (1+log n_Y) ≪_{K,σ} t^{d+σ}.                            (12)

Indeed (11) gives the harmonic weight multiplier

    V_n=β^{ω(n)} (n/φ(n)) (1+log n_Y) ∏_{q^v∥n, q≤Y} (1+8v).

Its fixed positive moments in harmonic measure through `exp t` are `≤t^{1+o(1)}`: use `n/φ(n)≪log(3t)` by Mertens, `1+log n_Y≪(log Y)τ(n_Y)`, then Euler products. The primes through Y cost `(log Y)^{O(1)}` at a fixed moment and those above Y have first prime coefficient `1+O(1/log M)`. Here `log M≤2 log L`. Apply Hölder to `N_n^{1−a} N_n^a V_n` with exponents `1/(1−a),2/a,2/a` for sufficiently small fixed `a>0`, using (10). For compatible f-multiples use the same argument with `a=1/4` and replace the first sum of (10) by `O(M²/f²)` from §7. Even after multiplying by `f−1` their entire expected envelope with this weight is `≪ M^{O(1)}/√f=o(ρ²)`. Thus **every** load contribution from these terms together can be made `≤ρ/2` at once, including at the f-tail.

For f-free terms one also has

    𝔼 ∑_{q>Y} (∑_{E:q|n_E, f∤n_E} Z_E)² ≪_K M^{C₀}/Y,               (13)

with `C₀` independent of K, as in STEER §3 (5). To check this, at two moduli n,m expand the two products in the envelopes and apply (11) to compatible lcm digits. With `V_n` as above, the cost is `≪V_n V_m (n_Y,m_Y)/(nm)`; on each shared prime, two prescribed depths cost at most an extra `q^{min(i,j)}`. For fixed `q>Y` and `q|n`, `∑_{m≤exp(2M), q|m}(n_Y,m_Y)/m≪M τ(n)/q` by expanding the gcd into totients. Use `2ab≤a²+b²` on `N_n V_n,N_m V_m`, `ω(n)≪M` and (10) with Cauchy. This proves (13).

Take `K>C₀+10`, increasing it also past 10. Markov gives one path with (12)'s bounds simultaneously up to constants, f-part at most `ρ/2`, and all loads above Y bounded by ρ. Start a uniform fibre with both pins in (9) and the first digits through R (modulo 8 at 2). Whenever a prime through Y has load `>ρ`, fix its next digit along that path. As in STEER every new `log q` is chargeable to `ρ^{−1} log q` times the envelopes of its incident events. The process terminates; no event can become deterministic true, by the safe path for f-free terms, and by the `<1` total envelope otherwise. The final fixed modulus Q has `log Q≪_η R`: the preload costs `O(R)` by Chebyshev, the added digits cost `O_η(ρ^{−1}(L^{3+σ}+M^{2+σ}))` by (12), and `σ<η`. The §6 mass satisfies

    W ≪_η L^{4+σ} + M^{3+σ} ≪_η R.

Use §6 with maximum log period `2M` and `log(2N+2)≪M` by (10), giving `log D≪_η R`. The weight estimate, not the mere availability of a sparse profile, is what puts the two searches on one prime budget.

**Prime selection.** Append `p≡1 mod r₀` at a prime `exp R<r₀<2exp R` by Bertrand. This affects no event. Put `Q′=Q r₀`, `Z=Q′D`; then `log Z≍_η R`. We recall the exact interfaces of [z79 WILD_ES §§8,9.3](../z79/WILD_ES.md) and STEER §4. Extend B by zero off the fixed fibre in the full unit group of the lcm of all cell and fixed moduli. Its mean is `μ/φ(Q′)`, `μ=𝔼B>0` on the fibre. Its Fourier coefficients have absolute values at most `1.03μ/φ(Q′)`. Only conductors through Z occur, since each summand depends on a cell of combined modulus at most Z; each primitive inducer occurs at most once in the group. Primes above Z are units of this lcm. Use the lcm including every event modulus, so the positive value at a prime entails (8)'s arithmetic conditions. All event moduli are at most `g²<exp R`, so this does not change `log(lcm)≪Z` or the primitive conductor bound.

* **Subsequence.** On unbounded clean scales U the input of STEER §4 (equivalently [z120 RECIPROCITY §3 (3)](../z120/RECIPROCITY.md)) gives, for fixed sufficiently large A, `X=U^A` and a nonnegative smooth bump on `(1,2)` of integral I, the sum over primitive characters of conductor through U of the absolute errors of the smoothed prime-log sums from `[principal] I X` less than `I X/5`. This is relative to their zero-free, explicit-formula and log-free density inputs. Choose L and M through the primes f,g in their fixed progressions with `L∼(c₀ log U)^{1/(4+η)}`, `M∼(c₀ log U)^{1/(3+η)}` by fixed-AP PNT. For sufficiently small fixed `c₀` we have `Z≤U`. The coefficient bound gives a positive sum and `X<p<2X`, as required. No information at every scale is inferred.
* **Every endpoint pair.** Use (G0),(G1) with their qualifications in [H4_NOT_POLYLOG §5 Lemma 7b](../../H4_NOT_POLYLOG.md), as in z79 §9.3. We detail the interface because some f-digits might still be free. Any primitive real character whose conductor divides `Q′` has relative coefficient ±1. Otherwise an odd first digit in its conductor is free (odd part squarefree and `8|Q′`). Remove events touching that prime. Remaining avoidance F′ is orthogonal to the character. Given `F′=1`, the probability of a removed event is at most its x-weight by the local lemma; their total is at most ρ. Hence the relative coefficient on B has magnitude at most `(.01+ρ/(1−ρ))/.99<1/4` eventually. This is unchanged for a conductor using only a free prime in no event, and applies to the actual Fourier support. With `X=Z^A`, fixed A sufficiently large, z79 §9.3's (G) argument now applies: relative primitive error `<1/100` without an exceptional zero, `<min(1,w)/100` in its presence, `w=(1−β₁)log X` at that zero. The normalised exceptional main term is `≥1−e^{−w}/β₁ ≫min(1,w)` for a fixed character (constant at least 1/3 for large X), or `>1/2` for a free one. The imprimitive correction `O(Z³)` in these units is absorbed using `1−β₁≫1/(√Q′ log²(2Q′))` in the fixed case by Page–Landau. Thus some `p≤X` works, and `p>r₀`. This uses the saving on **both** error terms in (G1), not just an error of constant relative size.

This completes (8). ∎
