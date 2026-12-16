# Good reduction detects every point at a regular horizontal prime

## 0. Result

Result: For **every** fixed ordinary abelian variety A over ℚ and every nonzero prime ideal J of a signed U-model R with `F=Frac(R/J)` regular over ℚ, reduction `A(Frac R)→A(F)` is injective. For a curve of positive genus with a rational point the corresponding assertion follows by its Jacobian.
Label: PROVED rel. z111 `FREY.md` §§1–3 (constant finite étale descent and height comparison only), z83 conservation, Hermite–Minkowski and the other standard inputs below.
Scope: No assumption on rank, Sha, section conjectures or finiteness of `A(F)`. No assertion that J exists, no classification of all allowable fibres and no decision on ES or IE₁. Here regular means characteristic zero with ℚ algebraically closed in the residual fraction field. For horizontal primes with new algebraic constants and `J+(h)=R` there is a weaker finite-menu test (§4).
Review: cross-model, `data/z111/xreview/REVIEW_FIBRE.md` (coverage there).
Triage: BARRIER-SCOPED (logic: preserving regular identity fibres)
STATUS delta: none; merge with the Pell/field screen.

**Inputs.** U as in z83 `IE1_DECIDER.md` §10; z79 `IE1_BASE.md` §§4,8 (Bézout and (Sep), which transfer from IE₁⁻ to U by z83 §10 since the bounded row versions are `∀E₁`); `FREY.md` at `b4520216e5f79cd004305206146b650d58518a49` through §3, with its earlier inputs, in particular z84 fixed-rank positive Gram LLL. We use standard facts on projective abelian varieties and abelian schemes, finite étale algebras and number fields. No modularity or ordinary FLT input in this argument. The motivation is the identity-divisor test for a Pell torus; there is no reliance on a model construction. Paper proof; no author script or priority claim.

| Screen (`FRONTIER.md` §4 and `data/z58/screens/`) | Application |
|---|---|
| F1 odd squares | Not a positivity assertion. The horizontal prime need not be principal. |
| F2 numerator 8 | No solution at an alternate numerator is inferred. |
| F3 composite zeros | A root test on an arbitrary modulus is proved separately by lifting and CRT, not by treating its quotient as a field. |
| F4 restricted zeros | No inference to or from a particular divisor menu. |

## 1. Statement of the uniform filter

Write `K=Frac R`. Fix a symmetric very ample line bundle on A, taken sufficiently positive for the homogeneous representation of doubling used in FREY §3. Choose projective coordinates over ℚ making the origin `(1:0:…:0)`. Choose an ordinary even integer `h₀>0` inverting which this extends to a closed embedding of an abelian scheme with the same origin. A K-point Q has coordinates `x₀,…,x_n` in R generating the unit ideal. These primitive coordinates are unique up to sign and give an actual point of the scheme over `R[1/h₀]`. Write `H(Q)=max |x_i|`. For a prime ideal disjoint from `h₀` reduction is consequently a group homomorphism, and Q reduces to the origin iff every `x_i`, `i>0`, belongs to that ideal.

There exist **fixed ordinary** `h>0` divisible by `h₀` and a monic separable `f∈ℤ[X]` with **no rational root**, depending only on the ordinary choices above, such that in every signed U-model:

```
    Q≠0,   m>0,   (m,h)=1,   m|x_i  (i>0)
               ⇒    ∃ r,  0≤r<m,  f(r)≡0 mod m.                       (1)
```

In particular at a maximal ideal with characteristic-zero residue field not containing a root of f, reduction is injective. If the Galois action on `A[2]` has 2-power image, only finitely many square roots of ordinary rational nonsquares need occur in this test: f can be a product of distinct `X²−d` with squarefree integers d different from 1, each supported at the primes of `h₀` up to sign.

## 2. A finite list from the ordinary base

For Q as above denote by `T_Q` the fibre of `[2]` at Q over `R[1/h₀]`. This is a finite étale scheme of fixed degree `2^{2 dim A}`, a torsor under `A[2]`. By FREY §§1–2 it is pulled back from an ordinary torsor over `ℤ[1/h₀]`. In particular its ordinary underlying algebra belongs to a **finite** list independent of Q, R and K. Indeed each factor is the ring of integers localized away from the indicated primes in a number field of bounded degree unramified outside them. This is the usual Hermite–Minkowski finiteness (bounded local different exponents in bounded degree, or local finiteness for extensions of a p-adic field of given degree). Include the algebra of `A[2]` itself.

For each field of degree greater than one occurring in this list, take the monic minimal polynomial of an integral primitive element. Form f by multiplying the **distinct** polynomials. If the list of such fields is empty use `X²−2`. More generally one may use any nontrivial subfield of each nontrivial field in doing this. Where the Galois image on `A[2]` is a 2-group, use just these torsors, not all finite étale algebras of the same degree. Their Galois closures have 2-power degree, since the action is affine with 2-power translation part; every nontrivial field factor thus contains a quadratic field by the maximal subgroup property for finite 2-groups. That quadratic field has the asserted ramification support. Choose the polynomials accordingly.

Enlarge `h₀` to h inverting the discriminant of f. For any prime element q not dividing h, the following holds if f has **no** root in `k=R/qR` (a field by Bézout):

* A k-point of the reduction of any of the listed algebras, in the sense of a point of its spectrum over the ordinary base, comes from an ordinary section. Indeed a map on a nontrivial factor would give a root of f by evaluating the chosen integral element. A degree-one factor is the ordinary base itself. This applies in either ordinary or zero residue characteristic.
* If Q reduces to zero at q, then there exists `V∈A(K)` with `2V=Q` also reducing to zero at q. In fact the origin of the special fibre supplies a point on the base-changed `T_Q`. By the preceding assertion it lifts along the pulled-back ordinary section with **that very reduction**, giving V. We do not infer divisibility of arbitrary points from special-fibre divisibility in general.

By the homogeneous comparison of FREY §3 with zero translation, `H(V)^4 ≤ C H(Q)` for an ordinary C independent of R. This only uses a homogeneous doubling presentation of degree four and the projective Nullstellensatz at primitive inputs, not the rank-zero result. Enlarge h once more by the primes needed to exclude reduction to zero of the finitely many **nonzero** Q with `H(Q)≤C+1`: these points are ordinary, so include e.g. all prime divisors of one nonzero coordinate of index `>0` per point. We have enlarged h only to restrict the prime and modulus tests. The torsor list was fixed over the original base, and remains sufficient.

## 3. From individual primes to all moduli

Work first in IE₁ with one prime q not dividing h, and assume f has no root modulo q. If any nonzero Q reduces to zero, take one of least height among these points, bounding the search by the height of the given example. This is `LE₁` **with parameters**, applied to a bounded existential test. A finite list of fixed homogeneous equations cuts out A, `Q≠0` requires some nonzero coordinate with index `>0`, and the reduced Bézout row and the quotient witnesses for `q|x_i` have fixed polynomial bounds in the height cap as in FREY §3. Neither primality nor the root miss occurs inside the test. The small height exclusion gives `H(Q)>C+1`. The point V of §2 is nonzero and has strictly smaller height, a contradiction. So any prime divisor of a modulus in (1) admits the indicated root.

For the composite step in IE₁ choose a **largest** divisor `d|m`, `d>0` with a root of f mod d, starting at 1. Again this is a bounded existential test (`LE₁` on `m−d`, fixed-degree quotient bounds). If `m/d>1` take any prime q dividing it by leastness on its divisors greater than one. If `q∤d`, CRT with a root mod q increases d. If `q|d`, the supplied root mod d has derivative a unit mod q by the discriminant condition. Replacing it by `r+d t` adjusts the quotient `f(r)/d` by `t f′(r)` mod q, so it lifts to a root mod `qd` and again increases d. This proves (1) in IE₁.

Transfer the **whole** implication (1) with open input guard and bounded root witnesses by z83 §10. In particular the input includes the primitive row, the coordinate divisibility witnesses and a coprimality row for `(m,h)`; fixed integral equations suffice for the projective test. The output quotient can be bounded by a fixed polynomial in `1+m`. This proves (1) in U; no prime-divisor assertion for arbitrary U-models has been transferred.

## 4. Horizontal specialization

Let J be prime with `J+(h)=R`. If a nonzero Q reduces to zero at J, the gcd `g>0` of `x₁,…,x_n` belongs to J. Take a positive element of J coprime to h using `J+(h)=R`. By (Sep) split g into a part m prime to h and a part coprime to this chosen element. The latter is outside J so `m∈J`. Now (1) supplies a root of f in `R/J`. This proves the assertion for maximal ideals of characteristic-zero residue field, since there `J+(h)=R` automatically.

For an arbitrary nonzero prime J with F regular over ℚ we must rule out containment in `(ℓ)` for any ordinary prime factor ℓ of h. The short retained-cofactor lift does this. For `0<g∈J` take `uv=g`, `ℓ∤v`, and `x+ℓx²≡ℓ mod u`. These witnesses exist in U: in IE₁ maximize u with the displayed congruence among positive divisors of g, starting at 1; if `ℓ|v` adjust x by a multiple of u and lift to `ℓu` since the derivative is 1 mod ℓ. Use a reduced x and transfer the bounded search. If `J⊆(ℓ)`, then `u∈J`, giving `√(1+4ℓ²)` in F, impossible since the radicand lies strictly between consecutive squares. Thus J avoids containment in all those maximals; by ordinary CRT on finitely many elements of J we have `J+(h)=R`. A root of f in F is impossible by regularity. This proves injectivity. Thus even when new constants are allowed, a collision in characteristic zero requires either a root of f or a square root of `1+4ℓ²` for some ordinary prime `ℓ|h`. The latter case is a separate alternative to the `J+(h)=R` argument.

For a smooth projective geometrically integral curve of positive genus with a rational point, use the Abel–Jacobi embedding with that base point. All these maps are over ℚ, which embeds into the localization at J, and the same specialization argument in primitive projective coordinates commutes with the embedding. Thus reduction on the curve's K-points is injective too. More particularly, a point cannot reduce to an ordinary rational point without **being** that point. A proposed construction giving a new point by an independent generic variable on a fixed abelian variety or such a curve therefore cannot keep a regular horizontal prime above the rational base point. This is a constraint on the construction, not a way of forcing such a prime or producing the opposite three-square type.
