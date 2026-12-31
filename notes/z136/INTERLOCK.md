# INTERLOCK — switching a mixed involution to another label

## §0

Result: A common p-free involution `a/b>1` on X and Y at coprime labels gives an ES solution containing both slots even with mixed signs (§1). On a positive lower relative density of soluble primes `p≡1 (840)`, a p-free mixed involution `a/b>1` in a moving budget can pay as the final ratio after multiplication by a reduced positive `m/n` with `mn≤(ab)^.001` only if **`R₊|m+n` or `R₊|n`** (§§2–5). Coprimality with R excludes the second alternative. For actual mixed pairs on both faces at once, §6 gives growing exclusions without that coprimality.

Label: §§1–5 PROVED elementary, also divisor bounds, quadratic reciprocity, Brun–Titchmarsh and fixed-modulus PNT for the obstruction. §6 PROVED rel. cross-reviewed [RADIAL §§1,4–6](../z135/RADIAL.md), including Siegel–Walfisz, Bombieri–Vinogradov, Mertens and the fixed-AP PNT; the new label restriction is audited here at sketch level only. Ineffective in §6; no priority or effective onset claim.

Scope: At prescribed prime p the exit is sufficient, **not supplied**. The obstruction varies p only to disprove uniform method assertions; it tests arbitrary new labels (including Y above p), all prime valuations, not just intact root blocks. §5 also excludes the §1 crossing on these primes, with a partial-cost version for marked ratios, and excludes all disjoint mixed pairs on the static face. It does not exclude other ratios at either label. No assertion for an original ratio using the p-letter, nor a denial of mixed pairs themselves. ES open.

Review: Independent hostile cross-lab Opus [A](../../data/z136/xreview/REVIEW_INTERLOCK_OPUS.md) `67d81fc68` and [B](../../data/z136/xreview/REVIEW_INTERLOCK_OPUSB.md) `5e51d838a`, both ACCEPT-WITH-FIXES on `a572d5c3a`. Both checked §§1–5 by hand, replayed the crossing example, selected symbolic identities and finite Y height tests; A also searched the two descents and B checked the sign veto on ten small primes. In §6 A checked the reduction, restricted label count, monotonicity and final size test; B also checked the RADIAL interface estimate by estimate as a sketch. Neither re-audited RADIAL internals, density asymptotics numerically, effective constants or priority. Both flagged the §1 height error; these fixes have not been separately re-audited.

Triage: BARRIER-SCOPED.

STATUS delta: none.

|Screen|Check|
|---|---|
|F1 odd squares|At an odd square coprime to the label, the Jacobi sign needed for a payment is absent (§5, keeping the input intact); no restriction on scaled solutions.|
|F2 numerator eight|The gap `RS−1` is divided by four; the parity step in §1 uses `4|k`. No transport to 8/131 or 8/241.|
|F3 composite zeros|The input prime is an indivisible budget letter. No assertion at 4545.|
|F4 restricted|No universal ★, López or fixed-field statement at 409,2521,3361. A separate ★ is planted in §5.|

## 1. Exit before counting

Take p prime `1 mod 8`. At a positive label `R≡3 mod 4` use the following slots and budgets, as in [VEER §6](../z134/VEER.md). Require `R<p` except on Y.

|face|N|slot|budget Z|
|---|---|---|---|
|X|`(p+R)/4`|N|`pN`|
|Y|`(pR+1)/4`|`pN`|N|
|static|`(R+1)/4`|`pN`|`pN`|

For a reduced positive ratio `w=a/b` let `B(w)=ab`. The remaining fraction `R/Z` splits at `Z(1+w)/R,Z(1+1/w)/R` when `w≡−1 mod R` and `ab|Z`; call that a payment. An involution here means `w²≡1 mod R` (identity allowed), **mixed** if `w≢±1`. Write `R=R₊R₋` according to the signs of w at the exact prime powers. For `r²≡s²≡−M`, `r/s` and `rs/M` are involutions with opposite signs at every prime power. Both fit if `B(M)B(r)B(s)|Z`. We can also use them separately whenever the reduced ratio fits, allowing overlap.

The Pell flip below is the opposite parity of [ALLOY §1](../z135/ALLOY.md); compare the different common **negative** word test of [BRACE §1](../z135/BRACE.md).

**Crossing theorem.** Suppose `a>b`, `(a,b)=1`, `ab|N_X(R),N_Y(S)` and

    RS | a²−b².                                                     (1)

In particular (1) follows from involutions at two coprime labels. Then `a²−b²=RS`, and **one solution contains both slots**. No sign needs to be global. E.g. `a=4097,b=64,R=111,S=151183` gives `RS=16781313=4033·4161`, with **both** orientations mixed. Take `p=4·50·ab−111=52441489≡289 mod 840` (prime by trial division through 7242).

*Proof.* Write `RS=1+k ab` since `4ab` divides both `p+R` and `pS+1`; `k=4j>0`. Put `a²−b²=t(k ab+ε)` with `ε=1`. For either sign, `t<a/3` since `kab+ε≥3a`. Put `c=a−ktb`, so `ac=b²+εt`. Thus `c≥0` (an integer greater than `−1/3`) and `c<b` since `b²/a≤b−1/2`. If positive, descend to the coprime pair `(b,c)` with `b²−c²=t(kbc−ε)`. At zero `ε=−1,t=b²`, hence `b=t=1` by coprimality. Each flip preserves the two coordinates modulo k up to exchange; at termination one is `k`. Thus `k|ab`. Put `G=(RS−1)/4=j ab`, so `G|(ab)²`. Subtracting the reciprocals of the two slots from `4/p` leaves `G/(N_X(R) N_Y(S))`, a unit fraction. ∎

**A same-face contrast.** On X alone or Y alone one cannot have a mixed w at R and `w≡−1 mod S`, both with `ab|N`. Indeed `R≠S`, `S≤a+b≤2ab` and `R−S=k ab` for `4|k`, so `k≥4`. With `t=(a²−b²)/R` one has `S|kt` by reducing modulo S; put `u=kt/S`. Then

    a²−b²=u S ab + ε(u/k) S²,      S|a+b,                            (2)

initially with `ε=1`. For either sign `a²−b²≥u S ab/2`, so `a>u S b/2`. Set `c=a−u S b`; then `ac=b²+ε(u/k)S²` and `S|c+b`. If `c≥b`, necessarily `ε=1`, and `c²−b²=(u/k)S(S−kbc)` forces `S≥kbc>c+b`, impossible. If `c=0`, `S|b` is impossible. If `c<0`, then `y=−c<2S/(kb)` and `y²−b²=(u/k)S(kby−S)`. If `y>b`, then `S|y−b` contradicts `y<S`; if `y≤b`, then `S≥kby`, contradicting `S|y−b` unless `y=b`, which gives `S=kb²` even. Thus `0<c<b`; replacing `(a,b)` by `(b,c)` preserves (2) with the other sign, impossible by descent.

**Pointwise height check on Y (corrected).** I withdraw the side claim `R≪p²` in `a572d5c3a`: the bound lost a factor in the term `xD²/(yR²)`. Nothing else uses it. Any two oppositely signed involutions w,z there, `B(w),B(z)` individually dividing N, require `R≪p⁴`, even if neither pays. Put `D=4N=pR+1`. The numbers `Dw,D/w,Dz,D/z` are positive multiples of four; write the smaller member in each pair as `x,y` respectively, ordered `x≤y`. Their sum with the two larger members satisfies

    x+y+D²/x+D²/y=4hR²,       h a positive integer.

Indeed at each `q^e∥R`, `x≡σD,y≡−σD` for one sign; `x+D²/x−2σD=(x−σD)²/x` vanishes modulo `q^(2e)` and similarly with the other sign. Thus `x≤D²/R²≪p²`. Unless `R≤2x` (already sufficient), `R/2≤y≤D` by `R|x+y`. Hence `y+D²/y≤D+2D²/R≪p²R`. The positive integer

    4hx−p²=(2pR+1+x²+x(y+D²/y))/R² ≪ p/R+p⁴/R²+p⁴/R ≪ p⁴/R

is at least one, proving the corrected bound. This does not assume disjoint expenditure of w and z, but funding r and s separately need not fund both involutions.

## 2. A near transfer must correct the plus side

**Theorem.** A positive lower proportion within primes `p≡1 (840)` on dyads `(P,2P]` have ★ ([FRONTIER §2.1](../../FRONTIER.md), `4uBC−u−B=p`) and simultaneously the following property (also the exclusions at the end of §5). Take **any** X or Y label R, and a mixed `a/b` as above, `a>b`, `ab|N` (not `pN`). Take positive coprime m,n with

    mn ≤ (ab)^.001.

If `w′=am/(bn)` pays on **any** of the three faces at **any** label S in its range, then

    R₊ | m+n      or      R₊ | n.                                     (3)

In particular there is no exact transfer, even at a proper divisor of the negative block, and no small change with `m+n<R₊`. This covers either p-free orientation from a mixed pair, after inverting to put it above one. The correction need not come from the old budget or preserve any specific prime; we do require the **corrected ratio itself** to pay, not merely the new label to admit a payment. It can drop factors from either term and add new ones. Unless its denominator contains the **old** plus block, it must already be `−1` on that block even if the new label omits the block completely. A rigid correction on that block, or arbitrary replacement of the ratio, is not excluded. Likewise no density assertion is made for the supply of the input.

**Reduction.** Suppose (3) fails. Use `T=ab`, `D=a²−b²`, `A=ma+nb`, and write

    D=tR,      A=hS,       d=T/gcd(T,N′),        d≤mn,                  (4)

where `N′` is the new row N. Indeed `S|A` even before cancellation. For each prime the decrease in absolute valuation from w to w′ is bounded by the absolute valuation of `m/n`. Since `p∤T`, the p-letter cannot help preserve a factor of T. Thus `d|mn`. Since `A≡(m+n)b mod R₊` and `(b,R₊)=1`, `R₊∤m+n` means exactly `R₊∤A`, so also `R∤A`. In particular `R≠S`. All counts below overcount (4), not just coprime labels, and use no primality of R or S.

Fix `P<p≤2P` and dyads `U≤T<2U`. Write `H=(2U)^.001`. All of `a,b,R,S,h,t,m,n,d` are polynomially bounded in U, `m,n,d≤H`, `b<√(2U)`. Losses `U^o(1)` are uniform for divisors of nonzero integers of these sizes. For each tuple `(a,b,R,S,m,n,d)` the source condition restricts p to **one** class modulo `4T` (in Y, `pR≡−1`, and R is a unit). We need not charge another congruence for the target. For a static target, `4T|d(S+1)`, hence `S≥4T/d−1`, `bh≪H²` and `a|d(bn+h)` by multiplying by h. This bounds T absolutely (`T≪H⁶`), so in the dyadic analysis below take the target moving.

## 3. Opposite moving faces

There are `≪U^(.91+o(1))` tuples per dyad, and `T≪P H`. Indeed the latter follows at X whether old or new. Put

    E=RS=1+kT/d,        k t h ≪ H² U²/b³,

with k a positive multiple of four by the two budget congruences modulo `4T/d`; the bound uses `E t h=D A`. Fix m,n,d and b. Either k or the product `th` determines the tuple up to divisor choices:

* At fixed k, `E|D A` and `kba≡−d mod E` give

      E | (d²−k²b⁴)(−md+k n b²).

  A zero first factor gives `E=(a+b)/b`, impossible since `R∤a+b`. A zero second factor gives `E=A/(nb)`, impossible since `R∤A`. Thus E, a and the split are recovered up to divisors.
* At fixed `th`, `a|d(th+n b³)` by the same identity `E t h=D A`. This again suffices.

For `b≥U^.2` count the smaller of k and `th`; summing `O(H U/b^(3/2))` costs `O(H U^.9)` before divisor losses. For `b<U^.2` and `k≤U^.6`, simply count b and k. Otherwise set

    l=d(th+n b³)/a ≪ H³ U^.4/b² + H² b⁴/U ≪ H³ U^.4.

Now `l a−d n b³=d t h` divides `d² D A`. Substituting `l a≡d n b³` after multiplying by `l³`, the dividend becomes a fixed nonzero integer at fixed b,l: it could vanish only if `d n b³=l b`, giving `th=n b²(a−b)`. But then `n b²E=(a+b)A`, forcing `R₊|A` since `R₊` is odd and coprime to `a+b`. This recovers a by divisors. Even after `H³` choices for m,n,d the bounds give the claimed count.

## 4. Same moving face

Here the tuple count is `≪U^(.61+o(1))`, and `T≪P^(3/2) H^7` outside branches with `T≪P H^31`. When on Y put `4e ab=d(p S+1)` with e a positive integer; this size relation will be used in several branches. The height restriction matters for Y, where merely counting one prime per tuple without bounding U would not suffice.

Put `k=d(R−S)/T`, a nonzero multiple of four. If `k<0`, then `|k| b h≤2H²` from `hS≤2Ha` and `S>|k|T/d`. Now

    d h R = (d m+k h b)a + d n b.

Since `R|D` and `(R,b)=1`, R divides `(d m+k h b)²−d² n²`. A zero gives either `R|n(a+b)`, forcing `R₊|n`, or a negative right side. The coefficient of a cannot vanish either, as this would give `R|n`. Thus R has only divisor choices, a is fixed, and `R≪H⁴`, enough by the source budget. Counting `b,h,|k|` costs `H^(2+o(1))`.

Suppose `k>0`. We have

    k t < d a/b,       c=d a−k t b>0,       a c=d b²+d t S,
    S | m(n c+d m b),             t(k b c−d²S)=d² b²−c².              (5)

Indeed `dD=d t S+k t ab`; multiply `a c≡d b² mod S` by m, use `ma≡−nb` and `(S,b)|m` for the divisibility. The case `c=db` gives `tS=b(a−b)`, hence `b R=S(a+b)`. Then `R₊|S|A`, impossible. Thus at fixed b,c, S has divisor choices, then so do t and k by (5); a follows.

### Moderate c: `c≤2db`

Here

    S≪ H³ b,        c ≪ H b³/U + H⁵,

Indeed `S≤m(nc+dmb)≤3H³b` by (5), and `c=db²/a+dtS/a≤Hb³/U+d²S/(kb)` since `kt<da/b`. For `b≤U^.4` sum the latter bound, costing `≪H U^.6+H⁵ U^.4` up to divisor losses. For larger b, count k,t directly using `kt≪H U/b²`, costing `≪H U^.6 log(2U)` in sum. To see the remaining choices, observe that

    S | m² [d(n²−m²)+k t m n] .                                     (6)

Indeed reduce `dD−ktab` after multiplying by `m²`, then cancel `b²` at a loss of at most the factor `m²` since `(S,b)|m`. For nonzero bracket recover S by divisors, then a via `a|d(b²+tS)`. Also `S≪H⁵ a/b` by (5)–(6). In Y use

    4e ab=d(p S+1),             e a positive integer.                 (7)

Thus `b≪H³ √P` from the last S bound, so `T≪P^(3/2) H^7` by `S≪H³ b`.

If the bracket vanishes, count this case separately for **all** b. Then `kt≤H³` and

    (ma+nb)(na−mb)=mn t S,      J=na−mb=mn t/h>0.

At fixed k,t, choose h by divisors, then b freely and recover a. This costs `≪H³ U^(.5+o(1))` up to a log. The height in Y follows from

    (m²+n²) a=m h S+n J,        (m²+n²) b=n h S−m J.

By (7), `S|4e m n J²+d(m²+n²)²`, a positive integer `≪ e H^9` since `J≤H⁴`, `mn≤H`. Thus `T≪P H^10`.

### Large c: `c>2db`

Set `l=m(n c+d m b)/S`. By (5), `k b c<d²S`, so

    k b l < d² m(n+m/2) ≪ H⁴.

Fix b,k,l. Substitute `m n c=l S−d m² b` in (5). Then

    Δ=(k b l−m n d²) S−k d m² b² ≠ 0,
    Δ | (d b m n)²−(l S−d m² b)² .                                  (8)

Write `Δ=I S−W`. When `I≠0`, Δ divides

    (dbmn I)²−(l W−d m² b I)².

This integer has size `O(H^30)` (`I≪H⁴`, `W≪H^11`, `b,l≪H⁴`). If nonzero, recover S by divisors, then c,t,a by (5). Also `S≪H^30`, giving `T≪P H^31` in Y. Vanishing means that at the rational root of Δ, c would be `±db`. Equivalently `k b l=d² m(n±m)`. The plus choice violates the strict bound above. For minus, substitution into (5) gives

    t=(c−db)(n−m)/(k m b),      m d a=n c−(n−m)d b,
    R=k n b (a+b)/(d(n−m)),     S=k b (ma+nb)/(d(n−m)).

Thus `R h=n(a+b)`, impossible as before.

If `I=0`, there is no such divisor saving. Put `C=k b²/d` and `u=S/C`. Direct substitution into (5) gives

    a/b=(n/m)(u²−1)−u,       R=C(n/m)(u²−1).

Indeed `u=m/n+c/(db)` and `t=n(c²−d²b²)/(k d m b²)` from (5). Thus `u≪H+√(H U)`, giving `S≪H⁹ √U` by `C≪H⁸`. Enumerate S in this range. In Y reduce (7) after multiplying by m: `S|4e b² n+d m`, hence `T≪P H^10` since `b≪H⁴`.

There are only `H^(4+o(1))` choices of b,k,l before (8), allowing an extra log power or `U^o(1)` for divisor sums. Including `H³` choices for m,n,d throughout and using the direct bound `T≪P` on X proves the asserted estimates.

## 5. Realizing the veto at soluble primes

Fix a large constant Z₀. Among primes `p≡1 (840)` on `(P,2P]`, require `(p/q)=+1` for every prime `7<q≤Z₀`. This defines a proportion tending to `δ=2^(−#{7<q≤Z₀})` by fixed-modulus PNT. Within this population a proportion `≫1/log Z₀` also have `p≡−1 mod f` for some prime `f≡3 (4)` in `(Z₀,2Z₀]`, by the same theorem and CRT (`1−∏_f(1−1/(f−1))`). Such primes have ★ using `(u,B,C)=(1,(p+1)/f,(f+1)/4)`. Take P sufficiently large after Z₀ throughout.

All bounded-U cases are excluded through `U≤Z₀^.9`. Indeed the correction cannot use p, and at a payment on a moving face every odd `q|B(w′)` satisfies `(q/S)=(p/q)` by reciprocity and the row equation. The prime 2 can occur only for `S≡7 mod 8`. All these signs are positive since `B(w′)≤2U H≤Z₀`, whereas `w′≡−1` gives Jacobi sign negative. The static face instead has only positive signs on the primes of N for every S by the same calculation with 1 in place of p. This also explains the odd-square screen.

For `Z₀^.9<U≤P^.4` count each tuple by its one input class modulo `4T` intersected with this population. The proportion within the population is

    ≪ 2^ω(T) / φ(4T) = U^(−1+o(1)).

Indeed use Brun–Titchmarsh on the joint modulus, `≤P^.5` eventually, then sum the compatible CRT classes: at a shared sign prime `q` a prescribed unit digit has conditional probability 0 or `2/(q−1)` instead of `1/(q−1)`, and any extra digits cost the usual powers of `1/q`. The fixed 840 costs a constant. Thus §§3–4 give total cost `o(1/log Z₀)` as Z₀ grows, by geometric summation (e.g. use `U^.93` for all tuple counts and `U^−.99` per tuple).

Above `P^.4` count all integers in each class, at most `O(P/U+1)`. The first part sums to `o(P/log P)`. For the second, §3 has `U≪P^(1/.999)`; §4 has `U≪P^(1.5/.993)+P^(1/.969)`. With the separate counts `U^(.91+o(1)),U^(.61+o(1))` this costs `O(P^.94)` for large P. Thus for sufficiently large fixed Z₀ a positive proportion remains. This proves §2 without estimating the unknown number of ES failures.

**The crossing alternative can fail simultaneously.** On the same population after further deletions within the preceding bounds, (1) with its two actual budgets never occurs. In fact exclude the following near crossing:

* A mixed `a/b` in one moving N at R, with `T=ab` and **at least one** prime `q|T` satisfying `(q/p)=−1`; an opposite-face label S with `E=RS|D`, `d=T/gcd(T,N′)≤T^.001`. No demand for a global sign at S.

To see this, for an actual crossing, `D=1+k T` with `4|k`, `k|T`, `b≥k`, `a≥k²+1` by the last two pairs in the positive-sign descent of §1. So the count per dyad U is `U^(1/3+o(1))`: choose k, take `O(log U)` inverse flips (the new maximum grows by at least k), then split D by divisors. There is a negative prime of T: `k T≡−1 mod S`, all its primes divide T, and `(q/S)=(q/p)` for odd primes of T, `+1` at 2 if present. For the near crossing set `E=1+k T/d` as in §3, `D=t′ E`. Then `k t′≪ H U/b²`. Given b,d, count the smaller of k and `t′`: `E|d²−k²b⁴` (nonzero by mixedness) or `a|d(b²+t′)`. Summing the bound `O(√(HU)/b)` and charging d and divisors costs `≪U^(.502+o(1))`. In both tests `T≪P H` by the X constraint, so the very same small-prime sign veto and dyadic sums apply. In particular any proposed collision yielding (1) by complementary prime powers has to contend with actual cost, not just the two congruences.

**The static input.** Also discard primes with any mixed pair on the static face satisfying `B(M)B(r)B(s)|pN`. As in [ALLOY §1](../z135/ALLOY.md), all primes of N have positive Jacobi sign at R, so `M=p^i M′` for `i=±1`, `(p,B(M′))=1`, and `(p/R)=−1`. Thus `r/s` up to inversion is a mixed `a/b>1` with `ab|N`. Apply the §1 flip now starting at `ε=−1`, `R=k ab−1`, `4|k`: then `D=R`, `a≥k`, `b≥1`. On `V≤R<2V` this gives `O(√V log(2V))` possible R by the inverse flips, since `k≪√V`. For each R there are `V^o(1)` choices for `r,M′` by their costs dividing N, and `r²≡−M` fixes p modulo R for either i. Use the same dyadic estimates in V instead of U (`R<p`), since the negative Jacobi sign requires a negative prime of R. This leaves a positive proportion as before. No exclusion at large R in a moving budget is inferred from this static argument.

## 6. The inputs can be present at the same time

For each fixed `0<γ<3/2`, at almost all primes `p≡1 (840)` **each** of X,Y has a mixed disjoint integral pair of [RADIAL §1](../z135/RADIAL.md) with **neither** of its two involutions `r/s, rs/M` paying at any label even after multiplication by an arbitrary positive ratio of cost `≤(log p)^γ`. This applies in particular on a positive lower relative density with the entire §2 veto and ★. The two faces need not use the same label. The conclusion does not exclude other solutions at the very same labels.

Indeed, for `T≥P^.001` the exception to (3) costs `o(P/log P)` on `(P,2P]` by the integer count in §5, using `P/U+1` all the way down to `U≥P^.001/2`. The RADIAL mixed lower test supplies `r,s,M` with `rsM|N`, `rsM` squarefree and `r>P^.001`, `s>P^.004`, so both reduced costs exceed that threshold. Invert either ratio if necessary, inverting its correction as well.

Here are details on the only modification to that lower test. In [RADIAL §4](../z135/RADIAL.md), `Q=(log P)³ log log P/K`, K fixed before P grows. Retain only labels whose **two sign blocks** both exceed `Q^α`, with `γ/3<α<1/2` fixed. The required label count `J≍_α Q log Q` in (8) persists. Indeed take odd d between `Q^α` and `Q^β`, `α<β<1/2`, as one block, and the other block `e∈(Q/d,2Q/d]`, `e≡−d mod 4`, coprime to d. There are `Q φ(d)/(4d²)+O(τ(d))` choices by inclusion-exclusion. The sum has order `Q log Q` by `φ(d)/d=∑_{s|d} μ(s)/s` and harmonic summation, and the `φ(de)≥c de` filter keeps this order for sufficiently small `c=c(α,β)` by the weighted bound just after (8).

This changes RADIAL’s absolute c to `c(α,β)`; the comparisons involving `φ(R)/R` in (9), (10) and the averaging of (12) now allow constants depending on α,β. The estimates (9)–(10) there remain uniform on the retained labels, giving (11) with that convention. The distinct-shift excess after (12) keeps its bound `O_{α,β}(1/B)+o(1)` by positivity and the constant-factor restriction of J; the same-shift upper counts only decrease, retaining the diagonal bound by the new mean. The §6 transfer error bounds there majorize the restricted lists as well. Thus as there, for any desired small miss fraction choose B large, the small sieve parameter sufficiently small and K sufficiently large, then P large. Apply separately on the two faces and use a union bound. Both plus blocks now exceed `(log p)^γ+1` eventually, since the two involutions exchange the blocks. Neither alternative of (3) is possible for such a correction. This proves the assertion.

**Gap.** Neither having many labels nor knowing all local signs supplies a ratio on the two actual budgets of §1. The veto leaves large multiplicative changes and the two explicit plus-block exceptions, as well as solutions entirely unrelated to these involutions.
