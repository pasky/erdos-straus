# UNWIND — compact crossings and cusp transport

## 0. Status

Result: At each prime p≡1 (4) there is a based paired-positive return of odd theta winding ≪p^{1/23}; a long excursion can be cut at **both compact ends**, not at its thin middle.
Label: PROVED (rel. EISEN §§5–6,8,10–13, MINWIND §§6–8, WINDSEMI §§19.1,19.6–7 including Bourgain–Gamburd expansion; §4 also an integer pressure check).
Scope: Odd winding, ineffective, not winding one. Nonidentity embedded-map symmetry of an individual one-turn class visiting O would require the single-field line, which misses 3361 (§6). One common crossing height even just in the two O fans restricts winding one to O(√X log X) primes through X (§7). No proof of Type II, ES or eventual ES.
Review: none
Triage: RECORD (repository relaxation only, cross-review owed; no external priority claim); BARRIER-SCOPED (§§6–7)
STATUS delta: proposed §1B if promoted: ν ≪ p^{1/23} at primes 1 mod 4, with ≫ p^{18/23} prefix-free g words at a common such odd winding for all sufficiently large p (UNWIND §§1–5, relative to the preceding inputs, finite pressure test); supersedes WINDSEMI §19.

`EISEN` = `notes/z114/EISEN.md`, `MINWIND` = `notes/z115/MINWIND.md`, `WINDSEMI` = `notes/z116/WINDSEMI.md`.

| Screen | Check |
|---|---|
| F1 odd squares | The signed cover uses the nontrivial quadratic character in EISEN (5); it cannot deliver an odd winding at a square. |
| F2 8/131, 8/241 | 131 is outside the prime 1 mod 4 geometry; at 241 winding one only requires the level-2 shears, not even multiplier in EISEN (7), the extra condition for 8. |
| F3 4545 | Prime-only cusp types and lattice labels. At 4545 odd winding 3 does not shorten to one (EISEN §9). |
| F4 restricted | The target at O is full Type II, not (★), a prime modulus, one cofactor, or the Fricke-fixed sector. |

**Plan.** The old directed layer argument pays for long thin grids through a global count of their boundary. Instead, a whole pair of grids makes a directed excursion whose **two** ends land in compact cells. We bound the leakage of removing long excursions from either side of a cut by the compact population of that side. §1 bounds this population with a special discount for narrow cells between nearly coincident slits; §2 is the geometric joint that makes the discount work. §3 joins the bounds at different fixed compactness cutoffs, §4 uses a finite sequence of such cutoffs. The coarser cubic-root version without the discount can be read separately at commit `51cd50b12`.

## 1. Almost coincident slits (PROVED)

Let p be prime 1 mod 4. Use the signed two-sheeted overlay of `EISEN` §11 and the circulation μ of `WINDSEMI` §19.1. In their crossing table **divide a,b,c,d by √p**, so `ad+bc=1`. At a crossing the primal height is `a/(a+d)` and μ across each directed dual edge is its increase along the primal segment (source 0, sink 1).

Use a compactness cutoff K≥2: call a dual cell or dual edge K-compact if the cell or its corresponding primal segment has a point where both normalized charts have cusp heights bounded by K (standard level-one cusp heights, maximum over primitive rows; allow closures). For edges require an interior point of the primal segment. The two incident cells are then K-compact. Write `p^{-1/4}≤σ=o(1)`. For a dual cut let Q(K) count **both directions** of cut edges that are K-compact and have `μ≥σ`, with weights μ. This is not assumed to be a balanced subflow. It is nondecreasing in K and at most O(p) by `WINDSEMI` §19.1.

### 1.1. A small crossing weight needs a pair of aligned ends

For fixed K, the number of K-compact edges with `μ<σ` is

    Oε(p^{1+ε}σ²).                                                   (1)

Moreover each such segment lies on one slit of a pair of f,g slits whose endpoints agree up to O(σ) in the two charts, with **opposite** orientations. Here and below this means distance of the two ends on the projective circle in bounded local coordinates after transporting the slits into the same plane. It does not mean these two slits have to cross each other. On any fixed compact part their geodesics are within O(σ) of one another there, by smooth dependence on distinct ideal ends.

Indeed, the normalized relative chart matrix is bounded (it sends one point in a fixed compact into another, with compact point stabilizer), so all four normalized determinants at both interior endpoints are bounded (`MINWIND` §8.3). Treat an f segment; in straightened f coordinates the two g endpoints at a crossing are, up to reflection, `−a/c,b/d` and the crossing ordinate satisfies `Y²=ab/(cd)`. The lower ordinate is bounded above, the upper bounded below, at the ends that exist. The g proof interchanges b,c and the fan widths; reversing both systems interchanges a,d and b,c and complements the height. Allow either width, 1 or 2.

* A first segment cannot have small μ: at its upper end `a≪σd`, so `bc` is bounded below and `Y²≪σ`, impossible. Reverse for a last segment.
* A shared endpoint step, up to reversal, is `(a,b,c,d)→(a,b+ka,c,d−kc)`, k=1 or 2. Thus `ac≪σ`. If c is small enough, `ad` is bounded below, hence `c≪σ`; the lower ordinate bound `ab≪cd` gives `b≪σ` too. This is the required pair at the lower end. Otherwise `a≪σ` and `bc` is bounded below, so at the upper end `d−kc≪a` by the upper ordinate bound. But then `μ=kac/((a+d)(a+d−kc))` is bounded below.
* Opposite step: write `a′=a+kb, d′=d−l c′` with k,l in {1,2}; d and c are comparable by the table. They are bounded below by the determinant and bounded entries. Now `kbd+la c′≪σ`, forcing `b≪σ`, a bounded below, and `c′≪σ` too; `a′d=1+b c′` as in `EISEN` §12. Here the **third side** joining the initial target and final source of the opposite quadrangle is the companion slit: in the f frame these points are within O(σ) of 0 and ∞ respectively, since their normalized determinant coordinates are `(b,d)` and `(a′,c′)` in absolute value.

Returning to integral coordinates, sum `τ(r)τ(p±r)` for `1≤r≪pσ²`. The table determines the old quadruple also in the opposite case, and the crossing multiplicities are bounded (`EISEN` §8). This proves (1) by the elementary divisor bound.

### 1.2. At most one obstruction in a fixed ball, off a smaller set

Work in the f chart of a label, with row lattice Λ as in `MINWIND` §8.1. Suppose the shortest row has length ≥η for some fixed η>0. In any fixed closed hyperbolic ball in this chart, both charts stay in compact parts of their respective quadrangles. Indeed the height formula for the g image uses rows of Λ as denominators, cf. `MINWIND` §8.3; after recentering just once in g, the entire image of the ball is in a fixed compact of the plane. Thus the f and g slits encountered, including companion sides of incident quadrangles, come from fixed finite lists in the two coordinates. In particular any one f label of this kind contains only a bounded number of K-compact cells, for any fixed K (use a ball covering the truncated f quadrangle).

Except at `O_{ε}(p^{1+ε}σ³)` such labels, all weak segments, meaning `μ<σ`, encountered in the ball belong to **one pair** of almost coincident slits, if there are any. To prove this, the companion in §1.1 is unique in the finite lists for sufficiently small σ, since the relative matrix and inverse are bounded. Two distinct pairs give at least three distinct projective directions matching within O(σ). Thus the relative matrix is within O(σ) of one of finitely many determinant-one matrices rational up to scaling: a projective map is uniquely and smoothly determined by the images of a triple of distinct points, and the exact triples here are rational. This includes the case of slits sharing a cusp (the two matches for a shared direction must agree for small σ).

Here is the quantitative count at one such center `L/√d` with L integral of positive determinant d. Up to sign the actual relative matrix is `M/√p` with M integral of determinant p. For `N=adj(L) M` we have

    det N = dp,     N = √(dp) I + O(σ√p),     tr N = 2√(dp) + O(σ²√p).

The last assertion follows by taking the determinant of the difference from the scalar. There are `O((1+σ²√p)(1+σ√p))` choices of trace and first diagonal. The off-diagonal product is prescribed and nonzero: otherwise p divides one diagonal, impossible for large p. The divisor bound gives the claimed count as `σ≥p^{-1/4}`. A relative matrix specifies the f label downstairs (the row lattice specifies the coset), with at most two choices upstairs. We may also discard O(1) initial labels with a common side in the fixed ball: there are O(1) common sides and boundedly many f neighbors within this fixed chart distance, by local finiteness. All implicit constants may depend on the ball and η.

### 1.3. Compact-cell estimate with a narrow-strip discount

For each fixed K there exists a fixed larger K′ with the following property. **One side S** of any cut admits this bound on its K-compact cells:

    #ordinary + σ · #narrow ≪_{K,ε} Q(K′)/σ + p^{1+ε}σ³ + 1.         (2)

The choice of side switches at most once through nested cuts. The narrow cells are contained, within the K-compact part, in an O(σ) strip along an f slit, between that slit and its almost coincident g companion. Moreover **every K-compact edge incident with a narrow cell has μ<σ**. This last assertion is part of the selection of which cells to discount.

Use the f labels with shortest row ≥η, taking η sufficiently small in terms of K and the fixed walk below. Every K-compact cell has such an f label since the relative matrix in the two quadrangles is bounded. Fix an anchor near the center of each retained f tile, at a uniform positive distance from its sides and generic with respect to the g slits. Write N₀ for the number of retained labels and n for the number with their anchors on the first side.

Take the fixed lazy walks of length l in `MINWIND` §8.1 with the mean-zero norm ≤1/8 and probability of failing shortest-row condition 1 at the endpoint ≤1/100 from any retained label. This uses only the proof of 1 there, not the angular conditions 2,3. In the initial f chart put a fixed ball around the center large enough to contain the truncated tile, its neighbors' centers and small patches there, and every possible endpoint center patch of the l-step walks. Use §1.2 for this ball, ignoring its exceptional starting labels. All paths in it below are compact in both charts with cutoff K′ chosen large enough.

For each remaining initial label there may be one almost coincident pair. Ignore walks whose final f tile lies across the f slit of this pair from the initial center. This costs at most **1/4** of the probability: in the f quadrangle tree every endpoint across that slit requires the same first step of the reduced path, and the four first-step sectors are equiprobable by symmetry, excluding the possibility of no reduced step. This argument is upstairs, even if tiles are identified downstairs. The two endpoint anchors of every remaining comparison are on the same side of both slits: they have uniform clearance in the fixed ball. Their geodesic therefore crosses neither. Generic perturbations preserve this, so every segment crossed has `μ≥σ`.

Choose S by minority of retained anchors, consistently in a tie. For this minority of size m₀, at least `(1−1/2−1/8)m₀` walk mass goes to labels outside the minority, by the mean-zero estimate. Subtract the endpoint failures and first-step discards above, and the exceptional starting labels. Since `1/4+1/100<3/8`, a constant fraction remains up to the exceptional term. Each segment has bounded comparison multiplicity by fixed chart distance and bounded degree. Charging at cost `1/σ` against Q(K′) bounds m₀ by the right side of (2).

Now take a K-compact cell in S. Count all cells at exceptional starting labels as ordinary (boundedly many per such label). Else use a point in the compact part of its f chart and the one possible pair from §1.2. If not between the two slits, the cell connects to its f anchor by a compact path missing the pair (geodesic, then perturb). Here sides are compared with the coorientation of the two *nearby lines identified geometrically*, not with the opposite slit arrows. If between, the whole cell is between them, since it cannot cross either slit. Its part in the fixed ball is therefore in an O(σ) strip. Any K-compact side of this cell must be on one of these two lines: distinct slits of the same tessellation are disjoint and uniformly separated on the compact set, by the fixed finite lists. If any such side has `μ≥σ`, cross there, then connect to the center anchor in the tile on that side. That tile is either the original or its neighbor; if necessary choose the initial η small enough that neighbors of K-compact labels are also retained, by bounded matrix distortion. After crossing, the new cell and that anchor are on the same side of both lines: at an interior side point the other slit does not pass through, and away from the narrow strip the lines agree in the fixed ball on which side is which. Again use a geodesic and perturb. These comparisons have bounded multiplicity and use only edges counted for Q(K′) when crossing the cut. In each case charge the cell as ordinary to a minority anchor or to such a cut edge.

If there was no weak pair, simply use the path to the tile's own anchor. The remaining cells between the paired slits are narrow. The two slits giving the pair were selected from a weak segment in the fixed ball, which is K′-compact (take the ball with a fixed margin so only interior encounters are needed). There are only boundedly many starting labels whose balls can use that segment, and boundedly many cells per label. Thus (1) pays for these narrow cells with weight σ. This proves (2). All constants and compactness thresholds in this construction are independent of p and σ.

## 2. A continuous extension of the crossing potential (PROVED)

The improvement will use **two** circulations. Keep μ for compact comparisons, but build a second central one and delete its slow part differently from `WINDSEMI` §19.2. The point is to pay the imbalance of this deletion *locally* from the preceding compact-cell count. In the discrete grid picture the other ends of the slow strips can look highly noncompact. They must be joined, not charged individually.

For a primitive cusp column v, let `Y_v(z)` be `Im z` after an integral unimodular map sending v to ∞; explicitly `Im z/|det(v,(z,1))|²`. In the standard tessellation the open horoballs `Y_v>1` have disjoint interiors (for ∞ this follows immediately from the formula, then conjugate). Give a cusp the sign + if it is a target, − if a source of the oriented slits. Thus the f signs are + at color 1, − elsewhere; reverse for g. In either chart put

    B(z) = sign(v) log Y_v(z)     inside that horoball,  0 outside all.

These functions are 1-Lipschitz in hyperbolic distance, by the gradient bound within each ball and continuity across the boundaries. On an oriented slit from 0 to ∞ in straightened coordinates B is **exactly log Y**, with Y the ordinate there; the two endpoint heights are `1/Y` and Y, including their common unit value. On the overlay use the invariant function

    b₀ = B_f + B_g.

It is nondecreasing along either system of primal arrows, since one summand increases at unit speed. At a crossing it is `log(a/d)`: in straightened f coordinates the ordinate is `√(ab/(cd))`, and in g coordinates `√(ac/(bd))`. For instance from §1 use `(cz+a)/(−dz+b)` for the second straightening, with the appropriate reflection convention. Thus the logistic `F(b₀)=1/(1+exp(−b₀))` gives **the old height** at every crossing. At the ends of the private arcs `b₀=±log p` in sufficiently deep neighborhoods (− at sources, + at sinks). Indeed f and g cusp signs are opposite there, and the respective heights are in ratio p or 1/p, as in `EISEN` §§5,8.

Choose a sufficiently large **constant** R. Integrate `F′(u) du` on `−R<u<R` only, i.e. give a primal segment the variation in F after clamping `b₀` to this interval. Write w for this dual circulation. It satisfies `0≤w≤μ` for sufficiently large p, including terminals; the two boundary heights are constant so the variations balance by telescoping. For almost every u one can read this measure by crossing each segment carrying u once. Indeed along a slit the function is continuous monotone; exceptional plateau values and crossing heights have measure zero.

### The whole cusp passage

For directions in this band take a second fixed constant `D>1`, sufficiently large in terms of R. At a point with `|b₀|≤R` outside compact chart parts, *both* cusp heights are large and their cusp signs opposite. More precisely separate the portion where the two cusp heights have product `>D` and both exceed 1. Taking D large, there the signs must be opposite and **each** height exceeds e.g. 10. Elsewhere both heights are bounded in terms of R,D only. Common ideal endpoints cannot occur in this high portion since their ratio of heights is p or 1/p. For a distinct pair of cusp vertices v in f and w₀ in g straighten to ∞ in each chart. Let h be the absolute lower-left entry of the normalized determinant-one transition between these two charts. Thus h is positive; it is a determinant of the two cusp columns after transferring one by the normalized chart matrix. Up to real translations of the charts the map is

    z ↦ −1/(h²z),       Y_f=Im z,       Y_g=Im z/(h²|z|²).

Use the signs `+,−` in order, or negate u in the opposite case. Then `b₀=u` is a semicircle `h²|z|²=exp(u)`. Its high portion is the **single arc**

    z=h⁻¹ exp(u/2) exp(iθ),          sin² θ > D h².                 (3)

This arc exists only for `h<1/√D`. At both ends the two heights are exactly `√D exp(±u/2)`, so the end cells are compact, with one constant throughout the proof. The two sides of the arc belong to the same passage even as it crosses the imaginary axis. In each cusp chart the only slits that high are vertical lines at constant spacing 1 or 2. They are private here: on a common slit any two distinct ideal ends would have opposite color types (one color 1, the other not), hence **equal** f and reversed-g signs for these two ends. A shared high end was already excluded. As θ decreases the f real part increases, the g real part decreases; the f slits point up, the g slits down. Thus the arc is a **directed dual path**, reversed for the opposite signs, of at most `O(1/h)` edges. Constant terms in the real translations do not affect this. Nor are we filling in a forbidden (oppositely directed common) crossing at the middle.

To be precise about counting, take one arc upstairs per cusp-pair orbit in the signed cover, at each u for which it exists in (3). There is no nontrivial stabilizer of an ordered pair of distinct rational ends in the integral projective group (its eigenvalues would be rational units). The pair at an interior high point is unique by the disjoint horoballs. Coincidences at the ends with slits, and simultaneous crossings, can be omitted for almost every u. The end real parts vary strictly with u in either chart, and crossings have fixed values of `b₀`. Only finitely many orbits need be considered: the two ends lie in compact cells, and in a fixed lifted cell there are only four possible cusp vertices in each chart (the high horoballs can meet only incident quadrangles). These facts also show that all w mass at high crossings of dual edges is accounted for by integrating these paths, with the correct multiplicity. On each primal segment an arc crossing reads exactly its level u; in the high portion these crossings are transverse. A path with no crossing is harmless.

**Local end estimate.** At any compact end cell and for each possible cusp pair the mass of arcs ending there, counting either end, is `O(h)`. Indeed in the f cusp chart the real part at an end is a fixed translate of

    ±exp(u/2) √(1−D h²) / h

(or use −u). It lies in a fixed vertical strip of width at most 2. For `h≤1/(2√D)` the derivative has magnitude `≫1/h`; for larger h the trivial full-band mass suffices. There are boundedly many pairs for the cell, as just noted. In particular the sum of *length times mass* charged to a specified end cell is O(1), even at arbitrarily small h. No estimate on equidistribution of the end directions has been used.

**Narrow-cell refinement.** Take any fixed J large enough to include the ends in §2, and use (2) at J. At a narrow end cell the just-proved mass bound improves to `O(hσ)` for `h≤1/(2√D)`. Indeed, at an end the f cusp height lies in a fixed compact interval above 10. The point is within O(σ) of an f slit, necessarily a vertical line in this cusp chart (the nonvertical slits have height ≤1/2). Thus its real part in the strip is restricted to intervals of total length O(σ) about the two bounding vertical lines. For `h≤1/(2√D)` apply the derivative bound as before. We will need this refinement for the full band of arcs that are counted, so in (3) **restrict to `h≤1/(2√D)`** from now on. Any high arcs not included by this additional condition have both heights bounded by a constant depending only on R,D: their product is ≤4D. Count them instead as compact portions, enlarging J accordingly. This also avoids a tangency at the product cutoff. The length-times-mass bound per narrow cell is therefore O(σ).

## 3. Localizing balance without losing the compact cut (PROVED)

Fix K. Choose R large in terms of K, then D large in terms of R; fix J≥K covering all compact portions and end cells in §2, including the additional ones above. For `0<H<1/(2√D)` form `w_H` by deleting from w precisely the high arc paths (3) with `h<H`. These are **subtractions of paths with their actual weights**, not removal of all edges visited by some path. Then `0≤w_H≤w≤μ`. Set `K′>J` by (2) at J. Let S be the side selected for J there, and

    L₀ = Q(K′)/σ + p^{1+ε}σ³ + 1.

For the cut write `P_H=out_{w_H}+in_{w_H}`. Then

    |out_{w_H} − in_{w_H}| ≪ H L₀,                                 (4)
    V_H(S) := ∑_{e:tail(e)∈S} w_H(e) ≪ L₀ + P_H/H,                (5)
    P_H ≥ c_K Q(K)          for H=o(σ).                           (6)

Indeed w balances. Every removed arc loses balance only at its two compact ends, so (4) follows from the local end estimates, including the narrow-cell refinement. For (5) all the compact portions are charged to J-compact cells, of bounded degree (lifts are intersections of two quadrangles), with O(1) per ordinary cell and O(σ) per narrow cell because all incident J-compact edges in that case have `μ<σ`. For the remaining high portions charge the entire path to its compact initial cell if in S. This has bounded total cost per such cell, with the same discount, by the length-times-mass bounds. Otherwise if any tail is in S the path crosses the cut and has length `O(1/H)`. The total path mass meeting the cut is at most `P_H` since these paths are retained with their weights. This proves both estimates. Neither uses expansion of a subgraph obtained by simply deleting the long strips.

For (6), clamping preserves at least a constant fraction of μ on every K-compact edge: its original height interval meets the fixed interior band corresponding to `|b₀|≤2 log K`; take R larger by a constant. This works also at terminals where μ uses heights 0 and 1. But part of a compact segment could be *far* outside the compact part. We need the following loss estimate.

**A deleted arc costs O(H) per K-compact edge, summed over all deleted arcs.** Treat a primal f segment, swapping charts for g. On the high portion straighten the f cusp to ∞, with the f segment on the line z=iy. The g cusp is a vertex of the opposite quadrangle; straighten it to ∞ as well. Choose these straightenings from fixed finite lists in their respective quadrangle charts. The relative matrix `[[a,b],[c,d]]` in the resulting charts (signed entries here) is bounded by compactness at the *one* joint compact point. Throughout this segment the quadrangles do not change. At a deleted crossing `h=|c|<H`, so a and d are bounded away from zero. The real part in the g chart is bounded since the point lies in its fixed vertical strip at this cusp. Thus

    |ac y²+bd| ≪ c² y²+d²,    whence   h y² ≪ 1

after absorbing the small term. Consequently the level `u=±log(c²y²+d²)` lies within O(h) of a fixed value for this choice of cusp pair. There are boundedly many choices, and each primal segment carries each generic level at most once. This proves the loss estimate. Since Q(K) uses only segments with `μ≥σ`, this proves (6).

## 4. A finite hierarchy of compact cuts (PROVED)

**Theorem.** With the preceding inputs, if `A=p^δ`, `4/5≤δ<1` fixed, signed forward and backward anchor supplies `≫A` as in `MINWIND` §8 give an odd winding in the actual based cone of size

    ≪ε p^ε (p/A)^{1/4}.                                            (7)

In particular `ν ≪ p^{1/23}`. The constants are not evaluated. We improve the power `(1−δ)/2` from `WINDSEMI` §19.5, not just the numerical δ. We do not need its grid deletion and whole-volume estimates in §§19.2–5.

Use the nested middle distance cuts of `WINDSEMI` §§19.1,19.5. We give the argument for the whole graph; no robustness under removing slits is needed. To spell out the inputs, the graph is the dual in the signed cover, D₀ the least total number of switches on the two positive tapes starting at `O₊` with the forced initial letters. (D in §2 is unrelated.) Along an edge this increases by at most one. `D₀(O₋)` is four times the minimum odd winding by `EISEN` §§6,10–11. Outside O(log p) initial and final levels, each set `S_j={D₀≤j}` and its complement contain `≫A` retained strong anchors, by the short initial and terminal paths, allowing two switches at a join. Put `σ=(A/p)^{1/4}`. For some fixed K₀ the two-way compact cut mass satisfies

    Q_j(K₀) ≫ A.

Indeed apply the retained-walk comparisons of `MINWIND` §§8.1–3, with **all** its conditions. These cross in both compact charts, with bounded multiplicity, discarding O(1) comparisons at common sides. The marked segments have μ bounded below by the normalized determinant bounds of §8.3 and the transition table, including terminals (as in `WINDSEMI` (32)), so are counted even with the cutoff σ. This is the use of the strong compact core. Every outgoing edge of a distance cut has tail exactly at j. In particular different levels use disjoint sets of tails.

Fix a small ε>0. Iterate the enlargement K→K′ of §3 starting at K₀, for a fixed number of steps `m>2/ε`. For every middle cut some consecutive pair satisfies

    Q_j(K′) ≤ p^ε Q_j(K),

since these quantities start at `≫A` and never exceed O(p). **The index may depend on the cut.** Group by this index. Then `L₀≪p^ε Q_j(K)/σ`, because `pσ⁴=A`. Choose

    H = σ p^{−2ε}.

Use this **same** `w_H` on every cut in the group. By (4) and (6), `P_H≫Q_j(K)` and at least a fixed proportion is outgoing. Bin by `P≤P_H<2P` dyadically. On the side selected by (2) at J, (5) gives

    V_H ≪ L₀ + P/H ≪ P/H.

Before the median of the selected anchor count, the disjoint outgoing tails in this bin lie on the low side of the **last** cut of the bin. After the median use the high side at the **first** such cut, omitting at most that one cut. Thus each bin has `O(1/H)` levels. This argument needs nesting but does not require the bin to consist of consecutive levels. It does not substitute a compact-cell count for total volume, or assume directed expansion after deleting the long paths.

There are `O_ε(log p)` bins since `P_H≤O(p)`. Summing and renaming ε proves (7), including the O(log p) allowances. All bounds are pointwise in p.

**Integer input.** Use the alphabet `1≤j≤2800, 2≤k≤2800` and the proof of `WINDSEMI` §19.6 with `s=19/23`. With their b,c and now `m=14b+c`, the endpoint values of the tangent at `1/14` to the conjugated derivative raised to s are `(84/m)^{38/23}` times `1+38c/(23m)` and `1−342c/(115m)`. Both multipliers are positive. Exact lower sums, each using two downward roundings in units `10⁻¹¹`, are `1.00310654874` and `1.00347285029`. Replay:

```
ulimit -v 900000
timeout 90 uv run --offline --no-project python -B scripts/z120_unwind_pressure.py
```

This is one local engine using integer powers to certify each floor (a floating guess is corrected and checked), not independently checked. Convexity, iteration by the chain rule, bounded distortion and fixed-length blocking give a finite separated bounded-digit system with sum of minimum derivative powers >1 as in `WINDSEMI` §19.6. By strictness this holds at some fixed `δ>19/23`. `EISEN` §11 and `MINWIND` §8 yield the required anchor lists, with the digit and run bounds enlarged from 400 to 2800. Thus `(1−δ)/4<1/23`, absorbing ε. One can absorb the finitely many small primes by `EISEN` §8.

## 5. Multiplicity (PROVED for the supply)

At all sufficiently large such primes one obtains `≫p^{19/23}` returns with odd winding `≪p^{1/23}` and pairwise edge-disjoint middle paths in the signed cover, and `≫p^{18/23}` prefix-free g words at one common odd winding in this range.

Indeed use the unit-capacity residual-distance argument of `WINDSEMI` §19.7 with `k≤c′A` paths. Add source and sink attachments to the forward and backward anchors; these cost zero and all real edges cost one. Use minimum-cost integral flows of value k. In the residual graph used arcs reverse and negate cost, so there is no negative cycle; on any distance cut between source and sink a used original arc cannot enter, and exactly k used arcs (including attachments) leave. All but k anchors on each list are still on the prescribed side, and the reachable set would give the same cut if there were no path. By the K₀ bound and μ-balance real original μ-outflow is `≫A`, so some unused real arc leaves, giving reachability. If the sink distance is positive, use the integer cuts starting at zero. At each cut, at most k units of outgoing `w_H` are used. Taking c′ sufficiently small retains at least half the respective bounds `≫P≫A`. These constants for outgoing mass can be taken uniform over the finitely many enlargements. Unused real outgoing arcs have tail at level j in the residual distances. Thus the disjoint-tail count applies unchanged (there may be negative distances, not an issue for nesting). Augmentation costs `O(p^{1/23})` each, also an upper bound for nonpositive sink distance. Decompose at `k=⌊c′A⌋` to obtain `≫A` paths of this length. Attach the directed ends. The prefix separation in `WINDSEMI` §19.7 uses the unchanged construction of bounded-digit anchors and works after constant thinning; pigeonhole among `O(p^{1/23})` winding values.

## 6. Can an exact symmetry supply one turn? (PROVED in this scope)

Return to the **base surface**, not the χ cover. Consider cellular symmetries of the compactified slit overlay preserving the set of six cusp vertices, the common slits, and the dual directions either globally or with global reversal. We mean the action on the embedded map (including cyclic orders up to simultaneous reversal), not abstract permutations of all group elements. No requirement to preserve the names of the two tapes. On a directed circuit reverse traversal if necessary after applying the symmetry. Test *free homotopy* of the resulting directed circuit in the punctured surface, so even the mark of the starting cell can be forgotten.

**Theorem.** These symmetries form a group of order eight. At winding one a nonidentity stabilizer of the free homotopy class is possible **only for the Fricke symmetry**, and it occurs exactly at `C=1` in the cyclic parameters of `MINWIND` §6. For a winding-one return based at O this is exactly `D₀=1` in `EISEN` (7), the single-field Type II line. In particular at **3361** every winding-one class visiting O has trivial stabilizer, although there are actual such returns. This rules out universal forcing by an invariant *individual* primitive class, not by symmetry or intersection of a set of classes.

**Group.** At each color 0 or ∞ there are p−1 private slit ends at each cusp, at color 1 there are `2(p−1)`, by the two degrees 1,p and the common-edge rule in `EISEN` §8. The only cells abutting two different cusps of the smaller valency are O and E. Indeed in either quadrangle the two non-1 ideal vertices are joined by its unique omitted Farey edge. A cell meeting two such cusps thus contains a common omitted diagonal, and there are just the two classes by `EISEN` §13. Conversely each such diagonal lies inside the intersection of its two quadrangles.

At O there are four incident dual half-edges with the two exits adjacent (the right side in `EISEN` §10), and the two entrances adjacent. Thus the stabilizer acts by at most four dihedral permutations, since it must preserve or swap these pairs. This acts faithfully: fixing the four half-edges fixes cyclic orientation and propagates around the connected embedded dual, or use the full cellular map starting with this face. Indeed the lift of O is bounded by the initial f sides at 0 and the g sides at ∞, meeting on the right and left; it has no common side. Fixing an incident flag and orientation fixes all flags of a connected map. This gives the upper bound eight.

All eight are realized. The reflection `R:z↦−z̄` and Fricke `T:z↦−1/(pz)` reverse dual directions and fix O, the former reversing the surface orientation, the latter preserving it. In fact T swaps the f,g charts after S-inversion, hence reverses the primal orientations. Each normalizes Θ and preserves the common slits. Together they give four actions at O; `W=W₄` of `EISEN` §13 preserves dual directions and exchanges O,E. Thus representatives are `W^i T^j R^k`, exponents zero or one.

**Stabilizers.** Take the standard diagonal-1-mod-4 lift `γ=[[u,v],[p w,z]]` of the based element of any circuit. The first diagonal entry λ modulo p is a conjugacy invariant in Θ. At odd winding it is a nonresidue by `EISEN` (5), so `λ≠λ⁻¹` at p≡1 (4). In fact on such elements the conjugacy class in `Γ(2)/±` together with λ determines the conjugacy class in Θ: any conjugator there between the f projections must carry the λ-eigenline to itself, hence is upper triangular mod p. The lifts are unambiguous because diagonal 1 mod 4 is preserved by multiplication in this lift group.

R followed by traversal reversal exchanges the diagonals, inverting λ. T followed by traversal reversal takes `γ` to `(ΔγΔ⁻¹)ᵀ`, `Δ=diag(p,1)`, keeping λ. W acts by conjugation by the matrix U in `EISEN` §13, upper triangular mod p and equal to S mod 2. Thus it preserves λ and swaps the letters up to inner conjugacy (factor out S, which preserves the lift group by conjugation). So none of the four elements involving R stabilizes an odd class.

Use the cyclic f and g words `F^a G^b`, `G^(−B) F^(−A)` and parameters of `MINWIND` §6 at one turn:

    a=g h j,    A=g h m,    b=g v m,    B=g v j,
    (j,m)=(h,v)=1,      D=jm≡3 mod 4,      C=hv.

Here F and G are the letters there; the local variables are unrelated to the previous height and cut notation. The cyclic f pair `(a,b)` becomes `(b,a)` under W, `(B,A)` under T by transposition, and `(A,B)` under WT. Equality of these pairs with the original is necessary and sufficient, by free conjugacy of the words and the λ criterion. W cannot fix: `ab` is nonsquare (`MINWIND` §7, or `(C,D)=1` after reduction and `D≡3 mod 4`). WT would require `j=m=1`, impossible. T requires exactly `h=v=1`. At O, with the notation of `EISEN` (7), T fixes exactly when the interior run lengths `v,v′` are equal: the two exterior sums then agree as well. This is precisely `D₀=1` by the coprime split, as claimed.

**Direct falsifier.** In `p=4D₀ab−(a+b)/d`, sort `a≤b`. At `p=3361` there are just `(a,b,d,D₀)=(5,34,1,5),(1,29,10,29)`. For comparison `p=193` has only `(2,13,1,2),(2,5,1,5)` as well. The tiny exhaustive test is below; `(4D₀a−1)a≤p+a` and `D₀≤(p+2)/4` follow by dropping the denominator d and using `a≤b`. The outputs also agree with the single-field misses in `notes/z84/GEOM_LATTICE.md` §§7,12. At 241 T does fix some classes, e.g. `(1,62,9,1)`, with no implication for 8; at the (★)-miss 409, `(7,15,2,1)` works. The integer test also gives no tuple at 4545, without invoking the prime-level map there.

```python
for p in (193,241,409,3361,4545):
    ii=[]
    for D in range(1,(p+2)//4+1):
        a=1
        while (4*D*a-1)*a<=p+a:
            for b in range(max(a,p//(4*D*a)+1),(p+a)//(4*D*a-1)+1):
                if (a+b)%(4*D*a*b-p)==0:
                    ii.append((a,b,(a+b)//(4*D*a*b-p),D))
            a+=1
    print(p,ii)
```

## 7. One turn at a common height: exact classification (PROVED)

Could one select a height separately for each p, extract primitive contours, or allow changes of contour at intersections? Even imposing the height **only at the two ends** of a return at O is a strong restriction. Here a segment carries a level `P∈(0,∞)` if `P/(1+P)` lies in the **closed** interval between its two primal heights in the original μ construction. At a crossing `P=a/d` in the determinant notation. Use 0 and 1 as boundary heights, exactly as for μ. Thus a tie at a crossing is free to go either way. In particular any passage on a level `b₀=log P` of §2 can use only segments carrying P.

**Theorem.** For a prime `p≡1 (4)` a winding-one return can use a common P in its two O fans (defined below), with **no constraint on the middle**, iff p is in this list, with positive integers a,e:

* `p=4m a(a+1)−e`, `m∈{1,2,3}`, `e|2a+1`;
* `p=4a(a+2)−e`, `e|2a+2`;
* `p=16a(a+1)−(2a+1)`;
* `p=37`.

The prime and progression assumptions are in force on the entire list. If all fan segments are merely required to carry **some** level in one interval `[L,U]⊂(0,∞)`, `U/L≤1+η`, `0≤η≤1`, allowing a different level at each step and an interval chosen after seeing the path, the number of such primes up to X, `X≥3`, is

    ≪ √X log X + η X log³ X.                                       (8)

This statement uses neither expansion nor a lower bound for any family. The synchronized paths need not be invariant under any involution. Two freely chosen levels (one per end) already admit **every** tuple of (9), as the interval formula below shows.

### 7.1. The clock at O

Work upstairs and set `x=−Re(−1/z)`, `y=Re(pz)`. In the right half-plane these are positive coordinates with `xy<p` and

    (Im(−1/z))² = x(p/y−x),       (Im(pz))² = y(p/x−y).

The two fan charts are the f chart inverted by S and the usual g chart. Their vertical slits have x and y odd respectively. In this sector the dual directions increase x and y, reading `A,B⁻¹` on f,g respectively. At the intersection for positive odd x,y the crossing level P is `y/x`: the f slit points down, the g slit up, so §2 gives the quotient of their ordinates. Equivalently use the four crossing determinants.

Start with indices `i=j=0` at O. At a cell of indices i,j write `X=2i+1, Y=2j+1` (local notation). While `XY<p` the two exits are at x=X, y=Y, advancing i or j by one. Stop **immediately** upon `XY≥p`, counting the step just taken. This is the initial fan. For the terminal fan read backwards from O and reflect by R in §6, which preserves the heights while reversing dual directions. Use the same rule.

To check the cell assertion, for `XY<p` the entire rectangle

    max(0,X−2)<x<X,   max(0,Y−2)<y<Y

belongs to the stated intersection of the translated quadrangles. Indeed the f ordinate squared exceeds `x(X−x)`, hence the lower semicircle bound `|x−2i|(1−|x−2i|)` of that tile (for `x≤2i`, i positive, `x≥1`); likewise for g. Conversely those strips and the sign of the real part impose the displayed bounds. At a zero index one end is an ideal cusp, not an extra side. At O itself the rectangle continues on the left by reflection, with the opposite two sides incoming. On the right these cells are entered in the asserted order, including the first transition to a not necessarily rectangular cell when `XY≥p`. A return cannot end before leaving this initial grid: the two tapes have so far read only the respective first letters, impossible for a nonempty return by `EISEN` §8. The same applies at the other end.

For fixed P, a step at x=X is legal precisely when `max(0,Y−2)≤P X≤Y`, and one at y=Y when `max(0,X−2)≤Y/P≤X`. Thus one merges the odd ticks `P,3P,5P,…` of the x clock and `1,3,5,…` of the y clock in increasing order, with arbitrary ties, up to the stopping rule. Indeed the lower constraints follow from the preceding ticks in such a merge; the upper constraints require choosing a minimum.

### 7.2. Matching the two clocks

For winding one, `EISEN` (7) gives the two budgets for numbers of steps in these fans:

    (kb,ma),   (ka,mb),       p=4mkab−(a+b)/d,    (k,m)=1.           (9)

Specifically these are the two exterior run lengths on the two tapes read from the beginning and the end. Conversely a pair of legal fan prefixes fitting these budgets at a given tuple **can** be used at the two ends. Take the lift γ of the one-turn return given by the tuple. Draw the prescribed initial path from the base and the reflected reverse terminal path ending at its γ translate. In each quadrangle tree the prefix and suffix are disjoint parts of the specified reduced word (there is a nonempty interior run on each tape). Join the two intermediate cells by a generic geodesic between interior points. It reads the remaining words in the two trees because geodesic itineraries are reduced. All crossings are therefore directed and none common, as in `MINWIND` §5. This justifies the free choice of the middle, not a simultaneous height there.

By reversing and exchanging tapes we can take `a≤b, k≤m`: reflection exchanges the two fans, and Fricke exchanges their labels with traversal reversal and takes P to `1/P` (swap the f,g charts after S, which negates `b₀`). One may equivalently exchange x and y and the fans directly in the clock calculation. In fact `a<b`: equality in (9) makes the diagonal entries `1−4vu,1−4vw` of the first three-run matrix equal in `EISEN` notation, impossible at odd winding by §6. Put

    X₀=2ka+1,    Y₀=2ma+1.

At exact common height the necessary and sufficient test for the tuple is

    p ≤ X₀ Y₀ + 2 min(X₀,Y₀).                                     (10)

For sufficiency choose `P=Y₀/X₀`. The merged clocks reach the state `X=X₀, Y=Y₀` without exceeding either smaller budget, or stop earlier. Indeed all earlier ticks precede that tie. If not stopped, use the x tick in the first fan and the y tick in the second, permitted since `b>a`; both now stop by (10).

For necessity we prove the more general bound

    p ≤ (1+η) X₀ Y₀ + 2 min(X₀,Y₀).                               (11)

Write `X_i,Y_i` for the first stopped odd coordinates at either end. Every such pair satisfies `Y_i−2≤U X_i`, `L(X_i−2)≤Y_i` by the last step of each kind, trivially if there was no such step. Write X,Y for the coordinatewise minima of the two pairs; they are at most `X₀,Y₀`. If the minima occur together then `XY≥p`. Otherwise label the pairs `(X,Y₁),(X₂,Y)`, so `Y₁≥Y+2,X₂≥X+2`. Hence

    Y₁≤U X+2≤(U/L)Y+2,      X₂≤Y/L+2≤(U/L)X+2.

Both products reach p, proving (11) and thus the test at η=0. This proof includes ties, unlike an inference from uniqueness of the path at a regular level.

**Exact interval formula.** For odd x let `D_p(x)` be the largest positive odd y with `xy<p`, or zero if none. For one of the fan budgets `(u,v)` of (9) put `X=2u+1,Y=2v+1`. The permitted constant levels for that end are exactly the positive P in

    [ D_p(X)/X, Y/D_p(Y) ],                                        (12)

using ∞ at zero denominator. This interval contains `Y/X`, since `XY>4uv>p`. Necessity follows by the last-step argument above: for example `Y_i−2≥D_p(X)` if `D_p(X)>0` since `X_i≤X` and `X_i Y_i≥p`. Likewise any admissible variable band `[L,U]` must meet (12). Conversely use the increasing merge at P. At i=u before stopping, the next y tick is `≤D_p(X)≤PX`, so one can avoid exceeding u; similarly at j=v. Both budgets cannot be exhausted before stopping. Thus any allowed band can be replaced by **one constant level per end** within it. In particular the minimum possible U/L for the tuple is

    max(1, D_p(X₀) D_p(Y₀) / (X₀Y₀)),

because the maximum lower endpoint comes from the smaller x budget and the minimum upper endpoint from the smaller y budget. No compatibility is imposed between the two clock interleavings beyond the argument joining the paths above.

### 7.3. The thin families and the quantitative bound

Put `s=b−a≥1`. With η=0, (10) is exactly

    (4kms−6k−2m−2/d)a ≤ 3+s/d,       hence (4km−1)s ≤ 6k+2m+5.

For `k≤m`, `(k,m)=1` this leaves just the following `(k,m,s)`:

    (1,1,1..4),     (1,2,1..2),     (1,3..6,1),     (2,3,1).

Indeed `(4k−2)m≤6k+6`, then substitute. For `(1,1,1..2)`, `(1,2..3,1)` and `(1,4,1)` (d=1 required only in this last case), the first inequality always holds. These are precisely the first three lines of the list in the theorem, with `e=(2a+s)/d`. For every other case the inequality forces `a≤3` (at `(1,4,1)` the remaining d are odd ≥3). Substituting `a=1,2,3` and `d|2a+s` into the first inequality gives just `33,37,45` as distinct resulting numbers `1 mod 4`; only 37 is prime, from `(a,b,d,k,m)=(1,2,1,1,5)`. This proves the classification. E.g. 3361 and 193 have no such return by the explicit tuple tests in §6. At 37 the two opposite resolutions of a tie really work (`X₀=3,Y₀=11`).

In general, by (11),

    (4km a−1)s ≤ (6k+2m+2)a + 3 + η(2ka+1)(2ma+1),
    s ≤ (6k+2m+5)/(3km) + 3ηa.

When `m≥22` the constant part is at most `2/3+11/(3m)≤5/6`, so `s≤18ηa`. For smaller m the same last bound holds if `s≥9`, since the constant part is at most `13/3`. Thus apart from bounded m and s, the gap must be small **relative to a**, even on an arbitrarily unbalanced pair of clocks.

For counting, `2mkab≤p≤X` by (9) and `a+b≤2ab`. With bounded m,s there are `O(√X log X)` possibilities, by summing `τ(2a+s)` over `a≤√X`. Otherwise dyadically at `N≤a<2N` there are `O(ηN)` possible s. For fixed s the sum of `τ(2a+s)` over this range is `O(N log(2N))`, and the number of pairs k,m is `O((X/N²) log X)` by the divisor bound on average. Summing proves (8). This counts all available tuples, not an assumption of one tuple per prime.

**Falsifier check (EVIDENCE).** `scripts/z120_unwind_clocks.py` propagates unions of closed rational intervals by the two transitions in §7.1, independently of (12), then checks (12), (10) and the classification on all tuples with a coprime split, up to ordering of each pair, for primes 1 mod 4 through 1000 and at 3361. One engine, 895 tuples with split, 24 synchronized at 19 primes. Minimum dilations at 37, 193, 241, 409 and 3361: `1,111/35,869/7,529/289,19825/561`. This checks the arithmetic, not the geometric gluing.

```
ulimit -v 900000
timeout 60 uv run --offline --no-project python -B scripts/z120_unwind_clocks.py
```

## 8. Remaining gap and next lead (Assessment)

The new supply is a power bound for an odd period, **not** a shortening law. The approach already spends O(log p) switches at the two ends of the route. One cannot just select one of its levels more cleverly: by §7 even allowing arbitrary switches of level within relative width `o(1/log⁴ X)` during just the two O fans fails at almost all primes `1 mod 4` in `(X,2X]`. The obstruction is not an upper bound on the number of one-turn paths with unrelated end levels. The tied condition at one turn is still exactly `EISEN` (7), not merely its quadratic sign.

**Next test.** Couple *different* fan clocks. The stopping products and (9) show that the natural two exit slopes, up to rounding, are `ma/(kb)` and `mb/(ka)`; their ratio encodes `(b/a)²`. An order or intersection argument must permit this dilation, not merely a common contour or a reflection-invariant return. In particular, try an invariant counting transverse intersections of two different slope sectors at the first new switch slits of `FLOW` §9.1, with **integer period** disagreement as in its §1. I have no such invariant. The sibling note `notes/z120/FLOW.md` at `b880ef9ed` was read after deriving §§1–6; its independently developed two-fan geometry and fourth-power compact estimate are very close, with different cutoff accounting. The larger pressure alphabet here should be usable there too. Its deletion falsifier rules out using only the supplied paths and their old slits, not renewed crossings at these clocks.
