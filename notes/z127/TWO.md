# TWO — a family of cheap replacements without interior 2's

## §0

Result: Every failed 3 supplies an entire family of depth-five states with replaceable exteriors; a straight red internal edge pays Type II, while a crossed one is equivalent to the weighted test (4). The latter realizes **all ordered start pairs** `(u,M/u)` for `u|M=(p+3)/4`, independently at both ends, at exact winding three. These realizations have no interior 2 and every label at depths 5 and 7 is at least 6. If Type II is absent these are unrestricted odd minima. Equation (8) rewrites the classical first-denominator tests as corrections of the weight 9. A separate exact price test (§1) forces an interior 2 on some minimum when a depth-five approach exists and `p≢1 (32)` under the standing prime and no-II hypotheses.

Label: PROVED rel. [TILT](../z124/TILT.md) §§1,3, [MIN](../z126/MIN.md) §§1–3 (including the based word dictionary via [EISEN](../z114/EISEN.md) §§5,6,8,10, [SWITCH](../z121/SWITCH.md) §1), and the explicitly stated donor inputs of [COST](../z123/COST.md) §§2,4, [STARS](../z126/STARS.md) §6. The arithmetic tests are elementary. §5 examples CERTIFIED by one author Python engine and two independent Opus replays (coverage below).

Scope: A prescribed prime `p≡1 mod 24`, `p≥97`; the principal case is `r>1`, the unrestricted least odd winding, not the least symmetric, prescribed-end or letter cost. No prime with `r>1` known here. No unconditional supply of the matching edge at every prime, no general conversion to winding one or Type I, no proof or disproof of ES.

Review: cross-model Opus, both ACCEPT-WITH-FIXES at `1dd8894fa`; A F1–6 and B fixes 1–6 applied below (the reviews call Γ by its old name G). Both checked §§1–5 by hand, replayed the author script and independently verified all five examples, including all 152 pairs (5), the correction tests and the 37321 exit. [A](../../data/z127/xreview/REVIEW_TWO_OPUS.md) `41349db18` §2 also checked internal edges at 88 primes below 6000 (`b≤c≤40`), 4480 checks of (3), 600 more lifts, square controls and eight COST donors. [B](../../data/z127/xreview/REVIEW_TWO_OPUSB.md) `56c33dd9f` §1 R1–5 checked (6) at 1690 primes through 150000 (`b≤c≤100`), (7) and (8) against product and split enumerations at all 5296 hits of (4), 32774 word pairs including graph states and edges (`E₂₃` identity numerical only for B), the size bound below 900, the `b=c=1` test below 300000 and 162 COST donors. No test at a prime with `r>1`, general upstream re-audit, priority check or independent review of these edits.

Triage: NULL (positive structural result, not a new unconditional bound)

STATUS delta: none

| Screen | Here |
|---|---|
| F1 odd squares | The odd input requires the sheet character. In (4) the factor Γ itself detects nonsquareness by Jacobi (§3). |
| F2 numerator eight | Width two gives 4. No imbalance or even ET multiplier is required. No argument for 8/241; 131 outside the prime class. |
| F3 composites | The prime dictionary and terminal unit checks are used at primes. The formal three at 4545 without a one (MIN §4) is no contradiction; 4545 is outside the stated class. |
| F4 restricted | A one is full Type II, not ★ or symmetric `II₁` (3361); (4) itself is not a one. Type I is allowed separately. |

All divisibilities are at fixed p. No projection from average supply or from a generated subgroup. The two remaining tied moduli are the factors Γ and Q of `p+36bc`, with the inventories in §4.

## 1. When a minimum actually has an interior 2

Use MIN §2's oriented graph. State `(a,z)` has label `2a`, selector z and mate `p/z`, both modulo `4a`, both `1 mod 4`; `p∤a`. The depth counts switches. The terminal states `T_a=(a,1)` occur at depth one. Let `A=T₁` and `D=(2,5)`. Write `S_j` for all states obtained at odd depth j from the origin, without any requirement on continuation; one may equivalently use the graph for arms participating in the joins below. An edge from a to b uses

    q | a+b   (straight)     or     q | p+4ab   (crossed),

with `−q` in red and `q` in blue equal to either both selectors or both mates at their respective moduli. Colors alternate starting red. A walk from T to T with `2ν−1` edges gives a return of winding ν; conversely use any shuffle of a return. At a shared vertex of the right layer we may interchange the whole approach; reversing preserves states. Lists of tape powers below are **undoubled**.

Assume `r>1`. Define

* h_A = least positive **odd** k with `A∈S_{4k+1}`;
* j_A = least **even positive** winding with an exterior A power of length one on either tape, at either end (equivalently an exterior state A).

Allow infinity. Then

    r ≤ h_A+j_A;  equality iff some unrestricted odd minimum has
               a label 2 at a depth strictly between 1 and 4r−1.    (1)

On equality **every** such 2, read from the end putting its depth in `1 mod 4`, has depth `4h_A+1`. All minimizing approaches for h_A and exteriors for j_A combine independently there.

Indeed orient such a 2 at depth `4k+1` by reversal. Any positive even k would allow a substitution of the depth-one A, reducing odd winding by k; for odd k it gives a return of even cost `r−k` starting with A. Thus `r≥h_A+j_A`. Conversely any h_A approach replaces the exterior A on a j_A return, giving odd cost `h_A+j_A`. This proves (1), including localization at equality. This argument uses precisely MIN's layer matching, not simultaneous optimization across different words. The `h_A=1` localization at depth 5 or `4r−5` is already STARS §6 (Global exchange); (1) adds the two-price criterion and converse. Both prices are finite: `h_A≤r` by the always available blue edge `q=1` from the last `T_u` of a minimum odd return to A (both selectors are 1). For j_A one may use COST §4 with `D₀=2^{v₂(p−1)}` and the one-digit ordinary continued fraction `[D₀]`: the last doubled digit of its G is 2. Those finiteness observations alone are **not** forcing arguments.

In particular when `A∈S₅` this comparison costs just one beyond j_A. One has **j_A=2** if `p≢1 mod 32`: for `9 mod 16` use COST (5), ending tape G with 1; for `17 mod 32` use COST (8), ending tape G with doubled digit 2. Thus under these two hypotheses `r>1` forces `r=3` **and** an interior A on some minimum. Also `j_A=2` if `p+1` or `p+16` has a divisor `5 mod 8`: this gives `D∈S₅` by STARS §6 and one may use the red `A—D` at 3. These implications take **any** five-step A arm, including K4's canonical one when supplied (MIN (4a)). If `j_A=2` but there is no interior A on *any* minimum, (1) instead gives `h_A=r`, hence no five-step A, no K4, and none of STARS (10). This is an absence condition at the true minimum, not a failed choice of one arm. The unresolved case `p≡1 mod 32` need not have `j_A>2`.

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

**Theorem.** A straight red edge inside (2) pays Type II. A crossed red edge between `B_c,B_b` is exactly the following test for some Γ (take the complementary factor if necessary):

    Γ ≡ 7 mod 12,    H=(Γ+1)/4,     b,c|H,    Γ Q=p+36bc.             (4)

All letters here are positive; `b,c≡1 mod 3` as in (2). In the reverse direction of (4) one need not even impose the upper bounds on b,c. Row 3 means the Type II offset-3 row with ordered starts `(u,M/u)` for `u|M`. Any hit of (4) gives a winding three on which one can prescribe **any** of these ordered pairs **independently** at each end. These particular realizations have **no interior 2**, and **all** their labels at depths 5 and 7 are at least 6. If `r>1` they are unrestricted odd minima. If `r>3`, the entire test (4) must miss.

**Proof.** Using both mates requires `Γ≡−4c−1 mod 12c` and analogously for b. This is equivalent to the two divisibilities and residue in (4), since `H≡2 mod 3`. It gives `Γ≥8 max(b,c)−1>3(b+c)` and is impossible straight. For the straight selector choice at q, reduction mod 3 gives `q≡1 mod 3` and then `q|b+c` from `q|3(b+c)`. Also `p≡−q(4c+1) mod 12c` gives `c|(p+q)/4`, and likewise b. Thus these are actual opposite divisors there, giving Type II. Here `p∤q` since `q≡3 mod 4` and `q≤b+c<2p`. In the crossed case the complementary factor interchanges selectors and mates by their product rule. This proves the claimed classification.

In (4) put

    Y=(p+Q)/4 = H Q−9bc,       d=Y/c,       d′=Y/b,
    K=H/c,    L=H/b,           d=K Q−9b,   d′=L Q−9c.

`Q≡7 mod 12` by (4), so `d,d′≡2 mod 3`. With `C=max(b,c)` this gives `8C≤p+Q` and hence `(8C−p)(8C−1)≤p+36C²`, or `C≤2(p+1)/7`. Thus (2) applies, and neither Γ nor Q is divisible by p. Also `Y<p` since `Q≤(p+36C²)/(8C−1)≤p/7+(36/7) C<3p`. The Jacobi symbol `(p/Γ)=−1`: indeed `(c/Γ)=1` by reciprocity for every odd prime dividing H and the supplement at 2 if H is even, likewise b; use `p≡−36bc mod Γ`. This is a genuine nonsquare constraint, not its converse. Also `p∤H`: `K=(d+9b)/Q≤(Y+9C)/7<p`.

For explicit lifts use `us=u′s′=M`, independently, and take

    v=(s+c+1)/3,   t=(u+d)/3,   k=(K+1)/3,
    v′=(s′+b+1)/3, t′=(u′+d′)/3, k′=(L+1)/3.
    F=(u,v,1,1,k,t′,s′),       G=(s,t,k′,1,1,v′,u′).             (5)

At cut `(4,1)` from (3) we have `B_c`; at `(5,1)` we have Γ by `12kc−(4c+1)=4Kc−1`. At `(4,2)`, with `R=(4d+Q)/3`, `m=(d+Q)/3`, the label and neighbors are

    E₂₂=R,  E₃₂=2m,  E₄₂=Q,   E₄₁=6c,   E₃₁=4c+1.

Indeed `E₁₂=2d`, `E₂₂=(4(c+1)d−p)/3`, and the two unit powers give the rest. The other end gives the primed data with `b,c` interchanged. The sum congruences of TILT (3) are equalities `m+3b=kQ, m′+3c=k′Q`. Exchange tapes at this join. This proves (5) with exact cost, not by padding or restarts.

For the localization claim consider depth 5. On each axis the label is at least 6 by growth of doubled continuants. `E₁₄≥3 E₁₂−2 E₁₁≥6` by convexity. `E₃₂,E₄₁≥6` directly. Lastly `E₂₃=2(k′R−c−1)` with

    9Q(k′R−c−1) = 4dd′+36Y+Q(4d+d′+Q−9) > 18Q

by `4Y=p+Q`, `d,d′≥2`, `7≤Q<3p`. Reverse the argument for depth 7. At depth 3 the mixed labels are `2d,2(c+1)≥4`, and likewise at 9 by reversal. This proves the exclusions. ∎

## 4. A single missing sign, and two ways to repair the factor 9

Write `w=bc`, `N=p+36w`, `t₀²` the largest square divisor of w and `μ=4w/t₀`. Suppose first only that

    Γ | N,     Γ ≡ −1 mod 4 lcm(b,c),     b,c ≡ 1 mod 3,    p∤bc.     (6)

If `Γ≡−1 mod 3` we are done: `Γ≡−1 mod 4 lcm(3b,3c)` gives the **crossed one** between `T_{3b},T_{3c}`. Otherwise (`Γ≡1 mod 3`) we have (4) and an actual three, with the bounds of §3. Hence `r>3` forbids **even (6)**. Neither alternative requires searching for a five-step A first.

**Completing the sign after (4).** At a hit of (4), transfer any factors

    α | Γ,   β | Q,    α≡β mod μ,    α≢β mod 3.                      (7)

Then `Γ β/α` is a divisor of N congruent to `−1 mod 3μ`, giving a crossed one, now at `T_{3t₀},T_{3w/t₀}` since `t₀ | w/t₀`. Here `μ|4 lcm(b,c)` by valuations. In fact this is exact for a crossed one with terminal half-label product `9w`: every pair with this product requires a modulus divisible by `3μ` by the same valuation rule on `9w`; a hit with the mate selectors can be complemented. Every divisor of N has the form `Γ β/α` by assigning copies in the two bags. Congruence to `−1 mod 3μ` is precisely (7), since `Γ≡1 mod 3`, `Γ≡−1 mod μ`, and all factors are units modulo `3μ` by (4) and `p∤bc`.

Thus after a hit of (4), a miss of Type II forces `α≡β mod 3` for **each** `α|Γ, β|Q` with `α≡β mod μ`. This gives one sign only in classes meeting **both** divisor sets. At a hit of (4) with `b=c=1` (so `p+36` has a divisor `7 mod 12`), failure of (7) is equivalent to every prime factor of `p+36` being `1 mod 3`: a factor `2 mod 3` in one bag can be compared with either 1 or the full opposite bag since both bags are `3 mod 4`, `1 mod 3`. For general b,c the class match matters. It need not preserve b,c, as (7) uses the coarsest product modulus, not the one for the original split.

**Local correction after (4).** For `(Z,J,λ)=(H,Γ,1), (Y,Q,1), (Y,Q,p)` test

    σ | w,    τ | Z²/w,       λ τ ≡ 9σ mod J.                        (8)

These are reformulations of the classical first-denominator tests for Type II at `pH`, Type II at `Y` and Type I at `Y`, respectively ([ESCAPE](../z121/ESCAPE.md) §2), not new inventories. The crossed edge gives the same correction factor in all three.

Indeed `Δ=w τ/σ` ranges over **all** divisors of `Z²` by valuations since `b,c|Z`. Also `p≡−36w mod J`, so (8) reads `4λΔ≡−p mod J`. Write `Δ=Z a/f` with `a,f|Z` by valuations. Thus the respective tests are

    a+pf≡0 mod Γ,           a+f≡0 mod Q,           pa+f≡0 mod Q.

These are exactly the opposite tests by splitting the residual `Γ/(pH)` or `Q/(pY)`. For clarity, if `A,B|pZ` and `A+B=J n`, the two denominators are `n pZ/A,n pZ/B`. Conversely an integral split gives opposite divisors by multiplying out `(Jx−pZ)(Jy−pZ)=(pZ)²` and writing a divisor of the square as `pZ·A/B`. One may cancel p if present on both. At Γ the `A,B|H` option cannot work as `2H<Γ`; at Q the first denominator Y is a p-unit. Since `p∤Z`, n is a p-unit whenever the p factors are unmatched, giving exactly one p-multiple in the split pair. In the `A,B|Y` case both resulting denominators are multiples of p as required. This proves the equivalences. The weight 9 is not automatically paid: both H and Y are `2 mod 3`.

## 5. Examples and gap

[Integer replay](../../scripts/z127_two.py), from the repository root:

```sh
(ulimit -v 680000; timeout 12 uv run --offline --no-project python -B scripts/z127_two.py)
```

The script checks primality and the failed 3, all ordered start and finish combinations in (5) by direct matrix equality and all rectangle labels by continuants, and exhausts (7) and the three tests (8) for each displayed input. The table gives one successful pair in the **only** successful test there, in order `(α,β)` for (7) and `(τ,σ)` for (8). All five primes have `r=1`, verified separately at the indicated Type II offset. The constructed threes illustrate **exact cost**, not global selection.

| p | b,c | Γ,Q | ordered pairs in (5) | correction | II offset |
|---:|---|---|---:|---|---:|
|218761|4,16|895,247|64|(7): 179,19|15|
|489001|10,55|439,1159|4|(8) H: 11,50|7|
|90841|7,28|223,439|16|(8) Y, II: 2,49|7|
|37321|7,28|223,199|64|(8) Y, I: 1675,1|11|
|14281|4,10|79,199|4|none|7|

At 218761 the shift `895·19/179=95` is `−1 mod 96`, not `−1 mod 192`: the split `8·8` of w instead of `4·16` is needed for this factor. At 37321, `Y=9380`, `Δ=328300=35Y` and `199 | 35p+1`; the exit is `9380,1759152,2297865912720`. The last line has no repair by **these** four tests, not a miss of alternative arms, products or ES.

**Gap and next test.** On a hypothetical counterexample, (6) either fails everywhere or gives a true minimum three. In the latter branch (7) must preserve the sign in each residue class mod μ meeting both divisor sets, simultaneously with both misses at the complementary label Q and the miss at Γ. In particular with `j_A=2` and no interior A on any minimum, one additionally has `h_A=3` in (1), so **all** five-step A arms are forbidden, including STARS (10). A specific next test is to take the **least product w** satisfying (6). With `Γ=4H−1`, all splittings `b,c|H`, `bc=w`, `b,c≡1 mod 3` are simultaneously available on minima. Try to produce a smaller product by changing Γ to a divisor of `p+36w′` for `w′|w` or to force (7) after recombination. Keeping Γ itself cannot strictly shrink w by division. Indeed `a=w/w′>1` would be `1 mod Γ` by `Γ|(p+36w),(p+36w′)`, hence `a≥4H`. Now `l=H²/a` is integral and `16l≡1 mod Γ`, `16l≤4H=Γ+1`. Thus `l=H/4`, `a=4H`, impossible since `a≡1 mod 3` but `H≡2 mod 3`. No such change of divisor, nor even a projected hit (6) at every p, has been forced here.
