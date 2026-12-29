# RANK — paying a large debt on the Type I primary side

## §0

Result: At every sufficiently large hard prime a **power** drop from an unrestricted minimum H is possible into a Type I lift of credit H. That lift uniquely minimizes over **credits coprime to the cofactor V**, equivalently credits dividing H, including every credit up to a small power. The new debt b may be prescribed in any admissible class modulo `M≤p^c` (e.g. `M|b`); the sign of `4bs−1` at p is not controlled.

Label: PROVED relative to Bourgain–Garaev, *Sumsets of reciprocals in prime fields and multilinear Kloosterman sums*, [Theorem 8](../../sources/lit2026/arxiv-1211.4184-bour-gar-reciprocals.pdf), Dirichlet GRH (external Lean check reported in [z84 LIT_SCOUT](../z84/LIT_SCOUT.md) §2, unrefereed; deductions not formalized), its usual prime-character estimate and least quadratic nonresidue bound, PNT, Mertens, lower fundamental lemma in fixed dimension, CRT, Hensel, reciprocity and [CHARGE](../z129/CHARGE.md) §3 (elementary lock at `8c30c331b`). No effective onset. The inverse arc is adapted from [OVERLAP](../z88/OVERLAP.md) §10, [WILD2](../z122/WILD2.md) §10; rank deletion from [SWAP](../z128/SWAP.md) §4. No use of an estimate for a single short interval sum of inverses.

Scope (§§1–3): Only **one** drop. The recipient minimum is restricted: a fresh prime of the denominator could give a cheaper lift. No compactness at the source, no assertion about global minima over levels, no solution, no disproof.

Result (§§4–7): Separately, with a power-saving exceptional count, at primes `p≡1 mod 8` there are arbitrarily many fixed **power drops** between unrestricted direct minima, starting II → I → II. This time the guard is removed at I and the next favorable label forced at the actual successor. The input varies and the final debt is still a power. No ES conclusion or improvement to its exceptional set.

Label (§§4–7): PROVED relative to Dirichlet GRH as above, the prime number theorem in fixed progressions, GRH prime-character bounds, Mertens, lower fundamental lemma in fixed dimension, CRT, elementary divisor bounds, Chebyshev's inequality, CHARGE §3 and [SIGN](../z129/SIGN.md) §5's elementary chain identities. No effective onset.

Scope (§§4–7): Relative to Dirichlet GRH, for each fixed `r≥1`, almost all primes `p≡1 mod 8` in `(X,2X]`, not a prescribed prime. The saving `σ_r` tends to zero as r grows and the terminal debt is `≍X^γ`, not 1.

Review: Cross-lab Opus, all ACCEPT-WITH-FIXES.

* At `3545f7d20`, [A](../../data/z131/xreview/REVIEW_RANK_OPUS.md) `1bd9416ed` and [B](../../data/z131/xreview/REVIEW_RANK_OPUSB.md) `7c4382683` checked §§1–3 by hand, including the guard, CHARGE hypotheses, BG Theorem 8 statement and analytic exponent budgets. A replayed 21,931 level identities and examined 716 competitors; B exhaustively checked the guard at 2,200 planted recipients.
* At `2c4f6acb9`, [C](../../data/z131/xreview/REVIEW_RANK_OPUSC.md) `c97330eb3` and [D](../../data/z131/xreview/REVIEW_RANK_OPUSD.md) checked §§4–7 (C: transfer at exponent level, also key steps of §§1–3; D: line by line) and both caught the missing `t≡3 mod 8` condition. C replayed the parity failure, §5's deterministic cases on 3,601 instances, 59 tail and 8 initial locks, and 862 reciprocity tests. D tested 400 parity and 300 minimum examples.
* [E](../../data/z131/xreview/REVIEW_RANK_OPUSE.md) `7770acd9d` verified the repair at `c738f1fb6` and its downstream 2-adic uses, not the rest of the proof; replays included 600 parity tests and 176 toy minima (one fresh-factor tie). The reports are separate commits, not in the reviewed trees. No numerical replay of the asymptotic supplies, independent proofs of the external analytic inputs, onset or priority audit. Subsequent clarifications not separately reviewed.

Triage: NULL (partial descent only).

STATUS delta: none.

|Screen|Where|
|---|---|
|F1 odd squares|No negative letter Q or initial split prime 3 mod 4 at a unit square. Nor a successful unit digit on the tail of §4.|
|F2 numerator eight|The square coefficient 4 and label 3 mod 4 are used. No extra even factor or prediction for 131,241.|
|F3 composites|Prime p used for the inverse sum, character projections and lock. No prediction for 4545.|
|F4 restricted|Not an integral triple, much less ★, López or II₁. No restricted prediction at 409,2521,3361.|

In §§1–3 all sampling holds p fixed, including near squares; §§4–7 **average over p**. The power counts are of unpaid lifts, not solutions. The final divisor test remains tied to the level.

## 1. Statement

Let p be prime in the six Mordell classes. At a direct level `0<k<p`, `k≡3 mod 4`, `x=(p+k)/4`, use [SIGN](../z129/SIGN.md) §1's lifts

    T=1 (I) or p (II),     G|x,   u>0,    k|T+4Gu²,
    d=(u,x/G),     credit Gd,     debt u/d.

All variables are positive integers; coefficients need not be squarefree in comparisons. Set

    L=log p,   w=log L,   α=2/19,   δ=.00004,   η=δ/8.

**Theorem.** For a sufficiently small absolute `c>0` (`c<η`, with `η/(2c)` sufficiently large) and every sufficiently large p, there are `≥p^{α−δ−o(1)}` distinct squarefree H of size `p^{α+o(1)}` such that:

* At `k₀=(p+4H²)/t₀`, with `t₀` as in §2, the unrestricted minimum debt H is attained uniquely by the Type II lift of coefficient and credit 1 with `u=H`.
* For each such H one can fix a squarefree `G|P` (where `P|H` is defined in §2) and `t≍H p^{−δ}` with `λ=(pt+1)/(4H)` integral. Put `D=H/G, Y=H p^{−δ/2}`. For **every** `M≤p^c` there is a prime f, allowed to depend on M, such that for each class `v mod M` with `(λ+Dv²,M)=1`, there are `≫Y/(Mtf L²)` distinct b with

      Y<b<2Y,      b≡v mod M,     k=(1+4GD²b²)/t,     V=x/H∈ℕ.

  Here `f=L^{O(1)}` and the count is `≥p^{δ/2−c−o(1)}`. In particular one may always require `M|b`. At this direct k the displayed Type I lift `G,u=Db` has **credit H, debt b** and uniquely minimizes over both types and all lifts with **credit coprime to V**. Since `(V,H)=1` and every prime of V exceeds `p^c`, this class is exactly the credits dividing H, equivalently those supported on H, and contains all credits `≤p^c`. Any other lift of debt at most b must put a prime of V into its credit.

The gains compared with [CHARGE](../z129/CHARGE.md) §§2,4 are in the combination of the small **Type I primary** `t<H`, the exact credit and guard at the recipient, and the freedom in b. CHARGE §2 already achieves a power drop to a lift of each type. In contrast [SIGN](../z129/SIGN.md) §1 and CHARGE §4 have the stronger **unrestricted** lock at a Type II recipient with respective guaranteed drop factors of constant size and `exp(c′ log p/log log p)` for some `c′>0`. Here `k=p^{3α+o(1)}` is larger than H by a power, unlike the small direct recipient of CHARGE §2. The first minimum is large by design, not a minimum over levels.

## 2. A short inverse with full sign rank

Write `χ=(·/p)` and take Q the least nonresidue, a prime `11≤Q≪L²` as in SWAP §2. Choose a prime `t₀∈(L¹²,2L¹²]`, `t₀≡3 mod 4`, `t₀≡1 mod Q`, with `(−p/t₀)=1`. The class at Q ensures `Q∤t₀+1` for the first lock. Project by progression characters and the quadratic sign: the main log weight `≫L¹²/Q` dominates `O(L⁸)` from the GRH prime-character error `O(√Z log²(Z·modulus))` at scale Z. The twist is nonprincipal by ramification at p. Fix B the product of `m=⌈100w⌉` distinct primes in `(L⁴,2L⁴]` avoiding `t₀+1`. Set `P=QB=p^{o(1)}`.

Let `N=p^{1/19}`. Use

    H=P a₁ a₂,       N/2<a₁,a₂≤N,       a₁,a₂ distinct primes.

Use a prescribed unit class mod `t₀` for each prime so that `p+4H²≡0 mod t₀` (choose the product class using a split root). The count A of ordered pairs is `≫N²/L²⁶` by the same GRH estimate (Siegel–Walfisz would suffice for this count). At `k₀=(p+4H²)/t₀` we have `k₀≡3 mod 4, 0<k₀<p`. With `x₀=(p+k₀)/4`,

    t₀ x₀ = p(t₀+1)/4+H²,       (x₀,H)=1

by the choices of the primes. [CHARGE](../z129/CHARGE.md) §3 applies with `R=H², W=H, x₀/k₀=p^{o(1)}` since both left sides of (2) there are `≤p^{8α+o(1)}=o(k₀)`. This gives the asserted unrestricted lock, unique since CHARGE's gcd parameter is 1.

Take `λ` the positive inverse of `4H mod p` below p and require

    p^{1−δ}<λ≤2p^{1−δ},       t=(4H λ−1)/p.                         (1)

Thus `t≡−p⁻¹ mod 4H`, `t≡3 mod 4`, and `t≍T₀:=PN² p^{−δ}`. We show that `≫A p^{−δ}/L²` pairs satisfy (1), with `(λ,H)=1`, and **both λ and t free of primes through `p^{2c}`**, for sufficiently small absolute c.

For arbitrary restrictions on the two primes separately, Theorem 8 of Bourgain–Garaev on `[1,⌊N⌋]²` gives at any nonzero frequency modulo p

    |Σ exp(2πi j λ/p)| ≪ N² p^{−.00025}.

Indeed `jλ≡j(4P)⁻¹a₁⁻¹a₂⁻¹ mod p`, and the two prime restrictions are separate weights. With both moment parameters 10, the two equal factors of exponent `1/200` multiply to `(N⁹/√p + √p/N¹⁰)^{1/100}` up to rounding N, saving `1/3800` in the exponent before a `L⁴` loss. Excluding the diagonal costs `O(N)` more, absorbed. For squarefree `a≤p^η`, fix `a₁,a₂ mod a` and test `a|λt`. At each prime `r|a` the allowed classes for divisibility are `λ≡0` or `λ≡(4H)⁻¹ mod r`, the latter only if `r∤4H`. Here the number depends only on `r|2P` or not. For each simultaneous class of λ mod a in (1), Fourier completion in `ℤ/p` costs `O(L)` times the displayed bound (a finite progression, by the geometric-sum bound). Its zero frequency contributes the fraction `p^{−δ}/a+O(1/p)` of the restricted pair count. Summing the at most `a³` choices gives the sieve main term

    A p^{−δ} β(a),      β(r)=1/r if r|2P,  2/r otherwise,

with multiplicative β. The total absolute error through this level is `≪p^{4η} L N² p^{−.00025}=o(A p^{−δ}/L²)`. Mertens gives dimension at most two and lower product `≫1/L²`; the lower fundamental lemma applies with `η/(2c)` sufficiently large.

Only the two large primes can still divide λ. For each possible `a_i`, the congruence `pt≡−1 mod a_i²` allows at most one t, since `t≪T₀=o(N²)`. Each t has `O(1)` ordered pairs since both primes divide `pt+1` and exceed `N/2`. The loss `O(N)` is negligible.

**Rank.** The sign columns of the primes dividing P span the full binary space at the distinct prime divisors of t, after a further negligible deletion. Indeed for any odd prime `r|P`, reciprocity gives

    (r/t)=(−t/r)=(p/r)=χ(r).

In particular the Q sign is negative. Failure implies a squarefree divisor `h>1` of t with `(r/h)=1` for every letter. If t is squarefree, `h=t` contradicts `(Q/t)=−1`; otherwise `h≤rad t<t`. Put `s=min(h,t/h)`. Then `p^{2c}<s≪√T₀`, and the B letters have either all positive signs at s or the profile `χ(r)` there. For each dyad and fixed `s mod 4`, reciprocity restricts s to at most `2φ(B)/2^m` classes mod B. Counting full periods and one more costs a proportion `O(2^{−m})` since `B=p^{o(1)}`. Each such s permits `O(T₀/(sP)+1)=O(T₀/(sP))` possible t by `s|t`, `t≡−p⁻¹ mod 4P` and coprimality, since `sP≪√T₀ P=o(T₀)`. With the bounded multiplicity per t this loses `O(T₀ L/(P 2^m))=o(A p^{−δ}/L²)`. Thus the desired number of H survives.

## 3. Planting b and guarding H

Choose a squarefree `G|P` with `−G` square at every prime of t, and put `D=H/G`. There is a unit root class for b mod t making `1+4GD²b²≡0 mod t`, by prime-power lifting. Given M, also choose a prime `f≡1 mod 4` not dividing M, in `(L^{200},2L^{200}]`, with

    (p/f)=−1,      (r/f)=1 for every prime r|H.

Indeed expand the sign projectors, including that for `−1`. The signs are independent as characters since the odd primes and −1 are independent modulo rational squares. At scale `L^{200}` the main log weight `≫L^{200} 2^{−m}` dominates `O(L^{102})` from GRH since `m=⌈100w⌉` and the conductors divide `4pH`; apply on a dyad there, avoiding the `O(L)` prime factors of M. In particular f divides neither λ nor t. Fix a unit root class for b mod f as well. Then `f|k` in §1, forbidding Type II for **every** coefficient G′ supported on H: `−pG′` is nonsquare at f.

The formulae are

    k=(1+4GD²b²)/t,      t x=H(λ+D b²),      V=x/H=(λ+D b²)/t.        (2)

Thus `V` is integral by `(t,H)=1`, and `k≡3 mod 4`. We have `k=p^{3α+o(1)}` and `0<k<p`. At primes of G the sum `λ+D b²` may vanish and is sifted; at primes of D it is congruent to λ, a unit.

Impose the requested class mod M. Since `(M,tf)=1`, the progression now has length `W+O(1)` with `W=Y/(tfM)≥p^{δ/2−c−o(1)}`. Sift V free of primes `≤p^c`. At primes of M this is automatic by the class hypothesis, and at f by `f|k`. At every other such r the forbidden fraction is the number of roots of `λ+D b²≡0 mod r` divided by r. There are at most two roots (at most one at 2), since λ is a unit, and zero roots if `r|D`. The total remainder through level `p^η` is `≪∑_{a≤p^η}2^{ω(a)}≪p^η L`, by CRT. The same dimension-two lower sieve gives `≫W/L²` survivors.

This ensures `(V,H)=1`: all the primes of P are sifted, and `a₁a₂|D`. Remove b sharing any prime with λ. Each such prime is above `p^{2c}` and prime to `tfM` by (1), so costs `O(W p^{−2c}+1)` choices, and there are `O_c(1)` primes. Now `(b,V)=1` by (2). The credit and debt are exactly H and b.

**Guard.** Since every credit divides `x=HV` and `(V,H)=1`, a competing credit is coprime to V exactly when it divides H. Once coprimality of H and V is known, roughness of V is needed here only to include every credit `≤p^c`. Write this credit as `C=G′d′`, and suppose the debt `h≤b`. Only Type I is possible by f, so

    t′=(1+4G′d′²h²)/k ≥ 1,      t′≡−p⁻¹≡t mod 4C.                 (3)

Indeed `k≡−p mod 4C`. Thus `1+4C² b²≥k>4H² b²/(Gt)`, forcing `C≫H/√(Gt)`. This exceeds `P N` by a power since `t≍H p^{−δ}` and `P,G=p^{o(1)}`. Consequently `C` contains **both** large primes. Then `C≥a₁a₂>N²/4`, whereas `Gt≪P²N² p^{−δ}=o(N²)`. Thus `t<4C` and `t′≤(1+4H²b²)/k≤Gt<4C` by (2) and `C≤H`. Equation (3) forces `t′=t`. Hence `G′(d′ h)²=G(Db)²`. Both coefficients are squarefree since they divide H, so the two lifts are identical. ∎

The unrestricted minimum at k could be far below b: even a single prime from V in the credit invalidates the argument forcing both large primes into C. Nor does the residue prescription force `χ(4bs−1)` for a fixed positive s. Even before sieving, on writing `b=b₀+tfM j` the sign is a constant sign times `χ(j+u)` for a shift u modulo p. This interval has length `≤p^{δ/2+o(1)}`, far below the classical Burgess range `p^{1/4+ε}`. The Dirichlet GRH progression estimates used here do not give cancellation for this shifted short sum.

## 4. With an exceptional set: mixed chains at power scales

This experiment is separate from §§1–3. Here H is prime, and the direct level exhibiting debt b is much smaller than the direct level exhibiting debt H. Varying the input allows us to count *all* competing lifts with a fresh factor at once. This deletion in §5, not the Type II lock of CHARGE §3, proves minimality at the middle Type I level.

**Theorem.** Fix an integer `r≥1`. With the constants below there is `σ_r>0` such that, except for `O_r(X^{1−σ_r})` primes p in `(X,2X]`, `p≡1 mod 8`, there are lifts of types and pairs (credit, debt)

    II (1,H) → I (H,b₀) → II (b₀,b₁) → … → II (b_{r−1},b_r),

all attaining unrestricted minimum debts at their respective direct levels. At I even the minimizing lift is unique. We have `H≍X^.06`, `b_i≍X^{β/2^i}` with an absolute `β>0`. Thus there is no intervening rise, and at every paid step the credit is **exactly** the previous debt. The **first** arrow is the Type I construction; the other r arrows have negative labels `n_i=4b_i−1` at p, not just a solvable formal sign system. No uniformity as r increases.

[SIGN §5](../z129/SIGN.md) already constructs II chains with power-saving exceptional count for fixed length at polylogarithmic scales, even on arbitrarily shifted intervals. Here we add a different first arrow and prove its unrestricted lock; we work only on `(X,2X]`. This is not a way to shrink the final exponent by taking r to infinity at one p.

For §§4–7 put `L=log X` and take

    Y=X^.06,   D₀=X^.001,   Z=X^ρ,   0<ρ<.0001 sufficiently small,
    β=ρ/4,     θ=β/3,       T=X^θ,    γ=β/2^r.

Choose ρ small enough for a positive constant lower bound in the dimension-two lower fundamental lemma with `.001/ρ` as level-to-cutoff log ratio. The scales are asymptotic; e.g., all the powers `X^{β/2^i}` eventually exceed `2L¹²`.

Use primes H in `(Y,2Y]`, primes **`t≡3 mod 8`** in `(T,2T]`, and primes

    X^{β/2^i}<n_i=4b_i−1≤2X^{β/2^i},   0≤i<r,

with `n₀≡7 mod 8` and the others `3 mod 4`. Allow all integers `X^γ<b_r≤2X^γ`. Write b for `b₀`; the class `n₀≡7 mod 8` makes b even, as needed for the parity argument at (6). A successful tail path requires

    4p≡−b_{i+1}² mod n_i    (0≤i<r).                               (4)

These prime bands are mutually disjoint and avoid the t band. For a fixed digit p mod `n_i` at most one possible successor satisfies (4) since the successors are positive and smaller than `n_i/2`. The levels and Type II locks of the successful tail follow exactly as in SIGN §5: use `G=1, u=b_i b_{i+1}`, direct level `(p+4u²)/n_i` and `x=b_i V_i`, where `n_i V_i=p+b_i b_{i+1}²`. Thus `(V_i,b_{i+1})=1`. All levels lie in `(0,p)` and are 3 mod 4. In CHARGE §3, `R≤X^{4β+o(1)}`, `x/k≤X^{β+o(1)}`, `W≤X^{β+o(1)}`, `k≥X^{1−β−o(1)}`, so both inequalities hold. The labels are negative by (4) and reciprocity since `(−p/n_i)=1`.

Independently fix any prime `t₀≡3 mod 4` in `(L¹²,2L¹²]` and any unit h mod `t₀`. Require

    H≡h mod t₀,     H≡−(4b²)⁻¹ mod t,     p≡−t⁻¹ mod H,    t∤b.     (5)

When `p≡−4h² mod t₀`, the initial lift is given by `k₀=(p+4H²)/t₀`, `G=1,u=H` as in §2: `H>(t₀+1)/4`, and `H⁸=X^{.48+o(1)}` suffices for CHARGE. The counting in §§6–7 will work for all `t₀,h` simultaneously **without** requiring this last p-class until the end.

The Type I level, integral by (5), is

    k=(1+4H b²)/t,      x=(p+k)/4=H V.                               (6)

Indeed `0<k<p`, and `p+k≡0 mod H` by (5). Since b is even, `tk=1+4Hb²≡1 mod 8`, so `k≡t⁻¹≡3 mod 8`. Since `p≡1 mod 8`, we have `p+k≡4 mod 8`, and both x and V are odd. This is why we exclude `t≡7 mod 8`: then x and V would be even, and (9) below sifts only odd primes. Require V to be free of prime factors through Z. Then `(b,V)=1` since `b<Z`, so `G=H, u=b` gives the asserted pair `(H,b)`.

## 5. Ruling out fresh factors at (6)

We show that outside a power-saving exceptional count of p, **all** the levels (6) with V rough work, even ignoring (4). In this count we only need the sizes of H,t,b, the integrality of (6) with `k≡3 mod 4`, the primality of H and p, and roughness. For any competing lift write

    G′=g a,   d′=d j,   x=G′d′ v′,   v′=e l,
    g d e=H,  a j l=V,  u′=d′ z,    1≤z≤b.

This just distributes one copy of the prime H, even if it divides V. The congruences are respectively

    I:   k | 1 + 4g d² a j² z²,
    II:  k | e l + d j z²,                                         (7)

using `p≡4x mod k` in II and `(x,k)=1`.

If `a=j=1` in I, necessarily `g=H`: otherwise −1 would be square modulo `k≡3 mod 4`. Then `d=1`, and the positive integer `(1+4H z²)/k≤t` equals t mod H by (6). Since `t<H`, this gives `z=b` and exactly the displayed lift. If `j=l=1` in II the three possible dividends are `1+z², H+z², 1+H z²`. The first two are below k for large X; for the last, its quotient by k, if integral, is positive and **strictly below t** yet equals t mod H. This is impossible.

Otherwise at least one of a,j in I or j,l in II is `>Z`. Fix which one and fix the other two factors of V. Equation (7) permits `X^{o(1)}` classes mod k of the remaining factor: it is linear except for j in I, when a unit square-root test costs at most `2^{ω(k)}` classes by prime powers. Only choices with all the relevant factors and z units mod k are possible by the congruence and `(x,k)=1`. For fixed H,t,b,z the number of possibilities is

    ≪ X^{o(1)} (X/H) (1/k+1/Z).

Indeed V is `≪X/H`; for product q of the other two factors the count per class is at most `O(X/(Hqk)+1)` and `q≪X/(HZ)`. Sum the harmonic weights over the two factors, absorbing the rounding term by `O(X/(HqZ))`. Each tuple gives at most one p. As `k>Z`, summing over H,t,b,z and the three positions for H costs `≪X^{1−ρ+θ+2β+o(1)}`, a power saving. No cancellation over p, or primality estimate for this upper bound, is used.

## 6. Supplying the rough levels: condition on small digits, center at H

Use independent uniform unit digits of p at the odd primes involved, including all odd primes through Z. The digit experiment is a model for the first two moments, not a simultaneous CRT assertion for the prime interval. The letters `t₀,h` are fixed as in §4. Write W for the number of successful paths (4) and `μ=E W`. By the fixed-class PNT,

    μ ≍_r X^γ/L^r,          Var W ≪_r μ.

Indeed start with the deterministic terminal count. By backward induction the count of successful tails from each individual vertex is 0 or 1: a terminal vertex contributes 1, and each earlier vertex has at most one successful successor. At each layer, conditional on the later layers, the new count is therefore a sum of independent Bernoulli variables, using one independent prime digit per vertex. Its conditional mean is the later count times `∑1/(n_i−1)≍_r 1/L` over the primes in that layer, and its conditional variance is at most this mean. Total variance and induction give the claim.

For each b call t eligible if `t∤b`, no **odd** prime of b divides `pt+1`, and

    1+pt+4h b² ≢0 mod t₀.                                         (8)

All these tests depend only on small digits. **Uniformly in all their assignments** there are `≫ T/L²` eligible t. For each odd prime `q|b` forbid one unit class `−p⁻¹ mod q`; (8) forbids at most one class, which can be treated separately from the other primes or combined at `t₀` (if `t₀|b` the classes agree). A zero class at `t₀` costs at most the single prime `t₀` and in fact none here. In the progression `3 mod 8` the odd-prime exclusions are unchanged by CRT: for each inclusion-exclusion modulus d the unit class now has density `1/φ(8d)=1/(4φ(d))` among primes. The remaining fraction within the progression is `≫1/L` by Mertens since `1−1/(q−1)` differs from `1−1/q` by a summably small relative correction for odd q. Use inclusion-exclusion and the GRH progression estimate for primes t, at most `O(2^{ω(b)})=X^{o(1)}` terms of error `O(√T L²)` each. Prime t dividing b can be discarded separately.

Let `λ_a⁻` be lower fundamental-lemma weights for odd primes through Z at level `D₀`, supported on squarefree `a≤D₀`, `|λ_a⁻|≤1`. They satisfy `∑_{a|m}λ_a⁻≤1[m=1]` for every squarefree m supported on these primes. For eligible t and H satisfying the first two congruences of (5), define the small-digit weight

    F(H,t,b) = 1[t∤p+k] ∑_{a|p+k, (a,tt₀)=1} λ_a⁻ .                 (9)

Apply the weight inequality to `m=gcd(p+k, ∏_{2<q≤Z, q∤tt₀} q)` with q prime. At an actual p with `p≡1 mod 8` and (5), the factor 2 is absent from V, (8) excludes `t₀|p+k`, and the prefactor tests t. Since `H>Z`, each odd prime through Z divides V exactly when it divides `p+k`. Thus (9) is a lower bound for the indicator of V rough. It can be negative.

For **each** eligible t, uniformly in the small digits, we have

    ∑_H F(H,t,b)/(H−1) ≫ 1/(T t₀ L²),                               (10)

where here and below the H sum always imposes the first two congruences of (5). To see this, for an odd prime `q≤Z`, `q∤tt₀`, the condition `q|p+k` is linear:

    4H b² ≡ −1−pt mod q.

It is impossible if `q|b` by eligibility; otherwise it picks at most one unit class of H. Thus for squarefree a in (9) the density among units is multiplicative with prime values `0` or `1/(q−1)`. Independently the restriction `t∤p+k` excludes one lift of the H-class modulo t to `t²`, since `t∤b` and `t|1+4H b²` already. Count these primes H in `(Y,2Y]` with weight `1/(H−1)` using the GRH progression estimate and partial summation, subtracting the single forbidden lift. For each a the main term is its density times

    (1−1/t) ∫_Y^{2Y} dy/((y−1) log y) / ((t−1)(t₀−1)),

and the error `O(Y^{−1/2} L²)` since the modulus is at most `t₀ t² D₀`. Summed absolutely, errors are negligible in (10). Mertens gives dimension at most two and product `≫1/L` (prime 2 omitted); the lower fundamental lemma with the chosen ρ gives (10).

Sum over paths, eligible t and H, writing J for the success indicator (4) of a path. Form the **centered** statistic

    E = ∑ J F(H,t,b) ( 1[p≡−t⁻¹ mod H] − 1/(H−1) ).                (11)

The subtracted part, before the minus sign, is at least `c₁ W/(t₀ L⁴)` for an absolute `c₁>0` by (10). This is a pointwise inequality on the small digits; in particular that part need not concentrate around its mean.

**Second moment.** Conditional on all small digits, distinct H are independent. At the same H different t demand distinct H-digits. As F can be signed, use the variance identity for a single uniform digit: the variance is at most the uncentered sum of squares divided by `H−1`. Thus

    E_model[E²] ≤ ∑_H 1/(H−1) ∑_t E_model[(∑_{paths} J F(H,t,b))²],   (12)

where all restrictions are still imposed. For two fixed paths the expectation of the product of their J's times `|F F′|`, with eligibility, is at most `O_r(L^C)` times the joint success probability. Indeed discard eligibility and all prefactors when upper bounding by absolute sums in (9). Condition on success of the two paths if compatible, fixing at most `2r` prime digits. In the two divisor sums a prime fixed this way costs at most 4; at any other prime q the three nonempty choices of which divisibility conditions to impose cost at most `1/(q−1)` each. The product bound is `4^{2r}∏_{2<q≤Z}(1+3/(q−1))≪_r L³`.

For a single path the sum over t,H of `1/(H−1)` is `O(1)` by counting all integers H in one class mod t. Two different paths with the same b cannot succeed together. For different b,b′, simultaneous H classes require `t|b²−b′²`; only `O(1)` t in the band are possible, so the corresponding sum is `O(1/T)`. Therefore (12) is

    ≪_r L³ ( μ + (μ²+μ)/T ).                                        (13)

## 7. Transfer and conclusion

Transfer the centered square `(W−μ)²` and (11) squared to p uniform on the primes in `(X,2X]`. Only the odd digits are tested; the absolute exceptional count for all primes bounds that for the subclass `p≡1 mod 8`, where we use the parity argument for (9). Each monomial after expansion prescribes at most one class per involved prime (or is impossible); a nonunit requirement is impossible in both samples since all primes tested are below X. The GRH progression estimate with the prime number theorem gives absolute error `O(X^{−1/2} L³)` per monomial, for all the moduli here, products bounded by a fixed power of X. In detail the t-filter can be expanded by inclusion-exclusion in `X^{o(1)}` terms. The number of paths is at most `X^{2β+o(1)}` by summing the geometric exponents of all the bands, including the terminal one. The total absolute coefficient mass for (11) before squaring is at most

    X^{.06+θ+2β+.001+o(1)}

by counting all H, all t, all paths and all sieve summands; the mass for `W−μ` is smaller. Hence the error on either second moment is `O(X^{−.36})`. This argument never invokes equidistribution modulo the product of the entire small-prime list.

Chebyshev now gives `W≥μ/2` and `|E|<c₁ μ/(2t₀ L⁴)` except with probability `O_r(X^{−min(γ,θ)+o(1)})`, by (13). A union bound over all `t₀,h` costs only a log power. At every remaining prime `p≡1 mod 8`, choose a split `t₀` by GRH as in §2 without the condition at Q, and h with `p≡−4h² mod t₀`. The uncentered sum in (11) is positive. Some term then has (4), (5) and positive lower weight (9), giving the roughness required in §4. Removing also §5's exceptions proves the theorem, for example with `σ_r=min(γ,θ)/2`. ∎

The recovery of a prescribed p is missing. Even given favorable H,t,b in (5), the large-factor deletion in §5 counted the *inputs* `p=4HV−k`; it cannot delete those competitors at one specified input. And the last debt in the statistical construction is a free integer in a power-sized band, not 1.
