# SHARE — a common unpaid prime across short direct levels

## §0

Result: For fixed `0<ε<.01` and each sufficiently large prime `p≡1 (8)`, choose one type `P=P(p,ε)` before Y and W. In each dyad `Y<W≤2Y`, `p^.35≤Y≤p^.4`, all but `O_ε(Y/log³p)` primes W support, for **each** `σ=±1`, `≫_ε log³p` different direct levels `k≤p^(θ+ε)` with a funded `Ga`, the exact root `aW`, and `(−k/W)=σ`.

Label: PROVED relative to Burgess and Mertens (nonresidue mass as in [LEAST §§1–2](../z127/LEAST.md)), Brun–Titchmarsh (BT), Bombieri–Vinogradov (BV), PNT and quadratic reciprocity including Jacobi symbols. No GRH; ineffective (BV with arbitrary log saving via Siegel–Walfisz), no numerical onset. The mean-square argument is in an auxiliary integer, not in p.

Scope: A one-prime debt, not cap one or ES. Only `σ=(p/W)` could pay, and even then at most one `k<W` can satisfy `W|p+k` per W. At most `2p^(θ+ε)` primes W anywhere in the band could pay, so **all could be exceptional** (§6); no assertion that they actually are. No prescribed type. We keep the hard-prime restriction `p≡1 (8)`: the reciprocity identities use `p≡1 (4)`, but the odd-prime selection uses `χ(2)=1` (§2). No external priority claim.

Review: Cross-lab Claude Opus [A](../../data/z128/xreview/REVIEW_SHARE_OPUS.md) `aa62ba303`, [B](../../data/z128/xreview/REVIEW_SHARE_OPUSB.md) `de376274f`, [C](../../data/z128/xreview/REVIEW_SHARE_OPUSC.md) `d5828b700`, all ACCEPT-WITH-FIXES at `1606cfa22`. All checked §§0–6 by hand, B concentrating on §§3–5. Toy replays: A 28,713 §1 identity/sign/coordinate cases (91 hits); B 1,224 identity/coordinate cases (no hits), 247 sign pairs and 40 half-splits; C 9,546 Jacobi cases, 1,811 root counts/half-splits, 1,793 denominator checks and 852 in-regime compact-coordinate checks (positive exit by hand only). Not numerical tests of the asymptotics, reproofs of analytic inputs, priority checks or audits of later edits. Fixes applied below; the scope remains `1 mod 8` for the reason above.

Triage: NULL for STATUS (positive partial step only).

STATUS delta: none

|Screen|Where it enters|
|---|---|
|F1 odd squares|The negative-prime supply fails. In II the unit rows require `χ_p(Gk)=−1`; in I they require `χ_p(G)=−1`. These signs cannot come from a square Jacobi denominator. No exclusion of scaled solutions.|
|F2 numerator eight|The **debt supply** is numerator-blind here. With `8Ga∣p+k` and `k∣P+8G(aW)²`, use local split signs `(−2PG/w)` instead of `(−PG/w)` (including at q). The global product is unchanged since `k≡7 (8)` gives `(2/k)=1`; the sign toggle still works. This supplies no integral payment and implies nothing at 131 or 241.|
|F3 composite zeros|The input character, nonresidue bound and unit tests use prime p. No Type II conclusion at 4545.|
|F4 restricted primes|No assertion of a hit at 409, 2521 or 3361 or of any restricted line. The proof does not start with a solution at p or with a smaller-input oracle.|

## 1. Statement and the two payments

Write `L=log p`, `θ=1/(4√e)` (Euler's e), and take `0<ε<.01`, `p≡1 (8)` prime. There is a choice of `P=1` (I) or `P=p` (II), depending on p and ε but **not** on W, as follows. For each `p^.35≤Y≤p^.4`, all but `Oε(Y/L³)` primes `Y<W≤2Y` have for **each** sign `σ=±1` at least `cε L³` different integers k with

    k≡3 (4),   p^c ≤ k ≤ p^(θ+ε),   (−k/W)=σ,
    x=(p+k)/4=Ga C,    G odd squarefree,   p^c≤G,a≤p^.006,
    k | P+4G(aW)².                                                (1)

Here c and `cε` are positive constants depending only on ε. The pairs `G,a` may vary with the level. This gives many **distinct digits** `−k mod W`, since `k<W`. For each p, ε and Y the exceptional set is the union of the exceptions for the two signs; by PNT its fraction among the primes in that dyad is `O_ε(1/L²)`.

Both tests are at the **direct** denominator x, not the inverse `(1+pk)/4`. Put `u=aW`, `v=C/W`. The following are the exact last two denominators:

|P|y|z|
|---|---|---|
|p (II)|`p(x+G u²)/k`|`p(x+G v²)/k`|
|1 (I)|`p(x+pG u²)/k`|`(px+G v²)/k`|

In each row `x=Guv` gives `1/y+1/z=k/(px)`. In II (1) gives `x+Gu²=0 mod k`; in I it gives `x+pG u²=0 mod k`. Hence y is integral and so is `W² z`, by `x²=G²u²v²` and coprimality with k (or multiply the expression for z by `G u²`). In **both** rows the exact exit is

    W | C   ⟺   W | p+k   ⟺   p≡−k (W).                           (2)

Indeed `W>4Ga`, `W>k` and `W<p`, so `W∤4Gakp`. If W divides C then v is integral; otherwise `W²z` is a unit at W and so are both x and y. These misses have reduced denominator exactly `W²` in z and are **not** packets with `rad W|y`. At payment the other two slots are both multiples of p in II, exactly y in I. Payment requires `(−k/W)=(p/W)`; this sign alone is not sufficient.

These are actual root lifts, **not** a count of canonical minima. The additional compact coordinates in this paragraph use the conventions of [REMDESC §1](../z116/REMDESC.md). For example in II `u>k`, `G u²=o(p)`. The usual floor `j=⌊(x/G+u²)/(ku)⌋`, `V=jk−u`, `e=(x/G−uV)/k` gives `0≤e<u<V`, `e=0` iff (2), and `a|e` since `a|x/G` and `(k,a)=1`. In I, **k is the secondary label** in [REMDESC §17](../z116/REMDESC.md): set `t=(1+4Gu²)/k≡3 (4)`, `j=⌊x/(G u)⌋`, `e=x/G−ju`, `V=jt−u`. Then `4G(uV+t e)=pt+1`, `0≤e<u<V` (use `Gu=o(p)` and `k=o(p)`), again `a|e`, `e=0` iff (2). We do not charge the size of t as if it were the direct k. In either case `Ga|x` is an actual payment, not a subgroup or scalar test.

**Comparison.** [BANK §8](../z127/BANK.md) supplies many G at one short level but not the last divisibility. Here the common object is the **unpaid** prime, with no primorial requirement on x. [LIULIFT A](../z120/LIULIFT.md) supplies both signs at a shared prime in I for each small eligible gcd (a set which may be empty); we vary G on power scales and also use II to get a nonempty full `log³`-order supply at every large p. We adapt its private-prime idea. The new conditioning below keeps even the small common part of the moduli: its roots are counted by varying the actually funded a, not by treating different levels as independent. There is no prescribed-gcd conclusion here. Our W band is tied to p, and our `O_ε(Y/L³)` exception bound is weaker than LIULIFT A's arbitrary fixed log-power saving in its range.

## 2. Scales and choosing the side

Use `χ(n)=(n/p)` and put `κ=ε/100`. Since `χ(2)=1`, every negative prime used below is odd. Negative primes `q≤p^(θ+ε/4)` have reciprocal mass `≥c₀(ε)>0` for large p. Indeed choose `ξ>0` with `1<(1/4+ξ)/(θ+ε/4)<√e`. Through `p^(1/4+ξ)` Burgess gives negative proportion `1/2+o(1)`. Deleting integers with a prime factor exceeding the q cutoff costs proportion at most the log of the displayed ratio plus `o(1)` by Mertens; count multiples of the remaining negative primes.

Fix a sufficiently small constant η depending on ε. If negative primes through `p^κ` have reciprocal mass `≥η`, use **I**. Otherwise use **II** and a set of primes q with

    p^κ<q≤p^(θ+ε/4),   χ(q)=−1,   (b₀/q)=−1,   ∑_q 1/q ≫ε 1         (3)

for one bounded odd prime `b₀` with `χ(b₀)=1`. Indeed first take `η<c₀/2`. As in LEAST §2, primes above `p^κ` at which all odd primes through B are squares occupy fraction `2^{−(π(B)−1)}` of the reduced classes modulo four times their product, by reciprocity. BT and dyadic summation cost `Oε(2^{−(π(B)−1)})` in reciprocal mass for fixed B. Choose B large and require `η<1/B`. In II no odd prime through `B≤p^κ` can be negative, since it alone would contribute at least `1/B` to the small negative mass. Thus pigeonholing gives `b₀≤B` with `χ(b₀)=1`, and the lower bound in (3) does not deteriorate as η is decreased further.

Use the following powers (r will be prime). In I take `q=1` as a dummy, with mass one.

|side|b|s|range of r|
|---|---|---|---|
|I|`.003`|`.04`|`p^s<r≤p^(2s)`|
|II|`κ/200`|`κ/4`|`p^s<r≤p^(2s)`|

Write `A=p^b`, `D=A^(ρ/100)` with a small absolute `ρ>0` fixed below. Use `A^ρ≤G≤A²`, `A≤a≤A²`, odd squarefree `d≤D` with `d≡1 (4)`, and

    Q=qr,     k=d Q,       r≡−p/(dq) mod 4Ga.                       (4)

Only unit classes are used: `(d,G)=1` follows from the split condition in §3, `(d,a)=1` is imposed, and in II q exceeds G and a. Thus `4Ga | p+k`, `Q≡3 (4)`, `4A⁴<p^(.4s)`, `G a²≤A⁶<r`, `r<q` in II, and `k≤p^(θ+ε/2)` in both. The ranges make q and r private **positions**, not necessarily distinct across rows.

## 3. Letters and the small common part

For each q use a set of odd squarefree G in range with

    I:   χ(G)=−1;
    II:  χ(G)=+1,  (−pG/q)=1.

In each case we can keep `∑_G 1/G ≫ L`, uniformly in q. Here and below constants may depend on ε (and in I on η); **in II** the implicit constants for this and the following supply estimates can be taken independent of η for `0<η<min(1,c₀/2,1/B)`.

To see this in I, select a subset of the negative primes through `p^κ` with reciprocal mass between η and `η+1`. Take `G=l g` with l in that subset and g squarefree odd, avoiding the subset, `χ(g)=+1`, `A^ρ≤g≤A`. The products are distinct, and `κ<b`. In II take g as before avoiding just `b₀`, and use g or `b₀g` to meet the sign at q. In both cases the harmonic mass of the g's is `≫log A`: form the Euler product of `1+1/w` over allowed odd primes `w≤A^.01`. It is `≫log A` with an absolute constant by Mertens (the odd-prime exclusions have reciprocal mass `≤η+1≤2`), so ρ can be absolute. The positive sign has at least half the weight by the nonnegative signed product. The log-size expectation is `≤(.01+o(1))log A`, so the tail above A is harmless. Below `A^ρ` the mass is at most `ρ log A+O(1)`; take ρ sufficiently small.

We can also restrict to good G, defined independently of q by

    |∑_{3≤w≤D} (−P G/w)/w| + ∑_{w|G} 1/w ≤ M,                     (5)

with primes w and Legendre symbols. For the nonnegative moment bounds drop the odd and squarefree restrictions before taking complete character means. On each dyad of integers `G≈X≥A^ρ/2` the first sum before absolute values has bounded second moment: the diagonal is bounded by `∑1/w²` and an off-diagonal pair has zero complete mean modulo the product, costing in total `O(D²/X)` after the weights. The second sum has bounded first moment by counting multiples. Thus the discarded harmonic weight is `O((log A)/M)`; in I choose M sufficiently large in terms of η, and allow the constants in (6) and (8) to depend on η. In II choose M independently of η. In upper bounds we can enlarge the G-set to **all** good odd squarefree G in range.

For each good G allow d as above supported on primes w with `(−P G/w)=1`, and in II also `χ(w)=1`. Write `R(d)=2^{ω(d)}`. Uniformly

    ∑_d R(d)/d ≍ L.                                               (6)

Indeed `2·1[(−PG/w)=1]=1+(−PG/w)−1[w|G]` for odd `w≤D`; (5) and Mertens give the product of `1+2/w` on split primes of order `log D`. The extra exclusions in II cost a bounded factor since `D<p^κ` and their reciprocal mass is below `η<1`. Restricting to `w≤D^.05` costs a bounded factor by Mertens again. The `1 mod 4` part of this restricted product has at least half the weight (the twisted product is positive), and the log-size expectation is `≤(.1+o(1))log D`; removing the tail above D proves (6).

In II require `χ(r)=1`; its cost will be established in §4. Now the only tests on `(G,a,d,q,r)` are the ranges and choices above, `(a,d)=1` and (4). In particular these indices are fixed **before** W. Every prime of k splits for `−PG`: this is imposed at d and at q in II. Since `k≡−p mod 4G`, reciprocity gives `(G/k)=(G/p)` and

    (−P G/k)=−(P/k)χ(G)=1

in I by the G sign, in II by `χ(d q r)=−1`. This gives the last sign at r. Thus the root test in (1) has exactly `2^{ω(k)}` classes modulo k. Among the `2^{ω(Q)}` choices at Q, exactly half give each `(W/Q)` by negating W, since `Q≡3 (4)`.

## 4. A uniform conditional mean, even at prescribed small residues

For an integer W let `E_i(W)` be the indicator of `d|P+4G a²W²` on index i above. The conditional mean of its full test including `(W/k)=σ`, when keeping W modulo d but sampling it uniformly at Q, is

    μ_i(W)=E_i(W)·2^{ω(Q)−1}/Q.                                   (7)

We claim

    ∑_i μ_i(W) ≪ L³   for all integers W,
    ∑_i μ_i(W) ≫ L³   whenever W is prime >D.                      (8)

The second assertion also holds for integers coprime to all the allowed d's. This is a calculation of the function (7), not a sampling assumption on a given W.

For fixed G,d and W coprime to d, there are `R(d)` unit classes of a modulo d meeting `E_i=1`. For nonunits W there are none. In the unit case

    ∑_{A≤a≤A², E_i=1} 1/a ≍ L R(d)/d,
    ∑_{A≤a≤A², E_i=1} 1/φ(a) ≪ L R(d)/d.                          (9)

Use `d≪A^.01` for the first bound. For the second, on each dyad `a≈Z` expand `a/φ(a)=∑_{f|a} μ²(f)/φ(f)`, where μ here is Möbius. Only `(f,d)=1` occur, giving cost `≪ R(d)∑_{f≤2Z}(1/(df)+1/Z)/φ(f) ≪ R(d)/d` by the elementary totient sums. The unrestricted upper bound in (8) follows from BT on r in (4), giving reciprocal mass `≪1/φ(4Ga)` (dyadic summation), then `1/φ(4Ga)≤1/(φ(G)φ(a))`, (9), (6), `∑_{G≤A²}1/φ(G)≪L`, and bounded q mass.

For the lower bound first ignore the r sign in II. Apart from bad moduli `m=4Ga` of reciprocal mass `≪_J L^{−J}` for every fixed J, **every** reduced class has r reciprocal mass `≥(log 2)/(2φ(m))`. This follows by BV with maximal endpoint on dyads and partial summation, since `m≤4A⁴<p^(.4s)`; the integral of `1/(z log z)` over the r band is `log 2`. We can omit the bad moduli uniformly in W. Indeed put

    B_{G,a}(W)=#{d≤D odd squarefree : d|P+4G a²W²}.

Then `∑_{G,a} B_{G,a}(W)²/(Ga) ≪ L^{O(1)}`. For the two d's in the square, their lcm m′ is `≤D²` and admits at most `2^{ω(m′)}` classes of a, since a root already forces `GW` to be a unit there. Sum over a as in (9), then use `∏_{w≤D}(1+6/w)≪L^6` and the G harmonic sum. Also `∑_{4Ga bad}1/(Ga)≪∑_{m bad}τ(m)/m ≪_J L^{−J}` for every J by Cauchy, BV with larger exponent and the elementary divisor second moment. Another Cauchy bounds the omitted `∑ B_{G,a}(W)/(Ga)` by an arbitrary negative log power. Hence (9), (6) and the harmonic lower bounds for G and q yield `≫L³`.

**Deleting r in II.** A negative r need not be rare *inside its designated progression*. Instead first fix that r and `G,a,d` with the small test, allowing **all** good G. Then q is in one unit class modulo `4Ga` by (4). BT over its full band costs `≪_ε 1/φ(4Ga)` in reciprocal mass. The upper-bound computation in (8) therefore costs `Oε(η L³)` in total because `r≤p^κ`. All constants in this deletion and the preceding II lower bound are independent of η. Take η sufficiently small now; this proves (8) on both sides.

## 5. From the conditional mean to a common prime

Let `I_i(W)` indicate both the full root test and `(W/k)=σ` at index i (Jacobi), and `F_i=I_i−μ_i`. For primes W, `(W/k)=(−k/W)` by reciprocity. On uniform complete residues modulo `[k_i,k_j]` condition on W modulo `[d_i,d_j]`. By the separation of prime ranges, each `μ_i` is exactly the conditional expectation of `I_i`. Consequently the complete mean of `F_i F_j` is **zero** if `(Q_i,Q_j)=1`, even when the small parts overlap arbitrarily. Otherwise it is at most the complete mean of `I_i I_j`. The diagonal total is `O(L³)` by averaging (8) over a common period (only a finite probability calculation).

A shared large prime demands `G a²=G′ a′²` modulo that prime and hence in the integers, by its size. Squarefreeness gives `G=G′, a=a′`. If all large primes agree then d is fixed by (4) since `d≤D<4Ga`. Thus a distinct pair contributing positively must be in II and share exactly one large prime. Its joint probability is at most `2^{ω([k_i,k_j])}/[k_i,k_j]`. The shared prime costs bounded reciprocal mass; at fixed `G,a`, shared prime and two d's, each of the two other primes costs `≪1/φ(4Ga)` by (4) and BT. Hence all these pairs cost

    ≪ ∑_{G,a} 1/φ(4Ga)² · ∑_{d,d′} 2^{ω([d,d′])}/[d,d′] = o(1),

by `a≥A`, `m/φ(m)≪log(2m)` and the same Euler product as in §4. No distinct pair was counted as independent merely because its levels differ.

On the actual interval `(Y,2Y]`, replacing the sum of each `F_i F_j` by Y times its complete mean costs `p^o(1)` absolutely: expand the product, and each intersection uses at most `2^{ω(k_i)+ω(k_j)}` residue classes modulo the lcm of the moduli actually present, with coefficients bounded by one. There are `≤p^(θ+ε/2+o(1))` indices since k fixes `q,r,d` by the ranges and `Ga|x` has divisor-many choices. Thus `2θ+ε<.35` gives

    ∑_{Y<W≤2Y} |∑_i F_i(W)|² ≪ Y L³.                              (10)

In particular at most `O(Y/L³)` integers have deviation larger than half the lower bound in (8). Restricting to primes and taking both signs gives the claimed multiplicity. For a fixed W a k cannot recur among successful tests: the common r fixes `G a²`, as above. This proves §1.

## 6. Why varying the prime still misses the actual digit

For each prime W from §1, let `C_W` be the set of digits `−k mod W` from the constructed indices passing the root and sign tests with `σ=(p/W)`. Over the full power band `[p^.35,p^.4]`, (10), (8) and Mertens give

    ∑_{W prime} |C_W|/(W−1) ≫ε L³.

For example take disjoint full dyads therein, discarding `O(Y/L³)` primes per dyad; the remaining reciprocal mass is bounded below. These digits are all in the actual quadratic half. For each such k individually, `p s²≡−k (W)` is solvable; the twist digit s depends on k. Changing the input is not the desired payment.

**Sharp gap (elementary).** Despite this total, a CRT inequality based on independent uniform units would be misplaced. Freezing the lists at p, the product of the moduli with `≫L³` such digits has **logarithm** `≫p^.4` (a top dyad suffices for this size bound). By the product formula the fraction of units avoiding these lists over the complete CRT period is at most `exp(−c L³)` using the **whole** band `[p^.35,p^.4]`; one full dyad gives only `exp(−c L²)` by this estimate. Yet **every** integer `1≤n<p^.35−p^(θ+ε)` avoids them: the digits all lie at the very top of their intervals. On the other hand, using only W with product `≤p^B` for fixed B permits `O_B(1)` primes W; even the trivial bound `|C_W|≤p^(θ+ε)` then gives total weight `o(1)`. This is not a finite adaptive tree, nor an assumption of independent digits at one p.

Put `T=p^(θ+ε)`. Over the entire band at most `2⌊T⌋` primes W have `1≤(−p mod W)≤T`: each of `p+1,…,p+⌊T⌋` has at most two prime factors `≥p^.35` since `p+T<p^1.05` eventually. **The entire potentially paying set could fit within the exceptional-set allowance from (10)** in every dyad; this is a size comparison, not a proof of containment. Nor would (10) put a prescribed digit in the list even without exceptions.

**Assessment.** Try funding W first on a new level, then seeking the matching root, without insisting on a rich initial denominator or retaining every paid factor. A single such payment at every sufficiently large hard prime would suffice only for eventual ES; none is proved here.
