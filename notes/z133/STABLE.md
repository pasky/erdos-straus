# STABLE — a viable set for the short direct level

## §0

Result: At each sufficiently large hard prime, for any fixed R one has R strict **power-factor** whole-debt drops at **exhibited** lifts; the first debt is an unrestricted minimum, the subsequent lifts have **full credit** and are **not** minima. Every surviving arrival before the last drop has many continuations even if its next type is specified there. All levels after launch can lie below `p^ε` for any fixed ε>0.

Label: PROVED relative to Dirichlet GRH (external Lean verification reported in [z84 LIT_SCOUT](../z84/LIT_SCOUT.md) §2; unrefereed; deductions not formalized), the GRH prime-character estimate and least-nonresidue bound, quadratic reciprocity, [CHARGE](../z129/CHARGE.md) §3, van der Corput differencing and second-derivative test, Erdős–Turán, Mertens, lower fundamental lemma in dimension three, CRT and Hensel. No Hughes, (Q), Selberg or prime-values hypothesis. No effective onset or priority claim.

Scope: At fixed p, not over primes. The invariant is for a selected subset, not arbitrary prescribed debts. Only numerical divisibility is carried; no fixed denominator or cumulative credit. Not an iteration of unrestricted minima, payment, or ES.

Review: none.

Triage: NULL (pointwise partial transfer).

STATUS delta: none.

|Screen|Where|
|---|---|
|F1 odd squares|No negative letter Q or split launch prime 3 mod 4 at a unit square.|
|F2 numerator eight|Use 4 square, `k=4x−p`, reciprocity at `k≡3 mod 4`; no even-factor prescription or result for 8/131 or 8/241.|
|F3 composites|Prime p used for the signs and gcds. No prediction at 4545.|
|F4 restricted|Not even an integral solution, much less ★, López or II₁ at 409,2521,3361.|

All sampling, also at near squares, fixes p. The large counts are of **unpaid** states. We beat the inverse multiplicity cost of [DILATE](../z131/DILATE.md) §§2–3 by roughness on both sides, a small menu of corrections, and a real reciprocal estimate on each *lifted* progression. The long progression is paid for by giving up minimality. No control of a final divisor in its tied class (FRONTIER B2).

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

Thus `log B_i≤31 w n_i=O_R(w^{i+2})`. The arrivals are states `(k_i,b_i,V_i)` of (2) with `B_i|b_i`; `b_i/B_i`, `V_i` and `k_i` have no prime factors through `p^ρ_i`, `ρ_i=η_i/s` for a sufficiently large absolute constant s. We thin the states backwards in §4. At any retained state, for either `α=p/T`, a product g of at most `⌈1/ρ_i⌉` bank primes makes `−αg` square at every prime of `k_i`. Use **any** such g and any one root class

    1+αg c² ≡ 0 mod k_i.                                              (3)

There are many allowed next debts c in that class. For each, the DILATE §2 reading is

    G=x_i/g,    u=g c,    d=g,    credit=x_i,    debt=c.

Indeed `4x_i≡p mod k_i` gives the original congruence, and the gcd is exact. This releases all earlier slots. The actual *lift* is important: `c>k_i`, so even its least representative up to sign gives a cheaper lift with this same g. In particular these are not the minima required in [SMOOTH](../z132/SMOOTH.md) §1.

## 2. A real reciprocal estimate from each root class

At stage i abbreviate `X=X_i, K=K_i, e=e_i, η=η_i, δ=δ_i, B=B_i`. Put `q=1` if `i=0`; otherwise take **any** preceding level `K_{i−1}<q≤2K_{i−1}` rough through `p^ρ_{i−1}`, thus coprime also to the new B. Fix any unit class `z mod q` (no restriction at 1). We count states

    b=B m ∈ (X,2X],      m≡z mod q,     K<k=4BmV−p≤2K,               (4)

requiring all `m,V,k` rough through `p^ρ_i`. Uniformly the count is

    ≫ K/(B q L³).                                                     (5)

This also applies after an arbitrary root choice (3) at q, by taking `z≡c/B mod q`. The following proof gives the needed uniformity in the short progression, not just for unconditioned b.

For `1≤A,J≤p^η` with `(q,A)=1` put m in one further class modulo A, and V in one class modulo J. All sieve moduli A below satisfy this because `ρ_i<ρ_{i−1}` at `i>0`. Write `N=X/(B q A)=p^{e+O(η)+o(1)}`. The count before roughness is

    K log 2/(4Bq A J) + O(N p^(−18η)).                              (6)

Indeed for each m difference the two floors for V. The sum of the unrounded lengths is the displayed main term with error `O(K/(XJ))` by integrating `1/m` on the progression. For either rounding error take frequencies `1≤h≤p^(20η)` and the phase, up to translation,

    f(t)=h(p+jK)/(4JB(m₀+q A t)),      j=1,2,

where `m=m₀+q A t` runs over the progression in range. Its derivative of order `D=⌊(1−a_i)/e+.5⌋+1` has constant sign and magnitude comparable to `F N^(−D)`, with `F=h p/(J X)` (constants may depend on a,R). Apply `D−2` van der Corput differencings with positive shifts at most `H=⌊p^{e/(100D)}⌋`. On every resulting interval the second derivative has magnitude comparable to `F N^(−D)` times the product of those shifts, by repeated integration. In particular it lies between `p^(−1.55e)` and `p^(−.4e)` for large p: `D−(1−a_i)/e∈[.5,1.5]`, `N≥p^{e−η−o(1)}`, `N≤p^{e+o(1)}`, and `(D+21)η<.001e`.

The ordinary second-derivative bound (`≪N√λ+1/√λ` at magnitude comparable to λ) thus saves at least `p^(.18e)` relative to N. Iterating the normalized van der Corput inequality, each squared bound costing `O(1/H)` plus a constant times the next bound, saves at least `p^(100η)` eventually: `e/(100D·2^(D−2))>100η`. The shifted intervals have length `N+O(DH+1)`. Erdős–Turán gives discrepancy `O(p^(−19η))`, enough for summing the fractional parts and proving (6).

At each prime `r≤p^ρ_i` the densities for the failure `r|m V k` on independent digits of m,V are

    2/r−1/r²  if r|2B,       3/r−2/r²  otherwise.

This uses `r∤p` and counts `4BmV≡p` only on units. They multiply by CRT. Through level `p^η`, expand each squarefree test by at most `p^(2η)` pairs of classes and use (6) with `A=J` the test modulus. The sum of errors is `≪X p^(−15η)/(Bq)=o(K/(B q L³))`. The densities are below 1 and at most `3/r`, giving a dimension-three upper product bound and a lower product `≫L^−3` by Mertens (handle 2 and 3 separately). The fixed-dimensional lower fundamental lemma for sufficiently large s proves (5).

## 3. Global sign deletion and inverse bound

Choose Q the least nonresidue, `Q≪L²` by the GRH bound, necessarily odd. At each stage abbreviate `n=n_i, B=B_i`, take the other n bank primes distinct in `(L²⁰,2L²⁰]`, and write `P=B/Q`. The supply follows from the prime number theorem for each fixed R. In the entire state space at stage i, with **no** incoming root condition, the number of states where the Legendre columns of B at the distinct prime divisors of k fail to span the full binary space is

    ≪ (K_i/B) L 2^(−n).                                              (7)

Indeed `(r/k)=(−k/r)=(p/r)` for every `r|B` prime, by reciprocity and `k≡−p mod 4B`; in particular `(Q/k)=−1`. A missing direction gives a nontrivial squarefree `h|k` with `(r/h)=1` throughout B. Thus `h<k` even at nonsquarefree k. Put `f=min(h,k/h)`; it lies between `p^ρ_i` and `√(2K_i)`. The signs `(r/f)` on the n primes of P are all +1 or equal the prescribed profile `(p/r)`. On each dyad, after fixing f modulo 4, reciprocity permits a fraction `O(2^−n)` by counting periods modulo `4P` (the dyad scale exceeds P by a power). Each f gives `O(K_i/(B f))` possible k by `f|k` and `k≡−p mod 4B`, since `(f,B)=1` and `B√(2K_i)=o(K_i)`. Summing the dyads gives (7) for k. For each k, `x/B=mV` is rough through `p^ρ_i` and below p, hence has at most `2^{1/ρ_i}` divisors. This costs a constant for states. This rank argument is as in [SEAM](../z132/SEAM.md) §4 without its markers.

With full span, at most `⌈1/ρ_i⌉` columns suffice for any target since `k_i<p`. This gives g in §1 and Hensel gives (3). The number of allowed products g is at most `(n+2)^{O(1/ρ_i)}=L^{o(1)}`. Conversely **fix a child state** at `i+1<R`, in particular its debt `c=b_{i+1}`. For each α,g the preceding k must divide the single integer `1+αg c²<p³`. Since all its prime factors exceed `p^ρ_i`, such k have at most `2^{3/ρ_i}` possibilities (take divisors of the rough part). For each k the state count is bounded as in (7), and c fixes the chosen root class there. Thus the number of preimages including all choices of type, g and root class is `L^{o(1)}`. This is a count under the same unweighted law as (5).

## 4. Viability and launch

At `R−1` retain all full-span states. For any choice of type, g and root class in §1, take `B_{R−1}|c` in the last dyad; CRT gives `≫X_R/(B_{R−1} K_{R−1})` choices. For `i=R−2,…,0` retain a full-span state only if **for every** allowed type, g and root class it has at least

    K_{i+1}/(B_{i+1} K_i L⁴)

retained child states at `i+1`, meaning (3) holds for the child's `b_{i+1}`. Different child states of a given parent have different `b_{i+1}` since the interval for V in (4) has length below 1. The displayed threshold exceeds `p^{e_{i+1}/2}` eventually by (1), as does the last-stage CRT bound.

Let `U_i` be the number of discarded states divided by `K_i/B_i`. By (5) with `q=k_i`, for a failure at full span some choice has `≫K_{i+1}/(B_{i+1} K_i L³)` discarded children. There are `U_{i+1} K_{i+1}/B_{i+1}` discarded children in the entire stage, each of inverse multiplicity `L^{o(1)}` by §3. Thus there are `≪U_{i+1} K_i L^{3+o(1)}` such failures, **before** normalization. With the last term omitted at `R−1`,

    U_i ≪ L 2^(−n_i) + B_i L^{3+o(1)} U_{i+1}.

The factor `B_i` here is essential (omitted in the first pin, where a common bank would not work). Backward induction gives `U_i≤exp(−.5 n_i)`: the first term is negligible at that scale, and `log B_i−.5 n_{i+1}≤−19 w n_i`. Thus `U₀=o(L^−16)`. This thinning does not use independence after any selection.

Finally set `B=B₀` and choose a prime `t∈(L¹²,2L¹²]`, `t≡3 mod 4`, `t≡1 mod Q`, `(−p/t)=1`. This uses the GRH prime-character bound in the progression: the main log weight `≫L¹²/Q` dominates `O(L⁸)` since the twist ramified at p is nonprincipal. At stage 0 restrict `m` to one unit class modulo t with `t|p+4(Bm)²`, possible as `(t,B)=1`. We have `≫K₀/(Bt L³)` states even then. Indeed apply §2 with `q=t=p^o(1)` instead of 1, omitting t from the sieve. The progression estimate is unchanged for the remaining tests, since `N=p^{e₀+O(η₀)+o(1)}` still holds. Also `t∤m`; to exclude `t|Vk` use the two forbidden classes of V modulo t and (6) alone with `A=1,J=t`, costing `O(K₀/(Bt²))`, negligible. Since `t≤2L¹²`, removing the discarded states still leaves at least `K₀/(B L¹⁶)` states. For each k there are only constantly many states by §3; hence even the number of different k exceeds that bound eventually. At any such retained initial state `b₀=B m`, roughness of m and the bank choices give `(b₀,(t+1)/4)=1`. Set

    k_*=(p+4b₀²)/t,      x_*=(p+k_*)/4.

This is a direct level since `t≡3 mod 4`, `p≡1 mod 4`, `4b₀²=o(p)`. Then `t x_*=p(t+1)/4+b₀²`, so `(x_*,b₀)=1`. The lift `T=p,G=1,u=b₀` has credit 1 and debt `b₀`. By CHARGE §3 it is the unique unrestricted minimizer there: `x_*/k_*=p^o(1)` and both left sides of its (2) are `≤p^{8a+o(1)}=o(k_*)`.
