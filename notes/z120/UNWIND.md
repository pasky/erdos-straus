# UNWIND — compact crossings and cusp transport

## 0. Status

Result: At each prime p≡1 (4) there is a based paired-positive return of odd theta winding ≪p^{1/17}; a long excursion can be cut at **both compact ends**, not at its thin middle.
Label: PROVED (rel. EISEN §§5–6,8,10–12, MINWIND §8, WINDSEMI §§19.1,19.6–7 including Bourgain–Gamburd expansion; §4 also a short integer pressure check).
Scope: Odd winding, ineffective, not winding one. No proof of Type II, ES or eventual ES.
Review: none
Triage: RECORD (repository relaxation only, cross-review owed; no external priority claim)
STATUS delta: proposed §1B if promoted: ν ≪ p^{1/17} at primes 1 mod 4, with ≫ p^{13/17} prefix-free g words at a common such odd winding for all sufficiently large p (UNWIND §§1–5, relative to the preceding inputs, finite pressure test); supersedes WINDSEMI §19.

`EISEN` = `notes/z114/EISEN.md`, `MINWIND` = `notes/z115/MINWIND.md`, `WINDSEMI` = `notes/z116/WINDSEMI.md`.

| Screen | Check |
|---|---|
| F1 odd squares | The signed cover uses the nontrivial quadratic character in EISEN (5); it cannot deliver an odd winding at a square. |
| F2 8/131, 8/241 | 131 is outside the prime 1 mod 4 geometry; at 241 winding one only requires the level-2 shears, not even multiplier in EISEN (7), the extra condition for 8. |
| F3 4545 | Prime-only cusp types and lattice labels. At 4545 odd winding 3 does not shorten to one (EISEN §9). |
| F4 restricted | The target at O is full Type II, not (★), a prime modulus, one cofactor, or the Fricke-fixed sector. |

## 1. Two simultaneous alignments (PROVED)

Let p be prime 1 mod 4. Use the signed two-sheeted overlay of `EISEN` §11 and the circulation μ of `WINDSEMI` §19.1. In the notation of their crossing table **divide a,b,c,d by √p**, so `ad+bc=1`. At a crossing the primal height is `a/(a+d)` and μ across each directed dual edge is its increase along the primal segment (source 0, sink 1). Fix compact parts of the standard quadrangles for both f and g. Uniformly for T≥2, the number of primal segments of weight ≤1/T that have an interior point in both compact parts is

    Oε(p^{1+ε}/T²).                                                  (1)

This is about the actual height increments, not an upper bound on the number of marked segments in one band as in `EISEN` §12. In particular compactness does not have to include an angular cutoff.

Indeed, the normalized relative chart matrix is bounded (it sends one point in a fixed compact into another, with compact point stabilizer), so all four normalized determinants at both interior endpoints are bounded (`MINWIND` §8.3). Treat an f segment; in straightened f coordinates the two g endpoints at a crossing are, up to reflection, `−a/c,b/d` and the crossing ordinate satisfies `Y²=ab/(cd)`. The lower ordinate is bounded above, the upper bounded below, at the ends that exist. The g proof interchanges b,c and the fan widths; reversing both systems interchanges a,d and b,c and complements the height. Allow either width, 1 or 2.

* A first segment cannot have small μ: at its upper end `a≪d/T`, so `bc` is bounded below and `Y²≪1/T`, impossible for large T. Reverse for a last segment.
* A shared endpoint step, up to reversal, is `(a,b,c,d)→(a,b+ka,c,d−kc)`, k=1 or 2. Thus `ac≪1/T`. If c is small enough, `ad` is bounded below, hence `c≪1/T`; the lower ordinate bound `ab≪cd` gives `b≪1/T` too. Otherwise `a≪1/T` and `bc` is bounded below, so at the upper end `d−kc≪a≪1/T` by the upper ordinate bound. Thus `bc` at the lower end or `ad` at the upper end is `≪1/T²`.
* Opposite step: write `a′=a+kb, d′=d−l c′` with k,l in {1,2}; `d` and `c` are comparable by the table. They are bounded below by the determinant and bounded entries. Now `kbd+la c′≪1/T`, forcing `b≪1/T`, a bounded below, and `c′≪1/T` too; `a′d=1+b c′` as in `EISEN` §12.

Returning to integral coordinates, sum `τ(r)τ(p±r)` for `1≤r≪p/T²`, omitting r≥p for the minus sign. The table determines the old quadruple also in the opposite case, and the crossing multiplicities are bounded (`EISEN` §8). This proves (1) by the elementary divisor bound, using the full crossing bound for bounded T.

### Compact-cell consequence

Use a compactness cutoff K: call a dual cell or dual edge K-compact if the cell or its corresponding primal segment has a point where both normalized charts have cusp heights bounded by K (standard level-one cusp heights, maximum over primitive rows; allow closures). For edges require an interior point of the primal segment. The two incident cells are then K-compact. For a dual cut let Q(K) count **both directions** of cut edges that are K-compact, with weights μ. This is not assumed to be a balanced subflow. It is nondecreasing in K and at most O(p) by `WINDSEMI` §19.1.

For every fixed K there exists a fixed larger K′ such that **one side** of each cut contains at most

    O_{K,ε}(L(1+Q(K′)))    K-compact cells,     L(B)=p^{1/3+ε} B^{2/3}.      (2)

The choice of this side switches at most once through nested cuts. Indeed use the f labels in `MINWIND` §8.1 with **only** shortest-row condition 1 at fixed sufficiently small η. A K-compact cell's f label is retained since the bounded relative matrix gives a lower bound for shortest row. Fix one anchor in a fixed compact part of every retained f tile. Write N for the number of these labels and n for the number with their anchors on the first side.

Use the fixed lazy walks of `MINWIND` §8.1. Its growth proof for 1 does not need conditions 2,3. Thus there is constant edge expansion by those walks, with O(1) discarded for common sides. Both charts stay compact on comparisons by §8.3 before the angular lower bound. Each segment has bounded comparison multiplicity. Apply (1), charging a surviving comparison at cost O(T) against Q(K′) for sufficiently large K′. This gives

    min(n,N−n) ≪_K T Q(K′) + O_{K,ε}(p^{1+ε}/T² + 1).

Choose the side with fewer anchors, breaking ties consistently. There are boundedly many K-compact cells per f label: on a fixed f compact its g image lies in a bounded ball around a point compact modulo the g group; normalize that point and use local finiteness of the quadrangle tessellation. Connect each such cell within its f quadrangle to the anchor by a compact path there, perturbing generically. The f chart stays bounded; hence so does the g chart in the sense of `MINWIND` §8.3. Thus each segment is used O(1) times. Apply the same charging to paths crossing the cut, enlarging K′ if necessary, and choose `T=max(2,(p/(1+Q(K′)))^{1/3})`. This proves (2). All compactness thresholds here and below are constants independent of p.

## 2. A continuous extension of the crossing potential (PROVED)

The improvement will use **two** circulations. Keep μ for global estimates, but build a second central one and delete its slow part differently from `WINDSEMI` §19.2. The point is to pay the imbalance of this deletion *locally* from the preceding compact-cell count. In the discrete grid picture the other ends of the slow strips can look highly noncompact. They must be joined, not charged individually.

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

## 3. Localizing balance without losing the compact cut (PROVED)

Fix K. Choose R large in terms of K, then D large in terms of R; fix J≥K covering all compact portions and end cells in §2. For `0<H<1/(2√D)` form `w_H` by deleting from w precisely the high arc paths (3) with `h<H`. These are **subtractions of paths with their actual weights**, not removal of all edges visited by some path. Then `0≤w_H≤w≤μ`. Set `K′>J` by (2) at J. Let S be the side selected for J there, and `L₀=L(1+Q(K′))`. For the cut write `P_H=out_{w_H}+in_{w_H}`. Then

    |out_{w_H} − in_{w_H}| ≪ H L₀,                                 (4)
    V_H(S) := ∑_{e:tail(e)∈S} w_H(e) ≪ L₀ + P_H/H,                (5)
    P_H ≥ c_K Q(K) − O(H L₀).                                     (6)

The constants may depend on the fixed choices and ε; take H sufficiently small in terms of these constants.

Indeed w balances. Every removed arc loses balance only at its two compact ends, so (4) follows from the local end estimate. For (5) all the non-high portions are charged to compact cells, of bounded degree (lifts are intersections of two quadrangles), with O(1) per cell. For the remaining high portions charge the entire path to its compact initial cell if in S. This has bounded total cost per such cell by the length-times-mass bound. Otherwise if any tail is in S the path crosses the cut and has length `O(1/H)`. The total path mass meeting the cut is at most `P_H` since these paths are retained with their weights. This proves both estimates. Neither uses expansion of a subgraph obtained by simply deleting the long strips.

For (6), clamping preserves at least a constant fraction of μ on every K-compact edge: its original height interval meets the fixed interior band corresponding to `|b₀|≤2 log K`; take R larger by a constant. This works also at terminals where μ uses heights 0 and 1. But part of a compact segment could be *far* outside the compact part. We need the following loss estimate.

**A deleted arc costs O(H) per K-compact edge, summed over all deleted arcs.** Treat a primal f segment, swapping charts for g. On the high portion straighten the f cusp to ∞, with the f segment on the line z=iy. The g cusp is a vertex of the opposite quadrangle; straighten it to ∞ as well. Choose these straightenings from fixed finite lists in their respective quadrangle charts. The relative matrix `[[a,b],[c,d]]` in the resulting charts (signed entries here) is bounded by compactness at the *one* joint compact point. Throughout this segment the quadrangles do not change. At a deleted crossing `h=|c|<H`, so a and d are bounded away from zero. The real part in the g chart is bounded since the point lies in its fixed vertical strip at this cusp. Thus

    |ac y²+bd| ≪ c² y²+d²,    whence   h y² ≪ 1

after absorbing the small term. Consequently the level `u=±log(c²y²+d²)` lies within O(h) of a fixed value for this choice of cusp pair. There are boundedly many choices, and each primal segment carries each generic level at most once. This proves the loss estimate. Every K-compact edge crossing the cut is incident to a J-compact cell on the chosen side, of which there are `O(L₀)`; bounded degree proves (6).

## 4. A finite hierarchy of compact cuts (PROVED)

**Theorem.** With the preceding inputs, if `A=p^δ`, `4/5≤δ<1` fixed, signed forward and backward anchor supplies `≫A` as in `MINWIND` §8 give an odd winding in the actual based cone of size

    ≪ε p^ε (p/A)^{1/3}.                                            (7)

In particular `ν ≪ p^{1/17}`. The constants are not evaluated. We improve the power `(1−δ)/2` from `WINDSEMI` §19.5, not just the numerical δ. We do not need its grid deletion and whole-volume estimates in §§19.2–5.

Use the nested middle distance cuts of `WINDSEMI` §§19.1,19.5. To spell out the inputs, the graph is the dual in the signed cover, D₀ the least total number of switches on the two positive tapes starting at `O₊` with the forced initial letters. (D in §2 is unrelated.) Along an edge this increases by at most one. `D₀(O₋)` is four times the minimum odd winding by `EISEN` §§6,10–11. Outside O(log p) initial and final levels, each set `S_j={D₀≤j}` and its complement contain `≫A` retained strong anchors, by the short initial and terminal paths, allowing two switches at a join. Thus for some fixed K₀ the two-way compact cut mass satisfies

    Q_j(K₀) ≫ A.

Indeed apply the retained-walk comparisons of `MINWIND` §§8.1–3, with **all** its conditions. These cross in both compact charts, with bounded multiplicity, discarding O(1) comparisons at common sides. The marked segments have μ bounded below by the normalized determinant bounds of §8.3 and the transition table, including terminals (as in `WINDSEMI` (32)). This is the use of the strong compact core. Every outgoing edge of a distance cut has tail exactly at j. In particular different levels use disjoint sets of tails.

Fix a small ε>0. Iterate the enlargement K→K′ of §3 starting at K₀, for a fixed number of steps `m>2/ε`. For every middle cut some consecutive pair satisfies

    Q_j(K′) ≤ p^ε Q_j(K),

since these quantities start at `≫A` and never exceed O(p). **The index may depend on the cut.** Group by this index and by a dyadic bin `B≤Q_j(K)<2B`. Then `B≫A`, and `L₀≪L_*:=p^{1/3+2ε} B^{2/3}`. Choose

    H = c B / L_*

with a sufficiently small fixed c. This tends to zero; use this **same** `w_H` on every cut in this group. By (4) and (6), `P_H≫B` and at least a fixed proportion is outgoing. Bin once more by `P≤P_H<2P`. On the side selected by (2) at J, (5) gives

    V_H ≪ L_* + P/H ≪ P L_*/B.

Before the median of the selected anchor count, the disjoint outgoing tails in this bin lie on the low side of the **last** cut of the bin. After the median use the high side at the **first** such cut, omitting at most that one cut. Thus each bin has `O(L_*/B)` levels. This argument needs nesting but does not require the bin to consist of consecutive levels. It does not substitute a compact-cell count for total volume, or assume directed expansion after deleting the long paths.

There are `O_ε(log² p)` bins since `P_H≤O(p)`. Summing and renaming ε proves (7), including the O(log p) allowances. All bounds are pointwise in p.

**Integer input.** Use the alphabet `1≤j≤1000, 2≤k≤1000` and the proof of `WINDSEMI` §19.6 with `s=14/17`. With their b,c and `m=20b+c`, the endpoint values of the tangent at `1/20` to the conjugated derivative raised to s are `(120/m)^{28/17}` times `1+28c/(17m)` and `1−84c/(17m)`. Both multipliers are positive. Exact lower sums, each using two downward roundings in units `10⁻⁹`, are `1.011874531` and `1.004143387`. Replay:

```
ulimit -v 900000
timeout 60 uv run --offline --no-project python -B scripts/z120_unwind_pressure.py
```

This is one local engine using integer powers, not independently checked. Convexity, iteration by the chain rule, bounded distortion and fixed-length blocking give a finite separated bounded-digit system with sum of minimum derivative powers >1 as in `WINDSEMI` §19.6. By strictness this holds at some fixed `δ>14/17`. `EISEN` §11 and `MINWIND` §8 yield the required anchor lists, with the digit and run bounds enlarged from 400 to 1000. Thus `(1−δ)/3<1/17`, absorbing ε. One can absorb the finitely many small primes by `EISEN` §8.

## 5. Multiplicity (PROVED for the supply)

At all sufficiently large such primes one obtains `≫p^{14/17}` returns with odd winding `≪p^{1/17}` and pairwise edge-disjoint middle paths in the signed cover, and `≫p^{13/17}` prefix-free g words at one common odd winding in this range.

Indeed use the unit-capacity residual-distance argument of `WINDSEMI` §19.7 with `k≤c′A` paths. Add source and sink attachments to the forward and backward anchors; these cost zero and all real edges cost one. Use minimum-cost integral flows of value k. In the residual graph used arcs reverse and negate cost, so there is no negative cycle; on any distance cut between source and sink a used original arc cannot enter, and exactly k used arcs (including attachments) leave. All but k anchors on each list are still on the prescribed side, and the reachable set would give the same cut if there were no path. By the K₀ bound and μ-balance real original μ-outflow is `≫A`, so some unused real arc leaves, giving reachability. If the sink distance is positive, use the integer cuts starting at zero. At each cut, at most k units of outgoing `w_H` are used. Taking c′ sufficiently small retains at least half the respective bounds `≫P≫B≫A`. These constants for outgoing mass can be taken uniform over the finitely many enlargements. Unused real outgoing arcs have tail at level j in the residual distances. Thus the disjoint-tail count applies unchanged (there may be negative distances, not an issue for nesting). Augmentation costs `O(p^{1/17})` each, also an upper bound for nonpositive sink distance. Decompose at `k=⌊c′A⌋` to obtain `≫A` paths of this length. Attach the directed ends. The prefix separation in `WINDSEMI` §19.7 uses the unchanged construction of bounded-digit anchors and works after constant thinning; pigeonhole among `O(p^{1/17})` winding values.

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

## 7. Remaining gap and next lead (Assessment)

The new supply is a power bound for an odd period, **not** a shortening law. The approach already spends O(log p) switches at the two ends of the route, and the large central flow is not indexed by one-turn circuits. There is no contradiction to the fact that only polylogarithmically many one-turn returns are expected. The tied condition at one turn is still exactly `EISEN` (7), not merely its quadratic sign. The symmetry test of §6 suggests looking at *pairs* of distinct classes instead. In particular ask if, on a minimal odd return of period at least three, its Fricke and reflected translates must admit a splice producing a shorter odd based return; this would require control of both the cyclic order of contacts and the two switch counts between them, not just connectivity. `WINDSEMI` §10 warns against restricting such splices to selection of existing rays in a supplied submonoid. No such inequality is established here.
