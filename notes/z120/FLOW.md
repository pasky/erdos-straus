# FLOW — pricing a long fan excursion at its two ends

## 0. Result

Result: At each prime p≡1 (4) there is a based paired-positive return of odd θ-winding ≪p^(2/33); at all sufficiently large such primes one common odd winding in this range supports ≫p^(25/33) prefix-free g words with edge-disjoint middles.
Label: PROVED (rel. the internal inputs in §2, including Bourgain–Gamburd and the `WINDSEMI` §19.6 integer pressure test; ineffective)
Scope: A relaxation at one prescribed prime. Not winding one, Type II or ES. No external priority claim.
Review: none
Triage: RECORD (repository comparison only)
STATUS delta: proposed §1B if promoted: replace the exponents 1/11, 8/11 by 2/33, 25/33 respectively, rel. `notes/z120/FLOW.md` §§2–7 (whole directed cusp excursions; same upstream inputs; cross-review owed).

`EISEN` = `notes/z114/EISEN.md`; `MINWIND` = `notes/z115/MINWIND.md`; `WINDSEMI` = `notes/z116/WINDSEMI.md`.

| Screen | Check |
|---|---|
| F1 odd square | The Jacobi sheet character is trivial there. The connected signed cover and the expansion used for it are essential. |
| F2 8/131, 8/241 | 131 outside the prime class; at 241 the θ-cone decoder at one would use the two width-two shears, with no control of the extra even multiplier for 8 (`EISEN` §6). |
| F3 4545 | Prime-level lattice and cusp hypotheses not assumed at composites; even an actual odd winding 3 does not pay there (`EISEN` §9). |
| F4 restricted | No restriction to (★) or II₁. In particular at 3361 an unbased winding-one packet need not pay, and the 14 (★) zeros have actual Type II contacts (`MINWIND` §6, `EISEN` §9). |

## 1. Shortening and its gap

Put O for the based cell. The high-genus quotient is not a disk. Even on the χ cover, a common interior cell of two odd returns of the same degree need not give a shorter one. Exchanging suffixes conserves the sum of degrees, by the homomorphism ν; the change is the **signed** period of the difference of the two prefixes. In particular, if the common odd degree is minimal, the prefixes must agree in the full ℤ-period cover at **every** common signed cell: otherwise one of the two splices is smaller, and both are still odd based returns. For returns of degrees r and r+2 with r minimal odd there are at most two relative lifts at a meeting: splicing the first prefix onto the second suffix gives r or r+2. No switch penalty is needed for these assertions; use ν on the resulting loops, not costs at the joins. Meetings in distinct χ sheets can instead give two even returns.

The obstacle with supplying many middles is to get the *disagreement*, not just an intersection in projection. `MINWIND` §9 makes every bounded-trace local difference inert simultaneously at some primes. A priori the many paths do not even have to occur at the minimum. Below we force faster transport by routing level sets through both interlacing orders of a cusp pair. We do not obtain a shrinking splice at a minimum ≥3.

## 2. Inputs and plan

Throughout p≡1 (4) is prime, taken sufficiently large unless indicated. Use the signed surface of `EISEN` §§5,8,11 and `WINDSEMI` §19.1. In the upper half-plane superimpose the level-two Farey quadrangles and their pullback under Δ=diag(p,1), modulo Θ⁺, the kernel of the Jacobi sign in Γ(2)∩Γ₀(p) projectively. Call the projections f and g. A slit joins a cusp of color 0 or ∞ to color 1 (primitive columns mod 2); f slits point **to** 1, g slits **from** 1. Cut at common slits. Primal edges are private slit segments between successive crossings or the end cusps. Dual vertices (cells) are overlaps of quadrangles, dual edges go left to right across primal arrows; all local incidences can be taken upstairs, with multiplicity. There are O(p) slits and O(1) common ones. The simple ℤ-grading on returns, ν, counts one quarter of total switches on the two positive tapes at O; odd means change of sheet O₊→O₋. Winding 1 is exactly full ET Type II (`EISEN` §§5–6,8,10–11).

Here are the additional internal inputs, with their hypotheses retained.

* `EISEN` §§8,11–12: at a transverse crossing use determinants a,b,c,d>0 with ad+bc=p. On straightening the f arrow to 0→∞ with a unimodular cusp chart, the g endpoints, up to reflection, are −a/c,b/d in arrow order. The height is Y²=ab/(cd). The analogous g calculation exchanges b,c. There are O(1) crossings per quadruple. The consecutive-crossing rules are recalled in §4 below.
* `MINWIND` §8.1: lazy walk expansion on f quadrangle labels (rel. Bourgain–Gamburd for the fixed generators), and the row-growth estimate there. Also for g by exchanging projections (conjugate the opposite level group by inversion z↦−1/z).
* `EISEN` §11 Step 3, `MINWIND` §§8.1–3, `WINDSEMI` §§19.3,19.6–7: for a **fixed** δ>9/11 there are ≫p^δ distinct forward and as many backward f anchor labels with directed initial and terminal paths costing O(log p) switches from O₊ and to O₋ respectively. This uses the finite pressure check in §19.6. For any cut containing at least half the forward anchors and excluding at least half the backward anchors, ≫p^δ different segments cross the cut, in either direction together, on the strong comparison paths. These segments meet fixed compacts in both charts, and at every crossing end all four determinants are ≍√p. This is the proof of (32), also used for arbitrary cuts in §19.7. The prefix separation there applies to any fixed-positive-fraction subcollection on attaching the initial paths.

Write B for the weight in **both** directions across a cut and Q for its outward weight. The point is to build a single measure (not a distance-dependent one) for which at all the indicated cuts, with V(X) the total mass of edges with tail in X,

    Q ≫ B ≫ p^δ,         min(V(S),V(Sᶜ)) ≪ p^((1−δ)/3+o(1)) B.       (1)

Here and below the exponent with o(1) means an arbitrarily small fixed loss, allowing the measure and constants to depend on that loss. The previous §19 argument pays p/T² in imbalance globally at cutoff T. We will pay a **local** compact-cell count divided by T. That count costs a multiple of the cut weight plus an exception of size about p/T², yielding p/T³ instead. Merely deleting small increments at the two ends of long grids would not give this saving.

## 3. Semicircle transport through a cusp pair

For a primitive cusp v use its standard height Y_v (imaginary part in a unimodular chart sending v to ∞). Write Y for the maximum over v. There is a Γ(2)-invariant 1-Lipschitz function u for the hyperbolic metric, equal to log Y_v in the closed horoball Y_v≥1 for v of color 1, and −log Y_v there for v of color 0 or ∞. Indeed the standard open horoballs are disjoint, and the prescribed absolute values are distances to their boundaries. Values in different horoballs therefore satisfy the Lipschitz bound as well; extend by the infimum of prescribed values plus distance. This is invariant and bounded on the complement modulo Γ(2). Along a slit pointing to color 1, u increases at unit speed: the two horoballs are tangent on the slit and cover it.

Set U=u∘f−u∘g. On **each** directed slit U is nondecreasing. At a crossing,

    U=log(a/d),

since the two directed straightened heights multiply to a/d. At the two ends of every private slit U is −log p,+log p, by the local degrees 1,p interchanged by the projections (`EISEN` §§5,8); on a common slit U is constant ±log p. Thus for 2≤R<p, the length of the U increment on each segment inside [−log R,log R] is a dual circulation μ_R. Indeed differences of the clipped potential telescope around cells, with constant values along the cut boundaries. Each whole private slit has mass 2 log R. Equivalently, integrate crossing at the level U=t with measure dt over this interval. Plateaus have zero contribution, and exceptional t (including vertex levels) may be omitted. This description uses only level crossings on slits, **not** regularity or connectedness of level sets in the interiors.

Call a point deep when Y_f,Y_g>2. At a deep point on such a level either the two cusp signs agree, or both heights are ≤R. Treat the second case as follows: if signs are opposite then Y_f Y_g≤R; at least one might still be unbounded with R. For uniformity, include those points in a separate compact comparison as specified in §5. For equal signs, in translated cusp charts the coordinates are

    z=x+iy,          w=−H/z,           H=p/h²,

where h is the absolute lower-left entry of the integral determinant-p chart change before translations. The case h=0 has U=±log p and does not occur. For either sign, U=t is exactly the semicircle

    |z|²=H r,       Im w=y/r,        r=exp(±t),         1/R≤r≤R.

Use the portion y>2 max(1,r), taking the arc empty if necessary. Only vertical fan slits occur in each chart here, at spacing one or two. Since Re w=−x/r, traversing the arc in the appropriate direction crosses all of them from left to right relative to their arrows (the two systems point oppositely). These crossings are **one directed path**, including passage across x=0. They need no joining edges between positive and negative x. The number of edges is O(1+√(HR)). Each endpoint has one height 2 and the other ≤2R. Arc endpoints on slits can be ignored in the integral: their real coordinates in the two charts are piecewise nonconstant functions of r. Each deep equal-sign level crossing belongs to exactly one such arc, since the two high horoballs are unique. One can work equivariantly upstairs: the stabilizer of a pair of different rational cusps in the group is trivial. Only finitely many pairs occur up to the group for fixed p: h is bounded by the overlap condition, and the other two diagonal entries in the cusp charts can be reduced modulo 2h by independent chart translations; the determinant fixes the last entry. For a fixed parity choice, equal chart matrices identify the pair by a simultaneous change of charts at level Θ, with at most two lifts. Alternatively the two arc ends lie in a compact part of a finite-area surface for fixed R.

Choose T large and write T_R=T R^30. Remove from μ_R the integrated directed paths of **whole** such arcs with √H>T_R, obtaining w_R≥0. No edges are removed from the distance graph. Two bounds will be used:

1. In one fixed cell the total measure of removed endpoints is O(R²/T_R). For each pair and sign of x the f endpoint abscissa is

       ±√(H r−4 max(1,r)²).

   Its absolute derivative with respect to t is ≫√(H/R) on each piece for √H>T_R. A given f tile adjacent to that cusp is in a strip of width ≤2. There are at most 4·4 choices of cusp pair in a lifted cell, since a high horoball meeting a quadrangle is at one of its vertices. This proves the bound, including multiplicity.
2. If a segment meets a point with **both** heights ≤C R for fixed C, its removed mass from μ_R is O_C(R²/T_R). Consider an f segment on the vertical x=X of a deleted fan. The indicated point has f cusp height y₀ between 1/(CR) and CR (on this vertical slit the opposite cusp height is 1/y₀). Since H y₀/(X²+y₀²)≤CR, we have |X|≫_C√H/R. For the crossing to lie on that segment, −X/r must be in the width-at-most-two strip of its g tile at the specified cusp. The derivative in t has magnitude ≥|X|/R. Sum over the boundedly many compatible cusp pairs as in 1. The g proof interchanges charts and replaces r by 1/r.

In 2, the deleted crossing need not be near the point at which the comparison uses the segment. This is why merely asserting that a compact comparison stays outside the removed cusps would be insufficient.

## 4. A compact crossing costs weight, except at a small product

Put H₀=max(1,Y) in a single chart. In this section 2≤R≤p^ε, p^ε≪A≤T and ε is sufficiently small, with R/A=o(1) (later A is a fixed small multiple of T). Fix C. Every private segment meeting

    H₀(f) H₀(g) ≤ C R                                                 (2)

has, with J a sufficiently large **fixed dyadic multiple** of R,

    w_J(segment) ≥ 1/(2A),                                           (3)

with O_ε(R⁴ p^(1+ε)/A²) exceptional segments. We require A≤c T for a sufficiently small fixed c. Any fixed constants implicit in the compact truncations can be absorbed in C. The use of the product in (2) is convenient: in the standard quadrangle a point z of truncated height H₀ lies at distance ≤log H₀+O(1) from i (straighten any one of the four vertices at a time). Thus at (2) the normalized chart matrix M carrying the f tile to g coordinates, of determinant one, has norm ≪√R. This follows by composing the two displacements and a rotation. In particular at **either crossing end** of the segment all four determinants are ≪√(Rp), by the chart formula in `MINWIND` §8.3: they are √p times the absolute pairings of M on the standard vertices with the opposite standard vertices. Indeed the tiles on an open segment still have the crossing slits in their closures at an end, and private columns stay primitive in the determinant-p convention of `EISEN` §8.

At the point in (2) we have |U|≤log R+O_C(1); clipping at log J leaves a fixed margin on both sides. A full increment ≥1/A therefore gives at least 1/A before deletion in μ_J, and §3 bound 2 gives (3) after deletion. This covers all terminal segments. It remains to count small **log** increments. For travel on an f slit, consecutive crossings obey the following rules (`EISEN` §12). Use a straightened vertical chart as in §2. For ordinary f travel s=1, t=2 in this table; after reversing both arrows or exchanging the tessellations allow also s=2, t=1:

| step | new a,b,c,d |
|---|---|
| shared source on the other tape | a, b+s a, c, d−s c |
| shared target | a+t b, b, c−t d, d |
| neither | a+t b, s a+b, t d−c, s c−d |

Here changing systems exchanges b,c in the **input convention**; reversing travel swaps a,d and b,c and inverts the step. The rules follow by taking the other sides of the crossed quadrangle, with the two fan spacings s,t. All entries at both ends are positive. Denote the new determinants by primes.

In the first row a small increment gives c≪d/A. Thus bc≪Rp/A=o(p), so ad≥p/2 and d/a≪R. At the lower crossing the straightened height squared ab/(cd) is O(R²) since the segment meets (2). Therefore

    bc ≪ R² c² d/a ≪ R⁴ p/A².

Reverse for the second row, using the new endpoint. In the last row b≪a/A, and d−d′=s c′ gives c′≪d/A; then b c′≪p/A² and a′d=p+b c′. These estimates also work on g segments. As in `EISEN` §12, for each product n the remaining factors are divisors of p−n or p+n, and in the plus case a′,d,b,c′ determine the whole step. Use bounded crossing multiplicity and the elementary divisor bound (we take R⁴/A²=o(1)). This proves the claimed exception count.

## 5. Counting the occupied ends on a cut

Take ε>0 sufficiently small, K>10/ε fixed. Use the measure

    w = Σ R^(−K) w_R,                 R=2,4,8,…≤p^ε.                 (4)

Total outgoing volume is O(p) and every edge weight is bounded, since each μ_R has mass 2 log R per slit. Write B=B(S) for total w across a cut S in both directions. Fix a sufficiently large absolute C₀ and let n_R(X) count cells of X with a point satisfying (2) at C=C₀, allowing closure along an edge. For each cut we can choose **one side** X=S or Sᶜ, simultaneously for all R, such that

    n_R(X) ≪ R^(K+10) (A B + p^(1+ε)/A²)                            (5)

whenever J from §4 (with a possibly larger C) is included in (4). Here and below constants may depend on K, ε and fixed chart and walk parameters, not on A,T. We work with T, A below p^(.2), so O(1) errors are harmless.

**Labels.** It suffices to use f labels. As in `MINWIND` §8 take the 2(p+1) labels of f tiles in the signed cover, and the unimodular row lattice Λ(γ)=p^(−1/2) ℤ² Δ γ. For each tile fix one anchor off the slits in a fixed standard compact neighborhood of its center. For this section only keep labels with shortest row ≥η/√R, η a sufficiently small fixed constant. Every tile counted in n_R passes: the normalized chart matrix has norm and inverse norm ≪√R and its row lattice is Λ. A fixed tile has O(R⁴) relevant cells, since relative to the chart of any one such cell all other g chart changes have integral matrices of norm O(R); a fixed pair of quadrangles has a convex intersection. These assertions may be checked in one lift of the f tile; cells are understood before arbitrarily small cusp truncation.

On these retained labels use the lazy walk of fixed length l in `MINWIND` §8.1. The proof using **only condition 1** there works uniformly for η/√R: the chance to leave is ≤1/8 from every retained label. Indeed a row becoming too short has to start below 3^l η/√R, unique up to sign among primitive candidates by covolume, and must shrink, an event of probability ≤1/100 for the chosen l. The full walk norm on mean-zero vectors is ≤1/8. Thus for any subset of at most half the retained labels the mass of walks from that subset to the rest of the retained set is ≫ its size. The retained set omits fewer than 1/10 of all labels by decreasing η: a short row gives a nonzero integral vector of norm <η√p whose reduction modulo p specifies the row line of the label, hence at most two labels. This also follows directly by reducing Δγ modulo p.

Choose X by minority of **all** f anchors, without restricting labels. Among retained labels the number of anchors in X is then at most a fixed multiple of the smaller of the two populations. Connect anchors for walks with retained endpoints by compact paths through neighboring f quadrangles, with a bounded number of generic geodesic pieces per tile, as in `MINWIND` §8.3. Walks encountering a common side cost O(1) by fixed degree and fixed l. All comparison points satisfy (2) with a larger fixed C: the intervening shortest row is ≫1/√R since prefixes have bounded norm and inverse. In the compact f chart, the opposite cusp heights are Im z/|v(z,1)ᵀ|² for nonzero rows v of this intermediate lattice, thus O(R). Each segment is used in O(1) walks, since it is in at most two f tiles. By (3) the number of segments across this cut used for those comparisons is

    ≪ J^K A B + R⁴ p^(1+ε)/A².

Consequently this expression plus O(1) bounds the number of retained anchors in X.

**Cells.** In a retained tile with anchor outside X but a relevant cell inside X, connect one such point to the anchor within that tile. If the point is high in a cusp, descend vertically in its f cusp chart until height 2. This stays in its quadrangle and does not increase H₀(f)H₀(g), since log H₀(g) is 1-Lipschitz. Then take a bounded compact path; the two heights still satisfy (2) with a fixed factor enlargement. Generic perturbations and starting just inside a cell are allowed with such an enlargement. A cut g segment is needed, belonging to this tile only. The same bound on the number of segments therefore bounds the number of such tiles. Multiplication by O(R⁴) proves (5), since J/R is constant. In particular the compact count does not lose a factor A for **each** tape, and it is for the measure remaining **after** deletion.

## 6. The cut estimate

Call a cut substantial if it contains at least half the forward anchors of §2 and excludes at least half the backward ones (this is separate from the anchors used in §5). For such cuts

    B ≫ p^δ.                                                         (6)

Indeed use the strong comparisons of §2. At interior segments with endpoints as stated there, the table in §4 gives a full log increment ≫1, and the same clipped lower bound holds for terminal segments through the comparison compact with J a sufficiently large constant. §3 bound 2 loses only O(1/T). Thus the fixed J component of (4) suffices for (6).

Let T=p^((1−δ)/3+ε), shrinking ε as necessary, and A=c T. We may fix δ<1. First fix K and the comparison constants of §§3–5, and take c sufficiently small afterwards. We always allow p sufficiently large in terms of all these choices. Put E=p^(1+ε)/A². For R whose J is not included in (4), **all** estimates on w can just discard that summand at absolute cost O(p^(−2)) in total: the dyadic tail beyond a constant times p^ε costs O_K(p (1+log p) p^(−ε K)) even for μ_R. On all other scales we have (5).

**Imbalance.** Use side X in (5). For each R the original μ_R balances. A deleted path contributes zero net imbalance unless its two ends are on opposite sides, when it has an endpoint in X. Endpoints qualify for n_R since the product of truncated heights is ≤4R. With §3 bound 1 this gives, writing Q for outward w from S,

    |B−2Q| ≪ p^(−2) + Σ R^(−K) n_R(X) R²/T_R
            ≪ p^(−2) + (A B + E)/T.                                (7)

Take c small enough to make the term in B at most B/4. The other main term E/T=c^(−2)p^(δ−2ε) is o(B) by (6). Hence Q≥B/4 at large p. Notice the use of **one** side: no assumption that the large side also has low endpoint density.

**Volume.** Write V(X) for total w leaving cells of X, including internal edges. Outside the open arcs of §3, every μ_R crossing qualifies for the compact count: either one height is ≤2 and |U|≤log R bounds the other by O(R), or the high cusp signs are opposite, giving product ≤R. Choose C₀ accordingly. Each counted cell has at most eight sides upstairs. So this portion costs O((1+log R)n_R(X)) before the coefficient R^(−K).

Every remaining crossing belongs to a **retained** arc path, of length O(T_R √R). To charge a path with tail cells in X, either its starting cell belongs to X, or the path crosses the cut. In the first case the total measure of such paths is O((1+log R)n_R(X)) by the bounded cusp-pair multiplicity of §3 at their compact endpoints. In the second case charge one of the cut crossings; their total w_R mass in both directions is B_R, where Σ R^(−K) B_R=B. Thus

    V(X) ≪ p^(−2) + Σ R^(−K) T_R √R ((1+log R)n_R(X)+ B_R).          (8)

**Correction needed in using (8):** multiplying the first term by T_R here would lose the entire gain. Instead charge the *length-weighted* starting mass directly. With √H≥10 R² the endpoint derivative calculation of §3 gives O(√R/√H) per cell and cusp pair. Multiply by O(1+√(HR)) for the path length: this costs O(R) per cell. For √H<10 R² the length itself is O(R³), costing O(R³(1+log R)) per cell. Each pair fixes H. Consequently we have the stronger bound

    V(X) ≪ p^(−2) + Σ R^(−K) (R⁴ n_R(X) + T_R √R B_R)
         ≪ p^(32ε) (A B + E + T B) ≪ p^(32ε) T B.                 (9)

Here E=o(T B) by the same calculation as in (7). This proves (1), with loss 33ε. No relation between the signed period and how often the level-set arcs turn was assumed.

## 7. Many short odd returns

Apply (1) on cuts of the switch distance D from O₊ as in `WINDSEMI` §19.5. Put L=D(O₋). Each edge increases D by at most one; no reverse bound is needed. The cuts S_j={D≤j} for integer C log p≤j≤L−C log p are substantial by the anchor paths of §2, paying also for the two possible joining switches. All outgoing edges have tail at level exactly j. With V_j=V(S_j), V_* total volume and F=p^((1−δ)/3+33ε),

    V_j−V_{j−1} ≥ Q_j ≫ max(p^δ, min(V_j,V_*−V_j)/F).

This gives O(F log p) middle levels: in an increasing or decreasing dyadic band Z≤min(V_j,V_*−V_j)<2Z with Z≥1 there are O(F) jumps by summing after the first level in the band, and the bands below 1 cost O(1). Since δ>9/11, choose ε sufficiently small to absorb the logarithm with a strict power margin. Thus L=O(p^(2/33)). For bounded primes use existence of an odd return (`EISEN` §8) and enlarge the constant.

The same proof works with unit-capacity real graph edges (cost one per edge), individual unit-capacity zero-cost attachments to forward and backward anchors from a new source and to a sink, and residual distances for a minimum-cost integral flow of value k≤c₁ p^δ. Here c₁>0 is small and fixed. As in `WINDSEMI` §19.7 a shortest path is well defined when reachable: a negative residual cycle would improve the cost. For a cut of finite distances ≤j with 0≤j<distance(sink), no used arc enters, since its reverse costs ≤0. Exactly k used arcs leave including attachments, so the cut is substantial on real cells. Their original w outflow is ≫p^δ by (6)–(7); at most O(k) of it is used. Thus the sink is reachable (otherwise apply the same proof to the reachable set), and at least half the outflow has tails at level j for c₁ sufficiently small. Hence the same growth inequality with a constant factor gives residual sink distance O(p^(2/33)), automatic if nonpositive. Augment by one and re-minimize. Decomposing at k=⌊c₁ p^δ⌋ and keeping at least half the paths gives ≫p^δ edge-disjoint middles with this length bound. Attach the directed initial and terminal paths and thin by the fixed factor in `WINDSEMI` §19.7 to make the g words prefix-free. The odd windings are O(p^(2/33)), and δ−2/33>25/33 gives the common-winding claim by pigeonhole. These are free generators by positivity on that tape. There is no disjointness claim for the attachments at O.
