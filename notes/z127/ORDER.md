# ORDER — the least corner product and the order of the arms

## §0

Result: Repeated exact charts on one return are ordered even at **formal letter cuts**; at the unrestricted odd minimum all its chart-and-sheet pairs are distinct. Least-J contacts at one chart and sheet form a noncrossing forest. On the canonical arcs of **all** least-J odd-winding minimizers, true crossings are opposite-sheet in strictly reversed order. No asymmetric arc crosses its star. At any positive winding, reflection descent in two colors reduces the entire orbit to one portal leg up to exchange; its least O-returns need at most one more cut. At 1009 two folds take an unpaid J of 529 to a paying 64 at winding three.

Label: PROVED rel. [EISEN](../z114/EISEN.md) §§5,6,8,10,13 (positive cone, character, realization, cost and the two portals), [SPLICE](../z120/SPLICE.md) §1 (normalized tapes, relative charts), [TILT](../z124/TILT.md) §1 (continuants and rectangle positivity), [CURL](../z123/CURL.md) §1 (polar angle), [SWITCH](../z121/SWITCH.md) §2 (projected portals). §2 forest uses [DIAMOND](../z126/DIAMOND.md) §7 for the last four-cycle. §§4–6 also use [MINWIND](../z115/MINWIND.md) §1 (cross legs and K4) and DIAMOND §4 (fixed-product test). Elementary hyperbolic geometry. The first, order-only clause of §1 needs just the algebra and TILT §1's positivity and rotations; the second uses CURL §1 and SPLICE (1) for the angle and sheet.

Scope: At one prime `p≡1 (4)` unless stated otherwise. The second clause of §1 is automatic at r=1, nontrivial only at a hypothetical unrestricted odd minimum `r≥3` (Type II absent). No such prime is known or tested. The orbit descent changes the product, **not** the winding. No forcing of a second return, winding one, Type I or ES. No averages, parity-for-class substitution, or priority claim. The actual tied-modulus checks surviving the descent include the divisor of `1+4pJ` modulo `4J/s` with `s²` the greatest square divisor of J (§6).

Review: Cross-model [Opus A](../../data/z127/xreview/REVIEW_ORDER_OPUS.md), `a51556321`, ACCEPT-WITH-FIXES on `15512fde2` §§0–1 by reading and bounded exact-integer replays (including formal cuts at 9, 25 and 4545; no nontrivial r≥3 sheet test, no upstream re-audit). R1–8 addressed below. Subsequent changes not covered by that review.

Triage: NULL (structural)

STATUS delta: none

| Screen | Here |
|---|---|
| F1 odd squares | The odd input uses the nontrivial sheet character of EISEN (5), unavailable on units at an odd square. The order-only clause of §1 still holds there. |
| F2 numerator 8 | Two width-two shears give four. The extra parity condition for 8 in EISEN §6 is not imposed or preserved; no 8-payment at 241, and 131 outside the prime class. |
| F3 composites | The prime overlap graph and character supply are used at primes. The order-only clause of §1 holds also at 4545, which admits a formal odd three but no formal one ([MIN](../z126/MIN.md) §4). |
| F4 restricted | Winding one at O pays full Type II, not just ★ or symmetric `II₁`. At 3361 the unrestricted minimum is one despite the `II₁` miss. No bound on a symmetric or specified-center minimum is assumed. |

## 1. No inverted self-meeting

Use normalized positive tapes F,G with `H F=G H`, where

    A=[1,0;2,1],   B=[1,−2;0,1],   H=[0,1;p,0],   E=[0,1;1,0].

Each nonempty return has both tapes starting and ending A and using B. Its winding ν is one quarter the total switches. Use the actual SL₂ lifts of words. At **any** two prefix lengths in letters, write `f,g` for the prefixes and `N=g⁻¹ H f` for the chart (`E N` in the original coordinates). Projective equality of these charts suffices for exact equality by the upper-right entry mod 4. A matching pair of charts permits exchanging the continuations. Compare [DIAMOND](../z126/DIAMOND.md) §7 and [TIES](../z126/TIES.md) §§9–10; there is no overlap or retiming condition here.

**Theorem.** On one return, at any cost, two cuts with the same chart are coordinatewise ordered. This includes formal returns at any odd level >1. At prime p and the least **odd** winding r, even allowing a meeting at the base, the *chart-and-sheet pairs* are injective on the entire letter grid of each return. The sheet of a cut is its lift from the initial O to the χ cover, algebraically the class `ker(χ) f` for `ker(χ)≤Θ` from EISEN (5); thus two sheets at a common chart agree iff `χ(f₁ f₂⁻¹)=+1`. This differs from the overall matrix sign.

This is identity matching only. It empties the shifted single-return same-sheet subcase of DIAMOND §7. It does not extend the image tests of TIES §§9–10 beyond physical cuts: see its example at 13 for incomparable formal τ-image cuts.

**Insertion calculation.** For a positive nonempty word W let `K(W)` be the negative continuant of its run lengths doubled; let `k(W)` omit both exterior digits when W is mixed from A to A. These are `|W₂₁|,|W₁₂|` respectively for such mixed words. Duplicating any nonempty consecutive block of a mixed A-to-A word strictly increases K and does not decrease k. For a pure block this just lengthens a run. For a mixed block split it as `X₁ X₂` at an internal switch. Doubling inserts `X₂ X₁` at that switch, keeping the old runs intact. Inserting a digit 2 into any gap strictly increases a continuant: dividing the gain by the two flanking continuants gives `(1−u)(1−v)>0`, with u,v the ratios obtained by deleting the nearest digit on the respective sides (zero at a missing side). Increasing a digit also strictly increases the continuant by the positive cofactor.

Conversely suppose that **deleting** a nonempty block X from a mixed A-to-A word, still leaving such a word, does **not** decrease K. Both flanks must be present with the same adjacent letter: otherwise adding X back just inserts digits or increases old ones. Write the two flanking doubled powers as a,b, and let U,V be the lists strictly outside those flanks. Set `u=K(U minus last)/K(U), v=K(V minus first)/K(V)` (zero for a missing list), and `L=a−u>1, R=b−v>1`. After dividing out `K(U)K(V)` the deletion result is `L+R` by merging. If X only extends that run it cannot qualify. Otherwise the recurrence absorbs each deleted-neighbor ratio into the next digit, so using the same determinant definition at real endpoints the original gives

    K(L+e, S, R+h),

with e,h nonnegative even extensions of the flanks, and S the remaining nonempty list of doubled digits of X. The same insertion monotonicity holds inside the two real endpoints greater than one (the ratios stay below one). If `e≥2` this is at least `K(L+2,2,R)`, exceeding `L+R` by `2(L+1)(R−1)`; likewise for h. If any entry of S is ≥4 the excess is at least `4LR−2(L+R)>0`. Hence X consists of an **odd** number of alternating single letters, both ends opposite the common flanking letter.

**Proof of theorem.** Suppose the cuts are incomparable. At their coordinatewise meet let the chart be N; write X,Y for the nonempty intervening blocks on the two tapes. Equality says

    N X = Y⁻¹ N.                                                     (1)

Recombine. The two outputs double X and delete Y, or delete X and double Y. A doubled block survives, so neither output tape can be empty (the equation and freeness would force both empty). Both outputs are mixed A-to-A by SPLICE §1. Even formally, pure powers are impossible by conjugation and freeness, and an initial B on F would give opposite signs in the second column, `|F₁₂|>|F₂₂|`. Then G has opposite signs in its first column with `|G₂₁|=p|F₁₂|>|G₁₁|`, impossible since opposite signs require initial B and hence a dominant top row, by continuants. Reverse to exclude terminal B. On every return `K(F)=p k(G)` and `K(G)=p k(F)` by the matrix equation. Duplication on either tape therefore implies nondecrease of the **full** continuant on deleting the other block. By the calculation, X and Y are alternating unit blocks and the meet and both cuts are complete-run cuts. Both flanks exist on each tape: at the meet each run count is at least one, at the ends of the blocks at least one run remains. Thus all three cuts are in TILT's positive rectangle and in particular x at the meet is positive (unlike the initial x=0).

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

## 5. Both colors together: reduction to one leg and at most one cut

Allow O-to-opposite-portal legs as well as returns at the **same** positive quarter-switch cost ν. In this section E in the matrices is still the exchange matrix, not the name of the opposite portal. Write the two normalized words `F,G` as in §1. The endpoint chart N is H on a return, and `H′=[0,p;1,0]` on a cross leg, by [MINWIND](../z115/MINWIND.md) §1. On a cross leg represent the terminal edge by `X α`, `X=F S` up to sign, an element of Γ in the U coset: `H F=G H′` gives `p|F₂₂`, and `S α=α`. The entries of `F S` have one strict sign by the A-to-B continuant formula. Thus `ad=1+bc`, `D=arcosh(1+2bc)` and (4) still apply to this X. Use **distance**, or equivalently `bc/p`, as price; this last number equals `4J` on returns and is `3 mod 4` on cross legs (a,d even).

Let `W₂` be generated by **all** mirrors of §4. Use the orbit of the terminal edge in the upper half-plane, with the initial α fixed. The following exhausts the **directed** words of minimum distance among the O-returns at cost ν in any one such orbit. In particular it works for an orbit supplied by any one leg, without a paid O-return given first.

1. Starting with the supplied leg or return, keep folding at **any** strictly separating wall, of either color, until none remains. This terminates with one word pair C unique up to τ. Each fold lowers distance and preserves ν; it need not preserve which portal is reached.
2. If C ends at O, just C and its exchange attain the least distance.
3. Otherwise, write `C=(f h,g k)` at each formal letter cut. Keep it iff the **original** chart `M=E g⁻¹ H f` has equal diagonal entries. For each kept cut form

       (f ι(k), g ι(h)),        ι(A)=B, ι(B)=A.                       (6)

   All outputs are O-returns of cost ν. Take the least distance among them and include tape exchange. This gives exactly the minima asked for. **If no cut passes, there is no such O-return anywhere in the orbit.** Arbitrarily many reflections, even through nondirected intermediate configurations, add nothing to this existence test.

**Chambers for both colors.** The mirrors are invariant as an arrangement under the extended group generated by Γ and T, and their color is invariant since the U coset gives a homomorphism to `ℤ/2` taking T to 0. If two mirrors intersect then they are perpendicular: their product fixes a point and its square is in the torsion-free Θ. At most two pass through any point, since same-color mirrors are disjoint. The reflection group acts simply transitively on open chambers again. Here is a proof allowing intersections. As before all chambers are reached using the side reflections of one chamber and these generate every wall reflection. For a path across walls take the successive actual wall reflections applied in the order crossed. The resulting isometry depends only on the two chambers: a backtrack cancels, and passing a vertex interchanges commuting reflections. These moves suffice by contracting a closed path in the upper half-plane (in the Klein disk triangulate a filling generically against the locally finite straight lines; the small circuits around the crossed vertices are the only face relations besides backtracks). A product of side reflections, read by successive right multiplication starting at the chosen chamber, is exactly this isometry for the resulting gallery, by conjugation. This proves freeness on chambers.

Each terminal edge meets just its own white wall perpendicularly, so has two incident chambers. The minimum number of walls between a chamber incident to α and one incident to the terminal edge is precisely the number of strict separators. Indeed choose points on the two edges on facing sides of the respective incident walls, or both on the same side if the incident wall coincides. All other walls either separate the edges strictly or are on the same side of both points. A generic segment between the two chambers realizes exactly these separations. Thus with no strict separator the chamber pairs overlap. As in §4 this gives a unique terminal edge up to T in the whole orbit. Each such edge determines its representative in Γ uniquely: the stabilizer of α in Γ is trivial (diagonal would be identity projectively, anti-diagonal impossible by the level condition). Hence it determines the reduced positive words by the tile trees. T acts by exchange. Reduction from any directed input stays directed by §4, with strictly decreasing positive integer `bc/p`, proving 1–2.

**One black cut.** If the reduced edge is of opposite-portal type, a least O-return in the orbit, if one exists, has no white separator and exactly one black one. Otherwise §4 would give a drop at O or the chambers would already overlap. Reflecting across the unique separator makes the chamber pairs overlap, since the incident chambers chosen above are adjacent. Thus the new cross leg is C up to τ. At its fold the cut is available with **identical** incoming pieces on the old and new paths; the folded sector has original chart fixed under `U τ`, i.e. `M=[a₀,b₀;c₀,d₀]` with `a₀=d₀` since that action interchanges just the diagonals. At a slit vertex use the common pre-sector as before. The fold swaps the tapes in the remaining portion and interchanges letters on each. Doing this again reconstructs the O-return by (6).

Conversely no physical realization of a cut is needed to verify (6). At a passing chart `N=g⁻¹ H f` we have `N ∼ S (p N⁻¹) S⁻¹` projectively. Thus replacing `(h,k)` by `(ι(k),ι(h))` takes endpoint `k⁻¹ N h=H′` to `S (p (H′)⁻¹) S⁻¹ ∼ H`. This is actual closure by the mod-4 lifts. Only the two seams can alter the total switch count, by at most two, and both totals are multiples of four, so ν is unchanged. The new terminal edge is `f S k α`, obtained from `f h α` by `f S N f⁻¹=f S g⁻¹ H`. This is a black reflection: the trace of `S N` vanishes, forcing the lower-left entry of `f S g⁻¹` to be −p times its upper right, and the multiplier reduces to S modulo 2. Thus all the outputs really lie in the same orbit. This proves 3. ∎

**The base of this reduction.** At ν=1 with C a cross leg, put it in MINWIND §1's form with short tape first, using **undoubled** powers

    F=(L,B₀),    G=(u,v,w,t),   L=(4vw−1)t−v,    B₀=(4vw−1)u−w.

For this C the entire test (6) is just

    u | wt   or   t | uv.                                            (7)

Indeed in an output both tapes have three runs A-to-A. The long-tape cut is therefore between the end of u and the end of w, inclusive (otherwise a retained prefix or transformed suffix already has four runs). If the cut is after `A^u B^j`, `0≤j≤v`, and on F after `A^i`, then the outputs are `(i+v−j,w,t)` and `(u,j+L−i,B₀)`; by EISEN (7), `u|wt`. If `j<v` one cannot cut beyond L on F since it would leave more than three runs. If the G cut is after `A^u B^v A^k`, `0≤k≤w`, and on F after `A^L B^i`, the outputs are `(L,i+w−k,t)` and `(u,v,k+B₀−i)`, giving `t|uv`. With `k>0` cutting before the end of L is impossible for the analogous reason. Conversely for `u|wt` choose `i=(p−1)/(4u)=L−wt/u` and `j=0`: the original chart has diagonal entries 1,1. Reverse the leg with simultaneous letter interchange to treat `t|uv` (the reversed leg starts O in the exchanged portal convention; equivalently the chart is reflected then conjugated by S, preserving diagonal equality). Thus this channel at one on a reduced K4 is **the anchor on that specific K4**, not the mixed double-divisor supply from two different legs in MINWIND §5.

**Sharpening: no reduction hypothesis on K4.** In fact the **entire two-color orbit of any given cost-one cross leg contains a cost-one O-return iff that original K4 passes (7)**. This rules out creating an anchor there by first changing to any number of other legs in the orbit, not payment via a different orbit. For example `(u,v,w,t)=(4,9,11,14)` at `87721` from MINWIND §2 cannot pay this way (`4∤154, 14∤36`), irrespective of other K4's at this prime.

To prove it, it suffices to show that folding at a white wall preserves the truth of (7) for cross legs of cost one. If during reduction there is a first black fold, the preceding cross leg passes (6) by the pre-sector argument, hence (7). Otherwise use (6) on the fully reduced cross leg. Conversely any leg passing (7) gives (6) without first reducing it: neither implication between (6) and (7) used reduction.

At a white fold exchange just the remaining tapes at the common chart with τ. Up to reversing both lists while interchanging letter names we can assume the long-tape cut is at or before the end of v. This reversal starts at O again by applying U after ρ, preserves the white test since these symmetries commute with τ downstairs, and interchanges the two clauses of (7). Each output has one short and one long tape by the cost-one cross-leg dictionary. Here is the full case check, with f still denoting the prefix of the short tape. Neither prefix can be empty in a nontrivial exchange: `f g⁻¹∈Θ` would force the other prefix's lower-left entry zero mod p. It is twice a positive integer ≤`max(L,u)<p`: the initial B power after A does not change it, and `p=4uL−s` with `s=4wt−1<2L` since `L=vs−t`.

* If both prefixes are pure A, equality with τ forces identical lengths from the off-diagonal entries of the chart. If the short tape has already used B while the long prefix ends strictly before u, its new tape would have six runs. For `f=A^i`, `0<i<L`, and long prefix `A^u B^j`, `0<j<v`, both outputs would have four runs. None gives a nontrivial move.
* For `f=A^L B^i` and long prefix `A^u B^j`, `0≤j≤v`, the new lists are `(L,i+v−j,w,t);(u,j+B₀−i)`. If `i+v−j=0` or `j+B₀−i=0`, there is no such cross leg by the dictionary. Thus after putting the short tape first the new K4 is `(L,v′,w,t)`, `v′=i+v−j`. Put `s=4wt−1`. Then `L=vs−t` and **`u=v′ s−t`** from the new short tape. Both L and u exceed wt since `s−t>wt`. And `t|uv` iff `t|Lv′` since `s≡−1 mod t`. This preserves (7).
* The remaining case `f=A^i` with `0<i<L` and long prefix `A^u B^v` becomes the preceding case under the same reversal with letter interchange.

This proves the sharpening. It concerns cost one and a specified reflection orbit, not arbitrary swaps between different K4 inputs.

## 6. A change to a paying product at three

An illustration, no census or selection claim. At the hard-class prime `p=1009` take undoubled powers

    (1,1,1,1,1,5,422) ; (422,5,1,1,1,1,1).

The first matrix up to sign is `[38819,46;46414,55]`, the words pair by direct multiplication and the winding is three. Its `J=529` fails DIAMOND §4 (3): `1+4pJ=5·11²·3529`, with 3529 prime by trial division through 59, and the divisor residues mod 92 are `1,5,11,29,33,37,53,55,67,73,87`. The pair is not obtained by concatenation at O: before the last A-run the successive f bottom rows have first entry of magnitude below p and nonzero (after the first A it is 2); during the last run it changes by `±110`, invertible mod p, hitting zero mod p just at the end.

The two hits in (4) are black: `(l,m)=(5,6),(281,336)`. For a short check `z=46m−55l` has `|z|≤1` and `m | 1009 z²−55²`. At zero `(m,l)=(55q,46q)` with q forced to be one since `m|1009 l²−1`, but then the residue of that integer mod 55 is 53. For `z=±1` the divisors m of `2016=2⁵·3²·7` with `46m≡z mod 55` give only `z=1, m=6,336`. Applying the first fold and then the transformed second gives

    [38819,46;46414,55]   →   [850,711;1009,844]   →   [13595,16;16144,19].

For example at each step replace X by `[a₀,l;−pl,m] H X H⁻¹` up to sign with `(l,m)=(5,6)` then `(91,108)` in (5). The prices `bc/p` are `2116,711,256`. Now `J=64`, and `1+4pJ=2719·95` with both factors −1 mod 32. The one-turn refit is `(3,8,85);(85,8,3)` by EISEN (7). Thus the output is full II via a changed product, not by transfer of a paid factor from the input. This prime was selected from soluble examples; its unrestricted minimum is **one**, not three.

## 7. Gap

The order rules do not exclude genuine *noncrossing* chart meetings. In particular (2) forces the cheaper ordering, not a new supply of four arms in the other ordering. Nor does a true opposite-sheet crossing have to occur. A concrete test at a putative minimum three is to take the fully reduced pair C of §5, which may end at either portal. If it ends opposite and has a passing cut, use **all** (6), not only the price winner. Must one of their products pass DIAMOND (3), or can C be compressed to a four-switch cross leg passing (7)? This asks for new divisibility, not just another fold: even minimizing price over all reflections retains the same quarter-switch total. I cannot force this or exclude a reduced singleton up to τ at O. No conclusion on ES.
