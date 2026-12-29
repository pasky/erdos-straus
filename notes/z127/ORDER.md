# ORDER — the least corner product and the order of the arms

## §0

Result: On one positive return, repeated exact charts are ordered even at **formal letter cuts**; at the unrestricted odd minimum all its signed charts are distinct. At a signed chart the least-J contacts form a noncrossing forest. On the canonical geodesics of **all** least-J odd-winding minimizers, true crossings are confined to the opposite sheet in strictly reversed order. In particular no asymmetric minimizer crosses its star, and a symmetric one is simple.

Label: PROVED rel. [EISEN](../z114/EISEN.md) §§5,6,8,10,13 (positive cone, character, realization, cost and the two portals), [SPLICE](../z120/SPLICE.md) §1 (normalized tapes, relative charts), [TILT](../z124/TILT.md) §1 (continuants and rectangle positivity), [CURL](../z123/CURL.md) §1 (polar angle), [SWITCH](../z121/SWITCH.md) §2 (projected portals). §2 forest uses [DIAMOND](../z126/DIAMOND.md) §7 for the last four-cycle. Elementary hyperbolic geometry throughout.

Scope: At one prime `p≡1 (4)`. A property of all positive returns and a restriction at the *unrestricted* minimum, not a way of forcing a second return, winding one, Type I or ES.

Review: none

Triage: NULL (structural)

STATUS delta: none

| Screen | Here |
|---|---|
| F1 odd squares | The odd input uses the nontrivial sheet character of EISEN (5), unavailable on units at an odd square. |
| F2 numerator 8 | Two width-two shears give four. The extra parity condition for 8 in EISEN §6 is not imposed or preserved; no 8-payment at 241, and 131 outside the prime class. |
| F3 composites | The prime overlap graph and character supply are used at primes. The continuant calculation alone would not exclude 4545's odd three without a formal one ([MIN](../z126/MIN.md) §4). |
| F4 restricted | Winding one at O pays full Type II, not just ★ or symmetric `II₁`. At 3361 the unrestricted minimum is one despite the `II₁` miss. No bound on a symmetric or specified-center minimum is assumed. |

## 1. No inverted self-meeting

Use normalized positive tapes F,G with `H F=G H`, where

    A=[1,0;2,1],   B=[1,−2;0,1],   H=[0,1;p,0],   E=[0,1;1,0].

Each nonempty return has both tapes starting and ending A and using B. Its winding ν is one quarter the total switches. Use the actual SL₂ lifts of words. At **any** two prefix lengths in letters, write `f,g` for the prefixes and `N=g⁻¹ H f` for the chart (`E N` in the original coordinates). Projective equality of these charts suffices for exact equality by the upper-right entry mod 4. A matching pair of charts permits exchanging the continuations. Compare [DIAMOND](../z126/DIAMOND.md) §7 and [TIES](../z126/TIES.md) §§9–10; there is no overlap or retiming condition here.

**Theorem.** On one return, at any cost, two cuts with the same chart are coordinatewise ordered. At the least **odd** winding r, even allowing a meeting at the base, the *signed* charts are injective on the entire letter grid of each return. Here the signs at a common chart agree iff `χ(f₁ f₂⁻¹)=+1` in EISEN (5).

**Insertion calculation.** For a positive nonempty word W let `K(W)` be the negative continuant of its run lengths doubled; let `k(W)` omit both exterior digits when W is mixed from A to A. These are `|W₂₁|,|W₁₂|` respectively for such mixed words. Duplicating any nonempty consecutive block of a mixed A-to-A word strictly increases K and does not decrease k. For a pure block this just lengthens a run. For a mixed block split it as `X₁ X₂` at an internal switch. Doubling inserts `X₂ X₁` at that switch, keeping the old runs intact. Inserting a digit 2 into any gap strictly increases a continuant: dividing the gain by the two flanking continuants gives `(1−u)(1−v)>0`, with u,v the ratios obtained by deleting the nearest digit on the respective sides (zero at a missing side). Increasing a digit also strictly increases the continuant by the positive cofactor.

Conversely suppose that **deleting** a nonempty block X from a mixed A-to-A word, still leaving such a word, does **not** decrease K. Both flanks must be present with the same adjacent letter: otherwise adding X back just inserts digits or increases old ones. Write the two flanking doubled powers as a,b, the more distant ratios as u,v, and put `L=a−u>1, R=b−v>1`. After dividing out the two distant continuants the deletion result is `L+R` by merging. If X only extends that run it cannot qualify. Otherwise the original gives

    K(L+e, S, R+h),

with e,h nonnegative even extensions of the flanks, and S the remaining nonempty list of doubled digits of X. The same insertion monotonicity holds inside the two real endpoints greater than one (the ratios stay below one). If `e≥2` this is at least `K(L+2,2,R)`, exceeding `L+R` by `2(L+1)(R−1)`; likewise for h. If any entry of S is ≥4 the excess is at least `4LR−2(L+R)>0`. Hence X consists of an **odd** number of alternating single letters, both ends opposite the common flanking letter.

**Proof of theorem.** Suppose the cuts are incomparable. At their coordinatewise meet let the chart be N; write X,Y for the nonempty intervening blocks on the two tapes. Equality says

    N X = Y⁻¹ N.                                                     (1)

Recombine. The two outputs double X and delete Y, or delete X and double Y. Both are positive returns since a doubled block survives. On every return `K(F)=p k(G)` and `K(G)=p k(F)` by the matrix equation. Duplication on either tape therefore implies nondecrease of the **full** continuant on deleting the other block. By the calculation, X and Y are alternating unit blocks and the meet and both cuts are complete-run cuts.

Let `i,j` count complete runs before X,Y, `u=i mod 2, v=j mod 2`, `S=[0,−1;1,0]`. Conjugate X,Y to start A by `S⁻ᵘ X Sᵘ, S⁻ᵛ Y Sᵛ`. For odd block length l the result is, up to sign,

    T_l = [l,l−1;l+1,l].

This follows by multiplication, including `T₁=A`. Thus (1) by absolute trace forces equal lengths l. The two signs are identical since the rotated words are identical. In TILT (2) notation `(d,x,y,z)` at the meet, the rotated relative matrix `Sᵛ E N S^(1−u)` is projectively `[y,z;d,x]`. Hence `S⁻ᵛ N Sᵘ` is projectively `[-x,d;−z,y]`. Intertwining `T_l` with its inverse in (1) gives

    y=x,       (l−1)z=(l+1)d.

Since `d>0` we have `l>1`; since `x>0` and `x²=p+dz`,

    x/d > √((l+1)/(l−1)) > (l+1)/l.

But the l consecutive f digits 2 give the positive label `(l+1)d−l x` at their end, impossible.

Finally for ordered distinct cuts the intervening segment is a nonempty circuit of strictly positive winding by [CURL](../z123/CURL.md) §1: the lifted polar angle increases strictly on every letter, also on formal charts; its increment on the circuit is the period in turns times `2π` by deleting it from the return and subtracting the two angle increments (allow the empty result). Equal sheets give even winding difference by [SPLICE](../z120/SPLICE.md) (1). Thus at the odd minimum deletion would leave a smaller odd return. ∎

## 2. Simultaneous order of all the arms

For the positive choice of sign `X=[a,b;c,d]` of a full first-tape matrix put

    J=bc/(4p),        ad=1+4pJ,        D(J)=arcosh(1+8pJ).

Here c includes the factor p. This is the J of DIAMOND §4. Let α be the imaginary axis. The distance between α and `Xα` is exactly `D(J)`: the latter endpoints are `b/d < a/c`, and for endpoints `0<u<v` the cosh of the distance is `(v+u)/(v−u)` (the common perpendicular has radius `√(uv)` about zero). Thus the shortest connector of these axes is an honest directed itinerary by EISEN §§8,10, since its endpoints are interior to the two specified open cells. We call it the **arc** of the return. It is not in general a piece of the translation axis of X.

At one signed chart take **all** distinct incoming prefix pairs I and outgoing suffix pairs V occurring there at the unrestricted odd minimum r. Each combination IV closes and costs r: two splices have positive odd winding with sum `2r` (SPLICE (1)). Ignore a starting or finishing chart with only one arm on one side when stating pairwise rules. In the common f coordinate put

    A_I=f_I⁻¹ α,        B_V=f_V α.

Each label `J_IV` is the distance price above between its two axes, even if the chosen cuts were not physical. Draw one vertex per axis in circular order at infinity. Here are details justifying the drawing.

On one tape, distinct incoming words cannot be suffixes of one another. Otherwise cancelling their common suffix, the extra initial word would represent `f_K f_I⁻¹ ∈ Θ=Γ(2)∩Γ₀(p)` up to interchanging K,I. A nonempty such initial word hits projected O, impossible internally by the SWITCH portal lemma. At the end it would have odd character, impossible on the same sheet. Equal f words imply equal g words by the chart. The reverse argument applies to two distinct outgoing words (reverse the full returns and the cuts; equality of signs persists because the full returns have the same character). This also works for formal cuts since the projected f tile belongs to the actual return.

Viewed from the common f tile, each incoming axis lies beyond an entrance slit, each outgoing one beyond an exit slit. Each such pair of axes, including two on one side of the assignment, has disjoint ideal endpoints: for two incoming ones follow their inverse words to the first divergence; by the preceding paragraph it exists, and the two possible entrance slits have disjoint closed exterior intervals. Similarly for two outgoing ones. A mixed pair has distinct endpoints by the positive full matrix. All these axes are omitted edges of one tessellation, so do not cross. Their exterior intervals away from the tile are disjoint, and the row/column colors in circular order occur in at most **four blocks** (the two entrances alternating with the two exits). The same argument deals with the trivial one-sided cases for the forest statement, which then just says star graph.

**Four-product law.** Write `J_ij` for the four combinations, `D_ij=D(J_ij)`. If `A₀,A₁,B₀,B₁` occur in that cyclic order or its reverse, then

    J₀₀ J₁₁ > J₀₁ J₁₀,      D₀₀+D₁₁ > D₀₁+D₁₀.                    (2)

The first inequality also holds with `1+4pJ` replacing J. Thus among two least-J inputs the assignment is forced whenever the two colors do not alternate. This is a **strict drop in at least one output** from two equal-J inputs in the wrong order. The order can be read on just one tape.

Indeed, the two joining perpendiculars of the crossing assignment must intersect: their four endpoints lie on the corresponding sides of the convex region left by the four exterior half-planes, in alternating order. Switching at the intersection makes two bent paths, proving the distance assertion. For products take primitive cusp columns at both ends of each axis, labeled by whether they are images of `0` or `∞`. Pairing the two 0's by the absolute determinant gives `|b|` for the full product, the two infinities give `|c|`; pairing unlike ends gives `|a|,|d|`. For any one of these four choices, the diagonal product of determinants is strictly larger than the off-diagonal product by the two-by-two Plücker identity on four alternating endpoints: the difference is the product of the two same-color absolute determinants. Multiply in pairs for (2).

For **alternating** colors the diagonal and off-diagonal products instead **add** to the same-color product, for each of the four choices. This case has no automatic chord intersection. The following exact direction test handles it as well as either order above. For `X=f_I f_V` chosen positive, set `L=f_K f_I⁻¹=[u,v;w,z]` and `s²=ab/(cd)`. Then changing I to K strictly lowers J iff

    uw s + vz/s  <  −2vw coth D(J).                                (3)

Indeed the change in ad is `uw ab+vz cd+vw(ad+bc)` and `√(abcd)=s cd`. This gives the entire row comparison by thresholding one starting height s, and by reversal the column comparison uses the terminal height. It is not necessary to know an order on representative matrices modulo sign. In fact `uw,vz>0` and `vw<−1`: strip the common f suffix of K,I. One remainder ends A, the other B, both start A. For the former the two columns have like strict signs except for the zero of a pure A power; for the latter they have opposite strict signs (the continuant formula). Multiplying the former by the inverse of the latter therefore gives two columns with opposite signs, each of one strict sign, and likewise on inversion. Now use `uz−vw=1`. Thus the lowering region in (3) is a single open interval in log height. For equal input price both thresholds on the right and left of an assignment are fixed before inspecting the opposite arms.

**Forest.** Retain only the edges of absolute minimum J among **all** r-returns, not the minimum at this chart alone. Draw them as chords. No two cross by (2). Every simple cycle of a noncrossing chord graph visits its vertices in circular order (otherwise a chord would separate the two parts of the remaining path). Thus such a cycle alternates the colors and has length at most four. The four-cycle is impossible by DIAMOND §7, which excludes a constant product at a genuine crossing. So even when there are many ties in each family, there are at most `#I+#V−1` retained pairs, and there is no closed chain of reassignments within this fiber.

## 3. Crossings in the surface, including opposite sheets

Now select **all** returns of least J at the unrestricted odd minimum r. Consider the open interiors of their arcs projected to `Y=Θ\ℍ`; a crossing means a transverse intersection, counting parameter pairs, not just common cells. Lift arcs from the positive sheet over α. The following are simultaneous:

1. On the signed cover the arcs are simple and pairwise disjoint.
2. Downstairs all crossings are opposite-sheet. On any two different arcs they are ordered **strictly oppositely**. Their number is at most `r−1`. On a single arc every two crossing pairs are nested; there are at most `(r−1)/2` pairs.
3. An asymmetric arc never intersects its star. A symmetric arc has **no self-crossing downstairs**. The only possible internal intersection with the reversed return is on the omitted edge of the opposite portal, at most once.

Here and below use the word symmetries of TIES §1: τ exchanges the tapes, ρ reverses both words, star is their composition. In Y these act by `1/(p conj z), −conj z, −1/(p z)` respectively, with traversal reversed for ρ and star. They preserve r and J, and take arcs to arcs by the perpendicular characterization.

**Proof.** There is no internal O cell on such a return by odd minimality, and the arc leaves its initial α at right angles and enters the terminal copy at right angles. In particular it has no other encounter with the projected α: the two end cells are convex and the only lift of this edge in each is the designated one. Tangential contacts in the interiors would give coincidence of the geodesics, hence of the whole arcs by extending up to the nearest α encounters. Opposite traversals are impossible by directedness; in equal direction the word pairs and parameters coincide, by the tile trees. Thus there are only transverse contacts to consider.

At an intersection one may exchange the tails: in the interior of a cell the common chart is immediate. On a slit or crossing vertex the two tangents traverse each incident slit in the same prescribed direction, so the sector just before the point is shared; both crossings can be charged after the exchange. This works also at several ordered cuts. In particular splicing gives true directed paths, not just an upper estimate on a formal switch count. Each result joins α lifts, so its arc length is at most the length used, **strictly less** at a bend. A same-sheet intersection would give two odd returns with total winding `2r`, hence each still at r and with sum of lengths strictly less than twice the least, impossible. This argument also applies to the two copies of a self-crossing.

At any two opposite-sheet intersections in the same strict order on both arcs exchange the **middle segments**. Again both outputs have odd winding of sum `2r`, with strict shortening. Equal parameters on just one arc cannot occur: the other two occurrences would then be on the same sheet. This proves reversal of order. Use this with two copies of one arc, listing both `(t,u)` and `(u,t)` at each self-crossing. An order-reversing involution of this finite list pairs the outside terms first, so the pairs are nested.

For the count let δ be the winding difference of the two prefixes at a crossing, measured by an integral period cochain as in EISEN §10. The two one-switch outputs have windings `r±δ`, positive even, hence δ is odd in `[2−r,r−2]`. Along the first arc δ strictly increases: the increment is the winding of the directed circuit using the intervening pieces of both arcs in their forward directions. It is positive by CURL §1 (or [MINWIND](../z115/MINWIND.md) §6); the circuit is nonempty, since two distinct intersections in one common lifted cell would require two crossings of two geodesics there. More explicitly if the pieces cross no slits, lift both from the first intersection in the same open cell, continuing the second one **backwards**; the second intersection in that lifted cell is unique since the open cell embeds, and the same before-sector convention handles a side or vertex. There are `r−1` possible odd values, and self-crossings use two each.

For either traversal-reversing involution σ compare P with `σP` of the same length D. Any crossing at parameters `(t,u)` gives one at `(D−u,D−t)`. This is an order-preserving permutation of the crossing list in first-arc order, hence fixes every pair. In particular the point is fixed by σ. Star is a half-turn at a fixed point (orientation-preserving nonidentity involution); its differential negates both directions, making the two tangents coincide after traversal reversal. This is impossible for a crossing, including when `P=σP`.

For ρ a fixed point off the common slits lies on the omitted edge of **both** tessellations. Indeed if it lies on a private slit then reflection must preserve the slit and fix both differently colored endpoints, hence fix its line pointwise; in the opposite open tile it fixes the omitted diagonal, impossible by colors. At a transverse slit crossing it would have to fix both lines, also impossible. In an open tile a fixing lift is just reflection in the omitted diagonal (conjugate the tile back by the level-two chart and use simple transitivity). Thus both diagonals coincide as lines. EISEN §13 leaves only the two portal edges, and α was excluded. There can be at most one encounter with the opposite edge by SWITCH §2 and convexity on a visit. ∎

## 4. A constructive descent without enumerating any other optimizer

In this section **fix any positive winding ν**. We can lower J even without knowing that ν is the least odd winding. In particular a ν-minimum of J means a minimum at this *exact* winding. For the input `X=[a,b;c,d]` of §2 form

    u=b/d,     v=a/c,      0<u<v.

Enumerate positive integers l,m satisfying

    (l−1/√p)/m < u < v < (l+1/√p)/m,       m < 2cd/√p,              (4)
    white:     l even, m odd, m | p l²−1;
    black:     l odd, m even, 2m | p l²−1.

Use either color. The bound is redundant by `v−u=1/(cd)`; there is no infinitary search.

**Fold theorem.** Any white hit or any two distinct black hits give a strictly smaller J by explicit multiplications, preserving the actual winding at O. A single black hit gives a directed O-to-opposite-portal leg at the same quarter-switch price, not necessarily a return. Consequently at a least J there are **no white hits and at most one black hit**. At a hypothetical least odd winding `r>1` this is simultaneous on all least-J pairs and requires no crossing hypothesis on those pairs. The white rule has a converse in its whole reflection orbit: exhausting the white drops gives a unique smallest representative up to tape exchange, even when allowing arbitrarily many white reflections not required to preserve positivity in between.

**Proof.** Write `T:z↦1/(p conj z)` with matrix H; its projective action preserves the two-tape orientation and exchanges the tapes. It normalizes Θ. Use also the color exchange `U=W₄` of EISEN §13. The group `Γ={g∈Γ₀(p): g mod 2 ∈ {1,S}}` is the union of Θ and its U coset. It takes the base edge to an O or opposite-portal lift respectively. T normalizes Γ by the explicit conjugation, and commutes with U modulo Θ. All these maps preserve the directed itinerary rule. In particular anti-isometries `gT`, `g∈Γ`, preserve the dual directions: the two systems are exchanged and the sense of the plane reversed.

All reflections of this form have matrices

    R = [a₀,l;−pl,m] H,       a₀ m = 1−p l²,                        (5)

since a reflection requires trace zero. The case `l=0` gives T itself. Otherwise their mirrors have real endpoints `(l±1/√p)/m`, normalizing `m>0`. Thus α meets **only its own mirror**, that of T, and perpendicularly. The same holds for any Γ-image of α since conjugating the set of reflections by Γ preserves it. A mirror strictly separating α from `Xα` is exactly a hit of (4), with color the coset of the multiplier in (5). Indeed a separating mirror is to the right of α and contains both ideal endpoints of `Xα` in its interior interval. The perpendicular arc crosses it. Conversely separation forces a transverse interior crossing. All mirrors here are locally finite: any compact set gives a lower bound on mirror radius, then bounds m and l.

Reflect the tail after crossing R. The new terminal edge is `R X α`, with completing matrix `R X T` projectively in Γ. It is an actual directed path: at a slit crossing use the same local sectors as in §3, since reflection fixes the point and takes the signs to themselves. The path has a bend (the crossing is transverse) so the new edge distance is strictly smaller. To reflect at two ordered crossings `R₁,R₂` of the original path, the second mirror after the first fold is `R₁ R₂ R₁`, giving terminal edge `R₁ R₂ X α`. The two black mirrors cannot intersect each other: their product lies in the discrete torsion-free Θ and would fix their intersection. The first bend therefore persists.

For clarity, the price assertion does **not** count switches separately on either side of a bend. In original charts `M=E N` use the CURL angle `arg(tr M+i(M₂₁−M₁₂))` with the lift on paths. Tape exchange takes M to `[M₁₁,−M₂₁;−M₁₂,M₂₂]`, and U conjugates by S; both preserve the angle including its interpolated edge increments (the corresponding letters are exchanged). At either portal the value is zero. Hence the total increment is preserved in each reflection. It is `2π` times quarter-switch cost on a portal leg too: concatenate the leg with its U image, use the O return formula, and divide by two, since the incident letters agree on each seam. This proves the claimed price and strict drop whenever the terminal edge is again of O type. In particular if a **supplied** four-switch cross leg has a black separating mirror it folds to actual II, in agreement with [MINWIND](../z115/MINWIND.md) §5. No such input is presumed.

**White orbit.** White mirrors are pairwise disjoint by the same torsion-free argument. Let W be the group generated by their reflections. They are permuted by W, and the complementary chambers in the upper half-plane form a tree under adjacency, since the lines are disjoint, separating and locally finite. W is simply transitive on chambers: the reflections in walls of a chosen chamber move it to all neighbors, and inductively generate all wall reflections by conjugation along the tree. A reduced product in these generators gives a nonbacktracking walk, hence cannot stabilize it.

Each edge `w X α`, `w∈W`, crosses just its own white mirror. It has two incident chambers, as does α. If the two chamber pairs do not overlap then a white mirror strictly separates the edges. Reflecting the second edge across such a wall lowers their distance, and leads in finitely many steps to overlap: in the tree it shortens the gap by at least one, or one can use the discrete distance values of distinct Θ-images of α. This geometric comparison does not require the intervening edges to give directed words. For the input directed pair the reducing steps **do** give directed words as proved above. By simple transitivity there are at most two resulting edges with overlapping chamber pairs, exchanged by T: prescribe one incident chamber at each end; changing the prescribed chamber at the target just composes on the right with the reflection fixing that target edge. The two distances are equal. A Θ-image of α has a unique Θ representative by the trivial stabilizer of α. This proves the uniqueness statement, including any competition elsewhere in the W-orbit. ∎

In particular the white conclusion prices **every** genuine single τ-fixed-chart exchange on the same pair, even a formal one: if `I V` and `τ(I) τ(V)` have matching prefix charts, write `f,g` for the two prefix words. Then `f g⁻¹∈Θ`, and `(f g⁻¹) T` is a reflection since `H f g⁻¹ H⁻¹=g f⁻¹` by the chart equality. Applied to the terminal edge this performs the swap with tape exchange. Unless I or V has identical tapes, the swapped pair is neither the original nor its exchange by cancellation. At the white minimum it therefore strictly increases J. More generally, if there are many white hits, one need not hope that an arbitrary change of J points down: (4) selects a strict drop and the orbit argument proves when there is no further one.
