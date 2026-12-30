# ROUTE — prescribing the receiver, and the cost of a smooth launch

## §0

Result: Whole-debt transfers admit prescribed congruences and many distinct prime-label launches, but at almost all primes no smooth-label debt of §2 can be paid in the next step by Type II at a direct level.

Labels and coverage:
* §§1–2: PROVED elementary for the changed-launch payment test, rel. [CHARGE](../z129/CHARGE.md) §3 and [MICRO](../z131/MICRO.md) §5. At every sufficiently large hard p the strict transfer `(1,H) → (H,c)` admits any admissible H class modulo `M≤p^.01` and any c class modulo `D≤exp(.001 J)`. PROVED rel. Dirichlet GRH (external Lean verification reported in [z84 LIT_SCOUT](../z84/LIT_SCOUT.md) §2; unrefereed; transfer not formalized), the prime-character estimate, smoothed GRH explicit formula and PNT for the split mass via [DEFECT](../z128/DEFECT.md) §3's projection, Erdős–Turán, CRT and elementary divisor bounds. This adapts CHARGE §4 with `t≍p^.001` instead of `t≤L⁸`.
* §3: PROVED elementary (divisor bound, Rankin; PNT in fixed progressions for relative density). Outside power-sparse prime exceptions, for all (2), including CHARGE §4, **only the last arrow** from H or c into debt one at **direct** `x=(p+k)/4, 0<k<p` is barred, without requiring any retained slot. For H this covers both types; for c, all Type II and only Type I representations `x=Guv` with `v≥P^.15`. Type I with only `v<P^.15` (`Gu≫P^.85`) is not excluded. Neither are non-direct slots, intermediate smooth arrows followed by other transfers, or all [CUT](../z132/CUT.md) starts.
* §4: PROVED elementary, adapting [HINGE](../z132/HINGE.md) §2 and using [FREESLOT](FREESLOT.md) §1 (`aa71c0fd3`). A single divisor (4) with `b²/(4g)<n≤p^.12` suffices for a transfer from minimum b, even if both factors of N are prime.
* §5: At fixed p the b lacking many distinct prime-label launches (distinct levels) have relative count `≪(log X)^−70` in each indicated progression. PROVED rel. Dirichlet GRH as in §2, Mertens, reciprocity, CRT and CHARGE §3; compatibility paragraph also rel. CUT §2 (5) with its inputs.
* §6: Off (9) every direct Type II payment accepts every divisor `1<b≤2p^.06` of its credit, changing both integral slots; also Type I with `v≥P^.15`, not asserted for smaller v. PROVED rel. Bombieri–Vinogradov, Mertens, divisor moments, CRT and the CHARGE lock, not GRH, with [SCARCITY](../z128/SCARCITY.md) §1's cited [EXTREME](../z80/EXTREME.md) moment for Type I.
* §7: With CUT's polylog-scale planting, off the stated prime exceptions a successful signed ratio needs a prime beyond `exp((log X)^A)` for each fixed A separately; for a single successful divisor both it and its complement do. PROVED rel. Brun–Titchmarsh, Mertens, Stirling and Rankin. Not an exclusion on concentrated banks under their occurrence hypothesis.

Scope: Minima unrestricted **at their own levels**, not over levels. Section 2's second lift is unpaid. Sections 4–6 supply launches, not a paid receiver at fixed p. They may choose the launch after the receiver. Section 5 does not control sparse payers; §6 varies p and is not better ES coverage. No ES conclusion, effective onset or priority claim.

Review: Two hostile cross-lab Opus reviews, both ACCEPT-WITH-FIXES in their respective scopes.
* [A](../../data/z133/xreview/REVIEW_ROUTE_OPUS.md) (`eafbf603b`) at `cd5d25f0f`: §§0–3, §2 at exponent level; replayed §1 identities, §2 cosine factors and four toy launches (capped search, not the lock), §3 Type II counting identities. Did not rederive GRH, DEFECT's projection or the CHARGE lock; FREESLOT read only through §1.
* [B](../../data/z133/xreview/REVIEW_ROUTE_OPUSB.md) (`7b28e7e78`) at `42246a4bc`: §§4–7, their §0 entries and screens, not a re-review of §§1–3. Replayed 60 dual and 60 prime-label launches with exhaustive minimum checks at toy sizes, plus reciprocity. No separate verification of CUT's `4R` variant, the inherited FREESLOT lock, EXTREME moment or §7's `g=3,7` application. Neither review tested asymptotic ranges or priority. These post-review clarifications were not separately audited.

Triage: BARRIER-SCOPED (routing whole debts from smooth labels; small-factor ratios at CUT); partial transfer otherwise NULL.

STATUS delta: none.

|Screen|Where|
|---|---|
|F1 odd squares|No split launch prime `t≡3 mod 4` for `−p` at an odd unit square. In §4 at `p=n₀²`, `b=16g a′`, `(n₀,b)=1`, N is `n₀²+(8a′)²` or `n₀²+2(8a′)²`. Its prime factors are respectively 1 mod 4 or 1,3 mod 8, so no divisor s is `−1 mod 4g`. In §5 at a unit square `(−p/q)=−1`, hence `R_q=0`.|
|F2 numerator eight|No numerator-eight supply at 131,241: (4) would even pay `64g/p` and is a hypothesis; the launches alone do not pay.|
|F3 composites|Prime p enters the sign, coprimality and reverse count. No assertion at 4545.|
|F4 restricted|Not a construction of ★, López or II₁; no such prediction at 409,2521,3361.|

Sections 1–2 and 4–5 hold p fixed, also near squares. Section 3 varies p **only to test universality of a method**, and §6 to match actual receivers on a distribution family. The new step there is to price a moving incoming congruence simultaneously with divisibility at a different paid x, rather than a fixed alphabet inside x as in [SCARCITY](../z128/SCARCITY.md) §§1–2. No lower bound at the tied divisor is proved.

## 1. Two possible charges on the same integer

Let p be a large prime in the six Mordell classes. At a direct `0<k<p`, `k≡3 mod 4`, `x=(p+k)/4`, minimize over both types and all positive lifts

    T=1 (I) or p (II),     G|x,   k|T+4Gu²,
    d=(u,x/G),   credit Gd,   debt u/d.

For `x=Gdv, u=d` the debt is one. Equivalently `k|d+v` in II, `k|p d+v` in I, by multiplying by v and using `p≡4x mod k`. In II, with `j=(d+v)/k`, the paid denominators are `x,pGdj,pGvj`; in I take `j=(p d+v)/k` and denominators `x,pGdj,Gvj`.

Use the CUT notation with `g=1` or 2, `4g|b`, `b≤p^.06`,

    z=b/(4g),      N=p+4g z²=p+b²/(4g),     N≡p mod b.

The receiver test of the parallel z133 note [FREESLOT](FREESLOT.md) §1 (3) at `aa71c0fd3` is: if `16g|b` and `r|N`, `r≡−p mod 4b`, then take `k′=r`, `x′=(p+r)/4`, `G′=16g,u′=b/(16g)`, exact credit b. Indeed `N=p+4G′u′²`, `b|x′`, and `r<p` since `N≡p mod 4b`, so `N/r≡−1 mod 4b`. This pays the whole b at a CUT arrival of debt b. It cannot be the unpaid arrival's own direct level.

If allowed to change the launch, **modulus b suffices**: this uses the classical Type II test of MICRO §5. Take any `m|N, m≡−1 mod 4g`, `m≤p^.06`, for example `m=Pq` from CUT (1). At

    k=N/m,      G=g,      u=z,
    d=(z,(m+1)/(4g)),     credit gd,     debt z/d

we have an unrestricted minimum. In fact `x=k(m+1)/4−g z²`, `(z,k)=1`, giving the gcd. This is a direct level as `N=p+o(p)`, `m≥3`. If `z>d`, CHARGE §3 (2) applies with `R=g z²`, `x/k≤m`, `W=z/d`: the larger size bound has order at most `O(p^.60)` versus `k≥p^.94`. If `z=d`, it already pays. Now **any** divisor `n|N` in either class `−1,−p mod b` gives a receiver: replace n by `N/n` in the latter case to have `n≡−1 mod b`. Then `k′=N/n`, `G′=g, u′=z` pays with credit `gz` by the same identity, as `n≥b−1≥3`. This covers all the preceding debt `z/d`, **not** necessarily b. No claim that CUT supplies n.

## 2. A progression on the receiving label before the drop

Put `L=log p, J=⌊L/(400 log L)⌋`. Prescribe, even as functions of p,

    H≡v mod M,    M≤p^.01,    (4v−1,M)=1,
    c≡a mod D,    D≤exp(.001 J),

with arbitrary a and positive M,D. There are direct levels with (exhibited credit, unrestricted minimum debt)

    (1,H) → (H,c),        m=4H−1=p^(.05+o(1)),
    m exp(−.001J)<c<2m exp(−.001J),       m|4p+c².                 (1)

In particular the receiving label m is in the preassigned unit class `4v−1 mod 4M`. One may insist on `16|c` for the `g=1` test of [FREESLOT](FREESLOT.md) §1 (3) (`aa71c0fd3`), or use other fixed factors. Neither prescription is itself a payment. Compare [FAN](../z130/FAN.md) §1 (a different incoming-credit prescription and preparation for another arrow) and [HUB](../z132/HUB.md) §1 (progression **after** a strict drop, more control on size and multiplicity).

**Launch prime.** Take a prime `p^.001<t≤2p^.001`, `t≡3 mod 8`, split for `−p`, coprime to M and with `f=(t+1)/4` coprime to M. Indeed among the indicated primes require `t≢−1 mod r` for odd prime factors r of M. Inclusion–exclusion with the GRH prime-character estimate gives log-weighted main term

    (p^.001/8) ∏_{r|M, r odd prime}(1−1/(r−1)) = p^(.001−o(1))

and error `O(2^ω(M) p^.0005 L²)`: the sign twist remains nonprincipal at p, all conductors have log `O(L)`, and each odd divisor gives one unit progression combined with the 8-class. Removing primes of M costs `O(L)`. We used `2^ω(M)=p^o(1)` and f odd.

For the product m require

    m≡4v−1 mod 4M,    m≡1 mod f,    t|p+4H²,     H=(m+1)/4.

The last condition prescribes one of two classes `−1±2√(−p) mod t`; choose a unit. Thus a single unit class modulo `Q=4Mft≤p^(.012+o(1))` suffices. It guarantees `(H,f)=1`.

**Sampling check.** As in CHARGE §4 draw J independent primes in `[L²⁰,2L²⁰]`, split for `−p`, weighted by log times a fixed smooth nonnegative nonzero bump inside `(1,2)` on the scaled primes, excluding divisors of `2pQD`. Take their product m. The deletion costs `O(L)` in log weight. Each atom has mass `O(log L/L²⁰)`. Each nonprincipal character of modulus `A≤p²`, `p∤A`, has mean `O(L^−9)`: project onto the split primes as in [DEFECT](../z128/DEFECT.md) §3. The twist by the quadratic sign remains ramified at p; the smoothed GRH explicit formula gives `O(L¹⁰ log(p A L))` for each nonprincipal sum, prime powers cost `O(L¹⁰ log² L)` and the split mass is `≍L²⁰` by the same calculation with the principal term. All draws are units modulo Q. By orthogonality the required Q-class has probability `(1+o(1))/φ(Q)`, even for any prescribed class and J−2 draws, since the nonprincipal error per class is at most `p^(−.0225+o(1))`. Thus conditionally the chance of repeats is `O(J² log L/L²⁰)` by fixing the two coincident positions.

For distinct draws take all CRT roots j of `(a+D j)²≡−4p mod m`, with uniform independent signs. For each frequency `1≤h≤exp(.005 J)`, the absolute Fourier coefficient at `j/m` is bounded by the product of the first `n=⌊J/8⌋` absolute cosines. Indeed in each CRT coordinate the additive shift contributes only a phase, and the sign switch multiplies the local nonzero root by the inverse of D and of the complementary prime product. With these n primes fixed and distinct, write their product as B. The remaining draws give any prescribed unit class modulo `BQ` probability at most `(1+o(1))/φ(BQ)`: their principal unit mass is at most one, the nonprincipal error `≤p^(−.01968+o(1))` and `BQ≤p^(.01825+o(1))`. To upper-bound the expectation with the indicator of distinctness, drop distinctness only after keeping the unit condition. Thus conditional on the Q-class the expectation is at most `1+o(1)` times the uniform-unit mean of the product, since the remaining product makes the inverses independent uniform units modulo the primes of B in this comparison. At each prime not dividing h the second moment of cosine is at most `1/2` by summing the doubled angle. Only `o(J)` primes can divide h. The expected coefficient with the indicator is therefore `≤exp(−.04 J)` eventually. Markov at `exp(−.02 J)`, a union over h, and Erdős–Turán give discrepancy `O(exp(−.005 J))` on some distinct tuple. With `0≤a<D`, (1)'s interval for `c=a+Dj` has normalized length `exp(−.001J)/D≥exp(−.002J)` inside `[0,1]`, so c exists.

**Transfer.** Use CHARGE §4 (4) with `b=c`:

    k₀=(p+4H²)/t,     G₀=1,   u₀=H,
    k₁=(p+4H²c²)/m,   G₁=1,   u₁=Hc.

Both levels are direct since `4H≡1 mod m`, `m,t≡3 mod 4` and both numerators are `p+o(p)`. At the first `(H,x₀)=(H,f)=1`. At the second `x₁=H V`, `m V=p+H c²`, hence `(c,V)=1`. Both locks follow from CHARGE §3 (2), since `x/k≤p^(.05+o(1))`, `R≤p^(.20+o(1))`, `W≤p^(.05+o(1))` and `k≥p^(.95−o(1))`; the larger left side is `≤p^(.70+o(1))`. In particular `H/c>exp(.001 J)/8` eventually exceeds one. ∎

## 3. The last arrow from a smooth label: direct Type II and a Type I range

**Theorem.** For primes `P<p≤2P` discard at most `P^(1−.049/22+o(1))` inputs. Simultaneously for **every**

    P^.049≤m≤P^.051,     m odd,     all prime factors ≤(log P)^21,
    m|4p+c²,             1≤c≤P^.06,                                 (2)

there is no direct Type II payment at any `x=(p+k)/4` with `c|16x`. Nor is there a direct Type I payment represented by `x=Guv`, `k|1+4Gu²`, `v≥P^.15`, with `c|16x`. Separately, when `m≡−1 mod 4`, for `H=(m+1)/4` **neither type** can pay at a direct x with `H|16x` (no c required).

In particular after a smooth launch (1) with `16|c`, even a divisor of `p+c²/4` *outside* the launch bank cannot supply the §1 receiver `−1` or `−p mod c` for `b=c,g=1`. For that receiver `c|4x`. The same exclusion applies to all of CHARGE §4's smooth labels at once. In the actual two-step attempt the last credit would be divisible by c and hence `c|x`. Changing denominators, changing both labels or releasing the old H does not rescue this **Type II** demand on a density-one set. This is not an obstruction at every fixed p; for example it does not exclude conditional use after proving some exceptional behavior of p.

**Proof.** Rankin's trick gives

    ∑_{m as in (2), first line} 1/m ≤ P^(−.049/22) ∏_{r≤(log P)^21 prime}(1−r^(−21/22))^−1
                                      ≤ P^(−.049/22+o(1)).           (3)

Indeed the log of the product is `O((log P)^(21/22))` even summing over integers. For H, there are `O(P/H)` multiples of `H/(H,16)` in the range of x. For each, the reverse count of SCARCITY §1 gives at most `P^o(1)` p's: factor `x=Guv`, then k divides `u+v` or `1+4Gu²`. Sum by (3).

Fix m. We show a cost `P^(1+o(1))/m` for c. Since `p>m` and m is odd we have `(c,m)=1`. Allow all positive allocations `x=Guv` with `P/4<x<P`, `p=4Guv−k`. In II, `k|u+v`; we may assume `(u,v)=1` by transferring the common factor squared to G, since `(k,x)=1`. In I, `k|1+4Gu²`; we need no reduction. Use dyadic boxes, writing sizes as `G₀,U,V` with `G₀ U V≍P`. Their logarithmic number and all fixed divisor-function losses on integers of polynomial size in P are `P^o(1)`.

* Type II with `G≥P^.15`: fix u,v and k dividing `u+v` and vary G. Type I with `v≥P^.15`: fix G,u and k dividing `1+4Gu²` and vary v. In both cases the variable w of size W has `p=4A w−k`, with A the product of the other two factors, k having `P^o(1)` possibilities per pair. Write `c=c₀ c₁` with `c₀|16A, c₁|w`. For fixed `c₀,c₁`, the condition `m|4p+c²` cuts w to at most one class modulo `m/(m,A)`. By CRT the number of w is

      ≪ W (m,A)/(m c₁),

  absorbing rounding since `W≫P^.15` and `m c₁≤P^.111`. Sum over `c₀|16A` and harmonically over `c₁≤P^.06`. The sum of `(m,A)` over the two fixed factors is `≤P^o(1) P/W`: group by their product A with divisor-bounded multiplicity and use `(m,A)≤∑_{d|m,d|A}d`.

* Remaining Type II: `G<P^.15`, order `v≥u`, so `v≫P^.425`. Write `k h=u+v`, and let `w=max(k,h)`, `t=min(k,h)`, of sizes W,T, so `TW≍V`, `W≫P^.2125`. With G,u,t fixed,

      v=t w−u,    p=(4G u t−ε)w−4G u²−(1−ε)t,
      ε=1 if w=k,   0 if w=h.

  Break ties either way. Now `c₀|16G u`, `c₁|v` and `c=c₀ c₁`. We have `(v,t)=1` since `(u,v)=1`, so `c₁|tw−u` gives a single w class mod `c₁`. As above the count for fixed `c₀,c₁` is

      ≪ W (m,4G u t−ε)/(m c₁).

  Sum over the c-factors as before. To sum the gcd, put `a=G u t≍P/W`. Each a costs at most `P^o(1)` triples. For `d|m` dividing `4a−ε>0` we have `d≪P/W`, so there are `O(P/(Wd))` such a by the single progression modulo d, including rounding. Thus the gcd sum is again `≤P^o(1) P/W`.

This proves the asserted per-m cost and (3) finishes the proof. It used the whole integer divisibility `m|4p+c²`, not just split signs. ∎

## 4. A single unsmooth divisor can suffice on the dual side

Here and below the **original b** is credited. Use [FREESLOT](FREESLOT.md) §§1–2 (pin `aa71c0fd3`) with `g=1` or 2, `16g|b`, `b≤2p^.06`, writing

    B=b²/(4g),      N=p+B,         n|N,      n≡−1 mod 4b.             (4)

Take the corresponding §1 payment `k=N/n`, with `x=b V′`, `h′=(n+1)/(4b)`, other denominators `pb h′,p·16g V′ h′`. We impose no inequality on n unless indicated. Its existence is the hypothesis, not a result of the construction. Given n, either of these **alternative** conditions gives a strict transfer from an unrestricted minimum b at another level with neither old integral slot kept:

* A divisor `s|N`, `s≡−1 mod 4g`, `s≤p^.07`, `s≠n`. This is FREESLOT (2) with `m=s`; the extra constant 2 on b is within its `.061` bound for large p.
* A divisor `s|N`, `s≡−1 mod 4g`, `B<s≤p^.12`, `s≠k`. The **complementary** label `m=N/s` now serves, although `m≥p^.88` is far beyond that lock's range. In particular any (4) with `B<n≤p^.12` works just by taking `s=n`, **even if n and k are both prime**. Also, a single s in the overlap `B<s≤p^.07` works before deciding which n to use, as it cannot equal both k and n.

**Proof of the second assertion.** We have `m≡−1 mod 4g` by `p≡1 mod 8`. Take

    G=g,      v=s+B,       d=(m+1)/(4g),     x₀=g d v,
    k₀=4x₀−p=v+d b²,      u₀=d b.

Indeed `p=(4gv−b²)d−v` and `k₀=4x₀−p` since `4gv−b²=4gs`. This is direct: `k₀=s+2B+mB<p=ms−B` because `m(s−B)≥m>s+3B`. Also `(v,gb)=1`, `(v,d)=1` by primality of p, and `p b²≡−4g v² mod k₀`. This is a II lift, debt b, credit `gd`, second denominator `p(m+1)/4`. Its third denominator `pgv/b²` is nonintegral. The paid second denominator is different since `m≠n`; the other paid p-slot divided by p is at least `4g p/b`, whereas `(m+1)/4≤(N/B+1)/4<4g p/b`. The old x₀ cannot occur by minimality below and the split criterion of [CHARGE](../z129/CHARGE.md) §3: a completion at this x₀ would give debt one. The first assertion has the same slot check, with `m=s≤p^.07`.

For the minimum, adapt [HINGE](../z132/HINGE.md) §2, keeping v and b separate in its estimates. Write `Y=b²`, `C=x₀/k₀≤g v/Y`, `k₀≥pY/(4g v)`. At a competitor of debt `z≤b`, write `x₀=F a V, u=a z`. The tests give

    I: k₀ | Y V−4g v² a z²,          II: k₀ | V+a z².

Equality to zero in I would imply `v²|V` and hence `v|d`, impossible. Thus either `V≥k₀/(2Y)` or `a≥k₀/(8g v² b²)`. In the first case `F a²≤4 C² Y²`; the original lift excludes I by size and in II gives `k₀|Y F a² z²−g v²`, forcing `Y|g`, impossible. In the second case `F V²≤64 g⁴ v⁶`. Multiply by FV and use `x₀Y≡−g v² mod k₀`, obtaining

    I: k₀ | Y² F V²+4g²v⁴ z²,         II: k₀ | Y F V²−g v² z².

Again size forces equality, hence II and `Y|g z²`; squarefreeness gives `b|z`. Indeed all the tested small dividends are `O(v⁶ b⁴)=o(k₀)` since `v≤2p^.12`, `b≤2p^.06` and `v⁷ b²≪p^.96`. This proves the lock. ∎

The threshold `s>B` is real for this particular dual lift: `s≤B` makes `k₀>p`. Neither bullet asserts the required divisor at every p. In the second bullet the primary level is large and the complementary label **also** large; a search restricted to small complementary labels at b would miss this preparation.

## 5. Nearly all candidate b are available at a prescribed prime

An alternative leaves the integer N. It supplies **unsmooth prime** labels without even a supplied divisor, but only off a quantified loss in the space of debts. We vary the squarefree coefficient and the quotient together; limiting these to one fixed choice would give only bounded expected multiplicity in the prime band used here.

**Theorem.** Fix p as above and put `Lₚ=log p`. Let `Lₚ^1000≤X≤p^.06`, `l=log X`. Take **any** one residue class modulo `Mᵦ≤X^.1`. Except at

    O((X/Mᵦ) l^−70)                                                   (5)

integers b of this class in `(X,2X]`, there are `≫l^(2/3)/(log l)^(1/3)` distinct prime complementary labels q at distinct levels giving an unpaid II lift of **unrestricted minimum debt b**. The lifts depend only on p,b (choices need not be unique). Hence **any** direct lift of smaller debt with credit divisible by such a b receives a strict whole-debt transfer. When it is paid, neither integral slot need be kept. In particular use the b-class `16g|b` of (4) (`Mᵦ=16g`). Off (5), if a paying n in (4) is supplied, neither additional divisor hypothesis of §4 is needed. The progression theorem does not supply n. The prehistory of an earlier arrival at b need not be kept.

For the sizes below, q is prime in `(Q,Q²]` where

    Q=max(Lₚ⁵, exp(K (l log l)^(1/3))),     T=l^100,                  (6)

for a sufficiently large absolute constant K; in particular `Q≤X^.005` eventually. The launches are not required to have **credit** larger than b: here it is smaller.

### 5.1. Exact transfer

Take odd squarefree G and odd h, `1≤G,h≤Q^.03`, with

    q≡−1 mod 4G h,       q|b²+4Gp h²,        (b,h)=1.                 (7)

Write `d=(q+1)/(4G h)`, `u=d b`, `k₀=(p+4G u²)/q`. Then `k₀` is integral, `0<k₀<p`, `k₀≡3 mod 4`. Indeed multiply by `4G h²` and use `4G d h≡1 mod q`. At `x₀=(p+k₀)/4=Gd V`,

    V=k₀ h−d b²,      qV=p h+d b²,      (V,b)=1.

Thus the credit is `Gd` and the debt b. For CHARGE §3 (2), `R≤Q⁴ b²`, `x₀/k₀≤Q²`, `W=b`, so the left sides are `O(Q¹² b⁸)=o(k₀)`. At a given level the equality case of CHARGE §3 fixes `Gu²` among minimizers, hence also `q=(p+4Gu²)/k₀`; distinct q give distinct levels. The denominator triple is `x₀,p(q+1)/4,pG V h/b²`, the last nonintegral by squarefreeness and coprimality. At a paid receiver x₀ cannot occur by the lock; selecting a q avoiding the at most three second-slot coincidences proves the slot claim. There is no requirement that q divide N. The same lock and slot check hold below in §6 with `b≤2p^.06, Q=p^o(1)`.

### 5.2. Counting the available classes

Keep only h free of primes `≤T`, with `(h,Mᵦ)=1`. At each prime `Q<q≤Q²` not dividing `Mᵦ` form the pairs `G,h` as above with `4G h|q+1`. Let `R_q` count the residues of b modulo q satisfying the middle condition of (7) for some pair. For each pair, `(G/q)=1` by reciprocity from `q≡−1 mod 4G`. Thus when `(-p/q)=1` there are two classes per pair; otherwise none. All the classes are distinct since the products `G h²≤Q^.09` are different for different pairs. Ignore `(b,h)=1` for the moment. With `μ=∑ R_q/q` we obtain

    μ ≫ (log Q)²/log l,          R_q≤2Q^.06.                          (8)

Indeed for fixed G,h the sum of `1/q` on the indicated split progression **before** deleting prime factors of `Mᵦ` is `≫1/φ(4G h)`. By GRH the log-weighted sum through `y∈[Q,Q²]` has main term `y/(2φ(4G h))` and error `O(√y Lₚ²)`, projecting onto the progression and using ramification at p. The relative error is `O(Q^(−.44) Lₚ²)=o(1)`; use dyadic intervals or partial summation. Deleting primes of `Mᵦ` from the whole sum costs `O(l Q^−.94)`. The odd squarefree G contribute `≫log Q` harmonically, by the elementary squarefree count. For h the harmonic sum is `≫log Q/log T`. To see this take the full reciprocal Euler product over `T<r≤Q^η` prime with `r∤Mᵦ`, for a sufficiently small fixed η. Its size is `≍log Q/log T` by Mertens since `∑_{r|Mᵦ,r>T}1/r≪l/T`. In the normalized product measure the expected log of the integer is `∑ log r/(r−1)≤2η log Q` eventually, so at least half the mass has `h≤Q^.03` by Markov. This proves (8).

### 5.3. The loss is on the same measure

Count b uniformly in the chosen progression interval, of length in integers `Jᵦ≍X/Mᵦ`. Let S be the sum of the residue indicators over q. For even r, compare `E(S−μ)^r` with the same moment of independent Bernoulli variables of means `R_q/q`. In any nonconstant term, each tuple of indicators has average equal to the independent one up to at most `∏ R_q /Jᵦ` over distinct q present, by CRT and interval rounding (repetitions collapse before counting). Hence the error in the whole comparison is at most

    (μ+∑ R_q)^r/Jᵦ ≤ (4Q^2.06)^r/Jᵦ.

For the independent centered sum Z and `|t|≤1`, `E exp(t Z)≤exp(μ t²)` by `exp(t)−1−t≤t²`. Applying this at `±√(r/μ)` and bounding the even coefficient by the hyperbolic cosine gives `E Z^r≤r! exp(r)(μ/r)^(r/2)` for `r≤μ`.

Take the largest even `r≤.40 l/log Q`, so `r≥80` eventually. The comparison error is `O(X^−.06)` since `.40·2.06<.9`, and `r/μ≤.40 log l·l/(c(log Q)^3)` by (8) with an absolute c. Choose K large enough that `4e²r/μ≤1/10`. Markov now bounds the fraction with `S<μ/2` by

    (4e² r/μ)^(r/2) + O(X^−.06) ≪ l^−70.

Indeed for `r≥100 log l` this is immediate; otherwise `log Q≥.40 l/(r+2)` gives `r/μ≪(log l)^4/l²`. The lower bound on r follows from (6) (if `Q=Lₚ⁵` then `.40 l/log Q≥80`).

Finally for a hit class belonging to h, the fraction in that class with a given prime factor `r′|h` dividing b, measured against **all** b, is at most `1/(qr′)+1/Jᵦ` since `(q r′,Mᵦ)=1`. Each h has `O(l)` prime factors and all exceed T. Thus the mean number of bad hits is `O(l μ/T+l Q^2.06/Jᵦ)`, and except on a fraction `O(l^−70)` fewer than `μ/4` hits are bad. This proves (5) with `≫μ` usable q. ∎

**Compatibility with CUT.** Take Ω and the incidence count [CUT §2 (5)](../z132/CUT.md), also allowing `16g|b` instead of `4g|b` by replacing its R by `4R`. The extra 4 is a unit at the odd label, so it only permutes the unit multipliers in the cosine bound. The normalized root interval is now at least `1/(256R)`, still much longer than CUT's discrepancy, and the number of roots per retained q and the size of Ω both change by bounded factors. The common progression modulus `Mᵦ` is `X^o(1)`. ROUTE (5), summed over the classes, loses `O(|Ω| l^−70)` possible b. This costs `O(|Ω| l^−63)` incidences at multiplicity `<⌈l^7⌉`. At higher multiplicity each such b already has `≥⌈l^7⌉` distinct valid launches of debt b from CUT itself, at `m=Pq`. Thus off `o(1)` in that **incidence** measure every b has many choices of launch. One can also just exclude `m=n` collisions with (4) in those original incidences: `b|(m+1)/4`, `m≤64X` permits at most 17 values of b per q; the number of q is `O(X/(P l))=o(|Ω|/l)` by `2^J/R→∞` in CUT's notation. This last deletion removes incidences, not individual levels from a retained incidence. Each surviving pair keeps CUT's strict drop `(1,H) → (H,b)` from `k₀` to `k₁`: the same t and `m=Pq` still work and `H=(m+1)/4>4b`. Thus if (4) is available at that b, §4's first bullet attaches payment to the actual `k₁` lift. None of the losses is known to be small compared with the measure of **paid** b at this p.

## 6. Actual Type II receivers, not just unweighted b

Here we vary p; the conclusion attaches launches to **every** Type II payment on the retained primes, not just to those in (4). It does not say that the primes have such a payment.

**Theorem.** Except at

    ≪ P exp(−c₁ (log P)^(2/3)/(log log P)^(1/3))                     (9)

primes `P<p≤2P` in the hard classes, the following holds simultaneously for every direct Type II payment of credit C and every divisor `1<b≤2p^.06` of C. There are `≫ (log P)^(2/3)/(log log P)^(1/3)` prime-label launches (7) at unrestricted minimum b; hence the entire b goes into that payment, with both old integral slots changed. In fact one gets these launches for every such b dividing the paid direct x, whether or not the particular credit covers b. The result also holds for direct Type I payments with `v≥P^.15` in §3's notation. No prescribed old launch is promised.

**Counting on each progression.** Reserve `G,u,v,k` for the payment of §3. Denote the launch pair of (7) by `G₀,h₀` and its prime by q. Write `L=log P, Q=exp(K(L log L)^(1/3)), T₀=L^100` with a sufficiently large fixed K; `T₀` replaces the roughness cutoff T of §5.2. Let p vary over a linear progression `p=αj+β` in an interval of at least `P^.08` consecutive j's, `0<|α|≤P^5`, with b fixed `1<b≤3P^.06`. Count even composite p for the upper bound. In §5.2 replace the deletion `q|Mᵦ` by `q|α b`, and require `(h₀,b)=1` from the start. At each q the class for **p** with `q|b²+4G₀ p h₀²` is now a **single** class per pair, giving a single class for j. They are distinct by the same products `G₀ h₀²`. There is no split test needed. Again

    μ≳(log Q)²/log L ≫ L^(2/3)/(log L)^(1/3).

For this lower bound, even without Dirichlet GRH, use Bombieri–Vinogradov on each dyad of q up to moduli `4Q^.06`. With multiplicities `≤τ(d)` at modulus d, the summed maximal count error on a dyad `(y,2y]` is `≪_B y/(log y)^B` for any fixed B: Cauchy with ordinary BV at a larger saving and `∑_{d≤4Q^.06} τ(d)² y/d≪ y log⁴ y` using trivial count and main-term bounds. Partial summation or bounding `1/q≥1/(2y)` on the dyads gives the required harmonic lower bound as in (8). Deletions cost `O(L Q^−.94)` and the argument for the `h₀`-sum works with b instead of `Mᵦ`. In §5.3 take the largest even `r≤.02 L/log Q`; now `r≍L^(2/3)/(log L)^(1/3)`, and the CRT comparison costs `O(P^−.03)`. Enlarging K as necessary, the same moment bound shows that the fraction missing `μ/2` launches is `O(exp(−c₂ L^(2/3)/(log L)^(1/3)))` for an absolute `c₂>0`. The arithmetic in §5.1 is used only when p really is a prime in range.

**Passing through the actual receivers.** Use §3's dyadic boxes and the same free variable w. Keep `b|x` by writing `b=b₀ b₁`. In the first case of §3, `b₀|A, b₁|w`; in the last case, `b₀|G u, b₁|tw−u`, where `(t,b₁)=1`. For fixed other coordinates and fixed b-factors these are one progression mod `b₁` on w, and p is a nonconstant affine function on it with slope `≤P^5` in absolute value. Count on the full dyadic w interval; since `W≫P^.15` and `b₁≤3P^.06`, its length in progression indices is `≫P^.09` (rounding harmless). Thus the exception count just proved is charged to `O(W/b₁)` positions. We must sum these volumes with only log-power losses, not a `P^o(1)` bound.

In the last case there is no k-divisor cost. Summing `1/b₁` costs `O(L)`, and averaging `τ(Gu)≤τ(G)τ(u)` costs `O(L²)` by harmonic summation in the two intervals. In the first case the fixed pair of factors with product A has multiplicity at most `τ(A)τ(u+v)` in II, `τ(A)τ(1+4Gu²)` in I, for `b₀,k`. These weights sum to `≪(P/W)L^{O(1)}`. For II use Cauchy, the second divisor moment, `τ(uv)≤τ(u)τ(v)` and averaging `τ(u+v)²` on the larger interval. For I, grouping by A gives `∑_{A≪P/W} τ(A)∑_{Gu=A} τ(1+4Gu²)`, bounded by Cauchy and the second moment in [SCARCITY](../z128/SCARCITY.md) §1 for its function (1) (set the other factor to 1). The harmonic `b₁` sum costs `O(L)` as before. Summing boxes gives (9) with a smaller absolute constant. ∎

**Gap.** The receiver in §6 is given first; this is not an ES exceptional-set estimate. The fixed-p §5 cannot perform that change of measure. To pay from an already supplied CUT population requires one actual class hit (4) there, or a different integral exit. The dual case of §4 can instead start from a single short paid label with no CUT supply, but still needs that label, and (4) is a particularly strong payment: cancelling `16g` gives a solution at numerator `64g`, as noted in FREESLOT. None of these transfers forces that stronger numerator at a prescribed p.

## 7. A size test on the actual polylog-scale CUT bank

Unlike [BACKBANK](BACKBANK.md) §7 (`aff767eaa`), this permits **signed ratios**, and takes the smaller planted prime counts of CUT §2, not BACKBANK's much richer population. The conclusion is weaker: large factors are still free.

Put `L=log P, X=L^1000, l=log X, w=log l`. In this section A is a fixed positive exponent (not the product in §3) and Y a smoothness cutoff. For each such A and all but

    ≪_A (P/L) exp(−c w(log w)²)

primes `P<p≤2P` the following holds simultaneously. Take `X/100<z<4X`, `1≤a≤64`, `N=p+a z²`. Suppose N has at least `J=⌈w log w⌉` distinct odd prime factors at most `w^40`. If coprime positive divisors u,v of N satisfy

    u≡−v or −pv mod z,

then **uv has a prime factor exceeding `Y=exp(l^A)`**. At the CUT §2 scale, `b=4g z`, `g=1,2`, `N=p+4g z²`, the planted product alone supplies the small prime factors (the dyadic change in w is `o(1)`; CUT uses `Z=10w`, primes in `(Z³⁰,2Z³⁰]`, and `⌈10⁹ Z log Z⌉` of them). For a winning divisor `n≡−1 or −p mod b` this applies **separately** to n and `N/n`, by taking `v=1` and using `N≡p mod z`. Thus even adjoining all factors through Y to the q bank (`A>1`) cannot force such a payment generically. For the variant `b=2g z, g=3,7`, z odd, `N=p+g z²`, when the same planting holds, reduce a signed ratio of divisors of `x=N/4` giving `−1` or `−p mod g z²` to coprime terms and then reduce the congruence modulo z. These terms divide N, so the same prime-factor requirement applies. No occurrence of CUT's concentrated alternative outside the exceptions is inferred.

**Proof.** Write `U=exp(l^(A+3))`. Discard first primes with any such N having a Y-smooth divisor exceeding U. A prefix of that divisor's prime factors has product `U<d≤U Y`. For fixed a,z,d, Brun–Titchmarsh costs `≪P/(L φ(d))` since `d=P^o(1)`, `(d,az)=1` whenever it occurs. For `s=1/log Y`, Rankin's trick bounds the d-sum of `1/φ(d)` by

    U^−s ∏_{r≤Y prime}(1+O(r^(s−1))) ≤ exp(−l³+O_A(log l))

by Mertens, since `r^s≤e`. This absorbs `O(X)` choices of z.

For the remaining count assume `u,v≤U`. Take a product D of J of the indicated primes. Write `u=e i, v=f j` with `e=(D,u), f=(D,v)`, so `ef|D`, `lcm(D,uv)=D i j`. We have `D≤exp(O(w(log w)²))=X^o(1)`, `(z,N)=1`. For fixed data `p≡−a z² mod D i j` costs `≪P/(L φ(Dij))≪_A P log l/(L D i j)` by Brun–Titchmarsh and Mertens. For the `−pv` class impose also the prescribed class of p modulo z by CRT, multiplying the upper bound by `1/φ(z)`; both moduli together are `P^o(1)`. Sum `1/φ(z)` at bounded cost and i,j harmonically at `O(log² U)` cost.

For the `−v` class count possible z by `τ(e i+f j)`. On dyads `i≍I, j≍R`, assume `I≥R` by symmetry. Then `I≫X/D` since `e i+f j≥z`. Fix j, necessarily `(fj,e)=1`. Each divisor `d≪√(D I)` of `e i+f j` gives at most one class of i modulo d. Counting the smaller divisor of each complementary pair costs `≪I log U+√(D I)≪I log U` over i. Thus the weighted i,j sum with divisor count is `O(log³ U)` after summing dyads.

Finally sum over allocations and D: `∑_D 3^J/D≤(3∑_{r≤w^40 prime} 1/r)^J/J!≤exp(−(1+o(1))w(log w)²)` by Mertens and Stirling. This absorbs every fixed power of l, proving the claim. ∎
