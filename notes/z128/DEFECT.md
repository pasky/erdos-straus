# DEFECT — paying a whole selected lift by a change of REM diagonal

## §0

Result: A BANK root can be lifted so **all** its exact unpaid cofactor h enters the credit at a new level in one strict signed positive REM product-divisor step; the exact remaining cofactor is at most `h exp(−c log p/log log p)`.

Label: PROVED relative to Dirichlet GRH (Lean-checked, unrefereed as in [z84 LIT_SCOUT §2](../z84/LIT_SCOUT.md)), the classical smooth explicit formula, PNT, Mertens, quadratic reciprocity and Erdős–Turán; for activation only, [REM §4](../z121/REM.md) and its inputs. §3 adapts [z90 JOINT §18](../z90/JOINT.md), giving the argument here. No effective onset or priority claim.

Scope: Prescribed sufficiently large prime `p≡1 mod 8`. **The lift is selected jointly with the recipient.** Both costs exceed the original level k; no decrease below [RETUNE](RETUNE.md)'s all-lift minimum and no way to force the last unit. This is not a capped ES result or a proof of ordinary ES.

Review: none

Triage: NULL (positive construction only)

STATUS delta: none

|Screen|Where used|
|---|---|
|F1 odd squares|Both signed diagonals require negative character on units, impossible at an odd square. No mixed/scaled exclusion.|
|F2 numerator eight|The widths are four and we use that 4 is square; no extra even multiplier. No inference at 131 or 241.|
|F3 composites|Prime p for the sign projection and unit tests, no conclusion at 4545.|
|F4 restricted|No supply of any restricted hit. With G fixed the last test is even a restricted family, not to be presumed universal (e.g. `II₁` at 3361).|

All sampling is over auxiliary primes at the given p. We do not infer a class from its sign, pool private primes across shifts, or use a completion at the rich denominator. The two old integral denominators are both changed. The actual tied test in the new inventory is in §2.

## 1. Statement

Put `L=log p`, `J=⌊L/(200 log L)⌋`. Fix

    k≡3 mod 4,   k≤p^.01,   χ(k)=−1,   X=(p+k)/4,   χ=(·/p),
    G odd squarefree,   χ(G)=1,   d≥1,   Gd | X,   Gd ≤ exp(.0001 J),
    4G d² h₀²≡−p mod k,      gcd(4Gd h₀−1,k)=1.                    (1)

At any such k one may orient roots prime by prime to meet the last gcd, since the two opposite roots are units and k is odd. Use any prescribed orientation satisfying it. These are BANK-type starts; the theorem does **not** require the specific large alphabet of [BANK §8](../z127/BANK.md). For example take a prime `k≡3 mod 4` negative at p of size `≍L^10` and `G=d=1`. More generally, given `G,d` as above without k, take a prime `k≡−p mod 4Gd`, negative at p, at scale `p^.005`. The GRH prime estimate used in §3 gives each supply; then `(G/k)=(p/G)=1`, and the root exists. For a common rich start one may impose `k≡−p mod 4F` with F the product of odd primes up to `.00001 J`, again at scale `p^.005`: `F≤exp(.00002 J)` by PNT. At this k every `Gd|F` with `χ(G)=1` works (including at least half the divisors G at d=1).

**Theorem.** For every (1) there are positive integers h,b and m with

    h≡h₀ mod k,   (h,X)=1,    m=4Gd h−1=p^(.1+o(1)),   (m,X)=1,
    m | 4Gp+b²,   (b,Gd)=1,   m exp(−.001 J)<b<2m exp(−.001 J).    (2)

The site and its successor in §2 are both active with negative first diagonal, `p>16 max(w,r)²` in REM notation and a strict decrease in r. The new diagonal divides the old **opposite** diagonal. Both rows have the same G. In [RETUNE §1](RETUNE.md) notation their respective credits and **exact** costs are

    (Gd, h) → (Gd h, b),         b/h ≤ exp(−.0008 J).

In particular the new raw root `d h b` is larger, not smaller. The old cost exceeds **every fixed power** of the small-scale bound `exp(√(L log L))` of RETUNE, as does the new cost. The first v below is not least; the successor is at its fixed-product floor.

## 2. Arithmetic: carrying the credit and getting a legal product step

For a direct root `u=d h`, let

    q=(p+4G d² h²)/k,    C=(q+1)/4,   I=X/(Gd),    t=C/(Gd).

Here `k C=X+Gd²h²`, so t is integral, `k t=I+d h²`. The old triple is

    4/p = 1/X + 1/(p C) + h²/(p G I t).                           (3)

The numerator is reduced since `(h,X)=1`, `h<p`, `k t=I+d h²`. The root is a lift of the prescribed BANK class; it still has `G k u, G u²=o(p)`, so the positive floor in BANK §8 works, not necessarily with `u<k/2`. The floor remainder is not the price in (3).

At (2) put `I′=(p+d h b²)/m`, integral since `4G d h=m+1`. The new additive level, denominator and root are

    k′=(p+4G(d h b)²)/m = 4G d h I′−p,   X′=Gd h I′,   u′=d h b.

Thus `4G u′²≡−p mod k′` and `(I′,b)=1` since `b<p`. Now `C′=(m+1)/4=Gd h`, and the new decomposition is

    4/p = 1/X′ + 1/(p C′) + b²/(p G I′).                         (4)

This numerator too is reduced, even if h and b have common factors. Indeed `(b,G)=1`; the new root credit `gcd(u′,X′/G)=d h` is exact. The two shifts satisfy `k′=p^(.9+o(1))` and `k≤p^.01`, while `C≥p^.99/4` and `C′=p^(.1+o(1))`. A payment of (4) by this very split requires `b=1`, i.e. `m|4Gp+1` in place of `m|4Gp+b²` (rebuild the row with 1); other splits are not excluded. In particular with `d=1` this exposes precisely the residue test `Q″|p+4G h² b²`, `Q″≡−1 mod 4G h` in RETUNE §4 at `Q″=m`, **not** its requested small bound for b.

To see the REM link, use site notation `q=4st−1, Q=4Iv−1, w=qI−pt, r=4vw−q`. For the first row take the q,t,I above and `s=Gd`; then `w=d h²`. Choose v by

    4I v≡1 mod m,        q/(4w)+m < v ≤ q/(4w)+2m.

This is possible by `(m,X)=1`, and `4mw<r≤8mw`. Hence `m|Q`. At the new diagonal m take `s′=Gd h, t′=1`, the displayed I′ and `v′=1`. Thus `w′=d h b²`, `r′=4w′−m>0`. In fact `r′/r<b²/(mh)=o(1)`; both sites have `max(w,r)≤p^(.3+o(1))` and satisfy the REM §4 activation and compulsion bounds. Also `χ(q)=χ(G)χ(k)=−1`; `χ(m)=−1` follows by reciprocity from `m|4Gp+b²` and `(G/m)=1` since `m≡−1 mod 4G`. These are positive product-divisor resets at fixed p, not continuations of a single word. At m, `t′=1` gives the fixed-product floor by REM (3); explicitly `r′<4w′`. For a replacement with `b=1` take `v′=G` to get `r′=1`.

## 3. Choosing h with the actual gcd, then b

Use J independent primes in `[Y,2Y]`, `Y=L^20`, with smooth log weights on that interval and `(-Gp/r)=+1`, excluding divisors of `2pGdkX`. Let m be their product. A single prime has mass `O(log L/Y)`, and its mean under **any** nonprincipal character of modulus `A≤p²`, `p∤A`, is `O(L^−9)`. Indeed the quadratic projector introduces a twist ramified at p, so both nonprincipal sums cost `O(√Y log(p A G Y))` by Dirichlet GRH with a smooth compactly supported weight, as in [SELLING §3](../z114/SELLING.md). Prime powers and deleted Euler factors cost `O(√Y log² Y+L log Y)`; the principal untwisted mass before restriction is asymptotic to a positive constant times Y by PNT. The same calculation with the negative sign at p, for a single progression by orthogonality, justifies the prime supplies in §1 (at scale `p^.005` the progression modulus is `p^o(1)`).

Condition on `m≡4Gd h₀−1 mod M`, `M=4Gd k`; this is a unit class. For J draws the probability of any unit class modulo any such `A≤p^.021` is `1/φ(A)` times `1+O(p^−.02)`, by character orthogonality since `(O(L^−9))^J=p^(−.045+o(1))`. The same holds for J−2 draws. Thus repeats after conditioning cost `O(J² log L/Y)` by fixing the two equal draws. We already have `m=p^(.1+o(1))`, `h=(m+1)/(4Gd)` in its required class and `(m,X)=1`.

**Coprimality with X.** For any squarefree `a≤p^.01` supported on X, the conditional probability of `a|h` is

    (1+O(p^−.02)) ∏_{l|a} δ_l,   δ_l = 1/l if l|4Gd, else 1/(l−1).

Indeed `k` is coprime to X; imposing `m≡−1 mod 4Gd a` fixes one unit class modulo `Ma≤p^.021`. On primes `l|X` through `L^5`, the survival product is `≫1/log L` by Mertens (or the classical prime harmonic estimate). Odd Bonferroni truncation just above `100 log L` gives this order as a lower bound: the sum of the densities is `O(log log L)`, so the exponential-series tail is `o(1/log L)` and the truncation uses moduli `exp(O((log L)²))` before M. For `L^5<l≤p^.01`, sum the single-prime bounds over `O(L)` prime factors for loss `O(L^−4)`.

For larger l, each particular m has unconditional mass at most `J! (O(log L/Y))^J≤p^(−.095+o(1))`. Conditional mass is `≤k p^(−.095+o(1))`. Each such `l|X` leaves at most `1+p^(.1+o(1))/(kl)` choices of h by CRT. Thus even summing over the large primes costs `O(p^−.004)` for large p. This gives `(h,X)=1` at negligible cost relative to the small-prime survival fraction.

**A short root on the new diagonal.** At distinct draws choose either root `z_r` of `−4Gp` per r; sample uniformly among the `2^J` independent signs by CRT. Write N=Gd. For the circle variable `[(z−1)/N]_m /m` (division in the group modulo m, least nonnegative representative), at each frequency `1≤j≤exp(.005 J)` the absolute Fourier coefficient is

    ∏_{r|m} |cos(2π j z_r (N m/r)^{-1}/r)|.

Retain just the first `a=⌊J/8⌋` factors, with product P of their primes. Given those distinct draws the remaining product is pointwise relatively uniform modulo PM on units, since `P≤p^(.0125+o(1))`, `M≤p^(.01+o(1))` and `(O(L^−9))^(J−a)=p^(−.039375+o(1))`. As always this estimate counts units only; the excluded repetitions are handled by putting zero on nondistinct tuples before upper-bounding the mean by the full unit sum. Thus with the M-digit imposed the inverses in the retained cosines are averaged over independent uniform units up to relative `1+o(1)`. For all but `o(J)` retained primes (those dividing j) the mean absolute cosine is at most `1/√2` by the second moment. Consequently the conditional mean of the coefficient restricted to distinct tuples is `≤exp(−.04 J)` for large p. Markov at `exp(−.02 J)`, a union over j and Erdős–Turán give discrepancy `O(exp(−.005 J))` on all but `o(1/log L)` conditional probability. The simultaneous gcd and distinctness conditions therefore leave a choice. The interval for `b=1+N [(z−1)/N]_m` in (2) has normalized length `exp(−.001 J)/N`, larger than the discrepancy. This gives (2) and the theorem.

**Limit.** An arbitrary lift can be made large without this construction. What is forced here is that the entire actual old numerator root occurs as credit, the landing has a smaller *reduced* numerator, and the same two choices work in an active signed REM step. The incoming lift also costs the entire product digit in §3. Choosing it this way cannot lower the previous level's minimum: in `h≡h₀ mod k` one can already take `h≤k exp(O((log L)²))` coprime to X by odd Bonferroni truncation at `100 log L` (one forbidden class per prime of X, density sum `≤log L+O(1)`, product `≫L^−2`, and `exp(O((log L)²))` rounding cost, as in RETUNE §3). Thus even the minimum with credit exactly `Gd` is much smaller than b. The short-root estimate here does not approach b=1.
