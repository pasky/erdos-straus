# TWO — a family of cheap replacements without interior 2's

## §0

Result: Every failed 3 supplies an entire family of depth-five states with replaceable exteriors; a straight red internal edge pays Type II, while a crossed one is equivalent to the weighted test (4). The latter realizes **all** starts and finishes at 3 independently at exact winding three, with no interior 2 and no middle 4. If Type II is absent these are unrestricted odd minima. There are two actual inventories for removing the weight 9. A separate exact price test (§1) forces an interior 2 on some minimum when a depth-five approach exists and `p≢1 (32)` under the standing prime and no-II hypotheses.

Label: PROVED rel. [TILT](../z124/TILT.md) §§1,3, [MIN](../z126/MIN.md) §§1–3 (including the based word dictionary via [EISEN](../z114/EISEN.md) §§5,6,8,10, [SWITCH](../z121/SWITCH.md) §1), and the explicitly stated donor inputs of [COST](../z123/COST.md) §§2,4, [STARS](../z126/STARS.md) §6. The arithmetic tests are elementary. §5 examples CERTIFIED by one author Python engine, no independent replay yet.

Scope: A prescribed prime `p≡1 mod 24`, `p≥97`; the principal case is `r>1`, the unrestricted least odd winding, not the least symmetric, prescribed-end or letter cost. No prime with `r>1` known here. No unconditional supply of the matching edge at every prime, no general conversion to winding one or Type I, no proof or disproof of ES.

Review: none

Triage: NULL (positive structural result, not a new unconditional bound)

STATUS delta: none

| Screen | Here |
|---|---|
| F1 odd squares | The odd input requires the sheet character. In (4) the factor G itself detects nonsquareness by Jacobi (§3). |
| F2 numerator eight | Width two gives 4. No imbalance or even ET multiplier is required. No argument for 8/241; 131 outside the prime class. |
| F3 composites | The prime dictionary and terminal unit checks are used at primes. The formal three at 4545 without a one (MIN §4) is no contradiction; neither 4545 nor 3537 is in the stated class. |
| F4 restricted | A one is full Type II, not ★ or symmetric `II₁` (3361); (4) itself is not a one. Type I is allowed separately. |

All divisibilities are at fixed p. No projection from average supply or from a generated subgroup. The two remaining tied moduli are the factors G and Q of `p+36bc`, with the inventories in §4.

## 1. When a minimum actually has an interior 2

Use MIN §2's oriented graph. State `(a,z)` has label `2a`, selector z and mate `p/z`, both modulo `4a`, both `1 mod 4`; `p∤a`. The depth counts switches. The terminal states `T_a=(a,1)` occur at depth one. Let `A=T₁` and `D=(2,5)`. Write `S_j` for all states obtained at odd depth j from the origin, without any requirement on continuation; one may equivalently use the graph for arms participating in the joins below. An edge from a to b uses

    q | a+b   (straight)     or     q | p+4ab   (crossed),

with `−q` in red and `q` in blue equal to either both selectors or both mates at their respective moduli. Colors alternate starting red. A walk from T to T with `2ν−1` edges gives a return of winding ν; conversely use any shuffle of a return. At a shared vertex of the right layer we may interchange the whole approach; reversing preserves states. Lists of tape powers below are **undoubled**.

Assume `r>1`. Define

* h = least positive **odd** k with `A∈S_{4k+1}`;
* j = least **even positive** winding with an exterior A power of length one on either tape, at either end (equivalently an exterior state A).

Allow infinity. Then

    r ≤ h+j;   equality iff some unrestricted odd minimum has
               a label 2 at a depth strictly between 1 and 4r−1.    (1)

On equality **every** such 2, read from the end putting its depth in `1 mod 4`, has depth `4h+1`. All minimizing approaches for h and exteriors for j combine independently there.

Indeed orient such a 2 at depth `4k+1` by reversal. Any positive even k would allow a substitution of the depth-one A, reducing odd winding by k; for odd k it gives a return of even cost `r−k` starting with A. Thus `r≥h+j`. Conversely any h approach replaces the exterior A on a j return, giving odd cost `h+j`. This proves (1), including localization at equality. This argument uses precisely MIN's layer matching, not simultaneous optimization across different words. In the actual cases here both prices are finite: an odd return followed by one A switch after its last corner supplies `h≤r` (TILT (2) at the terminal 1, adding 2 to its f neighbor for the next digit). For j one may use COST §4 with `D₀=2^{v₂(p−1)}` and the one-digit ordinary continued fraction `[D₀]`: the last doubled digit of its G is 2. Those finiteness observations alone are **not** forcing arguments.

In particular when `A∈S₅` this comparison costs just one beyond j. One has **j=2** if `p≢1 mod 32`: for `9 mod 16` use COST (5), ending G with 1; for `17 mod 32` use COST (8), ending G with doubled digit 2. Thus under these two hypotheses `r>1` forces `r=3` **and** an interior A on some minimum. Also `j=2` if `p+1` or `p+16` has a divisor `5 mod 8`: this gives `D∈S₅` by STARS §6 and one may use the red `A—D` at 3. These implications take **any** five-step A arm, including K4's canonical one when supplied (MIN (4a)). If `j=2` but there is no interior A on *any* minimum, (1) instead gives `h=r`, hence no five-step A, no K4, and none of STARS (10). This is an absence condition at the true minimum, not a failed choice of one arm. The unresolved case `p≡1 mod 32` need not have `j>2`.

## 2. An unbounded family in the depth-five pool

In the rest of the note suppose at least that **Type II misses at 3**. Put `M=(p+3)/4`. Thus every divisor of M is `1 mod 3`, since otherwise it is opposite 1 there. For each `c≡1 mod 3`, `1≤c≤p−2`, put

    B_c = (3c, p/(4c+1) mod 12c).                                   (2)

The mate is `4c+1`. This gives MIN's E at `c=1`. For every `us=M`, there is an approach

    T_u  —red 3—  U_{c+1}  —blue (4c+1)—  B_c,
    U_a=(a,−p/3 mod 4a)  for a≡2 mod 3, p∤a.                         (3)

Both edges work straight by the mate selectors: `p≡−3 mod 4u`, `3|u+c+1`, and `4c+1≡−3 mod 4(c+1)`. To realize **both** prescribed starts u,s take the following shuffle instead, reading f,g,f,f,f with

    F=(u,(s+c+1)/3,1,1),    G=(s).

Its labels are `2u,3,2(c+1),4c+1,6c`. At the last state the neighbor on reducing the f index is `4c+1`, the mate after orienting by exchange. This is a crossed realization of the first edge, since `3|p+4u(c+1)`. All the listed labels are units (`p∤4c+1` since the only possible p-multiple in class `1 mod 4` below `4p` is p and `c≡1 mod 3`).

An occurrence of any `B_c` at depth `5 mod 8` on any odd minimum is therefore **at depth 5**, and every start at 3 can be inserted there. If `A∈S₅`, any `B_c` at depth `1 mod 8` must be at 9 and its presence forces an interior A on some minimum. Indeed `B_c` is not terminal (reduce its selector mod 3), and replacing `T₁` in (3) by that five-step arm gives a depth-nine approach. At greater depth in the same class it shortens. In particular if `A∈S₅` but no minimum has an interior A, then all `B_c` on every minimum, read from the end putting the depth in `1 mod 4`, have depth 5. All statements apply to **every** cut, off a preferred shuffle as well. This is not a claim that some `B_c` occurs.

## 3. Exact internal edges and two realized ends

**Theorem.** A straight red edge inside (2) pays Type II. A crossed red edge between `B_c,B_b` is exactly the following test for some G (take the complementary factor if necessary):

    G ≡ 7 mod 12,    H=(G+1)/4,     b,c|H,    G Q=p+36bc.             (4)

All letters here are positive; `b,c≡1 mod 3` as in (2). In the reverse direction of (4) one need not even impose the upper bounds on b,c. Any such hit gives a winding three at which the two ends of row 3 may be prescribed **independently**, including both ordered exteriors at each end. These particular realizations have **no interior 2**, and **all** their labels at depths 5 and 7 are at least 6. If `r>1` they are unrestricted odd minima. If `r>3`, the entire test (4) must miss.

**Proof.** Using both mates requires `G≡−4c−1 mod 12c` and analogously for b. This is equivalent to the two divisibilities and residue in (4), since `H≡2 mod 3`. It gives `G≥8 max(b,c)−1>3(b+c)` and is impossible straight. For the straight selector choice at q, reduction mod 3 gives `q≡1 mod 3` and then `q|b+c` from `q|3(b+c)`. Also `p≡−q(4c+1) mod 12c` gives `c|(p+q)/4`, and likewise b. Thus these are actual opposite divisors there, giving Type II. Here `p∤q` since `q≡3 mod 4` and `q≤b+c<2p`. In the crossed case the complementary factor interchanges selectors and mates by their product rule. This proves the claimed classification.

In (4) put

    Y=(p+Q)/4 = H Q−9bc,       d=Y/c,       d′=Y/b,
    K=H/c,    L=H/b,           d=K Q−9b,   d′=L Q−9c.

`Q≡7 mod 12` by (4), so `d,d′≡2 mod 3`. With `C=max(b,c)` this gives `8C≤p+Q` and hence `(8C−p)(8C−1)≤p+36C²`, or `C≤2(p+1)/7`. Thus (2) applies, and neither G nor Q is divisible by p. Also `Y<p` since `Q≤(p+36C²)/(8C−1)≤p/7+(36/7) C<3p`. The Jacobi symbol `(p/G)=−1`: indeed `(c/G)=1` by reciprocity for every odd prime dividing H and the supplement at 2 if H is even, likewise b; use `p≡−36bc mod G`. This is a genuine nonsquare constraint, not its converse. Also `p∤H`: `K=(d+9b)/Q≤(Y+9C)/7<p`.

For explicit lifts use `us=u′s′=M`, independently, and take

    v=(s+c+1)/3,   t=(u+d)/3,   k=(K+1)/3,
    v′=(s′+b+1)/3, t′=(u′+d′)/3, k′=(L+1)/3.
    F=(u,v,1,1,k,t′,s′),       G_tape=(s,t,k′,1,1,v′,u′).             (5)

At cut `(4,1)` from (3) we have `B_c`; at `(5,1)` we have G by `12kc−(4c+1)=4Kc−1`. At `(4,2)`, with `R=(4d+Q)/3`, `m=(d+Q)/3`, the label and neighbors are

    E₂₂=R,  E₃₂=2m,  E₄₂=Q,   E₄₁=6c,   E₃₁=4c+1.

Indeed `E₁₂=2d`, `E₂₂=(4(c+1)d−p)/3`, and the two unit powers give the rest. The other end gives the primed data with `b,c` interchanged. The sum congruences of TILT (3) are equalities `m+3b=kQ, m′+3c=k′Q`. Exchange tapes at this join. This proves (5) with exact cost, not by padding or restarts.

For the localization claim consider depth 5. On each axis the label is at least 6 by growth of doubled continuants. `E₁₄≥3 E₁₂−2 E₁₁≥6` by convexity. `E₃₂,E₄₁≥6` directly. Lastly `E₂₃=2(k′R−c−1)` with

    9Q(k′R−c−1) = 4dd′+36Y+Q(4d+d′+Q−9) > 18Q

by `4Y=p+Q`, `d,d′≥2`, `7≤Q<3p`. Reverse the argument for depth 7. At depth 3 the mixed labels are `2d,2(c+1)≥4`, and likewise at 9 by reversal. This proves the exclusions. ∎

## 4. A single missing sign, and two ways to repair the factor 9

Write `w=bc`, `N=p+36w`, `t₀²` the largest square divisor of w and, locally, `m=4w/t₀`. Suppose first only that

    G | N,     G ≡ −1 mod 4 lcm(b,c),     b,c ≡ 1 mod 3,    p∤bc.     (6)

If `G≡−1 mod 3` we are done: `G≡−1 mod 4 lcm(3b,3c)` gives the **crossed one** between `T_{3b},T_{3c}`. Otherwise (`G≡1 mod 3`) we have (4) and an actual three, with the bounds of §3. Hence `r>3` forbids **even (6)**. Neither alternative requires searching for a five-step A first.

**Completing the sign after (4).** At a hit of (4), transfer any factors

    h | G,   l | Q,    h≡l mod m,    h≢l mod 3.                      (7)

Then `G l/h` is a divisor of N congruent to `−1 mod 3m`, giving a crossed one, now at `T_{3t₀},T_{3w/t₀}` since `t₀ | w/t₀`. Here `m|4 lcm(b,c)` by valuations. In fact this is exact for a crossed one with terminal half-label product `9w`: every pair with this product requires a modulus divisible by `3m` by the same valuation rule on `9w`; a hit with the mate selectors can be complemented. Every divisor of N has the form `G l/h` by assigning copies in the two bags. Congruence to `−1 mod 3m` is precisely (7), since `G≡1 mod 3`, `G≡−1 mod m`, and all factors are units modulo `3m` by (4) and `p∤bc`.

Thus on a miss of Type II, in **every common class mod m**, all the divisors of G and Q in that class have **one and the same sign mod 3**. For `b=c=1` this says exactly that every prime factor of `p+36` is `1 mod 3`: a factor `2 mod 3` in one bag can be compared with either 1 or the full opposite bag since both bags are `3 mod 4`, `1 mod 3`. For general b,c the class match matters. It need not preserve b,c, as (7) uses the coarsest product modulus, not the one for the original split.

**Local correction after (4).** For `Z=H` and `j=G`, or `Z=Y` and `j=Q`, independently, use

    s | w,    t | Z²/w,       k t ≡ 9s mod j.                        (8)

These are the two budgets. At `k=1`, both tests pay Type II. At `k=p`, the **second** pays Type I. In fact these three tests are exact for the indicated types at, respectively, denominators `pH`, `Y`, `Y`. They involve the conventional static and additive pivots ([ESCAPE](../z121/ESCAPE.md) §2); the point here is the common correction factor and the available distinct budgets forced by the crossed edge.

Indeed `Δ=w t/s` ranges over **all** divisors of `Z²` by valuations since `b,c|Z`. Also `p≡−36w mod j`, so (8) reads `4kΔ≡−p mod j`. Write `Δ=Z a/f` with `a,f|Z` by valuations. Thus the respective tests are

    a+pf≡0 mod G,           a+f≡0 mod Q,           pa+f≡0 mod Q.

These are exactly the opposite tests by splitting the residual `G/(pH)` or `Q/(pY)`. For clarity, if `A,B|pZ` and `A+B=j n`, the two denominators are `n pZ/A,n pZ/B`. Conversely an integral split gives opposite divisors by multiplying out `(jx−pZ)(jy−pZ)=(pZ)²` and writing a divisor of the square as `pZ·A/B`. One may cancel p if present on both. At G the `A,B|H` option cannot work as `2H<G`; at Q the first denominator Y is a p-unit. Since `p∤Z`, n is a p-unit whenever the p factors are unmatched, giving exactly one p-multiple in the split pair. In the `A,B|Y` case both resulting denominators are multiples of p as required. This proves the equivalences. The weight 9 is not automatically paid: both H and Y are `2 mod 3`.

## 5. Examples and gap

[Integer replay](../../scripts/z127_two.py), from the repository root:

```sh
(ulimit -v 680000; timeout 12 uv run --offline --no-project python -B scripts/z127_two.py)
```

The script checks primality and the failed 3, all ordered start and finish combinations in (5) by direct matrix equality and all rectangle labels by continuants, and exhausts (7) and the three tests (8) for each displayed input. The table gives one successful pair in the **only** successful test there, in order `(h,l)` for (7) and `(t,s)` for (8). All five primes have `r=1`, verified separately at the indicated Type II offset. The constructed threes illustrate **exact cost**, not global selection.

| p | b,c | G,Q | ordered pairs in (5) | correction | II offset |
|---:|---|---|---:|---|---:|
|218761|4,16|895,247|64|(7): 179,19|15|
|489001|10,55|439,1159|4|(8) H: 11,50|7|
|90841|7,28|223,439|16|(8) Y, II: 2,49|7|
|37321|7,28|223,199|64|(8) Y, I: 1675,1|11|
|14281|4,10|79,199|4|none|7|

At 218761 the shift `895·19/179=95` is `−1 mod 96`, not `−1 mod 192`: the split `8·8` of w instead of `4·16` is needed for this factor. At 37321, `Y=9380`, `Δ=328300=35Y` and `199 | 35p+1`; the exit is `9380,1759152,2297865912720`. The last line has no repair by **these** four tests, not a miss of alternative arms, products or ES.

**Gap and next test.** On a hypothetical counterexample, (6) either fails everywhere or gives a true minimum three. In the latter branch (7) must preserve the sign in every common class, simultaneously with both misses at the complementary label Q and the miss at G. In particular with `j=2` and no interior A on any minimum, one additionally has `h=3` in (1), so **all** five-step A arms are forbidden, including STARS (10). A specific next test is to take the **least product w** satisfying (6). With `G=4H−1`, all splittings `b,c|H`, `bc=w`, `b,c≡1 mod 3` are simultaneously available on minima. Try to produce a smaller product by changing G to a divisor of `p+36w′` for `w′|w` or to force (7) after recombination. Keeping G itself cannot strictly shrink w by division. Indeed `a=w/w′>1` would be `1 mod G` by `G|(p+36w),(p+36w′)`, hence `a≥4H`. Now `l=H²/a` is integral and `16l≡1 mod G`, `16l≤4H=G+1`. Thus `l=H/4`, `a=4H`, impossible since `a≡1 mod 3` but `H≡2 mod 3`. No such change of divisor, nor even a projected hit (6) at every p, has been forced here.
