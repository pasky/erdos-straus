# RAMIFY — the complex angular clock on the actual paired cone

## §0

Result: On every complete paired-directed geodesic (f crossings positive, g crossings negative in the original orientation; EISEN §8), the modular unit J turns strictly forwards at every point. Such trajectories never encounter ramification, and can be cut at exact angular turns even when no Type II return is assumed.

Label: PROVED rel. [EISEN](../z114/EISEN.md) §§5,6,8,10, classical theta transformations and product, harmonic maximum principle, and elementary hyperbolic geometry.

Scope: Geometric structure of the existing relaxation. Pointwise positive derivative on complete geodesics (irrational ends), not monotonicity on all directed polygonal paths and not a supply of fixed points. No ES or eventual ES claim.

Review: cross-model [Opus at `eebff35cd`](../../data/z123/xreview/REVIEW_RAMIFY_OPUS.md), ACCEPT-WITH-FIXES (N1–5 addressed). §§0–2.1 line by line with independent float64 spot checks, including negative controls; EISEN conventions checked, not Thms 5.1 and 8.1 independently, nor MINWIND §6.

Triage: NULL

STATUS delta: none

| Screen | Check |
|---|---|
| F1 odd squares | The angular sign is local and does **not** exclude squares. The one-turn target changes the theta square-root sheet by EISEN (5), impossible at odd square levels. |
| F2 numerator 8 | Two width-two tapes give 4. Nothing forces the ET multiplier even, as would be needed for 8-Type-II at 241; 131 is outside the prime class. |
| F3 composites | Local positivity is not a prime test. The uniform source of odd trajectories below invokes the prime-level connected overlay in EISEN §8 (two cusps above each color, common slits forming two trees). An individual odd trajectory, e.g. at 4545 by EISEN §9, does not imply a turn. |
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
