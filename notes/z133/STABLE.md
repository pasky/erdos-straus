# STABLE — a viable set for the short direct level

## §0

Result (§§1–4): At each sufficiently large hard prime, for any fixed R one has R strict **power-factor** whole-debt drops at **exhibited** lifts. The launch debt is an unrestricted minimum; every subsequent lift has **full credit** and is **not** minimal. Reducing the same root up to sign would drop farther, but the long lift supplies the next progression. At each surviving arrival one may choose the type, any allowed g and any of its root classes at the already fixed level; each choice still gives many continuations. All levels after launch can lie below `p^ε` for any fixed ε>0. Write `L=log p`, `w=log L` throughout.

Label: PROVED relative to Dirichlet GRH (external Lean verification reported in [z84 LIT_SCOUT](../z84/LIT_SCOUT.md) §2; unrefereed; deductions not formalized), the GRH explicit-formula prime-character estimate and least-nonresidue bound (Ankeny), PNT, quadratic reciprocity, [CHARGE](../z129/CHARGE.md) §3, van der Corput differencing and second-derivative test, Erdős–Turán, Mertens, lower fundamental lemma in dimension three, CRT and Hensel. No Hughes, (Q), Selberg or prime-values hypothesis. No effective onset or priority claim.

Result (§§5–7, separate): At each sufficiently large hard prime a full-credit II transfer cuts the debt from `p^{1−o(1)}` to `p^o(1)`. With `Q` the least nonresidue and `e=ν₂(1+Q)`, this is the least debt over both types **only under the guard** `dv|2^e Q` (gcd d, uncredited factor v), equivalently all prime factors of `dv` are `≤k^γ`. No unrestricted minimality is asserted; `(d,v)=(2Q,2)` ties `(Q,1)` when `e≥2`. For `L^C₀≤Y≤exp(L^.8)` the complementary divisor of negative character in (9) has no prime `≤Y^σ` (at least `L²⁰` but only `k^o(1)`). The new debt c can be prescribed after the shift in compatible classes modulo `D≤Y^σ=c^o(1)`. The cofactor input is a lifted debt, **not** a minimum or an output of §§1–4. Label: PROVED relative to Dirichlet GRH (Q and primes q, f, q₀ and l, including progression tests at level `Y^.1`), PNT, Mertens, reciprocity, lower fundamental lemma in dimensions one and two, CRT and an elementary complete quadratic character sum. No effective onset; numerically vacuous.

Extension (§§8–9): The adaptive chain of §§1–4 can have length `⌊log w/(2 log 12)⌋ ≫ log log log p`; (15) itself caps R at `O(log w)`, not a bound for other methods. Alternatively for fixed R **all** levels after launch and all debts may be at most `exp(L^{1−c_R})` with explicit `c_R>0`. The step factors exceed `exp(L^.93)` but need not be fixed powers when R grows or a tends to zero; the initial count weakens to `≥(K₀/B₀) exp(−L^.05)` levels. The last debt is still much larger than one. Label: PROVED relative to the §§1–4 arithmetic and sieve inputs, using a classical Vinogradov mean-value argument below instead of repeated differencing. Not asserted for unrestricted minima after launch.

Join (§§10–12): For `e_R≥w^−.1` the **actual arrival** b permits a further full-credit drop by a factor `≍exp(.002n)`, `n=⌈L^.35⌉`, on a preassembled list of active shifts. Here `R≤(1+o(1))log log w/log 12` (order `log log log log p` attained); all debts exceed `p^{w^−.1}`. Neither §9 example with `exp(L^{1−c_R})` debts or `≫log log log p` length is covered. At the join, c uniquely minimizes among just the three shapes `dv|Q`, i.e. `(1,1),(Q,1),(1,Q)` over both types, equivalently `G∈{x,x/Q}` or `dv` supported on primes `≤exp(γ₁n)`. No unrestricted minimum is asserted. Label: PROVED relative to the §9 path (including CHARGE §3 and the §8 Vinogradov argument), Dirichlet GRH (Q, f, l and conductors up to `exp(O(L^1.35))` in §§10.1–2), lower fundamental lemma in dimensions one to three, Erdős–Turán, PNT, Mertens, reciprocity, CRT, Hensel, the §7 character sum and `τ(n)≤exp(O(log n/log log n))`. No effective onset; numerically vacuous.

Extension (§13, same label plus the elementary mean divisor bound): In a variant of the join, after thinning h and c (still `≥exp(.5n)` choices of c per retained request), every lift of debt `z≤exp(β n/4)` for absolute β>0, `n=⌈L^.35⌉`, hence any debt-one payment at that x, needs a prime outside b and Q in its reduced ratio and a reduced product `>k^{1/2−o(1)}` off the planted bank. A single prime of V above T outside b can meet both size and support conditions (21). This does not exclude payment, here or at other levels.

Scope: At fixed p, not over primes. The invariant is for a selected subset, not arbitrary prescribed debts. Only numerical divisibility is carried; no fixed denominator or cumulative credit. Not an iteration of unrestricted minima, payment, or ES.

Review: Cross-lab hostile Opus, internal. Links are to review commits; the reviewed author pin is specified separately.

* At `b6ba9dc87`, [A](../../data/z133/xreview/REVIEW_STABLE_OPUS.md) `0e7e5b9db` **REJECT** and [B](../../data/z133/xreview/REVIEW_STABLE_OPUSB.md) `751cee313` **HOLD**: §§1–4 checked by hand with lift, reciprocity and other toy checks. The fixed-bank argument dropped B in §4 and proved only R=1. At the repair `85b81ec76`, [C](../../data/z133/xreview/REVIEW_STABLE_OPUSC.md) `056423c7f` **ACCEPT-WITH-FIXES**: line-by-line re-audit of §§1–4 including the missing parent-bank cost and growing banks for arbitrary fixed R, with toy lifts, densities, reciprocity, launch minima and parameter checks. The rejected common-bank recursion is not used.
* [D](../../data/z133/xreview/REVIEW_STABLE_OPUSD.md) `f9df4059f` at `0a59f1d55`: §§5–7 and their §0 claims by hand, FORCE activation definition, 12 toy transfers and exhaustive guarded comparisons including ties, not §§1–4.
* [E](../../data/z133/xreview/REVIEW_STABLE_OPUSE.md) `7b49926e9` and [F](../../data/z133/xreview/REVIEW_STABLE_OPUSF.md) `6834976fb` at `88a5d4474`: §§8–9 and the §0 extension line by line, including (16), (17), and the uniform recurrence, with exponent and Newton/Hensel replays. E spot-checked reused §4; F checked §§1–4 interfaces and the CHARGE launch at exponent level. Neither audited §§5–7.
* [G](../../data/z133/xreview/REVIEW_STABLE_OPUSG.md) `21413d4a1` at `6a5185798`: §§10–12, §0 join, §9 closing edit and reused pieces of §§4,6,7,9, including the three-shape guard, (20) and §12 normalization; 14 toy replays including the Fourier product and guarded competitors. Not §§1–3 or §8.
* [H](../../data/z133/xreview/REVIEW_STABLE_OPUSH.md) `45d8d9b8c` at `989e93841`: §13 and its §0 line, the reused congruences, §11 spacing and sieve margins, §12 loss and CHARGE debt-one reading, not the rest of §§1–12. Replays included (23), the lift congruence, signed powers and the divisor weight.

D–H all **ACCEPT-WITH-FIXES**. No reproof of the external inputs or CHARGE, asymptotic-scale computation, formalization or priority audit. Later edits including `dab8415db` and these fixes not separately re-audited.

Triage: NULL (pointwise partial transfer).

STATUS delta: none.

|Screen|Where|
|---|---|
|F1 odd squares|No negative letter Q or split launch prime 3 mod 4 at a unit square.|
|F2 numerator eight|Use 4 square, `k=4x−p`, reciprocity at `k≡3 mod 4`; no even-factor prescription or result for 8/131 or 8/241.|
|F3 composites|Prime p used for the signs and gcds. No prediction at 4545.|
|F4 restricted|Not even an integral solution, much less ★, López or II₁ at 409,2521,3361.|

All sampling, also at near squares, fixes p. The large counts are of **debts greater than one**, not of solutions. We cover the inverse multiplicity cost of [DILATE](../z131/DILATE.md) §§2–3 by growing the sign banks forward, using roughness on both sides, a small menu of corrections and a real reciprocal estimate on each *lifted* progression. The long progression is paid for by giving up minimality. No control of a final divisor in its tied class (FRONTIER B2).

## 1. Statement

Take p prime in `{1,121,169,289,361,529} mod 840`, `L=log p`, `w=log L`. At `0<k<p`, `k≡3 mod 4`, `x=(p+k)/4`, use the usual direct data

    T=1 (I) or p (II),     G|x,     k|T+4Gu²,
    d=(u,x/G),     credit Gd,     debt u/d.

The unrestricted minimum at k takes both types and arbitrary positive integral G,u. Fix an integer `R≥1` and `0<a≤.1`. Set `a₀=e₀=a` and, for `0≤i<R`,

    η_i=2^(−40/e_i),   δ_i=η_i²,    a_{i+1}=a_i−δ_i/2,    e_{i+1}=δ_i/2,
    X_i=p^a_i,       K_i=X_i p^(−δ_i);        X_R=p^a_R.               (1)

Thus `a_i>.99a`, `X_i/K_{i−1}=p^e_i` for `i>0`. In powers such as `p^a_i` the whole subscripted quantity is the exponent. The sizes are numerically vacuous: already a factor two decrease at the first ratio lower bound below needs `log p > 2^(80/a+1) log 4`.

**Theorem.** For sufficiently large p (depending on a,R), there is a direct Type II unrestricted minimum of credit 1 and debt `b₀∈(X₀,2X₀]` with an adaptive chain of R further direct lifts, for `i=0,…,R−1`,

    k_i=4b_i V_i−p ∈ (K_i,2K_i],     x_i=b_i V_i,
    credit = x_i,      debt = b_{i+1} ∈ (X_{i+1},2X_{i+1}].            (2)

Thus the full preceding debt divides the next credit, and `b_i/b_{i+1}>p^(δ_i/2)/2`. At step i the level `k_i` and the incoming `b_i` are fixed **before** choosing its type; either type works. For either choice there are at least `p^(e_{i+1}/2)` distinct next debts with the same continuation guarantee at the subsequent steps. One can choose among `≥K₀/(B₀ L¹⁶)` initial levels `k₀` (banks below). No assertion that all these levels have different `b₀` is needed. The `k_i` increase strictly; the launch level exceeds them all.

**Interface.** Use a squarefree bank `B_i` fixed in advance at each stage, with one common prime `Q` of negative sign at p and `n_i` other odd primes, all below `L^30`. Use

    n₀=⌈100(R+1)w⌉,     n_{i+1}=⌈100 w n_i⌉       (0≤i<R−1).

Thus `log B_i≤31 w n_i=O_R(w^{i+2})`, with `log B_i≍w n_i` for §3's prime choice. These banks are `p^o(1)`, **not** `L^o(1)`. The arrivals are states `(k_i,b_i,V_i)` of (2) with `B_i|b_i`; `b_i/B_i`, `V_i` and `k_i` have no prime factors through `p^ρ_i`, `ρ_i=η_i/s` for a sufficiently large absolute constant s. We thin the states backwards in §4. At any retained state, for either `α=p/T`, a product g of at most `⌈1/ρ_i⌉` **distinct** bank primes makes `−αg` square at every prime of `k_i`. Use **any** such g and any one root class

    1+αg c² ≡ 0 mod k_i.                                              (3)

There are many allowed next debts c in that class. For each, the DILATE §2 reading is

    G=x_i/g,    u=g c,    d=g,    credit=x_i,    debt=c.

Indeed `4x_i≡p mod k_i` gives the original congruence, and the gcd is exact. No earlier slot is required to persist. For `j=(1+αg c²)/k_i` the triple reads `4/p=1/x_i+1/(p j x_i)+c²/(T G j)`. It would require `c²|G` to be paid as written, since `c<p` and `(c,j)=1`. At every step in §§1–4 and §§8–9 the next debt is a multiple of Q and `Q∥x_i` by roughness. When §10 changes the last debt choice, it has a planted prime outside `B_i` below the roughness threshold of `x_i/B_i`, also preventing payment. The actual *lift* is important: `c>k_i`, so even its least representative up to sign gives a cheaper lift with this same g. In particular these are not the minima required in [SMOOTH](../z132/SMOOTH.md) §1.

## 2. A real reciprocal estimate from each root class

At stage i abbreviate `X=X_i, K=K_i, e=e_i, η=η_i, δ=δ_i, B=B_i`. Put `q=1` if `i=0`; otherwise take **any** preceding level `K_{i−1}<q≤2K_{i−1}` rough through `p^ρ_{i−1}`, thus coprime also to the new B. Fix any unit class `z mod q` (no restriction at 1). We count states

    b=B m ∈ (X,2X],      m≡z mod q,     K<k=4BmV−p≤2K,               (4)

requiring all `m,V,k` rough through `p^ρ_i`. Uniformly the count is

    ≫ K/(B q L³).                                                     (5)

This also applies after an arbitrary root choice (3) at q, by taking `z≡c/B mod q`. The following proof gives the needed uniformity in the short progression, not just for unconditioned b.

For `1≤A,J≤p^η` with `(q,A)=1` put m in one further class modulo A, and V in one class modulo J. All sieve moduli A below satisfy this because `ρ_i<ρ_{i−1}` at `i>0`. Write `N=X/(B q A)=p^{e+O(η)+o(1)}`. The count before roughness is

    K log 2/(4Bq A J) + O(N p^(−18η)).                              (6)

For each m the count of V in its class is the difference of the floors at the two endpoints after rescaling by J and translating. The sum of the unrounded lengths gives the displayed main term by integrating `1/m` on the progression, with error `O(K/(XJ))` absorbed by `O(N p^(−18η))` since `N≥p^{e−η−o(1)}`. For either rounding error take frequencies `1≤h≤p^(20η)` and the phase, up to translation,

    f(t)=h(p+jK)/(4JB(m₀+q A t)),      j=1,2,

where `m=m₀+q A t` runs over the progression in range. Its derivative of order `D=⌊(1−a_i)/e+.5⌋+1` has constant sign and magnitude comparable to `F N^(−D)`, with `F=h p/(J X)` (constants may depend on a,R; the derivative varies by a factor at most `2^{D+1}` on the progression interval). Apply `D−2` van der Corput differencings with positive shifts at most `H=⌊p^{e/(100D)}⌋`. On every resulting interval the second derivative has magnitude comparable to `F N^(−D)` times the product of those shifts, by repeated integration. In particular it lies between `p^(−1.55e)` and `p^(−.4e)` for large p: `D−(1−a_i)/e∈(.5,1.5]`, `N≥p^{e−η−o(1)}`, `N≤p^{e+o(1)}`, and `(D+21)η<.001e`.

The ordinary second-derivative bound (`≪N√λ+1/√λ` at magnitude comparable to λ) thus saves at least `p^(.18e)` relative to N. Iterating the normalized van der Corput inequality, each squared bound costing `O(1/H)` plus a constant times the next bound, saves at least `p^(100η)` eventually: `e/(100D·2^(D−2))>100η`. The shifted intervals have length `N+O(DH+1)`. Erdős–Turán gives discrepancy `O(p^(−19η))`, enough for summing the fractional parts and proving (6).

At each prime `r≤p^ρ_i` the densities for the failure `r|m V k` on independent digits of m,V are

    2/r−1/r²  if r|2B,       3/r−2/r²  otherwise.

This uses `r∤p` and counts `4BmV≡p` only on units. They multiply by CRT. Through level `p^η`, expand each squarefree test by at most `p^(2η)` pairs of classes and use (6) with `A=J` the test modulus. The sum of errors is `≪X p^(−15η)/(Bq)=o(K/(B q L³))`. The densities are below 1 and at most `3/r`, giving a dimension-three upper product bound and a lower product `≫L^−3` by Mertens (handle 2 and 3 separately). The fixed-dimensional lower fundamental lemma for sufficiently large s proves (5).

## 3. Global sign deletion and inverse bound

Choose Q the least nonresidue, `Q≪L²` by the GRH bound, necessarily odd. At each stage abbreviate `n=n_i, B=B_i`, take the other n bank primes distinct in `(L²⁰,2L²⁰]`, and write `P=B/Q`. The supply follows from the prime number theorem for each fixed R. In the entire state space at stage i, with **no** incoming root condition, the number of states where the bank vectors `((r/l))_{l|k prime}` for primes `r|B` fail to span `𝔽₂^{ω(k)}` (encode +1 by 0 and −1 by 1) is

    ≪ (K_i/B) L 2^(−n).                                              (7)

Indeed `(r/k)=(−k/r)=(p/r)` for every `r|B` prime, by reciprocity and `k≡−p mod 4B`; in particular `(Q/k)=−1`. A missing direction gives a nontrivial squarefree `h|k` with `(r/h)=1` throughout B. Thus `h<k` even at nonsquarefree k. Put `f=min(h,k/h)`; it lies between `p^ρ_i` and `√(2K_i)`. The signs `(r/f)` on the n primes of P are all +1 or equal the prescribed profile `(p/r)`. On each dyad, after fixing f modulo 4, reciprocity permits a fraction `O(2^−n)` by counting periods modulo `4P` (the dyad scale exceeds P by a power). Each f gives `O(K_i/(B f))` possible k by `f|k` and `k≡−p mod 4B`, since `(f,B)=1` and `B√(2K_i)=o(K_i)`. Summing the dyads gives (7) for k. For each k, `x/B=mV` is rough through `p^ρ_i` and below p, hence has at most `2^{1/ρ_i}` divisors. This costs a constant for states. This rank argument is as in [SEAM](../z132/SEAM.md) §4 without its markers.

With full span, at most `⌈1/ρ_i⌉` columns suffice for any target since `k_i<p`. This gives g in §1 and Hensel gives (3). The number of allowed products g is at most `(n+2)^{O(1/ρ_i)}=L^{o(1)}`. Conversely **fix a child state** at `i+1<R`, in particular its debt `c=b_{i+1}`. For each α,g the preceding k must divide the single integer `1+αg c²<p³`. Since all its prime factors exceed `p^ρ_i`, such k have at most `2^{3/ρ_i}` possibilities (take divisors of the rough part). For each k the state count is at most `2^{1/ρ_i}` by the divisor bound after (7), and c fixes the chosen root class there. Thus the number of preimages including all choices of type, g and root class is `L^{o(1)}`. This is a **pointwise** upper bound, not a density gain in the child set. In particular it does not recover the parent-bank factor in §4.

## 4. Viability and launch

At `R−1` retain all full-span states. For any choice of type, g and root class in §1, take `B_{R−1}|c` in the last dyad; CRT gives `≫X_R/(B_{R−1} K_{R−1})` choices. This optional condition keeps the unpaid test of §1 uniform; no further bank is needed for continuation. For `i=R−2,…,0` retain a full-span state only if **for every** allowed type, g and root class it has at least

    K_{i+1}/(B_{i+1} K_i L⁴)

retained child states at `i+1`, meaning (3) holds for the child's `b_{i+1}`. Different child states of a given parent have different `b_{i+1}` since the interval for V in (4) has length below 1. The displayed threshold exceeds `p^{e_{i+1}/2}` eventually by (1), as does the last-stage CRT bound.

Let `U_i` be the number of discarded states divided by `K_i/B_i`. By (5) with `q=k_i`, for a failure at full span some choice has `≫K_{i+1}/(B_{i+1} K_i L³)` discarded children. There are `U_{i+1} K_{i+1}/B_{i+1}` discarded children in the entire stage, each of inverse multiplicity `L^{o(1)}` by §3. Thus there are `≪U_{i+1} K_i L^{3+o(1)}` such failures, **before** normalization. With the last term omitted at `R−1`,

    U_i ≪ L 2^(−n_i) + B_i L^{3+o(1)} U_{i+1}.

The factor `B_i` here is essential (omitted in the first pin). With one common bank B, these estimates would already give a vacuous `B L^{4+o(1)} 2^−n` term at the second-last stage, since `B≥L^{20n}`. This is a failure of that particular estimate, not an obstruction to other common-bank arguments. Backward induction gives `U_i≤exp(−.5 n_i)`: the first term is negligible at that scale, and `log B_i−.5 n_{i+1}≤−19 w n_i`. Thus `U₀=o(L^−16)`. This thinning does not use independence after any selection.

Finally set `B=B₀` and choose a prime `t∈(L¹²,2L¹²]`, `t≡3 mod 4`, `t≡1 mod Q`, `(−p/t)=1`. This uses the GRH prime-character bound in the progression: the main log weight `≫L¹²/Q` dominates `O(L⁸)` since the twist ramified at p is nonprincipal. At stage 0 restrict `m` to one unit class modulo t with `t|p+4(Bm)²`, possible as `(t,B)=1`. We have `≫K₀/(Bt L³)` states even then. Indeed apply §2 with `q=t=p^o(1)` instead of 1, omitting t from the sieve. The progression estimate is unchanged for the remaining tests, since `N=p^{e₀+O(η₀)+o(1)}` still holds. Also `t∤m`; to exclude `t|Vk` use the two forbidden classes of V modulo t and (6) alone with `A=1,J=t`, costing `O(K₀/(Bt²))`, negligible. Since `t≤2L¹²`, removing the discarded states still leaves at least `K₀/(B L¹⁶)` states. For each k there are only constantly many states by §3; hence even the number of different k exceeds that bound eventually. At any such retained initial state `b₀=B m`, roughness of m and the bank choices give `(b₀,(t+1)/4)=1`. Set

    k_*=(p+4b₀²)/t,      x_*=(p+k_*)/4.

This is a direct level since `t≡3 mod 4`, `p≡1 mod 4`, `4b₀²=o(p)`. Then `t x_*=p(t+1)/4+b₀²`, so `(x_*,b₀)=1`. The lift `T=p,G=1,u=b₀` has credit 1 and debt `b₀`. By CHARGE §3 it is the unique unrestricted minimizer there: `x_*/k_*=p^o(1)` and both left sides of CHARGE (2) are `≤p^{8a+o(1)}=o(k_*)`.

## 5. A different boundary: activation with a guarded least representative

Here the real reciprocal iteration is replaced by a single large cofactor. This lets us program a last direct level by an **ordinary progression**. The nontrivial point is to force minimality against a specified set of competitors there, while keeping a preselected active shift. A long chain of unconstrained lifts would not do that.

Use the same p,L,Q as in §3. The letters below are local to §§5–7. Set

    e=ν₂(1+Q),      B=2^e Q,      M=4B rad(B),       χ=(·/p).

There are absolute constants `σ,γ>0` and `C₀≥30000` such that the following holds for `L^C₀ ≤ Y ≤ exp(L^.8)` at sufficiently large p. Use **any** prime `L^9<q≤Y^.005`, `q≡−p mod 4Q`, and either unit root

    1+Q r² ≡ 0 mod q,       A_q=−p+4B r ≠ 0 mod q.                    (8)

Indeed `q≡3 mod 4` and `(Q/q)=(−q/Q)=(p/Q)=−1` give `(−Q/q)=(−1/q)(Q/q)=+1`, so both roots exist. At least one satisfies the inequality since `q∤8Bp`. Such q exist, e.g. by the GRH progression estimate on `(L^60,2L^60]`.

**Shift.** There is a prime `Y<l≤2Y` with

    j=2^e l,      jp+1=Q m,       χ(m)=−1,      m free of primes ≤Y^σ.  (9)

Thus `jp+1` is active in the sense of [FORCE](../z132/FORCE.md) §1, even after removing Q: in particular m has a prime of negative sign exceeding `Y^σ`. This j depends on (8). Fix also an auxiliary prime `L⁸<f≤2L⁸` as in §6. **After** these choices prescribe any `D≤Y^σ`, `(D,2Qqf)=1` and class a with `(m+a²,D)=1`, for example `a=0`.

**Receiving level.** Put `u₀=log Y`, `Z=exp(10⁴ u₀ log u₀)`. There is

    Z<c≤2Z,    c≡a mod D,    c odd,
    k=(1+Q c²)/j,    x=(p+k)/4=B W,    (W,B)=1,
    W≡r mod q,       W free of primes ≤k^γ,      (c,p x j)=1.         (10)

In particular k is a direct level, and `k,c=p^o(1)` with `√k<c<k^.51`. For fixed power Y of L one has `log k ≪ w log w` (`w=log L`). We have a whole-debt transfer of full-credit Type II lifts

    level q:    x_q=(p+q)/4,   G=x_q/Q,  d=Q,   debt W,
    level k:                      G=x/Q,    d=Q,   debt c.             (11)

Here `W=p^{1−o(1)}` is deliberately nonminimal at q. The outgoing coefficient contains the whole of W, and the receiving lift has quotient j: `k j=1+Q c²`. Indeed (8), (10) give both congruences (3). The corresponding triples are unpaid: at full credit `x=Gd`, `kj=1+d c²`, use

    4/p=1/x+1/(p j x)+c²/(p G j).

In (10) the last term is reduced; for the first row of (11) use `W²>x_q`, `(W,p)=1` and `(W,(1+QW²)/q)=1`. No equality of denominators between the rows is required.

**Guard.** For any competing lift at k write `x=F d v`, `d=(u,x/F)`, debt `z=u/d`, so `(z,v)=1`. Among **both** types with all primes of `dv` at most `k^γ`, c is the least possible debt. In particular this holds among all lifts paying W in their credit with `d≤k^γ`: their uncredited v must divide B. Any cheaper lift paying W needs a prime `>k^γ` of W in its gcd. This does not establish an unrestricted minimum or uniqueness: when `e≥2` take `d=2Q, v=2, F=x/(4Q), u=2Q c`. The gcd is exactly `2Q` since c is odd, and `v+d c²=2jk` gives a tie in II. In (9) the actual square-class divisor is `m=4jG−c²` by `x=GQ`; the test gives no `m≡−1 mod 4j`. The change from partial to integral payment still needs an additional argument.

**Optional preceding whole transfer.** One can first choose a prime `q₀∈(L¹⁶,2L¹⁶]`, `q₀≡−p mod 4Q`, then a prime `q∈(L⁶⁰,2L⁶⁰]` as in (8) with `q≡−p+2B r₀ mod 2B q₀`, where `1+Q r₀²≡0 mod q₀`, orientation chosen so `q₀∤−p+2B r₀` by the same two-sign argument as in (8). These are reduced classes; `4Q|2B`. The GRH errors `O(√X L²)` in the log-weighted counts at scales `X=L¹⁶,L⁶⁰` are negligible since `Q≪L², B≪L⁴`. At `q₀` a full-credit II lift with gcd Q has debt `W₀=(p+q)/(2B)` since `W₀≡r₀ mod q₀`. Then `W₀|x_q` and `W₀/W>3/2` eventually. Again this is not a minimal start.

## 6. Programming the shift and the small-prime guard

Choose `f≡1 mod 8` as in §5 with `(Q/f)=1` and `(p/f)=−1`. The signs are independent of each other and the mod 8 characters since p,Q are distinct odd primes. Projection and the GRH log-weighted prime error give such f (error `O(L⁶)` against mass `≫L⁸`).

Put `C=(1+Q)/2^e`, `A=−p+4B t`, for t a unit modulo `rad(B)` chosen below. Choose l in the reduced class

    l≡C A⁻¹ mod M,       2^e l≡ A_q⁻¹ mod q.                         (12)

At Q we have `C≡2^(−e)`, and C is odd. The class at M gives `l≡−C/p mod 4Q`, so `(−Q/l)=1`: the odd quadratic character `(-Q/·)` on units mod `4Q` takes `−1` at `−1`, `+1` at C since `−Q≡1 mod C`, and `−1` at p. At q, `jp+1≡4B r/A_q ≠0`. Since j is even, m is odd. At Q we have `jp+1≡−Q+4B t j mod Q²` by `Q²|M`. Choose t so `4B t j/Q ≠1 mod Q`: the value of `j mod Q` is already fixed independently of t, so at most one unit is forbidden. Thus `Q∥jp+1` and `(A+p)/(4B)` is a unit at both 2 and Q.

For any other prime `λ≤Y^σ`, divisibility of m by λ excludes one unit class of l modulo λ. The densities `1/(λ−1)` have dimension one and multiply by CRT. Apply the lower fundamental lemma through level `Y^.1` for sufficiently small absolute σ (`0<σ<.01`), with Mertens. Indeed the log-weighted prime main term on (12) is `Y/φ(Mq)`, `Mq≤Y^.02`, and the aggregated error `O(Y^.1 √Y L²)` from GRH is negligible even after a log loss. Take `C₀≥max(30000,20/σ)` so `Y^σ≥L²⁰`. This proves (9), since `χ(m)=χ(Q)=−1`.

Now start c in the classes

    c≡1 mod 2^e M,      c≡0 mod q,       c≡a mod D,
    1+Q c²≡0 mod l f.                                                (13)

Use either root independently at l and f; they exist by (12) and the f signs. The moduli are coprime. Thus `k=(1+Q c²)/j` is integral, `k≡A mod M`, `k≡A_q mod q`, `f|k`. In particular `W=(p+k)/(4B)` is a unit at 2,Q and `W≡r mod q`. Its identity

    W=(m+c²)/(4·2^e j)

shows it is also a unit at the primes of D. At f it is a unit by `f|k`.

For the guard, every lift at k satisfies `k|v+α d z²`, `α=1` in II and p in I, by multiplying the original lift congruence by v. We need only consider `d v|B` once W is rough. Type I is then impossible at f: `f|z` would force `f|v|B`, whereas for a unit z, `−p d v` would have to be a square there, contrary to the prescribed signs. In II suppose `z≤c` and write `a′=(v+d z²)/k`; then `1≤a′≤Y³` by (10), `d,v≤B` and `j≤Y²`. Necessarily

    z²=(a′ Q c²+a′−v j)/(j d).                                      (14)

If `a′=v j`, then `d z²=v Q c²`. As c is odd this gives `ν₂(d)≤ν₂(v)` and hence `d≤v Q` by `d|B`. Thus `z≥c`. This is why the power of two in j and odd c were retained.

## 7. Deleting all nonproportional competitors

Take `N=⌈100 u₀⌉` distinct auxiliary primes `s∈(u₀²,2u₀²]` avoiding all moduli in (13). This is possible by PNT since the product of those moduli has log `O(u₀)`. For each such s choose c uniformly and independently modulo s, excluding at most two values so `s∤m+c²`. For a given triple `d v|B, a′≤Y³, a′≠v j`, the right hand side of (14) is a quadratic with nonzero leading and constant terms except at `o(u₀)` of these primes: the product `a′ Q (a′−v j)j d` is nonzero of absolute value `≤Y^{10}`. At each good prime the probability of a square (including zero) is at most `.6` eventually. Indeed the sum of the Legendre symbol of `A₁ c²+A₀` over c is `−(A₁/s)` for nonzero coefficients (count pairs of given nonzero product after factoring a difference of squares), with at most two zeros, and we excluded at most two digits. There are fewer than `Y⁴` triples. Hence some simultaneous choice excludes every nonproportional triple. This proves the guard subject to the roughness below.

All prescriptions now specify a single progression of period `P<exp(1000 u₀ log u₀)=Z^.1`, fixing one root at each prime in the last condition of (13). Along it W is integral and quadratic. At primes dividing P other than l it is already a unit, by construction. At l the step in c contains exactly one l; the linear coefficient of W as a polynomial of the progression index is a unit mod l by `(c,l)=1`, and the quadratic coefficient is zero there. At every other prime W is quadratic with unit leading term and has at most two roots. Thus a dimension-two lower sieve through level `Z^.2`, cutoff `Z^τ` for sufficiently small absolute `τ>0`, gives `≫Z/(P log² Z)` choices, by Mertens and the lower fundamental lemma. Indeed the local densities are less than one (2 already handled); CRT rounding costs at most `∑_{s≤Z^.2}2^{ω(s)}≪Z^.2 log Z` summed over squarefree test moduli. Take `γ=τ/3`: then `k≤Z³`, as required. Also `k> Z²/Y²` and `Y=Z^o(1)` give the claimed comparability with c; k is below p by `log Y≤L^.8`.

Finally remove `r′|c` for any prime `r′|m`: such primes exceed `Y^σ`, do not divide P (at q use (12), at l use `Qm=jp+1`), and there are `O(L)` of them. This costs `O(L(Z/(P Y^σ)+1))`, negligible since `Y^σ≥L²⁰` and `log Z=o(L)`. Then `(c,x)=1` by (13) and `4·2^e j W=m+c²`; also `(c,j)=1`. This proves (10) and the transfer.

**Boundary.** The new step is the simultaneous exclusion (14) for a moving list of *actual* smaller debts via finitely many local tests chosen after j; it does not depend on the heuristic frequency of primes in the factorizations of W. It only handles smooth `dv`, not all divisors of W. Even at full credit, paying at this same level would require some `d′|x` with `1+α d′≡0 mod k`; the argument forces a large prime of W in such a `d′` but does not produce it. A negative prime on m need not be a divisor in a payment class.

## 8. Uniform short-progression estimate

Return to §§1–4 and allow both R and a to depend on p. We give details of the analytic estimate to avoid appealing to any uniformity in the degree of a modern exponent pair. Use (1) with just the following replacement and cutoff:

    η_i=e_i^6/10⁶,      δ_i=η_i²,     e_{R−1}≥L^−.005.                 (15)

Thus `a_i>.99a`, `η_i≥L^−.031`, `e_{i+1}≥L^−.061` throughout for large p. The estimate (6) holds with absolute constants even allowing any banks of `log B≤L^.12`. We prove this first, then check the other constants of the iteration in §9.

### 8.1. Mean values with their degree cost

For background on the classical Vinogradov method see Vaughan, *The Hardy–Littlewood Method*. We give the congruencing proof here to specify the degree dependence; no modern mean-value estimate is required. Write `E(t)=exp(2πit)`. For integers `20≤κ≤L^.006` and `exp(L^.98)≤H≤p`, let

    F(θ;H)=∑_{1≤h≤H} E(∑_{j=1}^κ θ_j h^j),     J_S(H)=∫ |F(θ;H)|^{2S} dθ,
    K*=κ(κ+1)/2,      R*=⌈5κ log κ⌉,     S=R*·κ,

where the integral is over the κ-dimensional unit torus with mass 1. We need only the classical estimate

    J_S(H) ≤ exp(O(κ⁵)) H^{2S−K*+κ^−3}.                              (16)

At an intermediate integer length U choose `κ³` primes `ℓ∈(U^{1/κ},2U^{1/κ}]` as justified below. The moment `J_t(U)`, `t=ν+κ≤S`, counts equal sums of like powers 1 through κ of two t-tuples. Solutions with two equal entries among the first κ on the left cost at most `κ² U J_t(U)^{1−1/t}`, by a union bound, bounding the summed repeated variable by U and applying Hölder to the other `2t−2` factors. If this accounts for half, `J_t(U)≤(2κ² U)^t`.

Otherwise, for every tuple with those entries distinct one of the chosen primes makes their residues distinct: the product of pairwise differences is nonzero and of absolute value `≤U^{κ(κ−1)/2}`. For ℓ write `F_ℓ` for the κ-fold sum with these distinct-residue restrictions on its κ entries. The counts `∫F_ℓ F^ν conjugate(F)^t` are nonnegative, with F at length U. Sum over ℓ, apply Cauchy–Schwarz and cancel `J_t(U)^{1/2}` to get

    J_t(U) ≤ 4κ⁶ max_ℓ ∫ |F_ℓ|² |F|^{2ν}.

Split F by residue `ξ mod ℓ` in the last factor, bounding its `2ν` power by `ℓ^{2ν}` times the mean of the separate powers (also valid for ν=0). Upon centering all variables at ξ, the two κ-tuples x,y in `|F_ℓ|²` must have equal jth power sums modulo `ℓ^j` for all `1≤j≤κ`. For fixed x there are at most `ℓ^{κ(κ−1)/2}` lifts of the target **vector of sums** to modulus `ℓ^κ`. For each such vector, Newton identities give at most `κ!` ordered vectors y mod ℓ; the Jacobian determinant is the Vandermonde product times `κ!`, a unit since `ℓ>κ` and the residues are distinct, so each lifts uniquely to `ℓ^κ`. This leaves at most `κ! ℓ^{κ(κ−1)/2}` possible y since `ℓ^κ>U`. For each x,y the remaining integral in absolute value is at most `J_ν(⌈U/ℓ⌉)`: discard the phase, then translate and dilate the residue-class progression, preserving equalities of all power sums. Consequently in this case

    J_t(U) ≤ 4κ⁶ κ! max_ℓ ℓ^{2ν+κ(κ−1)/2} U^κ J_ν(⌈U/ℓ⌉).

At every node with `t=hκ` of the recursion from `(S,H)` we prove by induction up from `J₀=1` that

    J_t(U) ≤ C_h U^{2t−K*+Δ_t},     Δ_t=K*(1−1/κ)^h,    log C_h=O(h S log κ).

Substituting the bound at `ν=t−κ` leaves, up to rounding constants, `U^{κ+2ν−K*+Δ_ν} ℓ^{κ²−Δ_ν}`. The ℓ-exponent is nonnegative, so `ℓ≤2U^{1/κ}` gives the target exponent with `Δ_t=(1−1/κ)Δ_ν`. Each step costs at most `exp(O(S log κ))` from the prefactor, rounding and dyadic factors, and `R* S log κ=O(κ⁵)`. The exponent at t is at least t by `1−(1−1/κ)^h≤h/κ`, so it handles the equal-entry case as well. In all recursive calls `log U≥(1−1/κ)^{R*} log H−O(κ)≥κ^−6 log H−O(κ)`, giving the required prime supply by PNT. Finally `Δ_S≤κ^−3`, proving (16).

### 8.2. Taylor shifts at one separated coordinate

Use the notation of (6), fixing one frequency and one of the two phases there. Call the integer variable n and the phase f. Its interval has length `N+O(1)`, and uniformly

    p^{e−1.1η}≤N≤p^{e+o(η)},      p^{1−a_i−η}≤F≤p^{1−a_i+20η}.

Here F denotes the size parameter of §2, not the sum in §8.1. Put

    λ=(1−a_i)/e≥9,     κ=⌈2λ⌉+2≤3/e,      μ=⌊λ⌋+2,
    H=⌊N^.4⌋.

Here `λ≥9` gives `κ≥20`, and `κ≤3L^.005≤L^.006`. Also `N≥p^{e/2}` with `e≥L^−.005`, so `H≥exp(L^.98)` eventually. On replacing the sum by the mean of its shifts by `1≤h≤H`, the total endpoint error is `O(H)`. Expand `f(n+h)−f(n)` through degree κ in h, with coefficients `θ_j(n)`. The reciprocal geometric series bounds the remainder by `O(F(H/N)^{κ+1})=O(p^−.1)` uniformly. The key is that coefficient **μ**, not necessarily the leading one, is separated between different n. Indeed from (6) it equals

    (−1)^μ h₀(p+j₀ K) / [4J B q A (n+m₀/(q A))^{μ+1}],

where `h₀,j₀` are the frequency and endpoint index in that phase. Since the shifted n is between N and `2N`, `1<μ−λ≤2` and `κ≤L^.006`, its absolute value is between `p^(−2.1e)` and `p^(−.9e)`, and its derivative has constant sign and magnitude at least `p^(−3.2e)`. The factor `2^{−(μ+1)}` in the lower bound is absorbed since `κ=o(eL)`; frequency and modulus losses fit since `κη/e≤3e⁴/10⁶`. There is no wraparound modulo 1; distinct n have distance `≥p^(−3.2e)>H^−μ` in this coordinate as `μ≥11`.

Take the pairwise disjoint torus boxes centered at `θ(n)` with side lengths `b_j=1/(S H^j)` where S is from (16). For the polynomial `P=F(·;H)^S` of §8.1,

    ∑_n |P(θ(n))|² ≤ (C S)^κ H^{K*} J_S(H)                            (17)

for absolute C. Indeed on a single interval I of length b about t use `|P(t)|²≤(2/b)∫_I|P|²+2b∫_I|P′|²`, by the fundamental theorem of calculus and Cauchy. Iterate in all coordinates and sum over disjoint boxes. Each mixed derivative term on the union is bounded by the full-torus integral; Parseval costs at most `(2π/b_j)²` per differentiated coordinate by the separate degree bounds, giving (17).

By (16) and (17) the mean `2S`-moment over n of `|F(θ(n);H)|/H` is `≪ exp(O(κ⁵))H^{κ^−3}/N ≤ N^−.9`. Thus by Hölder, the normalized original sum is

    ≪ N^{−.9/(2S)} + H/N + p^−.1 ≪ p^(−100η).

For the last inequality use `S≤6κ² log κ≤54e^−2 log(3/e)` and `e/(4S)>200η` in this range. Erdős–Turán and the floor calculation in §2 now prove (6) with (15), as claimed.

## 9. An adaptive number of strict drops

**Theorem.** Uniformly for `0<a≤.1` and positive R satisfying (15), the conclusion (2) including both types, full credit, adaptive root choices and `p^(e_{i+1}/2)` continuation counts holds at every sufficiently large hard p. Replace the initial level count by `≥(K₀/B₀) exp(−L^.05)` and set

    n₀=⌈L^.1⌉,       n_{i+1}=⌈100 w n_i⌉.

The input and output powers here may depend on p; all step factors are `>exp(L^.93)` for large p, not uniformly fixed powers when R grows.

**Uniformity checks.** From (15) we have `e_{i+1}=e_i^{12}/(2·10¹²)`, whence `R=O(log w)`. Thus `n_i≤L^.11`, `log B_i≤L^.12` and all the bank primes are available. Also `ρ_i≥L^−.032` for large p. In §2 the constants in the dimension-three sieve and products are absolute for the fixed s used there (unrelated to §8’s moment order); the aggregated error using (6) is negligible since `η_i L≥L^.969` and `δ_i=η_i²`. For the special launch using `q=t` the same bound on N in §8.2 holds as `log t=O(w)`. For §3, the period is far smaller than `p^ρ_i`, so (7) for k has an absolute implied constant. Even including the factor `2^{1/ρ_i}` for states costs at most `exp(L^.04)`; the bound on preimages including all g similarly costs `exp(O((1+log n_i)/ρ_i))≤exp(L^.04)`.

Consequently in §4 the threshold `K_{i+1}/(B_{i+1} K_i L⁴)` still gives the stated branching and

    U_i ≤ exp(L^.05) [2^(−n_i)+B_i U_{i+1}].

Use the same backward induction `U_i≤exp(−.5 n_i)`, since `L^.05=o(n_i)` and `log B_i≤31 w n_i`. The state supply and multiplicity at launch give the claimed count of distinct `k₀`; `8a≤.8` leaves the same uniform margin at the unrestricted launch minimum. This finishes the proof.

**Examples.** For fixed `R` choose `a=L^{−.001/12^{R−1}}`. Then (15) holds eventually by the recursion; after launch all levels, and all debts including the launch debt, are `≤exp(L^{1−.0005/12^{R−1}})`. The same choice works for `R=⌊log w/(2 log 12)⌋`: indeed

    log(1/e_{R−1}) = .001w + ((12^{R−1}−1)/11) log(2·10¹²) ≤ .005 w

for large w. Then a tends to zero, giving subpower levels and debts simultaneously with the growing length. Taking fixed a instead keeps an initial power-sized drop.

**Cost to payment.** These bounds do not extrapolate to a journey to one. In either version `∑_{i<R} δ_i/2 < .01a`, and (2) leaves the last debt above `p^{.99a}`. Even if one sustained the *first*, largest log drop `δ₀ L/2+log 2` each time, getting to one from `X₀` would require at least `aL/(δ₀ L/2+log 2)` such drops. In fact (1) or (15) budgets a finite total log drop even with an infinite numerical schedule. Taking a least root instead of the long lift destroys the next progression: its available length in units of the old modulus would be below one. Neither the cofactor boundary in §§5–7 nor the helper level of another history starts from the actual small debt so obtained. The next construction instead uses one last *long* lift and manufactures the anchor of a new level after that arrival.

## 10. From the actual path to a guarded minimum

We now combine the two mechanisms, with different parameters from the standalone cofactor version. Keep (15), but require `e_R≥w^−.1`; in particular any fixed length and fixed initial power in §9 work eventually. Since `log(1/e_R)≥12^R log 10`, this forces `R≤(1+o(1))log log w/log 12` and excludes **both** §9 examples with a varying a: neither the `exp(L^{1−c_R})` debts nor the `≫log log log p` length are obtained here. All debts, including c in (18), exceed `p^{w^−.1}` since `a_R>.99a`, `e_R≤a^{12}/(2·10¹²)` and the final factor is only `≍exp(.002⌈L^.35⌉)`. The regime still allows, for example,

    R=⌊log log w/(2 log 12)⌋,         a=w^{−.01/12^R},

by the last recursion of §9 (`log(1/e_R)=.01 log w+O(√log w)`). Then the length grows and all debts are subpower. Use

    n=⌈L^.35⌉,     X=X_R,     L^C₀≤Y≤exp(L^.16),     e=ν₂(1+Q).

Here n is not the earlier bank size `n_i`, and e is not a scale exponent. The constants `C₀,σ` are those of §6. The list and the bank P below are chosen before launch.

**Theorem.** Under these conditions the adaptive path in §9 can be required to have its final displayed debt b in `(X,2X]` admit a further full-credit Type II move with the following properties. This applies to every offered last b, keeping the type and root freedoms at all the R earlier transfers and at least the same branching lower bounds as §9. We replace the auxiliary divisibility `B_{R−1}|b` from §4, not any credit in (2).

* Choose a list of n shifts satisfying (9), now writing `m_j=(jp+1)/Q`. For each offered b at least one j in this list works. Choose such a j **after** b, then any class `ξ mod D` with `D≤Y^σ`, `(D,2Q f)=1` and `(m_j+ξ²,D)=1`, with f from §6. In particular every allowed D may be required to divide the next debt.
* There are `≥exp(.5n)` distinct c in that class with

      X exp(−.002n)<c≤2X exp(−.002n),      c odd,
      k=(1+Q c²)/j,       x=(p+k)/4=Q b V,      (c,b)=1.               (18)

  Here k is direct; `b V` is free of primes `≤exp(γ₁n)` for an absolute `γ₁>0`. The lift `G=x/Q=b V, d=Q, u=Q c` realizes credit x and debt c; (18) therefore pays **all of b in the coefficient**. The resulting triple is unpaid. Since `k/c→∞`, c is a least representative up to sign in its class (3), unlike the earlier long lifts. In fact c is the **unique minimum within a three-shape guard** over both types: `dv|Q`, i.e. `(d,v)=(1,1),(Q,1),(1,Q)`, or equivalently `G∈{x,x/Q}`. Requiring all primes of `dv` to be `≤exp(γ₁n)` gives exactly this narrow class since `b V` is rough. This minimum still applies if we impose the incoming credit requirement within that class. The direct level k here is new, of size `p^{2a_R+o(1)}`.

In this version a cheaper lift paying b must use a large prime of `b V` in **d or v**, not necessarily d, since v may divide `Q V`. No claim of unrestricted minimality. At this same k a solution at x would entail a debt-one lift (CHARGE §3), necessarily outside the guard. Relative to §§5–7, the predecessor is no longer an enormous cofactor. The new input is to **preselect primes that split for every shift simultaneously**, then spend their independent root signs only after finding a shift that splits on the unplanted part of b.

### 10.1. Independent shifts and a bank common to all of them

Adapt (12) with **no q restriction**, `M=8Q²`, `A=−p+4Q t₀`. Choose odd t₀ prime to Q with `4t₀ j≠1 mod Q` as there (`j≡−p⁻¹ mod Q` is predetermined). Thus `l≡C A⁻¹ mod M`, `C=(1+Q)/2^e`, still gives `(−Q/l)=1`, `Q∥jp+1`, and the same sieve gives `≫ Y/(φ(M) log² Y)` choices of l in `(Y,2Y]` satisfying (9). Partition this dyad into intervals of length at most `Y^σ`. Some interval contains at least n choices by `Y^σ≥L²⁰` and `Q≪L²`. Keep n from that interval. The m's are pairwise coprime: their common divisors divide `2^e(l−l′)`, since p is a unit at every m, and the m's are odd and rough through `Y^σ`. As `χ(m_j)=−1`, each has an odd-valuation prime, so every nonempty product of the `−m_j` is nonsquare.

Take P a product of n distinct primes `s∈(exp(100n),2exp(100n)]` with `(−m_j/s)=1` for **every** listed j. Project the n signs using Dirichlet GRH. At scale U in this dyad the principal log-weighted term has size `≍U/2^n`, against error `O(√U (n L)²)` since all conductor logs are `O(n L)`, and deleting primes of the product of the m's costs `O(n L)`. This suffices. In particular `log P≤101n²=o(e_R L)`.

### 10.2. Activation implies a useful root condition on most remaining cofactors

Consider b of the form `P h`, with `X/P<h≤2X/P` and h free of primes through `p^ρ`, `ρ=e_R/s₀`, where `s₀` is a sufficiently large absolute constant at least the sieve parameter s of §1. Apart from

    ≤(X/P) exp(−L^.34)                                               (19)

such integers h there is a listed j with `−m_j` a **unit square modulo h**. This deletion is on the whole dyad, before requiring any previous direct level.

Indeed h has at most `1/ρ=O(w^.1)` prime factors with multiplicity. For ordered prime tuples representing such h, sort the primes into dyadic boxes of scales at least `p^ρ/2`. We may count every tuple in each box, with repeats allowed and no ordering constraint, retaining only boxes meeting the size constraint. For a uniform prime in one box its n signs for `−m_j` have total variation distance `≤exp(−.3ρL)` from independent fair signs, counting zeros as failures. This follows by the same GRH projection as in §10.1, with partial summation for unweighted counts, even summing the error over `2^n` sign patterns. Here `n+log L=o(ρL)` and zeros cost `O(nL)` primes per box. Thus for r positions the fraction of tuples without an all-positive column is at most

    (1−2^−r)^n + r exp(−.3ρL) ≤ exp(−L^.345)

for large p since `r=O(w^.1)`. These are independent **draws of primes**, not a conditional independence claim about the factors of one integer. The number of boxes over all r costs `exp(O(w^{1.1}))`; the product of the upper endpoints in each retained box is at most `2^{r+1} X/P`. This proves (19); Hensel handles exponents.

## 11. Spacing the roots while excluding competitors

Fix a listed j. Impose at c the first and last conditions of (13) with the new M of §10.1, plus `c≡ξ mod D` (no q). Here W means `x/Q`, not §5's `x/B`. Thus `k≡A mod M`, `x=Q W`, `W=(m_j+c²)/(4j)` with W odd and prime to Q. It is also a unit at f and the primes of D. At l choose the root of (13) lifted to one class mod `l²` for which `l∤W`; this is possible by the linear variation used in §7. Now use §7's nonproportional marker argument for `dv|Q` instead of `dv|B`. In (14) the upper bound `a′≤Y³` still holds since `d,v≤Q, j≤Y²` and `Q≪L²`. Use `⌈100 log Y⌉` distinct primes in `(Y⁴,2Y⁴]` so they avoid every D and are coprime to all the other moduli. Here even the nonzero factors `a′` and `a′−v j` have absolute value below every marker, so no bad marker needs deleting in the nonproportional case. As there, exclude `m_j+c²≡0` at each marker. The resulting prescriptions form one progression modulo a number

    N₀≤exp(O(log² Y))=exp(o(n)).

We can use separate markers or residues for each j and each requested class; it suffices to fix one such progression per request before the spacing estimate. All its primes are below every prime factor of b. Type I with `dv|Q` is excluded at f. In II, `a′=v j` gives `d z²=v Q c²`, hence `z≥c` since `d≤Q`. Equality requires `(d,v)=(Q,1)` and fixes the lift. The `(2Q,2)` tie from §5 is impossible because x is odd. This proves uniqueness under the guard once W has been sieved.

**Spacing.** For each h satisfying the splitting test for j, choose one root of `−m_j` at h; take independent signs at all primes of P, giving `2^n` distinct roots c modulo b. Write `I=(X exp(−.002n),2X exp(−.002n)]`. For every additional integer `1≤u≤exp(.002n)` the distribution of these roots in I and any one specified class modulo `N_u=N₀ u` satisfies

    2^−n #{c in I in the class} = |I|/(b N_u) + O(exp(−.02n)).         (20)

This holds simultaneously at every j, class request and u, outside `≤(X/P) exp(−.1n)` values of h in the entire dyad. Only the implication where h is rough and the splitting test holds is asserted. In particular `(N_u,b)=1`.

To see this take a class representative `0≤ξ₀<N_u`, and the normalized root positions `[(c−ξ₀)/N_u]_b / b`, with least residues and modular division. At any frequency `1≤t≤exp(.02n)` the absolute Fourier coefficient is bounded by

    ∏_{s|P prime} |cos(2π t z_s (N_u h P/s)⁻¹ /s)|,

where `z_s` is a fixed root at s and the inverse is taken mod s. This bound does not see the h-root or the translation. Over all h in the dyad coprime to P its sum is at most `(1+o(1))(X/P) 2^(-n/2)`: count full periods modulo P and one more (`P²=o(X)`), then use independence over uniform units and the cosine second moment since each s exceeds t. By Markov at threshold `exp(−.1n)` for the product, the asserted exception bound follows even after summing over frequencies, u, n shifts and at most `Y^{2σ+o(1)}` requests: `−(log 2)/2+.1+.022<−.1`. Erdős–Turán gives (20), since `I⊂(N_u,b)` so all relevant representatives are the actual integers in I. No averaging of p or conditioning the Fourier estimate on a particular splitting pattern is used.

Sieve W free of primes `≤exp(γ₁ n)` with level `exp(.002n)`. At primes of `N₀` it is already a unit and at each other tested prime λ the forbidden classes of c have density at most `2/λ`; 2 was already handled. With the base class mod `N₀`, (20) gives exactly this product model main term times `|I|/(b N₀)` for each squarefree test u. Summing the errors by `∑_{u≤T}2^{ω(u)}≪T log(2T)` is negligible against `|I|/(b N₀ n²)`. Thus for sufficiently small absolute `γ₁>0` the dimension-two lower fundamental lemma and Mertens give at least `≫2^n |I|/(b N₀ n²)>exp(.5n)` choices. We have `b|W` by the root conditions and `(c,b)=1`. Since `k=(1+Q c²)/j`, `log Y=o(n)` and `a_R≥e_R≥w^−.1`, the sizes in §10 hold.

**Unpaid.** A payment by the displayed third term would require `c²|G` since `(c,pj)=1`. Here `G=W` and `4jW=m_j+c²`; therefore `c²|m_j`. For each j, the latter condition has at most `exp(O(L/w))` possible c by the elementary divisor bound; each leaves at most `exp(O(L/w))` possible b by `b|m_j+c²`. Discard every h occurring, for any j; this costs `o((X/P) exp(−L^.34))` by `a_R≥w^−.1`. No claim that c and W are coprime in this version. The guard follows since every permitted smooth `dv|x` must divide Q.

## 12. Paying the losses on the actual histories

At the last stage `i=R−1` of §9, after any permitted g and root choice (3), use `b=P h` in that class modulo `q=k_i`. The bank P is a unit there since its primes are below `p^ρ_i`. Also `ρ≤ρ_i`, by `s₀≥s` and `e_R=η_i²/2`. Thus h lies in a single unit class mod q, with no excluded small primes of q. The progression length is comparable to `X/(P q)≥p^{e_R/2}`. Sieve h rough through `p^ρ` by the dimension-one lower fundamental lemma with level `p^{e_R/4}` (rounding at most one per test; Mertens). There are

    ≫ X/(P K_i L)

choices. Different h give different b. Thin this stage by requiring at least `X/(P K_i L²)` **good** choices for each type, g and root class, where good excludes all of (19) and §11's losses. A failure at full span charges `≫ X/(P K_i L)` bad choices. Each h has at most `exp(L^.04)` preimages, by exactly §3's bound as quantified in §9: `k_i|1+αg b²`, and b determines the class. Thus the additional normalized loss at this stage is at most

    O(B_i L exp(L^.04) [exp(−L^.34) + exp(−.1n)]) = o(exp(−n_i)).

Here the first term covers (19) and the smaller payment discard; the second covers the exceptions to (20). The P in the progression count cancels against the normalization of the bad h count, **not** the parent cost `B_i`.

This counts each history only through its actual state, **not** assuming that the h remaining on a particular progression are typical. The backward viability calculation in §9 and the launch still hold without change to their bounds. The new last-stage threshold exceeds `p^{e_R/2}` eventually since `log P=o(e_R L)`. This proves the join.

**Remaining issue.** The extra arrow is from a selected last lift to a guarded least representative, not a way of supplying an unrestricted minimum at an arbitrary input. In particular it need not restore the long progression needed for §2, nor can one ask for `c=1` in the interval I. The bound excluding cheap competitors is useful only before a large factor of `W=b V` can enter `dv`. A debt-one lift or an exit at a different direct level still requires new divisor information.

## 13. A large factor outside the preceding debt is necessary for a cheap lift

**Stronger variant of §10.** Retain that theorem, changing the choice of f and P as below. There is an absolute `β>0` such that, at each offered receiving level k of (18), take **any** lift of either type with

    debt z ≤ exp(β n/4),     x=F d v,    d=(u,x/F),       k|v+αd z².

Reduce `d/v` to lowest terms, then remove all powers of primes dividing `Q P` in numerator and denominator. Call the resulting fraction `A/H`. Necessarily

    (i)  A H has a prime not dividing b,
    (ii) A H > T := X/(P exp(.02n)).                                  (21)

In particular (i) requires a prime of V larger than `exp(γ₁n)` **outside** the support of the incoming debt and Q, even allowing repeats of those primes in V. And `log T/log k=1/2+o(1)`; the factor `P` lost here has log of order `L^.70`, not of order n. At debt one the same assertions apply to **every** representation by a lift at this x. In particular these are restrictions on any ES solution using this direct denominator via CHARGE §3. They do not exclude ES at p or payment at other x. The following proof uses a sum over possible denominators A,H of a reduced ratio, *not* an upper bound on the number of unrestricted lifts counted with their multiplicities.

### 13.1. A prime in the receiving level invisible to every bank letter

Use `0<β<min(.0001,γ₁/5)` (first fix γ₁ sufficiently small for §11). In §10's request condition and everywhere in this variant replace §6's `L⁸`-scale f by

    exp(β n)<f≤2exp(β n),     f prime,    f≡1 mod 8,
    (Q/f)=1,      (p/f)=−1.

The §6 prime-character argument still applies. Require **every** prime in P to be 1 modulo f. This costs a factor `f−1` in the prime main term of §10.1 but leaves enough primes: the new modulus log is `O(n L)` and the GRH error per progression and sign pattern stays `O(√U (n L)²)`. Choose f **after** the list of shifts, avoiding their product (`O(n L)` excluded primes). Thus twists at f cannot cancel any nonempty product of the shift characters: each has an odd-valuation factor outside f. The signs at the large primes of h in §10.2 do not use f. Every allowed D has `D≤Y^σ<f`, so `(D,f)=1` is automatic; `(D,2Q)=1` is still required. The marker primes in §11 are now below f, the period `N₀≤exp((β+o(1))n)` replaces `exp(o(n))` and `f|N₀`; fix a single such progression per j and request. The unit test at f is unchanged. The discrepancy proof still holds: `N₀` has all prime factors below the factors of b, and `|I|/(bN₀)≫exp(−.003n)`, so the same sieve and lower bound

    ≫ 2^n |I|/(X N₀ n²)                                               (22)

apply. All deletions below are relative to the integer dyad of h; large P makes the normalization in the second deletion important.

Since `Q∥x` and each prime of P is 1 modulo f, we have for any such lift

    H Q^u₁ + α A Q^u₂ z² ≡ 0 mod f,      u₁,u₂∈{0,1},    u₁+u₂≤1.       (23)

Indeed `f|k` and `(k,x)=1`, so all cancellations are legitimate. If `A H=1`, type I fails at f by the signs; in II the dividend is positive and less than f by the z bound. Thus `A H>1`.

### 13.2. Retaining all the old primes, even to new powers

Suppose all primes in `A H` divide b. Then they divide h by definition. For an ordered factorization of h into r prime factors with multiplicity as in §10.2, `A/H` is a product of the r primes to integer powers of absolute value `≤1/ρ` since `A H≤x<p`. At least one power is nonzero. We may choose one index of occurrence for any repeated prime and set all its other powers to zero. Test all such exponent vectors and the choices in (23). Once the primes in every other position are fixed, (23) requires the prime in the selected nonzero position to lie in at most `1/ρ` classes modulo f: it specifies a nonzero signed power in the field. This remains an upper bound if any required coincidences among positions are dropped. No prime in h equals f by roughness.

Count all integers, not only primes, in each dyadic position as an upper bound, using the residue count for the selected position; its size is `≥p^ρ/2≫f`. Thus per box the fraction of total box volume used is `O(1/(ρf))` per test. Summing over the same boxes as in §10.2, the exponent vectors (`exp(O(w^.1 log w))`), the two types, the Q-exponents, and z, we discard at most

    (X/P) exp(−.6β n)

values of h for large p. This gives (i) at the remaining arrivals, independent of j and c.

### 13.3. Short ratios using any new primes

Fix j and a class request. Count candidate c, not h, before testing that a particular `b=P h` divides `m_j+c²`. Require `c∈I` in the fixed class modulo `N₀`, and `P|m_j+c²`. Each potentially bad c with `1<A H≤T` has `A H|W`, so

    A H | m_j+c²,        (A H,P N₀)=1,

because we removed the P factors, and W is a unit at every prime of `N₀`. All primes of `A H` exceed `exp(γ₁n)>f²`. A priori `(A H,m_j)` may exceed 1, in which case `2^{ω(A H)}` need not bound the number of roots modulo `A H`. We first remove such c.

First remove c with `r|c` for any prime `r|m_j` with `r≤T`. Since `(m_j,P)=1`, such r do not divide P. At primes of `N₀` the unit condition for W rules out `r|c` when `r|m_j`, since `(m_j,4j)=1`. For the other r, a global residue count using `P N₀ T≤|I|` and the `2^n` roots modulo P would pay an inverse power of Y for small r, insufficient against the earlier bank costs. Instead use the extra class freedom **inside the root spacing estimate** for the small r.

For `r≤exp(.001n)` charge such c directly at each h via (20) with `u=r`, before taking (22). The relative loss against (22) is `≪ n² L/Y^σ + n² L exp(−.017n)=o(1)`, since `Y^σ≥L²⁰` and `ω(m_j)≪L`. Thus (22) holds with these excluded in every request. For `exp(.001n)<r≤T` the preceding global residue count now costs

    ≪ (2^n |I|/(P N₀)) L exp(−.001n).

These are paid for along with the main deletion below. We may henceforth assume `(A H,m_j)=1`: otherwise a common prime divides c as well.

For each candidate pair A,H the CRT count for c in I with the required conditions is now at most

    ≪ (2^n |I|/(P N₀)) · 2^{ω(AH)}/(A H),

since all the primes of `A H` are odd, and `P N₀ A H≤|I|` absorbs rounding. For fixed α, z and Q-exponents in (23), the sum of the last weights over A,H is `O(L⁴/f)`. First consider `A>1`. For fixed H, (23) puts A in one unit class mod f. On `f²<A≤T` in that class,

    ∑ 2^{ω(A)}/A ≤ ∑ τ(A)/A ≪ L²/f.

In the divisor sum write `A=d₁ d₂`, double the terms with `d₁≤d₂` as an upper bound. Then `d₂>f`, and for fixed `d₁` the harmonic sum over this one class is `O(L/f)` by full periods or dyads. The other component H uses `∑_{H≤T}τ(H)/H≪L²`. In the remaining case `A=1`, we have `H>1`, and (23) puts H alone in one unit class mod f, so the same divisor estimate gives `O(L²/f)`. Summing over z and the bounded discrete choices in (23), including the deletion with large r, costs at most

    (2^n |I|/(P N₀)) exp(−.6β n)

bad c. Each c is linked to at most `2^{2/ρ}` possible h, since `h|m_j+c²<p²` and h is rough through `p^ρ`. Remove h losing at least half the lower bound (22). Dividing by (22), and summing over all n shifts and `Y^{2σ+o(1)}` requests, we lose at most `(X/P) exp(−.4β n)` values of h. The remaining c satisfy (21) and still number `≥exp(.5n)` for each eligible request.

Finally both h deletions are `o((X/P) exp(−L^.34))`; the §12 inverse and viability proof applies literally. This proves (21). The bound is on the reduced ratio, not the size of its individual fresh primes beyond the stated roughness. In particular no lower bound for a divisor count or payment at a prescribed prime is inferred.
