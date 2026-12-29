# STARS — rounding to a smaller product, and the cost of the new starts

## §0

Result: Above offset 7 one adjacent product rounds to a smaller active product. Activation works for **any** D; every row with `j(j−2)<p`, including 3 and 7 in §2, already has every factorization active, so the endpoint gives no leverage. Only the prescribed shared `t≥2` or retained adjacent powers can carry input data, at uncontrolled padded cost. Among symmetric cost-three minima at 231961 a component closed under arbitrary end- or product-preserving changes misses both types; at 285121 even keeping **any turn** can isolate a symmetric minimum within the symmetric cost-≤3 pool. Different asymmetric cost-two (balanced 5+5) bridges escape both controls. All §§3–5 escapes are at Type II primes and are not selection evidence. **R2:** on a failed terminal row a five-switch approach to label 2 can be replaced at every compatible factorization without cost increase (every factorization at 3). At a hypothetical unrestricted odd minimum `r>1` (no Type II anywhere), such an approach confines all interior 2's to depth 5 from either end. For `m=3`, a full p-orbit of images of divisors of a in `U(J)/⟨h⟩` of length n with `pⁿ≢1 mod J` forces Type I by (12). Every R2 example has `r=1`: the examples illustrate the algebra, not the global hypothesis.

Label: PROVED rel. [EISEN](../z114/EISEN.md) §§5,6,8,10, [UNWIND](../z120/UNWIND.md) §9 Thm 9.1, [THREE](../z122/THREE.md) §8, [TILT](../z124/TILT.md) §§1,4 and the local dictionaries cited below. CERTIFIED finite arithmetic in §§3–5, cost-≤3 enumerations relative to TILT §§1,4 (rectangle positivity, determinant and minimum-sum shuffle bounds); one author Python engine and independent Opus checks as below. R2 §§6–8 PROVED rel. TILT §§1,3 and its positive-word inputs for the return dictionary; §7 arithmetic elementary. §8 finite examples CERTIFIED by one author Python script and independent Opus C and D engines.

Scope: At a prescribed prime; contraction of the **offset**, not of the cost or even of cost at a prescribed midpoint. No claim that cost three exists in general or that the terminal rows 3 and 7 pay. R2 takes the unrestricted odd minimum, not the symmetric one. The new exit is conditional on actual divisors or a cofactor cycle, not guaranteed even when an approach exists. No proof of Type II or ES in general.

Review: [Opus](../../data/z126/xreview/REVIEW_STARS_OPUS.md) `811e412a5` at `e666ff09fa` on §§1–2 and 5, ACCEPT-WITH-FIXES (F1–5 applied; the unguarded example's zero is a **truncated** quotient). Hand proof check, exact rational §2 branch tests at primes 1 mod 4 in `[97,6000]`, `D≤3000`, small-prime 3+3, 5+5 and bridge checks, 88729 balanced enumeration and bounded 3+7 controls. Upstream theorems used as stated. [Opus B](../../data/z126/xreview/REVIEW_STARS_OPUSB.md) `ce1306f18` at `e666ff09fa` on §§3–5, ACCEPT-WITH-FIXES (1–6 applied). Independent symmetric word sets at all tabulated primes, extra TILT-free partial boxes, both-type row, closure, bridge and ES-triple checks including direct eight-step enumeration at 88729. ORBIT and SEAM replayed through author code only. No re-audit of private-gap/pivot dictionaries or EISEN.

Review (R2): [Opus C](../../data/z126/xreview/REVIEW_STARS_OPUSC.md) `7e3e92c46` and [Opus D](../../data/z126/xreview/REVIEW_STARS_OPUSD.md) `d345ad89a` on `f51d0a3414`, both ACCEPT-WITH-FIXES (C F1–7, D F1–6 applied). Both checked §§6–7 by hand and independently replayed §8 including the joins, bridge, exits and misses. C covered the middle half-sum claim (not D), 65 substitutions, bounded `3+2` checks at eight primes through 673 and a 6406-entry sweep below 40000. D checked `3+2` completeness on 78 failed rows below 6000, 12181 entries below 30000 and exchange on nonminimal threes and fives. Neither tested a prime with `r>1` (none known), re-audited the EISEN/SWITCH/TILT inputs, or found a firing of (13).

Triage: METHOD-CX / BARRIER-SCOPED (R1); NULL structural lemma + METHOD-CX examples (R2)

STATUS delta: none

| Screen | Check |
|---|---|
| F1 odd squares | The symmetric odd supply uses a negative center, hence a nontrivial sheet character; not available on units at a square. The inequalities alone do not supply that character. Nor is the R2 donor or cofactor orbit asserted available on squares. |
| F2 numerator eight | Two width-two shears give 4, not the even ET multiplier required to transfer Type II to 8. No such restriction or 8-payment at 241; 131 outside the prime class. R2 uses the exact factor `4ad`, with no extra parity condition. |
| F3 composites | The actual-start theorem uses the prime-level return and completion theorems. At 4545 the formal word `(1,3,7,1,1,10,1241)` and its reverse have winding three with unit TILT labels, but no formal one exists (control from the MIN lane; Type II absence in EISEN §9). Even all-unit formal positivity is not an induction to cost one. R2 uses prime realization, `p≡1 (24)` (also excludes 3537), and actual paid cofactor ratios; no inference from turn units. |
| F4 restricted | Winding one decodes **full** II, not ★ or symmetric `II₁`. At 3361 the checker gets no symmetric one but verifies `(1,290,29),(841,10,29)`. Both types are allowed at a tested product. The cycle exits at 27 and 35 in §8 require leaving Type II at those products. |

No average, fixed covering menu, sign-to-class inference or subgroup completion. The modulus of the final test is the actual offset; the second test in §5 involves the actual divisors of a changed integer at a shift determined by the two arms. The product contraction uses no payment hypothesis. It cannot itself solve the tied-modulus problem.

## 1. What a star can keep

Take a prime `p≡1 (4)`. Use [CORNERS](../z125/CORNERS.md) §§1–2: paired positive lists `F,G` start and end at A, alternating `A=[1,0;2,1], B=[1,−2;0,1]`, with `HF=GH`, `H=[0,1;p,0]`. Cost is the total switches divided by four; for `G=rev F` it is the number of B-runs in F. Powers here are **undoubled**. Write

    F=(u,v,…),    G=(s,y,…),    M=us,    e=4M−p,
    D=uv,         q=4D−1,       a=ev−s=qs−pv,
    d=ey−u,       R=4ay−q=4(evy−uv−sy)+1.                         (1)

We have `e,a,d,R>0`, `4ad=p+eR` by the positive TILT rectangle at `(1,1),(2,1),(1,2),(2,2)`. Since `R>0`, integrality gives `evy≥uv+sy`, i.e. `e≥s/v+u/y`. Case matters: `D` is a product and `d` an excess. In §2 `Q` is a continuant denominator, `q=4D−1`, j an offset except as a dummy subscript of φ; in (8) A,B are integers, not shears. Test **any** two divisors `b,c` of M:

    e | b+c     (II),     or     e | b+pc     (I).                  (2)

With multiplier `l=1,p` respectively and `t=(b+l c)/e`, the denominators are `M,p(M/b)t,(p/l)(M/c)t`. This is the ordinary necessary-and-sufficient criterion for splitting `e/(pM)`: by `(ex−pM)(ey−pM)=(pM)²` an integral split gives a ratio of two divisors of `pM` congruent to `−1 mod e`; cancel common factors and orient the possible p factor as in (2). Here `M<p` and `(e,pM)=1`. This is not new supply. For a symmetric donor the two initial powers `u,s` are its two ends. A **product move** takes any other donor at that M, not merely a local change of digits. An **end move** changes M but retains either end as an end. In the finite tests below the donor pool is all global symmetric odd minima. This optimization is distinct from minimizing over unrestricted odd returns or through a prescribed center.

By [EXIT](../z123/EXIT.md) §6, `(2u−1)(2s−1)<p<4us`. In particular `e<p`: if both powers are at least two then `(2u−1)(2s−1)>2us`, and if `u=1` then `s≤(p−1)/2`. When `u≤s`, s determines u: if `u<u′≤s` both worked one would have `4us>(2u′−1)(2s−1)≥(2u+1)(2s−1)≥4us+1`. Nor can a smaller member in one pair be strictly larger in another: `u≤s` and `u>w` would imply `p>(2u−1)²>4uw>p`. Thus in the graph of **distinct exponents** this really gives stars (with the possible diagonal pair treated separately).

**How much of a B-run must change.** At the same u change s to `s+k`, `k≥1`, and let v′ be the new adjacent B power. Then

    v−v′ > ((2k−1)p / (e(e+(4k−2)u)) − 1)/2.                       (3)

By the separate interval argument from (4) below, keeping `u,v` while changing s **in either direction** requires `q(q−2u)<p`. Consequently if the starting e satisfies `2e²≤p−e`, not even the first two powers can both be retained in an end move.

For details use `φ_j(t)=1/(2j−t)` and the compact even-negative-fraction set K of UNWIND §9. The two column ratios give

    p=(2u−β)(2s−γ),       β=φ_v(θ),       θ,γ∈K,   0<θ,γ<1,
    2a/q − p/(q(q−2u)) < γ < 2a/q.                                (4)

Indeed `G₁₂/G₂₂=1/(2s−γ)` and `F₂₁/F₁₁=2u−β` by the finite continuants, and `γ=2a/q−pθ/[q(q−2uθ)]`. This yields `(2v−1)(e−2u)<2s−1`. Use that inequality on the new pair and `v>s/e` on the old one for (3). At fixed u,v, the open interval for s from (4) and `0<γ<1` has length `1/2+p/(2q(q−2u))`. If it contains two integers then `q(q−2u)<p`. Since `2u≤(q+1)/2` and `q>p/e`, this requires `(p/e)(p/e−1)<2p`, proving the stated sufficient exclusion.

## 2. Rounding using the adjacent product

Fix a prime `p≡1 (4)`, `p≥97`. A start `(t,S)` is **active** if those two complete first A-runs occur on a paired positive return. Given **any** `D≥1`, not necessarily a divisor of M, set

    q=4D−1,    N=⌊pD/q⌋+1,    j=4N−p,    Z=qN−pD,    g=gcd(N,D).     (5)

Thus `j` is the first integer `3 mod 4` above `p/q`; `0<Z<q`, `4Z=qj−p`. The strict inequality uses primality and `q≡3 (4)`. Also `g=gcd(Z,D)`.

**Theorem.** For **every** `t|g`, the start `(t,N/t)` is active. If `q(q−2)<p` one can even keep the two complete powers `(t,D/t)` on the first tape, so the adjacent product D survives intact. Without this condition the B-run may need refitting. All these start and short-q prescriptions at fixed p (only finitely many distinct ones) can be met separately at a common sufficiently large **symmetric odd** cost.

On an input (1) use the larger of `uv,sy` for D. Then

    q ≥ 2p/e+1,      j < e/2+4.                                   (6)

In particular `e≥11` forces `N<M` and `j−8<(e−8)/2`. Repetition on returned words reaches 3 or 7 (both tapes have at least three runs on every iterate). The conclusion about N uses the **actual second powers**; (6) alone would not ensure that its allocation occurred on any return. This is not a reduction of the winding.

**Proof.** By `e≥s/v+u/y`, at least one summand is at most `e/2`. For instance `s/v≤e/2` gives `4uv−1≥8M/e−1`. This proves (6).

Here is the activation input of UNWIND §9. For a prescribed prefix W of complete powers on one tape with final and penultimate doubled continuant denominators `Q,Q₋`, it suffices that

    Q(Q−Q₋)≤p,      2S−1 < p x < 2S   for some x in K_W             (7)

for the other initial exponent S. `K_W` is the image of K by the composition of the `φ`'s in W. The sufficient direction includes odd prefix lengths and hull endpoints in K that are strictly inside the displayed interval. In particular K contains **every** `1/m`, `m≥1`, by applying a single digit to 0 or 1.

*Small offsets.* In fact **all** factorizations `tS=N` are active if `j(j−2)<p`. Order `t≤S` and use `W=(t)`. If `j<2t`, take `x=1/(2t)`; also `2t(2t−1)≤4tS−2t<p`. Otherwise `j>2t` and `2t(2t−1)≤(j−1)(j−2)<p`. With `x=φ_t(1/m)` we need

    (p/j+1)/(2t) < m < (p/(j−2t)+1)/(2t).

Its length `p/(j(j−2t))` exceeds one. This proves the assertion, including every `j≤√p`.

*Short q.* Suppose `q(q−2)<p`. Write `V=D/t, S=N/t, A=Z/t=qS−pV`. Use `W=(t,V)` in (7), with `Q=q,Q₋=2t`. For `2A<q`, take `x=φ_t φ_V(0)=2V/q`. This includes every `t≥2`. Otherwise `t=1` and `q<2A≤2q−2`. For `x=φ_1 φ_D(1/m)` the missing condition is

    2A−q < p/(qm−2) < 2A.

If `p<2A(q−2)`, `m=1` works since `p>q(q−2)`. If `p>2A(q−2)` the open interval for m starts above one and has length `p/(2A(2A−q))>(q−2)/(2A−q)≥1`. Equality in the case split is impossible by parity.

*Long q.* It remains to take `q(q−2)>p`, `j>√p` (the equality in q cannot occur here). Then `j≤q`, and `√p<j<p/q+4` gives `q<p/(√p−4)<2√p−1` by `p≥97`. For `t≥2` take `W=(t)`, `x=2V/q∈K_W` as before; `2t≤(q+1)/2<√p`. For `t=1` and `j<q` we have `q≥j+4` by their common class mod 4, so `p>(j−4)q≥j²−16>j(j−2)` since `j≥11`, already done. If `j=q` then

    (q−2)² < p < q(q−2).

Indeed `p>q(q−4)` and the next possible integer `1 mod 4` is the excluded square. The **small-offsets** interval for m, with `W=(1)`, now contains `(q−1)/2`.

Finally for any realizing pair C form `C L C*`, where star reverses and exchanges the tapes and L is a fixed symmetric odd pair (THREE §8). The powers already fixed on C survive since each tape ends A, and the prescriptions above stop before the last A. If necessary insert an extra based return immediately after C and its star in the reflected half. EISEN Thm 8.1 gives all sufficiently large costs for the insertion. This proves the common-cost claim and **explicitly uses padding**, not a minimum or a uniform cost estimate. ∎

This activation works for any D. Unrestricted high-cost complete donor coverage is automatic at every row with `j(j−2)<p` even if *none* of its divisors match. The endpoint 3 or 7 therefore carries no information. Only a nontrivial shared divisor `t≥2` or retaining `(t,D/t)` can transfer input data, without cost control. The shared-divisor prescription guarantees only `t=1` when `g=1`. If (2) fails at the **new** row N then `Z∤g²`: otherwise `Z|N²`, `Z=jD−N≡−N mod j` gives (2) there. To see the implication, write `Z=N b/c` with `b,c|N` by prime valuations and use `(N,j)=1`.

## 3. Complete small-cost enumeration and the two controls

[Replay](../../scripts/z126_stars.py):

```sh
(ulimit -v 680000; timeout 90 uv run --offline --no-project python -B scripts/z126_stars.py)
```

This uses no empirical bound on any power. For a symmetric pair at cost r take TILT's minimum-sum shuffle from `(0,0)` to `(2r,2r)`. Its first `2r` steps can be followed by their reverse in opposite tapes: the label array is invariant under reflection across `i+j=2r` (reversal and exchange), and the cheaper half reflected would otherwise improve the minimum. Thus the middle step pair is mixed. At a state `(d,x,y,z)` start at `(1,0,0,−p)` and append a power t on f by

    (d,x,y,z) ↦ (2td−x, d, 2ty−z, y),

or conjugate by swapping x,y for g. Try f first by exchange. Keep positive labels and `|d_new−d|≤⌊√p⌋` throughout, `d²≤p+d_prev d_new` on changes of tape and `d_new²≤p+d²` on the last step. These are necessary by TILT §4; `d_prev` is the coordinate opposite the subtracted one on a change. At the middle `(x+y)/(2d)` must be a positive integer by the reflected join of TILT §1. Insert this central power between the f list and the reversed g list and verify the word and its reverse by matrix multiplication. Deduplicate up to reversal. The same procedure at r=1 excludes symmetric one in all five hard-prime rows, so these threes are actual **global symmetric odd minima**. The unrestricted odd minimum is one on each: the script checks (2) for II at offsets `7,31,39,3,7` in table order, separately from the searches.

|p|half-shuffle leaves at three|distinct threes up to reversal|
|---:|---:|---:|
|88729|509945|827|
|225289|573926|1076|
|231961|890377|1161|
|285121|1222048|1391|
|704449|3185053|2878|

**225289.** At `e=19` there are `8,10,6,6` words with smaller end `1,23,31,79`, respectively. As in CORNERS §3 there is a Type I exit `1+79p≡0`, but no Type II at this product.

**231961.** At `e=27` the only words are

    (59,65,17,39,8,5,983),     (59,65,55,1,8,5,983).

Their closure under **any number**, in either direction, of product and end moves at the symmetric odd minimum is exactly ten words. The offsets and the possible smaller ends are `27:59`, `263:59,82,118`, `499:59`; the counts are 2,6,2. The checker repeatedly adjoins every word with an old product or either old end until stable. Even testing **all** divisors, neither type in (2) works on **any** of these three products. This is not an obstruction to just keeping the number 59 in an arithmetic terminal test elsewhere: `e=735, M=59·986` has `1+59p≡0`, but **no** symmetric three.

Nor can either input at 27 lower its product directly while keeping **one whole adjacent product** `59·65` or `983·5`, even allowing arbitrary redistribution of that product, arbitrary winding and no symmetry. For every lower `j=3,7,…,23` with `jq>p`, try `t|gcd(D,(p+j)/4)` and apply (4) at `u=t,v=D/t,s=(p+j)/(4t)`. Before even testing membership in K the intersection with `(0,1)` leaves only two possibilities:

|q|j|t|open γ interval contained in|
|---:|---:|---:|---|
|15339|19|5|`(1/3,1/2)`|
|19659|19|5|`(5/7,3/4)`|

Both are gaps of K: the latter is `φ_1²` of the former. These exact rational inequalities are replayed in the script.

**A working change.** Apply (5) with `q=15339`. It gives `j=19,g=5`; refit the B power to 612, *not* `3835/5=767`. On this product change to the second of the following actual threes:

    (5,612,3,4,1,112,11599),    (35,162,3,1,34,4,1657).

Now `q=22679` gives `j=11,g=3`; one refit is `(3,1762,1,8,1,110,19331)`. This pays I at 11 since `3+13p≡0`. No higher-cost word is needed for these substitutions. This is an existence example, not a selection theorem for the intermediate refactorization.

**A decisive failure of keeping cost in (5).** At `704449, e=575`, the only three is `(408,1,377,1,2,3,432)`. The two rounded offsets are **435 and 139**. Neither has a three, even discarding the divisor t entirely. All three rows fail both tests (2) with the full divisor set. Thus the theorem's active symmetric odd starts really can cost at least five at **both** destinations. There is no claim against other roundings: at `143=139+4`, `1+6291≡0` works for II.

## 4. A single isolated minimum even with interior turns

Take `p=285121`, `F=(231,4,2,4,1,1,309)`, `e=395`. The product at 395 fails both tests (2). The script proves all of the following for this particular F.

* Up to reversal **no different symmetric return of any positive cost ≤3** keeps M, either adjacent product at either end, or even a single projected turn label from either tape in either role. For turns we allow sign and centered inverse `x↦1/(4x)` as in [SWITCH](../z121/SWITCH.md) §5. Besides the threes in the table there are 419 twos and no ones. There is also no different three at the same reduced midpoint, even sorting diagonals and forgetting the sign of z. The triple of magnitudes is `(499,236,683)` by reducing `−diag(p,1) F` as in [HALF](../z123/HALF.md) §1 (negating the off-diagonal alone in the computation gives the same sorted magnitudes). This last assertion does **not** grant dyadic mates for free.
* Even leaving the symmetric sector at the last step, **none of the three denominators of any ordinary ES solution** is a multiple of any of the twelve positive turn coordinates

      231,309,21141,21143,22376,22377,40419,40423,51343,51347,92577,92578.

  Thus no one-turn pair keeps such an exterior exponent (it would divide the first denominator), and no private I gap of SWITCH §2 keeps such a coordinate (the gap product divides the p-multiple). In fact for **every** TILT rectangle label `l≡3 (4)` of this word all three pivots of [ESCAPE](../z121/ESCAPE.md) §2 fail: none of `(p+l)/4,p(l+1)/4,p(pl+1)/4` occurs as a denominator. This tests the labels themselves, **not** their proper divisors.
* On every pair of formal prefixes the [ORBIT](../z123/ORBIT.md) §1 fold test, including redistribution, passes just on the 553 complementary cuts with ratio one and both gcds one, rebuilding F. No [SEAM](../z123/SEAM.md) §1 equality `|a+d|=|b−c|` occurs. These tests are as in [PATCH](../z124/PATCH.md) §4; they do not range over cuts on a different word.

**Details of the finite exclusions.** At a turn read both absolute centered coordinates from the bottom row `[c:d]` of a normalized prefix: `c/(2d),d/(2c)` modulo p, equivalently update one by a full power and invert to recover the other. The code checks both lists. For all ES triples take the least denominator `p/4<x≤3p/4`, `l=4x−p`, and write `(ly−px)(lz−px)=(px)²` with `x≤y≤z`. The first factor is positive and at most px, so since `x<p` it is `a` or `pa` for `a|x²`. Enumerate the actual products of two divisors of x, check integrality and order and verify each identity. This gives 99 unordered triples. For folds the code tests all `553²` prefix pairs by the relative chart `(J G J)⁻¹ diag(p,1) F` on prefixes, `J=[0,1;1,0]`, and the two squares of exponent gcds from ORBIT (2).

**Escape by (5)** despite these exclusions: `q=3695` gives `j=79,g=4`. Use `(2,453,4,2,2,7,35650)` in reverse, giving `q=998199` and `j=3` with shared divisor 7. There is a three with ends `7,10183`. At 3 one has `119+1≡0`. Going to a divisor of the adjacent product and **refitting both powers** was not among the prohibited moves.

## 5. A different bridge: asymmetric cost two from symmetric cost three

The previous locked word and the `231961` component each admit a bridge keeping **both initial powers** and changing M between the two ends of an **asymmetric two**. Here is a compact test using just one new divisor class after choosing a pair of interior indices. It is the balanced 5+5 run special case of TILT §1, not the assertion that such a bridge always exists.

Keep `u,s`, choose or change `v,y`, and define (1), requiring `e,a,d,R>0, e<p`. For positive i,k put

    A=kR−a,   B=iR−d,   Δ=ia+kd−ikR,   j=e−4Δ,   N=M−Δ.            (8)

Require `A,B>0`, `1≤Δ≤(e−3)/4`. Then a 5+5 return with initial runs `(u,v),(s,y)`, third powers `i,k` and smaller final product N exists iff

    some z | N satisfies    z ≡ −A mod j.                          (9)

Indeed `4AB=p+jR`. Put `w=N/z`; then `B≡−w mod j` since `4N=p+j` and `p∤j` imply `A,z` are units modulo j. The full lists are

    (u,v,i,(A+z)/j,w),      (s,y,k,(B+w)/j,z).

Multiplication or TILT (3) at `(2,2)` proves the assertion: the two inward neighbors on the initial side are `2d,2a`, on the terminal side `2B,2A`. Conversely these neighbors and the central digits force (8) and (9). In particular **`R<a+d` is necessary** since `Δ/(ik)=a/k+d/i−R`. This excludes taking both second runs arbitrarily large on a fixed start. With `v,y` fixed, every strict decrease needs `⌊a/R⌋+1 ≤ k`, `⌊d/R⌋+1 ≤ i` and `i<kd/(kR−a)`, `k<ia/(iR−d)`. The last two bounds decrease in k and i respectively, so evaluating at the first allowable integers gives a finite box.

For a strict drop the Δ bounds above are essential. The join formula itself also works at `Δ≤0` with `0<j<p`, but do not drop the unit guard in (9). In the Opus example `p=101`, `(u,v,i)=(1,4,3)`, `(s,y,k)=(27,11,7)`, `Δ=−74`, `N=z=101`, (9) holds but `(B+w)/j=12/303` is not integral (truncated quotient zero).

Two bridges (direct matrix checks):

|p|`(a,d,R)`|f|g|new j|
|---:|---|---|---|---:|
|231961|`16,3640,37`|`59,37,106,19,19331`|`983,137,6,1783,3`|11|
|285121|`86,1349,453`|`231,1,3,2427,599`|`309,4,16,203,119`|3|

The first exits by I as in §3. The second keeps the two new starts `119,599` on the final II pair `(119,23960,1),(599,40,71281)`. These are actual changes on the way `3→2→exit`, not two triple deletions on the old words.

**Limit.** At `88729`, `F=(141,1,1,1,9,1,158)` is the only symmetric three on its failed product, `e=383`. Keeping either end forces the other by the slope inequality. For (8) only `v=y=1` can have `R<a+d`: there `a=225,d=242,R=337`; increasing either power once already violates it and `R−a−d` is increasing in both. The only possible `(k,i)` are `(1,2),(2,1)` by (8), giving `j=311,243`, respectively. Neither passes (9). In fact **no** cost-two pair starts there, even unbalanced and without requiring a product drop. To replay this stronger exclusion `two_at` takes all four-step arms as in §3 **without** the middle mirror bound, and joins to all reversed four-step arms by the two neighbor congruences and parity of TILT (3). Both orientations of the second arm are tried and when a tape is empty on the first arm its initial power is checked after joining. Completeness follows by cutting the small-label shuffle after four steps. This does not exclude other starting pairs at this prime.

**R1 gap / next test.** Neither offset contraction to 3 or 7 nor arbitrarily many high-cost starts implies (2). Both rows already miss simultaneously at `231961`. For a cost-sensitive attempt, keep the full minimum family rather than prescribing one member. On the branch `e≥11` try **all** `t|D` and round to `N_t=t(⌊pD/(qt)⌋+1)` instead of just N, asking for a refit on the smaller product at no higher cost or a type change. There is a strict arithmetic drop whenever `4t≤e/2` on the side in (6); there is no general activation claim for these extra roundings. At `704449, D=1296`, `t=4` gives just the successful 143, escaping the two simultaneous failures. A positive argument must also handle a family trapped at 3 and 7, e.g. by **raising** the offset on an asymmetric (8) with `Δ<0, 0<j<p` and then reducing the winding. I have no such selection argument at the global odd minimum. None of the tested primes has unrestricted odd minimum three.

## 6. R2: a terminal approach can change the global cost

Take a prime `p≡1 (24), p≥97` and suppose (2) fails for **both** types on a row `e=3` or 7. We allow both rows to fail. Write `M=(p+e)/4`. This section concerns MIN's A approach (odd-depth label **2**), not a specified Fricke midpoint. We give the exchange argument explicitly; compare [MIN](MIN.md) §§2–3,7 at `f4a824c28` and [CORE](CORE.md) §§1–3 at `7490ccd99`. Depth counts switches, not runs including a free final digit. A terminal approach here means a **depth-five** positive prefix pair with `E₁₁=e, E_ij=2` at its tip. At first this is just algebraic, not guaranteed to occur at minimum winding.

**Terminal test.** This classifies only depth-five label-2 arms with `E₁₁` a failed 3 or 7, not all depth-five A states. Up to exchange, all such approaches that can occur on a return are among the following; every entry on the list works as a replacement if there is any depth-five 2 to replace. Take

    R ≡ 1 mod 4,    R>1,    p∤R,    J=eR,    X=(p+J)/4,
    d | X,          d ≡ −1 mod R,     u | M,     u ≡ −d mod e.        (10)

Put `a=X/d, s=M/u, W=(d+1)/R`. The two prescriptions, in undoubled powers, and the full tip data are

    F=(u,(s+a)/e,W),      G=(s,(u+d)/e),
    (E₃₂; E₂₂,E₃₁,E₂₁)=(2; R,L,2a),       L=4aW−e,    RL=p+4a.       (11)

In particular the tip data do not depend on **which** compatible u is used. At 3 all `u|M` are `1 mod 3`, since otherwise (2) pays. At 7 all are `1,2,3,4 mod 7`: 6 pays II and 5 pays I since `M/u+p≡0`. Thus `a,d≥2` at 3 and `a,d≥3` at 7. The test is finite even arithmetically: `p=RL−4a=4a(RW−1)−eR≥(4a−e)R−4a`.

To prove completeness orient the lengths odd, even. Both tapes have started. In shape `1+4` the second g switch gives `E₁₂=2d`, `d=ey−u` positive. The same divisor restrictions give the stated lower bound on d. The last two g powers are positive, so `E₁₄≥3 E₁₂−2e≥4`, impossible. In shape `3+2` apply (1): `4ad=p+eR`, and the third f power W gives `RW−d=1`. The case `R=1` would have `d|M` and `d+u≡0 mod e`; no-wrap excludes `p|R` on a return. Conversely (10) gives `a≡−s mod e` by `4ad≡4us`, so (11) consists of integers. Substitution proves the tip formula and positivity (or use the decreasing prefix ratios in TILT §1). In particular, if `e=3` and `R≡9 mod 12`, the single condition **`X` has a divisor `−1 mod R`** suffices for (10) at **every** u.

**Global exchange.** Let r be the unrestricted least odd winding and suppose `r>1` (no Type II; not instantiated at any §8 prime). By the coincidence remark of [TILT §1](../z124/TILT.md), replacing a prefix by one with matching state and depth smaller by a positive multiple of eight is impossible. Even **without** (10), this bars interior 2's at depths `1 mod 8` from either end (depth at least 9), in particular at depth 3 by reversal. If even one entry of (10) exists, **every** interior occurrence of label 2 on **every** odd minimum is at depth 5 or `4r−5`. At either depth, viewing it from the near end, every entry (10) from either failed row can be inserted without increasing winding. In particular a middle `2` at depth `2r−1` or `2r+1` then forces `r=3`. This is a cost restriction, not a lower bound on the number of minimum words.

Indeed at an odd depth orient the f length odd. At depth `4k+1`, the two inward neighbors are automatically `1 mod 4`. Every actual label at depth `4k` has this residue: even-length continuants are alternating signs mod 4 and odd-length ones are even, so for even/even indices the leading product is 1 and the correction 0, and for odd/odd indices the leading product is 0 and the subtracted term is `−p mod 4`. For a virtual neighbor at the boundary use the determinant and even diagonal neighbor at the label 2. Thus the residues mod twice the label agree with those of the one-step arm `(1),()` and with (11). The replacement works against the **unchanged** reversed complement by TILT (3): the central digits are sums of opposite neighbors divided by 2, positive even. If k is positive even, the one-step replacement saves k winding units, still odd. Only if k is odd and `k≥3` do we need (10): the five-step replacement saves `k−1`, again impossible. At depths `3 mod 4` use reversal. By interior here we exclude depths `1,4r−1` as well as the endpoints. This proof applies at any cut, even off a minimizing shuffle. No positive-cost padding is used.

**Forcing a three without assuming a middle.** If moreover some `t≡5 mod 8` divides `p+1` or `p+16`, (10) gives an actual three, hence `r≤3`. In MIN's notation this supplies the A side of `A—D` without K4. For the D side take `l=(t+3)/8` and the following prefixes (first row for `p+1`, second for `p+16`):

    (2(p+1)/t),            (l,1,1,1),
    ((p(3l−1)+2)/t),       (1,1,1,l).

The second numerator times 8 is `3pt+p+16`. In both cases the full g continuant is `8l−3=t`. For `p+1` the tip is `4(p+1)−4p=4`, with neighbors `t,(p+1)/t+3`. For `p+16` the tip is `2(p(3l−1)+2)−p(6l−2)=4`, with neighbors `t,(p+16)/t`. All these neighbors are `5 mod 8`. From (11) take two f switches with powers `(R+3)/4,1`, through 3 to 4, leaving neighbors both `3 mod 8` by the determinant. Join to the reversed D arm. In fact **any** depth-five label-2 arm has the same neighbor residues mod 4 and works with this splice (use its f neighbor in place of R). Thus at a hypothetical `r>3` with such a t there can be no depth-five label-2 arm, not just none from (10).

**Middle half-sum at fixed winding.** Among all winding-three joins with two depth-five arms, minimize the sum of their tip labels divided by two. The construction gives `1+2=3`. If `p+4` has no divisor `3 mod 4`, the only lower sum, 2, is impossible: both labels would be 2, requiring an intervening `3 mod 4` divisor of 2 or `p+4` by TILT (7). This does **not** assert `r=3`.

## 7. R2: raise the offset, then spend the defect on actual divisors

Use (10) and (11), whether or not a minimum is known. The raised product is `X=ad`, not the original starts product. Set

    h = −d mod J,    H₀ = ⟨h⟩ in U(J)=(ℤ/J)ˣ,     m=ord_J(h).

These are units by `p∤J` and `4ad=p+J`. We have `h≡1 mod R, h≡u mod e`. Here J is an arithmetic row, not necessarily a TILT offset: even if `J>p`, `gcd(J,pX)=1` and the denominators in (2) still give an ES split on a hit.

* If `h=1`, **II at J** via `1+d`. In fact here is the nonmonotone bridge (8) preserving all five switches of (11). Set `i=W, k=(J+L)/4`, so `B=1, 4A=p+JR, j=J`, and `Δ=(e−J)/4<0`. Because `e|W`, also `e|k`. The lists are

      (u,(s+a)/e,W,k/e,d),      (s,(u+d)/e,k,W/e,a).

  They have cost two. Indeed `z=a` in (9), and `J≤d+1≤X+1` ensures `J<p`. These lists extend (11) without needing a preceding three. Since the arithmetic already pays II at J, this case cannot occur at a prime with `r>1`.
* Otherwise, if `e|R` then `m=e` (the kernel of reduction modulo R has order e). If `e∤R`, `m=ord_e(u)`. Thus at a failed row 3, **every** approach with `h≠1` has `3|R` and `m=3`; at a failed row 7 with `h≠1` the possibilities are `3,6,7`. For `e=3`, the 3-part lost by just multiplying the two congruences for `d+1` is exactly one factor of 3, not an arbitrary index.

**Cycle exit.** Suppose `m=3`. Work in `V=U(J)/H₀` and let n be the order of the image of p. If

    pⁿ ≠ 1 mod J,    and the images of the divisors of a contain
    one full orbit of multiplication by p in V,                       (12)

then **I at J**. For the failed row 3, V is just `U(R)`; one tests whether the order of p triples on lifting to `3R`. For example at `R=9`, `p≡4,7 mod 9`, the order rises from 3 to 9, so it suffices to have divisors of a in classes `1,4,7 mod 9`.

Indeed choose actual representatives `b_i|a` in cyclic order. Each `p b_i/b_{i+1}` lies in `H₀`; their product is `pⁿ`, so one is h or its inverse. This gives respectively `p b_i+d b_{i+1}≡0` or `p d b_i+b_{i+1}≡0 mod J`. Both entries alongside the multipliers are divisors of X. Only **one copy of p** is used in the payment. No assumption about simultaneous products of the `b_i` was needed. Similarly a cycle of multiplication by `c|a` using divisors of `a/c`, with its order increasing, gives II. The group in (12) is a test on actual inventory, not permission to spend generated elements.

**A multiplicity criterion without choosing an orbit.** For `m>1` count, with multiplicity, the prime factors q of `pa` for which `h∈⟨q mod J⟩`. If the count is at least

    ⌊m/2⌋ φ(J)/m,                                                    (13)

then (2) pays at J. Either type is allowed. At 3 this threshold is `φ(R)` if not already paid; in particular for `R=9` **six prime factors of `pa` other than `1 mod 27` suffice**. Here `−1` pays directly and every remaining nonidentity class generates a subgroup containing the order-three kernel, since `U(27)` is cyclic of order 18.

To prove (13), let S be the residues of the divisors of `pa`. On a miss `S∩hS=∅`: a ratio h would be an opposition after multiplying one entry by d, giving two actual divisors of `pX` and hence (2) after cancelling any common p. Thus in each h-cycle of size m at most `⌊m/2⌋` entries occur. Build S from `{1}` one prime at a time by `T↦T∪qT`. Equality on a counted step would make T invariant under h, impossible. Each counted step therefore **strictly** grows the paid set. This proves the bound, including repetitions, without identifying a generated subgroup with a divisor set. It is a weak sufficient test, not a supply mechanism: the threshold is of order `φ(R)` prime factors, while `Ω(pa)≤log₂(pa)`. No instance of (13) is exhibited; the threshold was never reached in the Opus C and D sweeps below 40000 and 30000 respectively.

## 8. R2: simultaneous failures and the unresolved selection

[Replay](../../scripts/z126_stars_lifts.py): `(ulimit -v 680000; timeout 12 uv run --offline --no-project python -B scripts/z126_stars_lifts.py)`. All four primes miss **both** types at **both** 3 and 7. At each `p+4` has no `3 mod 4` divisor; the last column supplies D as in §6 (`+16` unless marked). The script joins (11) for every compatible u, checks the full matrix identities, and checks both tests at the indicated raised misses using all divisors.

|p|e|R|a|d|J|t|
|---:|---:|---:|---:|---:|---:|---:|
|231961|3|53|5|11606|159|229|
|1047649|3|9|15407|17|27|5|
|3302569|7|5|4149|199|35|5|
|2521|3|33|5|131|99|13 (`+1`)|
|2521|7|77|5|153|539|13 (`+1`)|

* At 231961 one gets the §7 two `(1,19332,219,378,11606),(57991,3869,1134,73,5)` and `159|11607`. This escapes directly **from** the failed 3 approach, not the e=27 arm of §3.
* At 1047649 the four starts have `u=1,43,6091,261913`. The cycle uses `1,31,7` dividing a. Here `p³≡10 mod 27` and `27|1+119p`. At 3302569 the starts have `u=4,412822`, `h=11 mod 35`, and the cycle uses `1,9` since `p≡4 mod 35` and `p²≡16`. Now `35|9+199p`. **Neither** raised row pays II, so both cycles really change type.
* At 2521 neither raised row pays either type, despite the exact-cost middle minimum and even the shared a. This does not exclude other choices of a or the CORE §3 inverse exit. All four primes have unrestricted odd minimum **one**, verified independently of minimizing at three by II at `39,11,11,23` respectively.

**Gap.** The rounding estimate for multiples `N_t` in §5 does not by itself control the five-switch price: with a fixed adjacent product D and refitted starts `u=t, s=N_t/t`, the new `(2,1)` half-label is `(qN_t−pD)/t`, which need not be the old a. If the rounded destination is a failed terminal row, a five-switch approach back to 2 still needs the divisibilities in (10) at the new data. The exchange in §6 uses only the *final* oriented state; no simultaneous optimum across words is assumed. The unresolved supply is a terminal approach (or another way to reach 2 cheaply), **and** enough cofactor freedom there to lift the missing factor or change type. In particular an odd minimum could avoid all interior 2's. Neither the global exchange nor unrestricted high-cost activation forces (12) or (13) at a prescribed prime.
