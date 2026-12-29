# MIDDLE — a narrow cut at the middle-sum minimum would freeze the entire winding

## §0

Result: At odd `r≥3`, `√p≥100r`, even one centered `λ≤√p/r` anywhere on a middle-sum optimizer forces (6) and **every return of exact winding r** to be the same symmetric flat pair up to tape exchange. Under (6) at three, `36p+1` must be a product of two primes `7 mod 12`; if `p≡1 mod 24` the half-difference α in (7) must be `±3, ±7, ±9, ±15, ±27, ±31` or `±33 mod 72`. The comparison works even when both shrink contents are one.

Label: PROVED rel. [TILT](../z124/TILT.md) §§1,3–5 (positive rectangle, splices and objective), [CONTROL](../z126/CONTROL.md) §§1,6–7 (centering and positivity), [MIN](../z126/MIN.md) §1 or [DIAMOND](../z126/DIAMOND.md) §1 (simultaneous shuffle), [DIAMOND](../z126/DIAMOND.md) §4 (flat formulas), [EISEN](../z114/EISEN.md) §§5,6,8–10 (based positive dictionary and diagonal completion, as used in [BYPASS](../z126/BYPASS.md) §§5.2,8–9). The optional large-prime application to the unrestricted odd minimum also uses [FREEFORM](../z123/FREEFORM.md) §§6–11 and its inputs. Ineffective only for that application.

Scope: A prime `p≡1 mod 4`; **exact** winding unless explicitly stated. The size condition `√p≥100r` is used only for the narrow-cut corollary. No hypothesis that a global minimum exceeds one in the proofs of the comparison and rigidity. In fact (6) excludes Type II by §3; the factor restrictions of §§4–5 do not apply at primes with Type II. No claim that a high optimizer exists, that a narrow cut can be forced, or that a one-turn or Type I payment follows. ES remains open.

Review: Cross-lab Opus 5.5, all ACCEPT-WITH-FIXES. [A](../../data/z127/xreview/REVIEW_MIDDLE_OPUS.md) `b0fb8deff` and [B](../../data/z127/xreview/REVIEW_MIDDLE_OPUSB.md) `b465c06d8` audited §§1–5 at `596b23d00` by hand. Independent exact replays: A, 12,592 returns at windings 1–3, effective-length and (4) checks, 247 flat pairs, 60 narrow examples and eight (9) completions; B, 345 returns at windings 1–6, 394 flat words, 5,432 narrow examples and 40 (9) completions. Both exhaustively checked the six W's at three. [C](../../data/z127/xreview/REVIEW_MIDDLE_OPUSC.md) `fdbb45e43` audited the `596b23d00..8622303bd` delta, including the general multiplied diagonal, three families (`0≤i<300` replayed), both tables, (10), 178 completions and the entire 257604601 example; §§1–4 only spot-checked by C. No audit of upstream realization or FREEFORM, actual high optimizer, or priority. A §3, B §4 and C §3 fixes addressed below; edits not independently reviewed.

Triage: NULL (positive refits and necessary conditions at a putative obstruction).

STATUS delta: none.

| Screen | Here |
|---|---|
| F1 odd squares | The initial odd pair needs the nontrivial sheet of EISEN (5); the inequalities on a supplied rectangle do not give it. |
| F2 numerator 8 | No even multiplier requirement. The alternative pairs need not preserve the 2-adic tags on the two widths. No assertion for the tagged minimum at 241; 131 outside the prime class. |
| F3 composites | The prime positive dictionary and unit cuts are used at primes. No descent from a unit three to one at 4545, or assertion for a unit-only objective. |
| F4 restricted | Winding one means **full** Type II, not ★ or symmetric one. In particular at 3361 one can pad the asymmetric pair of CONTROL §0; the high-price criterion below does not require `II₁`. |

One fixed prime throughout. No averaging, extraction of a class from its Jacobi sign, or finite-menu coverage. The TILT selectors remain tied to the factors of `p+ac` or `(a+c)/2`. The new point is a **comparison between words**: a narrow state on one optimizer excludes even another *unrelated* broken word, without making any assumption on their common turns, same-state substitutions, or simultaneous price minimization at other splits.

## 1. The two prices

Take doubled positive even digits alternating from A on each normalized tape, with `n,m` switches respectively, `n+m=4r`, `n,m≥2` even. Powers elsewhere in this note are **undoubled**. Write `E(i,j)` for TILT (1), the rectangle through the penultimate runs (`0≤i≤n,0≤j≤m`). Its two opposite ends are 1, every entry is positive, and moving in either coordinate uses `next = digit · current − previous`. At a cut `d=E(i,j)` write `x,y` for the preceding f,g neighbors, including TILT's virtual ones. At `d>1` take `X₀,Y₀` to be their representatives in `[0,2d)` and put

    U=d−X₀,   V=d−Y₀,   λ=(p−UV)/d.                               (1)

The residues are nonzero and λ positive by CONTROL; the centered U,V lie in `(−d,d)` and may be negative. In a unit square (meaning one step per coordinate), use the **other** price

    a   q
    q′  c       qq′=p+ac,       Λ=q+q′−a−c>0.                       (2)

The strict sign is DIAMOND §1. The two prices need not be equal. An interior power greater than one is a break. Write `b_f,b_g` for their numbers on the two tapes and set

    R = √((n−2b_f/3)(m−2b_g/3))/2,      T=√p.

**Width lemma.** For **every** (1) and (2) on this word, writing L for either price,

    p ≤ R² L² + L.                                                  (3)

In particular the bound for centered λ improves the first inequality of CONTROL (12) even ignoring breaks (`R≤r`). We keep the break loss because we will need a strict gap at a *different* word's optimizer. Compare BYPASS §§1–2: we take the two ends of the same cut or square, use the exact terminal **one**, and do not require two positive outgoing rises.

### Effective lengths

For a list of even digits `≥2` write `K` for the negative continuant, `K′` after deleting the first digit (`1,0` for `K,K′` of the empty list). Use

    H=K−K′≥1,          ξ=K′/H.

For length t, `ξ≤t`, with equality for all twos. In fact if k digits exceed 2, `ξ≤t−2k/3`. Prepending 2 increases ξ by one, and prepending a digit at least 4 gives `ξ<1/2` by the negative fraction. At the first such digit from the left the remaining length including it is at least k; if that length is 1 then `ξ≤1/3`, and if at least 2 its loss exceeds 2/3 times the length.

Suppose we start at d with neighbors `d−U,d−V` and `p=dL+UV`. Extend by the two lists to the opposite terminal 1. Write `H_f,H_g` and `ξ,η` for the two sets of data. Then

    d+ξU+ηV−Lξη = ε = 1/(H_f H_g) ≤ 1,
    (Lξ−V)(Lη−U) = p−Lε.                                          (4)

Indeed expand the result by the two recurrences using the diagonal neighbor `d−U−V−L`, then divide by the two H's. We need only `L<p` in proving (3). The product in (4) is then positive. If both factors were negative we would have `U>Lη≥0,V>Lξ≥0`, so `d+ξ(U−Lη)+ηV>d≥1`, impossible. Here at least one list is nonempty: (1) excludes both terminal corners since `d>1`, and (2) uses both tapes in each direction.

### Applying (4) twice

For (1) use the remaining `n−i,m−j` switches (omit the final free digit of each tape). In each nonempty list subtract `(x−X₀)/d` or `(y−Y₀)/d` from its first digit. This leaves an even digit at least 2, because the next label is positive and the centered representative positive. The changed initial chart gives the *same* terminal 1: the recurrences absorb the neighbor translations into the two first digits (CONTROL §6); an unused neighbor does not enter when its list is empty. Now read backwards from d, with data `−U,−V,L` and lengths `i,j`, using the corresponding subtraction. Use bars for effective lengths in this second application.

The two effective f lengths sum to at most `n−2b_f/3`, and similarly on g. Indeed the only interior f digit possibly affected is the one at the cut, index `i+1` if `0<i<n`. In f-digit notation `a₁,…,a_{n+1}`, the forward list is `(a′_{i+1},a_{i+2},…,a_n)` and the backward list `(a″_{i+1},a_i,…,a₂)`: the cut digit is duplicated. With actual next label q and previous x it is `(q+x)/d`. Its **two** centered copies have digits `2+2⌊q/(2d)⌋` forwards and `2+2⌊x/(2d)⌋` backwards. If the original is a break at least one copy is still a break. When `i=0,n`, only an exterior f digit is affected. Adding the first factors of (4) in both directions gives `L(ξ+ξ̄)`, and adding the second gives `L(η+η̄)`.

For (2) use `d=a`, `U=q−a,V=q′−a,L=Λ`, and replace the two first digits of the remaining lists by 2: with these neighbors the same square is reproduced. In reverse start at c, now with `Ū=L−U,V̄=L−V` since the directions to `q′,q` respectively are reversed. Again use initial digits 2. Thus the factor sums are now

    L(ξ+ξ̄−1),       L(η+η̄−1).

The raw f lengths are `n−i,i+1` for the square starting at `(i,j)`. Their tails after the first digits partition all the interior f digits (`i+2,…,n` and `i+1,…,2` in reverse); similarly on g. So after subtraction of one the same width bounds hold. In either case the product of the two sums is at least `4(p−L)` by Cauchy and (4), proving (3). ∎

## 2. From the square price to the optimizer

Let `h_s=min_{i+j=s} E(i,j)`. For **every** layer of this word,

    h_s ≤ (R+1/(4R)) T + 1.                                         (5)

In particular one shuffle simultaneously satisfies this bound, by MIN §1. This improves the middle constant `∼4r/π` from TILT §4 to `r+1/(4r)` (in units of T, up to the displayed additive one), with a further discount for breaks or unequal widths. It is not a bound for all entries of the rectangle.

**Proof.** Write `L₀>0` for the root of `R² L₀²+L₀=p`; all squares have `Λ≥L₀` by (3). We have `R≥2/3` from `b_f≤n−1,b_g≤m−1`, so `L₀<T/R<2T`. Let `d=h_s>T`, as otherwise (5) holds already.

If both forward differences at d exist and have the same sign, use (2) there: `p=dΛ+(q−d)(q′−d)`, so `d≤p/L₀`. Similarly for two backward differences. Otherwise we may take d as one of the two side entries of a square where **both diagonal entries** a,c are strictly smaller than d. Indeed at an interior node the incoming and outgoing slopes in each coordinate are nondecreasing by convexity and nonzero by parity. If each pair of slopes (the two incoming, the two outgoing) has opposite signs, the positive incoming slope and negative outgoing slope are on different axes. At the initial f-axis `j=0` the f slopes are positive by continuant growth, so use the positive incoming f and negative outgoing g unless the forward case already applied. At `i=n,j=0` use also strict decrease along the final edge by reversal. Exchange and reverse for the other boundaries.

In this last square the other side entry is `d+δ` with `δ≥0` by the layer minimum. Then `Λ=2d+δ−a−c>δ`, and

    4p=4d(d+δ)−4ac ≥ 4dΛ−(Λ−δ)² ≥ 4dΛ−Λ².

Also `Λ≤2d+δ−2√(d(d+δ)−p)≤2d−2√(d²−p)<2T`: the middle expression decreases in δ here since `ac<d²`. Therefore `d≤p/Λ+Λ/4≤p/L₀+L₀/4` by monotonicity below `2T`. Now `p/L₀=(1+√(1+4pR²))/2≤RT+1` proves (5). ∎

## 3. Rigidity at the top of the middle-sum range

Fix odd `r≥3` at which at least one return exists. Minimize TILT §5's `a+c` at `s=s′=2r−1` among **all** such returns, and write `P_mid` for **half** this minimum. Here a,c are the two exterior cut labels whether the two intervening steps are crossed or straight. Equivalently minimize `(h_{2r−1}+h_{2r+1})/2`: this uses the simultaneous shuffle, not separate optimization over words.

**High-price comparison.** If

    P_mid > (r−1/(5r)) T + 1,                                       (6)

then **every** exact-r return is symmetric flat: `n=m=2r`, all interior powers one, tapes reversed copies. Every *optimizing* word is the same up to exchange. At its charged cuts there is no distinct same-depth prefix substitution (even with new allocation between tapes) after normalizing orientation. In particular this is a regime where asking for many alternative interiors would be circular.

Indeed if even one word has a break then `R≤r−1/6` by AM–GM. If the two switch counts differ, `R≤√(r²−1)` since both are even. For either bound, `R+1/(4R)≤r−1/(5r)` by monotonicity for `R≥2/3` and direct comparison at `r≥3`. That word supplies a strict improvement contradicting (6), by (5).

For the remaining words write the two initial digits `1+X,1+Y`, choosing `X≥Y`. By DIAMOND §4 (or both linear recurrences and the terminal 1), with `L=p−XY`,

    X=rL+α,     Y=rL−α,       p=r²L²+L−α²,
    E(i,j)=1+iX+jY−ijL,        α=(X−Y)/2.                            (7)

Here L is even, α is a positive odd integer, `α<rL`, and the final digits are the swapped initial digits. Let `D_half` be this word's half-sum at its best split. By reversal and exchange it is `h_{2r−1}`. At that depth take `i=r−1−k,j=r+k`, since `X≥Y`; the minimum over `0≤k≤r−1` is

    D_half = min_k [1+(r²+k(k+1))L−(2k+1)α]
           = p/L − L t(1−t),          t={α/L}.                       (8)

Here braces mean fractional part: take `k=⌊α/L⌋` by first differences. No tie occurs there since L is even and α odd.

**Strict order.** At fixed p,r this `D_half` strictly decreases with L. Let `α=√(r²L²+L−p)` on the real interval where `0<α<rL`. On a minimizing piece `k≤α/L≤k+1` the derivative is

    r²+k(k+1)−(2k+1)(r²L+1/2)/α < k((k+1)−r²/(k+1)) ≤ 0.

There are finitely many pieces and the minimum is continuous. Thus exactly the largest available L wins, and it fixes X,Y. A prefix substitution at either charged cut still makes an optimizer by TILT (3) and (7) of that note. On fixing the unchanged nonempty opposite arm, even the exchange ambiguity disappears (the two final digits differ). The charged cut at its depth is unique by (8), hence the prefix is unchanged. This argues from a secondary minimum, not from uniqueness at a prescribed center.

**Narrow-cut corollary.** Assume `T≥100r` here only. This holds at a hypothetical unrestricted odd minimum for all sufficiently large p by FREEFORM, with no numerical onset from that assertion. If an optimizer has even **one** (1) or (2) with price `≤T/r`, anywhere in its rectangle, then (6) holds and the **whole exact-r family** consists of this one pair up to exchange. In fact at this word (7) holds with `α²<L`.

To see this, (3) first forces `n=m=2r` and no break, by the same two discounts (already `R≤r−1/(5r)` is impossible at `L≤T/r`, `T≥100r`). For a centered cut the same argument excludes *any* digit above 2 in the four adjusted lists: even one costs `2/3` in one width. Thus the centered increments U,V in (1) are exactly `X−jL,Y−iL` of the flat array (7): use the first forward step on each tape, or the first reverse step if the forward list is empty. Hence the centered price equals the L of (7), as does every square price directly. Since p is prime, `r²L²≤p` is strict, so `α²<L`. Thus `r²L²<p<r²L²+L`, with `L≡2 mod 4` by (7) and `p≡1 mod 4`. In particular `0<rT−r²L=r(p−r²L²)/(T+rL)<1/2`. Now (8) gives

    P_mid=1+r²L−α ≥ rT+1/2−√(T/r) > (r−1/(5r)) T+1,

using `T/r≥100`. No other exact-r pair can have larger L by strict order, or smaller L since `r²(L−2)²+L−2<p`. This proves the corollary. ∎

Notice the quantifier: an arbitrary exact-r word can have the narrow cut yet fail to minimize the middle sum. A second nonflat word then **constructively** beats it: take that word's minimizing shuffle, without needing any matching of residues between the two words. At a prime with Type II one can always make such a competitor by concatenating r one-turn pairs (the merged A's break). This last observation does not supply the competitor under global odd minimality.

## 4. A shrink despite primitive arms

Keep (6). Put

    N=1+4r²p=qQ,       q=1+2rY ≤ Q=1+2rX,
    τ=1+2r mod 4r.

These are the two whole-word corners; q now denotes the smaller, **not** the intervening TILT factor. Both are τ, of order two modulo `4r`. Every positive divisor of N in class τ gives a symmetric flat pair of cost r: its complement is in the same class, so recover positive odd X,Y and (7) by multiplication. Conversely all exact-r pairs have this form by §3. Hence q on a sum optimizer must be the **least** such divisor: decreasing the smaller corner increases the sum of the corners, thus L and strictly improves (8).

Here every charged arm has both power gcds one: at a depth `2r−1≥5` prefix, one tape contains at least three powers, thus two consecutive internal ones. So TILT (11) gives no strict shrink. Instead, **neither corner can have any nontrivial proper divisor `1 mod r`**. Indeed (6) and `D_half≤p/L` give `p/L>(r−1/(5r))T`; hence `α²/L²<2/5+1/L` from (7), and `L>1` gives `α<rL/2`. Thus `Q/q<3`. If a corner has such a divisor, one of it and its complement in that corner is `3 mod 4` and `1 mod r`, hence τ. It is at most `Q/3<q`, giving an explicit better split. This operation does not preserve either arm. It uses the full factor budget, not the availability of many paths at a different cost.

In particular each corner has at most `φ(r)` prime factors with multiplicity: their product is 1 modulo r and no proper nonempty subproduct is, so successive prefix products before the last are distinct units. One can also exclude a divisor `−1 mod r` on either corner: multiply it by the other corner if needed to give `3 mod 4`; the result is `−1 mod 4r` dividing N, a Type II exit by DIAMOND (3) at `J=r²`, impossible by the concatenation comparison in §3. This latter exit is the known BYPASS §9 test; the `+1` **proper subproduct** exclusion instead uses the new secondary comparison.

At `r=3` every prime factor is consequently `1 mod 3`, so both corners are prime. At `r=5` each corner is prime or a product of two primes, one 2 and one 3 modulo 5: no factor is 4 modulo 5, no proper factor is 1, and neither 2 nor 3 can occur twice. These are restrictions on (6), not consequences of the global winding minimum alone.

## 5. Even the semiprime at three has to avoid a whole opposite width

Here is a same-cost replacement with no payment hypothesis. It works for any symmetric flat (7) and cuts the middle sum strictly under (6). Choose **either** corner D of N. Use powers (undoubled) in the continuant K, i.e. `K` of a list of powers has *twice* those powers on the diagonal. Set `b=2r`. For **any** length `b−1` list W of positive powers with

    K(W)=b³,         D ≡ −K(drop first of W) mod 2b³,                 (9)

there is a nonflat return of cost r. This is a prescribed-width application of the diagonal completion in BYPASS §5.2. The output keeps the *same* winding and does not have to pass any ES test; its break alone suffices for the comparison.

Indeed `K(1,…,1,k)=D` with `b−1` leading ones and `k=(1+(D−1)/b)/2`, and `K(l,W)=D` with `l=(D+K(drop first of W))/(2b³)`. Both powers are positive integers. The first-deleted continuants are

    X′=((b−1)D+1)/b,        Y′=b³,        X′Y′=b²(1+(b−1)D).

Thus `pX′Y′≡−1 mod D`. Append one power to the first list, append one to the second and reverse it: the two appended powers are `(pY′+B)/(2D),(pX′+C)/(2D)` with B,C the respective last-deleted continuants (even inverses of `X′,Y′ mod D`). This is precisely EISEN §9's positive completion, with `b+b=4r` switches. At least one power of W is greater than one since the all-ones value is b. It is internal. Apply (5).

**Move off both corners.** There is another nonflat competitor when `p≡1 mod r` and the class test in (9) holds with D replaced by `D+(1−1/r)b³`; still use `K(W)=b³`. This time the two lists with common continuant **rD** are, writing `1^h` for h copies and `H=K(drop first of W)`,

    (r,j,1^(r−1)),         j=(D+2r−1)/(4r),
    (1^(r−1),k,W),         k=(D+(1−1/r)b³+H)/(2b³).

These are integral by the two classes. Indeed the full continuants are `r(4rj−2r+1)` and `(2rk−r+1)b³−rH`. The first-deleted ones are `X′=(D+1)/2`, `Y′=(r−1)D+b³/r`. Now `X′Y′≡b² mod D`; **also** `X′≡1,Y′≡−1 mod r` since `D≡1 mod r`. Therefore `pX′Y′≡−1 mod rD` and the same completion applies. This changes the allocation to `r+1,3r−1` switches, itself enough for a strict improvement under (6), and W contains a break. Compare the triple diagonal at five in BYPASS §10, which instead supplies a winding drop.

For example a list with `K(W)=b³` is `b−2` ones followed by `1+r(2r+1)`. For `r=3`, these are **all** length-five lists with `K(W)=216` (independent exhaustive checks A R5 and B §2.4). To reproduce, start with the empty list, append every positive power keeping `K≤216`, and at length five retain `K=216`. This is finite and complete since appending a power strictly increases K and the new K is strictly increasing in that power. The corresponding D classes for (9) modulo 432 follow by substitution:

    W             D       class of the opposite corner when p≡1 mod 12
    1 1 1 1 22    259     247
    1 1 3 1  4    283     223
    1 6 1 1  2    319     187
    2 1 1 6  1    367     139
    4 1 3 1  1    403     103
   22 1 1 1  1    427      79

The last column uses `N≡37 mod 432`, equivalent to `p≡1 mod 12`. These are exactly the twelve classes excluded by (9) on either corner in this case. The `3D` construction subtracts 144 from the D column before taking the opposite corner; this excludes also `115,175,331,391`. Here are three further `3D` refits at `p≡1 mod 12`, `i≥0`:

    D          first list                  second list
    31+108i    (1,1,3+9i,3)                (1,1,1+i,1,1,1,4,1)
    43+108i    (1,1,4+9i,3)                (1,1,1+i,1,4,1,1,1)
    271+432i   (3,3+4i,1,1,1,1,2,1)        (1,1,6+9i,12)

By substitution (affine in i), all full continuants are `3D`; the two first-deleted ones are `2D+2,2D+18` in the first two rows and `(D+9)/2,2D+8` in the third. The products are `36 mod D` and `−1 mod 3`, as required. The allocations are `4,8` or `8,4`. This excludes also `31,43,151,355,271,91 mod 432` using both corners.

In total under (6) at `r=3`, `p≡1 mod 12`, **both** primes must avoid 22 of the 36 classes `7 mod 12`. When `p≡1 mod 24`, this avoidance is equivalent on the high-price optimizer to

    α ≡ ±3, ±7, ±9, ±15, ±27, ±31 or ±33   mod 72.                 (10)

Indeed `9L²+L−α²≡1 mod 24` gives `L≡22 mod 24` for `3|α`, 14 otherwise. Insert these in `1+18L±6α` and discard the excluded classes. This is not a density calculation. The cost-three replacements of BYPASS §11, even without that section's payment hypotheses, are likewise excluded outright by (6).

**A refit past (10), by substitution.** Take `p=257604601≡121 mod 840`, `r=3,L=5350,α=57`. Both `α²<L` and (10) hold, and `36p+1=95959·96643` (these three primes can be checked by trial division through 16050). The flat pair has half-sum `48094` by (8), and content one on each arm. At `M=3·96643` take the two lists `(1,40,1,459)` and `(1,1,2,1,81,1,7,2)`; both continuants are M and the first-deleted ones `145882,204662` have product `36+308936·96643`. The completion above gives

    F=(1,40,1,459,90922041),      G=(64808754,2,7,1,81,1,2,1,1).

It already offers `E(3,2)=3560, E(4,3)=2744`, half-sum 3152. No Type II donor or optimizing word was needed. This is a strict secondary improvement **from a nonoptimizer**, not a claim that the output minimizes, or that three minimizes odd winding at this prime.

**Gap.** A narrow cut on an optimizer requires the near-square shape `r²L²<p<r²L²+L`, `L≡2 mod 4` of §3. I cannot force one even there. At three with this shape and `p≡1 mod 24`, the two primes may a priori survive (10). For such candidates test either corner D and `M=kD`, first `k=1,3,5`: try **all** pairs of first-deleted continuants `x,y` for all-even negative expansions of `M/x,M/y` of positive even lengths adding to 12, requiring `p x y ≡−1 mod M`. When `M≡3 mod 4` both lengths are automatically `2 mod 4` by the continuant recurrence. Any hit other than the flat pair's own two lists forces a strict middle-sum drop by §3: a break suffices even with switch counts `6,6`, as in (9); unequal counts or M different from both corners also suffice. At `M=D` the flat lists correspond to `x=y=6`. The example above is a hit at `M=3D` despite (10). This asks for a new three, not a one, but still needs actual arithmetic at the prescribed prime. In the other branch the price bound does not force any nontrivial TILT shrink or any Type I transfer. No ordinary ES conclusion follows.
