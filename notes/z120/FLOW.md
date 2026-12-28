# FLOW — pricing a long fan excursion at its two ends

## 0. Result

Result: At every prime p≡1 (4) there is a based paired-positive return of odd θ-winding ≪p^(1/22), improving with UNWIND's pressure to ≪p^(1/23); prescribed restored segments can also be forced at short odd cost, not at one.
Label: PROVED (rel. §2 including Bourgain–Gamburd and the `WINDSEMI` §19.6 pressure check; ineffective; §11 also fixed-AP PNT and Linnik, §13 additional pressure check, §§15–16 standard real quadratic ideal theory, fixed-AP PNT, Brun–Titchmarsh and finite check); EVIDENCE (controls in §§11,16,17)
Scope: A relaxation at one prescribed prime; §§9–11,14–18 separate short-path supply from exact forcing and test one type switch. Not winding one, Type II or ES. No external priority claim.
Review: cross-model (Opus 5.5, scoped to the sections audited at `4e3cc6b04`: [FLOW](../../data/z120/xreview/REVIEW_FLOW_OPUS.md), [FLOWB](../../data/z120/xreview/REVIEW_FLOWB_OPUS.md)).

> **Erratum (z120, Dec 28):**
>
> * In §4 row 2 use the **upper** crossing bound c′d/(a′b) ≪ R². In §5, if X contains over half the retained labels, apply expansion to the retained complement and use reversibility; retention ≥90% and X at most half of all labels make this comparable.
> * §8.1 row 3 flips the reflection convention: X=(−a,c), Y=(b,d), so the new colour-1 end is X−2Y with positive ratio and det(Y,X−2Y)=p. Thus Y and X−2Y are adjacent on the g quadrangle.
> * §§2,13 use EISEN §11 Step 3, MINWIND §8.2 and WINDSEMI §§19.6–7 with arbitrary fixed finite alphabets of the indicated separated bounded-digit/run shape. The §13 integer pressure check was replayed; the pressure upgrade is from UNWIND, not a second independent choice of alphabet. In §7 the flow cost counts edges on middles, upper bounding switches. Take C₀≥4 for arc endpoints; §8.3 uses the Cayley tree of the projective free group, with lazy steps allowed.
> * §15.3 second bullet: collecting m in the preceding displayed equation gives **[4kH²+z−4kVzH]m=4k(V²−V−1)H+4kVz−V−1** (missing −4kH). The linear coefficient is nonzero for integral V; for k=V=z=1 this instead gives (2H−1)m=−2, impossible for H,m positive. The resulting count stands.
> * §17.3 mixed-chart lemma: fix the compact sizes, walk length and shifts, then take the three retention thresholds in MINWIND's order. Each condition-3 strip of unscaled length O(√p), width O(ε₀√p) costs O(ε₀p+√p) labels by covering with unit squares and bounded label multiplicity. On a chart with both sides large, the strong comparison walks therefore give ≫p^δ₁ compact crossings counted with bounded multiplicity, each with w≫1 by §6. Otherwise take a sufficiently large constant R for (13) as stated. The margin δ₁>1/2 absorbs the mask. In (32) the true margin ≫p/(PR)² must exceed the fixed shift bound plus two.

Triage: RECORD (repository comparison only); BARRIER-SCOPED (§§9–11,14–18)
STATUS delta: proposed §1B if promoted: replace the exponents 1/11, 8/11 by 1/23, 18/23 respectively, rel. `notes/z120/FLOW.md` §§2–8,13 (whole directed cusp excursions, isolated near-coincidences and UNWIND pressure; independently pinned at 1/22, 17/22 with the z116 inputs).

`EISEN` = `notes/z114/EISEN.md`; `MINWIND` = `notes/z115/MINWIND.md`; `WINDSEMI` = `notes/z116/WINDSEMI.md`.

**Reading guide.** The pointwise bound uses §§2–8,13 only (explicit power audit §8.5); a common odd winding supports ≫p^(18/23) prefix-free g words with edge-disjoint middles for sufficiently large p. For the proposed exact mechanism start with §14 (two physical segments; one symmetry orbit iff `II₁`) and §17 (first-axis localization and short odd cost at **every** prescribed small pair, including the power-majority of failures). §18 retains every small pair with both symmetries and short cost in one graph without a winding-one path, by a second mask. §§15–16 treat the separate Type I label test including a square-root exceptional-set bound for straight matches outside (21); they are not inputs to §§17–18.

| Screen | Check |
|---|---|
| F1 odd square | The Jacobi sheet character is trivial there. The connected signed cover and the expansion used for it are essential. |
| F2 8/131, 8/241 | 131 outside the prime class; at 241 the θ-cone decoder at one would use the two width-two shears, with no control of the extra even multiplier for 8 (`EISEN` §6). |
| F3 4545 | Prime-level lattice and cusp hypotheses not assumed at composites; even an actual odd winding 3 does not pay there (`EISEN` §9). |
| F4 restricted | The cone itself has no (★) or II₁ restriction. At 3361 the one-orbit Type II and Type I proposals of §§14–16 both fail; two restorations can pay. The 14 (★) zeros have actual Type II contacts (`EISEN` §9). |

## 1. Shortening and its gap

Put O for the based cell. The high-genus quotient is not a disk. Even on the χ cover, a common interior cell of two odd returns of the same degree need not give a shorter one. Exchanging suffixes conserves the sum of degrees, by the homomorphism ν; the change is the **signed** period of the difference of the two prefixes. In particular, if the common odd degree is minimal, the prefixes must agree in the full ℤ-period cover at **every** common signed cell: otherwise one of the two splices is smaller, and both are still odd based returns. For returns of degrees r and r+2 with r minimal odd there are at most two relative lifts at a meeting: splicing the first prefix onto the second suffix gives r or r+2. No switch penalty is needed for these assertions; use ν on the resulting loops, not costs at the joins. Meetings in distinct χ sheets can instead give two even returns.

The obstacle with supplying many middles is to get the *disagreement*, not just an intersection in projection. `MINWIND` §9 makes every bounded-trace **hyperbolic** local difference inert simultaneously at some primes; a parabolic difference then changes winding by a multiple of (p−1)/2. A priori the many paths do not even have to occur at the minimum. Below we force faster transport by routing level sets through both interlacing orders of a cusp pair. We do not obtain a shrinking splice at a minimum ≥3.

**Falsifier for the proposed shortening step (§§9–11).** At every sufficiently large prime 1 mod 12, O(√p) whole projected slits can be removed so that the new short-path supply survives but no based winding one does, even with arbitrary reinterleaving, reversal and Fricke. A further localized removal allows the same supply with a power-growing minimum. At infinitely many primes the first deletion alone leaves every positive winding except one and superpolylogarithmically many words at the minimum odd degree 3. These are restrictions on what can follow just from a supplied path system, **not** lower bounds for the unrestricted minimum.

## 2. Inputs and plan

Throughout p≡1 (4) is prime, taken sufficiently large unless indicated. Use the signed surface of `EISEN` §§5,8,11 and `WINDSEMI` §19.1. In the upper half-plane superimpose the level-two Farey quadrangles and their pullback under Δ=diag(p,1), modulo Θ⁺, the kernel of the Jacobi sign in Γ(2)∩Γ₀(p) projectively. Call the projections f and g. A slit joins a cusp of color 0 or ∞ to color 1 (primitive columns mod 2); f slits point **to** 1, g slits **from** 1. Cut at common slits. Primal edges are private slit segments between successive crossings or the end cusps. Dual vertices (cells) are overlaps of quadrangles, dual edges go left to right across primal arrows; all local incidences can be taken upstairs, with multiplicity. There are O(p) slits and O(1) common ones. With A=[[1,0],[2,1]], B=[[1,−2],[0,1]], based returns read f words in A,B starting and ending in A, and g words in B⁻¹,A⁻¹ starting and ending in B⁻¹. The ℤ-grading ν counts one quarter of total switches on these two tapes at O; odd means change of sheet O₊→O₋. Winding 1 is exactly full ET Type II (`EISEN` §§5–6,8,10–11).

Here are the additional internal inputs, with their hypotheses retained.

* `EISEN` §§8,11–12: at a transverse crossing use determinants a,b,c,d>0 with ad+bc=p. On straightening the f arrow to 0→∞ with a unimodular cusp chart, the g endpoints, up to reflection, are −a/c,b/d in arrow order. The height is Y²=ab/(cd). The analogous g calculation exchanges b,c. There are O(1) crossings per quadruple. The consecutive-crossing rules are recalled in §4 below.
* `MINWIND` §8.1: lazy walk expansion on f quadrangle labels (rel. Bourgain–Gamburd for the fixed generators), and the row-growth estimate there. Also for g by exchanging projections (conjugate the opposite level group by inversion z↦−1/z).
* `EISEN` §11 Step 3, `MINWIND` §§8.1–3, `WINDSEMI` §§19.3,19.6–7: for a **fixed** δ>9/11 there are ≫p^δ distinct forward and as many backward f anchor labels with directed initial and terminal paths costing O(log p) switches from O₊ and to O₋ respectively. This uses the finite pressure check in §19.6. For any cut containing at least half the forward anchors and excluding at least half the backward anchors, ≫p^δ different segments cross the cut, in either direction together, on the strong comparison paths. These segments meet fixed compacts in both charts, and at every crossing end all four determinants are ≍√p. This is the proof of (32), also used for arbitrary cuts in §19.7. The prefix separation there applies to any fixed-positive-fraction subcollection on attaching the initial paths.

In the cut estimates of §§2–8 the letters A,B refer to scalar quantities, not the shear generators; we return to the generator notation in §9. Write B for the weight in **both** directions across a cut and Q for its outward weight. The point is to build a single measure (not a distance-dependent one) for which at all the indicated cuts, with V(X) the total mass of edges with tail in X,

    Q ≫ B ≫ p^δ,         min(V(S),V(Sᶜ)) ≪ p^((1−δ)/3+o(1)) B.       (1)

Here and below the exponent with o(1) means an arbitrarily small fixed loss, allowing the measure and constants to depend on that loss. The previous §19 argument pays about p/T² in imbalance globally at cutoff T. We will pay a **local** compact-cell count divided by T. That count costs a multiple of the cut weight plus an exception of size about p/T², yielding p/T³ instead. This gives an intermediate exponent 2/33 (§7). Finally §8 saves one more factor of T on the exception by distinguishing near-coincidence of one side from near-coincidence of two sides, giving 1/22.

## 3. Semicircle transport through a cusp pair

For a primitive cusp v use its standard height Y_v (imaginary part in a unimodular chart sending v to ∞). Write Y for the maximum over v. There is a Γ(2)-invariant 1-Lipschitz function u for the hyperbolic metric, equal to log Y_v in the closed horoball Y_v≥1 for v of color 1, and −log Y_v there for v of color 0 or ∞. Indeed the standard open horoballs are disjoint, and the prescribed absolute values are distances to their boundaries. Values in different horoballs therefore satisfy the Lipschitz bound as well; extend by the infimum of prescribed values plus distance. This is invariant and bounded on the complement modulo Γ(2). Along a slit pointing to color 1, u increases at unit speed: the two horoballs are tangent on the slit and cover it.

Set U=u∘f−u∘g. On **each** directed slit U is nondecreasing. At a crossing,

    U=log(a/d),

since the two directed straightened heights multiply to a/d. At the two ends of every private slit U is −log p,+log p, by the local degrees 1,p interchanged by the projections (`EISEN` §§5,8); on a common slit U is constant ±log p. Thus for 2≤R<p, the length of the U increment on each segment inside [−log R,log R] is a dual circulation μ_R. Indeed differences of the clipped potential telescope around cells, with constant values along the cut boundaries. Each whole private slit has mass 2 log R. Equivalently, integrate crossing at the level U=t with measure dt over this interval. Plateaus have zero contribution, and exceptional t (including vertex levels) may be omitted. This description uses only level crossings on slits, **not** regularity or connectedness of level sets in the interiors.

Call a point deep when Y_f,Y_g>2. If the cusp signs there are opposite then Y_f Y_g≤R at this level; these points will be covered by the compact comparison in §5. For equal signs, in translated cusp charts the coordinates are

    z=x+iy,          w=−H/z,           H=p/h²,

where h is the absolute lower-left entry of the integral determinant-p chart change before translations. The case h=0 has U=±log p and does not occur. For either sign, U=t is exactly the semicircle

    |z|²=H r,       Im w=y/r,        r=exp(±t),         1/R≤r≤R.

Use the portion y>2 max(1,r), taking the arc empty if necessary. Only vertical fan slits occur in each chart here, at spacing one or two. Since Re w=−x/r, traversing the arc in the appropriate direction crosses all of them from left to right relative to their arrows (the two systems point oppositely). These crossings are **one directed path**, including passage across x=0. They need no joining edges between positive and negative x. The number of edges is O(1+√(HR)). Each endpoint has one height 2 and the other ≤2R. Arc endpoints on slits can be ignored in the integral: their real coordinates in the two charts are piecewise nonconstant functions of r. Each deep equal-sign level crossing belongs to exactly one such arc, since the two high horoballs are unique. One can work equivariantly upstairs: the stabilizer of a pair of different rational cusps in the group is trivial. Thus even after projection there is no double use of a slit crossing at a generic t: lifting it to a fixed point fixes its cusp pair and the arc through it. Only finitely many pairs occur up to the group for fixed p: h is bounded by the overlap condition, and the other two diagonal entries in the cusp charts can be reduced modulo 2h by independent chart translations; the determinant fixes the last entry. For a fixed parity choice, equal chart matrices identify the pair by a simultaneous change of charts at level Θ, with at most two lifts. Alternatively the two arc ends lie in a compact part of a finite-area surface for fixed R.

Choose T large and write T_R=T R^30. Remove from μ_R the integrated directed paths of **whole** such arcs with √H>T_R, obtaining w_R≥0. No edges are removed from the distance graph. Two bounds will be used:

1. In one fixed cell the total measure of removed endpoints is O(R²/T_R). For each pair and sign of x the f endpoint abscissa is

       ±√(H r−4 max(1,r)²).

   Its absolute derivative with respect to t is ≫√(H/R) on each piece for √H>T_R. A given f tile adjacent to that cusp is in a strip of width ≤2. There are at most 4·4 choices of cusp pair in a lifted cell, since a high horoball meeting a quadrangle is at one of its vertices. This proves the bound, including multiplicity.
2. If a segment meets a point with **both** heights ≤C R for fixed C, its removed mass from μ_R is O_C(R²/T_R). Consider an f segment on the vertical x=X of a deleted fan. The indicated point has f cusp height y₀ between 1/(CR) and CR (on this vertical slit the opposite cusp height is 1/y₀). Since H y₀/(X²+y₀²)≤CR, we have |X|≫_C√H/R. For the crossing to lie on that segment, −X/r must be in the width-at-most-two strip of its g tile at the specified cusp. The derivative in t has magnitude ≥|X|/R. Sum over the boundedly many compatible cusp pairs as in 1. The g proof interchanges charts and replaces r by 1/r.

In 2, the deleted crossing need not be near the point at which the comparison uses the segment. This is why merely asserting that a compact comparison stays outside the removed cusps would be insufficient.

**Endpoint conventions.** The above uses maximum primitive heights, not heights reduced by a cusp width at level p. At a crossing write the second straightening (along the arrow) as (c z+a)/(−d z+b) up to reflection: at z=i y the image i y′ satisfies d y y′=a. Along the vertical x=X in 2 the opposite primitive height is exactly 1/y even after translating the strip: before translation its finite endpoint has denominator one. The bounds in 2 also hold if the comparison point is at an end of the segment by closure, with the opposite tile taken on the open segment. No control of a derivative of u at a horoball contact is needed. There are only countably many plateau values on the slits (each has a nondegenerate interval); crossing levels, tangencies of a semicircle to the truncation and endpoints on slits may also be dropped as null sets. In the high strips the possible endpoint abscissae are given by 1 and by their negatives divided by r in the second chart. Their squares are nonconstant rational functions on each piece, so a specified vertical side takes only finitely many endpoint phases per pair. Empty arcs and arcs with no crossing make zero contribution.

## 4. A compact crossing costs weight, except at a small product

Put H₀=max(1,Y) in a single chart. In this section 2≤R≤p^ε, p^ε≪A≤T and ε is sufficiently small, with R²/A=o(1) (later A is a fixed small multiple of T). Fix C. Every private segment meeting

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

The crude (8) loses the entire gain in its first term. Instead charge the *length-weighted* starting mass directly. With √H≥10 R² the endpoint derivative calculation of §3 gives O(√R/√H) per cell and cusp pair. Multiply by O(1+√(HR)) for the path length: this costs O(R) per cell. For √H<10 R² the length itself is O(R³), costing O(R³(1+log R)) per cell. Each pair fixes H. Consequently we have the stronger bound

    V(X) ≪ p^(−2) + Σ R^(−K) (R⁴ n_R(X) + T_R √R B_R)
         ≪ p^(32ε) (A B + E + T B) ≪ p^(32ε) T B.                 (9)

Here E=o(T B) by the same calculation as in (7). This proves (1), with loss 33ε. No relation between the signed period and how often the level-set arcs turn was assumed.

## 7. Many short odd returns

Apply (1) on cuts of the switch distance D from O₊ as in `WINDSEMI` §19.5. Put L=D(O₋). Each edge increases D by at most one; no reverse bound is needed. The cuts S_j={D≤j} for integer C log p≤j≤L−C log p are substantial by the anchor paths of §2, paying also for the two possible joining switches. All outgoing edges have tail at level exactly j. With V_j=V(S_j), V_* total volume and F=p^((1−δ)/3+33ε),

    V_j−V_{j−1} ≥ Q_j ≫ max(p^δ, min(V_j,V_*−V_j)/F).

This gives O(F log p) middle levels: in an increasing or decreasing dyadic band Z≤min(V_j,V_*−V_j)<2Z with Z≥1 there are O(F) jumps by summing after the first level in the band, and the bands below 1 cost O(1). Since δ>9/11, choose ε sufficiently small to absorb the logarithm with a strict power margin. Thus L=O(p^(2/33)). For bounded primes use existence of an odd return (`EISEN` §8) and enlarge the constant.

The same proof works with unit-capacity real graph edges (cost one per edge), individual unit-capacity zero-cost attachments to forward and backward anchors from a new source and to a sink, and residual distances for a minimum-cost integral flow of value k≤c₁ p^δ. Here c₁>0 is small and fixed. As in `WINDSEMI` §19.7 a shortest path is well defined when reachable: a negative residual cycle would improve the cost. For a cut of finite distances ≤j with 0≤j<distance(sink), no used arc enters, since its reverse costs ≤0. Exactly k used arcs leave including attachments, so the cut is substantial on real cells. Their original w outflow is ≫p^δ by (6)–(7); at most O(k) of it is used. Thus the sink is reachable (otherwise apply the same proof to the reachable set), and at least half the outflow has tails at level j for c₁ sufficiently small. Hence the same growth inequality with a constant factor gives residual sink distance O(p^(2/33)), automatic if nonpositive. Augment by one and re-minimize. Decomposing at k=⌊c₁ p^δ⌋ and keeping at least half the paths gives ≫p^δ edge-disjoint middles with this length bound. Attach the directed initial and terminal paths and thin by the fixed factor in `WINDSEMI` §19.7 to make the g words prefix-free. The odd windings are O(p^(2/33)), and δ−2/33>25/33 gives the common-winding claim by pigeonhole. These are free generators by positivity on that tape. There is no disjointness claim for the attachments at O.

## 8. Isolation of a weak door: fourth power instead of third

We improve (1) by replacing 3 by **4** in its exponent. In particular (including the disjoint-middle argument) this gives

    odd winding ≪ p^(1/22),          common-winding supply ≫ p^(17/22).    (10)

The weak segment count in §4 is quadratic in the reciprocal threshold. But one nearly blocked side can be avoided by a walk. Two *different* such sides near a tile cost three small coordinates instead of two. It is important to also account for cells trapped in the narrow strip between two nearly coincident slits; merely rerouting the compact comparisons would not suffice.

Write poly(R) for bounds C R^m with fixed exponents independent of ε,K,T,A and of the power b in T_R=T R^b. All occurrences up to (14) below involve only a bounded number of sums, products and fixed powers of these bounds, not iterations depending on parameters. Use first an arbitrary fixed b≥30; we take it sufficiently large at the end. Take A=cT with T=p^((1−δ)/4+ε), and 2≤R≤p^ε. Choose ε so small that every poly(R)/A below tends to zero, and similarly poly(R)/√p. Constants, as opposed to exponents, may depend on the previously fixed walk, on ε and K. The proof of (3) and the two deletion estimates still apply, with the new T_R.

### 8.1. From a weak segment to a pair of aligned sides

Work locally in the universal cover. Call an f slit flagged if it nearly matches a g slit as follows. In integral isometric cusp charts sending their respective **color-1** ends to ∞ and their other ends to 0, the determinant-one relative transformation from f to g is an integral determinant-p matrix divided by √p, with norm ≤C₁√R and both off-diagonal entries of absolute value ≤C₁ R⁴/A. Use sufficiently large fixed C₁ to cover the comparisons below; the two charts are unique projectively. The flags descend equivariantly. There are

    ≪ poly(R) p^(1+ε)/A²                                               (11)

flagged f sides in the cover. Indeed in the integral matrix neither off-diagonal can be zero: otherwise one diagonal has absolute value p. For given off-diagonals, the product of the diagonals is p plus their product, a nonzero integer O(p), hence use the divisor bound. For fixed charts mod 2 each matrix gives O(1) lifts: for chart maps U_f,U_g the matrix is projectively U_g Δ U_f⁻¹, and equality gives a simultaneous left action on the pair of slits by an element of Θ, leaving at most two signed classes. In particular there are boundedly many parity choices.

A segment through (2) with full log increment <1/A lies on such a pair in this sense: an f segment is on a flagged f side, and a g segment is on a g slit nearly matching a side of the containing f tile. For travel on f, §4's first row gives c≪√(Rp)/A, b≪R³ c by the lower height. Those are exactly the two off-axis determinants for the encountered g slit. For the second row use the upper crossing by reversal. In the last row use b and c′, each ≪√(Rp)/A. These involve the old g target and the new g source, which are joined by a side of the same g quadrangle (the alternating colors on the four sides put this pair next to each other). Thus this **other** side is the matching one. All four entries are bounded by the same chart argument as in §4. Interchange f and g for the other assertion. The match in all cases identifies the color-1 ends with each other, not with the other ends.

Two elementary geometric consequences will be useful:

* A point of such a g slit in (2) is at distance ≤poly(R)/A from the matching f side.
* For any fixed flagged f side L, on the part of (2) at distance ≤poly(R)/A from L, U lies in **one interval of length poly(R)/A**. Fix any one witness g slit in the definition of that flag.

Indeed the normalized chart matrix is within poly(R)/A of a diagonal of determinant one: retain its first diagonal entry and use the reciprocal for the second, using the determinant and the norm bound. Both the diagonal and its inverse have norm poly(R). On the vertical axis at heights between 1/(C R) and C R the hyperbolic error of replacing one transformation by the other is poly(R)/A. For example, conjugate their relative transformation by the scaling taking i to the point; the resulting matrix differs from the identity by poly(R)/A. The same applies in reverse. On the vertical axes the signed functions u are log heights, so with the diagonal transformation their difference is constant. Use the Lipschitz bounds, projecting nearby points onto L; its height there is still in that range after a fixed enlargement. This proves both assertions.

### 8.2. Two distinct flags nearby

In the ball of any fixed radius l+2 in the **tree** of f tiles about a lift of a label, count distinct flagged sides, not incidences with neighboring tiles. The number of root labels with at least two such sides is

    ≪ poly(R) p^(1+ε)/A³.                                              (12)

This also counts a repeated quotient side with two different lifts in this ball. Here are details of the additional saving.

Use the root f chart as domain and the g chart of one flag as range; write the integral matrix N of determinant p. Its normalized norm and inverse norm are O_l(√R), since the f chart changes are from a fixed finite set. The g chart changes between flags have integral entries of size O_l(R), by the two normalized matrices and the bounded f chart change. Two distinct f sides have at least three distinct ends. Thus for three distinct input lines represented by bounded primitive columns v_i we have integral primitive columns w_i of size poly(R) with

    |det(N v_i/√p, w_i)| ≪ poly(R)/A,                1≤i≤3.

The w_i directions are distinct: otherwise the nonzero integer |det(v_i,v_j)|, unchanged by the normalized matrix, would be ≤poly(R)/A by resolving the images parallel and perpendicular to the shared direction. All possibilities for these columns number poly(R). The three homogeneous constraints on a matrix mapping the v_i lines to w_i lines have rank three: transform both triples projectively to the two axes and their sum. Thus the exact kernel is spanned by a nonsingular integer P of norm poly(R) (use minors). Since a nonzero integral minor has size at least 1, N is within poly(R)√p/A of the line of P.

Set Z=adj(P)N. It has determinant p det P, is within poly(R)√p/A of a scalar, and has norm ≤poly(R)√p. Hence

    |(tr Z)²−4p det P| ≤ poly(R) p/A².

In particular det P>0. There are O(1+poly(R)√p/A²) choices of trace, and at most O(1+poly(R)√p/A) choices of diagonal pair at a given trace. Neither off-diagonal can vanish, since otherwise one diagonal would be divisible by p and both are nonzero of absolute value <p. Use the divisor bound for their prescribed product. As A<p^(.2), this proves (12): P,Z recover N and its row line mod p determines at most two root labels.

### 8.3. Walks avoiding the door and the strip left behind

Keep the definitions of (4), (5), and the side X chosen in §5. In n_R(X) count a cell as regular if it has **some** point satisfying the compact bound there and at distance >q from every flagged side of its f tile, where q=poly(R)/A is a sufficiently large multiple of the first geometric error in §8.1. Denote the count by n_R^reg(X). Then

    n_R^reg(X) ≪ R^K poly(R) (A B + p^(1+ε)/A³).                     (13)

For this calculation take the fixed walk length l of §5 large enough for both the mean-zero norm and the probability of failing the shortest-row condition to be ≤1/100 (decrease η accordingly). Start from the retained labels whose anchors are in X. Their number is ≤half the number of **all** labels, by choice of X. By the mean-zero norm, averaged over this starting set, the probability of ending in it is ≤1/2+1/100. Discard departures from the retained set at the endpoint, the starts of (12), and walks using a flagged f side. At unexceptional starts, the latter cost has probability at most **1/3**: the lifted lazy walk is on the 4-regular tree and can encounter at most one fixed flagged edge. It has to hit the far end of that edge. The probability to ever hit a vertex at distance d≥1 is ≤3^(−d) by the nonnegative stopped martingale 3^(−distance). This leaves a fixed positive multiple of the starting mass minus the (12) error. Walks encountering a common side again cost O(1) overall.

For each f step use a compact comparison staying a fixed positive distance from all f sides except the side crossed (inside each tile follow a spoke to its chosen middle). The g depth may grow with R as in §5. A weak g segment on the path would have to be near a flagged side of that tile by §8.1, impossible. A weak f segment would directly flag the side crossed. Thus (3) holds on all used segments. This bounds the number of retained anchors in X by O(J^K A B) plus the (12) error and O(1).

For regular cells in tiles with anchor outside X use the path to the anchor from §5. It can stay away from all flagged sides by more than the first geometric error of §8.1. Indeed, while descending vertically from height >2 the distance to the two vertical sides increases, and the other sides are far away. On the fixed compact part use a geodesic to the anchor: distance to any side stays at least a constant times the lesser of the endpoint distances, with distances capped at 1. This follows e.g. by the hyperboloid interpolation formula: the sinh of signed distance to the side is linear on the hyperboloid and the two nonnegative interpolation coefficients sum to at least 1/cosh(D/2) for a segment of length D. Take q large enough to allow perturbations. The path thus crosses a cut g segment satisfying (3). As in §5 each tile has O(R⁴) relevant cells. This gives (13). The constants are chosen in order: fix the compact bounds for these paths, then C₁ and the geometric error, then q. None of the paths needs a detour with length depending on q.

The nonregular cells counted by n_R(X) will be called strips. They lie in tiles with a flag, hence number O(poly(R) p^(1+ε)/A²) by (11) and the per-tile bound. Their accounting gains a further 1/A as follows, **per strip**:

* The compact contribution to volume is ≤poly(R)/A. Indeed on all its qualifying points U belongs to at most four intervals as in §8.1. Integrate dt on each of at most eight sides.
* For an arc endpoint in the strip, at least one of the flagged sides is within q. At f height ≥2 in the endpoint cusp chart this must be a vertical side. The abscissa is therefore confined to intervals of total width ≤poly(R)/A since the f height is ≤2R. For √H≥10 R² the endpoint derivative in §3 bounds the endpoint measure by poly(R)/(A√H), summed separately per cusp pair. In particular removed endpoints contribute ≤poly(R)/(A T_R). For retained paths starting here multiplication by path length costs ≤poly(R)/A. If √H<10 R² the length itself is poly(R), and the U intervals at the endpoints again give measure ≤poly(R)/A (at most two ends per pair per phase).

All these uses of compact points are at C₀ of §5, including endpoints with product of heights ≤4R; points on a cell side count for that cell. Thus the strips do not have to be connected cheaply to a chosen anchor. The extra 1/A in the removed endpoint estimate uses **abscissa width**, not just the U intervals: taking the minimum of bounds 1/A and 1/√H would not give their product.

### 8.4. Reassembly

In (7) and the sharper volume calculation (9), use (13) for regular cells and the preceding strip bounds for the others. Consequently, with E′=p^(1+ε)/A³,

    |B−2Q| ≪ p^(−2) + Σ poly(R) (A B + E′)/T_R,
    V(X)   ≪ p^(−2) + Σ [poly(R) (A B + E′) + R^(−K) T_R √R B_R].   (14)

For clarity the polynomials in R can differ, but in (14) their exponents involve neither K nor b: J^K/R^K is a fixed constant, and T_R is still displayed explicitly. Choose b fixed larger by at least two than all these exponents and at least 30, then ε sufficiently small, K>10/ε, then c sufficiently small. As before (6) holds since the constant-scale strong comparisons survive. Now E′/T=c^(−3)p^(δ−3ε)=o(B), so Q≥B/4 and V(X)≪p^((b+2)ε) T B. This proves the claimed replacement. The proof of §7, choosing ε yet smaller if necessary, gives (10) since (1−δ)/4<1/22 and δ−1/22>17/22. ∎

### 8.5. Audit ledger for (14)

Here are sufficient fixed powers for all the `poly(R)` conventions, to check that there is no hidden dependence on the angular or summation cutoffs. The constants can be ineffective. Take b=64, ε<(1−δ)/1000, decreasing ε further for the desired final distance loss; this ensures R^20/A=o(1). The same ledger works after replacing δ by §10's δ′.

* In §8.1 the diagonal entries of the normalized chart matrix have product 1+O(R⁸/A²), hence absolute value ≫1/√R individually. The error in the reciprocal replacement is O(R^(17/2)/A²), so the relative transformation differs from the identity by O(R^(9/2)/A). Conjugating by diag(√y,1/√y) or its inverse for 1/(CR)≤y≤CR costs O(R). Near i the displacement is bounded by a constant times matrix error. Thus q=C₂R⁶/A suffices for a sufficiently large fixed C₂; the U interval has length O(R⁶/A) (the diagonal part alone gives the constant −2 log of the absolute first diagonal entry). Formula (11) costs R⁸ by counting the two integral off-diagonals. No side terminating at infinity requires an additional choice of translation: specifying **both** oriented endpoints fixes the integral isometric chart projectively.
* In §8.2 the w_i are O(R) and give O(R⁶) triples. The three determinant errors are O(R⁴/A): the changes of g chart act on both arguments of the determinant, so there is no norm loss. Cofactors of the constraint matrix are O(R³), and inverting a nonsingular three-column minor has entries O(R²), its determinant being a nonzero integer. Hence one can take P of norm O(R³), N at distance O(R⁶√p/A) from its line, Z of norm O(R^(7/2)√p) and within O(R⁹√p/A) of scalar. Then |(tr Z)²−4 det Z|=|(Z₁₁−Z₂₂)²+4Z₁₂Z₂₁|≪R¹⁸p/A². The trace and diagonal-pair counts cost O(R¹⁸√p/A²) and O(R⁹√p/A), respectively, since A<p^(.2). The divisor argument is on a nonzero product of polynomial size; the powers of R lost in (12) total at most 33.
* One can therefore take R³⁷ after R^K in (13), including the four powers per tile. The walk avoiding a flagged **lifted** edge loses at most 1/3 of the mass per unexceptional start, leaving 1−.51−.01−1/3>0 before the O(1) common-side losses. Perturbations off slit endpoints can use a fixed factor of slack in q: the distance formula to x=a on the vertical part is arsinh(|x−a|/y), and from height ≥2 a nonvertical Farey slit (height ≤1/2) is at distance ≥log 4. Boundary points used in regular-cell comparisons are moved just inside their incident cell, enlarging the compact constant and decreasing the clearance by at most fixed factors, while cut weights use the **open** segment. No crossing at a primal vertex is used as a dual edge.
* Strips cost R¹² in number before the p,A factors. Per strip, the endpoint abscissa window is O(R⁷/A) by the distance formula. This costs O(R⁸/(A√H)) in endpoint measure for √H≥10R², hence O(R⁹/A) in length-weighted starting mass, and the same latter bound follows from O(R⁶/A) times O(R³) at smaller H. In (14) the strip exponents are thus at most 21, the regular ones at most 37+4=41. Summation of the imbalance converges geometrically with b=64. The coefficient from J^K/R^K is fixed before reducing c in A=cT; the loss in the final bound is at most 67ε in the exponent before absorbing log p.

## 9. Attacking ONE: two sparse deletions

Here is a falsifier for shortening by supplying and splicing many paths. It is at the **actual prime level**, inside the positive graph. One can have the supply of (10) in a subgraph stable under reversal and Fricke with **no** short based return, in the senses below. This is not a counterexample to minimum 1 in the full graph. The ability to bring in particular unused slits matters, even when all other parts of a rerouting are unrestricted.

Use the single-sheet graph first and delete in both sheets. The operations used are

* reflection ρ:z↦−z̄ with traversal reversed (reverses words);
* τ:z↦1/(p z̄) preserving traversal (exchanges the two tapes and A,B, inverting individual letters);
* their product with traversal reversed (Fricke, `WINDSEMI` §10).

These preserve O and the directed rule with the stated traversal conventions, as follows on the two charts from reflection and z↦−1/z. They normalize the level group and preserve the sign character (inversion of the diagonal residue does not affect it). The f tape uses A,B, the g tape uses B⁻¹,A⁻¹. Call the latter names B,A for run counts only. **Switch edges** in this section mean any f-B or g-A edge, even if not the first in its run. On a nonempty return there is at least one of each. Write the initial runs on the two tapes as A^u, B^(−s).

### 9.1. A whole-slit obstruction even with free reinterleaving

For p≡1 (12), remove the following **whole f slits**, specified by the positive B exit from the indicated f tile in the Schreier graph, and all their images by the above operations (including the corresponding g slits):

    A^h,  2≤h≤⌊√p⌋;                    A B.                            (15)

These are O(√p) slits. Every **based** winding-one loop is lost. Indeed by `EISEN` (7), in one of these four orientations its f exponents are

    u=k a,   v=d m,   w=k b,   k≤m,   a≤b,   p=4mkab−(a+b)/d.

Here reversal swaps a,b and interchanging the tapes allows the smaller of k,m to be chosen. We have u²≤mkab≤(p+1)/3 by a+b≤ab+1. If u≥2 the first B uses (15); if u=1 and v≥2 the second does. And u=v=1 would give p=3b−1. This last case explains the mod-3 condition, which costs none of the hard classes.

Crucially, a slit obstruction depends **only on one tape at a time**. Any reinterleaving of a surviving pair of words, even taking a fresh geodesic realization, still survives (15). A splice at a cell preserves avoidance, since it preserves the underlying projected edges. So do products, reversal and Fricke. More generally one may even recombine separately on the two projected directed label graphs using any allowed edges, provided a final based pair actually results. This does not address Type I, an operation changing the projected edges to ones in (15), or arbitrary algebraic constructions from the labels. Compare `WINDSEMI` §§8–10, which concern retention of projective rays, not this closure.

**Cost in graph terms.** Each whole slit has w mass O(1), so this obstruction removes O(√p) mass. We prove below that it still permits the full supply in (10). Deletion (15) is independent of which Type II solutions p has.

### 9.2. A growing gap for splicing actual paths

For every prime p≡1 (4) impose the following additional segment deletion (use it alone outside 1 mod 12). Let J₀=⌊p^ξ⌋ for 0<ξ≤1/10; the J of §4 is unrelated. Put

    M=⌊p(1−1/J₀)/2⌋.

At the ends of the edge, look for a pair of projected tile labels of the forms A^i in f and B^(−j) in g. Delete a switch edge if at **either** end such labels occur with

    |i|,|j|≤M,             min(|i|,|j|)≤√p.                            (16)

Labels here are downstairs; these two parabolic orbits have period p. The rule is invariant under the same operations. A different interleaving need **not** satisfy it.

Every remaining nonempty O return has

    ν ≥ J₀/2 − O(1).                                                  (17)

Indeed, just before the first switch the two pure prefixes have lengths i,j≥0. If positive, their tiles intersect only if (2i−1)(2j−1)<p. In coordinates z upstairs one has |Re(−1/z)+2i|<1 and |Re(p z)−2j|<1, and the product of the two real parts in absolute value is at most p. Thus in all cases min(i,j)≤√p. To survive, at least one of u,s is >M. The same holds at the end by reflection.

For clarity, write the run exponents of f and the absolute exponents of g as lists of lengths 2n+1, 2n′+1. In the nonnegative lifts X=[[a,b],[p k,d]], Y=Δ X Δ⁻¹, the reciprocal slope p k/a is the negative continued fraction with the doubled f list, so >2u−1. The slope a/k is the negative continued fraction with the doubled g list **omitting the last exponent** (apply both matrices to ∞; `EISEN` §6). Thus if u>M,

    k/a > 1−1/J₀−1/p > 1−1/(J₀−1).

Writing φ_h(x)=1/(2h−x), this fraction is an iterate on 0 with the first 2n′ g digits. Since 1/(1−φ₁(x))=1+1/(1−x) and φ_h(x)≤1/3 for h≥2, the first J₀−O(1) g exponents must be 1. Apply τ for s>M. The final large run forces the analogous block at the end. If the blocks counted on one tape overlap, that entire tape consists of unit runs. This cannot give a small winding: a unit-run f tape has absolute bottom-left entry 2n+2, and the analogous g entry at top right is 2n′+2, divisible by p in either case. Otherwise 4ν=2n+2n′≥2J₀−O(1). This proves (17).

The cost of (16) is O(√p log p) in w. Here we must bound **all** the crossing mass in a single tile, not just its four sides. For μ_R the contribution at (2) with the fixed C₀ of §6 is O(R⁴ log R) by the per-tile bound of §5, also with g as the tile system. For the other crossings use the semicircles. In a particular high f corner a tile is in a strip of width ≤2. For each dyadic f height band [Y,2Y] from 2 to √(pR), that strip in the band has bounded hyperbolic diameter. Only O(1) high g horoballs can meet it: choose a point at height >2 from each; disjoint balls of hyperbolic radius log 2 about the points fit in a bounded ball. At fixed phase each cusp pair's arc crosses O(1+R) fan slits in the strip since Re w=−x/r. This bounds the deep contribution by O(R log R log p) and works symmetrically for a g tile. Summing with R^(−K) gives O(log p) per tile. The deletion is incident to O(√p) tiles by the smaller index in (16), proving the estimate.

## 10. Large supply survives both deletions

### 10.1. Pushing the anchors near the parabolic end

Use the bounded-digit limit points x₀ in the anchor input of §2, now with the cylinder stop at scale J₀²/p. Put

    x=φ₁^J₀(x₀)=1−1/(J₀+1/(1−x₀)).

We have ≫(p/J₀²)^δ choices separated by ≥3/p after fixed thinning, since the derivative on the original compact set is ≍J₀^(−2). These x are **not** uniformly badly approximable. The correct uniform replacement is

    |b x−a| ≫ 1/(|b|+J₀)                    (a,b integers, b≠0).    (18)

Indeed the denominator of the fractional linear transformation is D=1+J₀(1−x₀)≍J₀. If the left side is ≤1/J₀, in the numerator of b x−a after multiplying by D the coefficient of x₀ is b+J₀(a−b)=b/D+O(1). Use uniform bad approximation of x₀ or a nonzero constant numerator (the transformation is unimodular). This proves (18).

Here are details on retaining the strong comparisons. Use the horizontal and vertical paths of `EISEN` §11 Step 3 in w₀=−1/z, with g coordinate w₀/p. First go high and left to Re w₀=−px with just f letters A. Then descend to height in [H,2H] for a sufficiently large fixed H. This moves only in g, by negative letters; the first J₀ digits of its limiting itinerary have exponent 1. The switch count is ≤J₀+O(log p), by the bounded gaps of nonunit digits after those J₀ steps and the convergent height argument there. The f label in the vertical part is A^i with i nearest px/2 and **M<i<p/2** (both margins tend to infinity). Finally allow the bounded extra f shifts of `MINWIND` §8.2, with no g crossing.

The compactness arguments of that section apply with the following checks. For the row lattices at i or bounded shifts, a bounded nonzero normalized row with b=o(√p) is impossible by (18): it would give |b x−a|≪p^(−1/2), with b≠0. Thus the lattices stay compact and no limit has a horizontal row. The same estimate keeps the g points on the vertical ray at heights in [H/p,2H/p] in a fixed compact modulo Γ(2), even after travel by **any fixed bounded time** in either direction at large p. Indeed for t in these enlarged bands use

    t / ((b x−a)²+b²t²) ≪ 1

by separating |b|≤1/√t from larger |b| and using J₀√t=o(1); b=0 is immediate for a primitive row. The bound is absolute for each fixed enlargement at sufficiently large p. Hence the same limiting-geodesic clearance proof gives the shifts for sufficiently large H: a whole limiting geodesic stays in a compact set and cannot run along a cusp-to-cusp slit. Thus H may be enlarged as needed below. The shift choice against finitely many short rational alignments in `MINWIND` §8.2 uses just compactness and no horizontal row, not a uniform Diophantine bound at small b. Reflected backward labels are disjoint by the margins. The strong comparison conclusion of §2 now holds with

    δ′=(1−2ξ)δ.

The g prefix separation of `WINDSEMI` §19.7 works too. At a convergent denominator Q comparable to a small fixed multiple of √p (successive ratios are bounded), the itinerary slit has other denominator Q′≍Q: (18) and the Farey width give Q≪Q′+J₀ and Q′≪Q+J₀. Both distances from the limiting point to those endpoints are ≫1/p with the stronger bounds ≫1/Q², ≫1/(Q′)². Thus the slit is passed above 2H/p by choosing the fixed multiple small enough, and its interval has width O(1/p). Thin by a bounded factor as in that proof.

### 10.2. The attachments really avoid the masks

The only switch edges of a forward attachment are in the g part with f label A^i at M<i<p/2, so (16) never fires. It remains to check the τ-images of (15). On applying τ to that vertical part the f itinerary is the positive one starting A B A … with J₀ initial unit digits, along a vertical ray to x down to height ≥H/p. Consider each B edge it actually traverses. For prefix P before that B write its primitive bottom row as (c,d). The slit endpoints have denominators |c| and |d−c|, the images of ∞ and −1; both are nonzero. Their product is ≤p/(2H) by the semicircle height. From (18) each is ≪ the other plus J₀, so

    |c|+|d| ≪ √(p/H)+J₀.

A projected f label is given by the bottom row line mod p. The forbidden B exits of (15) and their reflected reverses have rows

    (2h,1), (2,−3), (−2h,1−4h), (−2,−7),           2≤h≤√p.

Indeed the reflected reverse of the exit at P is the exit at the word with both exponent signs negated in P B. For H a large enough constant the absolute determinants with (c,d) are <p by the preceding bound, so a match requires equality of the rational lines. None is possible. The ratio c/d is >1 just after an A-run and in (−1,0) after one or more B's; this follows by row multiplication. The last two forbidden ratios are positive <1. Absolute |d| stays fixed on A and increases strictly on each B. For |d|=1 before B we are at the first B with prefix A, and the only chance at (2,−3) is immediately after A B, where the next letter is A. If the path stops early these tests are only restricted further. This proves avoidance also for the backward paths by reflection. Initial and terminal bounded shifts cost no new g letters.

### 10.3. Consequences

Use §8 with δ′ in place of δ. For substantial cuts, measured in the **original** graph, the outward w mass is ≫p^δ′. In the min-cost argument of §7, forbidding the above edges costs O(√p log p)=o(p^δ′) since ξ≤1/10. Use the same V_j of the original graph: it still dominates the increments needed from unused, allowed outgoing edges whose tails have level j. No claim of strong connectivity of the restricted graph is necessary. For each arbitrarily small fixed loss η>0 (unrelated to the fixed lattice cutoff in §5) we obtain ≫p^δ′ edge-disjoint middles of length

    O(p^((1−δ′)/4+η)),

with the initial and terminal paths just constructed. This proves the following two versions of the falsifier.

* For some sufficiently small fixed ξ>0, δ′>9/11. Then even with (16) in force the **full conclusion (10)** is available, while every based return has winding ≫p^ξ by (17). At primes 1 mod 12 even lifting the restriction (16) and allowing arbitrary reinterleavings and splices subject only to (15) cannot reach winding one.
* At ξ=1/10 we have δ′>36/55. All supplied odd windings are in the interval

      [J₀/2−O(1), J₀/2+O(p^(19/220))].

  Indeed the two attachments together use at most 2J₀+O(log p) switches. Thus we get ≫p^(25/44) generators at a common odd winding within a factor 1+O(p^(−3/220)) of the **restricted** minimum, by the same prefix thinning and pigeonhole (36/55−19/220=25/44). No splicing of the actual paths, including their reflections, Fricke images and products, can give based winding one, even without any restriction on how many paths participate, since all used directed edges survive (16).

### 10.4. Exact minimum in a supplied signed subgraph

In the first version there is also a supplied **signed** subgraph with ≫p^(2/3) paths at its exact minimum O₊→O₋ degree, between ≫p^ξ and O(p^(1/22)), with distinct prefix-free f words. This last subgraph is not required to be deck-invariant; the larger deletion graphs above are. This separates failure of a forced lift discrepancy from the issue that repeated supply might not be minimal.

Take the initial and terminal attachment networks used above. Each initial vertex has a well-defined lift to the full period cover along that network: its f word is A^i, 0≤i<p/2, uniquely determined by the projected f label. Two such paths to one cell thus differ by a loop trivial on f and hence trivial on the surface, since the projection on groups is injective. This also ensures consistency along every edge, including for recombined prefixes. The terminal network has the reverse property. They are disjoint in the signed cover: their f ranges have opposite signs modulo p except for index 0, which occurs only at O₊ or O₋ respectively.

Take simple middles from §7, stopping at their first encounter with the terminal network and starting at their last preceding encounter with the initial network. The trimmed middles remain edge-disjoint, nonempty, length O(p^(1/22)), with interiors off the two networks. Each cell has bounded degree (at most eight sides), so greedy selection gives ≫p^(δ′−1/22) pairwise **vertex**-disjoint middles. Complete them by their new attachments. Every resulting degree is odd and O(p^(1/22)), and independent of the attachment choices by the lift agreement. Keep a common degree by pigeonhole. In the union with the two attachment networks every O₊→O₋ path must use just one of these middles and has that degree. The lower bound is (17).

Finally for fixed f label i the initial network uses O(J₀+log p) vertices there: the horizontal part is shared, the descending rays use O(J₀+log p) **letters** by the digit bound, and at most boundedly many rays (including their final shifts) occur at any i by spacing. Select starts separated in i by more than the maximum middle length. This costs a factor O(p^(1/22)(J₀+log p)), leaving ≫p^(2/3) paths since δ′−3/22−ξ>2/3 for ξ sufficiently small. The first B must be in the middle since both attachments use only A in f. Thus its position distinguishes the f prefixes, as asserted. One can make g the separated tape by τ.

## 11. The whole-slit obstruction can have **only** the gap 1

For infinitely many primes p≡1 (840) the graph with **just (15)** has every positive based degree except one. In fact its minimum odd degree 3 has at least

    exp(c log p/log log p)

prefix-free f words for an absolute c>0. These statements coexist with the supplies of §10.3, which can use (16) as well. The full graph can have a known payment. Thus the absence of 1 in the splicing closure need not come from a congruence of the degrees or even from prohibiting degree 2 or 3. This is a closure under **actual transitions**, unlike the projective ray test of `WINDSEMI` §10.

**Proof (rel. PNT in a fixed progression and Linnik).** Choose k large and let N be the product of the first k primes ≥31 congruent to 7 mod 24. Take p prime with

    p≡1 mod 840,     p≡−1 mod 11,     p≡10 mod 13,     16p+9≡0 mod N,
    p>N³.

Impose also p≡1 modulo the least power of 2 above N³. These requirements give a reduced progression by CRT. Linnik gives log p=O(log N)=O(k log k) including the last condition, since p>1. The mod-11 condition gives the actual unrestricted (★) tuple (1,(p+1)/11,3).

We give f words by positive exponents, starting at A. For degree two take

    [1,1,1,2,(5p+2)/13].

For **each odd-size subset** of the k primes put Q equal to its product, r=(Q+17)/24≥2. For degree three take

    [1,1,r,1,1,1, ((8r−5)p+9r−6)/Q].

Indeed Q≡7 mod 24 and 24 times the numerator of the last entry reduces to 16p+9 mod Q. The f matrices X before the last A power are respectively

    [[−3,10],[−4,13]],           [[12r−7,10−16r],[18r−12,17−24r]].

Thus after that power X₂₁=p X₁₂, so ΔXΔ⁻¹=Xᵀ. The two words are related by Fricke and the g tape is the reversed list with letters exchanged and inverted, giving the indicated windings. In particular these are actual paths by `EISEN` §10. The bottom rows before B's on f have size O(N); a collision with (15) or a reflected exit mod p forces exact projective equality since p>N³. The same row argument as §10.2 excludes this: both words start A B A, and the first B-run has length one. The g restriction is identical by reversal symmetry. Distinct r give incomparable prefixes through the B following the third run. The asserted bound follows from 2^(k−1) subsets. Degrees add, so 2 and 3 supply every integer ≥2. ∎

**Controls (EVIDENCE).** `scripts/z120_flow_masks.py` tests the projected rows on ordered `EISEN` §6 pairs. It reuses `z114_eisen_theta`'s positive tuple enumeration, coprime splits and winding calculation, not an independent campaign census or a test of the asymptotic graph estimates. At 73,193,241,2521,3361 and all 14 (★) zeros, all pairs have a deleted exit among the first or last two B's on f or their counterparts on g. At 17 the mod-3 restriction matters: [1,1,6] with reversed list on g survives at winding one. Explicit winding-three survivors at 241,409,3361 are found by `EISEN` §9; e.g. at 3361 the f list is [1,1,2,1,1,1,1193]. At 420001 prime the displayed construction works with Q=31 on both degrees. The pressure test used upstream was also replayed.

```
. ~/.bashrc
ulimit -v 900000
set -o pipefail
timeout 20 uv run --offline --no-project python -B scripts/z116_windsemi_pressure.py | diff -u data/z116/windsemi/pressure.txt -
timeout 80 uv run --offline --no-project python -B scripts/z120_flow_masks.py
```

## 12. What is still live (Assessment)

The full graph has **no deleted slits**. A set of minimal odd paths there gives a coherent integer lift by §1, but §§9–11 show that neither large supply elsewhere nor a rich degree semigroup and arbitrary splicing within the supplied transitions force a lower degree. The strongest next test I see is to require use of a *new* slit of (15), not just an arbitrary unused adjacency. At a hypothetical minimum ≥3, take shortest prefix and suffix potentials in the χ cover (use the integer ν cochain, not just switch distance). On each restored orientation of each candidate slit the prefix-plus-crossing-plus-suffix cost is ≥3. To contradict this it would suffice to force a drop below 3 at **one segment** by coupling the two parabolic orders of that slit with the reflected ones. The total cut mass does not see this inequality: it can lose every slit in (15). A rank or order argument would have to see the actual interleaving positions. The underlying arithmetic still includes `p v′=4u v w−u−w` and the matching diagonal divisibilities `v′|vu,vw` in `EISEN` (7), not merely permission for a short label h. No forced drop or Type I escape is proved here.

## 13. After the independent pin: UNWIND pressure transfer

**PROVED relative to §2's analytic inputs and the following integer check.** §§2–8 were pinned at `3b5e0a349`, §§9–11 at `b880ef9ed`, the explicit endpoint and exponent audit at `db97c4220`, all with `WINDSEMI`'s 9/11. After those pins I read the pressure input of the parallel `notes/z120/UNWIND.md` §4 (working version). **It transfers** to this proof: one may replace the exponents 1/22 and 17/22 of (10) by **1/23 and 18/23**, respectively. The same replacement holds in the first bullet of §10.3, shrinking ξ>0 so that δ′>19/23. This is credit to UNWIND for the stronger numerical pressure input, not a second independent claim of that input. No review of UNWIND's geometry is intended.

Indeed `WINDSEMI` §19.6 with its unchanged fractional-linear conjugation gives a derivative to power 19/23 of `(6/(b+ct))^(38/23)`, convex for 0≤t≤1/5. At the UNWIND tangent point t=1/14 its tangent at the two endpoints has multipliers `1+38c/(23m)`, `1−342c/(115m)` on `(84/m)^(38/23)`, m=14b+c. I checked the strict inequalities by a distinct, less precise lower rounding (not a replay of their two numerical last digits). The following bounded loop gives **10026051601, 10030854518**, both >10¹⁰. The floating guess affects no lower-bound inference. Run with `ulimit -v 900000; timeout 110 uv run --offline --no-project python -B` on stdin.

```python
B=10**10
L=R=0
Q=84**38*B**23
for j in range(1,2801):
    h=5*j+1
    for k in range(2,2801):
        b=h*(2*k-1)+5
        c=b-6*h
        m=14*b+c
        v=max(0,int(B*(84/m)**(38/23))-1)
        assert (v**23)*(m**38)<=Q and 23*m+38*c>0 and 115*m-342*c>0
        L+=v*(23*m+38*c)//(23*m)
        R+=v*(115*m-342*c)//(115*m)
print(B,L,R)
assert min(L,R)>B
```

Thus the derivative sum is uniformly >1. Bounded distortion and blocking as in `WINDSEMI` §19.6 give δ>19/23. Enlarging the fixed digit and run bounds changes only constants in §2 and §10.1; (14) has no dependence of its powers on those bounds. The strict inequalities `(1−δ)/4<1/23`, `δ−1/23>18/23` suffice. The original 1/22 proof is independent of this supplement.

## 14. R2: the exact price of restoration

**Theorem (PROVED rel. `EISEN` §§5,6,8,10; the supply claim additionally rel. §§2–10 above).** There is a version of (16) with the following simultaneous properties at sufficiently large p≡1 (4):

1. Every private slit is still used by a based odd return, and the large supply and growing minimum of §§9.2,10.3 hold. The only restrictions are on **segments**.
2. **Every** winding-one path in the full graph uses exactly two removed edges, on **distinct** private slits. Thus the least number of whole slits whose restoration pays is two if full II holds and infinite otherwise. The same holds for individual segments. Here restoring a segment or slit includes both signed lifts, but not its symmetry images.
3. Restoring just **one orbit** under the two symmetries of §9 pays iff `II₁` holds (the ET multiplier D₀=1). This is true both for slit orbits and for segment orbits. Thus even this version of a one-restoration argument fails at 3361 and at the other `II₁` zeros of `STATUS.md` §1F. This does **not** preclude a proof detecting a particular slit **after restoring all of them**, as suggested in §12.

This mechanism concerns based winding one, not arbitrary switches to Type I. It is not the whole-slit deletion (15); here (15) is **not** used, even at p≡1 (12).

### 14.1. The mask and which edges it can hit

Use M from §9.2 for sufficiently large p; in particular `(p+1)/3<M<(p−1)/2`. For the **finite** tests of parts 2–3, including 3361, take `M=⌊5p/12⌋` instead, which satisfies the same inequalities at those primes. Only these inequalities are used for parts 2–3, not the asymptotic size of J₀. Cut on the unsigned graph and lift both ways. Remove each switch edge whose tail can be reached from O with pure prefixes `A^i,B^(−j)`, 0≤i,j≤M. Also remove the reflected reverses of these edges. Equivalently the second rule removes switch edges from whose heads one can finish to O with pure suffixes `A^i,B^(−j)` in the same bounds. This is invariant under τ and ρ with their traversal conventions. Require the **actual cell**, not just the two projected tile labels. This removes only edges covered by (16) by the product bound there, and the proof of (17) still works, since the first and reversed last switches are tested on actual pure paths. Thus the supply of §10.3 survives.

In fact all terminal segments of all private slits survive. For a first-rule f-B exit we can work in the lift with f tile A^i and g tile B^(−j) from the starting quadrangles. Here i>0 by the forced first letter. The two f endpoints in g coordinates are `p/(2i),p/(2i−1)`, whereas the g tile has ideal vertices `∞,2j,2j±1`. No equality is possible by primality and 2M+1<p (including i=1). If the segment were terminal, the g tile containing it would have the corresponding endpoint in its closure. Use τ for the other tape and reflection for the second rule. On the unsigned surface the two boundary circles of `EISEN` §8 therefore give surviving directed dual circuits, since all primal ends at a given circle have the same orientation. Each circle meets O (one at cusp 0 and the other at ∞), and together they use both terminal incidences of every private slit. Concatenate a surviving odd return if necessary.

### 14.2. No hidden first switch in the interior

Write the two tapes of a winding-one return, by `EISEN` (7), as

    A^u B^v A^w,      B^(−s) A^(−t) B^(−r),
    u=k a,   w=k b,   s=m b,   r=m a,    v=d m,    t=d k,
    e=4us−p=4wr−p=(a+b)/d=u/t+s/v,     (k,m)=1.                    (19)

In particular all four exterior exponents are ≤mkab≤(p+1)/3. The first switch and the last are removed. A priori there could be extra removals by the same rule using *different lifts* of a cell.

Suppose a tail of a switch on this path is reachable by pure prefixes. Attach the original suffix. This is a nonempty directed return; consequently its f tape still needs a B, and g still needs an A⁻¹. So the original prefixes have the form `A^I B^i, B^(−J) A^(−j)` with `0≤i<v,0≤j<t`, and I=u if i>0, J=s if j>0. A lifted overlap has chart matrix

    A^j B^J Δ A^I B^i.

This is independent of the path to the cell, since a simultaneous change of lifts cancels out; the diagonal entries 1 mod 4 fix the sign (`MINWIND` §5). Pure prefixes require the bottom right entry to be 1. Thus

    I i + J j = (4 I J−p)i j.

If just one of i,j is positive this is impossible, and if both are positive it would give `u/j+s/i=e`, contradicting (19) by strict inequality. Thus neither is positive: this is the first switch. Apply reflection to the last. This proves the exact count **for every interleaving**.

The first and last switches are distinct because both tapes switch. If on different tapes, their private slits are automatically distinct. On f the B exits along that middle run are all distinct: v≤m(a+b)≤2mkab<p and the orbit under B of the bottom-row line of A^u has length p (p∤2u). Likewise on g. This proves part 2.

### 14.3. Coincidence up to symmetry

Assume the first switch is on f, using τ if necessary. A B exit with initial exponent u has bottom row (2u,1); its reflected reverse is at (−2u,1−4u) as in §10.2. If the last switch is also on f, its row is (−2w,1−4w). We already excluded the same slit; matching its reflection would require u=w modulo p and hence a=b. In that case `p d=4mk a²d−2a` implies a|d, so e≤2, impossible since e≡3 mod 4.

If the last switch is on g, exchange this edge by τ for comparison; its row is (−2r,1−4r). There are two possibilities:

* r=u implies k=m, hence k=m=1. This is `II₁`.
* `4ur−u−r≡0 mod p` implies `4mk a−k−m≡0 mod p`. This expression is positive and less than 2p (use 4mkab≤4(p+1)/3); for b≥2 it is even <p. Hence b=1 and e=k+m. Then `a=d(k+m)−1`, so `2u,2r>e` since e≥3.

The last case is a real order test, not just a congruence. In g coordinates the first f-B slit has shadow on the real axis

    [p/(2u),p/(2u−1)],

while the first g-A⁻¹ slit has shadow `[2s−1,2s]`. If `2s<e<2u`, the first interval is strictly inside the second by (19). Both are separated from the starting point high on the imaginary axis. Thus the f slit **cannot** be crossed first: the g slit must already have been crossed to enter its half-disk. Since e odd and s=m here, f first requires k<m. Apply the same argument to the path reversed by ρ and then exchanged by τ: its initial exponents are r and w=k, with 4rw−p=e and 2r>e. It requires m<k, a contradiction. This excludes the apparent second coincidence.

Conversely suppose `II₁` holds. Then (19) supplies a return γ with ΔγΔ⁻¹=γᵀ. The upper half-plane Fricke map W:z↦−1/(pz) satisfies WγW⁻¹=γ⁻¹, and preserves the initial cell upstairs. Thus γW is a nonidentity orientation-preserving involution (γW exchanges the two different based cells). Join an interior point of O upstairs to its γW-image by a geodesic. This joins O to γO and the itineraries are the prescribed positive tapes, by the geodesic argument of `EISEN` §10. The path is exchanged with its reverse by γW, with the two slit systems swapped. Choose the initial point generically, avoiding all vertices except possibly the fixed midpoint. In fact the midpoint cannot lie on a private slit: a half-turn preserves each **unoriented** geodesic through its center, whereas γW exchanges the two slit systems. A slit there would have to be common, which this geodesic cannot cross by positivity. Thus the first and last removed segments are exchanged by Fricke modulo the level group. One segment orbit suffices. ∎

## 15. R2: a type switch on one projected orbit

Can one preserve the single slit orbit but allow **two different orientations of the fractional cuts**, switching to Type I? Here is a precise test, with no restrictions at all on the intervening auxiliary edges. For the opposite-letter six-run nullword of `WINDSEMI` §2, (3), write

    B^(m₀/p) A^u B^v A^(l₀/p) B^s A^r,
    u=k a,   r=k b,   v=m b,   s=m a,    (a,b)=1,
    4kmab=pe+1,             a+b=ce.                                   (20)

Indeed use k=gcd(u,r) and uv=sr. Conversely these equations give the required integral m₀,l₀ and Type I, with no coprimality required of k,m; `e≡3 (4)`. Offer a choice of one end of each integral two-run gap. Read from that end and exchange A,B locally if necessary so the first letter is A. Ask if the two first-switch **projected** B exits have the same orbit as in §14. This is a rule for matching two gap labels, not a necessity for general Type I. In particular we are not claiming positive g itineraries for general Type I bridges. The four choices allow the labels

    straight:   (u,r) or (v,s),        mixed: (u,s) or (v,r).

Even when an endpoint test is not a private slit, allow its label. For labels i,j the orbit test is `i≡j` or `4ij≡i+j (mod p)`, by §14.3. On the straight choice with the same marked end letter, the two f bridges can be compared from the same portal: the A^u B^v and A^r B^s words go from O to E in the f projection alone, since the bottom-right entries vanish mod p. The mixed choice is a deliberate extra freedom.

**Theorem (PROVED rel. `WINDSEMI` §2, standard ideal theory for real quadratic fields, and elementary divisor bounds).** For primes p≡1 (4):

* A mixed match always gives **(★)**. The straight matches outside O_ε(X^(1/2+ε)) primes in (X,2X] are precisely the explicit progressions

      p ≡ 1 mod 4k,      p ≡ −1 mod (4k−1),         k≥1.              (21)

  They already give (★) with an outer letter 1. In particular **new primes beyond (★)** from this Type I switch cost at most O_ε(X^(1/2+ε)). This does not bound the number of (★) misses itself.
* Even allowing both choices, the matching test misses a positive lower proportion of primes 1 mod 840 (§16). It misses at 3361, where neither one-orbit rule (Type II of §14 or Type I of this section) suffices. Not a statement about `II₁` failing at positive density.

### 15.1. Reduction of the orbit condition

Put D=km. First, D is a nonsquare mod p. Since `4Da²≡−1 mod e`, Jacobi `(D/e)=−1`. Since pe≡−1 mod 4D the real character of positive D gives `(D/p)(D/e)=1`. Thus neither the straight diagonal a≡b nor the mixed diagonal k≡m is possible by 4Dab≡1 mod p. All cancellations are of p-units by (20).

In the mixed case write the labels k a,m a after a possible swap of a,b. The other test gives `4D a≡k+m`, hence `b(k+m)≡1`. We have

    p ≥ 2D c min(a,b),

by `p=4Dabc/(a+b)−1/e` and integrality. Thus a≥b would give 2≤b(k+m)≤p, impossible. With a<b the positive multiple `4Da−k−m` of p is <2p/c. Hence c=1 and

    p=4km a−k−m,                    k+m | 4km a²+1.                  (22)

Indeed `(4D a−p)b=ap+1`. Conversely (22) gives (20) with b=(ap+1)/(k+m), c=1 (and gcd(a,b)=1). This proves the mixed equivalence and (★) claim.

In the straight case take a<b (e|a+b and gcd(e,a)=1 exclude equality), and if necessary exchange k,m. Then `m(a+b)≡1 mod p`. Define

    S=a+b,     m S−1=p L,     n=k c L,      K=4n−2,
    N=S²−4n ab = a²−K ab+b².                                       (23)

Here L>0 and

    m N=S−c L>0,

by substitution in (20) and `L/e<mc/p≤1/(2ka)`. If n=1, k=c=L=1, and m(b−a)²=S−1. Thus p=mS−1=m²(b−a)²+m−1, giving O(√X log X) possibilities by counting m and b−a. Take n≥2, so K≥6.

Set H=Ka−b. We have `bH=a²−N` and H<a. Also H≥0 since b≥Ka+1 would make N≥a²+b>S−cL. When H=0 we have a=1 by coprimality and N=1. From b=K and e=S/c, `c|K+1=4kcL−1`, hence c=1. Now m=S−L=(4k−1)L−1 and `p=4k(m−1)+1`, giving (21). Conversely (21) gives `m=(p−1)/(4k)+1`, `b=(p+1)/(4k−1)` with `a=c=1`. These satisfy (20), e=b+1, and `m S−1` is divisible by p since `4km≡4k−1`, `(4k−1)S≡4k` mod p. Here `4k−1` is prime to p since it divides p+1. The (★) triple is `(1,b,k)`.

### 15.2. The remaining straight matches: two complementary counts

Assume H>0. All parameters have polynomial size in X: b<a² by bH=a²−N, and `2km a c≤p≤2X`. In particular n,K are polynomially bounded. We bound even the number of matching parameter sets by O_ε(X^(1/2+ε)). The recurrence below moves auxiliary parameters, **not** ES solutions at fixed p.

First count: fixing n,m costs X^o(1) completions. Split n=k c L, and complete a square in (23):

    (2m(n−1)S+1)² − n(n−1) (2m(b−a))² = 1+4m(n−1)c L.              (24)

The coefficient n(n−1) is nonsquare. In the maximal order of the associated real quadratic field there are X^o(1) integral ideals with the prescribed positive norm, by the divisor bound. Generators of one such ideal differ by units. In the two real embeddings the nonzero generators under consideration have absolute values between reciprocal polynomial and polynomial bounds. Thus there are O(log X) such generators up to sign: the totally positive norm-one units are cyclic and a nontrivial one larger than 1 is at least (3+√5)/2 by its trace. This proves the count uniformly, without a lower bound for class numbers.

Second count: write a₀=b, a₁=a, a₂=H and descend by `a_{i+1}=K a_i−a_{i−1}` until `a_j=y>0`, `a_{j+1}=−z≤0`. Positive terms decrease since `a_{i−1}a_{i+1}=a_i²−N`, and `a_{i−1}≥(K−1)a_i` throughout the descent. Thus j≥2, j=O(log X), and

    N=y²+K y z+z²,          S=P_j y+Q_j z.

Here P_j,Q_j are positive integers determined by K,j by backward recurrence. They have polynomial size by `a≥(K−1)^(j−1)y`. For fixed n,y there are X^o(1) completions: split n and fix j. As a polynomial in z, N is irreducible since K²−4 is nonsquare. Thus its resultant with `P_j y+Q_j z−c L` is nonzero of polynomial size. Since N divides that linear expression at the required z, N divides the resultant. The divisor bound and the quadratic leave X^o(1) possibilities, and then m is determined. The same count holds fixing n,z with z>0.

For j≥3 the two parameter-pair sizes obey `(n m)(n y) ≪ m a ≪ X` by `a≥(K−1)² y`. One of the pairs thus has product O(√X), giving the bound by summing over positive integer pairs. For j=2 and z=0, coprimality gives H=1 and a=K, b=K²−1, N=1, so m=S−cL≫K², giving K≪X^(1/3) and X^o(1) options per K by splitting n. For j=2 and z>0 write y=H; then

    a=K H+z,    N=H²+a z,    S=(K+1)a−H,    m z<K+1.

For K≤X^(1/3), `(n m)(n z) ≪ K³ ≪ X` and we are done by the same two counts.

### 15.3. When the second descent step is terminal and K is large

Put V=K+1−m z>0. We have

    V a=m H²+H+(K+2)/(4k),           V≤2mH/K.

Indeed the first identity is mN=S−cL, and dividing by a≥K H gives V≤mH/K+1/K+(K+2)/(4k K H)≤mH/K+1/2. For K>X^(1/3),

    (k m V)(k z V) ≪ k² m² H²/K ≪ X²/K³ ≤ X

by 2km a c≤p. Each fixed triple on either side costs X^o(1) completions, as follows. Eliminate K=m z+V−1 in the equation for V a.

* For fixed k,m,V one gets

      [4k V(m H+1)−m] z = 4km H² + 4k H + V+1 − 4k V(V−1)H.

  The right side at the root of the bracket equals `m/(4kV²)+2−1/V+4kV(V−1)/m>0`. Thus the linear denominator divides a nonzero polynomial-size resultant and H has X^o(1) possibilities.
* For fixed k,z,V one gets

      [4k H²+z−4k V z H] m = 4k (V²−V−1)H + 4k V z−V−1.

  The bracket is irreducible unless k=V=z=1: its discriminant times V² is `16h(h−1)`, h=kV²z. The right side is a nonzero polynomial, so apply the resultant argument again. The exception gives `(2H−1)m=−2`, impossible since m,H≥1 (see §0 erratum).

Once K is recovered, n fixes c,L up to divisors, and all other data follow. Summing over triples of product O(√X) completes the proof. ∎

## 16. Scope of the one-orbit switch: a density bound and controls

**PROVED rel. §15, PNT in fixed progressions, Brun–Titchmarsh and the finite integer check below.** Among primes 1 mod 840, the relative upper density of the **Type I** matching test of §15, including mixed orientations, is <.95. This statement does not concern the density of `II₁` or the two tests together.

Use the union bound on the progressions (21),(22). A fixed reduced class modulo d compatible with p≡1 (840) has relative density φ(gcd(d,840))/φ(d). Put F=840.

* For (21), count only k with (4k−1,F)=1. The weight is `φ(gcd(4k,F))/(φ(4k)φ(4k−1))`.
* For (22) take k<m, gcd(k,m)=1, q=k+m. A common factor would divide p and is impossible by size. Since q is odd and p≡1 (8), we have q≡7 (8). Modulo 4km require p≡−q, and modulo q require p²≡4k² by (22) (equivalently `(2ka)²≡1 mod q`). Put G=gcd(4km,F), J=gcd(q,F). Thus G|q+1 and J|4k²−1. The weight is

      φ(G) φ(J) 2^(ω(q)−ω(J)) / (4 φ(k) φ(m) φ(q)),                 (25)

  since at each odd prime power of q not constrained by J both signs are possible, and at constrained prime powers at most one. Also φ(4km)=4φ(k)φ(m). Here ω counts distinct prime factors.

To pass from fixed lists to the sum, in (X,2X] use Brun–Titchmarsh at k or q≤X^.1 (moduli after intersection with 1 mod F are O(X^.3)), costing at most an absolute multiple of the corresponding weights in the tail. For (21) with k>X^.1, simultaneous divisibility gives k≪√X: m+1 is a positive multiple of 4k−1 and p=4k(m−1)+1 as in §15.1. Counting integers costs O(X^.9+√X). For (22) with q>X^.1, the inequality p≥2km a gives k a≪X^.9, and q divides the nonzero integer (2ka)²−1. Thus there are at most X^(.9+o(1)) possibilities. The following absolute convergence therefore suffices by sending the finite cutoff to infinity.

**Large terms.** Use cutoff B=131072. Use

    R(u)=∏_{ℓ|u, ℓ odd prime} ℓ/(ℓ−1) ≤ 2 u^(1/32),

by keeping only primes 3,5,7,11 whose normalized factors exceed 1 (check by integer powers; `13^31<12^32` and subsequent factors decrease). For the first tail put d=4k(4k−1)≥12k²; thus `d/φ(d)=2R(d)≤4d^(1/32)`. Its sum is at most

    Σ_{k>B} 192·4 (12k²)^(−31/32) < 70·(16/15) B^(−15/16) < .002,

using φ(F)=192 and `B^(15/16)>62000`. This uses the odd-prime estimate also on the straight tail: a bound `u/φ(u)≤3u^(1/8)` alone would not have justified the earlier constant 72 on k^(−7/4).

For fixed q, bound (25) by `48·2^ω(q)/(φ(k)φ(m)φ(q))`. The sum of `1/(φ(k)φ(m))` over k<m with k+m=q is

    (2/q) Σ_{1≤k<q} R(k) R(q−k)/k  ≤ (20/3) q^(−31/32) (1+log q),

by symmetry (exactly one even factor) and `Σ_{k<q} R(k)/k ≤ (5/3)(1+log q)`. For the latter, expand the product over odd squarefree divisors and use `∏_{ℓ≥3 prime}(1+1/(ℓ(ℓ−1))) ≤ exp(1/2)<5/3`. Thus sum `640·2^ω(q) (1+log q) q^(−31/16)` over q>B, q≡7 (8). The summatory function of 2^ω on this class for x≥B is bounded by

    2 Σ_{d≤√x, d odd} (x/(8d)+1) ≤ x(log x+5)/16

by counting all divisors from the smaller end. Partial summation gives tail at most

    (640·31/256) B^(−15/16) [(t+1)(t+5)h+(2t+6)h²+2h³] < .337,
    t=log B<11.9,   h=16/15,   B^(15/16)>62000.

**Small terms.** `scripts/z120_flow_orbit.c` computes upper sums through B by rounding each term up in units of 10⁻¹². It includes extra noncoprime k,m for the mixed sum, using the same positive expression (25) whether or not it is then the correct density. Since G=8 gcd(km,105), the compatibility mask and numerator factor φ(G)φ(J) depend only on k,q mod 105 for q≡7 (8). For overflow: `ω(q)≤6`, the largest denominator is ≤4B³, and the weight numerator before scaling is ≤192·64 (even on the extra pairs, G and J have no common odd factor *when the mask passes*, since G|q+1). The rounded sum for one q is ≤`B/2 + 10^12·192·64·q/(8φ(q))` using just the denominator factor 4φ(q), so together with the preceding total <10¹² checked after every q this fits uint64. Even B terms each of size `192·10^12` would not be a sufficient bound for the straight sum; there one can instead use that every weight is ≤1. Result: 311155725829 and 266814809195 units. Thus the total is <.312+.267+.002+.337<.95. ∎

**Control at 3361 (EVIDENCE, exact single-engine check).** `scripts/z120_flow_switch.py` uses `2Dac≤p` with `D=km`, `4Dac>p`, `b=(ap+c)/(4Dac−p)` and all ordered splits D. There are 13 primitive Type I tuples in the ordering a<b, no straight or mixed match, and zero ordered `II₁` tuples by the earlier `EISEN` loop. For comparison at 7681, 31081 the `II₁` count is again zero, but both have mixed, and 7681 has straight as well. This refutes the proposed one-orbit switch **at the supplied labels**, not general ES. No other Type I template is excluded.

```
. ~/.bashrc
ulimit -v 900000
out=$(mktemp /tmp/z120_flow_orbit.XXXXXX)
timeout 20 cc -std=c17 -O3 -Wall -Wextra -Werror scripts/z120_flow_orbit.c -o "$out" && timeout 60 "$out"
timeout 30 uv run --offline --no-project python -B scripts/z120_flow_switch.py
```

## 17. R2: a canonical segment per slit, and a forced small cost **at every prescribed pair**

Here I return to §12's cost at an individual restored segment. The minimum over whole slits for degree-one detection can in fact be taken on a **single explicitly located segment per candidate**. One can force short odd routes through specified such crossings, even in a two-restoration regime, but this property holds on a power-larger set of pairs than the possible winners.

### 17.1. Exact localization (PROVED rel. §14)

For `1≤h≤√p` put `j_h=⌊p/(4h)⌋+1`. In g coordinates look at the f-B slit after A^h and the vertical through the center of the g tile after B^(−j_h):

    [p/(2h),p/(2h−1)],                x=2j_h.                         (26)

If the vertical abscissa is strictly between the two displayed shadow endpoints and h,j_h≤M, mark the **one** f segment σ_h at this intersection. The vertical at positive height lies entirely inside its g tile. Thus the marked point is not a vertex. The segment is directed from the cell with pure prefixes A^h,B^(−j_h); reach this cell by a generic geodesic, since it is in those two quadrangles and both itineraries are directed. A common slit could not occur here: it would be a g side. In particular σ_h is a first-rule deletion of §14.1; it is not also a last-rule deletion, since the g label B^(−j_h) is unchanged across it and cannot equal B^j for 0≤j≤M. Use τ for the analogous g segment, and use ρ for reversed last-rule segments.

**Localization.** Every based winding-one word admits a realization using only two removed segments of §14, both from this marked list with symmetries. To see it, in (19) choose the smaller of u,s at the initial end. Suppose it is u. Then u≤√((p+1)/3), and `e≤u+s≤2s` with strict last comparison `e<2s` by oddness. Hence

    p/(2u) < 2j_u ≤ 2s < p/(2u−1).

The first switch can be made at σ_u, after only j_u of the s initial g letters. For s smaller apply τ. At the final end use the reverse rule on the smaller of w,r. These choices can be made **simultaneously**: the two prescribed switches cut the two words in the required order. If both designate B's of f, then u≤s and w≤r. Equality of both pairs would give u=s,w=r and us=wr, hence u=w, impossible. The inequalities imply k≤m, and v=1 would give d=m=k=1 and a=b. Thus v≥2 as needed. For both on g argue by τ. For different tapes there is no conflict: j_u≤s and its terminal counterpart is within the final run. Lift the terminal prescription using the given return. Join the cell just after the first prescribed crossing to the cell just before the last by a generic geodesic (or stay in a common cell). Its reduced quadrangle itineraries are exactly the remaining substrings because the two projected words are reduced in the free groups. The same applies to the two outer legs. Thus all crossings are directed, and there is no further removed edge by §14.2.

In particular, for a test by restoring **one** segment at a time, remove only the first rule (and its τ-image), not the last rule. The unrestricted minimum is one iff some single restoration σ_h or τσ_h suffices for one. The converse is immediate and the forward direction follows by the same construction. This is not a claim that the first-only graph itself supplies an inequality below 3 at any mark.

### 17.2. Crossed pairs: few can possibly pay (PROVED)

Fix two **ordered** indices h,l≤P=⌊p^(3/16)⌋. Restore just σ_h and ρτσ_l to the two-rule graph of §14; the second is a terminal switch on g. Both are defined for all sufficiently large p, since `p/(2h−1)−p/(2h)≫p/P²`, and similarly at l. For this two-edge restoration, based winding one occurs iff

    p+4h l has a positive divisor ≡−1 mod 4L,    L=lcm(h,l).         (27)

Indeed both edges have to be used in the indicated roles (§14 and the disjointness of roles at (26)). Thus u=h,r=l in (19); write a=gcd(h,l), k=h/a, m=l/a, D=km, L=D a. Then `q=4L d−1` satisfies `q e=p+4h l`. Conversely given q, take `d=(q+1)/(4L)`, `e=(p+4h l)/q`, `b=e d−a=(p d+a)/q`. These are positive integral and give (19), with `b>p/(4L)≫P`. Thus u<s and r<w, so the two marks can be used by §17.1. Formula (27) retains the full moving divisor condition; compare `MINWIND` §5.

The number of passing pairs is at most

    p^(11/32+o(1)),                 versus P² ≍ p^(12/32).           (28)

Here is the size-sensitive turnover bound, in the spirit of Elsholtz–Tao Prop. 1.7 but with only three coordinates needed. We have `L²(ad)e ≪ p h l ≤ p P²`. Thus one of L, ad, e is O((pP²)^(1/4)). A fixed L specifies a,D then k,m up to divisor counts. A fixed ad specifies a,d and then `4D a d−1 | p d+a`, again divisor counts. A fixed e specifies `Dab=(p+e)/4`. All these parameters have polynomial size (`e≤p+4P²`, `q≤p+4P²`), proving (28).

### 17.3. Short returns in all these two-edge restorations (PROVED rel. §§2–8,10,13)

For **every** ordered pair in §17.2, at every sufficiently large prime under consideration, there are odd returns in that very restoration with the prescribed first and last switches, with

    ν ≪ p^(89/736) and ≫p^(291/736) prefix-free f words
    at one common odd winding in this range, with edge-disjoint middles.

The common winding can depend on the pair; no disjointness between different pairs is claimed. Thus even a short odd cost **through the actual selected segments**, and matching of the two ends on one short path, need not distinguish the drop to one. By (28) a proportion `1−O(p^(−1/32+o(1)))` of the tested pairs necessarily miss it.

**First arm.** Replace the parabolic-power map in §10.1 by `x=φ_h(x₀)=1/(2h−x₀)`. Use initial cylinders of x₀ at scale P²/p, and apply τ to the anchor construction, so now g has the pure run B^(−i), i nearest px/2, and f has a vertical ray to x with itinerary beginning A^h B. The vertical descent passes this first B: the slit has endpoints `1/(2h),1/(2h−1)` with both distances to x ≫1/h² by compactness of the x₀ set inside (0,1). Its geometric height at x is therefore ≫1/h², much larger than the fixed stopping heights divided by p. Also i≥j_h and 0<i≤M with room for bounded shifts, uniformly at large p.

As in §10.1 the resulting separation is ≥3/p after thinning and the number of anchors is ≫p^δ₁ with `δ₁=(5/8)δ>95/184` using §13. The replacement for bad approximation is `|b x−a|≫1/(|b|+h)`: if the left side is small (≤1/h), use the coefficient a of x₀ in the numerator and `|a|≪1+|b|/h`. Thus every compactness and no-horizontal-limit argument in §10.1 still applies since P=o(√p). The first run can be long, but costs no repeated switches. The remaining digit and run bounds give O(log p) switches. Successive convergent ratios are bounded after the first denominator 2h=o(√p), enough for the prefix thinning of §10.1 in f.

**Move the crossing.** At the first B the original ray is in the g tile B^(−i). Replace the initial path up to just after this B by a path to and across σ_h, followed by pure g steps from index j_h to i. This is possible in the lift: the two cells after the B are in the same f tile A^h B, so the geodesic between them changes only g, by the required positive number of B⁻¹ steps or none. It does not change the f or g words on the completed arm. There are no other first-rule deletions: at every subsequent f-B on the arm the g prefix is still pure with length ≤M, so any alternative pure arrival would have the same g word by its label and period p. By injectivity of the g projection on groups it would lift to the same cell upstairs, impossible as the f word has already had a B. There are no last-rule deletions on the arm either, by the opposite ranges of g labels as at (26). The bounded shifts on the pure tape are harmless. For the other arm apply ρτ to the construction for l, ending at O₋. Its pure chart is f rather than g.

**Cuts with the two sets in different charts.** Use the same weighted measure and proof of §8 with δ₁ in place of δ. For a substantial cut S it remains to justify `B≫p^δ₁` when the forward anchors are strong g labels inside S and the backward anchors strong f labels outside. In either chart if the opposite side has ≫p^δ₁ of its strong comparison labels we are done by that chart alone. Otherwise S and Sᶜ each have ≫p cells in fixed compacts, using the respective charts, as detailed next.

The strong retained sets of `MINWIND` §8.1 can each be taken to contain ≫p labels. For condition 1 count short rows as in §5. For condition 2 the centers are a fixed finite set of rational-up-to-scale lattices, each with a nonzero horizontal row. Being in a radius-ρ neighborhood implies a nonzero bounded row with vertical component O(ρ). This costs O(ρp+√p) labels by counting integral vectors scaled by √p and using the row line mod p. For condition 3 on labels passing 1 a bounded row is within O(ε₀) of one of finitely many lines, ε₀ the direction threshold there (shortest length bounded below). The same strip count applies, by covering a strip with unit squares in unscaled coordinates. Take the thresholds small in the order of `MINWIND`, after fixing the compact sizes, walk length and shifts. The comparisons and their chosen anchors meet fixed compacts in both charts, by §8.3 there. Distinct labels of one chart give distinct cells.

Consequently in the remaining case take a sufficiently large **constant** R in (13). Each side has ≫p qualifying cells and only o(p) can be strips by (11). Hence (13) gives B≫p/A≫p^δ₁. This proves the required strong bound. The total forbidden mass is O(√p log p) by §9.2, negligible because δ₁>1/2. Use the residual cut argument with all deleted edges forbidden in the middles as in §10.3. The length exponent follows from `(1−δ₁)/4 < 89/736`, absorbing the arbitrary fixed loss. Pigeonhole after prefix thinning gives the claimed multiplicity since `95/184−89/736=291/736`. ∎

### 17.4. Simultaneous restorations (PROVED rel. §17.3)

The same short-path conclusion holds for **same-tape** prescriptions σ_h,ρσ_l: take the reflected second construction without exchanging tapes. The two anchor lists are then both in the strong g comparison, in disjoint ranges B^(−i) and B^i. For h,l≤P this restoration pays exactly when there are positive v,t with

    p t=4h l v−h−l,           t|v h, v l.                           (29)

Indeed this is `EISEN` (7) for u=h,w=l, and conversely s,r>p/(4P) by (19) so the required two segments can be used. There is only one possible t, since t|h+l, h+l<4hl and t is specified mod 4hl. The number of passing ordered pairs is at most P p^o(1): e=(h+l)/t≤2P, and h,l both divide (p+e)/4. There are no diagonal hits since u=w is impossible.

This gives three stress tests within **one graph at a time**. The supply per pair does not mean disjointness between different pairs.

* At every sufficiently large p one can restore σ_h and ρσ_h for all h in one set of size P p^(−o(1)) with **no** winding-one path, while every ordered pair of these indices still has the asserted supply. Indeed (29) is a loopless undirected graph by reflection, with independence number at least P² divided by P plus twice the edge count (random ordering and keep the vertices earlier than all their neighbors). A winding-one path using those restorations would have to use a passing pair by §14. This graph respects reversal, not necessarily τ.
* Even allowing both tape choices at each end, at every sufficiently large p there are p^(1/32−o(1)) or more initial indices and ≥P/2 terminal indices admitting the analogous simultaneous restoration with no winding-one path, and the same supply at each ordered pair with arbitrary tape choices. Take the initial indices with fewest neighbors under the union of (27) and (29); by (28) a set of size at least that indicated has at most P/2 neighbors in total. Take terminal indices outside the neighbors. Here the restoration respects τ, not necessarily reversal.
* For any fixed 0<β<3/16, outside O(X^(1−β+o(1))) primes in (X,2X] one may take both index sets equal and of size ≥P−O(p^β), restoring the **full symmetry orbits**. Indeed (19) with p≤2X gives mkab≪X; summing the divisor bound for d|a+b on these quadruples gives X^(1+o(1)) words in total. Each word permits at most two initial and two terminal indices, since the first and reversed last switches use the initial and final exponents of their respective tapes. Delete all indices of all paying words from the list before restoring. This last assertion is not for a specified prime.

### 17.5. Full range and remaining question

**PROVED.** In fact (27) and (29) are exact tests throughout the full marked list of §17.1, not just ≤P. Use the same algebraic converse including `b=(p d+a)/q` in (27), without requiring b≫P. For any proposed u=h we always have `j_h≤s` by `4hs−p=e>0`. Thus the initial mark fits the tapes whenever it exists, and likewise at the other end. For the same-tape case one must still check v≥2. But v=1 gives d=m=1, s=b,r=a and e=a+b, where u=k a,w=k b. If a≥b then e≥2s and e<4u, giving j_u=s and `2j_u≥p/(2u−1)`, so the mark does not exist. Use the final mark for b≥a. This proves the equivalence by the simultaneous construction of §17.1.

**Control (EVIDENCE).** `scripts/z120_flow_centers.py` compares the ordered marked-pair sets computed by (27),(29) with the sets from the older `EISEN` tuple enumeration and all coprime splits. They agree on the 12 primes in the script. At 241 there are no same-tape hits; at 3361 the 28 marks yield four crossed and four same-tape pairs. The minimum max(h,l) is **25** there (crossed pair 5,25). Thus the power window ≤P does not suffice in general as an exact test starting already at these primes, even if all pairs are tried. This does not refute an eventual bound. This control is arithmetic, not a reconstruction of dual cells. Run `. ~/.bashrc; ulimit -v 900000; timeout 20 uv run --offline --no-project python -B scripts/z120_flow_centers.py`.

**Assessment.** For the first-only deletion of §17.1, order the candidate crossings by h. There is no longer a search over **segments along the chosen slit**: the first available g-axis center suffices. The small pair range in §§17.2–4 is not claimed to suffice for one. The full list in §17.1, including the boundary branch and a choice of tape at the two ends, does suffice if Type II exists. The strongest next test would use the order of the integer cost along the *list of first centers on different slits*. It must detect one passing neighbor under (27) or (29), not just directed accessibility, small positive odd cost, or population on both sides. §14.3's shadow test shows that even an algebraic match of projected labels can have the wrong forced order. §§15–16 explain the issue with trying to repair that using only one orbit in the other type. The original, uncut minimum and ES remain open.

## 18. R2: every small pair simultaneously, with both symmetries, at every prime

**Theorem (PROVED rel. §17).** At **each** sufficiently large p≡1 (4) there is a directed subgraph with both symmetries which keeps **all** the canonical σ_h for `h≤P=⌊p^(3/16)⌋`, together with all their images. For **every** ordered pair of these indices with arbitrary tape choices we have §17.3's short odd supply through that first and last mark, but **no** based winding-one path at all. In contrast with §17.4 this uses a **second** mask, supported on `p^(3/16+o(1))` projected slits. Some index pairs may of course pay when this second mask is lifted. The second mask depends on p but can be computed by testing the short list (30), without knowing any minimum or enumerating general Type II tuples. The first is §14's two-rule mask except for these restorations. This subgraph need not retain the terminal incidences in §14 part 1.

### 18.1. A list of incompatible second exponents

Choose a preferred second run length `n_h≥2` at each h≤P. We can make all of them ≤R=p^o(1) while disallowing every **crossed** payment at exactly the preferred lengths: no pair as in (19) with `u=h, r=l, v=n_h, t=n_l`. Here and below R is unrelated to the dyadic scales of the cut proof. Indeed, necessarily

    hv=l t,      q=4hv−1=4l t−1,       q w=p t+h,        q s=p v+l.    (30)

For fixed h,v there is at most one partner l,t since `l|hv` and `l≡−p v mod q` with `1≤l≤hv<q`. This matching of options is symmetric. A self-match requires `q|p+4h²` by (27). Take `R=3+max_{h≤P} τ₀(p+4h²)`, with τ₀ the divisor function. Keep any two options v in [2,R] per h avoiding that divisibility. On the indices h, join options satisfying (30) with integral w,s, giving a loopless multigraph of maximum degree two, one edge at most per option. Orient each cycle consistently (including a double edge) and each path toward one end. At each vertex choose the outgoing option if any, otherwise an unused one. No matched pair is chosen.

### 18.2. The second mask

Remove the **whole** projected f-B exit after `A^h B^(n_h)` for all h≤P and all its symmetry images. This enforces `v≤n_h` in every surviving winding-one return starting at σ_h. If it also ends with an f switch at ρσ_l, this is impossible: `s=vw/t≤RP` whereas `s>p/(4P)`. Thus only the crossed case remains, with `v≤n_h,t≤n_l`. At least one inequality is strict by §18.1. By exchanging and reversing as necessary, assume `v<n_h` and the marks are σ_h, ρτσ_l.

For each choice satisfying these bounds and (30) with integral w,s, consider the two events

* the **first** f-A step after `A^h B^v`;
* the **last** g-B⁻¹ step of the initial `B^(−s)`.

Remove the segment of whichever event occurs **earlier**, for all possible interleavings through these marks. Formally one may simply remove the following in lifted cells, projecting down and including all symmetry images:

    f-A   from (A^h B^v, B^(−J)),       j_h≤J<s;
    g-B⁻¹ from (A^h B^i, B^(−(s−1))),   1≤i≤v.                      (31)

Only actual dual edges count. Here `s−j_h≫p/(P² R)` by (30), so the second event is after the prescribed first B. Similarly `w−j_l≫p/(P² R)`. The first family lies on one f slit for h,v. The second lies on the reversed exchanged f-A slit after `A^l B^t`, since `B^(−s) A^(−t) B^(−l)` is the complete g word. More explicitly, (30) gives `p t=4hv w−h−w, v w=t s, v h=t l`; hence these words give a based pair by `EISEN` (7), whether or not a particular interleaving is possible. Its final lift identifies the reversed prefix in the second family. The support thus has size O(PR) slits, and any winding-one path has been blocked. It matters that in (31) we do **not** indiscriminately remove the whole slits.

### 18.3. All the prescribed arms still work

For the forward f mark σ_h, prescribe the first two exponents by using

    x=φ_h(φ_{n_h}(x₀)),       i₀ nearest p x/2,

in §17.3. Use cylinders for x₀ at scale `(P R)²/p`. Their count is still `≫p^δ₂` for some fixed `δ₂>95/184`, since R=p^o(1) and the pressure inequality is strict. The derivative is ≍`(h n_h)^(−2)` on the compact x₀ set. Also `|b x−a|≫1/(|b|+h n_h)` for b nonzero. To check this put `D=4h n_h−1−2h x₀` so `x=(2n_h−x₀)/D`. For `|b x−a|≤1/(h n_h)`, the numerator of the linear form after multiplication by D has x₀ coefficient `2ha−b=b/D+O(1)`; apply bad approximation or the nonzero constant case. Thus all compactness and separation estimates still work, since even after two digits the denominator is `p^(3/16+o(1))` or smaller and the remaining ratios are bounded. The ray actually passes the first f-A after these B's: its two slit endpoints are the images of 0,1 by this two-digit map, both at distance ≫`(h n_h)^(−2)` from x, giving more than enough height. Again move just the **first** B to σ_h, then go by pure g steps from j_h to i₀ and continue along the original f ray. In particular at the indicated f-A the pure g index is i₀, before any bounded shifts.

The key separation is that for `q_z=4h z−1` and `l≤P` the quantity `(p z+l)/q_z`, when integral, satisfies

    i₀ < (p z+l)/q_z − 2       if 1≤z<n_h,
    i₀ > (p z+l)/q_z + 2       if z=n_h.                            (32)

Indeed `p x/2=p y/(4h y−1)` with `y=n_h−x₀/2`. This function decreases with derivative of absolute value `p/(4h y−1)²`, and y is separated from both adjacent integers. The margin ≫`p/(P R)²` absorbs rounding, the l term and any bounded shifts. In particular the pure g run stays positive and ≤M after reaching j_h. As before all arms have O(log p) switches.

**Projected checks on the variable tape.** For any f exit along the original variable ray, the primitive bottom row (c,d) of its prefix satisfies `|c|+|d|≪√p+P R` by the §10.2 argument with this new approximation bound. For an A exit use denominators `|d|,|c+d|` of the images of 0 and 1; for B use `|c|,|d−c|` as before. All are nonzero in the indicated pairs; the slit contains x in its shadow and reaches the stopping height. The changed interleaving leaves this projection unchanged. Thus a projected match against any masked row of size O(PR) implies equality of rational row lines. For a direct exit after `A^a B^b` (a,b positive) this would require that exact prefix: equal primitive bottom rows up to sign give equality up to left multiplication by a power of B projectively, and both words begin with A in the free group. For the reflected reverse there can be no match at all. Indeed the reversed B exit has row `(-2a,1−4a(b+1))`, of ratio in (0,1); the reversed A exit has `(8ab−2a−2,1−4ab)`, of ratio less than −1. Neither is an initial or positive-prefix ratio (§10.2).

Consequently the whole B deletions never hit a variable arm, since the next letter at `A^h B^(n_h)` is A. Nor can they hit a pure arm (only A after tape exchange). For (31) fix an indicated choice h,l,v,t; call the forward f-variable arms F and the forward g-variable arms G, with their reversed arms ρF,ρG. These refer to **all** indices, not just h,l. It suffices to check these four families against (31) as written, since the set of arms is closed under the symmetries.

* First line of (31): F and ρF are impossible by the projected checks and `v<n_h`. G would require a pure f index `−w mod p` at the exit by (30), impossible since `0<w≤(p+1)/3` by (19) and pure indices are ≤M. For ρG reverse the edge. In the lift based at the final cell the f prefix now has length w−1, and the g prefix in absolute runs is `[l,t,s−J]`, with all three entries positive. Any candidate G arm there has this **exact** lifted g word: its pure f prefix has the same length by the f label and period p, so determines the lift by injectivity of f on groups. Such a G arm must start at l, and at its f step with this g prefix is already past its first g-A⁻¹ run. A pure f step after that run is possible only during the final bounded shifts, at index ≥i₀ for l. In fact t must equal n_l by the displayed three runs, so (32) at l with z=t gives i₀>w. This is impossible.
* Second line of (31): F has pure g index s−1 there, so again its full lifted f prefix must be `A^h B^i`, forcing initial mark h. But its pure index stays below s−1 by (32) with z=v. The reversed pure-g family ρF is impossible by opposite ranges of the g index (s−1>0). For G the projected exit is the reflected reverse of the A exit after the two runs l,t (in exchanged coordinates), impossible by the row check. For ρG reverse the edge. A G arm there must have the exact g prefix with runs l,t before the next g-B⁻¹, by the variable row check, so t=n_l. Its pure f index is i₀ for l at this event. On the reversed payment the corresponding f prefix is `A^w B^(v−i)` by reversal of the remaining f tape. Equality of the lifted g words fixes the lift by injectivity of g. Hence `i=v` and `i₀=w`, contradicting (32).

This completes the avoidance checks. The extra mask costs O(PR) in w mass by §9.1. With §14's mask still forbidden in the middles, the proof of §17.3 applies unchanged at δ₂. This proves the theorem. ∎

**Record-scale variant.** Restrict P throughout §18 to `⌊p^λ⌋` with a sufficiently small fixed λ>0. The strict pressure margin then gives `δ₂>19/23`, so the same proof gives the **record exponents 1/23 and 18/23** for the supplies at every prescribed pair in that smaller range. Here the prefix-free tape is the variable one on the first arm. The extra deletions in the argument are essential to the scope: §18 does not say that the corresponding ordered pairs fail (27) and (29) in the full graph. The exact question remains the simultaneous detection in §17.5, or a switch not requiring §15's label match.
