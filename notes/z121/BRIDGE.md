# BRIDGE — exterior cuts and running past both ends

## 0. Result

Result: Two one-switch approaches need only reach `⌈3v/5+1/2⌉` B's each to force a winding-one return on a candidate v-run; 3/5 is sharp in the leading coefficient (fixed additive constant), even in `1 mod 840` with the negative sign (§4). Strict interlacing via a changed exterior A-run has the opposite restriction: the short configuration of §1 cannot pay; a double overrun can.
Label: PROVED (rel. `../z120/SPLICE.md` §§1–2,6.1 (even expansions),12–14 and their elementary geometry inputs `../z114/EISEN.md` §§5,6,8,10, `../z115/MINWIND.md` §5; sharpness also quadratic reciprocity and Dirichlet).
Scope: One prescribed prime `p≡1 (4)`. Forces the missing part at a candidate, not the occurrence of any sufficiently approached candidate. No ES or eventual ES claim.
Review: cross-model (Opus 5.5, [audit and replay scripts](../../data/z121/xreview/REVIEW_BRIDGE_OPUS.md), ACCEPT-WITH-FIXES at `8014e3e42`; addendum at `e36c549eb`: ACCEPT of corrected `2eb5cd614`). Checked §1 boundary orders and wall, §2 inequalities, §3 identities and converse, §4 including sharpness, and the finite cases and criteria in the audit's §1 and Appendix. Read but did not independently verify §1's geometric retiming or §3's strict splice; upstream results and priority not re-audited.
Triage: BARRIER-SCOPED (§1; §4 sharpness as METHOD-CX); §§2–3 and §4's positive criterion are candidate-level only. WAVES line only.
STATUS delta: none

| Screen | Outcome |
|---|---|
| F1 odd squares | A paid return must have negative Jacobi sign by EISEN (5), impossible at a square. Neither widths nor path counts alone give the sign. |
| F2 8/131, 8/241 | 131 outside the prime class; the two shears give 4, not the extra even ET multiplier for 8. At 241 the example below has odd multiplier. |
| F3 4545 | No prime-level slit argument asserted there. EISEN §9's odd return does not suffice. |
| F4 restricted | No ★ restriction in the interval criterion. A genuine mixed bridge below pays at 409 with v=2. The strict exterior subclass does not even include all Type II at 3361. |

Use SPLICE's normalized positive tapes. A nonempty return has switch count `4ν`. At one the pair is

    P=A^u B^v A^w,   Q=A^s B^t A^z,
    pt=4uvw−u−w,   st=vw,   tz=vu,    e=4us−p=4wz−p=(s+z)/v=(u+w)/t.   (1)

Conversely these equations pay (SPLICE §2). All input pieces below are in the undeleted directed graph; they can be completed separately to returns by strong connectivity. No common winding of the donors is needed. By a price we mean the number of switches on the second tape of a piece, with neither endpoint letter charged. Work in a single lift determined by a candidate `P` with `1≤u,w≤(p−1)/2`, `1≤v<p`, `p|4uvw−u−w`, even before a positive partner is known. Write O for the based cell.

## 1. Two cuts on different runs: which way may v change?

Use the real boundary coordinate y of SPLICE §14 (`−Re τ` after applying `A^(−u)` on f), and D for the half-disk on an interval. The exterior A street uses the coordinate `X=2u−1/y`, so the normalized second coordinate is `X/p`. Take three directed pieces:

* L from O through `A^i B`, with `0<j<i<u`;
* M entering the f tile `A^j` through B, then reading `A^(u−j) B^h A`;
* R incoming from the A entrance of tile `A^u B^k` through `B^(v−k) A^w` to `P O`.

Here tile names use the **original** f chart. The target's first B label is not L's. Test either

    short:   0<k<h<v,               long:   k<0<v<h.                (2)

**Ordered bridge lemma.** Both cases splice to a directed return with first tape P. The cuts can be prescribed at *any* A position `j<a≤i` and B position `max(0,k)<b≤min(v,h)`. If the three prices sum to at most 3 the result has winding one. But in the short case winding one is **impossible**, regardless of prices. This last assertion needs genuinely strict interlacing, not just cutting somewhere inside A.

**Order proof.** In y the starting and ending witnesses for L are 0 and an interval on `(1/(2(u−i)+1),1/(2(u−i)))`. M starts on `(1/(2(u−j)),1/(2(u−j)−1))` and ends on `(2h−1,2h)`; R starts on `(2k,2k+1)` and ends at `2v`. The finite open intervals mean interior points of the respective half-disks. The boundary orders, subscripts indicating start/end, are

    L₀ M₀ L₁ R₀ M₁ R₁,          R₀ L₀ M₀ L₁ R₁ M₁.

In both lists L,M alternate, as do M,R. Thus their g-tree intervals intersect in pairs as required: a separating g slit would have to separate alternating boundary witnesses (choose an ideal witness in each open interval by convexity). It cannot be common since the pieces cross the same private f slit. Private g slits cannot end at the F-type ideals `0,2v`. The three-subtree argument with the tiles meeting the chosen f slit gives each cut separately, as in SPLICE §12. Indeed this third subtree is connected by following the slit, it meets both piece intervals by the actual crossings, and three pairwise intersecting subtrees have a common vertex.

For clarity, the possible indices on M's g path for the first and second f slits are intervals with both endpoints nondecreasing: any allowed crossing can be realized by retiming M through it, and that path also crosses the other slit, in order. Intersect these intervals with L and R respectively. If the earliest remaining first index α exceeded the latest remaining second index β, both original intervals would contain `[β,α]`. L's intersection with M then misses `[β,α)` and R's misses `(β,α]`. A g edge between these indices separates L and M's end from R and M's start. Both displayed orders alternate between the two sides, impossible. Realize the ordered cuts by generic geodesic segments, as in SPLICE §14, and splice. The switch count on g is at most the price sum plus two; the f cost is two. The claimed threshold follows by divisibility by four.

**The exterior wall.** Suppose the output has winding one. Then necessarily

    e > 4s.                                                         (3)

In X the starting half-disk for M is `(2j,2j+1)` and L ends on `(2i−1,2i)`. Put `x₋=p/(2s+1)`, `x₀=p/(2s)`. The disk on `(0,x₋)` cannot be left (g exit A after `A^s`), and the disk on `(x₋,x₀)` cannot be entered (g inverse-B side there). O is outside, as is `P O` for the first disk since its ideal witness `2u−1/(2v)` exceeds `x₀` by (1). From the start of M one can follow M and R to `P O`. Thus `2j+1>x₋`. Since `2i−1≥2j+1`, L requires `2i>x₀`. But `i≤u−1`, proving (3). The same proof works with M going straight to `P O`, without a second jump.

On the other hand splicing just L to M gives an outgoing arm through `B^h A`. In the short case SPLICE §14 (16) with no intermediate pieces requires `k<s/e<h`, contrary to (3). This applies also to the chains allowed there after the exterior cut. Two such strict exterior cuts, one at **each** end on the same tape, would require both `e>4s` and `e>4z`, impossible by (1). At 3361 the return `(841,10,29),(1,290,29)` has `e=3`, so cannot even use one such cut in any orientation.

## 2. A long bridge that forces a payment without testing its target arms

For `p=409` take

    (u,v,w)=(117,2,1),     (j,i)=(102,103),   h=3, k=−2.

The following checks are on independent pieces. A vertex of a g quadrangle strictly in a designated f interval allows a point of that quadrangle inside the half-disk. Join the points by generic geodesics; truncate at the specified f crossings. The f tree forces the intervening itinerary, the g tree bounds the price. All g coordinates below are multiplied by p.

* L: `A B^34` has vertex `409·69/137` in `(205,206)`. Price ≤1.
* M: `A B` has vertex `409/2` in `(204,205)`, and `A B² A^35` has vertex `409·283/495` in `(234−1/5,234−1/6)`. Price ≤1.
* Reversed R: `A^110` has vertex `409/220` in `(2−1/7,2−1/8)`. Price zero.

Thus the bridge forces winding one by §1, even though its two B lengths are 3 and 4, neither 2. The decoder gives `(s,t,z)=(1,2,117)`. For the numerator screen in §0, `(62,9,1),(1,9,62)` pays at 241 with multiplier 1, not the even multiplier required for 8-Type-II.

**Uniform long case.** Write `m` for the through-A price of SPLICE §12; treat impossible arms as having infinite price. If

    p > 4w²(2v+3)(2v+4),                                            (4)

then for the candidate P the following are equivalent:

1. winding one;
2. `m(u,v+1)≤4`;
3. a long bridge of §1 at `h=v+1,k=−2` with total price ≤3.

Indeed `m(w,v+2)=0` automatically: the interval of reciprocal denominators `p/(2w−1/(2v+4)) < n < p/(2w−1/(2v+3))` has length greater than one. The two overshooting arms in 2 therefore alternate in y (`−4` side, 0, `2v`, `2v+1` side), so they splice by the one-cut argument of §1. The g cost is at most five, forcing 1. For 3 ⇒ 2, splice only L to M at the exterior cut of §1. This gives an outgoing arm through `A^u B^(v+1) A`, so `m(u,v+1)≤price(L)+price(M)+1≤4`.

For 1 ⇒ 3, `s≤wv` and `(4wv−1)e=p+4sw` imply (3) by (4). Put `j=⌊p/(4s)⌋`, `i=j+1`; then `0<j<i<u` and `x₀=2j+θ`, `0<θ<2`, `θ≠1`. One of L's exit and M's entrance contains `x₀` strictly. Use the g tile `A^s` there. For the other, use a vertex of `A^s B^N` for L, `A^s B^(−N)` for M, `N≥1`. The possible distances to the right and left of `x₀` respectively are `x₀/(2s n−1)` and `x₀/(2s n+1)` for positive integers n (use `2N,2N±1`). The required distance lies in `(d,d+1)` with `d=|1−θ|`. The n interval has length `p/(4s²d(d+1))>1` and positive lower end by (4).

For the M exit take a g vertex `Q(−1/n)` with `p/(2w+1)<n<p/(2w+1/2)`. Again the interval has length greater than one, and `n<2z`. This is a vertex of `Q A^(−l)` for `n=2l,2l±1`, `1≤l≤z`. Its y coordinate is `2v+1/(p/n−2w)` by the terminal chart, as required. Thus M can go from the chosen `A^s B^(−N)` (allow N=0) to `A^s B^t A^(z−l)` in at most one switch. L costs at most one; R costs zero. This proves 3. This direction constructs donors **given** a payment, not a lower bound for 2.

## 3. Removing v from the crossing test: one interval per exterior exponent

Here there is no cutoff (4). For every integer `1≤u≤(p−1)/2` take the centered representative `r_u` of `1/(4u) mod p`. Set

    S=⌊p/(4u)⌋+1,  E=4uS−p,   J=⌊2u/E⌋+1,    C=EJ−2u,
    x_u=(r_u−1/(4u))/p,         D_u=J/(4u C).

**Order test.** Draw `[x_u−D_u,x_u]` and the reflection `[-x_w,-x_w+D_w]` of a second interval. Then

    x_u−D_u ≤ −x_w < x_u ≤ −x_w+D_w                                 (5)

forces winding one; conversely the ordered pairs in (5) are **exactly** its first-tape exterior choices, with `v=r_u+r_w`. This uses no menu of v, no prime averaging, and not even a sign or positivity oracle. In particular at the matched pair both through-A prices are ≤1, not just ≤2 as in SPLICE §13.2.

**Proof.** The largest vertex of any normalized positive g tile through at most one switch strictly below `2u/p` in `(0,1)` is

    a_u=J/(2S J−1),          Y_u=1/(2u−p a_u)=(2S J−1)/C.

Indeed the vertices are reciprocals and `j/(2s j−1)` with positive j,s. The latter decrease from `1/(2s−1)` to `1/(2s)` as j increases. First take the least s with `2s>p/(2u)`, then the least j with `j(4us−p)>2u`. Also `Y_u−1/(2u)=2pD_u`.

Under (5), `v=r_u+r_w` is positive and less than p and satisfies the candidate congruence. Put `t=(4uvw−u−w)/p`, `q=4vw−1`, `q′=4vu−1`, so `q q′−4pvt=1`. The two non-strict inequalities are precisely

    Y_u ≥ 2v−1/(2w),   Y_w ≥ 2v−1/(2u),
    i.e.   a_u ≥ 2t/q,       a_w ≥ 2t/q′.                           (6)

Equality on the first gives `J=2t`, `q=2S J−1` by reduction, so `St=vw` and `t|vu` since `t|u+w`. Thus (1) holds; likewise at the other end.

For strict inequalities, take the outgoing g path to the tile of `a_u` and the reversed incoming one from the tile of `a_w` in its own chart. These are realized as far as the v common B crossings: in y the selected vertices are `Y_u>2v−1/(2w)` and `2v−Y_w<1/(2u)`. Hence each lies strictly past the last required f vertical in its direction. Keep the **entire g tree intervals** for the following argument, whether or not further f letters to the chosen ideal neighborhoods would be directed. The initial g tile contains in its ideal boundary **both** `0,1/(2u)` in y; the terminal tile contains `2v−1/(2w),2v`. These follow from `X/p` and the reversed chart. A g slit separating the two full g intervals would separate 0 and `2v` strictly (again it cannot be common). Its endpoint between them must therefore be in `[1/(2u),2v−1/(2w)]`. The other endpoint would have to be both on the arc from `2v` to `Y_u` and on that from `2v−Y_w` to 0, disjoint even with endpoints included. This excludes separation, including a possible contact at a g vertex. Take the common g tile on a chosen B slit as in §1. From O to the crossing in that tile, and from there to the terminal cell, the f tree forces exactly the two parts of P and the g tree uses a prefix and suffix of the two short itineraries. The extra f letters are not used; the price is charged only for g. The output costs at most three g switches, hence has winding one.

Conversely at (1), `2t/q` is the vertex of `A^s B^t` at argument 0. Its y coordinate `2v−1/(2w)` lies strictly in `(2v−1,2v)`, giving the through-A price ≤1 by SPLICE §13. Similarly for w, so (6) holds. The congruence fixes v modulo p. The common f B slit at position `r_u+(p+1)/2` (its endpoint has denominator `1−2u(2i−1)` at position i) cannot be crossed, so `v≤r_u+(p−1)/2`. Thus no wrap by p in `v=r_u+r_w`. This proves (5).

## 4. Forcing the missing part of the run: sharp leading coefficient 3/5

Let a length-l approach at u mean a directed route from O through just `A^u B^l`, with **at most one switch** on g through that last B. No next A is required. This is equivalent to

    Y_u > 2l−1.                                                     (7)

Indeed the f exit has shadow `((2u−1/(2l−1))/p,2u/p)` in normalized g coordinates. Apply SPLICE §13's convexity proof: a tile crossing it contains a vertex strictly inside, and a geodesic toward such a vertex supplies the indicated f prefix. The initial g tile has no such vertex. Use the maximum of §3.

**Short-approach theorem.** For any candidate `(u,v,w)` as in §0, if there are length-`⌈3v/5+1/2⌉` approaches independently at u and w, the full pair exists at winding one. Thus one need not even have the last B labels available when testing the antecedent. A sufficient condition is `Y_u,Y_w≥6v/5`, implied by the stated lengths via (7). For `Y_u,Y_w>v` the only alternative to winding one has **no positive partner at all**, and requires opposite parities of `J(u),J(w)`.

**Proof.** For any candidate v, (6) already gives winding one: §3's equality argument and strict splice use only those inequalities and the candidate congruence, not `v=r_u+r_w`. The no-wrap bound in §3 then forces that equality. Suppose `Y_u,Y_w>v` and (6) fails, say on the u side. Write

    u:  S,E,J,c,       a=2S J−1,     Y_u=a/c,
    w:  S′,E′,J′,c′,   b=2S′ J′−1,   Y_w=b/c′

using §3's construction on each side, with c and c′ denoting its two values of C. In particular

    c=2u a−pJ,       p=E a−c(a+1)/J,       0<c<E,
    c′=2w b−pJ′,     p=E′ b−2S′ c′,        0<c′<E′.

Strictness of `c<E` follows from `(E,2u)=1`, `E≡3 mod 4`; likewise at w. We have `a>c`. If J=1, `c=E−2u<2u` since `E<4u`; thus `p=2u a−c>ca`. Otherwise

    p > ca(1−1/J) ≥ ca/2                                            (8)

since `E−c≥1` and `a>c`. In both cases `c<p`, whence `(a,c)=1` by `c=2u a−pJ` and `(a,J)=1`.

The defect on the u side gives two positive integers

    G=2vc−a,       κ=(2wG−c)/p = 2t a−qJ,

with `G<vc<a` and G odd. Put `η=2S′ κ−G` (odd) and `μ=G J′−b κ=(b c−G c′)/p>0` since `b/c′>v`. Then

    c=E′ κ−2w η=E′ μ+η c′,      G=b η+2S′ μ.

* For `η<0`, `2w<c`, so `p κ=2wG−c<ca<2p` and `κ=1`. Thus `p=W G−d c` with `W=2w<c`, `d=1`.
* For `η>0`, `ca>cG>E′ b μ η>p μ η`, so `μ=η=1`. Thus `p=W G−d c` with `W=E′<c`, `d=2S′`.

In either case `p<cG<ca`, excluding J=1. Also

    (J(E+W)−c) a = c(2Jv W−Jd+1).

Hence `J(E+W)/c` is an integer. It is **exactly `2J`**: (8) gives `W>c(1−1/J)`; and `p<ca−c` gives `E<c(1+1/J)`. Use `E>c` and `W<c` for the other two strict inequalities.

So `E+W=2c`. This rules out even `W=2w`. In the other case `E≡W≡3 mod 4` gives c odd; `c′=c−W` is even. Hence J is odd, at least 3, and J′ even. Both sides of (6) cannot fail: the same argument at w would require the opposite parities. From (8) and `p<cG` we conclude

    Y_u < (2J/(2J−1)) v ≤ 6v/5,                                     (9)

proving the sufficient threshold.

For **any** positive partner, not assuming its winding, SPLICE §1 forces `Q=H P H⁻¹` with `H=[[0,1],[p,0]]`. Its second column is `(−2t,−q)`, so `x=Q(0)=2t/q`. By failure of (6), `a_u<x<2u/p`, whence `1/J < 2S−1/x < E/(2u) < 1/(J−1)` by the strict ceiling in §3. For a positive partner starting `A^s`, the negative even expansion of x through its last B-run has first digit `2s` and residual `2s−1/x∈(0,1)` (SPLICE §6.1), forcing `s=S`. But the displayed interval is a forbidden even gap for the residual (SPLICE §13), since `J−1` is even. This proves the alternative.

**Sharpness in the leading coefficient (fixed additive constant).** For any `0<λ<3/5` and fixed additive constant β, at infinitely many primes `p≡1 (840)` there are candidates having both length-`⌈λv+β⌉` approaches and `χ_p(4uv−1)=−1` but **no** positive partner. These are false positives for these candidates only; they say nothing against other words at the same prime.

Take a sufficiently large fixed `φ=840m−5`, set `u=φ+5`, and vary v with

    p=4v u φ/5−φ−4    prime,           w=(p+φ)/4.

The progression is reduced since `φ+4` is odd and coprime to φ and u; use Dirichlet. Here `p≡1 mod u`, `p≡−4 mod φ`, and `φ(4uv−1)=5p+4u`. Hence `w(4uv−1)≡u mod p`, with all size conditions for large v. The sign is `χ_p(u φ)=−1` by reciprocity and the supplement at 2. At the two ends,

    S=v φ/5,  E=φ+4,  J=3,       c=φ+2,    Y_u=(6v φ/5−1)/(φ+2),
    S′=1,     E′=φ,   J′=2v u/5, c′=2,      Y_w=(4v u/5−1)/2.

These satisfy (7) for the asserted lengths by taking φ large enough, then v large. Both Y's exceed v, but (6) fails on the u side, so the alternative applies. Thus even a subcritical pair of overlapping approaches (`λ>1/2`) with the right sign need not admit a splice.

**Residual gap.** I cannot force the order (5) or the two 3/5 approaches at any one candidate at every prescribed prime. The widths remove the unknown v only after a *two-sided* order test. At (4) the missing one-sided approach in §2 is still equivalent to making `t|vw` for the candidate: then `t|u+w`, so (1) follows. FLOW §18's supports do not by themselves guarantee the M exits or ordered crossing segments. No new reachability estimate is used.
