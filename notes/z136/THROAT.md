# THROAT — count the launches before asking for a second root

## §0

Result: At one prescribed prime, **all** doubled words on X, S and Y up to any fixed polynomial label bound together number `p^{o(1)}`. This includes p-weighted, p-free and p-squared words, without any orbit restriction. The same bound holds separately for **all cap-one packets of polynomial height**, even without restricting the number of root primes. The count in §1 works over all numerators together.

Label: **CONDITIONAL** on the rational-point truncated Vojta inequality (V) below. Uses the argument of Xiyu Hu, Hexagon 2612.02171v1 §§3–6, adapted here, not just his stated Egyptian-fraction bound; also resolution and spreading out in algebraic geometry, BDPP duality, the standard dimension bound for maps from a curve, and elementary inputs as below. The geometric lemmas §§2–3 do not require (V). Internal only; ineffective, no priority claim.

Scope: Upper bounds in bounded logarithmic height, **not** existence, bounded total count at unrestricted height, payment from a launch, a bound on the least launch, or ES. No average over the input. All powers of a *common* set of pole primes are allowed up to the height cutoff.

Review: none.

Triage: RECORD (conditional upper side for relaxations, repository comparison only).

STATUS delta: If accepted after review, append to §1B's conditional upper side: “Also CONDITIONAL on rational truncated Vojta, adapting Hu's method: at any fixed polynomial height, positive rational triples with integral pair products, or with two slots and the triple product integral, together cost `n^{o(1)}` over all numerators at n (`notes/z136/THROAT.md` §§1–4); includes all polynomial-height cap-one packets and all polynomial-label doubled words at primes.”

**Actual exit.** For `p≡1 (8)` prime, `R>0`, `R≡3 (4)`, take `(X,Z)` equal to

    X face: ((p+R)/4, p(p+R)/4),    S: (p(R+1)/4, p(R+1)/4),
    Y:      (p(pR+1)/4, (pR+1)/4).

Use `R<p` on X and S. Write `B(u/v)=uv` in positive lowest terms. Then `4/p−1/X=R/Z` in lowest terms, and one `w≡−1 mod R` with **`B(w)|Z`** pays:

    (X, Y, W) = (X, Z(1+w)/R, Z(1+1/w)/R).                        (1)

A doubled word only asks for `B(w)|Z²`. In particular `U+pV≡0 (R), (U,V)=1, UV|(Z/p)²` on X or S gives the word `U/(pV)`. A single rational root `r²≡−M`, `B(r)B(M)|Z`, gives `w=r²/M`. As in [ALLOY](../z135/ALLOY.md) §1, a second root s with `B(r)B(s)B(M)|Z` and `r≡±s` globally gives payment by `r/s` for minus and `rs/M` for plus. The conditional bound applies *before* getting that second root. It does not exclude a single in-range launch, even an already paid one, at every p.

## 1. Two enlargements of the integral count

**Theorem (conditional on V).** Fix `A,B₀>0`, `H≥2`, and a set S of rational primes with `∑_{l∈S}log l ≤ B₀ log H`. Use positive rational `x,y,z` of multiplicative heights at most `H^A` with

    1/x + 1/y + 1/z = 1.

There are `≪_{A,B₀,ε} H^ε` such triples for every `ε>0`, uniformly in S, subject to **either** of these hypotheses:

* M: `xy,xz,yz` are S-integers;
* L: `x,y,xyz` are S-integers.

Here an S-integer is integral **outside** S. The inputs M and L allow small numbers of integral slots in different ways. Use (V) precisely in the form [FIBRE §2](../z108/FIBRE.md): for any smooth projective geometrically integral variety over ℚ with reduced SNC divisor D, big line bundle L₀ and positive rational α, off a proper closed subset containing D,

    h_{K+D}(Q) ≤ N⁽¹⁾(D,Q) + α h_{L₀}(Q) + O(1)                   (V)

at rational points. Count each good prime meeting the model boundary once with weight log l. See [VOJTAINV §4](../z116/VOJTAINV.md) for the status of the external input. No claim to audit the Lean statement match or Hu's paper; [HU](../z108/HU.md) and [FIBRE](../z108/FIBRE.md) are the internal reference audits of Hu, not reviews of this extension.

**Applications.** At any integer `n≥2`, count all tuples `(m,X,Y,W)` with `m≥1` integral, `X,Y,W` positive rational of height `≤n^A`, `m/n=1/X+1/Y+1/W`. Each of the following counts is `≪_{A,ε} n^ε`:

1. `XY,XW,YW` integral;
2. `X,Y,XYW` integral;
3. `X` integral and (1) with `R/Z=m/n−1/X` reduced positive, `w≡−1 mod R`, `B(w)|Z²` (here (1) denotes the formula for Y and W alone).

Indeed `m≤3n^{A+1}`. Scale `(x,y,z)=(m/n)·(X,Y,W)`; in 1,2 take S the primes of n. The possible m at a fixed scaled point divide `n²xy` in 1 and `nx` in 2, positive integers of polynomial size, so multiplicity is subpower by the ordinary divisor bound. In 3, for `w=u/v`, `G=(u+v)/R` is integral. Then `Y=ZG/v, W=ZG/u` have product integral, reduced denominators dividing Z, and `Z|nX`. Thus M applies, and m divides `nx`. The ordered point determines w by (1). In particular all polynomially bounded R in the table give polynomial heights by `uv≤Z²`; for any one w there are only divisor-many single roots within the budget (`B(r)|Z`, `M=r²/w`). Here and throughout the cap-one application, a fixed permutation factor is immaterial.

For cap one at `m=4`, `W=Z₁/r²` reduced with r odd squarefree prime to n and `r|Y`, and `X,Y` integral, one also has `r|X`: at each prime dividing r, the negative valuation of `1/Y` must be matched by `1/X`. Hence `XYW` integral. This goes beyond [REFINE §2](../z108/REFINE.md) in the allowed denominator, but **not** in the allowed height: there `r²|gcd(X,Y)` would suffice with *no* height bound. In item 2 only polynomial height of X and Y is needed as long as m is polynomially bounded, since W is determined. For the cap-one claim here m is fixed. Unrestricted height must not be silently inserted into these arguments; compare the growing rational packets of [CAP_TO_ZERO §3](../z84/CAP_TO_ZERO.md) with root dividing both slots but without its squarefreeness, and the unbounded weighted supply of [HSUPPLY §8](../z113/HSUPPLY.md).

## 2. Two affine surfaces and their polynomial curves

Map the normalized row to one of the following surfaces; the coordinates have logarithmic heights `O_A(log H)` and are S-integral in the corresponding case:

    M:  (a,b,c)=(yz,xz,xy),     (a+b+c)²=abc;
    L:  (x,y,P),   P=xyz−xy−x−y,    (x+y)²=P(xy−x−y).               (2)

Both maps are injective on positive rows. For M use `a/(a+b+c)=1/x` and cyclically. For L, `F=xy−x−y>0`, `z=xy/F`, and `x²y²/F=xy+x+y+(x+y)²/F`. The Markoff coordinates are those of [CAP_TO_ES §1](../z82/CAP_TO_ES.md). L relates to the polynomial descent in [CAP_TO_ZERO §3](../z84/CAP_TO_ZERO.md); here no condition on the leading signs of a polynomial over a complex or finite field is available.

On M allow Vieta flips in any variable, e.g. `c↦ab−2(a+b)−c` with product of the two roots `(a+b)²`. On L keep P fixed and flip x or y, e.g. `x↦(P−2)y−P−x` with product `y(y+P)`. Call the following loci special, including their inverse images under **all finite words** of flips:

    M: a coordinate is 0 or 4;
    L: x or y is 0 or 1, or P is 0 or 4.

Every row in (2) avoids all special loci. In M the whole positive part is preserved by each flip, and `a=(a+b+c)²/(bc)>4` there, likewise b,c. In L the inequalities `x,y>1`, `F>0`, `P>4` persist: the new x is positive by the product, the equation gives positive F, and `(x+y)²≥4xy`.

**Polynomial-curve lemma.** Over an algebraically closed field of characteristic different from 2 every nonconstant polynomial curve on either surface is special. If its projective image in the usual `ℙ³` has degree ≤D, already a word of length `≤3D` makes it special in the displayed coordinates.

* M: assume no zero coordinate, order degrees `i≤j≤k`. If `k>j` then `k=i+j` by the equation; the mate of the last coordinate has degree at most `2j−k<k` or is zero. Descend. If `k=j>0` then `i=0`. With constant first coordinate a different from 0,4 the residual conic is a translated nondegenerate binary quadratic equal to a nonzero constant: the quadratic part is `b²+(2−a)bc+c²`, centre `b=c=2a/(a−4)`, value of the full equation (left minus right) there `a³/(a−4)`. Its two linear factors after translation would both have to be constant, impossible.
* L: if y is constant other than 0 or 1 and x nonconstant, a root of `(y−1)x−y` does not annihilate `x+y`, impossible. If both x,y are constant, varying P needs `x=y=0`. If P is constant other than 0 or 4, use the same conic as in M **with constant term removed**: `x²+(2−P)xy+y²+P(x+y)=0`, centre `x=y=P/(P−4)`, value `P²/(P−4)`. Otherwise for `i=deg y≤j=deg x`, `i>0`, `k=deg P>0`, one has `i+j+k≤2j` and hence `j>i`. The mate of x has degree at most `i+max(i,k)−j<j` or is zero. Descend.

These are polynomial automorphisms; the curve cannot become constant. Each basic special locus is a union of affine lines or parabolas isomorphic to `𝔸¹`, as is immediate by taking the sum and difference in the two free variables at 4, and by substitution at 0 or 1. Thus the image closure of a nonconstant curve as above in affine space is itself isomorphic to `𝔸¹`. Parametrize it by that isomorphism. The maximum degree of the coordinate polynomials is the projective degree of the image (intersect with a general affine hyperplane, or homogenize with this maximum degree: no base point at infinity, degree one onto the image). Reapply the strict sum-of-degrees descent to this parametrization. This proves the word bound, including in positive characteristic.
