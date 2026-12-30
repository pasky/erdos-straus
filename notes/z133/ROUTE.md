# ROUTE — prescribing the receiver, and the cost of a smooth launch

## §0

Result: At every sufficiently large hard p the strict transfer in [CHARGE](../z129/CHARGE.md) §4 can take incoming debt H in any admissible class modulo `M≤p^.01` and give exact credit H and minimum debt c in any class modulo `D≤exp(.001 J)` (§2). But at almost all primes **neither H nor c can go directly into a Type II payment at any fresh level** for any of these smooth-label constructions, including CHARGE §4 itself (§3). This does not require the receiver to keep a single slot. Section 1 also records the exact smaller-modulus payment test with a changed launch.

Label: §1 PROVED elementary rel. [CHARGE](../z129/CHARGE.md) §3 and [MICRO](../z131/MICRO.md) §5; §2 PROVED rel. Dirichlet GRH (external Lean verification reported in [z84 LIT_SCOUT](../z84/LIT_SCOUT.md) §2; unrefereed; transfer not formalized), the GRH prime-character estimate as in CHARGE §4, Erdős–Turán, CRT and elementary divisor bounds. §3 PROVED elementary (including divisor bound, Rankin trick; PNT in fixed progressions for relative density). No numerical onset or priority claim.

Scope: In §2 both minima unrestricted **at their own levels**. The second lift is not paid. No prescription of an arbitrary integer H, of either level, or of a measured size decrease over all levels. In §3 the excluded payments include in particular the §1 test and its `4b` version on CHARGE §4, not on all [CUT](../z132/CUT.md) starts. The negative theorem allows a power-sparse set of prime exceptions. No ES conclusion.

Review: none yet.

Triage: BARRIER-SCOPED (routing whole debts from smooth labels); partial transfer otherwise NULL.

STATUS delta: none.

|Screen|Where|
|---|---|
|F1 odd squares|No split launch prime `t≡3 mod 4` for `−p` at an odd unit square.|
|F2 numerator eight|The label `4H−1`, the square 4 and the divisibilities below do not require even denominators or give numerator-eight answers at 131,241.|
|F3 composites|Prime p enters the sign, coprimality and reverse count. No assertion at 4545.|
|F4 restricted|Not a construction of ★, López or II₁; no such prediction at 409,2521,3361.|

Section 2 holds p fixed, also near squares. Section 3 varies p **only to test universality of a method**. The new step there is to price a moving incoming congruence simultaneously with divisibility at a different paid x, rather than a fixed alphabet inside x as in [SCARCITY](../z128/SCARCITY.md) §§1–2. No lower bound at the tied divisor is proved.

## 1. Two possible charges on the same integer

Let p be a large prime in the six Mordell classes. At a direct `0<k<p`, `k≡3 mod 4`, `x=(p+k)/4`, minimize over both types and all positive lifts

    T=1 (I) or p (II),     G|x,   k|T+4Gu²,
    d=(u,x/G),   credit Gd,   debt u/d.

For `x=Gdv, u=d` the debt is one. Equivalently `k|d+v` in II, `k|p d+v` in I, by multiplying by v and using `p≡4x mod k`. In II, with `j=(d+v)/k`, the paid denominators are `x,pGdj,pGvj`; in I take `j=(p d+v)/k` and denominators `x,pGdj,Gvj`.

Use the CUT notation with `g=1` or 2, `4g|b`, `b≤p^.06`,

    z=b/(4g),      N=p+4g z²=p+b²/(4g),     N≡p mod b.

The receiver test suggested by FREESLOT is: if `16g|b` and `r|N`, `r≡−p mod 4b`, then take `k′=r`, `x′=(p+r)/4`, `G′=16g,u′=b/(16g)`, exact credit b. Indeed `N=p+4G′u′²`, `b|x′`, and `r<p` since `N≡p mod 4b`, so `N/r≡−1 mod 4b`. This pays the whole b at a CUT arrival of debt b. It cannot be the unpaid arrival's own direct level.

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

In particular the receiving label m is in the preassigned unit class `4v−1 mod 4M`. One may insist on `16|c` for the FREESLOT test, or use other fixed factors. Neither prescription is itself a payment. Compare [FAN](../z130/FAN.md) §1 (a different incoming-credit prescription and preparation for another arrow) and [HUB](../z132/HUB.md) §1 (progression **after** a strict drop, more control on size and multiplicity).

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

## 3. Smooth-label arrivals cannot force a fresh Type II payment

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
