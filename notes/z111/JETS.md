# Rank-one Chabauty without a transversality assumption

> **Erratum (z113):** the finite p-primary Sha clause now holds rel. Lean-checked openai/math 386 (unrefereed); rank exactly one and the CHAB §1 prime/embedding data remain (`notes/z113/LIT.md` §3 row 3).

## 0. Result

Result: In every U-model, for a fixed smooth projective curve of genus `g≥2` with a rational base point, if its ordinary Jacobian has rank exactly one and finite p-primary Sha for a fixed prime p of good reduction of the Jacobian satisfying the embedding conditions of CHAB §1, each p-adic specialization fibre has **at most three** fraction-field points. In particular there are only finitely many fraction-field points, in the external sense. No assumption that the local intersection is transverse or that its points are rational.
Label: PROVED rel. z111 `FREY.md` §§1–3, `CHAB.md` §§1–3 (pin below) and the ordinary inputs below, internal; no priority claim.
Scope: A relative statement under explicit ordinary hypotheses. Neither all curves nor even equality with the set of rational points is claimed. No decision on ES or on IE₁ provability of ES.
Review: cross-model, `data/z111/xreview/REVIEW_JETS.md` and `data/z111/xreview/REVIEW_JETS2.md` (coverage per report).
Triage: METHOD-CX / BARRIER-SCOPED (logic: fixed-curve tests)
STATUS delta: none; merge with constant abelian descent.

**Inputs.** Use U, Wilmers least search with parameters in IE₁ and conservation for `∀E₁` as in z83 `IE1_DECIDER.md` §§4,10. Use `CHAB.md` §§1–3 (initial pin `50522587f610dd5beac4501ca584c3b22010e6e7`, scope clarifications at `a13ad8822fb5305e77537680db23fb71020cde0b`), including its ordinary inputs and `FREY.md` §§1–3. In particular assume p and the projective embedding as there, choosing the symmetric bundle normally generated, and use the good abelian model there. We also use the theorem of the square/cube, classical Jacobian and canonical map theory, smooth local parameters, the characteristic-zero formal group logarithm and ordinary p-adic analysis. Paper proof. No infinite power series will be evaluated in the nonstandard ring.

| Screen (`FRONTIER.md` §4 and `data/z58/screens/`) | Application |
|---|---|
| F1 odd squares | Not a positivity or sign claim. |
| F2 numerator 8 | No solution law for any numerator. |
| F3 composite zeros | The prime p is fixed and ordinary, not the input to ES. |
| F4 restricted zeros | No inference from or to a divisor menu. |

## 1. A finite jet rank bound

Write `R,K,V,I,A,A_j,t,H` as in CHAB: signed ring, fraction field, localization at p, kernel of ordinary p-adic specialization on V, abelian variety, local congruence subgroups, g parameters and projective height. We first need just the hypotheses of CHAB and `dim W=1`. Thus for every sufficiently deep nonzero global point the leading direction **mod p** is on one fixed line. Indeed CHAB §3 proves this for points specializing to zero and the ordinary logarithm gives it for the other sufficiently small points in Ω. By CHAB §2, for any fixed depth j we can globally divide points of sufficiently great fixed depth by p with the quotient of depth at least j. Depth at least j means `Q_p∈A_j`, or equivalently `t(Q)∈p^j V^g` for points reducing to zero; locally the parameters generate the ideal of the zero section.

Take the logarithm in t-coordinates through degree **four**, multiplied by a fixed positive ordinary integer clearing denominators; denote this vector polynomial by F. It has linear term a nonzero scalar times t. This scalar need not be a p-unit; in V we use additivity, not invertibility of the linear term. For vectors in `hV^g` with `0≠h∈pV`, evaluated on points reducing to zero, F is additive modulo `h^5 V^g`. This means the value on the sum is congruent to the sum of the values. Indeed it is an identity of fourth jets over ℚ and hence over `ℤ_(p)` after clearing the logarithm coefficients: the truncated parameter algebras at the identity are free, and the formal group law is integral. Evaluation of the error uses only membership in the fifth power of the ideal of the zero section (the pair of zero sections for addition), valid locally at the reduction point. The same applies to multiplication by any fixed integer.

For a nonzero point X reducing to zero let a be a pivot of `t(X)` (a component generating the ideal of its entries in V); define b for Y likewise. Fix **one** two-row minor of the g-by-two array `F(t(X)),F(t(Y))`, writing it `Δ(X,Y)`. For all sufficiently deep nonzero X,Y we claim

```
                  Δ(X,Y) ∈ a b h³ V,     hV=aV+bV.                   (1)
```

This statement uses the full localized ideals, not just ordinary congruences. In particular it compares points of arbitrarily disparate depths. For `g=1` there are no such minors.

### 1.1 Bounded changes of the pair

Fix `j≥2` and take a sufficiently large ordinary threshold s for p-division to depth j, for leading directions mod p and for excluding any nonzero ordinary points of a specified bounded height (chosen below). All input points will have depth at least s. For a point D of depth at least j with nonzero `[p]D`, the parameter ideal of `[p]D` is **exactly p times** that of D, by CHAB (3) and `j≥2`. Thus if a sum lies in `p h V^g` in parameters then its chosen p-th root has parameters in `hV^g`; if the sum is zero choose zero as root.

We use the height bounds

```
      H([p]D) ≥ H(D)^{p²}/C,       H(X+[c]Y) H(X−[c]Y) ≤ C H(X)² H(Y)^{2c²}
```

for `0≤c≤p/2`, with a common ordinary C. The first is FREY §3. For the second, the Segre coordinates of the two outputs are sections of the external product of the second and `2c²`-th powers of the symmetric line bundle, by the square identity and `[c]^*`. Normal generation gives bihomogeneous forms of those degrees over ℚ. Clear ordinary denominators. The Segre row on primitive outputs is primitive, so the scalar relating it to the integral evaluated forms is in R and has absolute value at least one. This yields the estimate, including the trivial case `c=0`.

For odd p either sign has height `≤C B^{2+2c²}` when both inputs have height ≤B, since the other height is ≥1. Here `2+2c²<p²`. For `p=2,c=1` use the smaller sign, of height `≤C B²`; either sign has the same reduction in the linear calculation mod 2. Thus in either case the resulting p-th root stays within B for B larger than an ordinary threshold. Also the single division `Y=[p]D` strictly decreases height when Y exceeds an ordinary threshold. Choose s so any nonzero point of depth at least s exceeds these thresholds: there are only finitely many ordinary points below them and nonordinary points cannot be of bounded height.

### 1.2 The two least searches

Work first in IE₁. Suppose (1) fails, interchanging X,Y so `b∈aV`. Hold X fixed and take a Y of least height violating (1) with `b∈aV`. If `b∈p aV`, write `Y=[p]D` as above. With `b′` the pivot of D we have `bV=p b′V` and `b′∈aV`. The jet identity gives

```
          Δ(X,Y) − p Δ(X,D) ∈ a (b′)^5 V ⊆ a b a³ V
```

because `(b′)^4∈p a³ V`. Hence D is another violation of smaller height. We may therefore start with a violating pair of **equal parameter ideals** `hV=aV=bV`.

Fix this h and the maximum B of the two heights. Among all points U,Z of height ≤B with parameters in `hV^g` and reducing to zero, minimize the p-part of the minor truncated at `h^5` as detailed below. Its ideal is strictly larger than `h^5 V` since the starting pair violates (1); in particular both points are nonzero. We can choose one column, say Z after a swap, and a signed integer c with `|c|≤p/2` so that

```
                      t(Z)+c t(U) ∈ p h V^g.
```

Indeed after dividing by h the reductions are both on the same line or zero. If either is zero choose that as Z with `c=0`; otherwise cancel the two vectors over `𝔽_p`, using either sign for `p=2`. The group law has the same congruence since `h²∈p hV`. Take `Z+[c]U=[p]D` using §1.1. The new column D has height ≤B and parameters still in `hV^g`. But

```
                    p Δ(U,D) ≡ Δ(U,Z)  mod h⁵ V,                    (2)
```

by jet additivity, so the new minor has strictly smaller p-part, impossible.

**Search and transfer details.** Fractions of fixed polynomial size are represented by numerator and nonzero denominator. Membership `x/y∈V` is tested by dividing x,y by their positive gcd and requiring the new denominator prime to p. This and its negation have bounded open certificates (division, a bounded Bézout row and an ordinary residue). Ideal comparisons, pivot choices and violation in the first search are thus bounded existential with the height cap of an initial example, as are the point and height tests of CHAB §3. No valuation predicate is assumed.

For the second search write `h=h₁/h₀` with `p∤h₀`. For `|h₁|^5` take a **largest positive divisor prime to p**, by `LE₁` on its complement in this bound. The complementary factor m has no divisor >1 prime to p. Thus `mV=h⁵V`. Every divisor of m not divisible by p is 1. Present each minor as `N/T` with `p∤T`, directly by the affine coordinates. Minimize the positive integer `gcd(m,N)` in the fixed box with m as parameter. This is again a bounded existential search with polynomial witness bounds. Since the initial gcd is a proper divisor of m, so is the minimum d. Its ideal in V equals the minor ideal (it is not `mV`, as `m/d>1` is divisible by p). Congruence (2) forces the next gcd to have ideal `(d/p)V`. Indeed `dV⊆pV`, so `p|d` in R since `pV∩R=pR`, and `d/p` is itself a positive divisor of m. Two positive divisors of m generating the same ideal of V coincide: after dividing out their gcd the coprime cofactors are both prime to p, hence 1. Thus the next gcd equals `d/p`, a contradiction. This argument also works at prime powers exceeding every ordinary p-power.

The conclusion (1), with reduction and depth tests, is a fixed `∀E₁` assertion: give open input certificates for all guards, then the membership test just described, with fixed polynomial bounds on all rows, products, quotients and remainders. Transfer it to U by z83 §10 with the signed coding there. The auxiliary m and the maximal-divisor assertion themselves are not transferred.

## 2. A curve, including its ramification points

Take X a smooth projective geometrically integral curve of genus at least two with an ordinary rational basepoint, embedded in its Jacobian A via that point. Assume rank one and finite p-primary Sha as in §0. The conditions of CHAB hold: the logarithm of a non-torsion generator is nonzero, and W is a line. There are finitely many candidates in `X(ℚ_p)∩Ω` by the ordinary Chabauty argument: Ω is a compact subgroup with one-dimensional Lie algebra. A nonzero invariant differential annihilating W restricts to a nonzero regular differential on X by the Jacobian property. Its local primitives are constant along Ω locally (use the logarithm); infinitely many intersections would give an accumulation point, hence an identically constant primitive on a curve disk, impossible. Every global point specializes to one of these candidates by CHAB §2.

Fix a candidate a with points above it. Work now in `O=V_I`, a valuation ring of residue characteristic zero with residue field contained in `ℚ_p`. Its maximal ideal consists of those elements reducing to zero at this specialization. Use congruences in O, so every nonzero ordinary rational number is a unit. If Q,R are two distinct points above a, write `L(Q−R)` for F on the parameter vector of the difference in A. In O this has the same coordinate ideal as that parameter vector, by its invertible linear part. By (1), **projective directions** of any two such logarithmic secants agree modulo the cube of the sum of their parameter ideals: divide the minors by the two pivots and extend scalars to O. In particular ratios with a common unit pivot after normalization agree to that precision.

Here are the jet details for using this possibly very non-Archimedean statement. Centre a relative smooth parameter on the curve at one of the points above a, called P. Work over O near the common reduction, using a local function u vanishing at P with nonzero differential in the residue field (choose an affine coordinate and subtract its value at P). For all points above a write `u_i` for these values. The difference `u_i−u_j` generates the diagonal ideal evaluated at this pair: the map to the line is étale here, or use smoothness and Nakayama for the diagonal. It is nonzero for distinct points. The vector `L(P_i−P_j)` has this same ideal, since its first derivative on the diagonal is that of the immersion times a unit. Choose one coordinate as pivot, having unit derivative, and fix any other coordinate.

In the one-variable jet of the map `P_i↦L(P_i−P)` through degree three, use its pivot as a reparametrization t (take the cubic Taylor polynomial of that pivot in u, with unit linear term). Differences of t and u generate the same ideal on the points. Write the other coordinate in this jet as

```
                         A₁ t + B₁ t² + C₁ t³.
```

For any two distinct points in this disk, the ratio of other to pivot in `L(P_i−P_j)` is

```
          A₁ + B₁(t_i+t_j) + C₁(t_i²+t_i t_j+t_j²)
                               mod (t_i,t_j)³ O.                    (3)
```

Indeed jet additivity identifies the two-variable cubic jet with the difference of the one-variable jets. Both the actual expressions and the polynomial differences vanish on the diagonal. **Before evaluation**, divide the errors by `t_i−t_j` in the local ring of the pair: the quotients vanish through degree two, since the difference has order one in the two formal parameters and the associated graded along the pair of sections is polynomial over O. In detail, in the local ring of the pair at the common reduction, let J cut out the section `(P,P)`. Its associated graded is `O[U₁,U₂]` by smoothness and the étale coordinates. If the quotient were outside `J³`, its first nonzero homogeneous piece in degrees 0,1,2 would remain nonzero on multiplication by `U₁−U₂`, contradicting the original error in `J⁴`. No assertion about separation of the full completion is needed. Thus the error after division belongs to `(t_i,t_j)^3`, even for two points much closer to each other than to the centre. The pivot after division is 1 to this precision. These statements about local ideals use only finite Taylor orders and denominators invertible at the common reduction.

For any three distinct points comprising the centre (parameter zero) and points with parameters x,y, put `dO=xO+yO`. Compare (3) on two sides of the triangle **sharing the vertex opposite a longest side**, i.e. the difference between the two nonshared parameters generates `dO`. The sum of the two secant ideals is then also `dO`. Their ratios agree modulo `d³` by (1). Subtracting (3) and cancelling that longest difference gives

```
                           B₁+C₁(x+y) ∈ d² O.                       (4)
```

If the canonical map of the curve is immersive at a, some choice of other coordinate gives `B₁` a unit, ruling out three points. Indeed the derivative of the logarithmic Abel map has projective class the canonical map, by pullback of invariant differentials. If it is not immersive, the curve is hyperelliptic and a is a ramification point of its double cover; the canonical map has local degree two there (double cover followed by the rational normal embedding). Thus for some other coordinate `C₁` is a unit, since the derivative ratio in the pivot parameter is `A₁+2B₁t+3C₁t²` through degree two. These checks occur over the residue field, in characteristic zero.

Finally suppose four points occur. Take a pair with largest difference ideal among the four in a common étale coordinate. Centre at one of the **remaining** points, and let x denote the parameter of the other remaining point; let y,z be those of the selected pair. Recentring and the pivot change preserve all the difference ideals. Apply (4) to `(0,x,y)` and `(0,x,z)`; both right sides lie in `(y−z)² O`. Subtraction gives `C₁(y−z)∈(y−z)² O`, impossible for a unit `C₁`. This proves the claimed bound of three, and two away from canonical ramification. Separately, at transverse candidates CHAB §4 gives at most one.

**Limits.** The conclusion concerns external cardinality for fixed data; it does not identify the finite set with `X(ℚ)`. Nothing here realizes a nonstandard iteration of the logarithm, nor is the ordinary p-adic candidate set alone enough to count points in its fibres. The two least searches, especially division of the deeper column before the minor argument, are essential to this proof.
