# SKEW — what signed cuts generate, and what tested tilts see

## §0

Result: Iterated skew cuts generate Θ even with zero-period resets, though one round at 193 and 2521 misses all nonzero tested periods (§5); if the first χ-negative index is born in unseeded batch ≤2, then Type II holds or every batch-2 negative belongs to a length-five `(3,3)/(3,3)` pair with the four exterior powers of `G_x,G_y` signed divisors of `h=(p−1)/4`.

Label: PROVED rel. [EISEN](../z114/EISEN.md) §§5,6,8 (period, signs, word dictionary and two tessellations), [TWIST](../z123/TWIST.md) §§1–3,5 and [PERIOD](../z124/PERIOD.md) §§1–4 (tilted generation), elementary divisor bound; §5 obstruction and §§7–8 numerical examples additionally CERTIFIED (exact Python, coverage below). R2 §§9–11 PROVED rel. §§1,7–8 and the same period/word inputs; §11 sign formula also rel. TWIST §3 and PERIOD §7 (arm weight). The conditional Type II and I exits are elementary with explicit denominators; §11 numerical observations are DATA.

Scope: Primes `p≡1 (4)`, `p≥13` for the rank and elimination results, including both bases and signed, not just directed, words. Iteration permits an arbitrary product before reimposing silence. Ambient means in Θ, not F. In the one-round obstruction the donors, **not** their arbitrary ambient conjugates, supply the pieces; even the outputs' ambient normal closure is tested. The tested family there is TWIST head-pass ∪ PERIOD unlisted `D≥11`, plus PERIOD's sharpened 11 at 2521; adding 2 would invalidate (4). No uniform nonzero period on the tested subgroups; no ES or eventual ES claim. R2: no assertion that a negative occurs by the specified layer, or that all synchronized cases pay.

Review: Cross-lab Opus at `2c500940c`, all ACCEPT-WITH-FIXES. [A](../../data/z126/xreview/REVIEW_SKEW_OPUS.md) `82a1afb3e` §§1–3 by hand, free basis on six small primes, signed triples on three, growth from P on eight and elimination versus independent hull growth at 19 primes ≤193. [B](../../data/z126/xreview/REVIEW_SKEW_OPUSB.md) `1e47ad647` §§1–6 including independent §4 matrices, §5 upper certificate and multiplier exclusions at both primes; additionally independent elimination versus two-hull BFS through 241, length-two equivalence below 700, shape checks below 1500 and early exit below 1200 (prime ranges `p≡1 (4), p≥13`). [C](../../data/z126/xreview/REVIEW_SKEW_OPUSC.md) `509844044` §§7–8 including full elimination and §8 tests at all 233 primes `13≤p<3400`, `p≡1 (4)`, and equality with the §5 upper-bound engine at rounds 0–3 of 11 primes ≤241. A/C §5 table replays used the author's script. No independent audit of EISEN/TWIST/PERIOD internals. A F1–5, B F1–5, C F1–8/S1–2 addressed. R2 §§9–11 at `5133bc4e0`: Opus [D](../../data/z126/xreview/REVIEW_SKEW_OPUSD.md) `d46d1eca0` and [E](../../data/z126/xreview/REVIEW_SKEW_OPUSE.md) `f678ac846`, both ACCEPT-WITH-FIXES (D F1–6, E F1–8 addressed). D checked §§9–10 by hand including the sign cases, both exits, independent empty-seed elimination and payment replay at all 328 primes `13≤p<5000`, `p≡1 (4)`, and structure only through batch 2 on `5000≤p<8000`. E independently checked batch shapes and §11 identities through 5200, length-three payments through 2600 by exact rationals, and both examples; by hand §9, §10.1's `|u|≥2` branch and both exits. Neither re-audited §§1–8 or the upstream inputs; the lifting step in the derivation of (9) was covered numerically via its consequences, not independently by hand. No R2 lane script; the two reviews document the independent replays.

Triage: BARRIER-SCOPED / METHOD-CX (§§2,5); skew saturation (§3) is a supply lemma for *ambient* periods only. §§7–8: exact reorganization of Type II search / BARRIER-SCOPED shape lemma, numerics DATA. R2: BARRIER-SCOPED shape lemma, NULL for uniform supply. Neither §11 conditional exit was decisive below 5000; the Type I example at 1129 lies outside the first-negative regime.

STATUS delta: none

| Screen | Check |
|---|---|
| F1 odd squares | The `χ`-negative coordinate supply uses a prime field and a nontrivial unit character; the Jacobi character at an odd square is trivial on units. |
| F2 numerator eight | The two width-two cycles give `4u` below. No even tilt or even multiplier follows; in particular no 8-payment at 241, and 131 outside the prime class. |
| F3 composites | The two cycles use the `p+1` prime-projective directions; the four cusp fans and tilted strips are used only at prime level. No transfer from ambient winding at 4545. |
| F4 restricted | Some tested paying tilt suffices for full II (not asserted necessary), not just ★ or `II₁`. At 3361 the new switch lands in the actual 29 channel despite failure of `II₁`. At 2521 even adding PERIOD's sharp test at 11 does not save one round. |
| R2 F1–4 | Negative triggers use prime χ, not available on square units. Width two on both tapes gives 4 in §11 with no numerator-eight requirement. No prime-cycle or elimination input is extended to 4545. The exits allow full II or I, not symmetric one or a prescribed slice. |

Fixed p throughout. No inference from averaged counts, congruence closure, parity or a minimum in a restricted cone. The moving class is retained explicitly in §2. The normal-closure result is about **exact integral group membership**; the rank estimate says nothing about whether *one* winning edge is present.

## 1. Two peripheral cycles

Use the lifts of EISEN with diagonals `1 (4)`. Write

    A=[1,0;2,1],   B=[1,−2;0,1],   Δ=diag(p,1),   Δ′=diag(1,p),
    F=⟨A,B⟩,       Θ=F∩Δ⁻¹FΔ,       J=[0,1;1,0],    o(G)=J G J.

F is free on A,B. A based word pair `X,G` in normalized coordinates means `ΔX=o(G)Δ` (`X∈Θ`). Write `τX=G`. The period ν on Θ has `(-1)^ν(X)=χ_p(X₂₂)`; EISEN §6 decodes positive paired three-run words into Type II. Put `h=(p−1)/4`, `Q=A B^(−h)`, so `ΔQ=(B^(−h) A)Δ′`.

The right-letter Schreier graph of `Θ\F` has vertices the bottom row lines `(c,d)` mod p, indexed by `u=c/(2d)`. They are all present: A adds 1 on the p-cycle of finite u, fixing ∞, and B subtracts 1 on the p-cycle of finite `b=1/(4u)`, fixing `u=0`. Here `b=0` at `u=∞`. The base vertex is 0. For `u∈𝔽_p^×` choose ordinary lifts of `u,b(u)`, using `1,−h` for `u=1`. Put

    C_u = A^u B^b(u) Q⁻¹       (the B exponent is b(u)),     C_1=1,
    P = ⟨ A^p, B, Q A Q⁻¹, Q B^p Q⁻¹ ⟩ .                            (1)

These four peripheral loops are silent: the last two are simultaneous parabolics at `Δ′` carried back by Q, with additive weights as in TWIST §3. Also `χ_p((C_u)₂₂)=χ_p(u)` by comparing the bottom rows `(2u,0)` and `(2,0)` mod p before multiplying by `Q⁻¹`.

The four displayed generators of P and the `p−2` nontrivial `C_u` form a **free basis** of Θ. To see it, separate the A and B cycles at all `u≠0,∞` and put in a short edge from the A copy to the B copy at each such u. Collapsing these disjoint edges returns the Schreier graph. A spanning tree takes each cycle minus one edge and the short edge at 1. This gives (1) with tree lifts; other lifts only multiply each `C_u` on the left and right by powers of the respective peripheral generators.

For `1∈U⊆𝔽_p^×` let `K_U=⟨P,C_u : u∈U⟩`. Its based graph is the same two cycles (including the loops at 0 and ∞), **joined only at U**, without extra edges. Indeed this graph immerses into the Schreier graph and the same tree argument gives the indicated generators. Its lift from the base to the free letter tree is precisely the tree of prefixes of reduced words in `K_U`: each vertex of the based graph belongs to a cycle so any reduced path extends without immediate reversal to a return. Equivalently a path on either long cycle can be slid to the junction at 1. We call this the fan graph. All the above is for the f tape. The same coordinates can be used independently on the normalized second tape; in general `τK_U` need not equal `K_U`.

## 2. Exact quotient by the tested tilts

For `p≥13` take any family of tilts D with all splits `D=km`, including `D=h`, for which **generation** by TWIST §3 holds. In particular take the union of TWIST §5's head-pass tilts and PERIOD §1's unlisted `D≥11`, with the sharper `D=11` at 2521 if desired. Indeed h passes TWIST (7). For a split use `L=⟨A^k,B^m⟩`, `H_{k,m}=L∩Δ⁻¹ L Δ` in the original coordinates. Let N be the normal closure in Θ of all the `H_{k,m}`. **P is in N**: use splits `(1,h)` and `(h,1)` for the two base parabolics, and their portal arms `Q` and `Q′=A^h B⁻¹` for A and `B^p` at `Δ′`. In the latter case `Q Q′⁻¹∈Θ` changes the carrier by conjugation.

Form the following ordinary undirected graph on `𝔽_p^×`:

* At Δ put in the edge `u—w` for each signed three-run generator `A^u B^v A^(−w)` of `H_{k,m}` in TWIST (3), with the corresponding signed three runs on the other tape.
* At a split having portal changes, add edges joining the initial A exponents of any two changes at Δ, and edges `−1/(4u)—−1/(4w)` for the signed three runs `B^u A^v B^(−w)` at `Δ′` in that split. Use **actual unscaled powers** everywhere.

**Theorem.** `Θ/N` is free on one letter per component except that of 1, with `C_u` mapping to the letter of its component (identity on the omitted one). For V the number of vertices incident to any edge, `p−1−V≤rank≤p−2` (V is nonzero by the two portal changes with initial powers `±1` at `D=h`), and `V=O_ε(p^(2/5+ε))`.

For the quotient, kill P normally first. A segment of the A or B cycle is then the difference of the two fan paths on its own cycle; the full turn has been killed. Thus the first relation is exactly `C_u C_w⁻¹=1`. The portal arms go from 0 to ∞; comparing them gives the same kind of relation. A three-run factor based at ∞, carried there and back via Q, gives `C_{−1/(4u)}⁻¹ C_{−1/(4w)}=1`, since the first B run starts at `b=0`. Another choice of carrier only conjugates this relation. These suffice: in each split admitting a change, choose one change, insert it and its inverse between all the factors based at `Δ′`, and use the generation theorem. Conversely every listed relation is realized by a loop of its split or a conjugate; the portal changes themselves are not treated as based loops. The claim follows from freeness. In particular an arbitrary proposed ambient decomposition can be rejected by **free reduction**, not just by testing the signed period.

Here are the size details, valid even including **all** signed three-run factors, not only the tested ones. For normalized exponents `(u,v,l),(s,t,z)` starting A on both sides,

    pt=4uvl−u−l,   st=vl,   tz=vu,    us=lz=n>0.

The sign of t is that of `uvl` by the strict product inequality. Write `|v|=m₀d, |t|=k₀d`, `(m₀,k₀)=1`, `D₀=m₀k₀`, `|u|=k₀a, |l|=k₀b`. Then `|s|=m₀b, |z|=m₀a`. With two signs `δ,η` we get

    n=D₀ab,        e=4n−p,       ed=δa+ηb.                           (2)

In particular `0<|e|≤a+b≤n+1`, `n≤(p+1)/3`; all indices above are units, and the exterior exponents have magnitude `<p/2`. The other portal just swaps letters (with opposite split if using ordinary color exchange). Conversely the moving class for a full signed pair at Δ is explicit: pick two distinct signed divisors `u,w` of n with `u≡w mod e`; then `v=(n/u−n/w)/e, t=(u−w)/e, l=−w, s=n/u, z=−n/w`. This uses `(n,e)=1`. By TWIST §3 or PERIOD §7 the weight is nonzero exactly for `e>0` and opposite signs of `u,w`.

Count (2) dyadically with scales `T,a_*,b_*,d_*,E` for `D₀,a,b,d,|e|`, respectively. Then `T a_* b_* ≪ p`, `E d_* ≪ max(a_*,b_*)`, hence `T a_* d_* E ≪ p` if `a≤b` as we can assume. Up to `p^ε` the count is bounded by each of

    E,       T a_*,        d_* a_*,        T d_*.

Indeed e fixes `4D₀ab`, fixing `D₀,a` gives `e | p+4D₀δη a²` (reduce (2) modulo e), fixing `d,a` gives `b | pd+δa`, and fixing `T`'s variable `D₀` and d gives `(4D₀da−η)(4D₀db−δ)=4D₀d²p+δη`. None of the integers being factored vanishes. The divisor bound also absorbs the split multiplicity. Multiply the four bounds, using the first twice, and take a fifth root. Summing dyadically gives the claimed exponent, with portal arms costing `p^ε` by `4us=p−1`. Thus the free rank is `p−O_ε(p^(2/5+ε))`.

Thus among the `(p−1)/2` canonical negative `C_u`, **all but `O_ε(p^(2/5+ε))` survive as distinct free generators** even at primes where the tested groups do pay. One should not expect an arbitrary ambient negative generator to decompose. This does not exclude a specially selected one.

## 3. Skew products: an exhaustion theorem

For `K≤Θ` take paired base loops in K and allow arbitrary reduced signed products (also in K). For each i take prefixes `F_i,G_i` of **the same** such donor, cutting the two tapes independently in **letters**. No cell requirement. Compare at equality of the exact chart

    M_i=o(G_i)⁻¹ Δ F_i.

A comparison gives `γ=F₁ F₂⁻¹∈Θ`, `τγ=G₁ G₂⁻¹`. Write `S(K)` for the subgroup generated by these comparisons and K itself. This is also the subgroup of returns assembled from pieces, allowing reversal: a comparison uses two pieces, and any return groups into differences at the switches as in PERIOD §7. Here the cut on one tape may be many **whole factors** away from the cut on the other. We prove

    S iterated at most p−2 times from P gives Θ.                       (3)

In this assertion **each next round can start only with the zero-period products of the previous round**. This reset is after arbitrary multiplication, not a rule forbidding the use of nonzero intermediate comparisons. No conjugates by arbitrary ambient words are required.

### 3.1. From formal matches to actual cells

Use the two trees of EISEN §8 upstairs. Include all slits, even common ones, because these are signed paths. A cell is the open overlap of one tile from each tree. Write O for the base lift and `T_f,T_g` for the tree hulls of the projections of `K O` (in normalized lettering). Let R be the cells whose two coordinates are in the corresponding trees `T_f,T_g`. An interval between cells refers to tree intervals in **both** coordinates, restricted to cells. Any cell in the interval is available on a reduced itinerary: join through interior points by two generic geodesic segments. Shared sides, if any, are crossed simultaneously. The same argument gives connectivity in R.

The median of three cells, taken in the two trees, is a cell. This uses the open-overlap argument of [LOAN](../z122/LOAN.md) §2, independent of directedness. If the median tiles are disjoint, one lies in a closed outer half-plane of a side of the other (a connected open polygon missing the open ideal tile is beyond a side; the exterior open half-planes are disjoint in the Klein model). By symmetry say the g tile lies beyond an f side. At least two original cells are on the f-tile side, and a generic geodesic joining them stays there but must meet the open g median tile, impossible.

**Intersection rule.** A comparison implies `T_i∩γT_i≠∅` on both tapes (γ acts by its f word on the first tree, by `τγ` on the second). Conversely these two intersections imply `R∩γR≠∅`. Choose cells in R and `γR` minimizing the sum of their two tree distances. If distinct, the first step of a generic joining geodesic crosses a tree edge in at least one projection. If the R hull on that tree extended across the edge, a `K O` cell on the far side would give, by taking the median with the minimizing pair, a closer cell of R: the median is between the pair and across the edge. Similarly the `γR` hull cannot extend across it towards R. Thus the two projected hulls would be disjoint, a contradiction.

Moreover any cell in R lies between **two** `K O` cells. In each tree classify the projected orbit points by directions out of the given coordinate, leaving equality as a wildcard. Seek two points separated in both coordinates, where a wildcard counts as separated from anything. Take two separated on f (possible by the hull condition). If not separated on g they share one strict g direction. A third point outside that strict direction exists; it is separated on f from at least one of the first two, as required. Repetitions are harmless. Thus by translating each of the two meeting cells in R to an interval starting at O, a comparison from actual reduced donor words realizes `k₁⁻¹ γ k₂` with `k_i∈K`. Multiplying by the external K factors recovers γ. This proves that the two intersections characterize the generators up to K, even if the original formal meeting was not a cell. In particular S is generated equally by the K-bi-invariant set of γ with both hull intersections, or by K and common-donor comparisons at cells. In particular allowing unreduced concatenations of the elementary donors causes no issue if their prefixes stay in the same trees.

### 3.2. Why saturation leaves no proper group

Suppose `K⊇P`, `S(K)=K`. Then R projects **injectively modulo K** to the downstairs dual cells on `Θ\ℍ`, by §3.1. The projected R contains the dual moves across all initial segments of all slits when **both** systems point towards color 1. Indeed the four based parabolics of (1) supply one lift each of the four cusps over 0 and ∞: Q carries the other two since its bottom row is `(2,p)`, interchanging the degree types of 0,∞. The axes of a cusp parabolic in the two trees contain all tiles incident with that lifted cusp (the cyclic fan lifts to a line with nonzero translation). These axes are in the hulls. Along an initial f segment the g tile is constant and incident with that cusp, as seen in a horoball neighborhood. Thus both coordinates of the adjacent cells are on the axes, and both cells are in R. Likewise on g. Common slits have no transverse crossings; both coordinates cross on their axes, so these moves are included.

The transverse crossings are acyclic in this orientation too. Use EISEN §8 (8) with `s,t` and `s′,t′` now ordered source to target **towards 1 in both systems**. The numerator `|det(s,s′)|` is nondecreasing along either slit, the denominator `|det(t,t′)|` nonincreasing, at least one strictly. Indeed in opposite Farey coordinates replace endpoints by sums as in that proof. A retained endpoint keeps its role, while if both change both new source-distances exceed both old ones and both target-distances are smaller. Primitive-column normalization along private slits is unchanged by reversing the g arrows. This is an auxiliary order, **not** the orientation for positive periods.

Process the finitely many crossings in this order. The two incoming segments give two sides of the dual square already present. They have a common corner, so their lifts in R can be made incident by injectivity modulo K. The fourth cell is then in R by its coordinates, one from each lifted side; both outgoing dual moves are present. Hence the projected R contains every dual move. By injectivity modulo K all paths lift inside R; returning downstairs identifies the terminal cell with a K translate of the starting one. Following a generic path from O to any Θ translate and using freeness of the tile action gives `K=Θ`.

To bound the rounds, start with `K_U` for `U={1}`. Track f-tape collisions (initially the g tree uses junction h, since Q exchanges with `Q′`). At a comparison the two f prefixes end over the same projective vertex x. Equal fan vertices give an element of `K_U`; different vertices give an element of `K_U C_x^{±1} K_U` by taking the A and B fan paths to x. Thus `S(K_U)=K_{U′}` with each such x adjoined, and U grows strictly until full. This proves (3). Finally `K∩ker ν` has the **same hulls** as K whenever `K⊇P`: the conjugates by K of `A^p` are silent and their axes go through the two projections of every `K O` cell. Hence `S(K∩ker ν)=S(K)` by §3.1 (even the old K elements have intersecting hulls). This proves the reset assertion.

The theorem supplies *every* ambient period by exact skew splicing. Precisely for that reason it says nothing yet about which periods can be brought to a tested tilt. For example arbitrary normal changes of base **before** cutting are too permissive even in one round: the ambient conjugates of `A^p` already give both full tree hulls.

## 4. A skew switch that really pays at 3361

Let Σ be generated at Δ by the **silent** signed three-run pairs and simultaneous parabolics of PERIOD §7, at **both** markings, using all portal arms between them. Allow unrestricted unscaled powers, i.e. tilt 1 as well. This is a group of loops, not of individual unclosed arms. It contains P, has `ν|Σ=0` and is stable under normalized tape exchange (on portal changes it exchanges the two exterior parameters). Indeed the other marking exchanges the names A and B on both normalized tapes; the orientation of a return arm just inverts its words. Each generator has zero weight in TWIST §3. Every prefix in an unreduced concatenation of the legs lies in the corresponding hull: each nontrivial individual leg has reduced projections and both ends lie over Δ or `Δ′` in a Σ translate. The projections of the `Δ′` lift from Q are both in the hulls, by the two parabolics there.

At `p=3361` the Q arm has `h=840`. On f we have `Q B^p Q⁻¹=A B^p A⁻¹`. We also have the silent pair

    (1,280,−841),   (841,−280,−1),

from `n=841,e=3` in §2. Conjugating `A B^p A⁻¹` by the inverse of the f-word `(1,280,−841)` gives `A^841 B^p A^(−841)`. Thus in each projection the hull contains the entire A axis and the entire B lines at A positions 1 and 841. Take the two independent prefix tuples

    (F₁,G₁)=(A B^290, A^841 B^10),       (F₂,G₂)=(A^(−29), A^(−29)).

They have equal exact relative matrices, both `o(A^(−29))⁻¹ Δ A^(−29)`. Their comparison has words

    (1,290,29),   (841,10,29).

These are in the split `(k,m)=(1,29)` and are positive, with winding one by EISEN §6. The head test passes by TWIST (7). The actual Type II parameters are `(a,b,d,D₀)=(1,29,10,29)`. One may use the two separate hull memberships by §3.1: even with **reduced** products as donors the comparison up to external Σ factors is available, and multiplication gives the displayed output. It is the **completed product** that is in the split. No claim that a single common elementary donor supplies both prefixes, or that one should restrict to the same factors on both tapes. This breaks precisely the single-leg limitation of PERIOD §§7–8.

## 5. One round can pay at 2 but miss all currently tested periods

Let `J₁` be the **ambient normal closure** of `S(Σ)`. Here Σ is the unrestricted silent group from §4, not the parabolic seeds alone. Let N use precisely the two coarse tests of §2. At 2521 **include** the sharpened tilt 11 of PERIOD §4. Then

    at p=193 and at p=2521,     ν(J₁ ∩ N)=0,       ν(N)=ℤ.           (4)

This controls arbitrary products and conjugations **of the outputs** of one round. The second assertion matters: at 2521 the two coarse tests alone do not catch a paying tilt (PERIOD §4). At 193 the tilt 5 is already a TWIST head-pass. Both primes also have a nonzero skew comparison elsewhere: at 193 use `(2,2,13),(26,1,4)`, at 2521 use `(2,14,159),(318,7,4)`. For these comparisons put the entire first B run on the left prefix of f and the entire second-tape B run on the inverse suffix of g. The B line at A position 2 on f is available by the portal `2|h`. On g we need the negative B direction at `A^(−4)`, obtained by sign reflection from the positive direction at `A^4`. At 193 this is again a portal; at 2521 the silent `(4,22,−158)` supplies the necessary seven letters (`n=632, e=7`, partner `(158,−22,−4)`). Use §3.1 as before. Both payouts have multiplier 2, outside the tested list.

### Upper certificate

On **each** tape separately allow the fan graph with U consisting of all signed turn indices from §2 for the silent elementary pairs, both portal orientations, with `±a` for `a|h`, and their images by `x↦±1/(4x)`. In particular the 0 and ∞ loops are allowed. A silent Δ three-run word follows this graph since both changes occur at the specified indices; for a silent `Δ′` word start on the B cycle at ∞ and use the inverse indices. Portal paths go straight between 0 and ∞ via an included junction. Thus both projected hulls lie in these fan trees. **This enlargement may itself use nonsilent fan generators.** We need an upper bound, not a reconstruction of Σ.

Enumerate states `(M,x,y)` where M is the exact relative matrix and x,y the two fan vertices. Start at `(Δ,0,0)` and extend by one allowed signed letter or no letter on each side, not both empty. With letters f,g the new matrix is `o(g)⁻¹ M f`. Reject if all images of `0,∞,±1` under that matrix are in a single closed exterior arc of the standard quadrangle. This rejection only drops disjoint open tiles, by convexity. Keep even simultaneous steps, without testing their geometric realizability. Store visited states; the search below exhausts this finite queue.

By connectivity from §3.1, the search includes the state of **every** cell in R for K=Σ. Mark x at a split index when both copies occur as first-tape vertices at a common matrix, regardless of the second tape's vertex. Call the resulting extra set V. Then

    S(Σ) ⊆ K_{U∪V}.                                                  (5)

Indeed every formal comparison gives an actual cell match by §3.1. At that match the two first-tape paths agree in the enlarged fan vertex, so their difference belongs to the subgroup. This reasoning uses actual cells as *witnesses* of the hull intersection, not a geometric feasibility hypothesis on the cuts supplied by the method.

Here are the integers from [the script](../../scripts/z126_skew.py), with one ordered paying pair for the indicated D. The script enumerates the silent starts by `n∈[(p−1)/5,(p+1)/3]` and §2's signed divisor test. For each `D≥3` enumerate positive pairs in the split `(1,D)` by `n′=n/D`, `p/(4D)<n′≤(p+1)/(4D−1)` and positive divisors `a,b|n′` with `4Dn′−p | a+b`. A tuple with multiplier divisible by D exists iff that split pays (TWIST §3).

|p|D|size U|states|matrices|size V|pair for `(1,D)`|indices absent from `U∪V`|
|---:|---:|---:|---:|---:|---:|---|---|
|193|5|36|3262|3248|14|`(2,5,5),(25,1,10)`|`±5, ±25`|
|2521|11|252|75886|75674|196|`(2,11,29),(319,1,22)`|`±29, ±319`|

Replay from repository root:

```sh
(ulimit -v 680000; timeout 60 uv run --offline --no-project python -B scripts/z126_skew.py)
```

In each case this D is the only one at least 3 that pays and only the pair displayed and its simultaneous reversal occur at that split. The reversed split just exchanges the two normalized tapes. The supplied D is prime and does not divide h, so no alternate-portal generators occur there. The tilt 2 fails the TWIST head test: use `a=1`, `b=25,316` respectively, `e=7` and TWIST (6) at defect 1. PERIOD's list test starts at 11.

### Why a missing fan index certifies zero period, not just nonmembership of one pair

Let r,s be the positive magnitudes in the last column. Define the homomorphism L on the free basis (1) to be `+1` at `C_r,C_s`, `−1` at `C_{−r},C_{−s}` and zero elsewhere. By (5) L vanishes on `J₁`. On every permitted generator of N it equals ν: it is zero on the parabolics and on all silent factors and changes compared via Q by construction of U. On the displayed positive factors and reversals and their exchanges it equals 1, since `(u,v,w)` gives `L(C_u)−L(C_{−w})`; on inverses it equals −1. These are all possible nonzero factors by generation and the positive enumeration. The equality persists under conjugation and multiplication, proving (4). This also explains why the obstruction is **not** to reaching the prescribed tilt by unrestricted iteration.

## 6. A narrower next test

A final distinction for `D∤h`. Suppose fan junctions U are already available, i.e. we have `K_U` from §1, and fix one generated split `(k,m)` at D. Keep **only the direct edges of this split** from §2. Set `n(x)=ν(C_x)`. Then the following are equivalent:

* `H_{k,m}` has nonzero period in the ambient normal closure of `K_U`;
* it has nonzero period in `K_U` itself;
* **some path of direct edges joins two junctions in U of different n.**

Indeed if n is constant on the U part of each component, subtract that constant from n on the component (choose zero on components disjoint from U). This defines a homomorphism on (1), zero on P and `K_U`, agreeing with ν on the split by generation. Conversely orient the claimed path, using inverse factors as needed. Its first-tape words `A^u B^v A^(−w)` telescope at intermediate A exponents **as integers**, not just modulo p: all have magnitude `<p/2` by §2. Hence the product follows the allowed fan graph, and its period telescopes to the nonzero difference. For the one-row regime of TWIST this simply asks for two joined junctions of different n: all signed labels on a row in one residue class form a clique, or there are no edges. The multi-row test can use an interior payment whose endpoints have not themselves been supplied as junctions.

This gives a more specific question: in the fan growth of §3, can the first negative junction be converted into a path as above, possibly after further layers? There is a way of computing that growth **independently of the successful rows**.

## 7. A simultaneous elimination order, with no search over donor words

Use `p≥13`. The following algorithm always finishes. It gives a supply of pivot indices at **each** nonterminal stage, not a heuristic based on the nearby points at one prime. Completion of elimination does not supply a payment. §§7–8 reorganize Type II, without establishing it.

In §§7–8 a *negative index* means `χ_p(x)=−1`, not `x<0`. Use centered lifts `−p/2<u,b(u)<p/2`. For each nonzero u, put `Q_u=A^u B^b(u)`; write `Δ Q_u=o(G_u) Δ′`, so

    G_u=[ (1−4u b(u))/p,  2u ;  −2 b(u),  p ].

In the normalized letter word of `G_u`, record the Schreier index at each switch, giving a list `W_u`. The switches alternate A-to-B and B-to-A; put an edge `e_x` at the former, `e_x⁻¹` at the latter, in the two-vertex graph with one edge for each index x. Use the same convention on arbitrary paths; equality of lists means equality of ordered indices with the indicated orientations.

**Elimination.** Start by marking `U₀={1,h}`. At each round mark simultaneously all as yet unmarked x such that `W_x` has exactly **one occurrence** outside the old U. If that entry is y, the same test marks y and its unique outside entry is x (possibly `x=y`). This is exactly the growth `K_U→S(K_U)` of §3 with this start. In particular it cannot stall. Starting with both 1 and h is harmless: `C_h` is the difference of two portal arms, hence silent.

**Proof.** Work in the two-marking groupoid at Δ and `Δ′`. In the first-tape Schreier graph these are 0 and ∞. In fact a first word taking the prescribed starting row line to the prescribed terminal one gives exactly a path of markings: multiplying on the left by the starting marking and on the right by the inverse terminal marking gives an integral determinant-one matrix in F, by that row condition and the parity of p. Normalized tape exchange is an involution on this groupoid (`J Δ J=Δ′=p Δ⁻¹`, likewise at the other marking). Kill all peripheral cycles at 0 and ∞ of the Schreier graph, namely the two long and two short cycles; the involution descends since it exchanges the two kinds of simultaneous parabolic at either marking. Explicitly `A^p,B` at Δ go to `B⁻¹,A^(−p)` and `B^p,A` at `Δ′` go to `A⁻¹,B^(−p)`. Equivalently split the vertices as in §1 and contract the long cycles after killing their fundamental loops, retaining the edges `e_x`. The resulting groupoid is free on these edges between the two fan centers. The edge `e_u` is represented by `Q_u`; `C_u` goes to `e_u e_1⁻¹`.

Here there is a useful exact section. In **each** projection delete the four common edges of the letter graph. These are the two fixed loops and the two edges crossing the centered cuts of the long cycles. Indeed the f exit `[0,1]` is common at `d=0` or `c+d=0`; the exit `[∞,−1]` at `c=0` or `d−c=0` (EISEN §8). On the normalized second tape the same test follows by tape exchange, or by exchanging 0 and ∞ via J. So the remaining two long cycles are now two **paths**. With the junctions split this just chooses the two spanning paths used to read the edge lists; a reduced noncommon itinerary has no adjacent inverse edges in its list. In particular it cannot turn twice at the same index with only one nonempty run in between. The endpoint letters are forced, A at Δ and B at `Δ′`; neither a wrap nor an invisible switch at 0 or ∞ is possible.

The `Q_u` are such itineraries from Δ to `Δ′`; both end matrices give open overlaps. A generic joining geodesic reads the reduced word on each tape. Since no common slit occurs on the first it occurs on neither. In particular the `W_u` are reduced odd lists, and the substitution `e_u→W_u` is the groupoid involution above. The same applies to the actual product `Q_u Q_w⁻¹` at distinct u,w, by free reduction of noncommon itineraries (or use the centered B segment directly). Thus the number of switches of its second word is **exactly** the reduced length of `W_u W_w⁻¹`.

Now `K_{U₀}` is invariant under tape exchange: `Q_1,Q_h` exchange, the parabolics at Δ exchange, and both carriers are available for the other parabolics. Invariance persists on passing to S: exchanging prefix tapes F,G changes `M=o(G)⁻¹ΔF` to `M′=o(F)⁻¹ΔG=p(JMJ)⁻¹`, preserving comparisons. In the first tree, a translate by γ of the `K_U` hull meets it iff `γ∈K_U` or `γ∈K_U C_x^{±1} K_U` for some missing x. This is simply the two copies of x in §1: the canonical paths to them are `A^x` and `Q B^(−b(x))`, and the converse uses invariance of the hull under `K_U`. In the other tree use the same test on `τγ`, since now `τK_U=K_U`. It suffices to test `γ=C_x` for missing x. In the free basis (1) the reduced word of `τC_x` contains exactly as many occurrences of missing generators, counted with multiplicity, as `W_x` contains missing entries. Indeed in following the noncommon paths on the two long spanning paths the word is read by deleting the tree edge `e_1` from `W_x e_h⁻¹`, replacing the other edges by `C_z^{±1}`. Deleting a lone `e_1` between two entries leaves them with the same sign; adjacent `e_1` entries were impossible. The final marked `e_h⁻¹` can at most cancel a marked entry. Here the use of the actual noncommon section ensures no additional peripheral words, not just equality modulo their normal closure.

Consequently the other-tree test is exactly the one-occurrence rule (zero is impossible by invariance). The double-coset equivalence is symmetric in x,y by the involution, proving the pairing. Apply the intersection rule of §3.1 and strict growth from §3.2. ∎

**First layer.** After one round the marked set is exactly

* all signed divisors of h;
* `x=h−v` for nonzero integers v,t with `(4v+1)(1−4t)=p−4`.

All have `ν(C_x)=0`. For the verification, a normalized `G_x` with two runs `A^s B^l` has `p=1−4sl`, `x=−l`; this supplies exactly the signed divisors, and conversely each gives two runs by the formula for `G_x`. Suppose it has `n≥4` runs (even), with exponents `a₁,…,a_n`. The absolute lower right entry p is the absolute negative continuant of the doubled powers. It is at least

    n+1 + (2|a_j|−2) j(n+1−j)

for each j: the absolute continuants dominate the all-positive ones by the recurrence on successive ratios (`|r_i|≥2|a_i|−1/|r_{i−1}|`), and the all-positive minimum has all other digits 2, giving the displayed affine function by the tridiagonal determinant. Thus no exterior exponent can have magnitude h or larger, and no interior one can have magnitude at least `h−1`, since `h≥3`. Two adjacent old entries are impossible: their intervening exponent would have magnitude `h−1` on either cycle. It follows that if precisely one entry is new then `W_x` has length three with new middle, begins at 1 and ends at h (`b(1)=−h`, `b(h)=−1`). Thus

    G_x=A B^t A^v B^(−1),       x=1−4tv−t,     p=4x+4v+1.

This gives the displayed factorization. Conversely its two factors have the same sign and magnitudes at least 3, giving `|t|,|v|≤h/3`, `x=h−v`, `b(x)=−h−t` by the determinant. Multiplication gives that exact `G_x`; the middle entry is `h−v=x`, distinct from 1,h. The period is zero: in TWIST §3's weight for the arm the numerator is `1+sgn t+sgn v−1=0`. For the two-run arms use the zero portal weights. This proves the description.

**The length-two test and the gap.** Take x,y of opposite character. If the reduced length of `W_x W_y⁻¹` is two, `Q_x Q_y⁻¹` is signed three-run on **both** tapes with odd period, so it pays by EISEN §6. Conversely every one-turn word occurs: a positive pair has no common crossing (the two requested orientations conflict there), hence the centered paths force the two arms as above. In particular here one need not hope that a short path in a quotient lifts to a short word. For a tested split retain the actual divisibilities of its three powers on each tape.

There is a useful early exit. A **negative** x added in the second round with `|W_x|=3` suffices. At least one of the two outer entries was already marked. It must be a signed divisor of h: the additional first-layer entries and their b-coordinates have magnitude at least `2h/3`, whereas each exterior power of a four-run word has magnitude at most `(p+3)/8=(h+1)/2` by the preceding bound (at `h=3`, i.e. `p=13`, the extra index is 4 with `b=−4`, also excluded). For a last entry that is a signed divisor, use the matching one-entry list from the first layer. For a first entry apply the same argument to the inverse paths starting at `Δ′`: the **common prefix** cancels in `W_y⁻¹ W_x`, and swapping both colors carries the signed three runs at that marking to Δ. In this last case the eigenvalue on the kernel of `Δ′` mod p agrees with that for `Q_x Q_y⁻¹` on the kernel of Δ, by conjugation by `Q_y` (it identifies these lines). The color swap brings this back to the original character test. This is an unrestricted Type II exit; it need not use a tested tilt. Both branches matter: at 13, `x=5, W_5=(1,4,5)` pays only at `Δ′` via `Q_3⁻¹Q_5` (Opus C §2). This `Δ′`-only common-prefix case accounts for 108 of the 932 early exits checked by Opus B below 1200.

**Control.** The same script in §5 computes the lists by signed even division on the two rows of `G_u`, checks the full matrix by remultiplication, and tests elimination and all opposite-character pairs among the marked indices **only on the Δ branch** by longest common **suffix**, stopping at the first successful round or after five. At 2521 the first five marked sizes are `50,120,236,426,616`, with `0,0,16,118,228` negatives. There is **no** Δ-based length-two match on those marked ends through round four. At round five the opposite-character pairs (negative first) are `(-29,2),(-22,319),(22,-319),(29,-2)`: precisely the tilt-11 success, now reached without inserting a winning row among the donors. At 3361 the sizes are `68,162`, with `0,2` negatives, and the second round already has `(-29,1),(-29,841)` for tilt 29. Opus C also found first `Δ′` (common-prefix) matches in rounds five and two respectively. **DATA** (Opus C §2, independent engine): among the 233 primes in its range, only 2521 has no Δ-based payment among the indices marked through the first negative layer. These calculations concern the two-seed fan growth, not Σ of §§4–5 or global or symmetric minima.

## 8. Only two positions can supply the last junction

Give each marked x its birth layer. For a newly born x paired with y, let its **position** be the 1-based position of y in `W_x` (the unique outside occurrence at this round). Use the ordered pair of positions for `x↔y`.

**Theorem.** On every based paired-positive winding-one pair, **every** latest-born endpoint on f, in the sense below, has type `(1,1)` or `(2,2)`. Using completion in §7, Type II(p) holds iff some pivot passes one of the following tests:

1. At `(1,1)` use `N=|xy|, e=4N−p`. Require `e>0` and a positive divisor w of N with `w≡−|x| mod e`. This still carries the full Type II divisor test at N with one end prescribed; the pivot nominates the row.
2. At `(2,2)` put `a=W_x[1], b=W_y[1]` (first entries). Require `χ(x)≠χ(b)`. **No divisor test is needed.** The pivot forces `Q_x Q_b⁻¹` to have signed three runs on both tapes. In particular at the *first* negative layer any `(2,2)` pivot with x negative pays, since b is earlier.

These are for full II. If looking for a period in a particular split, retain exactly the run divisibilities on the output; do not infer them from the position.

**Proof.** Write `Ψ` for substitution by the lists, with reduction. In each round it preserves the edges on the old indices as a groupoid (their lists use only old indices). Write

    W_x = P e_y^σ T,         W_y = R e_x^δ U

with all four outside lists on old edges. In `Ψ(W_x)=e_x` only the occurrence inside `W_y^σ` can contribute x, so `σ=δ` and the old words on each side must separately cancel. In particular if x has position one, so does y (`P` empty implies `R` empty). If both positions are two then necessarily

    W_x = e_a e_y⁻¹ W_b,        W_y = e_b e_x⁻¹ W_a,

because `P=e_a,R=e_b` and `Ψ` is an involution. This proves test 2 by §7, including the case `x=y`. In test 1 the initial exponent on the second tape is y, by the centered paths. The signs of x,y agree: the sign of the ratio of upper-right to lower-right in `G_x` is the sign of its first A exponent by successive signed even fractions (each reciprocal tail has modulus less than one), and the ratio is `2x/p`. Thus §2's opposite divisor gives the required three-run pair with starts `|x|,|y|` (indeed `p∤xy`, so `(N,e)=1`).

Conversely take a paying pair. Its two f indices are of opposite character. Put the later one first, inverting the loop if necessary, so the two paths compared are `Q_x,Q_z` with z born no later than x. The reduced list `W_x W_z⁻¹` has length two. The pivot y of x survives: if z is earlier it uses only old letters, and if simultaneous its unique new entry is different by the pairing (even a self-pair `y=x` cannot be the partner of `z≠x`). Both lists are odd, so after common suffix deletion the remaining lengths sum to two and have equal parity. Only `(1,1)` and `(2,0)` remain as `(0,2)` would lose the pivot. Thus the position of x is at most two. If first, the product has first g index y, and the actual starts have product `|xy|`. The opposite end on f gives test 1 by (2). If second, both surviving entries are from `W_x`, so `W_x=e_a e_y⁻¹ W_z` with z old. Applying `Ψ` gives `W_y=e_z e_x⁻¹ W_a` (no cancellation against x). This is test 2, with `b=z`. ∎

**Sharper gap.** At 2521 the 16 first negative x have positions `(3,3)` eight times, `(2,4)` and `(4,2)` four each, none of the two paying shapes. At 3361 the two first negatives have `(1,1),(3,3)` once each (script above). Thus automatic existence of a paired pivot, even a negative one, does not force either shape at its birth. One concrete next test is to propagate the **old prefixes** P,R in the preceding identities from an unmatched first negative layer to a later `(2,2)` of opposite character or a `(1,1)` with a paying row. The former would not require a separate actual-divisor input; the latter still needs the exact class on `|xy|`. In particular the unmatched `(2,4)` case supplies only one of the two cancellations needed by test 2. Neither this propagation, an alternate Type I exit, nor uniform supply in any tested tilt is established here.

## 9. R2: synchronize the two ends before taking the first negative

Assume `p≥13`. Use §7's one-occurrence rule **starting with the empty set**, numbering the batches of new indices 0,1,2,… . Write `L_i` for batch i (not cumulative), `S=L₀`. A negative means χ-negative. Here are the conclusions:

* `S=±Div(h)`, `h=(p−1)/4`. Every member is χ-positive by §7's zero portal weights (also by reciprocity and the supplement at two). In batch 1 all pairs are `(2,2)` **from both ends**. A negative in this batch pays Type II.
* If batch 1 has no negative, **every** batch-2 pair is `(1,1)` forward and `(3,3)` backward, vice versa, or `(3,3)` both ways. A negative in either of the first two cases pays Type II. Hence if the first χ-negative index is born in batch ≤2 and Type II fails, every batch-2 negative belongs to the last case: length-five lists, six runs each, and all four exterior powers of `G_x,G_y` signed divisors of h. §11 gives conditional tests there, not a proof of payment.

This synchronization is not just symmetry of the matching. Its key is that three consecutive old entries **at an end** are arithmetically impossible in a newly activated list (§10). The conclusion does not use a global, symmetric or specified-center minimum.

### Order and lengths

The unseeded batches are a **combinatorial re-indexing** of §7. We do not apply the two-hull interpretation of `K_U` at the empty start: it used `1∈U` with tree edge `e_1`, which now counts as outside. We use the involution, old-letter closure, position lemma and lift of length-two reductions. At 2521 the 16 first negatives in §8 were for the **seeded** rounds; unseeded batch 2 has eight negatives, all `(3,3)/(3,3)` (Opus D/E).

An old list uses only old letters, so by the involution no as-yet unmarked list is entirely old. Thus starting without seeds is legitimate: batch 0 gives the singleton lists, containing 1 and h, and thereafter progress follows by comparison with §7 (enlarging the marked set cannot prevent an otherwise available addition). Each round is paired by the same involution argument. Reflection `x↦−x` negates the indices. Reversal and color exchange `x↦−b(x)` reverse the lists and replace every index z by `−b(z)`: invert the portal paths, then exchange A and B on both tapes. This follows also by conjugating by `[0,−1;1,0]`, which swaps the two markings. Both symmetries preserve batches and χ. In particular a backward position means the position counted from the end of the **same list**, and counts as a forward position in this ordering too. The pairing itself is forced independently of the order: in any perfect matching of rows to occurring indices the singleton rows are compulsory, and inductively so are the one-occurrence assignments. The §7 matching is the same since the original two seeds have singleton lists.

Use `f(z)=nearest(p/(4z))` on nonzero centered indices. It is the first power of `G_z` by the strict signed even-fraction bound in §8. The last power is `f(b(z))` by reversal. In particular if `W_z` has one entry then `z∈S=±Div(h)` and `W_z=(h/z)` as in §7. Hereafter statements such as `s|h` permit signed s.

**Two-entry rule.** If `W_x` has at least three entries and starts `s,y` with `s∈S`, then `y∉S` and the last power of `G_y` is `−s`.

Reflect so `s>0`, put `a=h/s`, `x=a+j>0`, `q=4sx−p=4sj−1`. We have `j≠0` since x is not in S. The second power t is nearest to `x/q`, by applying `A^(−s)` on the left and reducing the second column. So `sgn t=sgn j`, `b(y)=−a−t` by the centered B path. We have

    |4st−1| < 2(a+t).

Indeed `x>|q|(|t|−1/2)`; substituting this into `2(a+t)=2(x−j+t)` and subtracting `|4st−1|` gives strictly more than `(4s−2)(|j|−1)` for positive j, or `(4s+2)(|j|−1)` for negative j (use `|t|≥1`). Thus `f(b(y))=−s` since `4s(a+t)−p=4st−1`. If y were in S we would have `f(b(y))=−y` by the singleton formula, hence `y=s` and `b(y)=b(s)=−a`, contradicting `t≠0`.

This already proves the batch-1 assertion. With just one occurrence outside S no two initial or terminal entries can both be old. Hence the length is three with the middle new, on both paired lists. Use §8 test 2, or §7's length-three exit with a singleton partner. These arguments use actual signed words and do not require a tilt to be in the tested range.

**No preimage.** No member y of `L₁` is `f(z)` for any centered index z. Indeed `r=f(y)∈S`, so `U=4ry−p≡−1 mod 4r` and `U≠−1` (else y belongs to S). Thus `4|r|−1≤|U|<2|y|`, implying `|y|≥2|r|`. If `f(z)=y`, monotonicity on the positive half after taking absolute values gives `|z|<|y|`. But then `|4zy−p|<2|z|<2|y|` forces `z=r`, impossible. Thus if a list starts or ends with an index in `S∪L₁`, that index must lie in S (use reversal at the other end).

## 10. The three-old obstruction

Suppose `L₁` has no negatives. We prove that a batch-2 list of length ≥5 cannot begin with three entries `s,y,z` in `S∪L₁`. In this section lower-case x,y,z are consecutive indices only as specified, not necessarily paired; A,B denote the shears and d,λ are local integers. Reflect so `s>0`. By §9, `s∈S`, `y∈L₁`, and, for the first three powers `s,t,c` of `G_x`,

    z=y+c,    G_y=A^r B^u A^v B^(−s),    r∈S,    b(y)=−a−t,    a=h/s.

Letters here denote the signed powers; all are nonzero. Put

    d=4st−1=4ru−1,      U=−4sv−1=4ry−p,      y=uU+s,
    N=|st|=|ru|,        E=|sv|=|r(y−h/r)|,   R=|r|,    ε=sgn t.

These follow by multiplying `G_y` and comparing its bottom row with `(2(a+t),p)` and top right with `2y`. In particular `s,R` divide **both** N and E. Since the lower right entry p is positive, `tv<0` by the sign of a signed even continuant (strict dominance at every step). Thus

    d=4εN−1,        U=4εE−1,        r<0 ⇒ ε=−1.                        (6)

For the last implication, if `r<0,t>0` then all four powers of `G_y` are negative, giving `ν(C_y)=−1` by the arm weight (as in §7), excluded by hypothesis.

The integer `a−v` is the middle index of `W_y` mod p: it is `−r/d` there, since `d(a−v)=pt−r` by `a+t=r−dv`. This index was born with y, so `k=x−(a−v)≠0`. Define

    m=dx−pt=dk−r,        q=4sx−p=4sk+U,
    U′=4rz−p=U+4rc,      λ=s−dc.

The signed even divisions on the second column of `G_x` give, after two and three powers, respectively,

    2|m|<|q|,          |q−4mc|=|U′+4kλ|<2|m|.                        (7)

Indeed the reduced columns are `(-2m,−q)` and `(-2m,−q+4mc)`. We need two small consequences of these strict inequalities.

### 10.1. The next old index has the same first power: `f(z)=r`

We show `|U′|<2|z|`. If `|u|≥2`, then `R≤N/2` and `N≥2`. Thus `|m|≥3N|k|` and `|U|>2N|k|` by (7). It follows that

    |c| < |U|/(12N) + 1/3 + 1/2 ≤ |U|/(2N).

Consequently `|U′|≤2|U|` and `|z|≥2|U|−s−|c|>|U|`.

If `|u|=1`, put `ρ=sgn r`, `n=E/R≥1`. Then `N=R`, `z=ρ(4Rn−ε)+s+c` and `U′=4εRn−1+4ρRc`. We have

    |c| < (4Rn+1+4s)/(4(3R−1)) + 1/2 ≤ n/2+9/8,

so `|c|≤n` (including `n=1,2`). For `ρ=ε=1` substitution immediately gives the desired bound: `U′≥−1` and `2z−U′=4R(n−c)−1+2s+2c>0`. If `ε=−1`, use `3R+1` in the denominator to get `|c|<(n+1)/3+1/2`. For `ρ=1` we need `4Rn+1+2s+(4R+2)c>0`. This follows from that bound for `n≥2` (already at `R=s=1`), and from `|c|≤1` at `n=1`. For `ρ=−1` we have `z<0,U′<0` and need `4Rn+1−2s−(4R+2)c>0`. Only `c>0` needs checking. Then k must be positive (`k<0` gives `m>0,q<0`), and `m,q<0`. Use `4Rn+1−4s` in the numerator instead to get `c<n/3+1/2`, hence `c≤n/2`. This proves the inequality. The remaining sign case is excluded by (6).

### 10.2. A forced quadratic exception

If `z∈S`, then `U′=−1` by §10.1. For `ε=−1` we have `|λ|≥3N+1`; for `ε=1` we have `c<0` since `U′=−1` and `r>0`, so `|λ|≥4N`. Both violate `|4kλ−1|<2|m|≤2(5N+1)|k|`.

Thus `z∈L₁`. Write `G_z=A^r B^u′ A^v′ B^(−l)`, so as above

    z=u′U′+l=uU′+λ,         |l|≤min(|ru′|,(|U′|+1)/4).

If `u′=u` this requires `|λ|≤N`, impossible since `|λ|≥3N−ε`. Otherwise `4|λ|≥3|U′|−1`. By (7), with `i=|k|`,

    (12i−4)|λ| < 6|m|+1 ≤ 6((4N−ε)i+R)+1.                         (8)

If `c≠ε`, then `|λ|≥4N−ε+1`, impossible already at `i=1` and with larger slope on the left. With `c=ε`, using `|λ|≥3N−ε` excludes `i≥2` by substitution except possibly `N=1, ε=1`. In that exception `r=s=1`; `k<0` would require `q<0` and then `|q|<4i<2|m|`. For `k>0` use `m=3i−1` in (8), again impossible.

We have `i=1, c=ε`. Since `E≥s`, q has sign ε (a possible `q=−1` violates (7)). Hence `m>0`, `k=ε`. In (8) use `|λ|=4N−ε−s` and `m=4N−ε−r` to get

    8(N−s)+6r < 2ε+1.

Thus `r<0`, `ε=−1`; either `s=N` or `R=N` since both are divisors of N. From (7) and `4|λ|≥3|U′|−1`, now with `U′=−4(E−R)−1`, obtain

    2(E+s)>4N+R,       3(E−R)≤4N−s.

If `s=N`, then E is a multiple of N, `N<E≤R+N`, forcing `E=2N,R=N`. If `R=N`, then E is a multiple of N strictly between N and `3N`, and the first inequality forces `s>N/2`, so `s=N` again. This leaves

    r=−s=−N,      t=−1,    v=2,   p=dU+4rs=28N²+12N+1,    x=7N.

### 10.3. The exception has two more new entries

At this x the first five powers are `N,−1,−1,−1,−1`, by signed division (after the third power the second column is `(-10N−2,−8N−3)`, then `(6N+4,−8N−3)`, then `(6N+4,4N+5)`). Thus the fourth and fifth indices are `(3N+1)/(8N+3)` mod p and one less. Equivalently they are the centered w with `7w≡7N+3` or `7N−4` mod p.

Neither is old. For `N≥5`, write `7w=j p+δ`, with `δ=7N+3` or `7N−4`, `1≤|j|≤3`; `p≥20(7N+3)`. So `|w|>p/9`, `|r₀|=|f(w)|≤2`, and `|4r₀w−p|≥(p−8(7N+3))/7>p/12` since `4r₀ j≠7`. This excludes S. In `L₁` the second exponent `u₀` is nearest to `w/(4r₀w−p)`, so `d₀=4r₀u₀−1` satisfies `3≤|d₀|≤16` by `|d₀−p/(4r₀w−p)|<2|r₀|`. As for y above, `d₀w=p u₀−l₀` with `|l₀|≤(|d₀|+1)/4` (negated last exponent, using `4r₀u₀=4l₀t₀`). But `d₀δ+7l₀` is divisible by p and has magnitude strictly between zero and p: `|l₀|≤4` and `3(7N−4)−28>0`, `16(7N+3)+28<p`. For `N=1,2` the primes are 41,137, with respective w pairs `(19,18),(22,21)`; the first two powers are respectively `(1,1),(2,1)` for both entries, and `|d₀w−p u₀|>(|d₀|+1)/4`. For `N=3,4` the levels 289 and 497 are composite. Thus a single outside entry is impossible, proving the three-old obstruction.

**Conclusion.** Reversal excludes three old entries at the other end too. A batch-2 list has length 3 or 5. At length 3 at least one exterior entry is old, hence in S; a negative therefore pays by the singleton-partner argument in §7 (including the other portal). At length 5 the pivot is precisely in the middle. At length 3 a middle pivot would put both ends in S and would already have been added in batch 1. By §8 a first-position pivot pairs only with first, and by reversal a last-position pivot pairs only with last. Thus if one member has length 3 the other has length 3 as well; otherwise both have length 5. This proves §9's claims, since old endpoints must be in S.

## 11. Two arithmetic exits at a synchronized negative pair

Suppose we are in the remaining batch-2 case of §9, `x↔y`, both lists of length five. Take x negative. Then y is negative as well: the old indices in S are χ-positive by §9 (zero portal weights), those in `L₁` by hypothesis, and the substitution preserves the product of the characters on a list. Indeed on a loop this is `χ(C_u)=χ(u)` from (1), preserved by τ by inversion of the diagonal residue, and `W_1=(h)` with `χ(h)=1`.

Write the **powers**, not switch lists, of `G_x,G_y` as

    (s,t,v,w,j,l),       (σ,t′,υ,ω,ι,λ).

The second list uses distinct symbols for the corresponding powers. In (9) use new scalar names α,β,γ,δ; the shears remain A,B. Then

    δ=1−4st=1−4σt′,            α=1−4jl=1−4ιλ,
    β=−s−δv=λ+αω,             γ=−σ−δυ=l+αw,
    p=αδ+4βγ.                                                       (9)

To verify, put `m=y−v,n=x−υ`, the second switch indices. By §8 on the prefixes at a position-three pivot, `Ψ(e_s e_m⁻¹)=e_n e_σ⁻¹`. This lifts without wraps by §7, giving the paired signed three runs `(s,t,−m),(n,−t′,−σ)`; the B powers come from differences in the b-coordinate. Thus `st=σt′` and `pt=σ−δn` by §2. Reversing gives `jl=ιλ`. At the cut after three powers of `G_x` the matrix

    o(A^s B^t A^v)⁻¹ Δ A^x = o(B^w A^j B^l) Δ′ B^(−b(x))

has top left α, bottom right δ, top right `−2s−2δv`, bottom left `2(δx+pt)=2(σ+δυ)=−2(l+αw)`. Exchange x,y to finish (9). In particular `2|β|,2|γ|>max(|α|,|δ|)` by the strict continuant inequalities at the two ends of the two words. Thus `βγ>0`; by reflection use `β,γ>0`.

**Sign interruption.** At least one of α,δ is negative. In fact (1) and TWIST §3 give

    4ν(C_x) = sgn(s)(1−sgn δ) − sgn δ + sgn α + sgn(l)(1−sgn α)    (for β,γ>0).

Indeed the arm numerator is `sgn x` plus the last five signs, using PERIOD §7's Ω calculation. Here `sgn v=−sgn δ`, `sgn w=sgn α` by (9), `sgn x=sgn s`, and t,j have their signs from the two diagonals. Apply the same formula on y. If `δ<0<α`, necessarily `s,σ>0`; if `α<0<δ`, necessarily `l,λ<0`. If both are negative, `s,l` have the same sign, as do `σ,λ`. Thus in the mixed case we can arrange `δ<0<α` by reversal and reflection if needed.

**Mixed case.** Set `q=−δ`, `e=qα`, `N=βγ`. Here `4N=p+e`. The following tests do not require new factors of N:

* If `(α,q)=1` and `s=−λ`, Type II holds. Indeed `β≡−s mod q` and `β≡λ mod α`. Moreover `s|h` and `α≡δ≡1 mod 4s`, so `s|N` by (9). Thus β and s are actual opposite divisors modulo e. For `k=(β+s)/e` take denominators `N,pNk/β,pNk/s`.
* If `(α,q)=1`, `t=−ι` and `t|βγ²`, Type I holds. Indeed `4βt≡−1` modulo **both** q and α, by `4st=1+q`, `4λι=1−α` and the same two congruences for β. So `R=βt` divides `N²` and `4R≡−1 mod e`. Write `R/N=u/v₀` reduced; both `u,v₀|N`. Then `pu+v₀≡0 mod e` since `(N,e)=1`. With `k=(pu+v₀)/e` use denominators `N,Nk/u,pNk/v₀`. Here `p∤N` since strict dominance gives `p≥4βγ−(2 min(β,γ)−1)²≥4 max(β,γ)−1`. Thus `p∤k` by the displayed formula.

The exchanged tests use γ instead of β. Coprimality in either test can be replaced by checking the indicated congruence modulo e itself; the two residues separately give only the lcm. These tests are transfers **using both ends** of a synchronized pair, not a way to force an arbitrary window.

**Example of the change of type.** At `p=1129`, take `x=385,y=380` with power lists `(1,1,4,5,−1,1)` and `(1,1,9,2,−1,1)` (verify by multiplication in §7). The lists of indices are `(1,376,380,−281,−282)` and `(1,376,385,−281,−282)`. Here `h=282`, `W_376=(1,376,282)` and `W_{−281}=(−1,−281,−282)` by signed division. Hence x,y are in batch 2 and meet the synchronized equations, but 1129 lies **outside** the first-negative regime: batch 1 already has four negatives (Opus D). Equation (9) gives `δ=−3,α=5,β=11,γ=26`, and the sign formula gives odd period. The type-I test works with `t=1=−ι`: `N=286,e=15,R=11,u=1,v₀=26,k=77`.

**DATA (Opus D/E, §0).** At all primes `p≡1 (4)`, `13≤p≤5200`, the first negative appeared in batch 1 or 2 (33 times in batch 2). Only at 2521 were all first negatives synchronized length-five pairs; D's structural pass to `p<8000` found no other such prime or later first batch. Through 5200 the two-negative-diagonal case occurred at 277, 2293, 2797 and 3361. Of the synchronized first negatives, the Type II test passed at 3037 and, only via the direct mod-e form, at 1741, 3613 and 4261. All four primes already had a length-three negative. Type I never passed in this regime. Thus neither exit was decisive in this range.

**Gap.** If the first negative appears by batch 2, the only geometry not automatically paid by §§9–10 is synchronized length five. Synchronization does not force alignment of the two residues in the mixed case or decide the two-negative-diagonal case. For instance the pair at `p=2521`, `x=365,y=723`, has lists `(2,720,723,314,315),(1,360,365,−628,−630)` and powers `(2,1,3,4,1,−2),(1,2,5,2,−2,1)`. The entries 720,360 have lists `(1,360,315),(2,720,630)` and 314,−628 have lists `(2,−628,−630),(−1,314,315)` by §7, giving the synchronized placements. It gives `α=9,δ=−7,β=19,γ=34`, with neither equality in the two tests even after exchange. The separate §7 suffix match works later. A specific missing move is to adjust the two old signed triples giving α and δ so their **same-side exterior** or **opposite middle** powers agree with the signs above, or to change the synchronized row using a later interruption. At a general p the first negative need not be presumed this early: §7 forces some negative eventually, but the three-old argument uses that old nonsingletons have only four powers, not true at arbitrary depth. No ES proof.
