# RAMIFY — the complex angular clock on the actual paired cone

## §0

Result: On every complete paired-directed geodesic (f crossings positive, g crossings negative in the original orientation; EISEN §8), the modular unit J turns strictly forwards at every point. Such trajectories never encounter ramification. R2: cardinal ray hits on internal segments occur exactly at same-sign A/B switches in the other tape, permitting exact-grade splices of different trajectories via a directed connection of the marks, even anywhere within a polar half-plane (§5).

Label: PROVED rel. [EISEN](../z114/EISEN.md) §§5,6,8,10, classical theta transformations and product, harmonic maximum principle, and elementary hyperbolic geometry. §5 uses [CURL](CURL.md) §1 (`b59c1d8ad`) for the polar angle definition and straight shear interpolation only, not its strict-advance or period results.

Scope: Geometric structure of the existing relaxation. Pointwise positive derivative on complete geodesics (irrational ends), not monotonicity on all directed polygonal paths and not a supply of fixed points. No ES or eventual ES claim.

Review: cross-model [Opus at `eebff35cd`](../../data/z123/xreview/REVIEW_RAMIFY_OPUS.md), ACCEPT-WITH-FIXES (N1–5 addressed). §§0–2.1 line by line with independent float64 spot checks, including negative controls; EISEN conventions checked, not Thms 5.1 and 8.1 independently, nor MINWIND §6. R2: cross-model [Opus C](../../data/z123/xreview/REVIEW_RAMIFY_OPUSC.md), ACCEPT-WITH-FIXES at `47521c663` (§§3–4) and `ed5cbcfde` (§5), R1 and C1–7 addressed. Checked §§3–5 line by line, THREE §12 / LOAN §1 net exits and CURL §1’s angle and interpolation; §§1–2 and EISEN taken as inputs. Numerical replay sampled internal f segments at 5, 13 and 29, not g segments, cusp ends, long lifted paths or 4545.

Triage: NULL

STATUS delta: none

| Screen | Check |
|---|---|
| F1 odd squares | The angular sign is local and does **not** exclude squares. The one-turn target changes the theta square-root sheet by EISEN (5), impossible at odd square levels. |
| F2 numerator 8 | Two width-two tapes give 4. Nothing forces the ET multiplier even, as would be needed for 8-Type-II at 241; 131 is outside the prime class. |
| F3 composites | Local positivity is not a prime test. The uniform source of odd trajectories below invokes the prime-level connected overlay in EISEN §8 (two cusps above each color, common slits forming two trees). At 4545 EISEN §9 gives an odd trajectory but no Type II. Thus the local splice argument rules out a directed `H_j` or §5 half-plane join of such marks there: it would give actual paired words of degree one, decoded algebraically by EISEN §6. This is a deduction, not an overlay computation. |
| F4 restricted | No ★ (`FRONTIER.md` §2.1) or `II₁` (ET multiplier one; `STATUS.md` §1F) restriction on the geodesic or the angular section. At 3361 an `II₁` conclusion would be false; a one-turn fixed point is sought without Fricke symmetry. |

## 1. The single-tape estimate

Let `Q` be the open ideal quadrangle with vertices `0,1,∞,−1`. Use the slits and orientation in EISEN §8: positive words in `A=[[1,0],[2,1]]`, `B=[[1,−2],[0,1]]`. In Q the A entrance is the semicircle on `(−1,0)`, the A exit the semicircle on `(0,1)`, the B entrance the vertical at 1 and the B exit the vertical at −1. Put

    u(z) = log(√y |θ₃(z)|²),       z=x+iy.

This is invariant under `Γ(2)`, `S:z↦−1/z` and `ρ:z↦−conj z`. In particular it is invariant under reflection in each side of Q: for example reflection in the right vertical is translation by 2 after ρ, and S exchanges the verticals with the lower sides. On slits the gradient is tangent. For an oriented tangent v at z write `R v` for rotation by **−π/2**, not a group generator. We will prove

> **Single-tape lemma.** Along any complete geodesic with irrational ends all of whose slit crossings are positive, `du(R v)>0` for its forward tangent, everywhere including the crossings. For all negative crossings the sign is reversed. Only the entrance and exit of the current tile are needed.

### 1.1. Three derivative signs

On the vertical `x=1`, u is strictly increasing with positive y-derivative, by the Jacobi product `θ₃(1+iy)=∏_{k≥1}(1−q^{2k})(1−q^{2k−1})²`, `q=exp(−πy)`. On `x=0` the y-derivative is positive for `y>1`. To check this, under weights proportional to `exp(−πy n²)` on the integers, let `E(y)` be the expectation of `n²`. Then

    y u_y(iy)=1/2−2πy E(y),        E′=−π Var(n²) ≤ −π E(1−E).

By S symmetry `E(1)=1/(4π)`. For `y≥1`, `E(y)≤1/(4π)`, so `(yE)′ ≤ E(1−πy(1−E))<0`.

On the whole right half of Q,

    u_x(z)<0.                                                     (1)

Indeed `u_x` is harmonic since `u−(log y)/2` is harmonic. On the vertical edges `x=0,1` the derivative is zero. On the arc from 0 to 1 in order of increasing x, S takes the arc to `−1+i√((1−x)/x)`, so u decreases strictly and the gradient is tangent, giving a strictly negative x-derivative. At infinity `u_x→0`. At 0 use S and `u(z)=(log Im(Sz))/2+O(exp(−π Im(Sz)))`, giving `u_x=−x/|z|²+o(1)`. To treat 1 put

    t=a+ib=1/(1−z),         U(t)=u(1−1/t)=log(√b |θ₂(t)|²).

The formula follows by translation and S. As z tends to 1 in Q on the right, `0≤a≤1` and `b→∞` (the vertical and round sides there go to vertical lines). Thus

    U(t) = (log b)/2 + log 4 − πb/2 + O(exp(−2πb)).

Here and in the preceding expansion the first derivatives of the error **in the transformed chart** have the same bound, by the convergent theta series. Since `dt/dz=t²`, we have `u_x=2ab(1/(2b)−π/2)+o(1)` there. These cusp estimates give `limsup u_x≤0` at all ends (at 0 also the real part of Sz stays bounded). Truncation and the strong maximum principle prove (1).

The second chamber estimate is

    U_a(t)<0     for 0<a<1/2,    b²>a(1−a).                       (2)

This is exactly the image of `0<x<1, |z|>1`. Again `U_a` is harmonic. It is zero on the two verticals, by reflection at `a=0` and period one for the absolute value of `θ₂`; together these give `a↦1−a`, fixing `a=1/2`. The circular boundary is the image of `z=iy`, `y>1`, with `a=1/(1+y²)`. As a increases there, U strictly decreases by the imaginary-axis derivative; reflection in that axis gives tangency of the gradient to the transformed circle. Thus `U_a<0` there. At infinity `U_a→0`; at `t→0` in the chamber `z=1−1/t` tends to infinity with bounded real part and `Im z=b/|t|²`, so `U_a=−a/|t|²+o(1)` as before. This proves (2) by the same principle.

### 1.2. The tangent cone

Work in a translated copy of Q, brought to Q by its `Γ(2)` chart. For an interior point use S if necessary to arrange `|z|≥1`; S preserves the sign convention and exchanges A and B. The geodesic cannot run A to A in this part of Q since both ideal ends would lie strictly in `(−1,1)`. In each other case it is a leftward semicircle:

| entrance and exit | past and future ideal ends |
|---|---|
| B, B | `(1,∞)`, `(−∞,−1)` |
| B, A | `(1,∞)`, `(0,1)` |
| A, B | `(−1,0)`, `(−∞,−1)` |

These open intervals follow from crossing the two respective sides and irrationality of the ends. For center c on the real axis we may take `v=(−y,x−c)`; we want

    (x−c) u_x + y u_y > 0.                                        (3)

By reflection ρ **and reversing the geodesic**, it suffices to treat `x≥0`: both operations flip the normal convention, so together preserve (3) and positive travel. At `x=0` the only case in the table is B,B, and `y>1` strictly since the ends are outside `[-1,1]` on opposite sides. Use the imaginary-axis derivative.

For `x>0` the past endpoint exceeds 1, so

    c > c₁ := (1−|z|²)/(2(1−x)).

Indeed 1 lies strictly between the two endpoints, i.e. `(1−c)²<(x−c)²+y²`. The expression on the left of (3) is strictly increasing with c by (1). At `c=c₁` the leftward geodesic **starts at 1**, hence its t-image is vertical downwards. Its right normal points left. By conformality (2) gives the desired sign for this limiting tangent if `|z|>1`, and at `|z|=1` gives zero by `a=1/2`. Strictness for the actual c follows in both cases. Finally at a positive crossing itself use a chart with that side vertical and travel leftwards (apply S for a lower side); the right normal has positive vertical component, `u_x=0`, `u_y>0`. This proves the single-tape lemma. ∎

## 2. A nonsingular angular section, independent of one-turn supply

Let `p≡1 (4)` be prime, `D:z↦pz`, `Θ=Γ(2)∩Γ₀(p)` modulo signs, `Y=Θ\ℍ`,

    J(z) = (θ₃(z)/θ₃(pz))²,       h=log(|J|/√p)=u(z)−u(Dz).

Use the **original** tapes: a paired-directed geodesic has f crossings positive and g crossings negative. Simultaneous crossings count on both tapes. Consider complete geodesics with irrational ends. Then

    d arg J(v) = dh(R v) = du_z(R v) − du_{Dz}(R D_*v) > 0.       (4)

Here the first equality is Cauchy–Riemann and the two terms after subtraction are separately strictly positive by §1. In particular **not one critical point of J in Y can lie on any such geodesic**. The test is local: at a critical point the f and g cones of through-geodesic directions specified by the two entrances/exits are disjoint, even if the point is available for a bent path. This says nothing against splicing non-geodesic contours at a critical point. It is a pointwise geodesic refinement of EISEN §10's nonnegative circuit winding. Both §1 and (4) are local and work also with any odd n in place of p; primality enters the EISEN §8 supply below.

### 2.1. Base and monodromy

On all paired-directed unit tangent vectors as above over `J∈ℝ_{>0}`, define a partial return map by following the geodesic until the lifted argument has increased by `2π`. It is defined whenever that increment is reached; no recurrence of an arbitrary infinite word is assumed. The section downstairs uses the **vector**, not just the value or the point. In particular the endpoint has not been required to have the initial modulus. By (4) there are no intervening positive-real hits or critical points, and the crossing is transverse. The square root `θ₃(z)/θ₃(pz)` changes its branch relative to the positive real square root at each step. This map can therefore also be used from the positive to the negative sheet on the χ cover (EISEN (5)).

For the base take the image of the imaginary segment `0→∞` with tangents pointing right (positive horizontal component). It lies in O, the base cell `Q∩D⁻¹Q` modulo Θ of EISEN §10, and `J(iy)>0`. The segment embeds by simple transitivity on oriented omitted edges (EISEN §8). The section has a fixed vector on this base iff Type II holds. Moreover a nonempty paired-positive based element of winding r supplies a vector returning after r steps (not necessarily first returning then).

To see the latter, let γ be its f matrix. It has a strictly positive representative by the even-continuant formula in EISEN §6; the four entries are strictly positive since both letters of the nonnegative shear alphabet occur. It is hyperbolic with negative repelling and positive attracting irrational endpoint (fixed-point quadratic and the positive eigenvector). Its axis crosses the imaginary line rightwards. The axis from this crossing to its γ-translate has exactly the two prescribed reduced crossing itineraries by the tile trees of EISEN §§8,10: a geodesic cannot cross a slit twice, and both endpoints are interior to the indicated tiles. Repeat periodically in both directions. No common slit can occur since the directions would conflict. By EISEN §5 the total change of argument is `2πr`. Thus (4) realizes the r successive hits. In particular EISEN §8 supplies such a **periodic odd trajectory** at each prime under discussion without a Type II premise.

Conversely a base fixed vector lifts to a segment on the axis of its closing deck transformation, with endpoints in O and its translate. Its paired crossings give the actual directed based return after locally resolving any simultaneous transverse crossings; the degree is one by the section rule. The signs, forced ends and decoder are exactly EISEN §§6,8. The argument does not infer a base visit from an arbitrary fixed vector elsewhere (cf. [MINWIND](../z115/MINWIND.md) §6).

**Gap at this pin.** A periodic vector of odd period need not be fixed. The sign of (4) does not say that the paired-directed invariant set fills a connected interval of the section, nor that an arbitrary branch of `J⁻¹` through the base stays in this set. Neither a fixed vector nor a shortening is deduced here.

## 3. Where the four angular rays cross the actual graph

The next results let us cut **different** trajectories, with different moduli `|J|`, and join across quarter-turn rays. Everything remains in the undeleted overlay. A *cardinal* value means `J⁴>0`, i.e. `J²` real. A segment is *internal* if both ends are transverse crossings of private slits. All crossings and segments here are on the primal graph, with both tapes still in the original coordinates.

A **switch** here means that the other tape reads two consecutive letters of different types **and equal sign**: `AB`, `BA`, `A⁻¹B⁻¹` or `B⁻¹A⁻¹`. Equivalently, the segment cuts off a color-1 corner of the other quadrangle: both crossed sides lie in the same x half-plane of that chart.

**Switch rule.** A cardinal point on an open private slit is never a critical point of J, and the argument is transverse along that slit. It cannot be at a crossing vertex. On each **internal** segment there is precisely one such point at a switch and none otherwise. In particular an A/B change **with a sign change** gives no cardinal point. At a switch the sign of the ray and its transverse direction are elementary chart tests below. In particular no numerical inverse of the theta function, or connectivity assumption on its level sets, is needed for these steps.

### 3.1. A local flat coordinate

Write `T=θ₃²` and `F(z)=∫ᵢᶻ T(ζ)² dζ`. We need only `F′=T²`. In particular

    F(Sz)=−F(z),    F(z+2)=F(z)+2,    F(ρz)=−conj F(z).

These follow from the theta transformations (`T(Sz)=−iz T(z)`) and the constant Fourier term at infinity. Thus `Re F` is 0 on the imaginary axis and is ±1 on the two sides of Q in the right and left half-planes, respectively. A slit maps to a vertical line with nonvanishing derivative. Under `Γ(2)` the coordinate changes by real translations only. For the two projections the derivative ratio is exactly

    dF(pz) / dF(z) = p/J(z)².                                      (5)

We need the strict sign

    du(R (i/F′(z))) < 0      in Q at x>0.                          (6)

The sign at `x<0` is positive by ρ. Here `i/F′` is the tangent whose flat image is vertical up. To verify (6), let `κ=arg T` on Q with value 0 on the imaginary line. On the right half of Q,

    0<κ<π/2−arg z,        and     κ<π/4    if |z|≥1.              (7)

Indeed κ is zero on the verticals at 0 and 1 (the log can be continued there from high in the cusp). It equals `π/2−arg z` on the round side by S and the identity `κ(z)+κ(1/conj z)=π/2−arg z`, which holds by evaluating on the imaginary axis. At the ends ∞ and 0, κ tends to zero by the cusp expansions or the same identity. Near 1 with t as in §1.1,

    T(z)=−it θ₂(t)²,     κ=arg t−π/2+πa/2+o(1).

There is no multiple of `2π` by continuity from `x=1` (`a=0`). Thus the lower bound in (7) follows by the harmonic maximum principle, and the first upper bound follows by the identity. On the unit arc κ is `(π/2−arg z)/2`; in the upper chamber `|z|>1` we have `a<1/2` near 1. Apply the same principle there to get the last bound.

In that chamber and on the unit arc `u_y>0`: §1.2's estimate at `c=c₁≤0`, with (1), gives `x u_x+y u_y≥0`. Since `R(i/F′)=1/F′`, (1) and `0<2κ<π/2` now prove (6). Inversion by S flips the flat tangent and exchanges the half-planes, proving the rest of (6).

### 3.2. The switching test and sign

Read an f slit as a geodesic in the other, g, chart, say w. At a cardinal point (5) puts its flat g tangent vertical too. It cannot lie on a g slit: the two geodesics would be tangent, hence coincide. Nor can it lie on the omitted diagonal of the g tile: the imaginary line also has vertical flat image, but an omitted edge and a slit cannot coincide by the endpoint colors mod 2. Thus (6) applies. Along the f slit the f contribution to (4) vanishes by reflection; the g contribution is nonzero by (6). This proves the claimed transversality. On the common slits themselves there is no ramification either: straighten both to verticals, taking the color 1 end to 1. Their heights have ratio p or `1/p` by the local degrees and the common-edge rule. The derivative of `u(1+iy)` with respect to `log y` is strictly decreasing by the product in §1.1 (each nonconstant term is a positive multiple of `t/(exp t−1)`, `t=πk y`). So h has nonzero derivative along them.

Along any geodesic arc in the g tile put `X=Re F(w)`. At a stationary point of X off the imaginary axis the zero of the derivative is simple: the angular velocity of the flat tangent is

    d arg(F′(w) v) = 2 du(R v)                                     (8)

where the equality is of rates along the geodesic with tangent v. Indeed `d arg v=−dx/y` along a geodesic in its own chart, and Cauchy–Riemann supplies the other term. Formula (6) therefore makes every such stationary point a **minimum** on the right, a **maximum** on the left, regardless of travel direction. At the imaginary axis an arc crossing it has nonzero X derivative of the crossing sign, since `F′` there is positive real.

An internal f segment in Q of the g chart has endpoints on two distinct sides. If those sides have opposite x signs, it crosses the imaginary axis once, and there is no stationary point: for instance travelling left to right its derivative is positive at the axis, whereas on the left only maxima are possible and on the right only minima. If the sides have equal x signs it stays in that half-plane and X has equal values at its ends. There is exactly one stationary point by Rolle and the strict extremum rule. The sides on the right are the B entrance and A exit; on the left they are the A entrance and B exit. These are precisely the same-sign switches in either traversal direction. Stationarity is equivalent to (5) being real. These arguments apply also to g segments by exchanging the charts.

There are simple **exact signs**. In the intersecting f and g quadrangle charts `z,w=M z`, let `M=Y⁻¹ D X=[a,b;c,d]`, `D=diag(p,1)` and `X,Y` the chart changes in the prescribed diagonal-1-mod-4 lifts. Then

    J(Xz)=(cz+d) T(z)/T(w).                                       (9)

Indeed `T(Xz)=(c_X z+d_X)T(z)` by the two generators and the automorphy factors multiply. To read a switch in the interior of an f slit, make it vertical by S on **both** if necessary, changing M to `S M S⁻¹` (the same formula follows by direct substitution). Follow the f arrow downwards. If g goes from a vertical to a round side, `J²>0`; if from round to vertical, `J²<0`. Indeed the vertical flat g tangent at the extremum points down in the former case and up in the latter: in a right-half switch travelling from the right vertical, the physical real velocity is negative and `arg T∈(0,π/2)`, so at a flat vertical tangent only **down** is possible. By reflection the same holds on the left, and reversing covers the other order. Since `T(z)>0` here and `Re T(w)>0` by (7), the sign of a real J is `sgn(c Re z+d)`, of an imaginary J `sgn(c)` for its imaginary part. For g slits exchange charts (`p M⁻¹`, `p/J`). In the exchanged test travel downwards toward color 1, **against** the reversed g arrow. With `c′` the lower-left entry after exchange and any straightening, the imaginary-case rule gives `sgn Im(p/J)=sgn c′`, hence `sgn Im J=−sgn c′`; for real values J and `p/J` have the same sign.

Finally for either primal arrow, moving along the cardinal ray **towards smaller |J|** crosses the dual edge forwards iff the opposite tape reads the primal segment with the *wrong* sign for the paired cone. Here travel follows the actual primal arrow on either tape, and the two letters have one common sign by the switch rule. Indeed for primal tangent v, the rightward component of `−∇h` has sign `−d arg J(v)`. In (4) only the opposite chart contributes, and §1's local sign applies to this switch. Although these geodesics have rational ends, neither end can be a vertex of the opposite tile: it would prevent crossing the corresponding side transversely or put the end outside the required open interval. Only the open endpoint intervals were used in §1. This last orientation is for actually following a radial arc. In §4 we will instead allow bending inside a cell.

## 4. Joining different arcs without a period error

**Cell bound.** The range of a continuous argument of J on any one open overlay cell, including its finite sides and crossings, is contained in an open interval of length `2π`.

Here are the details. For a real row `(l,k)` with `|l|≠|k|`, the argument of `(lz+k)T(z)` lies strictly within `π/2` of the cardinal direction of the dominant term (`i sgn l` for the first, `sgn k` for the second). Indeed on Q

    |Re(zT)| ≤ Re T,      |Im T| ≤ Im(zT),     Re T, Im(zT)>0.

On the right use `Re(zT)/Re T=x−y tan κ∈[0,x]` by (7); the second bound follows by S (the ratios interchange up to sign). Reflection and continuity give the rest, including the sides. Choose a real row R for which both R and RM are nonties. Equation (9) writes J as the ratio of these expressions at rows RM in z and R in w. Subtract the two half-circle bounds. The cells lift to convex intersections, so this is an argument branch throughout. ∎

For `j=1,2,3` use the following graph `H_j`. Keep the actual dual vertices whose closed cells contain a finite point with J on `i^j ℝ_{>0}`. Keep the actual dual edges whose primal segment meets this ray, with the original dual direction. By §3 these are **open** meetings, not merely closure contacts at crossing vertices. One can use just the internal segments in the sufficient test below; use §3’s same-sign switch criterion and then its ray sign test. Cells can have several portions of a ray. One must not cut across a common side.

**Angular splice.** Take arms on two independently chosen complete paired-directed geodesics from the O transversal of §2.1 to marks `P₁,P₂` at lifted arguments `jπ/2` and `(4−j)π/2`, respectively. Only the specified lifted arguments matter, not a first-hit property; the odd axes supplied by EISEN §8 suffice for inputs. Reflect the second arm by ρ and reverse traversal; its initial point now also has phase `i^j`. The two marked cells for joining are those of `P₁` and **`ρP₂`**, not `P₁` and `P₂`. If a mark is on a side, either incident cell may be used, counting that physical crossing on the arm if necessary. Then:

* A directed path in `H_j` from the first marked cell to the second gives Type II.
* Even an undirected path in `H_j` gives a **signed** O-walk of winding one, with only the backwards edges of the joining path as loans. The net O-exit condition for [THREE](../z122/THREE.md) §12 or [LOAN](../z122/LOAN.md) §1 must still be checked in their applications. In particular it holds if the joining path avoids O. There is no assumption that the first and second marks came from the same words or at the same modulus.

For the proof connect actual phase points within each successive cell, crossing the indicated segments at their marked points. The resulting walk may have varying argument within the cells, but the **net** change in each is zero by the cell bound. This also covers marks on sides by approaching them from the designated interiors: at a starting mark the prefix may end just before the crossing or have just made it, and likewise at a terminal mark. Resolve coincidences of crossings by tiny local homotopies. Close inside O on the imaginary line. Reflection with reverse traversal preserves the crossing directions and angular increments. Thus the total increment is exactly `2π`, not just `0 mod 2π`, and all edge occurrences are physical. A forward result pays by EISEN §§6,8. For the signed result this is independent construction of the target given the angular connection; any use of THREE or LOAN would require aligning the actual reversed edges, not just their projected slits. ∎

**No global join yet.** The section supplies both sets of marks, not a path between them at the desired cost. In particular having a common **argument** does not imply belonging to one cell or even one component. The following ray may cross dual edges backwards, as §3.2 shows. A test to try at an odd path is to reach the second mark by a signed connection whose only reversed stretch lies in one actual half of the path in THREE §12; that would be a descent or a payment, not a consequence of merely counting branch points.

## 5. Widening a ray to a whole polar half-plane

Use the polar angle `θ(M)=arg(a+d+i(c−b))` of [CURL](CURL.md) §1 (`b59c1d8ad`), interpolated by individual shears across edges. We have the following **coherent** estimates. Lift θ and the argument of J along the same joint path, starting both at zero on the imaginary segment in O (`M=D`). At a chart change interpolate the shear with the physical point held fixed:

    |θ(M) − arg J| < π,    and  < π/2 at every cardinal hit.        (10)

They hold at all finite points of a cell including the sides. In particular the §4 splice remains exact with **any path of the original graph in the open polar half-plane**

    Re( i^(−j) (a+d+i(c−b)) ) > 0.                                 (11)

One need not stay on cells, let alone edges, hit by the ray. For `j=2` this means just negative trace. As in §4 a directed passage pays, a signed passage gives a signed target. The two arms are independently supplied; neither the connection nor the financing of any backwards steps is proved here.

**Proof.** Identify the real row `(l,k)` with the complex number `k+i l`. Right multiplication by M acts in these coordinates by `L_M=[d,b;c,a]`, whose polar angle is θ. Write `P_z` for the real matrix of `(l,k)↦(lz+k)T(z)` in the same convention. Its diagonal entries `Re T` and `Im(zT)` are positive, and each dominates the off-diagonal entry **in its row** in absolute value, strictly in the interiors and at least one strictly on a finite side, by §4. Equation (9) gives

    P_z L_M = J P_w,                                                (12)

where J acts by complex scalar multiplication. This persists through a side change by a shear. For example, on changing `z=G z′` to `z′`, `M′=M G`, we have `L_{M′}=L_G L_M`, `P_{z′}=P_z L_G⁻¹`. Interpolate G linearly from the identity. Its inverse also interpolates linearly, so the corresponding frame interpolates linearly too, preserving row dominance, positivity and at least one strict inequality. The other chart is identical with the inverse change on the right of `L_M`. This interpolates the **chart change** at a fixed point, not the physical path inside a cell.

In complex coordinates a real matrix acts by `ξ↦α ξ+β conj ξ`. With positive determinant, `|β|<|α|`; α of `L_M` is `(a+d+i(c−b))/2`. Write `α_z,β_z` for the frame coefficients. For a frame as above `|arg α_z|<π/4` by row dominance (modulus of the difference of the off-diagonals less than the trace). The linear coefficient of `P_z⁻¹ J P_w` is

    (conj(α_z) J α_w − β_z conj(J) conj(β_w))/det P_z.

The second summand is strictly smaller in absolute value than the first. Thus its effect on the argument is strictly less than `π/2`, giving the first inequality of (10) modulo `2π`. By continuity through the interpolation it holds on the actual lifts as claimed.

At a cardinal hit write `J=|J| C` for a signed quarter-rotation. Then `C⁻¹ L_M=|J| (C⁻¹ P_z C)⁻¹ P_w`. The conjugated frame has the same row dominance properties. The product on the right has positive trace: in the adjugate product the two positive diagonal products dominate the corresponding off-diagonal products by row dominance, at least one strictly. This gives the second inequality of (10). Finally a §4 joining path in (11) has polar lift in `((j−1)π/2,(j+1)π/2)` throughout, by the straight shear interpolation and (10) at the first mark. At the second mark (10) forces exactly the intended argument, not a different lift. This proves the widened splice. ∎
