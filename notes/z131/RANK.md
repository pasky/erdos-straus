# RANK — paying a large debt on the Type I primary side

## §0

Result: At every sufficiently large hard prime a **power** drop from an unrestricted minimum H is possible into a Type I lift of credit H. That lift uniquely minimizes over **all credits supported on the old debt**, as well as over all credits up to a small power. A power-sized progression of choices before sieving allows planting the next bank, not its sign.

Label: PROVED relative to Bourgain–Garaev, *Sumsets of reciprocals in prime fields and multilinear Kloosterman sums*, [Theorem 8](../../sources/lit2026/arxiv-1211.4184-bour-gar-reciprocals.pdf), Dirichlet GRH (external Lean check reported in [z84 LIT_SCOUT](../z84/LIT_SCOUT.md) §2, unrefereed; deductions not formalized), its usual prime-character estimate and least quadratic nonresidue bound, PNT, Mertens, lower fundamental lemma in fixed dimension, CRT, Hensel, reciprocity and [CHARGE](../z129/CHARGE.md) §3 (elementary lock). No effective onset. The inverse arc is adapted from [OVERLAP](../z88/OVERLAP.md) §10, [WILD2](../z122/WILD2.md) §10; rank deletion from [SWAP](../z128/SWAP.md) §4. No use of an estimate for a single short interval sum of inverses.

Scope: Only **one** drop. The recipient minimum is restricted: a fresh prime of the denominator could give a cheaper lift. No compactness at the source, no assertion about global minima over levels, no solution, no disproof.

Review: none.

Triage: NULL (partial descent only).

STATUS delta: none.

|Screen|Where|
|---|---|
|F1 odd squares|No negative letter Q or initial split prime 3 mod 4 at a unit square.|
|F2 numerator eight|The square coefficient 4 and label 3 mod 4 are used. No extra even factor or prediction for 131,241.|
|F3 composites|Prime p used for the inverse sum, character projections and lock. No prediction for 4545.|
|F4 restricted|Not an integral triple, much less ★, López or II₁. No restricted prediction at 409,2521,3361.|

All sampling holds p fixed, including near squares. The power counts are of unpaid lifts, not solutions. The final divisor test remains tied to the level.

## 1. Statement

Let p be prime in the six Mordell classes. At a direct level `0<k<p`, `k≡3 mod 4`, `x=(p+k)/4`, use [SIGN](../z129/SIGN.md) §1's lifts

    T=1 (I) or p (II),     G|x,   u>0,    k|T+4Gu²,
    d=(u,x/G),     credit Gd,     debt u/d.

All variables are positive integers; coefficients need not be squarefree in comparisons. Set

    L=log p,   w=log L,   α=2/19,   δ=.00004,   η=δ/8.

**Theorem.** For an absolute `0<c<η` and every sufficiently large p, there are `≥p^{α−δ−o(1)}` distinct squarefree H of size `p^{α+o(1)}` such that:

* A first direct level has unrestricted minimum debt H, exhibited by a Type II lift of credit 1.
* There are `G|H`, `t≍H p^{−δ}` and `λ=(pt+1)/(4H)` integral, all fixed for this H. Put `D=H/G, Y=H p^{−δ/2}`. For **every** `M≤p^c` there is a prime f such that for each class `v mod M` with `(λ+Dv²,M)=1`, there are `≫Y/(Mtf L²)` distinct b with

      Y<b<2Y,      b≡v mod M,     k=(1+4GD²b²)/t,     x=H V.

  Here `f=L^{O(1)}` and the count is `≥p^{δ/2−c−o(1)}`. In particular one may always require `M|b`. At this direct k the displayed Type I lift `G,u=Db` has **credit H, debt b** and uniquely minimizes over both types and all lifts whose credit divides a power of H **or** is at most `p^c`. In fact `(V,H)=1` and every prime of V exceeds `p^c`: any other lift of debt at most b must put such a prime into its credit.

The gains compared with [CHARGE](../z129/CHARGE.md) §§2,4 are in the combination of the small **Type I primary** `t<H`, the exact credit and guard at the recipient, and the freedom in b. CHARGE §2 already achieves a power drop to a lift of each type, while CHARGE §4 has the much stronger **unrestricted** lock at a Type II recipient with a subpower drop. Here `k=p^{3α+o(1)}` is larger than H by a power, unlike the small direct recipient of CHARGE §2. The first minimum is large by design, not a minimum over levels.

## 2. A short inverse with full sign rank

Write `χ=(·/p)` and take Q the least nonresidue, a prime `11≤Q≪L²` as in SWAP §2. Choose a prime `t₀∈(L¹²,2L¹²]`, `t₀≡3 mod 8`, `t₀≡1 mod Q`, with `(−p/t₀)=1`. Project by progression characters and the quadratic sign: the main log weight `≫L¹²/Q` dominates `O(L⁸)` from the GRH prime-character error `O(√Z log²(Z·modulus))` at scale Z. The twist is nonprincipal by ramification at p. Fix B the product of `m=⌈100w⌉` distinct primes in `(L⁴,2L⁴]` avoiding `t₀+1`. Set `P=QB=p^{o(1)}`.

Let `N=p^{1/19}`. Use

    H=P a₁ a₂,       N/2<a₁,a₂≤N,       a₁,a₂ distinct primes.

Use a prescribed unit class mod `t₀` for each prime so that `p+4H²≡0 mod t₀` (choose the product class using a split root). The count A of ordered pairs is `≫N²/L²⁶` by the same GRH estimate. At `k₀=(p+4H²)/t₀` we have `k₀≡3 mod 4, 0<k₀<p`. With `x₀=(p+k₀)/4`,

    t₀ x₀ = p(t₀+1)/4+H²,       (x₀,H)=1

by the choices of the primes. [CHARGE](../z129/CHARGE.md) §3 applies with `R=H², W=H, x₀/k₀=p^{o(1)}` since both left sides of (2) there are `≤p^{8α+o(1)}=o(k₀)`. This gives the asserted unrestricted lock.

Take `λ` the positive inverse of `4H mod p` below p and require

    p^{1−δ}<λ≤2p^{1−δ},       t=(4H λ−1)/p.                         (1)

Thus `t≡−p⁻¹ mod 4H`, `t≡3 mod 4`, and `t≍T₀:=PN² p^{−δ}`. We show that `≫A p^{−δ}/L²` pairs satisfy (1), with `(λ,H)=1`, and **both λ and t free of primes through `p^{2c}`**, for sufficiently small absolute c.

For arbitrary restrictions on the two primes separately, Theorem 8 of Bourgain–Garaev on `[1,⌊N⌋]²` gives at any nonzero frequency modulo p

    |Σ exp(2πi j λ/p)| ≪ N² p^{−.00025}.

Indeed use both moment parameters 10; the factor `(N⁹/√p + √p/N¹⁰)^{1/100}` saves `1/3800` in the exponent before log losses. Excluding the diagonal costs `O(N)` more, absorbed. For squarefree `a≤p^η`, fix `a₁,a₂ mod a` and test `a|λt`. At each prime `r|a` the allowed classes for divisibility are `λ≡0` or `λ≡(4H)⁻¹ mod r`, the latter only if `r∤4H`. Here the number depends only on `r|2P` or not. For each simultaneous class of λ mod a in (1), Fourier completion in `ℤ/p` costs `O(L)` times the displayed bound (a finite progression, by the geometric-sum bound). Its zero frequency contributes the fraction `p^{−δ}/a+O(1/p)` of the restricted pair count. Summing the at most `a³` choices gives the sieve main term

    A p^{−δ} β(a),      β(r)=1/r if r|2P,  2/r otherwise,

with multiplicative β. The total absolute error through this level is `≪p^{4η} L N² p^{−.00025}=o(A p^{−δ}/L²)`. Mertens gives dimension at most two and lower product `≫1/L²`; the lower fundamental lemma applies with `η/(2c)` sufficiently large.

Only the two large primes can still divide λ. For each possible `a_i`, the congruence `pt≡−1 mod a_i²` allows at most one t, since `t≪T₀=o(N²)`. Each t has `O(1)` ordered pairs since both primes divide `pt+1` and exceed `N/2`. The loss `O(N)` is negligible.

**Rank.** The sign columns of the primes dividing P span the full binary space at the distinct prime divisors of t, after a further negligible deletion. Indeed for any odd prime `r|P`, reciprocity gives

    (r/t)=(−t/r)=(p/r)=χ(r).

In particular the Q sign is negative. Failure implies a squarefree divisor `h>1` of t with `(r/h)=1` for every letter; `h≠t`. Put `s=min(h,t/h)`. Then `p^{2c}<s≪√T₀`, and the B letters have either all positive signs at s or the profile `χ(r)` there. For each dyad and fixed `s mod 4`, reciprocity restricts s to at most `2φ(B)/2^m` classes mod B. Counting full periods and one more costs a proportion `O(2^{−m})` since `B=p^{o(1)}`. Each such s permits `O(T₀/(sP))` possible t by `s|t`, `t≡−p⁻¹ mod 4P` and coprimality. With the bounded multiplicity per t this loses `O(T₀ L/(P 2^m))=o(A p^{−δ}/L²)`. Thus the desired number of H survives.

## 3. Planting b and guarding H

Choose a squarefree `G|P` with `−G` square at every prime of t, and put `D=H/G`. There is a unit root class for b mod t making `1+4GD²b²≡0 mod t`, by prime-power lifting. Given M, also choose a prime `f≡1 mod 4` not dividing M, exceeding `L³`, of size `L^{O(1)}`, with

    (p/f)=−1,      (r/f)=1 for every prime r|H.

Indeed expand the sign projectors, including that for `−1`. The signs are independent as characters since the odd primes and −1 are independent modulo rational squares. At scale `L^{200}` the main log weight `≫L^{200} 2^{−m}` dominates `O(L^{102})` from GRH since `m=⌈100w⌉` and the conductors divide `4pH`; apply on a dyad there, avoiding the `O(L)` prime factors of M. In particular f divides neither λ nor t. Fix a unit root class for b mod f as well. Then `f|k` in §1, forbidding Type II for **every** coefficient supported on H.

The formulae are

    k=(1+4GD²b²)/t,      t x=H(λ+D b²),      V=x/H=(λ+D b²)/t.        (2)

Thus `V` is integral by `(t,H)=1`, and `k≡3 mod 4`. We have `k=p^{3α+o(1)}` and `0<k<p`. For each prime dividing H but not D, the second term in `λ+D b²` need not vanish; we will use the sieve there. At primes of D the first term is a unit.

Impose the requested class mod M. Since `(M,tf)=1`, the progression now has length `W+O(1)` with `W=Y/(tfM)≥p^{δ/2−c−o(1)}`. Sift V free of primes `≤p^c`. At primes of M this is automatic by the class hypothesis, and at f by `f|k`. At every other such r the forbidden fraction is the number of roots of `λ+D b²≡0 mod r` divided by r. There are at most two roots (at most one at 2), since λ is a unit, and zero roots if `r|D`. The total remainder through level `p^η` is `≪∑_{a≤p^η}2^{ω(a)}≪p^η L`, by CRT. The same dimension-two lower sieve gives `≫W/L²` survivors.

This ensures `(V,H)=1`: all the primes of P are sifted, and `a₁a₂|D`. Remove b sharing any prime with λ. Each such prime is above `p^{2c}` and prime to `tfM` by (1), so costs `O(W p^{−2c}+1)` choices, and there are `O_c(1)` primes. Now `(b,V)=1` by (2). The credit and debt are exactly H and b.

**Guard.** Any competing credit supported on H or at most `p^c` divides H, since x is HV with V rough and coprime to H. Write this credit as `C=G′d′`, and suppose the debt `h≤b`. Only Type I is possible by f, so

    t′=(1+4G′d′²h²)/k ≥ 1,      t′≡−p⁻¹≡t mod 4C.                 (3)

Indeed `k≡−p mod 4C`. Thus `1+4C² b²≥k>4H² b²/(Gt)`, forcing `C≫H/√(Gt)`. This exceeds `P N` by a power since `t≍H p^{−δ}` and `P,G=p^{o(1)}`. Consequently `C` contains **both** large primes. Then `t<4C`, and also `t′≤Gt<4C` by (2), `C≤H` and `P=p^{o(1)}`. Equation (3) forces `t′=t`. Hence `G′(d′ h)²=G(Db)²`. Both coefficients are squarefree since they divide H, so the two lifts are identical. ∎

This block does not show that a minimizing credit *must* be supported on H. Even a single prime from V invalidates the argument forcing both large primes into C. Nor does an arbitrary allowed residue prescription in the b progression force the sign of `4bs−1` at p. The progression has power size but modulus about `H p^{−δ}`, far above the square-root range for a GRH progression argument at that scale.
