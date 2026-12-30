# BYPASS — the price of leaving two square numerators

## §0

Result (§§1–5): For each `0<ε<1`, every sufficiently large prime ℓ and every finite `T≥ℓ`, infinitely many primes `p≡1 (840)` have least nonresidue ℓ and ★, yet throughout `r≤T` miss every reduced two-square completion of root product `≤ℓ^(1−ε)` and every linked completion of cap `≤c_ε√log₂ ℓ` on S, and on X,Y with one common digit on the large-prime tail. Under Dickson the exclusion extends to **every actual factor separately**. At `ℓ≡3 (4)`, `p>ℓ²`, the static label ℓ always has reduced completions of root product `ℓ^(1+o(1))` or less.

Label: PROVED (sketch-level in §3, detailed cross-review of its uniform moment bound still owed) relative to elementary divisor estimates, Mertens, quadratic reciprocity, CRT, Dirichlet's theorem and the methods of [z86 PAYMENT](../z86/PAYMENT.md) §§1–4 (including the cap dictionary) and [z111 BLIND](../z111/BLIND.md) §§1–3; CONDITIONAL on qualitative Dickson for finite admissible affine tuples where stated. No effective onset or priority claim. All logs natural, `log₂` iterated.

Scope: Ordinary primes. After ℓ, T, choose p arbitrarily large, **not** polynomially bounded in T. The prime examples already have ★ elsewhere. In particular no obstruction to an unrestricted low-debt solution, and no proof or disproof of ordinary ES.

Result (§§6–8, separate): At a single prime p, prescribe the first seven-chart ET period f and least positive rational height g of a negative HJ word of length at most three, with `log p≍_η L^(4+η)+M^(3+η)` for `0<η<1`, `L=log f`, `M=log g`. This answers [z79 WILD_ES §8](../z79/WILD_ES.md)'s two-size question relative to (G) for sufficiently large primes `f≡−1 (24)`, `g≡7 (8)`, `L<M≤L²`. Without (G) the conclusion is for an unbounded balanced subsequence with `M≍L^{(4+η)/(3+η)}`, not prescribed pairs. The multiscale minorant costs the **sum of mass times log period**, plus maximum log period times log of the number of events.

Label: §6 PROVED relative to [POINTWISE_OMEGA10](../../POINTWISE_OMEGA10.md) Lemma 3.1 and Thm 3.4, [POINTWISE_OMEGA11](../../POINTWISE_OMEGA11.md) Lemma 1.1, [H4_NOT_POLYLOG](../../H4_NOT_POLYLOG.md) Lemma 5 (ordered squares) and the β-weighted local lemma of [POINTWISE_OMEGA13](../../POINTWISE_OMEGA13.md) Lemma 1.1 / [z79 WILD_ES](../z79/WILD_ES.md) §9.2. §§7–8 PROVED relative to §6, [z111 BLIND](../z111/BLIND.md) §§2–3, [z78 WILD_ES](../z78/WILD_ES.md) §6.2 mass bounds, z79 WILD_ES §§8–9.3 transfer interfaces, [z111 STEER](../z111/STEER.md) §§2–4 (incl. Elsholtz–Tao, Shiu, Pólya–Vinogradov, Landau–Page, smoothed explicit formula, Mertens, log-free density (7) there and fixed-AP PNT) and [z110 FREE](../z110/FREE.md) §1. Every-pair clause additionally PROVED rel. classical Gallagher (G) as formulated in H4_NOT_POLYLOG §5 Lemma 7b and Page–Landau. §7 finite illustration EVIDENCE.

Scope (§§6–8): Two specified search heights at selected soluble primes `p≡1 (840)`, `f<g`, `L<M≤L²`. Neither 1/4 nor 1/3 is improved separately. Not all grammars, not every p, no ES decision.

Result (§§9–10): At the same primes as (8) with a longer initial square prescription, every split (14), including every ordinary direct lift of either type, has `P log⁴(2n)>(log f)^{4−γ}` at **each** of its periods, P the product of the two unpaid roots. Only on a balanced subsequence with `M≍L^{(4+η)/(3+η)}` and `log p≍(log f)^{4+η}` do we assert the two-large-prime condition of §10 for every small split in its range. Label: PROVED relative to §§1–4 (atom construction and distortion only, including the §3 sketch at fixed J), §§6–8, elementary divisor estimates, Pólya–Vinogradov, Chebyshev and Mertens. The §9 every-pair refinement inherits (G) and Page–Landau. No (G) required for the balanced subsequence. No Dickson input here.

Review: Internal hostile cross-lab, all five Opus verdicts ACCEPT-WITH-FIXES. Corrections and the new author replay script below have not been independently re-reviewed.

* [A](../../data/z133/xreview/REVIEW_BYPASS_OPUS.md) `82ab79e69` on `6b0d72e65`: §§1–2 and §5, lift, ★ and Dickson interfaces by hand; §4 potential checked, §3 at sketch level **only** (no full uniform tail or ε–δ audit). Toy checks include 20,692 reduced pairs, 397 capped completions, 36,636 X/Y pairs and eight §5 constructions.
* [B](../../data/z133/xreview/REVIEW_BYPASS_OPUSB.md) `f0a84e62e`, [C](../../data/z133/xreview/REVIEW_BYPASS_OPUSC.md) `414d1a6db`, [D](../../data/z133/xreview/REVIEW_BYPASS_OPUSD.md) `091519405` on `aab78687d`: §§6–8, including line-by-line matching, arithmetic and budget checks; (13) compared with STEER and prime inputs checked at interface level, not re-derived. No fresh proof audit of the z78 mass inputs or BLIND safe law. All independently enumerated §7's example: B through period 23 and `U,V<40`, C at periods below 23 plus the witness and `U,V≤31`, D through period 40 and `U,V≤60` (also identified the forced g hit). B also checked the intermediate matching inequality on 300 digit systems and the D/P encoding on 400 prime cases. No §§1–5 audit by B–D; §§6–8 do not depend on §3.
* [E](../../data/z133/xreview/REVIEW_BYPASS_OPUSE.md) `f1d41af4e` on `2157ecdd1`: §§9–10 line by line, including (16), (17), the changed selection and §10 counting; assumed §§1–8 beyond interfaces. Replays include (14) at 25 primes, S signs, 19,284 root tests, the planted payment and sample masses. No audit of asymptotic-scale instances or external priority.

Triage: RECORD (proposed, internal joint bound only, §§6–8); BARRIER-SCOPED (§§1–5,9–10).

STATUS delta: compress **into** §1D's existing seven-chart row, preserving FREE's separate fixed-least-nonresidue clause: “Jointly at infinitely many `p≡1 (840)`, `exp((log p)^κ)<H_ES=f<∞` and `exp((log p)^λ)<J=A_min=g<∞` for fixed `0<κ<1/4, 0<λ<1/3`, arbitrary signs on `b<q≤c log p` after a square prefix (z133 `notes/z133/BYPASS.md` §§6–8, PROVED rel. §0 incl. STEER, no (G); prescribed pairs in §7's range rel. (G)). The single-width budget reached limiting pairs `(1/4,1/4)` or `(2/9,1/3)`, not the joint corner.” No delta from §§1–5,9–10.

|Screen|Check|
|---|---|
|F1 odd squares|An atom already fails on a unit square at its own period (§2). The upper construction requires an actual nonresidue. Not about scaled solutions at squares.|
|F2 numerator eight|The three remainders and the `4D` transfer of signs use four. The planted ★ need not have an even coefficient. No assertion for 8/131 or 8/241.|
|F3 composite zeros|The input prime supplies the face and sign rules. No prediction at 105,4545 or a composite ★ zero.|
|F4 restricted primes|The lower bounds are on selected soluble inputs, not every p. No restricted prediction at 409,2521 or 3361.|
|§§9–10, F1–4|Selected soluble primes with a square prefix and the §7 pins. No prediction for a prescribed prime, composite, numerator eight or a restricted zero.|

**Approach and gap.** At fixed p take a rational approximation to the actual square root at a negative label. This bypasses the divisor selection for the *two residual square numerators*, not for an integral payment. Their product in root scale, not just the height of one of them, turns out to have a sharp power barrier on whole prefixes. The new lower-bound step is high-order distortion on the **exponent words themselves**, all periods at once; no replacement of the factors by their quadratic signs on the asserted menus. PAYMENT A gives `exp(ℓ^δ)` for fixed cap, B arbitrary cutoffs for small linked roots below exponent 1/9 (1/3 on most auxiliary primes). Here the small roots need not be linked at all. [z116 REMDESC](../z116/REMDESC.md) §22 tests even individual tail factors unconditionally, but only on forced levels of its shorter prefix. No average is used to infer a solution at one prescribed prime. All the arithmetic tests apply unchanged near squares.

## 1. Statement and transfer at the given prime

Let `p≡1 (8)` be prime. Use [PAYMENT](../z86/PAYMENT.md) §2's three faces. Fix one positive integer denominator x with `4/p−1/x=r/N>0` in lowest terms, `r<p`. Then `r≡3 (4)` and

|face|x|N|
|---|---|---|
|X (direct)|`K=(p+r)/4`|`pK`|
|S (static)|`pC`, `C=(r+1)/4`|`pC`|
|Y (inverse)|`pK`, `K=(pr+1)/4`|`K`|

Indeed if `p∤x` cancel nothing; otherwise write `x=pA` and test whether `p|4A−1`. In the table `p∤K C` when `r<p` and `p>3` (including `r+1<p` by parity).

**Theorem.** Fix `0<ε<1`. For every sufficiently large prime ℓ, put `H=⌊ℓ^(1−ε)⌋`, `E=⌊c_ε √log₂ ℓ⌋` with a sufficiently small positive constant. For **any** fixed integer `T≥ℓ`, take `M=10T²` (any cutoff `M≥T` suffices: the periods' m-parts are then supported through M and there are fewer than M forms below). There are infinitely many `p>M`, `p≡1 mod 840`, of least quadratic nonresidue ℓ, with ★, simultaneously excluding at **every** `r≤T` on all three faces:

1. `r/N=h₀²/U+j₀²/V`, both fractions reduced, all four variables positive integers, `h₀ j₀≤H`;
2. linked cap E of [PAYMENT](../z86/PAYMENT.md) §1: `r/N=1/y+1/z`, y a positive integer, z positive rational, reduced denominator of z equal to `a²`, `(a,2p)=1`, `rad a|y`, every prime exponent of a at most E.

On X,Y this exclusion without further hypothesis is for the common-digit test below: **each** completion must fail that test. If the part of K above M is squarefree this requires different digits on at least two distinct primes above M; no such squarefreeness is asserted unconditionally. On S there is no restriction. Under Dickson one may exclude 1 and 2 **outright**, including X,Y, with K having just one prime above M, occurring once. This includes ordinary integral solutions (`h₀=j₀=1`).

Here are the exact necessary tests. In 1 put `t=(h₀,j₀)`, `h=h₀/t`, `j=j₀/t`. Reduction forces `t²|r` by clearing the fractions since t is coprime to UV. Put `m=r/t²≡3 (4)`. Write `U=g u, V=g v`, `(u,v)=1`. Then `uv|N` by reduction and `m g u v=N(h² v+j² u)`, so

    (hj,m)=1,      (h/j)² v/u = −1 mod m.                            (1)

Coprimality uses `(h,j)=1` and `uv|N`. The digits are the signed exponents of `v/u`. In 2 use `m=r`, `t=h=j=1` and the signed product `W=(my−N)/N` in place of `v/u`. Indeed `W≡−1 mod m`. A prime dividing `my−N` but not N would divide the denominator of z without dividing y. At `s^b∥N`, the digit is at least `−b`; if positive then `v_s(y)=b` and the digit is at most `b+2E`, by `z=Ny/(my−N)`. At p it cannot exceed b. The common-digit restriction on X,Y means that the digits on `s>M` in K are all `w v_s(K)` for **one** integer w with `|w|≤1+2E` (vacuous for an empty tail). In 1 simply `|w|≤1`. When K has only one such prime to exponent one this is automatic.

**Direct lift interface.** At direct k the [CHARGE](../z129/CHARGE.md) test with `x=G d b`, `u=d h`, `(h,b)=1`, credit `Gd`, debt h, reads `k|b+α d h²` with `α=1` (II) or p (I). This is (1) with `m=k`, square factor h, `j=t=1`, word `αd/b` supported in the allowed box on `p x`. The proof excludes **the word**, without requiring the resulting fractions reduced. Hence the Dickson clause forces the unrestricted minimum over both types and all credits to exceed H at every direct `k≤T` where a lift exists. Also let `n=(T₀+4G u²)/k`, `T₀=p/α`. With `λ=(b+α d h²)/k` one has `4Gdλ=1+n` and `nv=pλ+d h²` with `v=b` in II, or `4Gdλ=1+pn`, `nb=λ+d h²` in I. Thus for lifts with **complementary** `n≤T`, (1) excludes Type II unconditionally on S, with word `d/(pλ)` and `C=Gdλ≤(T+1)/4`. It excludes Type I on Y, with word `d/λ`, subject to Dickson or the common-digit restriction on the tail of `K=(pn+1)/4`. No gcd change or previous move is required. There is no exclusion for both labels large.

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

On Y only `i=0` is needed: `p∤N` and the elimination uses `4K≡1 mod m`. The `i≠0` Y atoms in this table and §3 are a harmless enlargement. In S we can use all of (2) even though only `w=0` is needed. There are no S atoms with `i=0`: every prime s of D has `(s/m)=1` by reciprocity from `−m≡1/t² mod 4s`, including 2 by the supplement. In X and Y, square P modulo `4D` also gives `(s/m)=1` for every prime of D. If `i≠0` require P square additionally modulo m. Now (2) is impossible by Jacobi at m. This proves exclusion of **all unit squares at the indicated period**, including X,Y with `i=0`, where P need not even be tested at m.

For X,Y let D be the part of K supported at primes through M. In (1) or its cap variant write the tail as `(K/D)^w`. Modulo m it is `(p/(4D))^w` or `(1/(4D))^w`, respectively. Collect the p exponent into i, and subtract `w b` from each digit on D to get (2), within the stated bounds. The extra test is automatic. This is the same elimination as PAYMENT (1), with a square ratio and possible cancellation of `t²`. There is no bound on D, even at small m. The use of a profile avoiding **every period** in §4 is material.

## 3. Harmonic moments for the enlarged alphabet (proof sketch; see §0)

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

We give the change to [BLIND §3](../z111/BLIND.md). Let `b₀=⌊ℓ/2⌋`. The new point is that the cost in (3) is **one H per copy**, whereas a common largest prime saves one full power for **each copy after the first**. Choose a fixed integer `a>4/ε`. At a history revealing whole prime coordinates successively, form a potential on ordered a-tuples of atoms with the **same** unrevealed largest prime q of their periods, `q>b₀`. Write their periods `q^{e_i} u_i`; put `d=[u₁,…,u_a]` (lcm). Discard incompatible prescriptions on d and any term contradicted by the history. Do not test compatibility on q. Give each remaining term weight

    ∏_{i=1}^a 8/φ(q^{e_i})  ·  ∏_{s^v∥d still unrevealed} 8/φ(s^v).

At empty history, for `V<q≤2V` the sum is

    ≪_a V^{−(a−1)} (log V)^{O_a(1)} ∑_{P⁺(n)≤2V} N_n^a τ(n)^{O_a(1)} / n.

Indeed use arithmetic-geometric mean on the multiplicities of the periods and sum all but the first period freely. Each free q-exponent costs `O(1/q)`. At `s<q` with `s^v∥u₁`, the lcm sum costs `O_a((1+v)^{a−1}/φ(s^v))`: the other exponents through v have `(v+1)^{a−1}` choices, and beyond v the extra cost decays geometrically up to a polynomial. At `s∤u₁` it costs `1+O_a(1/s)`. Use Mertens, absorb constants per prime into divisor powers, and note the first period determines q. By Cauchy, (3) at `2a` and the ordinary smooth harmonic divisor moments (Euler products), the bound is `≪ H^a V^{−(a−1)+1/5}`. The dyadic tail from b₀ (using `V=ℓ/2` first) is `o(1)`.

Draw independent Haar square units through b₀, conditioning on `1 mod 840`. Their joint cost on any cylinder mod D is `≪8^{ω(D)}/φ(D)` with an absolute constant: the conditioned subgroup has index six at 7 and at most four elsewhere. The expected new potential is `o(1)`; all tests ending through b₀ fail by §2. Choose a starting history with potential at most one. At the next prime q, write w′ for the sum of `1/φ(q^e)` over atoms ending there whose older tests hold. Their part of the potential is **exactly** `(8w′)^a`, so exclude at most `1/8` of the units. Among all later terms those involving q have expected new weight exactly one eighth their current total by Haar averaging, while the others are unchanged. Discard values increasing the former total (measure at most `1/8`). Thus at least `3/4` of the units can be taken at each step. These countable sums are measurable and the invariant persists forever. In particular one may independently require either Legendre sign at every prime beyond b₀, even adaptively. Choose squares below ℓ and nonsquares at ℓ. One can choose every coordinate avoiding all exact zeros of the affine tests `P+m t², P m t²+1`, since these exclude only countably many local points; in the start this holds almost surely.

**Actual primes.** Fix the resulting path through M to finite precision high enough to keep all valuations at primes through M of the two K's for each `r≤T` (and the desired signs). For each of these r's take D to be its full moving smooth part as in §2. Any hit of the indicated kind would give a true atom supported through M: its period divides `4Dm` or is m. The fixed precision can explicitly include all these periods. Take a new prime `f>M`, `f≡3 mod 4`, and impose `p≡−1 mod f`; this directly pays ★ since `p=4·1·((p+1)/f)·((f+1)/4)−1−(p+1)/f`. Dirichlet gives arbitrarily large primes in the progression, with least nonresidue ℓ by reciprocity. Writing `A=(p+1)/f`, `C=(f+1)/4`, the planted denominators `AC,pC,pAC` have X label `1+A>T`, S label `f>M` and third remainder numerator `p+A>p` for sufficiently large p, all outside the obstruction. For the stronger version require all moving tails `K/D` prime as well. In the progression parameter these are integral affine forms of positive slope, distinct rational roots `−r,−1/r` and distinct from p's root. They are units at the fixed small primes, also at f since `3≤r<f`. At every other prime there are fewer forms than residues, with invertible slopes. Dickson thus applies and gives exactly the stronger conclusion in §1. ∎

## 5. Upper side at one prescribed prime

**Proposition.** Let q be any prime `3 mod 4` negative at our input p, with q growing and `p>q²`. At the static denominator `pC`, `C=(q+1)/4`, there is a reduced completion with root product `≤q^{1+o(1)}`, even with just one nonunit numerator. There is also one with **both roots >1**, coprime and both growing. At `q=ℓ≡3 mod 4` these are sharp in exponent for the worst-case static prefix of §1, even allowing arbitrary T. No cap linkage is required. The construction is uniform in p.

**Proof.** By reciprocity take `w²≡−p mod q`. Choose coprime positive h,j, both coprime to C, with `h≡±w j mod q` and `h j≤q^{1+o(1)}`. Put `D₅=(h²+p j²)/q`. Then

    4/p = 1/(p C) + h²/(p C D₅) + j²/(C D₅).

These are reduced since `(h,j)=1`, `q∤hj`, `p>h` and neither h nor j meets C. For `j=1` take `h=w+q n` using `q^{o(1)}` trials to avoid the primes of C: one forbidden class per prime. Separately, using the class `w/2 mod q` in this same sieve gives an `h′≤q^{1+o(1)}` coprime to C, and the direct II lift at `k=(p+4h′²)/q`, `G=d=1`, credit 1 and debt h′: `q x=pC+h′²` gives `(x,h′)=1`, and `k<p` for large q. No minimality is asserted.

For two growing roots use Dirichlet approximation to find positive `a,b≤2√q`, coprime, `a≡±w b mod q` (divide out the gcd); fix that sign. Solve

    b h−a j=δ q

with `δ=2` if a,b both odd, 1 otherwise. All solutions have the same slope modulo q except if both entries vanish. Take `1≤j≤b` initially, then increment `(h,j)` by `(a,b)`. For each odd prime s dividing C remove at most two classes of the increment, including none for an entry with zero step modulo s since the determinant is a unit. At 2 if `2|C` or `δ=2`, require both entries odd: this costs one class by the choice of δ. For any interval of `L=2·10^{ω(C)+1}` consecutive increments, inclusion-exclusion has error at most `3^{ω(C)+1}` against main term at least `L/3^{ω(C)+1}`; the same reasoning suffices for the one-entry choice. Use the interval starting at `⌈log q⌉`. Thus `j≤b q^{o(1)}<q` and `h≪(q/b) q^{o(1)}`. Neither vanishes modulo q, and their gcd divides δq, hence is 1. The product and growth assertions follow. ∎

The square coefficient buys a rational approximation at one label. Paying both roots is precisely what this construction does not achieve: `hj=1` would make the final two fractions units, and the adverse profiles already exclude a product saving by any fixed power. Neither changing which old denominator is retained nor switching to the inverse face evades the **conditional** prefix obstruction. Counts or iterative minima with both labels outside it are untouched.

## 6. A multiscale minorant (standalone lemma)

The all-period obstruction above relies on p chosen **after** the cutoff. Can one separate the costs of actual searches at several different scales of the very same p? First we make the ordered-square method pay **each event's own log period**. Notation here is independent of §§1–5.

Work in a finite product of independent uniform prime-adic digits on a fixed unit fibre; an initial string (possibly empty) may already be fixed at each prime. Use prefix cylinders E each prescribing one class mod `n_E≥2` (its absolute period), omitting contradicted tests. Put `l_E=log n_E≤L_*`, `L_*≥1`, `s_E` the number of primes with free digits used, `x_E=β^{s_E} Pr(E)` with `β>1`, `ρ=(3/4)log β≤1/4`. Assume no deterministic event and each prime has total incident x-weight at most ρ. Let F be the indicator of avoiding all N events, `δ=𝔼F`, and

    W=∑ x_E l_E.

**Lemma.** On the fibre there is a real linear combination B of cells using only the event primes, with `B≤F`, `𝔼(F−B)≤.01δ`, and each cell of modulus at most D where

    log D ≪ W + L_* log(2N+2).                                        (6)

In particular `𝔼|B|≤1.03 𝔼B`. Products with the original fixed fibre may also cost its modulus. No norm of the coefficients in this representation is claimed.

**Proof.** Use the local lemma as in [z79 WILD_ES §9.2](../z79/WILD_ES.md): for any deletion of atoms of total x-weight S, avoidance probability increases by a factor at most `exp(4S/3)`. Indeed in every subfamily the conditional probability of an atom E given avoidance of any other atoms is `≤x_E`: in the induction first condition on non-neighbours (independent of E) and then pay `∏(1−x)^{−1}≤exp(4ρ s_E/3)=β^{s_E}` for neighbours. Here adjacency means sharing a free prime, and `x_E≤1/4`. This also gives `δ>0` and the deletion bound by multiplication.

Order events by **nondecreasing** `l_E` (break ties arbitrarily). At event A put `l=l_A`, and on the additional cylinder A let G be avoidance of all earlier events. Its orthogonal independent-digit components `G_U` are defined on the still free digits there, with `m_U=∏_q q^{1+max U_q}` using absolute digit indices starting at zero, omitting empty prime factors. We claim the relative energy bound

    ∑_U 2^{log(m_U)/(2l)} ‖G_U‖²₂  ≤  δ β^{s_A} exp(C W/l)           (7)

with `C=7/3`. The norms in (7) are on the fibre conditioned on A; unconditional probabilities here are on the original fixed fibre. Merely applying the bound 1 in [POINTWISE_OMEGA11](../../POINTWISE_OMEGA11.md) Lemma 1.1 would restore the cost `L_*∑ x_E`.

Here are the precise imported steps. In that proof put `λ_q=2^{log q/(2l)}`; use digit increments `b_i=λ_q^{i+1}−λ_q^i`, except at the **first** remaining free digit where the increment is `λ_q^{i+1}−1`. For any outcome z under the extra conditioning, form the hypergraph of supports on free digits of the true earlier events. A remaining edge E has weight `w_E=∏_{i∈E}(1+b_i)≤2^{l_E/l}≤2`: after the initial increment each factor is at most `λ_q²`, since `λ_q^{v_q(n_E)}≤√2` at each used prime. By the filtration calculation in OMEGA11 Lemma 1.1 up to `G′_F≤𝔼 Q`, then the **matching** bound of [POINTWISE_OMEGA10](../../POINTWISE_OMEGA10.md) Thm 3.4, the left hand side of (7) is at most

    𝔼_{z|A} ∏_{E∈𝒟(z)} (w_E−1)

for **any** disjoint matching of these true events, chosen after seeing z. Specifically the filtration bounds the energy by the expectation of the sum of squared alternating cover counts weighted by the products of the b's, using at most one tail per prime before adding the other nonnegative summands. Thm 3.4 applies pointwise to this sum, with weights `1+b_i`; there is no global choice of a matching required. In its notation, omitting each digit i from the random set P independently with probability `1/(1+b_i)` gives independent events `E∩P=∅` on the matching, each of probability `1/w_E`. The averaging step (OMEGA10 Lemmas 3.2–3.3) is

    Q = 𝔼_P Θ² ≤ ∏_{E∈𝒟} [(1−1/w_E)+(w_E−1)²/w_E] = ∏_{E∈𝒟}(w_E−1).

These steps allow repeated or empty edges, as well as primes whose first free digit has changed on A.

By a fixed greedy rule take a maximal prime-disjoint matching of true earlier events among just those using no free prime of A (possibly empty, with product one). These are untouched by conditioning. For a fixed possible matching 𝒟, all its events must hold, and all earlier events disjoint in primes from 𝒟 and A must fail. These requirements on the matching and its exterior are independent, also on A. The latter avoidance has unconditional probability at most

    δ exp(4W/(3l)) β^{s_A + ∑_{E∈𝒟}s_E},

by deleting A and the later events (cost `≤W/l` by ordering) and the earlier neighbours including the matching. No conditional probability estimate on an earlier neighbour **of** A was assumed. Since `w_E−1≤l_E/l` by convexity, summing over the matchings costs in addition at most

    ∏_E (1+x_E l_E/l) ≤ exp(W/l).

This proves (7). The argument does not drop the avoidance factor δ when conditioning.

Finally for the ith indicator `I_i` truncate its corresponding G on that cylinder to `log m_U≤τ=C′(W+L_* log(2N+2))` (empty family trivial). Extend the truncation `u_i` by ignoring digits fixed on the cylinder. By (7), for sufficiently large absolute C′ its squared conditional error **times the probability of the cylinder** is at most `.01δ/(N+1)^3`, since `Pr(A)β^{s_A}=x_A≤1/4`. Use the ordered-square expression of [H4_NOT_POLYLOG](../../H4_NOT_POLYLOG.md) Lemma 5,

    B=1−∑_i I_i (1−∑_{j<i} I_j u_j)².

At the first true event the subtracted term is one, so `B≤F`; later subtractions are squares of sums of earlier errors on their cylinders. Cauchy and summation cost at most `N²` times the sum over j of `Pr(I_j=1)` times the conditional squared error, proving the mean estimate. Each component is a combination of cells mod `m_U`, so the resulting log level is at most `3L_*+2τ`. ∎

## 7. Prescribing two different search minima

Write `H_ES(p)` for the least period in **any** of the seven Elsholtz–Tao charts of [z78 WILD_ES §6](../z78/WILD_ES.md), using their actual periods and both orientations. Write `J(p)` for the least `max(U,V)` over positive integers U,V with `p∤V`, `a≡U/V mod p`, `1≤a<p`, `(a/p)=−1`, and HJ length of `p/a` at most three ([z110 FREE §1](../z110/FREE.md), ceiling divisions). `A_min(p)` is the least such a with length exactly three, all digits at least two ([z79 WILD_ES §9](../z79/WILD_ES.md)). Empty minima are infinite. These are three different definitions, in particular `J≤A_min`. In §7 the function J is not §2's alphabet parameter. No lower bound on *arbitrary* ES grammars is meant.

**Theorem.** Fix `0<η<1`. **(a) Prescribed endpoints, relative to (G) and Page–Landau.** For any sufficiently large primes

    f≡−1 mod 24,   g≡7 mod 8,   f<g,   L=log f,   L<M=log g≤L²,
    R = L^{4+η} + M^{3+η},

there is a prime `p≡1 mod 840` with

    H_ES(p)=f,          J(p)=A_min(p)=g,          log p ≍_η R.        (8)

One may prescribe **arbitrary** Legendre signs `(q/p)` at primes `b<q≤R`, with squares through b, for any sufficiently large fixed absolute b. The constants in `log p≍_η R` are uniform in the sign prescription.

**(b) Balanced subsequence, without (G).** All these conclusions, including uniformity in the signs, hold for an unbounded sequence of pairs (not prescribed) with `M≍L^{(4+η)/(3+η)}`. In particular for any fixed `0<κ<1/4, 0<λ<1/3` a single infinite sequence achieves `H_ES>exp((log p)^κ)`, `J>exp((log p)^λ)` finite, with arbitrary prescribed signs through `c log p` after the square prefix, for some constant `c=c(κ,λ)>0`. Take η sufficiently small and use (8).

**Significance.** This answers the two-size question posed in z79 WILD_ES §8 relative to (G) in one order `f<g`, `L<M≤L²`, with the endpoint classes above and the stronger **rational** height on the HJ side. The individual powers are the old ones, not improved; the earlier every-fixed-least-nonresidue clause down to 11 of FREE is **not** asserted jointly here. At `M≈L^(4/3)` the single-width budget based on `M` times the sum of the two mass bounds would be `L^(13/3+o(1))`, not `L^(4+o(1))`. A terminal digit `p≡−1 (f)` as in STEER would itself give `J≤f` by a negative length-two word. Checking `STATUS.md` §1D and the cited notes and searching the repository I found no previous simultaneous statement at these exponents; no external priority inference.

**Endpoints and their interference.** Prescribe

    p≡−2/3 mod f,               p≡−2 mod g.                         (9)

At f use the II2 chart `a=2, c=3, d=(f+1)/24`, `f=4acd−1`, `p≡−4a²d mod f`. Concretely `B=(pc+a)/f` gives `4aBcd=pc+a+B`; thus `aBd,pacd,pBcd` are actual denominators. At g use `u=2, t=(g+1)/2, v=(p+2)/g`; `p=tuv−u−v`, `p/g=[v,t,u]` in the HJ convention. For `p>2g²` the word is interior, and `(g/p)=(−2/g)=−1`. This gives the upper bounds; the payment at f is not being read as a short HJ word. Conversely the g pin always activates II2 at `(a,c,d)=(2,1,(g+1)/8)`, since `−4a²d≡−2 mod g`. Thus `H_ES≤g` automatically; this construction does not address `A_min<H_ES`.

Forbid all the ET atoms of period n below f and the following two lists of unit atoms, retaining only residues negative in Jacobi symbol at the odd part of n:

    D:   2≤n<g,     p≡−u mod n,    u|n+1;
    P:   n=xy≥2,    p≡−x−y mod n,  1≤x,y<g,  (x,y)=1.

They exclude every competing positive fraction of height `<g`: this is [FREE §1](../z110/FREE.md) with the actual separate cutoffs. Namely reduce the fraction. A unit denominator or numerator gives D using the HJ recursion (inversion reverses the word); otherwise `(V,U)` is a record of the lattice `y≡ax mod p`, since `UV<p` and a distinct dominating point would give an impossible determinant. The records are precisely the HJ rays between the axes. Thus this must be the sole internal record of a length-three word, `p=Va−U`, `a=tU−1`, giving P. Reciprocity at `p≡1 (8)` gives the sign at the odd part since `(a/p)=(UV/p)`. None of the tested periods is divisible by g, **including P**, even though its periods can exceed g. The use of four to decode negative HJ words does not give an 8-decoder; the two upper bounds in (8) already use actual positive integer data for four or an HJ expansion, with no transfer to 131 or 241. No near-square or composite extrapolation is being made.

Some HJ periods are divisible by f, but the **total unconditioned harmonic mass** of those compatible with (9) is `≪ M²/f²`. In D, `u≡2/3`, `(n+1)/u≡3/2 mod f`, so both variables lie in classes with least positive representative `≫f`; sum their reciprocal weights up to g using `1/n≤2/(n+1)`. In P one variable is divisible by f, the other `2/3 mod f`; use the same estimate, allowing both orientations. This second factor of `1/f` is essential for fixing the f-digit. There is no assumption of independence between ET and HJ solutions.

**Finite illustration only (EVIDENCE).** `f=23,g=31,p=5806081` gives `H_ES=23`, `J=A_min=31`, with `p/31=[187293,16,2]`. [Replay script](../../scripts/z133_bypass.py) and [output](../../data/z133/BYPASS/replay.txt): trial division and pins; all seven ET charts through 31; no negative D/P hits with the separate cutoffs; independent enumeration of coprime `U,V≤31` by Euler's criterion and at most three ceiling divisions. This does not check the asymptotic sieve. From the repository root:

```sh
set -eu
scratch=$(mktemp -d)
script=$PWD/scripts/z133_bypass.py
(cd "$scratch"; ulimit -v 850000; timeout 90 uv run --offline --no-project python -B "$script" > replay.txt)
diff -u data/z133/BYPASS/replay.txt "$scratch/replay.txt"
```

## 8. Transfer on the same fibre

Here are details of the selection and prime transfer for (8). They identify the changes needed to [STEER §§2–4](../z111/STEER.md); using its headline result with an extra digit of measure `1/(f−1)` would not be justified.

**Mass inputs.** For either family count the indexed unit atoms with period n by `N_n`. Use size t equal to L on ET, `2M` on D,P. The bounds needed are

    ∑_{n≤exp t} N_n/n ≪ t^d (log t)^C,        d=3 (ET), d=2 (D,P),
    ∑_{n≤exp t} N_n^a/n ≪_a t^{O_a(1)}         (a≥1 fixed).            (10)

ET uses [z78 WILD_ES §6.2](../z78/WILD_ES.md) with its stated inputs including ET Prop. 1.4 and the twisted root mean. For D,P use `N_n≤τ(n+1)+τ(n)` and harmonic divisor moments. Both infinite menus have these bounds under arbitrary truncation, and no atom contains a unit square (ET Prop. 1.6 as used in z78 §6; D,P by the sign filter).

Take `β=1+1/log M`, `ρ=(3/4)log β`, `Y=M^K` with a sufficiently large fixed K. Draw full coordinates through Y from the safe law of [BLIND §§2–3](../z111/BLIND.md) for the union using (10), as in STEER §2. Explicitly start through b with square units and `1 mod 840`, conditioned on initial potential at most one (probability ≥1/2 in those classes for b sufficiently large). Continue by drawing uniformly on the good branches of the prescribed sign, available with ambient measure ≥1/4; beyond R ignore the signs. The law avoids every listed atom supported through Y. On any modulus d supported there the probability of a specified unit class is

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

Take `K>C₀+10`, increasing it also past 10. Markov gives one path with (12)'s bounds simultaneously up to constants, the **total envelope** of f-multiples at most `ρ/2`, and the **f-free** envelope load at each `q>Y` at most `ρ/2` by (13) (`M^{C₀}/Y=o(ρ²)`). Thus their combined load at every such prime is at most ρ on every projection. Start a uniform fibre with both pins in (9) and the first digits through R (modulo 8 at 2). Whenever a prime through Y has **total** load `>ρ` (including f-multiples), fix its next digit along that path. As in STEER every new `log q` is chargeable to `ρ^{−1} log q` times the envelopes of its incident events. The process terminates; no event can become deterministic true, by the safe path for f-free terms, and by the `<1` total envelope otherwise. The final fixed modulus Q has `log Q≪_η R`: the preload costs `O(R)` by Chebyshev, the added digits cost `O_η(ρ^{−1}(L^{3+σ}+M^{2+σ}))` by (12), and `σ<η`. The §6 mass satisfies

    W ≪_η L^{4+σ} + M^{3+σ} ≪_η R.

Use §6 with maximum log period bound `L_*=2M` and `log(2N+2)≪M` since `N≪f^{O(1)}+g³` by (10), giving `log D≪_η R`. The weight estimate, not the mere availability of a sparse profile, is what puts the two searches on one prime budget.

**Prime selection.** Append `p≡1 mod r₀` at a prime `exp R<r₀<2exp R` by Bertrand. This affects no event. Put `Q′=Q r₀`, `Z=Q′D`; then `log Z≍_η R`. We recall the exact interfaces of [z79 WILD_ES §§8,9.3](../z79/WILD_ES.md) and STEER §4. Extend B by zero off the fixed fibre in the full unit group of the lcm of all cell and fixed moduli. Its mean is `μ/φ(Q′)`, `μ=𝔼B>0` on the fibre. Its Fourier coefficients have absolute values at most `1.03μ/φ(Q′)`. Only conductors through Z occur, since each summand depends on a cell of combined modulus at most Z; each primitive inducer occurs at most once in the group. Primes above Z are units of this lcm. Use the lcm including every event modulus, so the positive value at a prime entails (8)'s arithmetic conditions. All event moduli are at most `g²<exp R`, so this does not change `log(lcm)≪Z` or the primitive conductor bound.

* **Subsequence.** On unbounded clean scales U the input of STEER §4 (equivalently [z120 RECIPROCITY §3 (3)](../z120/RECIPROCITY.md)) gives, for fixed sufficiently large A, `X=U^A` and a nonnegative smooth bump on `(1,2)` of integral I, the sum over primitive characters of conductor through U of the absolute errors of the smoothed prime-log sums from `[principal] I X` less than `I X/5`. This is relative to their zero-free, explicit-formula and log-free density inputs. Choose L and M through the primes f,g in their fixed progressions with `L∼(c₀ log U)^{1/(4+η)}`, `M∼(c₀ log U)^{1/(3+η)}` by fixed-AP PNT. For sufficiently small fixed `c₀` we have `Z≤U`. The coefficient bound gives a positive sum and `X<p<2X`, as required. No information at every scale is inferred.
* **Every endpoint pair.** Use (G0),(G1) with their qualifications in [H4_NOT_POLYLOG §5 Lemma 7b](../../H4_NOT_POLYLOG.md), as in z79 §9.3. We detail the interface because some f-digits might still be free. Any primitive real character whose conductor divides `Q′` has relative coefficient ±1. Otherwise an odd first digit in its conductor is free (odd part squarefree and `8|Q′`). Remove events touching that prime. Remaining avoidance F′ is orthogonal to the character. Given `F′=1`, the probability of a removed event is at most its x-weight by the local lemma; their total is at most ρ. Hence the relative coefficient on B has magnitude at most `(.01+ρ/(1−ρ))/.99<1/4` eventually. This is unchanged for a conductor using only a free prime in no event, and applies to the actual Fourier support. With `X=Z^A`, fixed A sufficiently large, z79 §9.3's (G) argument now applies: relative primitive error `<1/100` without an exceptional zero, `<min(1,w)/100` in its presence, `w=(1−β₁)log X` at that zero. The normalised exceptional main term is `≥1−e^{−w}/β₁ ≫min(1,w)` for a fixed character (constant at least 1/3 for large X), or `>1/2` for a free one. The imprimitive correction `O(Z³)` in these units is absorbed using `1−β₁≫1/(√Q′ log²(2Q′))` in the fixed case by Page–Landau. Thus some `p≤X` works, and `p>r₀`. This uses the saving on **both** error terms in (G1), not just an error of constant relative size.

This completes (8). ∎

## 9. Joint debt and period loss at actual primes

This refinement of (8) uses the **same prime**, with a longer initial square prescription. It concerns a concrete menu with all splits, not the cap alphabet of §2. We first specify it at fixed p. Use the three-face notation `r,N,K,C` of §1, and positive `t,h,j`, `r=t²m`, `(hj,m)=1`. Take a split

    A B D = K  on X or Y,        A B D = C  on S,
    p^e (h/j)² A/B = −1 mod m,       e=−1,0,1 on X,S; e=0 on Y.     (14)

Write `P=t² h j` for the root product here, no longer a profinite unit. Every reduced pair in §1 gives this test at **the same product**: put the p factors of `v/u` into e and use `uv|N`. Every direct lift gives (14) with `P=h` at the direct label, and also at its complementary label when below p, by §1. We can make several different splits representing a given ratio and impose no coprimality between A,B,D. This includes the case `P=1` of every ordinary solution having that x.

Use the following **periods of a split**. On S take `n=m`. On X and Y use **all three rows**, indexed by w. In each row put `i=e+w` on X and 0 on Y, and take `n=4F` if `i=0`, `n=4Fm` otherwise (these are the periods of the actual residue tests after elimination; no primitive-period claim):

|w|F|L′|
|---|---|---|
|0|`A B`|`(h/j)² A/B`|
|1|`B D`|`(h/j)² /(4 B² D)`|
|−1|`A D`|`4 A² D (h/j)²`|

Indeed eliminate one factor of K using `4K≡p` on X, `4K≡1` on Y, modulo m. Now `p^i L′=−1 mod m`, with `4F|p+mt²` or `4F|pmt²+1` respectively, so this is a §2 atom at the indicated period, with exponent bound J=4 there. On S take `i=e` and `w=0`. This is a necessary test, not an assertion that every atom supplies a reduced pair.

**Theorem.** Fix `0<γ<1`. In (8), with (G) and Page–Landau for prescribed pairs or without (G) on an unbounded balanced subsequence, one may additionally require that for **every** (14) at `r<p` and **each** of its periods,

    P (log(2n))⁴ > L^{4−γ}.                                         (15)

For this refinement require the signs to be positive through `b=⌊L^{4−γ/4}⌋`, still prescribing arbitrary signs at primes `b<q≤R`. Thus on balanced sequences `M≍L^{(4+η)/(3+η)}`, for any fixed `0<ε<1` and sufficiently small η,γ, every Type II direct lift with complementary label `n′<p` satisfies `h (log(2n′))⁴ > (log p)^{1−ε}`. Use its S test at `m=n′`. For instance a polylogarithmic complementary label requires debt `>(log p)^{1−2ε}` there. This is a **size-constrained-prime** version, not a transfer with p arbitrarily large after the entire prefix as in §1. For X,Y the periods can greatly exceed the label. The result is compatible with actual debt one elsewhere at these same p. In fact §7's II2 payment at f is itself an S split with `r=m=n=f`, `A=3,B=2,D=(f+1)/24,e=1` and `P=1`. Thus the power 4 on the right of (15) cannot be increased: the left side there is `(L+log 2)⁴`. This example alone does not rule out `γ=0`.

### 9.1. Cost of each family

For each **fixed** `t,h,j` with `t² h j≤L⁴`, consider the individual residue tests above, including the condition `(m,hj)=1`. We count the surviving atoms with repetition, not all choices of the **eliminated** variable. The S atoms are counted by the ordered triples `ABD=(mt²+1)/4`; for the other rows list ordered splits of F into the two indicated factors. Require `(4F,m)=1`, and keep only unit classes. They satisfy (10) with `d=3`, local upper bound `Z=exp u` (unrelated to §8), `L^{γ/9}≤u≤L`, allowing a factor `L^{o(1)}` in the first estimate and `L^{O_a(1)}` in the higher ones. All constants are uniform in the chosen triple. For high moments use (4) with `J=4`, `V=L^5`, `R=Z`, `η=.01` there: at each digit vector the multiplicity of the choices of the two remaining factors is at most `τ(F)`, and on S at most `τ₃((mt²+1)/4)`. Such extra fixed divisor powers are already permitted by the same proof. We give details of the sharper first estimate since excess log powers change (15).

**Restricted divisor mean.** The following form of the Erdős argument (compare [Elsholtz–Tao Thm 7.1](../../sources/elsholtz-tao-1107.1010.pdf), pp. 25–29) is convenient. Take a positive integer-valued integral polynomial Q on a dyad `[X,2X)`, `Q≤X^c` for a fixed c and X large. At an arbitrary allowed set of primes assume the numbers `ρ(q^v)` of roots are bounded by a fixed constant for all powers. Let `τ_*` count divisors supported there. Then

    ∑_{X≤n<2X} τ_*(Q(n)) ≪ X exp(∑_{q≤X allowed} ρ(q)/q).            (16)

To see this, list the allowed prime factors with multiplicity in increasing order. Take the longest initial product D≤X. If none are left or the next prime is `≥√X`, the divisor count is `≪_c τ(D)` and summing all allowed divisors through X by CRT proves the bound for this part. Otherwise `D>√X`; the next prime lies in `(X^{1/(s+1)}, X^{1/s}]` for an integer `2≤s≤log X/log 2`. The loss relative to `τ(D)` is at most `min(2^{c(s+1)},exp(O_c(log X/log₂ X)))`, the second by the ordinary divisor bound. At least half the divisors of D are `≥X^{1/4}` and all are `X^{1/s}`-smooth. Count these by CRT and tilt the harmonic sum over them by `α=min(1/4,s log s/(2 log X))`. Relative to the RHS of (16), before the divisor loss, this costs

    ≪ X^{−α/4} exp(O(√s log s)).

Indeed the quadratic and higher Euler terms are summable at exponent `1−α`; for the first powers use `q^α−1≤α √s log q` and `∑_{q≤x} log q/q≪log x` at `x=X^{1/s}`. In the uncapped range this beats the exponential loss with a summable bound. At the cap it gives `X^{−1/16+o(1)}` uniformly and the second loss suffices even summing over s. This proves (16), with no root-count assumption at forbidden primes.

**Application.** On S the number at m is at most `2τ₃((mt²+1)/4)` since `e=0` is impossible by Jacobi. For `m≤L^{40}` the harmonic sum is `L^{o(1)}` by the divisor bound. For `m∈[X,2X)`, `X≥L^{40}/2`, the product of the two smallest factors is `≤((mt²+1)/4)^{2/3}<X`. Each such product d allows at most one class for m mod d since `t` is a unit there. The dyadic harmonic cost is `≪∑_{d≤X} τ(d)/d≪log²(3X)`; summing gives `≪u³`.

For `i≠0` on X, each triple of two factors and m gives at most one class if `|i|=1`, hence `≪u³`. At `|i|=2` the root count modulo m is bounded by the multiplicative function on odd integers with value `1+χ_D(q)` on every odd prime power `q^v`, where `χ_D(n)=(−4D/n)` is the Kronecker character. Indeed the unit square target is in the squareclass of `−D`, with `(m,2D)=1`. The harmonic sum over m through Z costs

    ≪ u L(1+1/u, χ_D)                                                (17)

by comparison with the Euler product for `ζ(1+1/u)L(1+1/u,χ_D)` (nonnegative prime coefficients, bounded higher-order log errors). Uniformly for `σ>1`, `∑_{D≤Y} L(σ,χ_D)≪Y` for `Y≥1`. On a dyad of size Y truncate at `Y^{2/3}`; Pólya–Vinogradov for these nonprincipal characters gives tail `O(Y^{−1/6+o(1)})` per D. Even indices vanish, squares cost `O(Y)` all together; for each odd nonsquare a the sum over D costs `O(a^{1/2+o(1)})` by Pólya–Vinogradov for `(·/a)`. This is summable with weight `1/a` through that truncation at cost `O(Y^{1/3+o(1)})`. Imprimitive characters cost at most an extra divisor factor by inclusion-exclusion. Thus (17) summed harmonically over D and the other factor gives `≪u³`.

For `i=0` count m as an odd divisor coprime to hj of one of

    A h² + B j²,        4 B² D j² + h²,        4 A² D h² + j².

In each case sum over the two free factors on dyads, counting at most `O(u²)` rectangles. If the larger size `X≤L^{40}` the whole contribution in this range is `L^{o(1)}` by the ordinary divisor bound and harmonic weights. Otherwise (16) applies in that variable, using only primes off `2hj`. The size is `≤X^6` for large L. A linear variable has at most one root per allowed prime power, giving dyadic harmonic cost `O(log X)`. In the quadratic variable roots at allowed primes have count `≤1+χ_D(q)` and lift singly or are absent. The exponential in (16) is `≪(log X)L(1+1/log X,χ_D)` by the Euler comparison of (17), moving the first-power sum from exponent 1 with loss `O(1)` in its log since `∑_{q≤X} log q/q≪log X`. Average over the other variable D in its fixed dyad as above. Thus each large rectangle costs `O(log X)` after harmonic weighting, proving the required first estimate. ∎

### 9.2. Applying §6 at changing periods

Take `H=L^{4−γ}`. For dyadic `1≤B₁≤H` add the lists of §9.1 for triples `B₁≤P<2B₁`, `P≤H`, through log period

    u(B₁)=(L^{4−γ/2}/B₁)^{1/4}.

This lies in the range of §9.1 and is **below L**, so neither pin in §7 affects these tests. It suffices to exclude these lists: at `P>H` use `n≥2`, and for smaller P exclusion gives `P log⁴(2n)>L^{4−γ/2}`.

Change the initial law of §8 to §4's higher-moment safe path starting with squares through b as above. Use all §2 atoms at this H with `J=4` and additionally all ET,D,P atoms of §7 (the last P denotes the HJ list, not the root product). The same proof applies: (3) and its proof use only `H≤2V` for those moments, now at `V≥b`; (10) gives the same smooth bounds for the extra lists by Rankin as in §3. Since `H≤b^{1−γ/8}` eventually, taking `a>32/γ` in §4 gives the small initial potential. Conditioning the initial square assignment on success costs at most a factor two. Continue by choosing uniformly on the retained sets of prescribed sign (measure ≥1/4), ignoring the sign past R. This again gives (11). The new lists are all covered: at `w=0` on S or X,Y the signed valuations of `A/B` are within those of the product; at `w=±1` on X,Y the exponents of either remaining factor cost at most twice its valuation. Repetition of the same atom does not change this avoidance property. This law is only an aid for selecting initial digits; after the selection all estimates on the fibre are for **uniform** free digits.

For fixed triple the estimates of §9.1 give (12) in the form `≪ u(B₁)³ L^σ` for any fixed `σ>0`, by the same interpolation: `log Y≪_{K,γ} log u(B₁)`, and the loss from the second moment is an arbitrarily small power of L. The aggregate late-load calculation (13) is unchanged with a larger absolute `C₀` since the number of triples is polynomial in L and all fixed multiplicity moments are polynomial in M, independently of K. There are `O(B₁ log(2B₁))` triples per band. Thus the additional expected envelope, weighted **also** by log period, costs

    ≪ L^σ ∑_{B₁} B₁ log(2B₁) u(B₁)⁴  ≪ L^{4−γ/2+σ} log² L.

Take `σ<γ/4` and also small as in §8. The extra cost for the fixed digits is at most the same estimate up to the factor `1/ρ` and an absolute constant, since periods are at least two. Markov's selection, §6 with the new W and `log(2N+2)≪M`, and §8 therefore give the theorem. In the Type II consequence use `L^{4−γ}≫(log p)^{(4−γ)/(4+η)}` and choose `(4−γ)/(4+η)>1−ε`. ∎

## 10. Two genuinely large prime factors must be used differently

On the balanced subsequence **without (G)** one can additionally force the following. Choose fixed `κ,ζ>0`, `β₀≥0` with

    4(κ+ζ)+β₀ < 1.

Take η,γ sufficiently small in §§7–9. For every (14) at `r≤exp((log p)^κ)`, `P≤(log p)^β₀`, S is impossible and on X or Y at least two distinct primes `s>exp((log p)^ζ)` dividing K have **different normalized digits**

    (v_s(A)−v_s(B))/v_s(K).

One of the two can be taken to occur exactly once in K. This applies to every low-debt direct lift at those k and every low-debt Type I lift with inverse label in that range. Type II lifts with complementary label `r≤exp((log p)^κ)` and `h≤(log p)^β₀` **do not occur**, by the S exclusion. It does not exclude x with arbitrary factors, and does not upper-bound the number of solutions sharing x. The result concerns one chosen sequence; it is not the almost-all, every-solution simple-factor result of [z108 STANDARD](../z108/STANDARD.md).

**Proof.** Increase κ,ζ,β₀ slightly to `κ′,ζ′,β′` maintaining the strict inequality. Use `R≍L^{4+η}` and choose

    κ′+ζ′<δ′< (4−γ)/(4(4+η)) − β′/4.

It is enough to consider `r≤exp(R^{κ′})`, `P≤R^{β′}` and threshold `W₀=exp(R^{ζ′})`. We may require that the `W₀`-smooth part of **each** moving K in range is `<exp(R^{δ′})`. Indeed otherwise there is a `W₀`-smooth divisor F with

    exp(R^{δ′})≤F≤exp(R^{δ′}+R^{ζ′})

by multiplying until first crossing. Add to §9.2's finite selection the unit atoms `p≡−r` or `pr≡−1 mod 4F` for these F and r. They are **not** square-excluding; they need not be added to the safe-path construction. Since `log(4F)<L` for large L they do not involve either pin. From (11) their **total** expected projection envelope is

    ≪ exp(R^{κ′}) ∑_F τ(4F)^{O(1)}/F ≪ exp(R^{κ′}−R^{δ′−ζ′}) (log W₀)^{O(1)}.

Here use the formula preceding (12), then Rankin at `1/log W₀` and Mertens. This is smaller than every inverse power of M. Hence with probability tending to one these events are never deterministic true even along the path through Y, and they make negligible contributions to **all** loads and costs. Specifically keep the `ρ/2` late-load bound (13) for the previous f-free lists and use Markov for **total** envelopes `≤ρ/4` each for f-multiples and for the new smooth-divisor events. Again fix digits through Y on **total** load `>ρ`. Each added log period is `≤log 4+R^{δ′}+R^{ζ′}` and there are at most `exp(O(R^{δ′}))` added events. Since `δ′<1/4`, `R^{δ′}≪L^{1+η/4}≪M` on this subsequence; hence §6 still costs `L_* log(2N+2)≪M²≪R` for this term.

We can also ensure at least one simple prime above `W₀` in every such K. The clean-scale argument of §8 produces `≥X^{.9}` distinct successful primes in `(X,2X)` if its `c₀` is sufficiently small. In fact `μ≥.99 exp(−4∑x_E/3)≥exp(−O(R))` by the local lemma, since `W≪R` and all periods are at least two. Also `log Q′≪R` and `B≤1`, so the positive smoothed sum `≫ X μ/φ(Q′)` gives the claim after dividing by `O(log X)` and choosing `R/log X` small. Without a simple prime above `W₀`, K would be a product of an integer `<exp(R^{δ′})` and a squarefull number. There are `O(√U)` squarefull numbers through U by writing them as `a² b³`. Since `K≤X^{1+o(1)}`, even counting all these products and all r, at most `X^{1/2+o(1)}` input primes are lost (K,r and the face determine p).

If all large primes had the same normalized digit, it would therefore be `w∈{−1,0,1}`. First cancel any gcd of A,B into D, keeping (14) and all digits unchanged. Every prime above `W₀` of K now belongs entirely to the factor eliminated by row w. Hence that row has `F<exp(R^{δ′})`, `n≤4Fm≤4 exp(R^{δ′}+R^{κ′})`, violating (15) since `β′+4δ′<(4−γ)/(4+η)`. The S period is already small without this step. This proves the claimed constraint on actual prime factors, including different digits, not merely a requirement to use an unknown cofactor. ∎

**Remaining issue.** The small-period menu is necessary for the indicated small splits. It is not necessary that some solution have such a split. The constructed input actually has a Type II payment at f; there is no contradiction from nonpayment up to shorter periods. Neither the sign of a first nonresidue nor a two-square approximation provides the missing opposite *divisors* at a prescribed input.
