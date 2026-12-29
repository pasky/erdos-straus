# CORNERS — making a different three with a four-step donor

## §0

Result: Under [MIDDLE](../z127/MIDDLE.md) (6) at winding three, at a Mordell prime, **no** pair of windows `(p+k)/4,(p+5k)/4` admits the split (1) below. In particular `4ab−1` never divides `bp+3`, `p≡1 mod 3360`, and all prime factors of `(p+3)/4,(p+7)/8` are respectively `1 mod 12,1 mod 7`.

Label: PROVED rel. [MIDDLE](../z127/MIDDLE.md) §§3–5 (high-price comparison, corner primality and residue screen, with its §0 inputs), [TILT](../z124/TILT.md) §1 (positive rectangle, recurrence and closure), hence [EISEN](../z114/EISEN.md) §§5,6,8–10 (based positive dictionary). The eight-row arithmetic below is elementary.

Scope: Necessary conditions at one prescribed prime under **high price at exact winding three**; in particular they apply if `√p≥300` and a middle-sum optimizer there has a narrow cut as in MIDDLE §3. No assumption that one can force such a cut. Excludes this case in five of the six Mordell classes, not the whole sixth class. The competitors themselves need not pay either Type; no ordinary ES conclusion.

Review: none.

Triage: NULL (positive refit at a putative obstruction).

STATUS delta: none.

| Screen | Here |
|---|---|
| F1 odd squares | The supplied factorization `36p+1=qQ` with primes `7 mod 12` is impossible at a square by reduction modulo q. The new comparison does not supply an odd pair from scratch. |
| F2 numerator eight | The two tapes use width-two shears, with no preservation of the even ET multiplier. Neither 131 nor 241 is in the input classes; no tagged-minimum conclusion. |
| F3 composites | Prime-level comparison and realization, no deduction from a unit three at 4545. |
| F4 restricted | Winding one means full Type II, not ★ or `II₁`. The comparison already excludes (6) at 3361 by padding its asymmetric one. |

## 1. The transfer

Take a prime p with `p mod 840 ∈ {1,121,169,289,361,529}`. Assume exact threes exist and the least half middle-sum is `>(3−1/15)√p+1`. By MIDDLE §§3–4 every exact three is flat (no internal power exceeds one), Type II is absent, and

    36p+1 = qQ,      q,Q primes ≡7 mod 12.

In particular `p≡1 mod 120`: the alternative `p≡4 mod 5` would give a factor 5. We will contradict flatness if, **anywhere**, for a positive `k≡3 mod 4` prime to p,

    c | (p+k)/4,    n | (p+5k)/4,    c+n ≡ 0 mod k,    n ≡ 3 mod 5.      (1)

Divisors are positive. This is not the usual opposite-divisor test in one budget: n need not divide `(p+k)/4`. It supplies a short arm at **one fixed small label**, after which both prime corners, not their subgroup or square roots, build the rest of the return. An equivalent search uses `a,b,n>0` with

    n≡3 mod 5,     n | ab+1,     k=(p+4an)/(4ab−1) integral, p∤k.        (2)

Indeed in (1) write `ac=(p+k)/4`, `mn=(p+5k)/4`, so `mn−ac=k`. Then `b=(c+n)/k` and `d=(a+m)/k` are positive integers: modulo k, n is a unit and `n(a+m)≡a(n+c)`. Now `nd=ab+1` and `(4ab−1)k=p+4an`. Conversely in (2) put `d=(ab+1)/n`, `c=bk−n=(bp+n)/(4ab−1)>0`, `m=dk−a`. Then `k=4ac−p` and `mn=ac+k>0`.

**Four steps.** Use TILT's two normalized tapes f,g. A list gives powers, hence digits twice those entries. At label `d₀` with preceding neighbors x,y and diagonal z, `xy−d₀z=p`. From `(1,0,0,−p)` an f step at power t gives `(2td₀−x,d₀,2ty−z,y)`; interchange the tapes for g. Take two f powers `(a,b)` and two g powers `(c,d)`. The label after one of each is k. At `(2,1),(1,2)` the labels are `2(bk−c)=2n, 2(dk−a)=2m`. Hence at `(2,2)` the label is

    (4mn−p)/k = 5,     with earlier neighbors 2m,2n ≡6 mod 10.           (3)

Here `mn≡p/4≡4 mod 5`. This is the **opposite** residue from the all-ones four-step axis, whose two neighbors are `4 mod 10`. One more g step reaches 4, using digit `(4+2n)/5`; its new g neighbor is 5, and the f neighbor is `5 mod 8` as well, since the product is p modulo 8. We call these two prefixes `D₅,D₄`, of respective tape lengths `(2,2),(2,3)`.

## 2. Bridging two small states with the two large primes

Take a positive prefix from each end. Use left label and neighbors `d,x,y` and right `e,X,Y`, the right read backwards. Supply `h≥1` f steps and `l≥1` g steps between the labels. On f the first step is free and the remaining `h−1` have powers F; similarly use I on g, length `l−1`. For a list write K for the continuant in doubled digits, `K(∅)=1`. Use

    (u,U,U′) = (K, K without first, K without last) of F,
    (v,V,V′) = the same for I,     with (1,0,0) on an empty list.

For positive integers i,j suppose `uv=36de`, `ij=de`, and use the cross corners `σ=jQ, τ=iq`. The test is

    σ ≡ −u x − U d  (2ud),       τ ≡ −v y − V d  (2vd),
    σ ≡ −v Y − V′e  (2ve),       τ ≡ −u X − U′e  (2ue).                 (4)

Require even total step counts on each tape. This suffices for a positive return of the specified counts, with every power of F and I internal.

Indeed the first line sets the free f digit `(σ+ux+Ud)/(ud)` and its g analogue, positive and even. The straight recurrences give σ after the h f steps alone, τ after the l g steps alone. The corner after both is `(στ−puv)/d=e`: multiply out the two recurrences, or use the gap minor of [DIAMOND](../z126/DIAMOND.md) §3. Thus this entire prefix rectangle is positive by TILT §1. With earlier neighbors `x*,y*` at e the reverse f recurrence gives `τ=u x*−U′e`, and similarly `σ=v y*−V′e`. The second line of (4) therefore gives `x*+X≡y*+Y≡0 mod 2e`. TILT (3) joins the right prefix by the two free seam digits. In particular no power inside F or I must absorb a seam adjustment.

### Eight applications

In the table left and right are **g-only** powers read from their respective ends, except for (3)'s donors. A string of digits represents separate powers, `–` the empty list; `[72]` is one power. Either orientation of q,Q is allowed. The class column gives `(q,Q) mod M`.

    left  right   F       I    i   j    u   v      (q,Q)        M
      –    1111   12113   1    5   1   90   2     (91,127)     180
     11     111   311     71  12   1   16  27    (643,727)     864
      1     112   151    131   2  10   36  20    (139,223)     360
     11     211   711     17  30   1   40  27     (67,871)    2160
      –     131   22111   14   4   5   48  15    (163,439)     480
    111     112   [72]   112   2  20  144  10    (931,727)    1440
      –      D₅   31121    1   5   1   90   2     (19,163)     180
      –      D₄   14211    –   4   1  144   1      (7,211)     288

Each row has 12 steps, both tape counts even, and a break in F. Check (4) by `K(L,t)=2t K(L)−K(L without last)`: the g-only data are `(K,p K without first,K without last)`, using the empty-list convention. One may substitute `p=1` in those neighbors since `2d,2e|120`. For example at `D₅`, `F` has `(90,17,53)` and `I` has `(2,1,1)`; the first line is `Q≡−17 mod 180, 5q≡−1 mod 4`, and the second is `Q≡−17 mod 20, 5q≡−805 mod 900`.

For coverage, by MIDDLE §5 both primes modulo 432 belong to

    S={7,19,55,67,127,163,199,211,235,295,307,343,379,415}.

As `qQ≡37 mod 4320`, only 56 unordered pairs need checking. Here is the full residue check, with `rows` the last two columns in the displayed order:

    pairs = {sorted_pair(t, 37*t⁻¹ mod 4320) : 0<t<4320, t mod 432 ∈ S, 5∤t}
    for ((a,b),M) in rows:
        delete (s,t) if sorted_pair(s mod M,t mod M) = sorted_pair(a,b)

All are deleted (one may first apply the two donor rows, deleting 20 and 8, then the first six rows deleting 20, 4, 1, 1, 1, 1). Thus (1) always gives a competitor under the corner restrictions, proving the transfer.

## 3. What is forced, and what is missing

At `k=7` one can always use `n=3` since `3|p+35`. It remains to get a divisor `c≡4 mod 7` of `X=(p+7)/4`. When `p≡2,4 mod 7` take `X,X/2` respectively. When `p≡9 mod 16`, take 4. And at `p≡17 mod 32`, (1) works instead at `k=3,c=1,n=8`. This forces `p≡1 mod 3360`.

Now `X=2·(p+7)/8` with odd cofactor. Any prime factor of the cofactor `≡4,2 mod 7` gives c by taking it or its double, respectively. A prime factor `≡3,5,6 mod 7` would already give **Type II**: with r that factor, use opposite divisors `(2r,1),(r,2),(r,1)` of X respectively. Indeed for `A+B=7t` the denominators are `X,ptX/A,ptX/B`. This proves the claimed full prime-factor restriction.

**An unrestricted divisor family, without requiring K4.** In fact for **all** positive a,b,

    D=4ab−1 ∤ bp+3,    equivalently    D ∤ p+12a.                        (5)

Compare the K4-dependent `7 mod 12` test in [MIN](../z126/MIN.md) §3 after (4a), there excluding a global odd minimum **above** three. Here the two prime corners give a different use of the same divisors at **exactly** three.

Indeed multiply by `4a` modulo D for the equivalence. Given a hit let `k=(p+12a)/D`, so `k≡3 mod 4` and `0<k<p` since `p>6`. Set `c=bk−3>0`, so `X=(p+k)/4=ac` and `c+3=bk`. If `3|ab`, then `3|X` and the divisors `c,3` of X already pay Type II by the same denominator formula as at 7 (replace `7t` by `kt`). Otherwise `ab≡−1 mod 3`, since `3∤D`; now `3|X+k` and the **same pair** gives (1) at `n=3`.

Taking `b=1` shows that every prime factor of `(p+3)/4` is `1 mod 4`, and it is `1 mod 3` since otherwise that factor and 1 already pay Type II at 3. Taking `a=1` shows that every prime factor of `p+12` is `1 mod 4`.

**Gap.** I cannot force (1) or a violation of (5), even with `α²<L` of MIDDLE §3. A concrete next test for (5) is to use the full divisors of `bp+3` in `−1 mod 4b` as b varies, exploiting the simultaneous restrictions on all factors of the consecutive integers `(p+3)/4,(p+7)/4`. A hit does not need to be `−1 mod 3` or to supply K4. This uses a different budget from the one-root test of [BANK](../z127/BANK.md) §8: its compact roots need not divide even the first budget in (1), let alone force the second. I have no transfer from subgroup generation, or from the existence of an optimizer to the high-price hypothesis.
