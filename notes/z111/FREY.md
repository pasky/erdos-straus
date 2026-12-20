# Constant finite covers, abelian descent and the Frey curve in weak arithmetic

> **Erratum (z113):** the finite-Sha hypothesis in (1) now holds for every fixed ordinary abelian variety D/ℚ and every q, rel. Lean-checked openai/math 386 (unrefereed); rigidity still needs D(ℚ) finite (`notes/z113/LIT.md` §3 rows 1, 1′).

## 0. Result

Result: For **each fixed ordinary integer n>2**, U proves `x^n+y^n=z^n` impossible in positive integers, hence so do IE₁⁻ and IE₁. More generally `π₁(Spec R[1/h])→π₁(Spec ℤ[1/h])` is an isomorphism for fixed ordinary h>0 (§1); rank-zero abelian varieties with a suitable finite part of Sha have no new fraction-field points (§§2–3).
Label: PROVED rel. the inputs below, including strong Serre modularity, modular rank-zero finiteness and ordinary FLT (or Mazur–Kenku). This is a transfer to U, **not** a claim of a new proof of ordinary FLT. No priority claim.
Scope: External ordinary mathematics to prove a scheme over signed U-models, not one proof with variable exponent in U. No decision on Erdős–Straus (ES) or its provability. In particular there is no moving-conductor modularity theorem here.
Review: cross-model, `data/z111/xreview/REVIEW_FREY.md` and `REVIEW_FREY2.md` (coverage and verdicts there).
Triage: RECORD (repository comparison in logic only; no external priority check, no ES record)
STATUS delta: Logic §2 item 4, replace regular primes by **all fixed ordinary n>2** for FLT (rel. §0 inputs incl. z84 LLL, z110 UNITS, Serre modularity, modular rank-zero finiteness and ordinary FLT or Mazur–Kenku); add rigidity of fixed rank-zero abelian varieties under §3's finiteness hypothesis.

**Inputs.** Use U as in `notes/z83/IE1_DECIDER.md` §10; z79 `IE1_BASE.md` §4 and z84 `IE1_ALGO.md` §4.1 (Bézout and fixed-rank positive Gram LLL in U). We build on `notes/z110/BRAUER.md` §§1,7 (regular constants and balancing a multiplication table), `UNITS.md` §§2–5 (bounded induction and the theorem for fixed regular odd primes; we need only 3,5,7,11,13, all regular). No dependence on an all-squares hypothesis. Classical external inputs are stated where used, in particular ordinary Kummer/Selmer theory, the theorem of the cube and normal generation for sufficiently high powers of a very ample bundle, the modular interpretation of `X₀(l)`, Zariski–Nagata purity, Tate uniformization, the weight-two level-prime-to-l case of strong Serre modularity (Khare–Wintenberger, Kisin and the level/weight results of Ribet, Edixhoven, Diamond and others), the ordinary analytic-rank-zero theorem for modular abelian varieties (Gross–Zagier, Kolyvagin–Logachev, Bump–Friedberg–Hoffstein or Murty–Murty, Shimura algebraicity) and ordinary FLT (Wiles, Taylor–Wiles), alternatively the Mazur–Kenku isogeny classification. These are ordinary theorems, **not** axioms about nonstandard fields. No literature priority check.

| Screen (`FRONTIER.md` §4; `data/z58/screens/`) | Application |
|---|---|
| F1 odd squares | No conversion of quadratic residue data to ES. The FLT application requires a primitive Fermat equation, not a prime surrogate. |
| F2 numerator 8 | No numerator-uniform supply. No transport to 131,241 with numerator 8. |
| F3 composites | The proof needs neither a prime test on a variable input nor factorization into a nonstandard number of primes. |
| F4 restricted zeros | It supplies no divisor at a moving modulus and no solution at any restricted zero. |

**Motivation.** The z110 results leave open whether weak arithmetic can handle moving arithmetic data without a supplied root. Here the coefficients of the Frey curve need not be ordinary at all. The key distinction is between the discriminant of a *curve* and the set of primes where a finite cover can ramify. We control the latter. In contrast with z110 `SECTION`, we first need the entire finite étale category, including non-solvable groups, but with only ordinary primes inverted.

## 1. No new finite étale covers off ordinary primes

Throughout, R is a signed model of U, K its fraction field, L its given real closure. K has no new algebraic numbers over ℚ by normality and discreteness (scale by an ordinary integer to an algebraic integer and use the ordinary root bound). Thus K is regular over ℚ. For a fixed ordinary integer `h>0`, put `A=R[1/h]`, `A₀=ℤ[1/h]`. Then

```
               finite étale algebras over A₀  →  finite étale algebras over A
```

is an equivalence. In particular the fundamental group of `Spec A` is the ordinary absolute Galois group unramified at finite primes not dividing h (meaning the corresponding quotient of the absolute group). A finite locally constant object over A specializes at every ordinary prime v to the usual restriction of this ordinary object: the map `R→ℤ_v` uses ordinary remainders and takes h to a unit in `ℚ_v`. The same holds for the given real closure. This is a statement about maps on the base, not an assertion that all of K embeds in any completion.

**Proof.** For a finite étale A-algebra, the idempotents splitting the generic fibre are integral and belong to the algebra, by the perfect trace pairing and normality of A. Work with one field factor E. Its order B is free of ordinary finite rank d, since A is Bézout. Take an A-basis, multiply by a large enough **ordinary** power of h and span over R to obtain a multiplication-closed lattice Λ. Its trace discriminant is a nonzero ordinary number: before multiplication it was an A-unit and each such unit is ordinary rational (a numerator divides an ordinary power of h). Also `h^a·1∈Λ` for some ordinary a.

Over L take the positive definite trace metric on `E⊗L` given by the sum of squares in the real factors and twice the squared complex moduli in the complex factors. Its determinant on Λ is the absolute trace discriminant, and its length is submultiplicative. A nonzero lattice vector has length at least 1: the determinant of its multiplication is a nonzero element of R, and the absolute determinant is bounded by the d-th power of the length. As in BRAUER §1 approximate the metric over K between half and twice the given form (K dense by integer parts), clear denominators and use Gram LLL, then undo the scaling. The first squared Gram–Schmidt length is at least `1/2`, the next is always at least half the previous one, and their product is bounded by an ordinary constant. Size reduction thus gives a basis of bounded ordinary length in which every vector of bounded ordinary length has bounded ordinary coordinates. All products and the indicated multiple of the unit have **ordinary integer** coordinates. This descends the algebra to an order over A₀; its trace determinant is a unit already there and so the order is étale. Full faithfulness holds on generic fibres by regularity, and follows integrally by normality (finite étale algebras over normal domains are integrally closed in their generic fibres, by the same trace argument). This proves the equivalence. ∎

Two details about use of this result:

* A finite étale K-algebra extending to finite étale algebras over the local rings of A extends globally. Locally it must be the integral closure by normality. The multiplication, unit and inverse trace matrix in a free basis spread to principal neighborhoods. On overlaps the extensions coincide inside the generic fibre and hence glue. Generic maps extend as well. In particular no purity theorem for R is required.
* At a rational prime v, `R_(v)[1/v]→ℚ_v` is well-defined, where the subscript denotes localization at `vR`. Elements outside `vR` map to v-adic units. Thus local descriptions over this punctured ring can be used to compute the specialization even when some nonzero elements of R specialize to zero. Generic identifications between finite étale algebras over this normal ring extend uniquely by normality.

## 2. Ordinary Selmer constraints on arbitrary points

Let D be any fixed ordinary abelian variety over ℚ. For every fixed `m≥2` there is an injection

```
                  D(K)/mD(K) → Sel_m(D/ℚ)
```

restricting to the ordinary Kummer map and compatible under lowering m by divisibility. Indeed choose h divisible by m and all primes of bad reduction, enlarged if needed so that D spreads to an abelian scheme over A₀. A K-point extends over A. One can use properness at valuation rings and gluing, or use projective coordinates primitive over R by clearing denominators and dividing by the gcd, with the projective equations spread out after enlarging h. Pull back multiplication by m along this point. It gives a finite étale torsor under `D[m]`, hence by §1 an ordinary torsor with that group action. The action and torsor identities descend by full faithfulness. The ordinary generic class restricts to the Kummer class at the original point over K, and at every ordinary place is the Kummer class of the specialized point. Extension to the real closure uses the ordinary identification on algebraic constants; real points in a real closed extension satisfy the same finite solvability tests over the real algebraic numbers as over ℝ, by real closed field elimination. Equivalently a real Kummer class is specified by a finite torsor with involution, and existence of a point with that class is the existence of the point together with a torsor isomorphism, a semialgebraic condition. Thus the class belongs to the ordinary Selmer group. The generic restriction map on `H¹(ℚ,D[m])` is injective by regularity (surjective map of absolute Galois groups), giving uniqueness, additivity and compatibility. Injectivity of the displayed map follows by ordinary field Kummer exactness over K.

In particular if the `q`-primary part of the ordinary Tate–Shafarevich group of D is finite for some ordinary prime q, then

```
                         D(K) = D(ℚ) + q D(K).                    (1)
```

For a point use its Selmer class at `q^r` and reduce to q. On the quotient by ordinary points this transition is multiplication by `q^{r−1}` on `Sha(D/ℚ)[q^r]`, by the Kummer diagrams. For r sufficiently large the result is zero. This uses no finiteness assertion for the group of K-points.

## 3. Rigidity when the ordinary rank is zero

**Theorem.** If `D(ℚ)` is finite and the hypothesis of (1) holds, `D(K)=D(ℚ)`. Hence for any fixed ordinary geometrically integral projective curve C with a nonconstant ℚ-morphism to such a D, `C(K)=C(ℚ)`: each relevant fibre is finite and K has no new algebraic constants.

Here are the height and induction details. Choose a symmetric very ample bundle over ℚ, replacing it by a large power so that it is normally generated and all translations by `D(ℚ)` preserve its isomorphism class. For the latter use that translation differences in `Pic⁰` are given by a homomorphism, and take a multiple of the exponent of the finite group. These line-bundle identities are over ℚ (one can rigidify at the origin; a line bundle trivial after scalar extension is already trivial by base change on global sections). Use the resulting fixed projective embedding. By the theorem of the cube and normal generation the coordinates of `[q]` are represented by homogeneous polynomials of degree `d=q²`; the translations are projective linear. Consequently for each `T∈D(ℚ)` the map `Q↦T+[q]Q` is given on D by a tuple of ordinary integral homogeneous forms `f_i` of degree d with no common zero there, after clearing denominators.

For a K-point take primitive coordinates in R (a row generating the unit ideal) and write H for the maximum absolute value. This is independent of the choice because the only R-units are ±1. The projective Nullstellensatz gives in the homogeneous coordinate ring

```
                     a X_j^e = ∑ g_{ij} f_i
```

for each j with common positive ordinary a, `e≥d` and integral forms g of degree `e−d` (enlarge e and clear denominators; before evaluating, the difference belongs to the homogeneous ideal of D over ℚ). At primitive coordinates of Q the gcd of the `f_i(Q)` divides a since the e-th powers of the coordinates generate the unit ideal. Taking j of largest size and bounding the g's gives, for a common ordinary C,

```
                   H(Q)^d ≤ C H(T+[q]Q).                         (2)
```

If `P=T+[q]Q` is not ordinary then neither is Q and its height is larger than every ordinary integer. Thus `H(Q)<H(P)`. The implication holds in **every** signed U-model by (1) and (2).

It would be invalid simply to iterate this strict decrease externally until reaching a contradiction. Use the bounded-existential theorem rule as in z110 UNITS §5. In fixed coordinates a certified nonordinary state s consists of a primitive point, a Bézout row and inequality as projective points to **each member of the finite list** `D(ℚ)`. Validity is open, including all equations, a nonzero test and the supplied row equality. When `H≤B`, the row can be chosen with coefficients bounded by a fixed polynomial in `1+B`: combine coordinates successively by the two-variable Bézout identity with cofactors bounded by `2(1+B)` (divide out the gcd and reduce one coefficient modulo the opposite entry; treat zero separately). There are ordinarily finitely many steps. Let `V(B,s₀)` check validity and `H(s₀)≤B`. At level j use

```
   ¬V(B,s₀)  or  ∃s in the fixed polynomial box in 1+B [ valid(s) and H(s)+j≤B ].
```

Sign splitting and finite cases for maxima yield the required bounded-existential syntax. The base follows by the row bound. The successor is a theorem by completeness from the preceding strict decrease in all models of U, with the same guard, not under induction using any new axiom. At `j=B` the existential alternative is impossible. This excludes every nonordinary state and proves the theorem.

## 4. A modular curve consequence

For each ordinary prime `l≥17`,

```
                           X₀(l)(K) = X₀(l)(ℚ).                    (3)
```

We detail the ordinary inputs. The prime-level genus formula gives genus at least 1. The two distinct rational cusps 0 and ∞ have nonzero difference in the Jacobian: a function with divisor their difference would have degree one. Consequently not every holomorphic differential has zero integral on the path from 0 to ∞, by Abel–Jacobi. All weight-two cusp forms here are new since level 1 has none, and normalized eigenforms span them. The Mellin formula gives a weight-two newform f with `L(f,1)≠0`. Use the classical analytic-rank-zero theorem for modular abelian varieties in the following precise form: for a normalized weight-two newform of trivial character with `L(f,1)≠0`, its modular quotient `A_f/ℚ` has **finite rational points and finite Tate–Shafarevich group** (Gross–Zagier, Kolyvagin–Logachev and the nonvanishing-of-twists input; equivalently the standard rank-zero consequence for newform quotients, with algebraicity of special values for the conjugates). We need only one finite primary part. This is an external input, not deduced just from Mordell–Weil or from a rank computation. The Abel–Jacobi map based at ∞ followed by the quotient to `A_f` is nonconstant since the curve generates its Jacobian. Apply §3. No assertion about rank zero of the full modular Jacobian is needed.

## 5. Removing moving ramification without assuming discrete valuations

Fix an ordinary prime `l≥17`. Suppose a Fermat solution over R exists. Use signs and primitive coordinates to write

```
   a^l+b^l+c^l=0,    abc≠0,     (a,b)=(b,c)=(a,c)=1.
```

Indeed after removing the gcd no maximal ideal can contain two entries. Exactly one is even by reduction modulo 2. Permute to make b even, and change all signs if necessary to make `a≡−1 (4)`. Write `A=a^l, B=b^l`. Over K take

```
             E : Y²=X(X−A)(X+B),         Δ=16 A² B² (A+B)².
```

**Claim.** Its l-torsion extends as a finite étale group scheme over `R[1/(2l)]`.

Here is the ordinary universal calculation used at a collision. On the Legendre family `y²=x(x−1)(x−t)` substitute `t=s^l`. Its l-torsion over `s≠0` extends over the entire base

```
             Spec ℤ[1/(2l)][s,1/(1−s^l)].
```

Indeed take the normalization in the finite étale generic algebra. This is finite by excellence, and unramified in codimension one: only the generic point of `s=0` needs checking. There the original family has multiplicative reduction (unit `c₄`, discriminant `16t²(1−t)²`); after substitution the discriminant valuation is `2l`. The Tate parameter after at most an unramified quadratic extension has that valuation; its l-th root is unramified, since after extracting the uniformizer power we take a root of a unit in residue characteristic zero. The same holds for the roots of unity. By the Tate curve description of l-torsion this proves the required inertia statement. Use Zariski–Nagata purity **only on this ordinary regular base**, and normality to extend the group operations.

Now at each maximal of `R[1/(2l)]`, either the discriminant is a unit or two and only two of the three roots `0,A,−B` collide. Translate one of the colliding roots to zero and scale by the difference to the third, a unit. The curve becomes Legendre up to quadratic twist by a unit; t is the ratio of the two differences. Each difference is up to sign an l-th power, including `A+B=−c^l`. Thus `t=s^l` with s in the local ring and `1−t` a unit. The preceding extension pulls back and a unit twist uses a finite étale double cover. Apply §1 to glue. This avoids applying the ordinary semistability test directly to a nonstandard place.

By §1 we now have an ordinary continuous representation

```
                 ρ : Gal(ℚbar/ℚ) → GL₂(𝔽_l)
```

unramified outside 2,l at finite places and giving the actual K-representation by restriction. Its determinant is cyclotomic by the Weil pairing and regularity, so it is odd. It is important that this is a descent of a finite **representation**, not of E itself.

## 6. The ordinary local checks and contradiction

We need the local representation at v equal to 2 or l, including when a coordinate specializes to zero in `ℤ_v`. Write an overline in this paragraph for the remainder map to `ℤ_v`. If any one entry maps to zero then the other two are v-adic units by the specialized Bézout rows. The kernel of the map to `ℤ_v` need not be maximal. If none vanishes, specialize E over the punctured ring in §1: the parameters whose images are nonzero become units there, since each is then v to an ordinary power times a unit in `R_(v)`. Thus we get the ordinary l-torsion of the specialized curve over `ℚ_v`.

If a parameter vanishes, translate and scale as in §5 using the colliding roots and the remaining unit difference u. This is valid on the punctured ring even at 2 or l: v is now inverted. The specialization of ρ is given by the ordinary étale family extended across `s=0`, with the unit twist. This Galois representation is isomorphic to that for any sufficiently close ordinary **local** parameters with s nonzero. Indeed the isomorphism scheme between a finite étale group scheme and its fixed special fibre pulled back as a constant family is finite étale over the parameter space (after étale splitting it is a finite set of group isomorphisms); the identity at the reference point lifts on a v-adic neighborhood by the local inverse function theorem. Here the base over `ℚ_v` has parameters s and u, with u and `1−s^l` invertible. This argument uses neither an embedding of K into `ℚ_v` nor a density assertion for Fermat solutions there.

* At l, if all three entries are units we have good reduction. Otherwise a single difference is small, the other two are units. In the zero-specialization case take s small nonzero as just explained; in the nonzero case use the actual values. In either case the local curve has multiplicative reduction, since `c₄` is a unit (after translation the two nonzero root differences are a unit and a small element), and the discriminant valuation is a multiple of l. Thus the representation is finite flat at l. For this last standard Tate-curve test, after at most an unramified quadratic twist the extension of `ℤ/l` by `μ_l` is Kummer for a unit times an l-th power. The unit gives a finite flat model: on component i, `0≤i<l`, take `T^l=u^i` for the unit u and multiply coordinates dividing by u on carrying the index past l. The unramified twist extends by étale descent. Good reduction gives a finite flat model directly.
* At 2, the only possible vanishing is `b̄=0`. In this case hold `A=ā^l` fixed and take B equal to a sufficiently small nonzero l-th power of an even 2-adic integer. This has exactly the required specialization up to isomorphism by the preceding argument with `t=−B/A`. Otherwise use the actual local parameters. Use the actual curve including its twist, **not** an assumption that twisting by a unit is unramified at 2: here A is `−1 mod 4`. We have `A≡−1 (4)` and `v₂(B)=l j`, `j≥1`. Substitute `X=4x, Y=8y+4x` to obtain

```
       y²+xy=x³+((B−A−1)/4)x²−(AB/16)x.
```

  The equation is integral with `c₄=A²+AB+B²` odd and discriminant valuation `2l j−8>0`. Thus reduction is multiplicative, and the prime-to-l conductor exponent at 2 of ρ is at most 1 (Tate uniformization, with at most an unramified twist; the inertia acts through tame unipotents).

If absolutely irreducible, ρ contradicts the classical Serre modularity theorem with level and weight (Khare–Wintenberger, Kisin and level/weight results). We use exactly its consequence for ordinary odd absolutely irreducible two-dimensional mod-l representations with determinant cyclotomic, finite flat at l, prime-to-l conductor dividing 2: weight 2 at level 1 or 2 with trivial nebentype. Both cusp spaces vanish. If not absolutely irreducible, an invariant line is defined over `𝔽_l`: it must be one of the two eigenlines of complex conjugation, which has distinct eigenvalues `±1`.

Such a line gives a cyclic subgroup of E over K, so a K-point on `X₀(l)`. By (3) its j-invariant is rational. The Legendre j-function

```
                    256 (1−t+t²)³/(t²(1−t)²),     t=−B/A,
```

is nonconstant, so t is algebraic, hence rational. Consequently `b/a` and `c/a` are rational too by regularity. This contradicts ordinary Fermat's Last Theorem (Wiles, Taylor–Wiles).

Alternatively, once t is rational, the original curve is a quadratic twist by A of the Legendre curve over ℚ. Twisting only multiplies the representation by scalars, so the line is also stable for this ordinary curve over K, hence over ℚ by regularity. Together with a rational subgroup of order two it gives a rational cyclic `2l`-isogeny, impossible by Mazur–Kenku (possible degrees at most 19 or in `{21,25,27,37,43,67,163}`). Either ordinary input suffices. Thus no primitive solution, hence no solution, exists in any U-model.

## 7. Other exponents and extent

For odd primes below 17 apply z110 UNITS (the small regular prime list also follows from Kummer's ordinary Bernoulli criterion using `B₂,…,B₁₀`). For completeness here is the exponent-four step. Rule out primitive positive `x⁴+y⁴=z²`, x odd and y even. The primitive Pythagorean parametrization works in R: for an odd leg X and even leg Y with hypotenuse Z, `(Z±X)/2` are coprime, have product `(Y/2)²` and so are squares. Indeed the separate factors of a coprime product equal to a square generate square ideals by localizing at each maximal (use the gcd of either factor with the square root), and their positive generators are squares since R is Bézout with units `±1`. Apply this first to `X=x²,Y=y²,Z=z`, giving

```
      x²=u²−v²,     y²=2uv,     z=u²+v²,     u>v>0.
```

Here u is odd by reduction modulo 4, so `u=a²`, `v=2b²` by the same coprime argument. Apply the parametrization to the primitive triple `x,v,u` (a common maximal of x and v would contain u), getting `v=2rs`, `u=r²+s²`. Then `rs=b²`, hence `r=d², s=e²` for positive d,e; thus `d⁴+e⁴=a²`, primitive and with `a<z`. The parity normalization is always possible by primitivity and reduction modulo 4. Apply exactly the bounded descent of §3 with H replaced by z, the open state being this positive equation and a Bézout certificate for its two legs x,y. All coordinates and row entries are bounded by `2(1+z)`. Removing a common factor g at the start divides z by `g²` (normality applied to `z/g²`), so the assertion rules out the fourth-power equation too.

Every fixed ordinary `n>2` has an odd prime factor or is divisible by 4, and substitution finishes. There is no induction on varying l here. The fact that a proof works uniformly in the **external** mathematical discussion does not imply a proof of the single variable-exponent assertion in U. To replay, check the trace-order descent and Selmer transition first, then the open guard and height decrease, finally the universal ramification step, the local cusp specializations and the exact modularity inputs. There is no computational component.
