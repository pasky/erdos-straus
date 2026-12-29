# SEAM — forcing credit above the square root at a short receiver

## §0

Result: At each sufficiently large hard prime, one can force **every** direct lift at a selected short level k to have both coefficient G and complementary coefficient `x/G` above `√k·p^ρ`, including every unrestricted minimizer. An unrestricted old minimum H drops by a power to **exact credit H** in both types there; we do not prove that the new minimum pays H. Below a larger cutoff, every credit contains the same prime P, itself an unrestricted old minimum at another level.

Label: PROVED relative to Dirichlet GRH (external Lean verification reported in [z84 LIT_SCOUT](../z84/LIT_SCOUT.md) §2; unrefereed), the GRH prime-character estimate, Mertens, CRT, van der Corput differencing and second-derivative test, Erdős–Turán, the lower fundamental lemma and [CHARGE](../z129/CHARGE.md) §3. Adapts the reciprocal arc and rank argument in [SWAP](../z128/SWAP.md) §§3–4. No effective onset. Even `p^ρ>10` here needs `log p>2·10¹²`.

Scope: Fixed p. This is a lower bound on **every credit at the recipient**, not on the minimum debt, and is compatible with a debt-one solution there. The exact-credit drops are at exhibited lifts. Neither a whole-debt drop between unrestricted minima nor a completed payment or ES is inferred. No priority claim.

Review: none.

Triage: NULL (pointwise partial transfer).

STATUS delta: none.

|Screen|Where|
|---|---|
|F1 odd squares|No split launch t of class 3 mod 4 at an odd unit square. The negative p-sign in the bank would also be unavailable.|
|F2 numerator eight|The square coefficient 4 in `p≡4x mod k` is used in complementary coefficients and in sign projection. No assertion for 8/131 or 8/241.|
|F3 composites|Prime p used for character independence, coprimality and the lock. No prediction at 4545.|
|F4 restricted|Not even an integral triple; no restricted prediction at 409,2521,3361.|

All sampling, also at near squares, is auxiliary with p fixed. The power count is not a count of payments. The key distinction from [JOIN](../z131/JOIN.md) §2 is that no paying divisor is supplied in advance. We obtain a collision of requirements on **one coefficient**, not the class of a divisor that would finish ES.

## 1. Statement

Fix a sufficiently large prime p in `{1,121,169,289,361,529} mod 840`. At each direct `0<k<p, k≡3 mod 4`, put `x=(p+k)/4`. A lift uses positive integers

    T=1 (I) or p (II),     G|x,   k|T+4Gu²,
    d=(u,x/G),   credit Gd,   debt h=u/d.

An unrestricted minimum at k takes both types, all lifts and all credits. Use natural logs and set

    ρ=10^(−12),     L=log p,      w=log L,
    K=p^.12,        R=p^(.06+2ρ),      Y=p^(.06−ρ),     A=p^(.06+4ρ).

**Theorem.** There are at least `K p^(−o(1))` distinct k in `(K,2K]` with

    x=H V,    H=P B W,    P prime in (R,2R],   Y<W≤2Y,    B=p^o(1),
    P∤B W V,    (V,PB)=1.

1. Both H and P are unrestricted minima at respective direct levels `(p+4H²)/t` and `(p+4P²)/t` for a common prime `t≤2L⁸`; each has a Type II minimizer of credit 1.
2. At k, **every** lift satisfies

       G≥P,    x/G≥P;        P∤G  ⇒  G/(G,B)>A.                       (1)

   The implication holds with `x/G` in place of G too. In particular every credit exceeds `p^ρ√k`. If the credit is `≤A` or coprime to V, it must pay P. If a lift misses P in its credit then even the part of its coefficient outside B exceeds A, and the coefficient contains a prime of V.
3. For each type and every `C|H` with `PB|C`, some lift at k has **exact** credit C and debt `<k`. In particular `C=H` gives a whole-debt decrease by a factor `>p^ρ/2` **at that lift**, or when minimizing subject to that exact credit. The unrestricted minimum at k is at most this debt. We do not know that it has credit divisible by H, and `k>P` so even payment of P does not give the requisite decrease from P.

Compare [CHARGE](../z129/CHARGE.md) §2: a strict transfer with an exact credit in each type at a smaller level, but no such lower bound on *all* its credits. [RANK](../z131/RANK.md) §§1–3 guards a specific lift among credits coprime to a rough cofactor V at a **larger** level; here we do not obtain that uniqueness. The common prime in part 2 is below the incoming H, not a way of forcing the entire transfer on the minimizers.

**Idea.** Plant a block Q of prime factors of k with all target signs negative for both types. The bank B has zero columns on these rows. P has the required column, and the additional factor W is put into the **gcd**, not the coefficient; W need not pay any sign cost. To exclude other small coefficients use the count of **all** divisors of `x/(PB)` up to A, at fixed P, before imposing `W|x/(PB)`. This is a class test at a whole block of primes. The interval for `x/(PB)` has length *less* than `√K`, so the last part of the count needs a reciprocal arc too. To free the other sign rows we instead forget P, summing over **many** choices of it to absorb that loss.

## 2. Markers and launch

Choose `J=⌈100w⌉` distinct primes q in `(L¹⁰⁰,2L¹⁰⁰]`, `q≡3 mod 4`, `(p/q)=+1` in Legendre notation. Write Q for their product. Choose t prime in `(L⁸,2L⁸]`, `t≡3 mod 4`, `(−p/t)=+1`. Let B be the product of `m=⌈300w⌉` distinct primes b in `(L³⁰⁰,2L³⁰⁰]` with `(b/q)=+1` at every q; impose `(p/b)=−1` at one, +1 at all others. These choices exist: project by sign characters and use the GRH log-weighted prime error `O(√Z log²(ZD))` at scale Z and modulus D. For B the main term is `Z/2^(J+1)`, dominating the error since `log(4pQ)=O(L)` and `2^J=L^(100 log 2+o(1))`. The nonempty products are nonprincipal by the distinct odd ramified primes, also when imposing the mod 4 character in the first two choices. We have `BQ=exp(O(w²))=p^o(1)`.

Take all primes `R<P≤2R` with `(P/q)=−1` at every q and in one root class `4P²≡−p mod t`. The same estimate, adding t-progression characters, gives

    #P ≫ R/(2^J t L).                                                 (2)

Indeed each nonempty q-twist is still nonprincipal after twisting at t, and the averaged errors are negligible. Require `W≡B⁻¹ mod t` and W free of primes `≤p^c`, for a sufficiently small fixed `0<c<ρ` chosen below. Then for `D=P,H` one has `(D,(t+1)/4)=1` and `t|p+4D²`. Set `k_D=(p+4D²)/t`, `x_D=(p+k_D)/4`. These are direct levels with `(D,x_D)=1` since `t x_D=p(t+1)/4+D²`. Apply CHARGE §3 with initial coefficient 1 and root D: `x_D/k_D≤p^o(1)`, and its two left sides in (2) are `≤p^o(1) D⁸≤p^(.96+8ρ+o(1))=o(k_D)`. This proves part 1.

## 3. The two reciprocal arcs

For fixed P we count

    K<k=4PB U Z−p≤2K.                                                  (3)

Here U is either W in the lower bound, or a putative small sign supplier in the upper bound. Fix `U` in any one residue class modulo `a≤p^(3ρ)` on a dyad `(D,2D]` with

    p^(.06−10ρ)≤D≤p^(.06+5ρ).

Partial dyads are permitted for upper bounds by enlargement. Require Z in one fixed class mod `b≤p^(3ρ)`. The count is

    K log 2/(4PB a b) + O((D/a) p^(−100ρ) + K/(PB D)).                (4)

To see this difference the two floors for Z with this prescription; an endpoint phase on the progression has the form `(p+iK)/(4PB b U)` plus a constant, `i=1,2`. For `N=D/a`, after multiplication by any frequency from 1 to `p^(200ρ)`, its nonconstant term has size between `N^14.66` and `N^14.68` (limiting central exponent `(.88)/.06=14.666…`). The derivative of order j in progression units has constant sign and magnitude comparable to that size times `N^(−j)`. After thirteen van der Corput differencings with positive shifts at most `N^.001`, the second derivative has size between `N^(−.35)` and `N^(−.30)` by repeated integration of derivative fifteen, comparable across the interval for each choice of shifts. The second-derivative test gives normalized saving `O(N^(−.14))`. Taking thirteen square roots with the `O(N^(−.001))` loss inside each squared bound gives `O(N^(−.001/8192))`, more than enough by Erdős–Turán for discrepancy `O(p^(−100ρ))`. Use the bounded-variation fractional-part error separately at both endpoints. Summing `1/U` on the progression gives `log 2/a+O(1/D)`, proving (4).

### 3.1. Supply at each P

Use `U=W, Z=V, D=Y`. Require `Q|k`, `W≡B⁻¹ mod t` and all of `W,V,k/Q` free of primes through `p^c`. For each P the number of such pairs is

    ≫ K/(PB Q t L³).                                                   (5)

Here are the sieve details. Before sifting, W runs over units mod Q and V is then in one unit class mod Q. The main mass by (4) is `K(log 2) φ(Q)/(4PB t Q²)`, with `φ(Q)/Q=1−o(1)`. For a prime l through `p^c` the bad probability in this model is the following:

* `3/l−2/l²` outside `2BtQ`: if W is a unit the two bad classes of V are distinct.
* `3/4` at 2; `2/l−1/l²` at divisors of B since they cannot divide k; `2/t` at t since W is fixed and a unit.
* `1/q` at each `q|Q`: W and V are units, and one lift of the V digit after fixing W mod `q²` gives `q²|k`.

These laws multiply by CRT. For every squarefree sieve divisor `e≤p^ρ` the initial conditions and tests on its primes use classes modulo `t Q² e` in each variable. Summing the errors in (4) even over all pairs of classes and all such e costs at most `p^(3ρ+o(1))(Y p^(−100ρ)+K/(PB Y))`, negligible compared with (5). The densities are below 1 and bounded by `3/l`, so Mertens and the dimension-three lower fundamental lemma at level `p^ρ` give (5) if `ρ/c` is sufficiently large, as claimed.

### 3.2. Excluding every small alternative

At each q both types require `(G/q)=−1` because `q≡3 mod 4` and `(p/q)=+1`. If `P∤G`, the integer `U=G/(G,B)` divides `WV` and has `(U/q)=−1` at **all** q. The divisibility uses `G|PBWV` and holds with repeated factors too. In particular U is not 1 and therefore `U>p^c`. We discard every k with any such U up to A, counting even without requiring a W.

For `p^c<U≤p^(.06−10ρ)`, on each dyad the number of U passing the signs is `O(D/2^J)` by counting periods mod Q, since `Q=p^o(1)`. At each U the condition `Q|k` in (3) fixes Z mod Q, so there are `O(K/(PB U Q))` such Z including rounding. For larger U through A use (4) with `a=b=Q` on each permitted class of U, Z in its required class. Here `D≤A`, and `D p^(−100ρ)=o(K/(PBQ))`, `K/(PB D)=o(K/(PBQ²))`. Thus the count in both ranges summed over the dyads is

    ≪ K L/(PB Q 2^J) = o(K/(PB Q t L³)).                               (6)

An exceptional k costs at most `O_c(1)` pairs in (5), since W divides `x/(PB)` and has only prime factors above `p^c`, of which `x<p` has a bounded number with multiplicity. Therefore (5) still holds after (6). Discard `P|V` as well; this gives at most one k per P by `P²|x` and `P²>K`, again negligible. Since `P>W`, now `P∥x`.

For every G supporting a lift, `x/G` supports the opposite type: modulo k, `p≡4x`, so `−pG` is a square iff `−x/G` is one, and similarly `−G` iff `−px/G`. These are unit tests, equivalent to lift existence. Applying the same exclusion to both gives (1), since either the coefficient contains P or it exceeds A. If the credit is coprime to V, `G|H`; a P-free such G would satisfy `G/(G,B)≤W<A`. This proves part 2. Notice why the marker does **not** force P into all coefficients: `P∥x` makes the involution toggle it.

## 4. Freeing the other rows and attaining exact credits

Sum (5) after deletions over (2). The number of distinct k is

    ≫ K/(B Q 2^J t² L⁴),                                               (7)

since each x has only boundedly many P in the prescribed dyad, and W multiplicity is bounded as above. Write `k=Q n`, `(Q,n)=1`. At the primes dividing n the sign columns of b dividing B span the full binary space after a negligible further deletion. Indeed rank failure gives a squarefree divisor `f>1` of n with `(b/f)=+1` for every b. Reciprocity gives `(b/n)=(b/k)=(p/b)` since `(b/Q)=1`, `k≡3 mod 4` and `k≡−p mod b`. Hence `f<n` by the negative bank member. Take `s=min(f,n/f)`; then `p^c<s≤√(2K/Q)` and `(b/s)` is either identically +1 or the full vector `(p/b)`. On each dyad and each class mod 4, reciprocity restricts s to at most `2φ(B)/2^m` classes mod B. The total reciprocal cost is `O(L/2^m)` because `B=p^o(1)`. Count k **forgetting P** by `Qs|k`, `k≡−p mod 4B`, costing `O(K/(B Q s))` each. Thus the loss is `O(K L/(B Q 2^m))`, negligible against (7) since `m−J≥200w` and `t≤2L⁸`.

Take any remaining k. For each type independently choose a squarefree `G=P b′` with `b′|B` using the span at n to make `−TG` square on every prime there. This is automatic on Q by the prescriptions. Lift roots to all prime powers. For any requested `PB|C|H` put `d=C/G` and seek `0<h<k` with

    4G d² h²≡−T mod k,      (h,x/C)=1.                                 (8)

Fix one root mod n and vary the signs independently at the J primes of Q. This gives `2^J` distinct representatives, any two differing by a nonzero multiple of n of absolute value below k. Every prime of `x/C` divides WV so exceeds `p^c>Q` eventually and is a unit relative to n. It can therefore kill at most one representative. There are `O_c(1)` such primes. A remaining representative satisfies (8), and `u=d h` has `gcd(u,x/G)=d` as required. This completes the proof. ∎

**Remaining seam.** The extra W is in the gcd at the constructed lifts. Trying to require a second independent sign marker on W also costs a class restriction in (5); the gain in (6) cannot be counted a second time for free. Even knowing that every lift has a large coefficient, a minimizing credit can still use a prime of V or fail to carry W. Compare [DILATE](../z131/DILATE.md) §1 on paying all of x without preserving the minimum. The sign rows do not prescribe the residue of a short root relative to the actual divisors of V. In particular no debt-one criterion has been forced.
