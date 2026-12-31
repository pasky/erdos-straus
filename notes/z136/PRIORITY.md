# PRIORITY — external comparisons and a second route to the rational-triple bound

## §0

Result: The rational-triple count follows from Barreto–Price’s **uniform affine concentration** corollary by checking two cubics. This needs only their **empty-boundary** height input, not a new fibre-power argument. It is not a literal instance of Hu’s rational-row theorem.

Label: **CONDITIONAL** in §1 on [Barreto–Price, Hexagon 2612.02325v1](https://hexagonmath.org/pdf/2612.02325v1), Corollary 1.4 over ℚ (including their unrefereed deduction from their hypothesis (V)); otherwise Assessment. The threshold checks use ordinary adjunction, blowups and the curve genus formula. No audit of their proof or of any Lean statement match.

Scope: Bounded-height upper counts, not positive lower bounds, unrestricted heights, or ES. Comparisons are a bounded public-source screen on 2026-12-31 UTC; no novelty or public-priority assertion.

Review: none.

Triage: DATA (comparison); §1 alternate conditional input to THROAT.

STATUS delta: none separately. If promoting THROAT, credit the Barreto–Price route as well as the adaptation of Hu and keep both conditional.

## 1. A direct concentration corollary for both surfaces

**Precise input.** K. Barreto and L. Price (BP), [record](https://hexagonmath.org/2612.02325v1), [PDF](https://hexagonmath.org/pdf/2612.02325v1), posted Dec 15, 2026. Their (V), pp. 1–2, is `h_K ≤ η h_L + O(1)` off a proper closed subset on every smooth projective geometrically integral variety over ℚ, for big L and rational `η>0`. In particular **no divisor or truncated counting term** occurs in this hypothesis. They say the affine result uses only `η=1`. Their paper attributes the work to AI; use Cor. 1.4 **as stated**, not as a verified consequence here. Do not confuse their (V) with [THROAT](THROAT.md)’s (V).

Cor. 1.4, pp. 2–3 (also Prop. 3.2 and deduction on p. 8): if `V ⊂ 𝔸^s_ℚ` is closed of degree at most D and `A₀ ⊂ V(ℚ) ∩ ℤ^s`, then

    #{u∈A₀ : ‖u‖∞ ≤ P} ≪_{s,D,ε} P^{b+ε}     (P≥2, ε>0)

provided `b≥0` bounds `a⁺_log(Y)` for **every** geometrically integral closed subvariety `Y ⊂ V` over ℚ with `A₀ ∩ Y_sm ≠ ∅`. This includes V itself when applicable. Uniformity in V (even the coefficient heights) and the restriction to strata meeting the subset matter. By (1.2) and Lemma 2.2, for positive-dimensional Y the threshold is the infimum of `t≥0` with `K_R+B+tH₀` pseudo-effective on a resolution of its projective closure, `H₀` the pullback of a hyperplane and B the **reduced** inverse image of infinity, SNC. Points have threshold zero. We use `s=D=3`, `b=0`, not their anisotropic-leading-form Theorem 1.2.

**Deduction.** Fix `A,B₀>0`, `H≥2`, and one common set S of primes with `∑_{ℓ∈S}log ℓ ≤ B₀ log H`. The number of ordered positive rational triples `(x,y,z)` of individual multiplicative heights `≤H^A` satisfying

    1/x + 1/y + 1/z = 1,

with either all of `xy,xz,yz` or all of `x,y,xyz` integral outside S, is `≪_{A,B₀,ε} H^ε` for every `ε>0`. Here and below compare THROAT §§1–2 at `a3a0aa944`: we use its maps and elementary curve descent, included here to make the alternative deduction independently checkable.

Map to the following affine cubic in the indicated case:

    M:  (a,b,c)=(yz,xz,xy),                   (a+b+c)²=abc;
    L:  (x,y,P₀),  P₀=xyz−xy−x−y,             (x+y)²=P₀(xy−x−y).

Indeed `xyz=xy+xz+yz` and `z=xy/(xy−x−y)`. Both maps are injective: in M, `x=(a+b+c)/a` and cyclically. The images are S-integral. The lcm q of their three reduced denominators divides the product of the original three denominators, so `q≤H^{3A}`. After multiplying the three image coordinates by q they are integers of absolute value `≤4H^{3A}` (use the same product as common denominator before cancellation). For any fixed `0<σ<1` the number of possible q is at most

    H^{3Aσ} ∏_{ℓ∈S}(1−ℓ^{−σ})⁻¹ = H^{3Aσ+o(1)},

since `#S ≪_{B₀} log H` and the log of the product is `O_{B₀,σ}((log H)^{1−σ})` by comparison with consecutive integers. Thus the number is `H^{o(1)}`. For each q use BP on the **dilated cubic** and the subset of dilated images with this q. Dilation extends to a projective automorphism over ℚ preserving infinity and the hyperplane class, so all thresholds and smooth-point tests are those of the original cubic. The checks below give `b=0`. Taking σ and BP’s exponent sufficiently small proves the claim, uniformly even when S varies with H. No single common multiple of every possible denominator is taken.

### 1.1. Surface threshold

Both projective cubic closures have isolated singularities as described below, in particular are geometrically integral: distinct components would meet in at least a curve, and a repeated component would be singular generically. Write w for the homogenizing variable. By adjunction on the cubic the canonical class is minus a hyperplane. Each point blowup used below has centre of multiplicity two on a hypersurface in a smooth threefold; it is crepant on the surface, since the ambient canonical divisor gains twice the exceptional divisor and the strict transform loses twice that divisor. The calculations can all be made in characteristic zero. We need the hyperplane `w=0` to pull back to a **reduced SNC** divisor; affine exceptional curves are not boundary components.

* M: `w(a+b+c)²=abc`. At infinity the boundary is a triangle and the surface is smooth, by the nonzero derivative in w at the vertices and the derivative in the vanishing coordinate along each open edge. At the vertices the two lines are transverse, e.g. on `a=1`, `w=bc/(1+b+c)²`. In the affine part the gradients require `bc=ac=ab=2(a+b+c)`; with no zero coordinate this forces equality of the coordinates, incompatible with both equation and gradients, and otherwise only the origin occurs. Completing the square gives

      u²=ab(ab−4a−4b),    u=2c+2(a+b)−ab.

  Blow up the origin. On the a-chart `b=av, u=at` the equation is `t²=a v(av−4−4v)`. On the exceptional line `a=t=0` the only singularities have `v=0,−1`; each is a node since these are simple roots of `v(−4−4v)`. The b-chart adds the third node in the missing direction; these two charts cover the exceptional set. Blowing up each ordinary double point once resolves it (smooth projectivized tangent conic). No change at infinity.
* L: `w(x+y)²+P₀(w(x+y)−xy)=0`. In the affine chart the `P₀` derivative and the equation force `xy=x+y=0`, then the other derivatives force `P₀=0`. Put `s=x+y`, `t=s−xy=(1−x)s+x²` and `v=t−2x²+(1−x)²P₀`. These give local coordinates `x,t,v` near the origin. Multiplying the equation by `(1−x)²` gives `x⁴+tv=0`. Blow up the origin: the x-chart has one ordinary double point (`x²+(t/x)(v/x)=0`), the other two charts are smooth. Blow up that node once more.

  At infinity the triangle is smooth on its open edges and transverse on the smooth surface at the x and y vertices as for M (the w derivative is nonzero there). At the `P₀=1` vertex the surface has an ordinary double point with quadratic part `w(x+y)−xy`. Blow it up once. The exceptional conic occurs with multiplicity one in the pullback of `w=0`: the initial linear form w does not vanish identically on the conic. It cuts it in two distinct simple points `xy=0`, so the strict transforms of the two lines are separated and transverse to the conic. This gives exactly the reduced SNC boundary, not just a divisor with the same support.

Thus on these resolutions `K_R+B ∼ 0` for each surface, and the surface thresholds are zero.

### 1.2. Curve thresholds

BP Lemma 2.3 gives `a⁺_log(Y)=max(0,(2−2g−h)/deg Y)` on curves, g the genus and h the number of geometric points over infinity. A positive threshold requires genus zero and one such point: over ℂ the affine curve is the image of a polynomial map from `𝔸¹`, by the normalization. We exclude **every** nonconstant such map through even one image point.

* M: the point has all coordinates positive, hence each `>4` by `(a+b+c)²>4bc` and permutations. Any coordinate flip, e.g. `c↦ab−2(a+b)−c`, preserves positivity by the root product `(a+b)²`. Order the polynomial degrees `i≤j≤k`. If `k>j` then `k=i+j`, and flipping the highest coordinate reduces its degree to at most `2j−k` by the root product. Degree descent must end, since each flip is an automorphism and the image point rules out zero entries. If `k=j>0`, the equation gives `i=0`. Fixing that constant `a>4` gives a conic in b,c with quadratic part `b²+(2−a)bc+c²`. At its centre `b=c=2a/(a−4)` the left side minus right side is `a³/(a−4)≠0`. The translated quadratic part is a product of two independent linear forms over ℂ, forced to be constant along a polynomial map since the product is a nonzero constant. Impossible.
* L: `x,y>1`, `xy−x−y>0`, `P₀>4` at the point, the last by `(x+y)²≥4xy`. Flipping x to `(P₀−2)y−P₀−x` preserves the inequalities: the root product `y(y+P₀)` gives a positive mate, and the equation forces the new `xy−x−y>0`, hence `x>1`. Similarly for y. If y is constant and x nonconstant, at a root of `(y−1)x−y` the sum `x+y=y²/(y−1)` cannot vanish. If both are constant, so is `P₀`. If only `P₀` is constant, the same translated-conic test as in M applies, with quadratic part `x²+(2−P₀)xy+y²`, centre `x=y=P₀/(P₀−4)`, and central value `P₀²/(P₀−4)`. Otherwise order `i=deg y≤j=deg x`, `k=deg P₀`, all positive. Then `i+j+k≤2j` so `j>i` and `k≤j−i`. Flipping x gives degree at most `i+max(i,k)−j<j`. The descent cannot terminate nontrivially.

This completes all BP tests, including curves contained in moving algebraic exceptional sets. No positive-characteristic classification or power-of-family resolution is required **after assuming BP**.

### 1.3. All numerators and comparison with Hu

For `n≥2`, count all `(m,X,Y,Z)` together with positive integral m, positive rational slots of height `≤n^A`, `m/n=1/X+1/Y+1/Z`, and either `XY,XZ,YZ` or `X,Y,XYZ` integral outside primes dividing n. Then `m≤3n^{A+1}`. Normalize by `(x,y,z)=(m/n)·(X,Y,Z)` and use §1 with `H=n`, a larger fixed A and `S={ℓ:ℓ|n}`. For a fixed normalized triple the part of m coprime to n divides the reduced numerator of `n²xy` or `nx`, respectively, of polynomial size, so has `n^{o(1)}` choices by the divisor bound. Its S-part has `n^{o(1)}` choices by the same Rankin estimate as q. Thus the total is `≪_{A,ε} n^ε`. The doubled-word and cap-one decoders are in THROAT §§0–1, not asserted by BP.

X. Hu, [Hexagon 2612.02171v1](https://hexagonmath.org/2612.02171v1), [PDF](https://hexagonmath.org/pdf/2612.02171v1), posted Dec 15, 2026, remains at v1 in the [catalog](https://hexagonmath.org/api/v1/works/2612.02171). AI statement p. 4: primarily AI-generated, only partially understood and not fully independently verified by the contributor. Thm 1.1 and (1.3) concern **integer** slots, fixed length k, all numerators; Thm 2.2 already counts bounded-height, nondegenerate rational rows of either sign with varying S of the same weight, but requires **every coordinate** integral outside S. The new tests do not imply this; e.g. for S empty `(x,y,z)=(4,4,2)` is integral but replacing the row by `(4,12,3/2)` gives both M and L without slot integrality. Prop. 3.2 is for powers of Hu’s reciprocal locus with the boundary of its **slot poles**; replacing that by the poles of products needs justification. THROAT gives a separate adaptation of Hu §§3–6 under rational **truncated** Vojta. The BP route is a corollary with geometric checks, not a priority claim for the counting method. It reaches length three here, not Hu’s arbitrary k. See also [z108 HU](../z108/HU.md) and [FIBRE](../z108/FIBRE.md) for the earlier conditional audits.
