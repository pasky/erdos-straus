# DEFECT — transferring a selected lift into credit at a new REM diagonal

## §0

Result: At a BANK-type start satisfying (1) (`k≤p^.01`, `Gd≤exp(.0001 J)`, not general BANK §8), we choose a deliberately large lift with exact unpaid cofactor h and transfer all of h into credit at a new level; the remaining cofactor b satisfies `b/h≤exp(−.0008 J)` but `h,b=p^(.1+o(1))`, `b=h^(1−o(1))`.

Label: PROVED relative to Dirichlet GRH (Lean-checked, unrefereed as in [z84 LIT_SCOUT §2](../z84/LIT_SCOUT.md)), the classical smooth explicit formula, PNT, Mertens, quadratic reciprocity and Erdős–Turán; for activation only, [REM §4](../z121/REM.md) including [UNWIND §9](../z120/UNWIND.md). §3 adapts [z90 JOINT §§18–19](../z90/JOINT.md)'s root sampling and saving scale, giving the argument here. The additions are simultaneous compatibility with the prescribed product class and X-coprimality, and the credit and REM interpretation in §2. No effective onset or priority claim. The scale is astronomical: even `exp(−.0008 J)<1/2` needs `J≥867`, hence `log p>10^6` in the large-p regime.

Scope: Prescribed sufficiently large prime `p≡1 mod 8`. **The lift is selected jointly with the recipient, not optimized.** Both costs exceed k; b exceeds the least cost at k with the same initial credit `Gd` by a factor `≥p^(.09−o(1))` (§3). The signed REM product-divisor step decreases the determinant defect r only against a deliberately nonleast v; it **increases** it compared with the old least-v defect. Neither decrease beats a minimum. This is not a capped ES result or a proof of ordinary ES.

Addendum §4 (PROVED with the same inputs): two changes transfer each unpaid cofactor into the next credit, but credits `1→H→H₂` are **not cumulative**. The first cost `H∼p/k` is deliberately inflated (`H²≫p`, not a compact BANK start); both the middle level and its p-free integral denominator exceed p. The separate REM §4 activation uses a rebound, not the width H² or two consecutive drops. Same screens and no improvement below the old minimum.

Review: Cross-lab Opus, all ACCEPT-WITH-FIXES.

* At `0d875105d`, [A](../../data/z128/xreview/REVIEW_DEFECT_OPUS.md) `72ddf4009`, [B](../../data/z128/xreview/REVIEW_DEFECT_OPUSB.md) `03f4a74aa` and [C](../../data/z128/xreview/REVIEW_DEFECT_OPUSC.md) `9a452b41e` checked §§0–3, including the arithmetic, REM hypotheses and §3 analytic argument at exponent level. Toy replays: A 150 instances and 116 Fourier checks, B 300 instances, 3,000 supply and 1,740 Fourier checks, C 40 lifts. B's unit-support qualification was applied at `3f049a168`.
* At `3f049a168`, [D](../../data/z128/xreview/REVIEW_DEFECT_OPUSD.md) `46a6b5fd9` and [E](../../data/z128/xreview/REVIEW_DEFECT_OPUSE.md) `4a723a404` checked §§1–4 including the §3 correction, analytical orders and §4 sieve and rebound. D tested 1,174 §2 instances, 480 §4 chains and 90,080 sieve triples; E tested 2,984 §2 pairs and 3,329 §4 lifts (728 split squarefree m, all roots there). Toy arithmetic only: unrestricted toy b need not give the asymptotic drop. E did not check the fixed-product floor; A–C did. No numerical verification of asymptotic ranges, independent reproof of the GRH estimates or REM activation, or priority audit. Remaining wording and scope fixes applied here, not independently re-audited.

Triage: NULL (positive construction only)

STATUS delta: none

|Screen|Where used|
|---|---|
|F1 odd squares|Both signed diagonals require negative character on units, impossible at an odd square. No mixed/scaled exclusion.|
|F2 numerator eight|The widths are four and we use that 4 is square; no extra even multiplier. No inference at 131 or 241.|
|F3 composites|Prime p for the sign projection and unit tests, no conclusion at 4545.|
|F4 restricted|No supply of any restricted hit. With G fixed the last test is even a restricted family, not to be presumed universal (e.g. `II₁` at 3361).|

All sampling is over auxiliary primes at the given p. We do not infer a class from its sign, pool private primes across shifts, or require an ES completion at X even when X has the many prescribed factors of §1. Both integral denominators `X,p C` change to `X′,p C′`; to replace b by 1 in §2 requires `m|4Gp+1`.

Comparisons to [RETUNE](RETUNE.md) use `d8e114327:notes/z128/RETUNE.md` (integrated separately). We give the credit notation and relevant test here; its all-lift minimum `μ_Z` is compared only on its domain of Mordell-hard primes.

## 1. Statement

Put `L=log p`, `J=⌊L/(200 log L)⌋`. Fix

    k≡3 mod 4,   k≤p^.01,   χ(k)=−1,   X=(p+k)/4,   χ=(·/p),
    G odd squarefree,   χ(G)=1,   d≥1,   Gd | X,   Gd ≤ exp(.0001 J),
    4G d² h₀²≡−p mod k,      gcd(4Gd h₀−1,k)=1.                    (1)

Given the root congruence, `χ(k)=−1` and `χ(G)=1` are equivalent: `−χ(k)=(−p/k)=(G/k)=(−k/G)=(p/G)=χ(G)` by reciprocity and `G|X`. One may orient roots prime by prime to meet the last gcd, since the two opposite roots are units and k is odd. Use any prescribed orientation satisfying it. These are BANK-type starts; the theorem does **not** require the specific large alphabet of [BANK §8](../z127/BANK.md). For example take a prime `k≡3 mod 4` negative at p of size `≍L^10` and `G=d=1`. More generally, given `G,d` as above without k, take a prime `k≡−p mod 4Gd`, negative at p, at scale `p^.005`. The GRH prime estimate used in §3 gives each supply; then `(G/k)=(p/G)=1`, and the root exists. For a common rich start one may impose `k≡−p mod 4F` with F the product of odd primes up to `.00001 J`, again at scale `p^.005`: `F≤exp(.00002 J)` by PNT. At this k every `Gd|F` with `χ(G)=1` works (including at least half the divisors G at d=1).

**Theorem.** For every (1) there are positive integers h,b and m with

    h≡h₀ mod k,   (h,X)=1,    m=4Gd h−1=p^(.1+o(1)),   (m,X)=1,
    m | 4Gp+b²,   (b,Gd)=1,   m exp(−.001 J)<b<2m exp(−.001 J).    (2)

The two §2 sites are active by REM §4 with negative first diagonal and `p>16 max(w,r)²` in REM notation. The new diagonal divides the old **opposite** diagonal. The strict drop in r is from the designed v, not the least v. Both rows have the same G. As in [RETUNE §1](RETUNE.md), for a root u on a row X define the credit as `G·gcd(u,X/G)` and cost as `u/gcd(u,X/G)`. Here their respective (credit, exact cost) pairs are

    (Gd, h) → (Gd h, b),         b/h ≤ exp(−.0008 J).

In particular the new raw root `d h b` is larger, not smaller. Both costs exceed every fixed power of RETUNE §1's smallest `B=exp(W)` at `W=√(L log L)`. For a hard prime and any `Z≥Gd`, `μ_Z(k)` (least cost among all lifts and coefficients of credit at most Z) is at most the same-credit bound of §3, far below b.

## 2. Arithmetic: carrying the credit and getting a legal product step

For a direct root `u=d h`, let

    q=(p+4G d² h²)/k,    C=(q+1)/4,   I=X/(Gd),    t=C/(Gd).

Here `k C=X+Gd²h²`, so t is integral, `k t=I+d h²`. The old triple is

    4/p = 1/X + 1/(p C) + h²/(p G I t).                           (3)

The last numerator is reduced since `(h,X)=1`, `h<p`, `k t=I+d h²`; also `gcd(u,X/G)=d` exactly. The root is a lift of the prescribed class (1); it still has `G k u, G u²=o(p)`, so the positive floor in BANK §8 works, not necessarily with `u<k/2`. The floor remainder is not the price in (3).

At (2) put `I′=(p+d h b²)/m`, integral since `4G d h=m+1`. The new additive level, denominator and root are

    k′=(p+4G(d h b)²)/m = 4G d h I′−p,   X′=Gd h I′,   u′=d h b.

Thus `4G u′²≡−p mod k′` and `(I′,b)=1` since `b<p`. Now `C′=(m+1)/4=Gd h`, and the new decomposition is

    4/p = 1/X′ + 1/(p C′) + b²/(p G I′).                         (4)

This numerator too is reduced since `(b,G I′)=1` and `b<p`. Transfer of h into credit is built into `m=4Gd h−1`: both `C′` and `X′` contain `Gd h`, and `gcd(u′,X′/G)=d h·gcd(b,I′)=d h` gives credit **exactly** `Gd h`. We do not control `gcd(b,h)`; primes of the new cost may thus occur in both integral denominators. The two shifts satisfy `k′=p^(.9+o(1))` and `k≤p^.01`, while `C≥p^.99/4` and `C′=p^(.1+o(1))`.

This split would pay at `b=1`, requiring `m|4Gp+1` instead of `m|4Gp+b²` (rebuild the row with 1); other splits are not excluded. With `d=1` this is the divisibility part of the variable-w test before RETUNE §4 (7): `Q″|p+4G h² b²`, `Q″≡−1 mod 4G h`, with `Q″=m`, `w=b`. Here h is selected, **not** inherited from RETUNE's endpoint, and `b=p^(.1+o(1))`, not the requested `w≤B`. For a given h with `p∤m`, even existence of this b-congruence requires `−Gp` square at every prime divisor of `4Gd h−1`; §3 chooses m itself.

To see the REM link, use site notation `q=4st−1, Q=4Iv−1, w=qI−pt, r=4vw−q`. For the first row take the q,t,I above and `s=Gd`; then `w=d h²`. Choose v by

    4I v≡1 mod m,        q/(4w)+m < v ≤ q/(4w)+2m.

This is possible by `(m,X)=1`, and `4mw<r≤8mw`. Hence `m|Q`. At the new diagonal m take `s′=Gd h, t′=1`, the displayed I′ and `v′=1`. Thus `w′=d h b²`, `r′=4w′−m>0`. In fact `r′/r<b²/(mh)=o(1)`; both sites have `max(w,r)≤p^(.3+o(1))` and satisfy the REM §4 activation and compulsion bounds. Also `χ(q)=χ(G)χ(k)=−1`; `χ(m)=−1` follows by reciprocity from `m|4Gp+b²` and `(G/m)=1` since `m≡−1 mod 4G`. This is a positive product-divisor reset at fixed p, not continuation of a single word. The successor has `2w′>m`, so we invoke only REM §4 activation and compulsion, not the small-width prefix and chain conclusions of REM §§1–3. The arithmetic REM (3) at fixed `(m,s′w′)` allows lower defects only of the form `r′−4i w′/gcd(w′,t′)≥1` for positive integers i. Here `t′=1` and `r′<4w′`, so none exists. For a replacement with `b=1` take `v′=G` to get `r′=1`.

In contrast the first v is chosen in the **second** interval of length m above `q/(4w)` to make r large. At the unconstrained least v giving positive defect for the old `q,I,t` one has `r_min<4w=4d h²`, whereas `r′/(4w)∼b²/h=p^(.1+o(1))`. Thus `r′>r_min` by at least a power of p.

## 3. Choosing h with the actual gcd, then b

For comparison, when `G=d=1`, given a compatible h with `m=4h−1` a single split prime, a least positive root up to sign already gives `b<m/2<2h`. The gain in §3 is the subpower factor `exp(−cJ)` in the ratio, together with the lift and gcd conditions, not a power saving.

Use J independent primes ρ in `[Y,2Y]`, `Y=L^20`, with smooth log weights on that interval and `(-Gp/ρ)=+1`, excluding divisors of `2pGdkX`. Let m be their product. A single prime has mass `O(log L/Y)`, and its mean under **any** nonprincipal character of modulus `A≤p²`, `p∤A`, is `O(L^−9)`. Indeed the quadratic projector introduces a twist ramified at p, so both nonprincipal sums cost `O(√Y log(p A G Y))` by Dirichlet GRH with a smooth compactly supported weight, as in [SELLING §3](../z114/SELLING.md). Prime powers and deleted Euler factors cost `O(√Y log² Y+L log Y)`; the principal untwisted mass before restriction is asymptotic to a positive constant times Y by PNT. The same calculation with the negative sign at p, for a single progression by orthogonality, justifies the prime supplies in §1 (at scale `p^.005` the progression modulus is `p^o(1)`).

Condition on `m≡4Gd h₀−1 mod M`, `M=4Gd k`; this is a unit class. For J draws the probability of any unit class modulo any such `A≤p^.021` **supported on the excluded primes** is `1/φ(A)` times `1+O(p^−.02)`, by character orthogonality since `(O(L^−9))^J=p^(−.045+o(1))`. The same holds for J−2 draws. With other prime factors of A the same upper bound suffices: the principal-character mean can then be below one. Thus repeats after conditioning cost `O(J² log L/Y)` by fixing the two equal draws. We already have `m=p^(.1+o(1))`, `h=(m+1)/(4Gd)` in its required class and `(m,X)=1`.

**Coprimality with X.** For any squarefree `a≤p^.01` supported on X, the conditional probability of `a|h` is

    (1+O(p^−.02)) ∏_{l|a} δ_l,   δ_l = 1/l if l|4Gd, else 1/(l−1).

Indeed `k` is coprime to X; imposing `m≡−1 mod 4Gd a` fixes one unit class modulo `Ma≤p^.021`. On primes `l|X` through `L^5`, the survival product is `≫1/log L` by Mertens (or the classical prime harmonic estimate). Odd Bonferroni truncation just above `100 log L` gives this order as a lower bound: the sum of the densities is `O(log log L)`, so the exponential-series tail is `o((log L)^−2)`. There are `exp(O((log L)²))` subset terms, with a of at most this size; summing the relative errors `O(p^−.02)` against the model terms costs at most `p^(−.02+o(1))`. For `L^5<l≤p^.01`, sum the single-prime bounds over `O(L)` prime factors for loss `O(L^−4)`.

For larger l, each particular m has unconditional mass at most `J! (O(log L/Y))^J≤p^(−.095+o(1))`. Conditional mass is `≤k p^(−.095+o(1))`. Each such `l|X` leaves at most `1+p^(.1+o(1))/(kl)` choices of h by CRT. Thus even summing over the large primes costs `O(p^−.004)` for large p. This gives `(h,X)=1` at negligible cost relative to the small-prime survival fraction.

**A short root on the new diagonal.** At distinct draws choose either root `z_ρ` of `−4Gp` per ρ; sample uniformly among the `2^J` independent signs by CRT. Write N=Gd. For the circle variable `[(z−1)/N]_m /m` (division in the group modulo m, least nonnegative representative), at each frequency `1≤j≤exp(.005 J)` the absolute Fourier coefficient is

    ∏_{ρ|m} |cos(2π j z_ρ (N m/ρ)^{-1}/ρ)|.

Retain just the first `n=⌊J/8⌋` factors, with product P of their primes. Given those distinct draws the remaining product gives each unit class modulo PM probability at most `(1+o(1))/φ(PM)`, since `P≤p^(.0125+o(1))`, `M≤p^(.01+o(1))` and `(O(L^−9))^(J−n)=p^(−.039375+o(1))`. As always this estimate counts units only; the excluded repetitions are handled by putting zero on nondistinct tuples before upper-bounding the mean by the full unit sum. Thus with the M-digit imposed the inverses in the retained cosines are averaged over independent uniform units up to relative `1+o(1)`. For all but `o(J)` retained primes (those dividing j) the mean absolute cosine is at most `1/√2` by the second moment. Consequently the conditional mean of the coefficient restricted to distinct tuples is `≤exp(−.04 J)` for large p. Markov at `exp(−.02 J)`, a union over j and Erdős–Turán give discrepancy `O(exp(−.005 J))` except on distinct tuples of conditional probability `O(exp(−.015 J))=o((log L)^−2)` (repeats were counted separately). The simultaneous gcd and distinctness conditions therefore leave a choice. The interval for `b=1+N [(z−1)/N]_m` in (2) has normalized length `exp(−.001 J)/N`, larger than the discrepancy. This gives (2) and the theorem.

**Limit.** An arbitrary lift can be made large without this construction. What is forced here is that the entire actual old numerator root occurs as credit, the landing has a smaller *reduced* numerator, and the same two choices work in an active signed REM step. We enforce only a residue for the incoming h and set its size by the large product m. This cannot lower the previous level's minimum: in `h≡h₀ mod k` one can already take `h≤k exp(O((log L)²))` coprime to X by odd Bonferroni truncation at `100 log L` (one forbidden class per prime of X, density sum `≤log L+O(1)`, product `≫L^−2`, and `exp(O((log L)²))` rounding cost, as in RETUNE §3). Thus even the minimum with credit exactly `Gd` is much smaller than b. The short-root estimate here does not approach b=1.

## 4. Two transfers by a complementary factor

At each sufficiently large `p≡1 (8)` take a prime `k≍L^10`, `k≡3 (8)`, `χ(k)=−1` as in §1. Take `G=d=1`. We can achieve the following **two** exact (credit, unpaid root) changes:

    (1,H) → (H,H₂) → (H₂,b),   H∼p/k,   H₂=p^(.1+o(1)),   b/H₂≤exp(−.0008 J).

The first lift H is deliberately huge: `H²≫p`, so BANK §8's compact floor argument does not apply. This uses the positive arithmetic (3)–(4) without an upper bound on the additive level. Credit H is released in the second change: it falls to H₂, not `H H₂`. This is not a chain of RETUNE transitions, which require cumulative credits in d.

Choose H₂ and b with the sizes and `m|4p+b²` of (2) at `G=d=1`, replacing the h residue **and** gcd requirements by those below. Put

    m=4H₂−1,     Q=(4p+H₂²)/k=4H−1,      I₂=(k+H₂²)/4.

To make H integral with `H≡h₀ mod k` (so `4H²≡−p mod k`), take either root `4h₀²≡−p mod k` and impose

    H₂ odd,      H₂²≡−4p+k(4h₀−1) mod k².

Either nonzero square root on the right modulo k lifts, and at least one choice has `k∤4H₂−1`. We thus prescribe a unit m-class modulo `8k²`. The orientation of h₀ is immaterial here: even `k|4h₀−1` is harmless since the unit class concerns m, not Q.

Require `(H,X)=1`, `(H,H₂)=1`, `(H,m)=1`. The first gives the exact numerator H² at X by (3). For the second row, `Q|4p+H₂²` gives `(p+H H₂²)/Q=I₂`. Hence (4) with `h=H, b=H₂` gives denominators `H I₂,p H,p I₂/H₂²`. Since `k∤H₂`, `(H₂,I₂)=1`, so `gcd(H H₂,H I₂)=H`. The extra condition `(H,H₂)=1` only keeps the middle cost's prime support out of both integral denominators. The middle level `4H I₂−p∼p H₂²/k` and `H I₂` both exceed p. Finally (4) at `h=H₂` gives denominators `H₂ I₃,p H₂,p I₃/b²` with `I₃=(p+H₂ b²)/m`. Here `(b,I₃)=1` since `b<p`, so the last reduced numerator is b² and `gcd(H₂ b,H₂ I₃)=H₂`; `gcd(b,H₂)` is uncontrolled, so the support separation need not persist.

**Simultaneous choices.** In §3 omit also prime divisors of `(4p+k)(64p+1+16k)` from the draws; this gives `(H,m)=1` by `4kH=4p+H₂²+k` and `4H₂≡1 mod m`. For the other gcds, at primes `l|X` forbid `H₂²≡3k mod l`, and at primes `l|4p+k` forbid `H₂≡0 mod l`. Indeed X is odd, and `4kH≡H₂²−3k mod X`. Both support sets are prime to `2k`; their intersection is supported at 3 since `4p+k−(p+k)=3p`. Thus we remove at most two of the `l−1` unit m-classes at each l, at most **one** at 3. Section 3 applies with `M=8k²`, these deletions and local densities equal to the numbers removed divided by `l−1`: the small-prime product is `≫1/(log L)²`, and each large prime costs at most two H₂-progressions with step `2k² l` (the single prescribed H₂-class modulo `2k²` is fixed in advance). The `O(exp(−.015 J))` exceptional probability in §3 is negligible against this product, giving b and both transfers.

**Separate REM realization.** Use the middle row's data at first diagonal k, opposite Q, `t=v=1`, §2's site letter I equal to H, width `kH−p=I₂` and **defect exactly H₂²**. Both diagonals are negative by `kQ≡H₂² mod p`. At fixed k and width, raise v to `m<v≤2m` with `4Hv≡1 mod m` using `(H,m)=1`. Now m divides the opposite diagonal. Drop from this rebound to the site `q′=m, s′=H₂, t′=v′=1, I′=I₃` of §2's shape with `G=d=1`, **not** to the diagonal `4H H₂−1` that retaining H would require. The rebound defect is `v(k+H₂²)−k≫m H₂²`, whereas `r′=4H₂ b²−m=o(m H₂²)` but **`r′>H₂²`**, a net increase.

A sufficient size guard for activation here is `H₂≤p^(1/6−ε)` with fixed small positive ε, as holds at `H₂=p^(.1+o(1))`: the rebound costs order `H₂³` since `k=o(H₂²)`. At our scale all three widths and defects are `≤p^(.3+o(1))`. This gives REM §4 activation and compulsion, not activation at width H². The middle and rebound sites have `2I₂>k`, and the successor has `2H₂ b²>m`; none uses REM §§1–3's narrow-width prefix or chain assertions. To go below the old lift scale one would need a small b among roots on `m=4H₂−1` with **H₂ itself short** in its prescribed class. The product construction needs room beyond that class modulus, and has no such conclusion.
