# RESTART — a narrow quadratic level between two wide choices

## §0

Result: At every sufficiently large hard prime a chain of strict **whole** transfers can change from cofactor debts near p, through a minimum c over **both types with `x/G≤X^ξ`** on a level `k≍c²/(log p)^1980`, to a fresh [STABLE](STABLE.md) chain at `X=p^.05`. In particular the next level is below `k^.51`, not above k. The number of earlier tall steps can grow like `log log p`; an arbitrary fixed number of them can each have a fixed power ratio. Separately, with X a sufficiently large fixed power of `log p`, the same construction takes arbitrarily many fixed **polylog-factor** whole drops at tall debts, one jump to the polylogarithmic guarded minimum and one more strict drop to an **unrestricted** minimum (§6).

Label: PROVED relative to [HOP](HOP.md) §§1–2 with §6's `Cγ>100` at `2e0e6fdf4`, [STABLE](STABLE.md) §§1–4,8–9 at `e18693398` for the power branch (including van der Corput differencing and the second-derivative test for its fixed-length version, §8's Vinogradov mean-value argument for the uniform reciprocal estimate, and backward viability; additionally §§10–12 for its optional variant), [CUSP](CUSP.md) §8 at `54e594316` only for the alternate ending in §5, [CHARGE](../z129/CHARGE.md) §3, and their applicable inputs; also Dirichlet GRH (external Lean verification reported in [z84 LIT_SCOUT](../z84/LIT_SCOUT.md) §2; unrefereed, deduction not formalized), the classical GRH prime-character estimate and least-nonresidue bound (Ankeny), PNT, Mertens, the fixed-dimensional lower fundamental lemma, CRT, reciprocity and Erdős–Turán. No numerical onset or priority claim. Sibling and review links resolve on integration.

Scope: All debts are actual, only the specified ones minimize. The large ones are **not** the small-power arrivals of STABLE. No rule from an arbitrary input, no iteration of the reset below the tall range, no forced final payment or ES. The polylogarithmic branch does not put several fixed power ratios before a polylogarithmic endpoint.

Review: Independent hostile cross-lab Opus [A](../../data/z133/xreview/REVIEW_RESTART_OPUS.md) `207f82e9e` and [B](../../data/z133/xreview/REVIEW_RESTART_OPUSB.md) `ffd6cf01a`, both **ACCEPT-WITH-FIXES** at `5928746c6`. Both checked §§1–7 by hand, including the guard, inverse multiplicities, §5 exponent and sieve budgets and STABLE interface, §6 prime, cosine and lock arguments. A replayed 77 guarded minima, two short chains with five bridge values each and six unrestricted endpoint examples. B replayed the identities (including a `g|y` endpoint), not size bounds. No independent reproof of the external inputs, HOP §2, STABLE §8.1 or its full backward recursion; the optional §§10–12 ending was checked at most for compatibility of the deletion bound. No asymptotic-scale or priority check.

The reviews used HOP `05aa09888` and STABLE `dab8415db`. STABLE §§1–4's repaired recursion was separately reviewed at `85b81ec76` and §§8–9 at `88a5d4474` (see its §0); `dab8415db` itself was not re-audited in full. The CUSP handoff added at `23162f920`, the updated sibling pins and these fixes were not separately re-audited here.

Triage: NULL (prescribed-prime whole-transfer chain through a guarded reset).

STATUS delta: none.

|Screen|Where|
|---|---|
|F1 odd squares|No negative letter Q at a unit square, also no split launch prime `3 mod 4` in HOP.|
|F2 numerator eight|`k=4x−p`, 4 square, the class `3 mod 4` and exact parity constraints; no even-factor prescription or result at 131,241.|
|F3 composites|Primality in gcds, signs and ramified twists. No assertion at 4545.|
|F4 restricted|Not even an integral solution, much less ★, López or II₁ at 409,2521,3361.|

All sampling, also near squares, fixes p. We count unfinished states, not completions. The step that beats **monotone level growth** is to choose a moving omitted factor E on the *incoming debt*, not omit any credit on the lift. The cost of E is recovered by summing it together with the residue of c, then charging repetitions by actual divisors (§§3–5). This does not beat the tied last divisor of FRONTIER B2 (§7).

## 1. Interface and sizes

Let p be prime in `{1,121,169,289,361,529} mod 840`, `L=log p, w=log L`. At `0<k<p`, `k≡3 mod 4`, `x=(p+k)/4`, use the usual positive direct data

    T=1 (I) or p (II),     G|x,     k|T+4Gu²,
    d=(u,x/G),   debt y=u/d,   credit Gd,   v=x/(Gd).

Equivalently, writing `α=p/T`, we require `(v,y)=1, k h=v+αd y², u=d y`, by multiplying by v and using `4x≡p mod k` and `(k,px)=1`. Then

    4/p = 1/x + 1/(p h Gd) + α y²/(p Gv h).

In particular debt one suffices. A whole move requires the **entire preceding debt** to divide the next credit. We impose no slot retention or cumulative credit. In full-credit II (`v=1`) a divisor d of x and `k|1+d y²` give exactly `(credit,debt)=(x,y)`, with `G=x/d`, even if y shares factors with x. All minima here are levelwise, not across levels.

Take `X=p^.05` or `X=L^A` with A sufficiently large fixed. The following choices use an absolute large constant C and a positive integer r with

    T_r=X^.001,    T_i=T_r^(4^(i−r))   (1≤i≤r),     T₁≥L^C,
    Z_i=T_i^.05,   U=X^.01.

Here T-subscript denotes size, not lift type. Thus for fixed r the power branch has fixed exponents throughout. Alternatively the largest possible r there is `∼w/log 4`. In the polylog case any fixed r is permitted by taking A sufficiently large depending on r. Constants below can be chosen independently of r before choosing A.

Use [HOP](HOP.md) §§1–2 with one bank and roughness above `L^100` as in its §6. Take **one** of its opening Type II lifts of debt `H∼p/(4P)` with `P=L^{O(1)}`. This is a short root below half the opening level, with unrestricted minimum at that level above `p^{1/4−ε}` for each fixed ε>0; we do **not** identify H with the minimum. Its next level `q₀=L^{O(1)}` has `H|(p+q₀)/4`, and we fix any one of its full-credit II choices of small gcd `d₀|P` with a unit root `s₀` of `1+d₀s₀² mod q₀`. Only this **root class**, not HOP's choice of representative, is used. Fix C much larger than the fixed exponents of P and `q₀`, at least `10^7`.

**Theorem.** At every sufficiently large such p, there are strict whole transfers of the form

    opening       q₀       q₁       …     q_{r−1}      q_r        k(c)
       H     →    b₁   →   b₂   →  …   →     b_r   →   b_*   →     c,     (1)

where the q's and `k(c)` are levels; for r=1 take just `q₀,q₁` before `k(c)`. All moves displayed after H use full-credit II at the indicated new levels, with

    b_i=(p+q_i)/(4Q z_i),    q_i∈(T_i,2T_i],   z_i∈(Z_i,2Z_i] primes,
    b_*=(p+k(c))/(4Q E),     U<E≤2U prime,
    X<c≤2X,       j=4l,      k(c)=(1+Q c²)/j,                       (2)

for primes `Q≍L²⁰, l≍L^2000`. In particular `b_i≍p/(Q Z_i)`, `b_*≍p/(Q U)`. At the q-levels these are deliberately **long**, nonminimizing lifts. The number c at `k(c)` is the minimum over both types, all credits and lifts with `x/G≤X^ξ`, for an absolute `ξ>0`; its displayed gcd is Q. This includes all full-credit lifts with gcd through that bound. The minimum need not persist for larger complements. The last displayed third term is nonintegral.

* At `X=p^.05`, **continue** (1) with all R strict whole steps of STABLE §9 at `a=.05`, for any allowed R, with the same freedoms of type, g and root and the same lower bounds for branching there. Instead of that note's launch minimum, use the actual c of (1). There are at least `(K₀/B₀) exp(−L^.05)` distinct next levels `K₀<k′≤2K₀`, using STABLE notation in §5. In particular `k′<k(c)^.51` and the subsequent exponents start again at `.05`, notwithstanding the much larger preceding level. There is also a compatible last-step variant using STABLE §§10–12 if one uses their shorter length and their viability proof instead (§5).
* At `X=L^A`, **continue** instead to a different unrestricted II minimum y at exact credit c, with `y/c≤2 exp(−.001J)`, `J=⌊w/(100 log w)⌋`. Even after fixing the preceding levels and the new complementary label `n=4c−1`, one may prescribe any class of y modulo `D≤exp(.001J)` with `(D,n)=1`.

## 2. A moving congruence at the reset

Choose Q as in (2) in `(L²⁰,2L²⁰]`, `Q≡11 mod 24`, `(p/Q)=−1`. Choose `L⁸<f≤2L⁸` prime, `f≡1 mod 8`, `(p/f)=−1, (Q/f)=1`. Such choices use prime projection by Dirichlet GRH: at scale Y the error in log weights per class or projected class is `O(√Y L²)` for the conductors here, the required signs being independent by the separate ramification at p,Q. More generally we use this bound when the conductor has log `O(L)`, and each sign twist involving a prime outside the progression modulus is nonprincipal when it remains ramified there. All projections will have boundedly many sign tests at once.

For the polylog branch fix J distinct primes in `(w²⁰,2w²⁰]` and denote their product by S; `S≤L^.21` by size. Otherwise put `S=1`. Let `ℓ₀≪L²` be the least nonresidue at p (GRH); it is an odd prime ≥11. Choose l as in (2) in `(L^2000,2L^2000]` satisfying

    l≡1 mod 3,    4pl≡Q−1 mod Q²,    l≡((1+Q)/4)(−p+4Q)⁻¹ mod 8,
    m=(jp+1)/Q,       ℓ₀∤m,       (16m+1,S)=1.                    (3)

Indeed the first line's progression has modulus `24Q²`. At `ℓ₀` delete one class, and at each prime of S at most one class, using the GRH progression estimate and a union bound (even if `ℓ₀|S`): relative main loss at most `1/(ℓ₀−1)+O(J/w²⁰)` when S is present. The summed errors are negligible. Thus `m≡1 mod Q`, `m≡1 mod 3` and m is odd. Also `χ_p(m)=−1` since `Qm≡1 mod p`. In particular m is not square. We have `(-Q/l)=(l/Q)=1` by reciprocity and (3).

Require `Q|c` throughout. Separately fix one progression for c modulo `N=32l² f` as follows (N omits Q because `Q|B₀` in §5 and `Qg|c` in §6):

    c≡1 mod 32,       1+Q c²≡0 mod l f.                            (4)

At f choose a root avoiding `4c≡1`; at l lift the chosen root to one class mod `l²` avoiding `l|(m+c²)/(4j)` and already avoiding `4c≡1 mod l`. There are two unit roots at each prime, and only one bad second digit at l since `2c` is a unit. Thus `k(c)` is integral, `k(c)≡−p+4Q mod 8` by (3), and `k(c)≡−p mod Q`. The identities are

    x(c)=(p+k(c))/4=Q W(c),       W(c)=(m+c²)/(4j).                  (5)

Here W is integral, odd, a unit at l, and a unit at f because `f|k(c)`. Also `k(c)<p` by size. Since `Q|c`, we have `Q∤W` by (3). The full-credit II lift with `d=Q` has debt exactly c. The final term `c²/(p W j)` cannot be a unit fraction because `Q∤p W j`.

**Guard.** Suppose `W(c)` has no prime divisor through `X^ξ` with `Q≤X^ξ`. Then `dv=x/G≤X^ξ` implies `dv|Q`. At f every such `dv` is square and `−p` is not, excluding I. In II any competitor at debt `z<c` satisfies

    a′=(v+d z²)/k(c) ∈ [1,2j],        (z/c)²=a′ Q/(j d)+(a′−vj)/(j d c²).

If `a′=vj`, then `z²=v Q c²/d≥c²`. Otherwise fix `v,d,a′`. All slopes `z/c` are positive and, if any occurs, the leading square `a′Q/(jd)≥1/j` bounds its distance from zero for large X. More precisely the slopes are within `O((Q+2)√j/X²)` of the common positive square root. Distinct c give distinct slopes since the nonzero error term is proportional to `1/c²`, and they are spaced by at least `1/(4X²)`. Thus this costs `O((Q+2)√j+1)` per test, which suffices. There are `O(j)` tests, so it is enough to remove `O(Q j^{3/2})=L^{O(1)}` c in all, **before** imposing any previous history. No claim is made for a divisor of W entering `dv`.

## 3. The high part and the actual multiplicities

For `i=1,…,r` fix **one** history at each reached `q_{i−1}` and a root `s` there (`s=s₀` at the first step, `1+Q s²≡0` otherwise). For each prime `z_i` in (2), request a prime `q_i` with

    q_i ≡ −p+4Q z_i s mod 4Q z_i q_{i−1}.                          (6)

This means precisely `b_i≡s mod q_{i−1}` and guarantees the indicated debt at that preceding level. At `q_i` itself `(-Q/q_i)=(q_i/Q)=(−p/Q)=1`, so the process can continue. For reducedness, discard primes `z_i` dividing `q_{i−1}` or making the right side zero at one of its prime factors. At a prime divisor there is at most one forbidden unit class. At `q₀` these primes all exceed `L^100` and their number is bounded by the fixed size exponent of `q₀`; subsequently there is just one prime. Counting even integers, the loss `O(∑_{t|q_{i−1}, t prime}(Z_i/t+1))` is `o(Z_i/log Z_i)` since `log Z_i≤L`. The remaining primes number `≫Z_i/L`. They give a reduced class in (6). The modulus is `≤T_i^.32` eventually by the choices of C and the ratio of T's. The GRH prime main term dominates the error, giving in total at least

    ≫ T_i/(Q q_{i−1} L²)                                           (7)

pairs per reached state. We can avoid `q_i|m` throughout, losing `O(L)` primes per progression, negligible. This construction uses the same fixed p even if r grows.

For a fixed child prime `q_i`, at most `O(L)` primes `z_i` divide `p+q_i`. Each fixes `b_i` and consequently restricts `q_{i−1}` (if prime) to the `O(L)` prime factors of `1+Q b_i²`. In the first step there is just the one `q₀`. Thus the inverse cost is `O(L²)` in the unweighted count, with no hypothesis of equidistribution of earlier histories. Since `r=O(w)`, multiplication of (7) divided by these costs gives at least

    T_r exp(−O(w²))                                                 (8)

**distinct** `q_r` at the end. In the polylog branch only one is needed and (7) itself gives growth at each step, independently of the coarse bound (8). The ratios in (1) are strict through `b_r` by (2), our choice of C and the size of P; `Z_r=X^.00005≪U` gives the next decrease too.

## 4. Recovering the width in the smaller debt

At each retained `q=q_r` in (8) take one root s as above and choose **any** digit `v₀ mod q` with

    v₀≠0,   4v₀−1≠0,   m+v₀²≠0 mod q.

There are `q−O(1)` choices. Choose a prime E in (2) with

    E≡(m+v₀²)/(4j s) mod q,     (−m/E)=1.                         (9)

There are `≫ U/(q L)` choices per digit. The quadratic twist `(−m/·)` is nonprincipal since `−m<0`; its conductor divides `4m`, coprime to q by `q∤m`, so no character modulo q cancels it. Its conductor has log `O(L)` and `U/q≫√U L²` by the sizes and C. One can omit `E|16m+1`. Impose

    c≡v₀ mod q,     m+c²≡0 mod E,                                 (10)

choosing a root avoiding `4c≡1 mod E`. Now `E|W(c)` and `b_*=W(c)/E≡s mod q`. This proves the two last transfers of (1) arithmetically. The **incoming debt** is a tall cofactor of the whole new credit `Q W(c)`; there is no requirement that `Q E` also divide the preceding debt.

For a fixed c satisfying these conditions there are at most `O(L)` possible E by `E|m+c²`, then at most `O(L)` possible q by `q|1+Q b_*²`; c fixes the digit at q. In particular if a count over c in one progression (10) has a factor `1/(qE)`, summing over the digit and E recovers `≫1/(qL)` per reached q, before this inverse loss. This calculation, not uniformity of a very short AP of roots at `k(c)`, is the reason we can use another large population at a much smaller level.

## 5. Joining the power branch to the viable set

Use STABLE (1),(15) with `a=.05` and its banks of §9; in particular `n₀=⌈L^.1⌉`, `B₀` is the least nonresidue `ℓ₀` times `n₀` distinct primes from `(L²⁰,2L²⁰]`. Include Q among these primes and choose all the other primes there to avoid m, possible since `ω(m)=O(L)`. This is an allowed choice in STABLE's rank and viability proof; we do **not** use its special launch prime. Write

    η=a⁶/10⁶,    K₀=X p^(−η²),      ξ₀=η/s₀′,

where `s₀′=s` is the **same** fixed sieve parameter in all of STABLE, enlarged once throughout to suffice also for dimension five below. In particular `ξ₀=ρ₀` in STABLE's notation; a separate larger `s₀′` would not give the requisite roughness. Take `ξ=ξ₀` in the guard (any smaller fixed ξ also works). For each progression of §§2,4 count

    c=B₀ n ∈ (X,2X],    K₀<k′=4B₀ n V−p≤2K₀,
    n,V,k′,W(c) free of primes ≤p^ξ₀.                             (11)

The c prescriptions (4),(10) give one **unit** class of n modulo `H′=N q E`, prime to `B₀`; the primes q,E exceed the sieve cutoff. We claim the count is

    ≫ K₀/(B₀ H′ L⁵).                                               (12)

Here is the analytic and sieve budget. Use STABLE (6) with `q` there replaced by `H′`, B by `B₀`, and width `e=a−log H′/L≥.98a`. This modified width is only for (12); the subsequent STABLE schedule (15) is unchanged. The proof of (6) in §§8.1–2 uses the size of this progression (not its primality or roughness), with parameter `η′=e⁶/10⁶≥.88η`. In particular on an additional n-class modulo `A′` coprime to `H′` and one V-class modulo `D′`, both moduli at most `p^(.5η)`, the count is

    K₀ log 2/(4B₀ H′ A′ D′) + O((X/(B₀ H′ A′)) p^(−18η′)).

Indeed the unrounded harmonic error `O(K₀/(X D′))` fits, the length is `X/(B₀ H′ A′)`, and the two phase parameters use `p+i K₀` for `i=1,2` as in that proof. The change in δ relative to `η′²` has no other role: `K₀=o(X)`, `η²≪η′`.

At `2,f,l` the n and W conditions are automatic, and V must avoid at most two classes at each (only one at 2). Fix one allowed digit at 2 and sum the permitted pairs at f,l; the total local proportion is bounded below. At every other sieve prime t the bad fraction on independent n,V digits is at most `5/t`, since `W` excludes at most two n-digits, excluding none at primes of `B₀` by `(m,B₀)=1`. It is strictly less than 1: at `t≥5` choose n avoiding zero and up to two roots, then V avoiding at most two digits. At 3 the same works since `m≡1 mod 3`. The densities multiply. The V digit modulus from `2fl` is only polylogarithmic. Through squarefree sieve level `p^(.25η)` even summing all class pairs and all tests costs at most `p^(.75η+o(1))` copies of the displayed error with `A′=1` as upper bound, negligible against (12). Mertens and the dimension-five lower fundamental lemma prove (12). The roughness in (11) suffices for §2's `X^ξ` guard.

Sum (12) by §§3–4. Since N is polylogarithmic, even after dividing by the inverse multiplicity we obtain at least

    (K₀/B₀) exp(−O(w²))                                            (13)

states `(k′,c,V)` of (11). There is at most one V per c by the interval length. The `L^{O(1)}` exceptional c from §2 are negligible. The normalized deletion of states at STABLE §9 index zero is `≤exp(−.5n₀)` by its backward proof; the same bound holds if using its §§10–12 additional last-stage thinning under their extra length condition. The bound is relative to the whole stage-zero space: `U₀ K₀/B₀≤exp(−.5L^.1) K₀/B₀=o((13))` since `w²=o(L^.1)`. A fixed k′ has `nV=(p+k′)/(4B₀)` rough with `≤1/ξ₀` prime factors, hence at most `2^{1/ξ₀}` choices of n. Thus the distinct-level bound of §1 follows. Each retained state already has the full adaptive continuation proved there: c replaces only the launching **debt**, not any later credit condition. The levels after the reset lie far below `k(c)` and above `q_r` by STABLE's sizes. The optional last-step variant makes only the assertions of STABLE §§10–12 under their own hypotheses; we do not need to use it for the reset. This proves the power branch.

**Alternative CUSP ending.** Instead of STABLE §§10–12 one can use [CUSP](CUSP.md) §8 with `R≥1`, `e_R≥L^−.005` and a fixed sequence of types for the R STABLE steps. Use (13) after deletion, keeping one actual history per state. It supplies at least the initial count `(K₀/B₀) exp(−L^.05)` in CUSP §8.2. For `0≤i<R−1` use the full threshold `K_{i+1}/(B_{i+1}K_i L⁴)` and divide at each step by at most `exp(L^.04)` for repeated states, exactly as there. Thus `R=O(log w)`, `log B_i≤L^.12` give at least `K_{R−1} exp(−L^.13)` states at `R−1`. This is CUSP (18) with all roughness and root freedoms at that state intact. Now use CUSP (16)–(19) and §§8.3–4 as written, replacing only the **launch** by (1). In particular choose the last representative `b_R` there without STABLE's last bank condition. At `≥K_R^{1−o(1)}` distinct terminal levels in `(K_R,2K_R]` the extra whole move from `b_R` attains the minimum over both types with `x/G≤X_R p^(10^−12)` at scale `K_R 2^{−(1+o(1))L^.80}`. This is a population conclusion, not an extra adaptive choice at each history.

## 6. A polylogarithmic end at an unrestricted minimum

Here use (1)–(10) with `X=L^A` and fix **one** of the progressions (4),(10). Choose a prime `g∈(L^100,2L^100]` avoiding m, with `(-pg/t)=1` at every prime `t|S`. Indeed prescribe one reduced class modulo S meeting these signs and apply the GRH progression estimate with `S≤L^.21`, deleting the `O(L)` primes dividing m. Now impose `Q g|c` as well. This gives one class modulo

    M=Q g N q E ≤ X^.014,

and `4c−1` is a unit there by construction. Require

    n=4c−1=S a′,    a′ prime split for −pg,     X<c≤2X.            (14)

This is one unit class for `a′ mod 4M` on an interval of scale `X/S`. The sign projection uses a nonprincipal twist even on this class, by ramification at p. The progression has log weight `≫ X/(S φ(4M))`, with error `O(√X L²)`.

We can still require W free of primes through `X^ξ` for some absolute small ξ, with `Q≤X^ξ` by the size of A. W is a unit at the primes of M other than q,E by (3)–(5) and `(g,m)=1`; q,E are above the cutoff (take `ξ<.0001`). At the primes of S use `c≡1/4` and (3). At every other prime t up to the cutoff there are at most two forbidden unit classes for `a′`, because W is quadratic with unit leading term. None at 3 by (3); elsewhere their density is at most `2/(t−1)<1`. The lower fundamental lemma with level `X^.05` gives surviving log weight `≫X/(S M (log X)²)` for small enough ξ: Mertens bounds the product and even summing `O(2^{ω(d)})` progression errors per squarefree test d gives `O(X^.55 L² log X)`, negligible. This also tolerates deletion of the `L^{O(1)}` guard exceptions by taking A sufficiently large.

For clarity we check root positioning after these costs, adapting [HOP](HOP.md) §6.3. On the original prime population (14) with log weights the `a′` digits modulo S have point probabilities `(1+o(1))/φ(S)` on all units: use the same estimate with `4M S`, whose progression main terms still dominate. For each `D≤exp(.001J)` prime to S, form every CRT root `y²≡−4pg mod n` with uniform independent signs. For any requested digit v modulo D the absolute Fourier coefficient at frequency `1≤i≤exp(.03J)` of the normalized representative of `(y−v)/D mod n` is bounded by

    ∏_{t|S prime} |cos(2π i z_t (D a′ S/t)⁻¹/t)|,

where `z_t` is a fixed root at t and the inverse is taken mod t. The inverse positions vary independently on units in the uniform model for `a′ mod S`; all but `o(J)` primes of S do not divide i. At each of the latter the mean squared cosine is at most `1/2` by the geometric series. Thus the mean of this upper bound is at most `exp(−.33J)` for large p. By Markov at `exp(−.1J)` and a union over i,D the failure costs `O(exp(−.19J))` of the original weight, negligible even after the sieve (`φ(4M)≤4M` and `log X=A w`). There is no union loss over v. Erdős–Turán gives discrepancy `O(exp(−.03J))`. Consequently we can fix c first and then take

    X exp(−.001J)<y≤2X exp(−.001J),    y≡v mod D,     n|y²+4pg.

Indeed the normalized arc for the actual representative `(y−v)/D` has length `X exp(−.001J)/(D n)≫exp(−.002J)` inside the circle when `0≤v<D`. The large prime `a′` exceeds D, so the coprimality condition is exactly `(D,n)=1`.

At the direct level `K=(p+4g(c/g)² y²)/n` take `G=g,u=(c/g)y`. By `4c≡1 mod n` this is integral, `K∼p/n` and `K≡3 mod 4`. We have `x_K=c V`, `n V=p+(c/g)y²`, so `(V,y)=1` and the exact credit and debt are c and y. Hence the last move is whole. All parameters except K, `x_K,V` are polylogarithmic here and g is squarefree; both left sides of [CHARGE](../z129/CHARGE.md) §3 (2) are `p^o(1)` versus `K=p^{1−o(1)}`. This gives the unrestricted minimum. In CHARGE's notation `D=c/g`; its equality case makes every minimizing credit a multiple of c, so the move stays whole without any uniqueness assumption. This level is distinct from the opening by `n≫P` and from all the small levels by size. This proves §1.

## 7. The bill for repeating or paying

The reset exploits an atypical family. There are only `O(X)` possible `k(c)≍X²/L^1980`; selecting c first is not distribution of roots on most such levels. The cofactor `b_*=W(c)/E` defining the preceding **actual** debt is much larger than c, and changing E does not alter `k(c)` or its minimizing congruence. This is why the construction can absorb a price that a prescribed small incoming b cannot. For example to repeat it immediately from a prescribed `b≈p^.05` instead, one still needs `4j·b/(b,Q) | m+c²` with `c<b`, **and** the simultaneous c-conditions for the next launch. The AP modulo b is then too short for §5. Likewise an increasing tower of power-sized omitted factors is not supplied at a terminal polylogarithmic level; §6 chooses even those factors polylogarithmic.

A payment in the displayed third term at the reset would require `c²|W(c)`, hence `c²|m`, impossible by the planted Q. Any payment using this same x via a different lift needs a prime of W in `dv` by the guard, and must actually satisfy `k(c)|v+αd`, `dv|QW(c)`. At the unrestricted end of §6 the level itself cannot pay by the lock. Even before fixing it, taking `y=1` with that credit and coefficient would require `4c−1 | 1+4pg`, not a square-root interval of relative length `exp(−.001J)`. No supply for either moving divisor or a payment changing all data follows.
