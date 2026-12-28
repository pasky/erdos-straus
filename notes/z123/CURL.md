# CURL — curvature and the sign of a first-half tie

## §0

Result: The full overlap graph has one saddle per regular tile on *either* tape. Its tight incoming sectors obey a cusp-corrected index formula; through the first half turn their new ties are exactly **consecutive equal-residue divisor pairs**. A continuation from such a tie to degree one requires an **opposite** divisor at that same level.

Label: PROVED rel. [EISEN](../z114/EISEN.md) §§5,6,8,10, [MINWIND](../z115/MINWIND.md) §§5–6, [WINDSEMI](../z116/WINDSEMI.md) §§5–6 and [LOAN](../z122/LOAN.md) §2 (median argument), [SWITCH](../z121/SWITCH.md) §2 and [THREE](../z122/THREE.md) §8. Elementary finite examples.

Scope: Prescribed prime `p≡1 (4)`; actual undeleted overlap graph, unsigned unless specified. No existence of a paying tie, winding one, Type I, ES or eventual ES claimed.

Review: none.

Triage: NULL for ES forcing; geometric structure.

STATUS delta: none.

| Screen | Use |
|---|---|
| F1 odd squares | The winding character of EISEN (5) forbids odd winding there. Equal-residue pairs have no such guarantee. |
| F2 8/131, 8/241 | 131 outside the prime class. At 241 or elsewhere the two width-two shears do not supply the extra even ET multiplier. |
| F3 4545 | The regular tile count and cusp flux use prime level (the two lifts of each cusp and two common trees). No passage from an odd loop to II at this composite. |
| F4 restricted | No ★ restriction; §5 includes 409. Equality with a Fricke center would give only `II₁`; at 3361 the phase may pass strictly through π on an edge. |

**Screen.** This is a fixed-p topological argument, not an average, short projected rewrite, fixed-trace menu, or sign test in place of divisor occurrence. Equal-residue collisions are only a *same-sign* inventory; §5 derives the exact class still needed. The starting potential does not use a winding-one donor.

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

vanishes exactly on **tight** edges, those on some shortest path from O. The tight graph is acyclic. The minimum over all nonempty O-returns, denoted m, equals the minimum slack on entrances of O. This is not the minimum odd degree r; no value of m is assumed. The Fricke star sends M to its transpose and reverses paths with traversal reversed, so the cheapest O-return through `M≠D` has degree `(h(M)+h(Mᵀ))/(2π)`. In particular a negative symmetric cell of THREE §8 has least symmetric degree through it `h(M)/π` (double a shortest prefix by its star); minimizing over such cells is not the unrestricted odd minimization.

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

Suppose the first third-run letter occurs on f, a right A. If `i,j≥1`, its new skew is `2(U+V−Q)<0`: before it `U+V≥0`, and if `U≥V` use `Q=4iU+4js−1>2U`, otherwise use `Q=4jV+4iu−1>2V`. This is impossible. If `j=0`, put `Q=4iu−1`, `k=Q−u`, so `Q>k>Q/2`. Nonnegative skew after the A would require `F=s−iE≥k`. But the new chart is

    [−E−4F, −2F; −2k, −Q].

Here `E>−F` as s is positive. Its real images of `0,∞,−1,1` are all greater than one: respectively `2F/Q`, `(E+4F)/(2k)`, `(E+2F)/(2k−Q)` and `(E+6F)/(2k+Q)`. For the last use `5k>2k+Q`. Hence the entire quadrangle lies outside the other one, impossible. Empty opposite tape was already excluded. Tape exchange preserves (1) (it sends M to `[a,−c;−b,d]`), so the argument covers both tapes.

## 4. Every new tie through π, exactly

For `E≡3 mod 4`, `E>0`, put `n_E=(p+E)/4`. In each residue class modulo E list its positive divisors of `n_E` in increasing order. The following objects are in bijection:

* cells with `0<h(M)≤π` and `t(M)>1`;
* **adjacent entries in any one list**, at any E.

Specifically, with adjacent entries `u<x`, put `s=n_E/x`, `z=n_E/u`. Then

    x=u+jE,     z=s+iE,    i,j>0,
    Q=4iu−1=4js−1,    p=EQ+4su,
    M=[−E,−2s;2u,−Q].                                              (6)

All these ties have `t=2`, `h<π`, and exactly two shortest word pairs. They need no assumption on minimum odd returns or on known solutions. At every hard prime, for example, `E=3`, `n_E≡1 mod 3`, so at least `1,n_E` occur in that class and there is a new tie. This is not a cheap return.

**Proof.** By §3 a shortest pair here has type `(A,A)`, `(B,A)`, `(A,B)` or `(B,B)` according to the final letters, unless a tape is empty. The pure `(A,A)` type has `d=1`, as does the empty-tape possibility. No pair with a B here has `d=1`: in (5) `Q>0` by the inequalities of §3 or by the single nonzero exponent. The pure possibilities are unique by their off-diagonals. By the component rule of §2 a new tie therefore requires both `(B,A)` and `(A,B)`, and **no** `(B,B)`. Comparing the two matrices in (5) gives exactly (6), except that E could still be negative. The two words are

    (A^u B^i, A^z),        (A^x, A^s B^j).

If `E=−K<0`, then `K<min(u,s)` by x,z positive. In that case the four images `2s/Q, K/(2u), (2s−K)/(Q−2u), (2s+K)/(Q+2u)` are all in `[0,1]`, since `Q≥4 max(u,s)−1` and `2(s+u)≤Q+K`. Again overlap is impossible. Thus E positive and `E<p` from (6). In particular all divisors used are units modulo E.

Conversely for any two entries `u<x` in the same class we have `x≥E+1`, so `p=4sx−E>E`; the complementary divisors z and s agree modulo E. This gives (6) with positive i,j. There is genuine overlap: M takes 0 and ∞ to opposite sides of zero, so the two imaginary axes cross inside both quadrangles. Both word pairs are realized as in §1 and shortest by §3. They are the unique pairs of their respective final-letter types by (5). Any `(B,B)` pair must have initial exponents `u+j′E,s+i′E` with `j′,i′>0` and product `n_E`. This is exactly an intermediate entry of the list: the converse follows from (5), using the same overlap and the same angle. Hence the two predecessor components remain separate precisely for adjacent entries. ∎

## 5. The other sign

A tie (6) can be on a degree-one directed O-return **iff** `n_E` has a divisor `w≡−u mod E`. Indeed attach a common continuation to either shortest pair. For a degree-one return both attachments must give directed three-run pairs, since the angles at the tie coincide. Thus the continuation on the two tapes must be

    B^k A^w,     B^l A^y,      k,l,w,y>0.

E.g. an initial A on the first remaining tape would begin the final run for the first prefix and prevent a B in the second. Reversing with reflection gives (5) at `[−E,2s;−2u,−Q]`, so `wy=n_E`, `w=lE−u`, `y=kE−s`. Conversely a divisor w as stated gives `y≡−s mod E`, and positive k,l. These data have precisely the reflected overlap matrix by (5) and determinant; the words are actual directed arms. Attach to either prefix: both full pairs have three runs each, hence degree one (full Type II, EISEN §6).

For example at 409 take `E=7`, `n_E=104`, `u=13`, `x=104`, `s=1`, `Q=51`: the divisors `1,2,4,8,13,26,52,104` give adjacent entries 13 and 104 in their class, and the opposite entry 1. At the same prime, `E=3`, `n_E=103` prime gives an unpaid tie, as does `E=135`, `n_E=136` with entries 1 and 136 (134 is not a divisor). Thus neither being earliest in an ordered class nor being the entire class forces this completion.

**Gap.** The shortest-sector count (4) includes inherited topology far *after* π. Even through π a unit of new tie index measures adjacent divisors on the same side, not transfers to the other side. Neither supplies the sign in §5. No contradiction to absence of payment has yet been obtained.
