# CORNERS — making a different three with a four-step donor

## §0

Result: Under [MIDDLE](../z127/MIDDLE.md) (6) at exact winding three, at a Mordell prime, rows 1–6 exclude **34 of the 56** unordered corner classes mod 4320 without a donor; on the remaining 22, rows 7–8 exclude (1) at every positive `k≡3 mod 4` prime to p. Together with MIDDLE's Type II exclusion this forces `4ab−1 ∤ bp+3` for all positive integers a,b, `p≡1 mod 3360`, and all prime factors of `(p+3)/4,(p+7)/8,p+12` respectively `1 mod 12,1 mod 7,1 mod 4`.

Label: PROVED rel. MIDDLE §§3–5 (high-price comparison, corner primality and residue screen, with its §0 inputs), [TILT](../z124/TILT.md) §1 (positive rectangle, recurrence and closure), [DIAMOND](../z126/DIAMOND.md) §3 (gap minor), [EISEN](../z114/EISEN.md) §§5,6,8–10 (based positive dictionary). CERTIFIED §2 table and coverage: [Python integer replay](../../scripts/z128_corners.py), independent Opus A/B replays of the mathematics as below.

Scope: A Mordell prime means `p mod 840 ∈ {1,121,169,289,361,529}`. At this one prime assume exact threes exist and their least half middle-sum is `>(3−1/15)√p+1`. In particular the conclusions apply if `√p≥300` and a middle-sum optimizer there has a narrow cut as in MIDDLE §3. No assumption that one can force such a cut. Excludes this case in five of the six Mordell classes, not the whole sixth class. The competitors themselves need not pay either Type; no ordinary ES conclusion.

Review: Cross-lab Opus 5.5, all ACCEPT-WITH-FIXES. [A](../../data/z128/xreview/REVIEW_CORNERS_OPUS.md) `49342951a` and [B](../../data/z128/xreview/REVIEW_CORNERS_OPUSB.md) `0d3a81448` checked §§1–3 at `5ddf090d1` by hand, independently replayed all eight rows and 56 pairs, and checked 1,031 and 1,051 complete builds respectively by matrix identity and positive rectangles. [C](../../data/z128/xreview/REVIEW_CORNERS_OPUSC.md) `d87e5ec6f` checked `5ddf090d1..d9f07fff6` (§3 extension, references and scope), including 41,739 hits of (5) at `a≤400` on the first 4,000 primes `1 mod 120`, with exact Type II checks or (1). A R1–4,6, B F1–5, C F1–4 addressed here. No new audit of upstream inputs, optimizer existence, priority, these edits or the author replay script.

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

    γ | (p+k)/4,    ν | (p+5k)/4,    γ+ν ≡ 0 mod k,    ν ≡ 3 mod 5.      (1)

Divisors are positive; ν here is a divisor, not a winding number. This is not the usual opposite-divisor test in one budget: ν need not divide `(p+k)/4`. It supplies a short arm at **one fixed small label**, after which both prime corners, not their subgroup or square roots, build the rest of the return. An equivalent search uses `a,b,ν>0` with

    ν≡3 mod 5,     ν | ab+1,     k=(p+4aν)/(4ab−1) integral, p∤k.        (2)

Indeed in (1) write `aγ=(p+k)/4`, `μν=(p+5k)/4`, so `μν−aγ=k`. Then `b=(γ+ν)/k` and `δ=(a+μ)/k` are positive integers: modulo k, ν is a unit and `ν(a+μ)≡a(ν+γ)`. Now `νδ=ab+1` and `(4ab−1)k=p+4aν`. Conversely in (2) put `δ=(ab+1)/ν`, `γ=bk−ν=(bp+ν)/(4ab−1)>0`, `μ=δk−a`. Then `k=4aγ−p` and `μν=aγ+k>0`.

**Four steps.** Use TILT's two normalized tapes f,g. A list gives powers, hence digits twice those entries. At label `d₀` with preceding neighbors x,y and diagonal z, `xy−d₀z=p`. From `(1,0,0,−p)` an f step at power t gives `(2td₀−x,d₀,2ty−z,y)`; interchange the tapes for g. Take two f powers `(a,b)` and two g powers `(γ,δ)`. The label after one of each is k. At `(2,2)` the earlier f neighbor is `x=E(1,2)=2(δk−a)=2μ` and the earlier g neighbor `y=E(2,1)=2(bk−γ)=2ν`. Hence the label is

    (4μν−p)/k = 5,     with x,y ≡6 mod 10.                               (3)

Here `μν≡p/4≡4 mod 5`. This is the **opposite** residue from the all-ones four-step axis, whose two neighbors are `4 mod 10`. One more g step reaches 4, using digit `(4+2ν)/5`; its new g neighbor is 5, and the f neighbor is `5 mod 8` as well, since the product is p modulo 8. We call these two prefixes `D₅,D₄`, of respective tape lengths `(2,2),(2,3)`.

## 2. Bridging two small states with the two large primes

Take a positive prefix from each end. Use left label and neighbors `d,x,y` and right `e,X,Y`, the right read backwards. Supply `h≥1` f steps and `l≥1` g steps between the labels. On f the first step is free and the remaining `h−1` have powers F; similarly use I on g, length `l−1`. For a list write K for the continuant in doubled digits, `K(∅)=1`. Use

    (u,U,U′) = (K, K without first, K without last) of F,
    (v,V,V′) = the same for I,     with (1,0,0) on an empty list.

For positive integers i,j suppose `uv=36de`, `ij=de`, and use the cross corners `σ=jQ, τ=iq`. The test is

    σ ≡ −u x − U d  (2ud),       τ ≡ −v y − V d  (2vd),
    σ ≡ −v Y − V′e  (2ve),       τ ≡ −u X − U′e  (2ue).                 (4)

Require even total step counts on each tape. This suffices for a positive return of the specified counts, with every power of F and I internal.

Indeed the first line sets the free f digit `(σ+ux+Ud)/(ud)` and its g analogue, even and positive since `x,y≥0` (also on the g-only left prefixes below). The straight recurrences give σ after the h f steps alone, τ after the l g steps alone. The corner after both is `(στ−puv)/d=e`: multiply out the two recurrences, or use the gap minor of [DIAMOND](../z126/DIAMOND.md) §3. Thus this entire prefix rectangle is positive by TILT §1. With earlier neighbors `x*,y*` at e the reverse f recurrence gives `τ=u x*−U′e`, and similarly `σ=v y*−V′e`. The second line of (4) therefore gives `x*+X≡y*+Y≡0 mod 2e`. TILT (3) joins the right prefix by the two free seam digits. In particular no power inside F or I must absorb a seam adjustment. Neither TILT §1's formal closure nor EISEN §10's realization from the completed positive words requires a unit-label test on the input prefixes. We use no selector dividing by a label modulo p; the separate unit hypotheses for TILT §3 are not invoked.

### Eight applications

In the table left and right are **g-only** powers read from their respective ends, except for (3)'s donors. Commas separate powers; `–` is the empty list. Either orientation of q,Q is allowed. The class column gives `(q,Q) mod M`. Here `(n,m)` counts the f,g switches: `n+m=12` means 14 digits including the two terminals.

    left   right    F          I       i   j    u   v    (n,m)   (q,Q)       M
    –      1,1,1,1  1,2,1,1,3  1       5   1   90   2    (6,6)   (91,127)    180
    1,1    1,1,1    3,1,1      7,1    12   1   16  27    (4,8)   (643,727)   864
    1      1,1,2    1,5,1      1,3,1   2  10   36  20    (4,8)   (139,223)   360
    1,1    2,1,1    7,1,1      1,7    30   1   40  27    (4,8)   (67,871)   2160
    –      1,3,1    2,2,1,1,1  1,4     4   5   48  15    (6,6)   (163,439)   480
    1,1,1  1,1,2    72         1,1,2   2  20  144  10    (2,10)  (931,727)  1440
    –      D₅       3,1,1,2,1  1       5   1   90   2    (8,4)   (19,163)    180
    –      D₄       1,4,2,1,1  –       4   1  144   1    (8,4)   (7,211)     288

Each row has a break in F. Check (4) by `K(L,t)=2t K(L)−K(L without last)`: the g-only data are `(K,p K without first,K without last)`, using the empty-list convention. In (4) the left `x=p K without first` enters only modulo `2d` and the right X only modulo `2e`; one may substitute `p=1` there since both moduli divide 120. For example at `D₅`, `F` has `(90,17,53)` and `I` has `(2,1,1)`; the first line is `Q≡−17 mod 180, 5q≡−1 mod 4`, and the second is `Q≡−17 mod 20, 5q≡−805 mod 900`.

For coverage, by MIDDLE §5 both primes modulo 432 belong to

    S={7,19,55,67,127,163,199,211,235,295,307,343,379,415}.

As `qQ≡37 mod 4320`, enumerate the unordered pairs `{t,37/t}` modulo 4320 with `t mod 432 ∈ S, 5∤t`. Each M divides 4320. Of the 56 pairs, rows 1–6 delete `20,4,3,2,4,1` respectively, **34 without (1)**. The 22 remaining possibilities under the high-price hypothesis are

    (7,3091) (19,2503) (199,2323) (211,2887) (343,2179) (379,2143)
    (559,1963) (739,1783) (883,1639) (1063,1459) (1099,1423) (1159,2803)
    (1243,1279) (1363,2599) (2539,4303) (2719,4123) (2899,3943)
    (3079,3763) (3223,3619) (3259,3583) (3403,3439) (3667,3751).

Given (1), rows 7–8 delete 17 and 5 more, so no pair remains. This proves the transfer. CERTIFIED finite check (Python exact integers; independent checks in §0):

```sh
(ulimit -v 900000; timeout 60 uv run --offline --no-project python -B scripts/z128_corners.py)
```

## 3. What is forced, and what is missing

Write `W=(p+k)/4`. At `k=7` one can always use `ν=3` since `3|p+35`. It remains to get a divisor `γ≡4 mod 7` of W. When `p≡2,4 mod 7` take `W,W/2` respectively. When `p≡9 mod 16`, take 4. And at `p≡17 mod 32`, (1) works instead at `k=3,γ=1,ν=8`. Since `p≡1 mod 120` and the Mordell classes give `p≡1,2,4 mod 7`, this forces `p≡1 mod 3360`.

Now at `k=7`, `W=2·(p+7)/8` with odd cofactor prime to 7. Any prime factor of the cofactor `≡4,2 mod 7` gives γ by taking it or its double, respectively. A prime factor `≡3,5,6 mod 7` would already give **Type II**: with r that factor, use opposite divisors `(2r,1),(r,2),(r,1)` of W respectively. Indeed the classical test for divisors `A,B` of W with `A+B=kt` gives the denominators `W,ptW/A,ptW/B`. Thus the full prime-factor restriction uses both (1)'s exclusion and MIDDLE's Type II exclusion.

**An unrestricted divisor family, without requiring K4.** In fact for **all** positive a,b,

    D=4ab−1 ∤ bp+3,    equivalently    D ∤ p+12a.                        (5)

Compare the K4-dependent `7 mod 12` test in [MIN](../z126/MIN.md) §3 after (4a), there excluding a global odd minimum **above** three. Here the two prime corners give a different use of the same divisors at **exactly** three.

Indeed multiply by `4a` modulo D for the equivalence, using `gcd(4a,D)=1`. Given a hit let `k=(p+12a)/D`, so `k≡3 mod 4` and `0<k<p` since `p>6`. Put `γ=bk−3`. Then `4aγ=p+k>0`, so `γ>0`, `W=aγ` and `γ+3=bk`.

* If `3|ab`, then `3|W=aγ`: either `3|a`, or `3|b` in which case `3|γ`. The divisors `γ,3` of W already pay Type II with `t=b`.
* Otherwise `3∤D` since `D|p+12a` and `3∤p`. Thus `ab≡−1 mod 3`, `D≡1 mod 3` and `k≡p mod 3`. Now `3|W+k` since `p+5k≡6p mod 3`, so the **same pair** gives (1) at `ν=3`.

Taking `b=1` shows that every prime factor of the odd number `(p+3)/4` is `1 mod 4`, and it is `1 mod 3` since 3 does not divide it and any factor `2 mod 3` together with 1 would pay Type II at 3. Taking `a=1` shows that every prime factor of `p+12` is `1 mod 4`.

**Gap.** I cannot force (1) or a violation of (5), even with `α²<L` of MIDDLE §3. A concrete next test for (5) is to use the full divisors of `bp+3` in `−1 mod 4b` as b varies, exploiting the simultaneous restrictions on all factors of the consecutive integers `(p+3)/4,(p+7)/4`. A hit need not have `ab≡−1 mod 3` (the other possible residue gives Type II), need not have D prime or `7 mod 12`, and need not supply K4. This uses a different budget from the one-root test of [BANK](../z127/BANK.md) §8: its compact roots need not divide even the first budget in (1), let alone force the second. I have no transfer from subgroup generation, or from the existence of an optimizer to the high-price hypothesis.
