# CURL — curvature and the sign of a first-half tie

## §0

Result: There is one saddle per regular tile, with every nonempty directed O-return retimable through two prescribed pure gates (§10); the tight sector index through π records **consecutive equal-residue divisors**, paying only via the classical opposite divisor at the same level; analytic ramification matches saddle counts by anti-switch component, and at almost all primes 1 mod 4 **no** one-turn based return visits any isolated saddle.

Label: PROVED rel. [EISEN](../z114/EISEN.md) §§5,6,8,10, [MINWIND](../z115/MINWIND.md) §§5–6, [WINDSEMI](../z116/WINDSEMI.md) §§5–6 and [LOAN](../z122/LOAN.md) §2 (median argument), [SWITCH](../z121/SWITCH.md) §2 and [THREE](../z122/THREE.md) §8. Elementary finite examples. R2 §§6–7 use the preceding geometry; §7 additionally [RAMIFY](RAMIFY.md) §§1–2 (at `47521c663`, single-tape gradient lemma), divisor degree of a meromorphic differential and the argument principle. §§8–9 do not use that analytic input; §9 uses Bombieri–Vinogradov, Brun–Titchmarsh, Mertens and the prime number theorem in fixed progressions. §10 routing lemma PROVED rel. §§1–3,6.

Scope: Prescribed prime `p≡1 (4)`; actual undeleted overlap graph, unsigned unless specified. No existence of a paying tie, winding one, Type I, ES or eventual ES claimed.

Review: cross-model [Opus R1](../../data/z123/xreview/REVIEW_CURL_OPUS.md) at `b59c1d8ad`, ACCEPT-WITH-FIXES (`80d659b04`, F1–7 addressed). §§1–5 by reading; independent replay in report appendix (exact geometry, floating shortest lifts, 14 primes through 3361, counts and first-half checks). No independent check of separate b,j and flux, component rule beyond π, upstream inputs or priority. The §2 component rule uses LOAN §2's inverted rectangle, whose interval monotonicity was reviewed only for plausibility there. §§6–10 not covered by this review.

R2 review: cross-model [Opus C](../../data/z123/xreview/REVIEW_CURL_OPUSC.md), ACCEPT-WITH-FIXES (`5201ae770`, F1–6 addressed). Reviewed §§6–9 at `f86063a4f` and §10 at `27ca23dc2`, final verdict on the latter, by reading; independent exact cell replay at six primes through 409, numerical analytic count for all compact cells at 13 and 29 and octagons at 41 and 61, and routing and §8 conclusion on 2,144 degree-one returns at 95 primes through 1200. No separate numerical §8 case split or §9 check, no upstream re-audit, §§1–5 interfaces only. R1 fixes at `0f5539d7c` postdate the R2 review object.

Triage: BARRIER-SCOPED (§§8–9); NULL for ES forcing (geometric structure, including §10 routing lemma).

STATUS delta: none.

| Screen | Use |
|---|---|
| F1 odd squares | The winding character of EISEN (5) forbids odd winding there. Equal-residue pairs have no such guarantee. |
| F2 8/131, 8/241 | 131 outside the prime class. At 241 or elsewhere the two width-two shears do not supply the extra even ET multiplier. |
| F3 4545 | The regular tile count and cusp flux use prime level (the two lifts of each cusp and two common trees). No passage from an odd loop to II at this composite. |
| F4 restricted | No ★ restriction; §5 includes 409. A cell with `h=π` would give `II₁`; at 3361, an `II₁` zero, there is no such cell, so a one-turn path passes π strictly on an edge. |

**Screen.** This is a fixed-p topological argument, not an average, short projected rewrite, fixed-trace menu, or sign test in place of divisor occurrence. Equal-residue collisions are only a *same-sign* inventory; §5 derives the exact class still needed. The starting potential does not use a winding-one donor. R2’s density statement is only a method test over p: it does not exclude other saddles or give a prescribed-p lower bound.

## 1. An angle with no flat edges

Use original charts, `A=[1,0;2,1]`, `B=[1,−2;0,1]`, `D=diag(p,1)`. A cell has relative matrix

    M=Y⁻¹DX=[a,b;c,d],       det M=p,      a,d≡1 mod 4,    b,c even.

Here X,Y are f,g prefixes from O (matrix D); normalized words are X and `S Y S` for `S=[0,1;1,0]`. Both are positive on a directed path. On M a step multiplies by A or B on the right or left. Always require the *open* overlapping quadrangles of EISEN §8. The matrix determines the cell (MINWIND §5). Conversely given X,Y as above with open overlap one can use the prescribed words: join generic points of the lifted initial and final cells by a geodesic. Both itineraries are the prescribed reduced words in their respective tile trees, so no common slit can have been crossed.

Use the polar angle, in radians,

    θ(M) = arg(a+d+i(c−b)).                                          (1)

The argument is nonzero as a complex input by positive determinant. Each directed edge advances this angle strictly, by less than π. Indeed linearly interpolate the shear. The complex input follows a straight segment; for a right A the cross product of its initial vector with its increment is `2(p+b²+d²)`, for a right B it is `2(p+a²+c²)`. For a left shear use the analogous row squares. Thus (1) lifts on any path. It gives a closed cochain on the dual complex: on a crossing diamond the two routes are homotopic through the two interpolated shear steps, one left and one right.

**Periods.** The increment around a based return is `2πν`. In fact, homotope the path with fixed ends by doing all f steps before all g steps, allowing the two independent interpolations in the group of real positive-determinant matrices. This gives `D X(t)` followed by `Y(t)⁻¹ D X(1)`; the latter path is equivalently the inverse of the traversal `Y(t) D` up to homotopy rel endpoints (use the rectangle `Y(t)⁻¹Y(s)D`). Here `D X(1)=Y(1)D`. The polar angle and the angle of the first column give the same degree, since the dot product of their defining vectors is `a²+c²+p>0`. Multiplication by D preserves the lifted open half-turn intervals of the first-column angle, and preserves their endpoints. Hence four times the turn is `Ω(X(1))−Ω(Y(1))` by WINDSEMI §§5–6's lifted-angle rule (`Ω=(Φ+2e)/3`), giving the assertion by EISEN (5). By strong connectivity this identifies all periods. In particular shortest lifted angles from O are legitimate integral shortest potentials after subtracting the endpoint branch and dividing by `2π`.

Write `h(M)` for the least lifted angle from O, starting at zero. On an edge `e:L→M` with increment `δ_e`, the integer

    σ_e=(h(L)+δ_e−h(M))/(2π) ≥ 0                                     (2)

vanishes exactly on **tight** edges, those on some shortest path from O. The tight graph is acyclic. The minimum over all nonempty O-returns, denoted m, equals the minimum slack on entrances of O. This is not the minimum odd degree r; no value of m is assumed. The Fricke star sends M to its transpose and reverses paths with traversal reversed, so the cheapest O-return through `M≠D` has degree `(h(M)+h(Mᵀ))/(2π)`. In (1), `θ(M)=π mod 2π` iff `M=Mᵀ` and `tr M<0`. A negative symmetric cell of THREE §8 has least symmetric degree with this midpoint `h(M)/π` (double a shortest prefix by its star); in particular `h(M)=π` gives `II₁` there. Minimizing over such cells is not the unrestricted odd minimization.

## 2. Two indices, one with the shortest-path defect

A corner at an interior crossing of the primal slits gives a diamond in the dual graph; call its opposite vertices the bottom and top according to the two-step direction. For a cell M form the graph on its incoming edges, joining two whenever they finish a diamond at M. This is a union of paths, possibly singletons: the incoming edges occur around the convex polygon M, with these links between consecutive incoming sides at transverse crossings, and there is at least one outgoing side. Let `k(M)` be its number of components. Use incidences with multiplicity. For the **tight** version use only tight incoming edges and link them only for a diamond tight on **all four** edges. Write `t(M)` for the resulting number. Thus `t(D)=0`, `t(M)≥1` elsewhere.

**Full index.** `k=1` except at exactly `p−3` cells with `k=2`, the saddles. Each f tile with no degree-one f cusp among its four vertices contains exactly one saddle, as does each analogous g tile. Thus the saddles match the regular tiles bijectively.

Indeed, for `V` cells, `L` dual edges and `C` crossings,

    Σ k = L−C,        V−L+C = χ(Z)=−(p−3).                          (3)

The first identity counts vertices minus links. For the second, Z of EISEN §8 is cut into disks by the private arcs, with their endpoints on two boundary circles, whose vertices and edges cancel. Equivalently the original surface has Euler characteristic `−(p+1)` by its degree over the thrice-punctured sphere, and compactifying six cusps then removing the two trees adds four. Among the `p+1` tiles of f, four are exceptional: the four vertices of its standard quadrangle give four distinct mod-p lines (the degree-one condition is that the bottom row kill that line). Inside every regular tile all opposite private slits are disjoint chords with ends in open sides: private g endpoints are G-type and couldn't be vertices of that tile. All four original sides are private. The tile starts with alternating in/out signs, four sign changes. Inserting a chord adds exactly two changes in the sum over new cells: at either endpoint the old side is split with its sign unchanged and the two copies of the chord have opposite signs. Thus the sum of `k−1` inside this tile is one, since the number of cells increases by one each time and k is half the sign changes there. Each k is positive by strong connectivity. Equation (3) leaves no other excess. The g proof is identical.

**Tight index.** View the positive support of (2) as a primal graph. Let b count its sources (occupied initial incidences on the source circle) and j its interior crossings with two occupied **outgoing** edges. Then

    Σ_{M≠D} (t(M)−1) + b + j = p−2.                                 (4)

The same formula holds with sink incidences and crossings with two occupied incoming edges. The **mass** of the source incidences, counting their integer weights instead of occupied ends, is `(p−1)/2`, and likewise at sinks.

Indeed (2) is a nonnegative integral representative of the dual class of ν, conserved at each crossing by the diamond equality. The boundary periods, hence flux, are those of EISEN §§5,8,10. If the support uses l edges and meets c interior crossings, then `l−c=b+j` by counting each edge at its start (`b+#two-out`, or at ends `#sinks+#two-in`; the numbers of incoming and outgoing *edges* at one crossing need not agree). Subtracting the l edges and c missing diamond links from (3) gives the tight index with these conventions.

**New tie vs retimings.** At any `M≠D`, t equals the number of components on shortest normalized word pairs when two pairs are joined if, on at least one tape, their last letters are both present and equal. In particular `t≤2` if all shortest pairs have both words nonempty. To see the component rule, first fix a word pair. On a given tape only one last edge is possible. If there are two possible last edges, one per tape, the two open neighbor cells in the lifted prefix grid and the common terminal cell are feasible, as is the fourth cell by the inverted rectangle of LOAN §2. Thus the slits cross and we have a tight diamond. Conversely a tight diamond supplies a shortest word pair able to use either entrance. Finally two shortest pairs with a common nonempty suffix on even one tape admit a common final edge after retiming: place their terminal lifts together and apply the two-tree median construction of LOAN §2 to the two initial cells and that terminal cell. The common suffix pair starts at the median overlap; join its interior to that of the terminal cell generically, giving the same last edge. This proves the rule. For the bound note that distinct components must have disjoint last-letter sets on each tape.

## 3. The first half-turn has no third run

On **every** directed path from O of lifted angle ≤π, both normalized tapes have at most two runs. Conversely, for a pair of the form

    X=A^u B^i,    S Y S=A^s B^j,      u,s>0,  i,j≥0,
    E=4us−p,   U=u−jE,   V=s−iE,
    M=[−E,−2V;2U,−Q],    Q=4iu+4js−4ijE−1,                         (5)

with actual overlap, the angle is ≤π precisely if `U+V≥0`. It is then shortest. If either tape is empty, the other is pure A or empty (SWITCH §2 portal geometry: over the base tile on one tape only translates by A occur on the other in normalized coordinates).

For the converse multiply out (5). In the real shear interpolation we may take both initial A powers first, then both other powers. The skew `c−b` first increases from 0 to `2(u+s)` and then moves linearly in `i+j` with slope `−2E`. Thus if the final skew is nonnegative the lift has remained in `[0,π]`, and if negative it has passed π. This also applies before appending a third run. An endpoint in `(0,π]` cannot be reached at any lower lift by strict increase.

Suppose the first third-run letter occurs on f, a right A. If `i,j≥1`, its new skew is `2(U+V−Q)<0`: before it `U+V≥0`, and if `U≥V` then `U≥0`, so `Q=4iU+4js−1>2U`; otherwise `V≥0`, so `Q=4jV+4iu−1>2V`. This is impossible. If `j=0`, put `Q=4iu−1`, `K₀=Q−u`, so `Q>K₀>Q/2`. Nonnegative skew after the A would require `F=s−iE≥K₀`. But the new chart is

    [−E−4F, −2F; −2K₀, −Q].

Here `E+F>0` since `F≥K₀>0` when `E>0`, and `E+F=s−(i−1)E≥s>0` when `E≤0`. Its real images of `0,∞,−1,1` are all greater than one: respectively `2F/Q`, `(E+4F)/(2K₀)`, `(E+2F)/(2K₀−Q)` and `(E+6F)/(2K₀+Q)`. For the last use `5K₀>2K₀+Q`. Hence the entire quadrangle lies outside the other one, impossible. Empty opposite tape was already excluded. Tape exchange preserves (1) (it sends M to `[a,−c;−b,d]`), so the argument covers both tapes.

## 4. Every new tie through π, exactly

For `E≡3 mod 4`, `E>0`, put `n_E=(p+E)/4`. In each residue class modulo E list its positive divisors of `n_E` in increasing order. The following objects are in bijection:

* cells with `0<h(M)≤π` and `t(M)>1`;
* **adjacent entries in any one list**, at any E.

Specifically, with adjacent entries `u<x`, put `s=n_E/x`, `z=n_E/u`. Then

    x=u+jE,     z=s+iE,    i,j>0,
    Q=4iu−1=4js−1,    p=EQ+4su,
    M=[−E,−2s;2u,−Q].                                              (6)

All these ties have `t=2`, `h<π`, and exactly two shortest word pairs. They need no assumption on minimum odd returns or on known solutions. At every prime `p≡1 (12)`, for example, `E=3`, `n_E≡1 mod 3`, so at least `1,n_E` occur in that class and there is a new tie. This is not a cheap return. At 5, 17 and 41 such ties are absent altogether (Opus R1 §3, independent replay).

**Proof.** By §3 a shortest pair here has type `(A,A)`, `(B,A)`, `(A,B)` or `(B,B)` according to the final letters, unless a tape is empty. The pure `(A,A)` type has `d=1`, as does the empty-tape possibility. No pair with a B here has `d=1`: in (5) `Q>0` by the inequalities of §3 or by the single nonzero exponent. The pure possibilities are unique by their off-diagonals. By the component rule of §2 a new tie therefore requires both `(B,A)` and `(A,B)`, and **no** `(B,B)`. Comparing the two matrices in (5) gives exactly (6), except that E could still be negative. The two words are

    (A^u B^i, A^z),        (A^x, A^s B^j).

If `E=−K<0`, then `K<min(u,s)` by x,z positive. In that case the four images `2s/Q, K/(2u), (2s−K)/(Q−2u), (2s+K)/(Q+2u)` are all in `[0,1]`, since `Q≥4 max(u,s)−1` and `2(s+u)≤Q+K`. Again overlap is impossible. Thus E positive and `E<p` from (6). In particular all divisors used are units modulo E.

Conversely for any two entries `u<x` in the same class we have `x≥E+1`, so `p=4sx−E>E`; the complementary divisors z and s agree modulo E. This gives (6) with positive i,j. There is genuine overlap: M takes 0 and ∞ to opposite sides of zero, so the two imaginary axes cross inside both quadrangles. Both word pairs are realized as in §1 and shortest by §3. They are the unique pairs of their respective final-letter types by (5). Any `(B,B)` pair must have initial exponents `u+j′E,s+i′E` with `j′,i′>0` and product `n_E`. This is exactly an intermediate entry of the list: the converse follows from (5), using the same overlap and the same angle. Hence the two predecessor components remain separate precisely for adjacent entries. ∎

## 5. The other sign

A tie (6) can be on a degree-one directed O-return **iff** `n_E` has a divisor `w≡−u mod E`. This is the classical E-level Type II condition with u prescribed: for `g=gcd(u,w)` take `a=u/g,b=w/g`, so `ab|n_E`, `E|a+b` since `(u,E)=1`, and the usual split applies. Compare the two opposite classes in MINWIND §5’s double-divisor event (which also has other hypotheses). The prefix of a degree-one path reaching M is necessarily shortest: its lift is less than `2π` and congruent to `h(M)∈(0,π)` modulo `2π`. Thus attach a common continuation to either shortest pair. For a degree-one return both attachments must give directed three-run pairs, since the angles at the tie coincide. Thus the continuation on the two tapes must be

    B^k A^w,     B^l A^y,      k,l,w,y>0.

E.g. an initial A on the first remaining tape would begin the final run for the first prefix and prevent a B in the second. Reversing with reflection gives (5) at `[−E,2s;−2u,−Q]`, so `wy=n_E`, `w=lE−u`, `y=kE−s`. Conversely a divisor w as stated gives `y≡−s mod E`, and positive k,l. These data have precisely the reflected overlap matrix by (5) and determinant; the words are actual directed arms. Attach to either prefix: both full pairs have three runs each, hence degree one (full Type II, EISEN §6).

For example at 409 take `E=7`, `n_E=104`, `u=13`, `x=104`, `s=1`, `Q=51`: the divisors `1,2,4,8,13,26,52,104` give adjacent entries 13 and 104 in their class, and the opposite entry 1. At the same prime, `E=3`, `n_E=103` prime gives an unpaid tie, as does `E=135`, `n_E=136` with entries 1 and 136 (134 is not a divisor). Thus neither being earliest in an ordered class nor being the entire class forces this completion.

**Gap.** The shortest-sector count (4) includes inherited topology far *after* π. Even through π a unit of new tie index measures adjacent divisors on the same side, not transfers to the other side. Neither supplies the sign in §5. No contradiction to absence of payment has yet been obtained.

## 6. R2: anti-switch cycles

In the original graph mark each interior segment whose traverse in the *other* quadrangle joins its two entrances or its two exits. Throughout, common-slit sides are boundary of Z, **not** dual edges and not counted in k. Equivalently, on one tape the segment lies on a slit and in the opposite tile it joins two **opposite** sides. Use the marked dual edges **undirected** to form components; retain isolated cells. These are not RAMIFY §3’s cardinal switches.

**Component theorem.** Every nontrivial component is a cycle in the marked multigraph. It consists of compact cells, meaning the lifted polygons do not run out to cusps. A saddle is isolated in this graph exactly when it is an octagon.

First no marked edge abuts a noncompact cell. In such a cell the two tiles have a common ideal vertex, since each ideal polygon meets the circle at infinity only at its vertices. Put the vertex at infinity and straighten both charts in their Farey coordinates. The two tile widths are in ratio p, by the local degrees and the common cusp color (EISEN §8). In these coordinates the shapes are strips with bottom boundaries two semicircles on the left and right halves of the width: this is immediate at ∞ and 0, and at 1 follows via `z↦1/(1−z)` (width one). The two vertical sides of the wider tile are common slits of the tessellations since it is in the degree-one system at that cusp. Thus after normalizing the smaller width to one, the wider strip can be taken to be `[0,p]`, the smaller `[j,j+1]` with integer `0≤j<p` (the fan spacing at each cusp is exactly one tile width). Their bottom arcs cannot cross transversely: all endpoints are in the half-integer grid, and the shorter arcs have consecutive endpoints there. Any transverse crossings are therefore between wider-tile bottom arcs and narrower-tile verticals. In neither of these two families are there two opposite sides. This proves the assertion. Noncompact cells are not saddles either: at that cusp one of the tiles is exceptional, so use §2 for that projection, omitting common-slit boundary sides as above.

In a compact polygon the sides alternate between the two systems; common slits cannot occur, since both adjacent tile closures would contain their entire common side. There are four, six or eight sides, as two geodesics cannot enclose a compact bigon. A given side is marked exactly when its two neighbors are opposite in their tile. An octagon therefore has no marks, and has `k=2` because the four signs on each tape alternate. In a hexagon the three sides of either projection include exactly one opposite pair; there are two marks. In a quadrangle at most one projection can use opposite sides. Indeed if each did, extend the two contributing sides of the second tile. Each crosses both contributing sides of the first tile. Its two ideal endpoints lie in the two opposite exterior intervals of the first tile. Thus the *other* opposite sides of the second tile are strictly beyond those first-tile walls, one on each side. Their distance is strictly larger than that between the first-tile walls (use their common perpendicular), impossible since all ideal quadrangles here are congruent with equal distances for either opposite pair. A quadrangle thus has zero or two marks, and `k=1`: alternating signs on all four sides would require opposite sides from both systems. Counting incidences proves the theorem.

## 7. A localized analytic index

For J as in RAMIFY, put `H=log(|J|/√p)`, so `H=u_f−u_g` in that notation. Count zeros of `d log J` with multiplicity. On each component from §6, including isolated cells, the number of zeros is precisely the number of saddles, counting internal marked edges as part of the component. No zero lies on any remaining edge or crossing. In particular every isolated saddle carries one **simple** ramification point. The result is a count on the indicated component, **not** per tile in general.

**Boundary comparison.** Orient each cell boundary counterclockwise, with tangent `T_e`. The negative primal tangent `N_e` is `+T_e` on incoming and `−T_e` on outgoing sides, always reversing the g arrows as in EISEN §8. The open lifted polygon embeds in Y: any deck identification between interior points preserves the cell and hence its f tile, with trivial stabilizer in the projective group. On an f slit `∇u_f` points strictly opposite the primal arrow, by reflection and the vertical derivative of RAMIFY §1.1 (straighten lower sides by S). On g the same holds for `−∇u_g` since its arrows were reversed. Use the hyperbolic metric, or any conformal multiple for both gradients. At a crossing their sum is a positive combination of the two opposite-arrow tangents, in particular nonzero. Along an unmarked side of a compact polygon, the opposite geodesic traverse runs between an entrance and an exit in its chart. Thus the opposite gradient is never tangent to the side in its open interior by RAMIFY §§1.1–1.2: orient the traverse positively in that chart and its right normal has strictly positive derivative for the opposite u. Only the two crossed sides and the strict ideal-end intervals are needed here. Indeed the endpoints of the crossing geodesic are strictly beyond those two sides, since the crossings are transverse. Therefore on such an edge the gradient of H stays off the ray opposite to the **negative** primal tangent. The same holds at both vertices by the crossing calculation.

**Count.** Work in lifted chart coordinates. As a reference nonzero direction around a compact polygon take the negative primal tangent along each edge, using at each crossing the shorter rotation between these two tangents (one may insert a pause at the corner). This field has degree `1−k`: on the positively oriented boundary the ordinary tangent turns once, and at every change of arrow sign the short corner angle is the ordinary exterior angle **minus** π, with exactly `2k` changes. Compare the gradient of H with this field. At every vertex the reference turn passes through the gradient direction. Hence relative to this reference the excess winding is a sum of edge integers: on a given edge go from the negative tangent to the gradient by the short turn at its start, follow the gradient, then return to the negative tangent by the short turn at the end, comparing with the tangent along the edge. For unmarked edges this excess is zero by boundary comparison. For marked edges it cancels in the sum over a component, as the two traversals have opposite signs and the same reference along the open edge. These comparisons concern the angle **between** directions and so are chart independent.

To allow zeros on marked edges, detour each such edge very slightly to one side in its interior, consistently for both incident cells. There are only finitely many zeros and no zero at the crossings. Use the old negative tangent as reference along the detour by transporting it continuously through the deformation (in a local chart, for instance), retaining both ends. Degrees of the reference fields are unchanged and the two excess terms still cancel. The deformed cells count each zero along an internal edge just once. The gradient of this harmonic function has degree the negative of the number of zeros of `d log J` inside each polygon: in a conformal coordinate it is a positive multiple of the conjugate of the holomorphic coefficient. This proves the claimed count on compact components.

Finally `d log J` on the compactification has two simple poles by EISEN §5. Its total zero count is `2g=p−3` by (3). All `p−3` saddles are on the compact components, already accounting for all zeros. Thus there are none left in the excluded cusp cells, on boundary edges or at the other cusps.

## 8. Isolated ramification can require a forbidden subfamily

Here **visiting** means visiting the actual dual cell on some directed retiming, not literally passing through a zero of a differential. The following restriction on one-turn based returns uses no analytic input.

**Theorem.** If such a return visits an octagon, there are positive integers `h,U,V` with

    p = 4hUV−U−V,        hV/2 ≤ U ≤ 2hV,       0 ≤ 2hV−U ≤ 3V.          (7)

Thus (7) needs a balanced ★ with `C=h` ([FRONTIER](../../FRONTIER.md) §2.1), not just full Type II. In particular 409 is a [★-zero prime](../../data/z58/screens/star_prime_zeros.txt), so these cells cannot work there despite §5's explicit paying tie.

**Geometry.** Write the octagon matrix as `[a,−2s;2u,d]`. Its quadrangles have strictly interlacing ideal vertices, because all eight sides contribute (each side of either quadrangle crosses the other boundary twice, so every exterior interval contains a vertex). Thus the images of the opposite vertices `0,∞` land in opposite intervals and have opposite signs. By determinant this means `ad>0`, `us>0`. Reflect and reverse the return as in §5 ([MINWIND](../z115/MINWIND.md) §5, negating both off-diagonals) if necessary to put `u,s>0`. This keeps O and now `0<θ<π` at the cell, with the lift on the return equal to this value. By §3 the prefix uses at most two runs on each normalized tape. Neither tape is empty. The proof splits according to whether either has turned.

**Turned case.** By (5), `d=−Q<0`, so `a=−E<0`. If the two initial exponents are `u+jE,s+iE` and the B lengths i,j, then

    Q=4iu+4js+4ijE−1,            p=EQ+4su.                             (8)

Interlacing requires `Q,E>2 max(u,s)` and `|Q−E|<2(u+s)` in this case. Indeed `Q≥4min(u,s)−1>2min(u,s)`. The images of `0,∞` are `2s/Q,−E/(2u)` and those of `1,−1` are `(E+2s)/(Q−2u),(2s−E)/(Q+2u)`. If `Q<2s` then the image of 0 is above 1, so that of ∞ is between −1 and 0, and the image of 1 must be below −1 and that of −1 positive. This would give `Q<2u` too, impossible. The other placement gives the asserted inequalities directly. In particular both i,j positive would give too large a Q. Exchange tapes if necessary so `i≥1,j=0`.

The remaining tapes must be `B^k A^w, B^l A^y`, `k≥0`, `l,w,y>0`. Reverse with reflection and use (5) at the reflected cell. This gives `w=lE−u`, `y=kE−s`, `wy=(p+E)/4=u(s+iE)`. In particular `k≥1` as well. Hence

    klE = ls+(k+i)u.                                                 (9)

Now `4iu≤E+2u+2s` by interlacing. Thus `(4kl−1)E ≤ (4l+2)s+(4k+2)u < (2k+2l+2)E`. This leaves `(k,l)=(1,1),(1,2),(2,1)`.

* At `(1,2)`, `2E=2s+(i+1)u`, so `2s<(i+1)u`. Substitution into `4iu≤E+2u+2s` gives `(7i−5)u≤6s<3(i+1)u`, hence `i=1`. But `E=s+u` is impossible.
* At `(2,1)`, `2E=s+(i+2)u`, so `3s<(i+2)u`. Now `(7i−6)u≤5s<5(i+2)u/3`, giving `i=1` again, impossible since `s<u` then gives `E<2u`.

Thus `k=l=1`, `E=s+(i+1)u`, `w=s+iu`. The bounds give `(i−1)u≤s<(i+1)u`. Take `h=i+1,U=w,V=u` for (7): the complete middle lengths are h and 1, so the equation follows also from EISEN (7).

**Pure case.** Now `d=1`, `a=p−4us>0`. The four images are `−2s, a/(2u), (a−2s)/(1+2u), (a+2s)/(2u−1)` with the last two for `1,−1`. Thus

    a<2 min(u,s),        |u−s|≤(a−1)/2.

Write `u′≥u, s′≥s` for the *complete* initial A lengths. EISEN Thm 6.1 gives `E′=4u′s′−p>0`, `E′≤u′+s′`, since `u′=kA, s′=lB`, `E′=(A+B)/d₀` in the positive ET split (`u′=kb, s′=ma` there, so `A=b,B=a,l=m,d₀=d`). Exactly one initial length increases, by one: increasing both already violates the upper bound, and for `u′=u+2,s′=s` the proposed gap `8s−a` exceeds `u+2+s` as `u≤2s−1`. Further increases only worsen the inequalities; use symmetry for the other tape. Take `u′=u+1,s′=s`. Then `E′=4s−a>2s≥u′`. Thus `d₀=1`, and `k=1` also since `u′/2+s≤2s`. This gives ★ with `h=l, U=u′, V=s/h`, and `E′=U+V`, so `2s−V<U≤2s`. This finishes (7). ∎

## 9. Almost all primes cannot pay at any of the isolated saddles

**Claim.** The number of primes in `(X,2X]` satisfying (7) is `o(X/log X)`. Thus in each fixed reduced progression in `1 mod 4` almost all primes have no such return, even allowing **every** octagon. This is not a statement that all one-turn returns are scarce at those primes.

Indeed `hV ≍ √X` by (7), since `2hUV≤p<4hUV`. Fix h first. Then

    4hp+1 = (4hU−1)(4hV−1)

with both factors `≍_h √X`. For almost all primes in the interval, `4hp+1` has at most `1.2 log log X` distinct prime factors. For clarity, count first primes `ℓ≤X^.1` not dividing `4h`. The first and second factorial moments over p are given by summing `1/φ(ℓ)` and `1/φ(ℓℓ′)` over primes and ordered distinct pairs, up to `o(1)` **in the means**: apply Bombieri–Vinogradov at moduli `≤X^.2`, each used at most twice, then the prime number theorem for the normalization. Mertens gives mean `log log X+O_h(1)` and variance `O_h(log log X)`. Larger primes add `O_h(1)`. The same elementary second moment for integers `m≤C_h √X` shows that only `o_h(√X)` have fewer than `.8 log log X` distinct prime factors: count up to the same truncation, using `1/q` with total absolute floor error `O(X^.2)` in the unnormalized sums.

Either factor lying in that exceptional integer set accounts for `o_h(X/log X)` primes: for such a factor m coprime to `4h`, p lies in one reduced class modulo m, so Brun–Titchmarsh costs `O_h(X/(φ(m) log X))`. Over the exceptional m in the indicated dyadic-size range `Σ 1/φ(m)=o_h(1)` by Cauchy and bounded second mean of `m/φ(m)` (expand its square over squarefree divisors with local coefficients `O(1/ℓ)`). Finally if the two typical factors have at most `1.2 log log X` distinct prime factors jointly, their gcd has at least `.4 log log X` distinct prime factors. Its square divides `4hp+1`. The expected number of primes `ℓ≤X^.1` with `ℓ²|4hp+1` is bounded by the same prime distribution estimate and `Σ1/φ(ℓ²)<∞`; larger primes add `O_h(1)`. Markov suffices. This proves the assertion for fixed h.

For the tail, `h>log² X` contributes `O(X/log² X)` by counting `O(√X/h)` choices of V and `O(V)` choices of U, summing to `h≪√X`. For `H<h≤log² X`, fix V and use the progression `p=(4hV−1)U−V`. It is reduced, with modulus `q=4hV−1 ≍ √X`. Crucially `0≤2hV−U≤3V` puts U in an interval of length `3V=O(√X/h)`, so the p-range has length `O(√X·√X/h)=O(X/h)`. Brun–Titchmarsh gives `O((√X/h)(q/φ(q))/log X)` possibilities. Uniformly here `Σ_V q/φ(q) ≪ √X/h`: expand `q/φ(q)=Σ_{d|q} μ²(d)/φ(d)` and bound the count per d by `O(√X/(hd)+1)` for `(4h,d)=1`, zero otherwise. Use `Σ1/(dφ(d))<∞` and `Σ_{d≤C√X}1/φ(d)≪log X`. Hence the tail costs `O(X/(H log X)+X/log² X)`. Let H increase after the fixed-h limit. ∎

**Remaining issue.** The nontrivial anti-switch cycles carry the rest of the analytic index. The index says nothing yet about which of their neighboring sectors carry cheap prefixes from O. At the isolated saddles even a bijective matching of ramification with combinatorial defects would usually pick the wrong cells for a one-turn argument. No impossibility is claimed for a construction that follows paths *around* the critical points or uses the cycles instead.

## 10. Mandatory first and last saddles, at **every** winding (PROVED rel. §§1–3,6)

There is a particular set of `O(√p)` saddles through which **all** directed nonempty O-returns can be routed. More precisely, for each positive integer u with `(2u−1)²<p`, set

    j = nearest integer to p/(4u+2),      a=p−4uj,
    L(u) = [a,−2j;2u,1].

Use these and their tape exchanges. They are actual saddles with `0<h<π/2`. Every return can be retimed through its prescribed initial saddle and the reflected reverse of its prescribed terminal saddle simultaneously. Use the smaller of the two initial normalized A lengths for u, with its tape placed first; prescribe the terminal one by the same rule from the other end. This does **not** assert that arbitrary prescribed pairs occur on a minimum return.

For the proof, `j≥1`, and a tie in rounding would factor p as `(2u+1)(2j+1)` for a positive lower rounding j. We have `j≥u−1` from `(2u−1)²<p`. Thus

    |2u−2j|−1 < a < 2u+2j+1.

Indeed rounding gives the upper bound and `a>2j−2u−1`; if `j=u−1` use `a=p−(2u−1)²+1>1`, so `a≥3` by parity. In particular a is positive. There is open overlap by the opposite signs of the images of 0 and ∞. Use (5) with pure exponents u,j for the angle.

To check the index, in the g chart the f vertices `0,1,∞,−1` map to

    −2j, (a−2j)/(2u+1), a/(2u), (a+2j)/(2u−1).

The second lies in `(−1,1)` and the last in `(1,∞)`. By tape exchange take `u≥j`: the map of §3 sends `[a,−2j;2u,1]` to `[a,−2u;2j,1]` and exchanges the two normalized positive tapes without reversing traversal, preserving in/out incidences (MINWIND §5). For `a<2j` the vertices strictly interlace, giving an octagon. Otherwise the cyclic order starting at the g vertex ∞ is

    g∞, f0, g(−1), g0, f1, g1, f∞, f(−1)     if a>2u;
    g∞, f0, g(−1), g0, f1, f∞, g1, f(−1)     if a<2u.

Reading the contributing sides in order starting at the f side `0→1`, with g arrows reversed as in §7, gives out/in signs `+−−+−−` and `+−++−−` respectively: a side contributes when its exterior interval contains an opposite vertex and so does the complementary interval. Both have k equal to two. This proves the saddle assertion.

Finally let the actual initial A lengths be `u≤s`. In the real boundary coordinate `1/z` on the f plane, the first normalized B on the two tapes has forward half-disk on `[2u−1,2u]` and `[p/(2s),p/(2s−1)]` respectively, by applying the two initial shear powers. Both contain the terminal lift of the return on their forward sides by the tile trees. Thus `(2u−1)(2s−1)<p<4us`, giving the range for u and `j≤s`. The prescribed pure cut is available by the overlap just proved. The analogous terminal cut, placed from the end of the return, is ordered after it on both tapes since each has an intervening B. Join through both cells by generic geodesic segments; as in §1 their tile itineraries are exactly the successive subwords. ∎

In particular the shortest-return problem really can start at these prescribed saddles, not just at a conveniently chosen high-degree path. Each such saddle separately is reachable at its first lift and admits an odd completion by strong connectivity and EISEN §8 (append an odd return if needed). What is missing is a completion of the right *price* at even one gate, or a switch to I. The two gates need not coincide up to symmetry, and §9 shows why singling out just the octagons is insufficient.
