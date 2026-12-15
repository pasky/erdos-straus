# What all the other primes can see

## 0. Result

Result: At a hypothetical all-squares prime P of a U-model, every finite étale 2-cover off 2P has 2-divisible Picard group. At every other odd prime q with two unit squareclasses and a detected negative sign, the **whole** decomposition image is conjugate into the dyadic image. There is a cyclotomic constraint at every other odd prime, yielding the same conjugacy for abelian images if `q₂≠1` (§6). Even without any hypothesis on the other residue fields, all odd positive divisors of `P^m+1` are `1 mod 2^j` for every ordinary positive m,j. Label: PROVED rel. the inputs below.
Scope: External structure of arbitrary such models; includes every ordinary odd prime, and in particular any other odd prime with two unit squareclasses and ES(q). No countermodel, no unconditional assertion about all nonstandard prime spectra, no ES decision.
Review: cross-model, `data/z110/xreview/REVIEW_FIBRES.md` (coverage there).
Triage: BARRIER-BROAD (logic, extends the moving-prime test of QUAD)
STATUS delta: Logic §2 item 4, compressed with QUAD: the all-squares route would make P a `2^r`-th power at every other odd prime with two unit squareclasses and an ES answer, for every ordinary r; all odd positive divisors of `P^m+1` are `1 mod 2^j` for every ordinary positive m,j.

**Inputs and conventions.** Use `notes/z110/QUAD.md` at `fb32767b7` §§3–4,10–11 (all-squares hypothesis, local convention and pole filling, free pro-2 Galois group and dyadic image) and `notes/z110/BRAUER.md` at `03abc1e43` §§1–5,7 (division corner, finite-pole descent, coherent sign). In particular we use their U-inputs, including z79 Bézout and (Sep) and z84 Gram LLL. See `data/z110/xreview/REVIEW_QUAD{,2}.md` for audit of the cited sections, not just the contemporaneous §0 of QUAD. No dependence on QUAD's analytic prime supply. The motivation is its §§12–13 proof for one quadratic order and one dihedral quotient. We need neither the explicit ideal square root there nor an a priori local–global principle for any of the new number fields.

Classical external inputs: étale fundamental groups, Kummer and finite étale descent, Gabber's theorem `Br=Br′` for affine schemes (torsion cohomological Brauer group), Merkurjev's generation of 2-torsion in the Brauer group of a field of characteristic different from 2 by quaternion symbols, ordinary real and local field theory (including cyclotomic local reciprocity in §5), continuous cohomology and the open subgroup theorem for pro-2 free products. We use the affine torsion theorem and finite étale theory without Noetherian hypotheses; for the domain assertion we specify a direct argument in §3. All cohomology comparisons are external; we give the specific comparison argument. No priority claim or computation.

| Screen (`FRONTIER.md` §4, `data/z58/screens/`) | Check |
|---|---|
| F1 odd squares | P is a prime element, not merely a parameter admitting positive Jacobi signs. |
| F2 numerator 8 | No solution law or C-even claim. No implication for 131 and 241 with numerator 8. |
| F3 composites | The test at q needs a prime element as well; no deployment at composite zeros. |
| F4 restricted zeros | ES(q) is a sufficient **input** at another prime, not a conclusion or a restricted-line assertion. |

This targets the model test §4.18. Even complete invisibility of a tower on ordinary fibres is not a contradiction in this setting.

## 1. Statement

Fix a signed U-model R and an odd positive prime P in it at which every unit is a square. Let `K=Frac R`, `A=R[1/(2P)]`, `X=Spec A`. From QUAD, with the indicated base points up to conjugacy,

```
    G=π₁(X)(2) = C₂ * ℤ₂ * ℤ₂,       H=im(Gal(ℚ₂bar/ℚ₂)) = C₂ * ℤ₂
```

where `(2)` on the fundamental group denotes maximal pro-2 quotient, H consists of the first two factors, and the first factor is conjugate to the one from the given ordering. The last generator comes from P-inertia. A **2-cover** here means a connected finite étale cover corresponding to an open subgroup of G, i.e. with a Galois closure of 2-power degree; it need not itself be Galois.

For a positive odd prime element `q≠P` write `k=R/qR`. Its decomposition image D is the image in G from `Spec k→X`. Say q has a **detected negative sign** if in an expansion constructed in BRAUER §§3–4 there is an a with `J(a,q)=−1`. This holds for every ordinary odd prime. It holds if `q≢1 (8)` by supplements, and also whenever ES(q) holds by z109 MODEL §5 and BRAUER §5 (at `q≡3 (4)` use `−1`). This is **not** automatic from having a nonsquare.

**Theorem.**

1. On every 2-cover `Y=Spec B` of X, `Pic(B)/2=0`.
2. If `|k^×/k^{×2}|=2` and q has a detected negative sign, then `D⊆gHg⁻¹` for some g in G. In particular every ordinary odd Frobenius lies in a conjugate of H, simultaneously as a statement in the full group, not just in any one finite quotient.
3. Thus any 2-cover having a point on the `ℚ₂` specialization has a k-point over q as in 2. In particular, P is a `2^r`-th power modulo q for **every** ordinary r. If additionally `q|P+1`, then `q≡1 (2^r)` for every ordinary r.

## 2. Étale cohomology on the whole tower

First, `H²_et(X,𝔽₂)` is detected by the given real closure. Indeed by Kummer this is `Br(A)[2]` since `Pic A=0` (Bézout) and by Gabber, with 2 invertible on X. There is one extra point compared to the group-cohomology argument in QUAD §11: a priori an arbitrary Azumaya algebra need not have been split by a 2-cover. But its specialization at `H_P` in the convention of QUAD §10 has zero Brauer class. In this complete DVR field the square classes are generated by the uniformizer, and `−1` is a square, by Hensel and the residue hypothesis. Thus **every** quaternion symbol is zero there, and Merkurjev gives the assertion for all 2-torsion. Fill P by QUAD §10. As in §11 there, the class then extends over `R[1/2]` by the local patching of BRAUER §7, and comes from a rational algebra, unramified at every odd ordinary prime. If the real class vanishes then the rational class is zero by ordinary reciprocity. Generic injectivity finishes the argument.

For each finite G-module M over `𝔽₂`, the natural comparison (continuous group cohomology to étale cohomology with the associated locally constant sheaf) is an isomorphism through degree two. In degrees zero and one this follows from invariants and torsors: an affine M-action with linear part through a finite 2-group again factors through a finite 2-group, since the translation kernel is a 2-group. For trivial `M=𝔽₂` the degree-two map is an isomorphism: on each side restriction to the real closure is injective by QUAD §11 and the previous paragraph, and the square of the character of `−1` gives the nonzero class on both sides. Moreover the degree-three comparison on this trivial module is **injective**. Indeed restriction to the first `C₂` detects group cohomology in degrees ≥2 by the cohomology of a free pro-2 product (the two free pro-2 factors have cohomological dimension one); this same restriction factors through the comparison by naturality.

Now any nonzero M has a trivial one-dimensional submodule, by the finite 2-group action. Apply the two long exact sequences to that submodule and its quotient. In the five successive terms starting with degree one of the quotient and ending with degree three of the trivial submodule, induction on dimension and the preceding facts give the degree-two isomorphism for M. This uses only the trivial-coefficient degree-three injection, not any assertion of asphericity in general.

Apply this comparison to the permutation module of a 2-cover Y with open subgroup U′. By finite étale pushforward (exact) and Shapiro,

```
                  H²_et(Y,𝔽₂) = H²(U′,𝔽₂).
```

The latter is detected on the conjugates of the real `C₂` contained in U′ by the open-subgroup pro-2 Kurosh theorem as in QUAD §11. Each is realized by a lift of the real point to Y: a fixed coset is exactly such a lift, and restriction agrees with evaluation there by the naturality of Shapiro (equivalently, take the component at the fixed point in the permutation module). But the Kummer injection of `Pic(B)/2` restricts to zero on every such field. This proves part 1, including for X itself. In particular no class group finiteness or Dedekind-domain factorization is being assumed for B.

## 3. Isolating one prime of a cover

Assume the hypotheses on q in part 2. Consider a 2-cover Y with a **k-rational point** over q and a quadratic étale character ψ on Y coming from a character of the corresponding open subgroup U′ of G. Suppose it splits at every point of the `ℚ₂` specialization (over the corresponding finite extensions of `ℚ₂`). We claim that ψ must vanish at the specified k-point.

Let λ be the corresponding maximal ideal in B. It is an invertible ideal: the fibre algebra mod q is finite étale over k, hence a product of fields; lift the idempotent zero at the specified factor and one at all others, and use it together with q to generate λ. Locally at λ this ideal is generated by q, and elsewhere it is the unit ideal. The algebra B is a domain: the idempotents of the generic fibre already belong to B by the perfect trace pairing (the trace against each integral element lies in the integrally closed base), and B is connected. The same pairing proves normality. By part 1 write `λ=(β)J²` for a nonzero generic element β and an invertible fractional ideal J. Corestrict the cyclic algebra `(ψ,β)` to K to form a class C of order dividing 2.

Here are the local checks. At any maximal of A, J becomes principal over the semilocal algebra above the localization. Multiplying β by the square of a generator of J makes it a local generator of λ without changing the cyclic algebra. Away from q the parameter is therefore a unit and the class extends to the local ring by finite étale corestriction of the Azumaya algebra. This works also after pullback to the punctured valuation rings `W=R_(t)[1/t]` at `t=2,P` of QUAD §10 (the other inverted prime and q are units). At 2 the specialized class vanishes by the hypothesis on ψ; at P it vanishes by the squareclass argument of §2. Thus both poles fill. At the real closure every factor is complex or is a lift of the given real embedding. On a real lift the character vanishes: the corresponding conjugate of the first `C₂` is contained in the corresponding conjugate of H, and splitting on the dyadic fibre kills the restrictions to the intersections with **all** conjugates of H. Indeed over `ℚ₂` the orbits of H on cosets label the field factors; the local subgroup of the absolute dyadic group maps onto the stabilizer in H. This proves the claimed vanishing at every real lift and hence real splitting of C.

At q the same local generator calculation over `R_(q)` specializes to the completed DVR field `H_q`. The chosen factor has degree one (its residue field is k); the other factors are unramified field extensions. The parameter has valuation 1 on the chosen one and 0 on all others. Consequently if ψ is nontrivial at that k-point, the residue of C is the unique nontrivial quadratic character of k, by the usual residue formula for unramified cyclic algebras and compatibility of corestriction with unramified classes. This specialization is taken on an extension of C to the punctured ring as in QUAD §13.

Take a with `J(a,q)=−1`, using the relevant expansion. Then a is a unit nonsquare at q. Subtract the quaternion `(a,q)` from C locally. The difference has zero residue at `H_q`, so its specialization is unramified, coming from `Br(k)[2]` by the complete DVR residue theorem (residue characteristic not 2). Any such class lifts to `R_(q)`: write the residue class as a finite sum of quaternion symbols by Merkurjev and lift the unit entries. The lift has the prescribed unramified specialization. After subtracting it the local class splits on `H_q`, so it extends across q by the pole-filling argument. In the quotient of BRAUER §3 this proves

```
                  [C] = [(a,q)]_{V(q)}.
```

Indeed `V(q)` consists of that one maximal and C extends at all the others, by the local extensions just exhibited. The left side has functional value 0 by real splitting, while the right side has value 1 by the detected sign. This contradiction proves the claim. It is essential not to replace the detected sign by a mere nonsquare or to identify the original local ring with a DVR.

## 4. A single conjugate, not one per test

By Kummer and the two squareclasses, the absolute Galois group of k has procyclic maximal pro-2 quotient (Frattini rank one). Write `D=⟨g⟩` topologically. If g does not belong to the union of the conjugates of H, this compact union misses g already in some finite 2-quotient Q of G. In Q take the cyclic subgroup generated by the image of g. Its unique character nonzero on that generator kills its intersections with every conjugate of the image of H: an odd power would generate the entire cyclic subgroup. Pull back the cyclic subgroup and the character to U′ and ψ. Thus the corresponding 2-cover has a k-point at the identity coset because D is contained in U′. Its character splits over the dyadic specialization at all points, by the stabilizer description of §3, but takes value 1 on g at the chosen k-point. This contradicts §3. Hence D is contained in one conjugate of H.

A dyadic point is a fixed coset for H, giving a fixed coset for D, hence a k-point. For `m=2^r` the equation `T^m=P` gives a finite étale cover of X whose Galois closure has 2-power degree (adjoin m-th roots of unity and then an m-th root). Take the component containing the dyadic point `T=1`, which exists because `P≡1` at every ordinary dyadic precision by QUAD §§3–4 applied to the roots of unity supplied at P. Thus P has an m-th root modulo q. For ordinary odd q this power conclusion alone is already in QUAD §4; the point here is control in G itself, including at the stated nonstandard q. In §§3–4 we only needed that H is the closed dyadic image and contains a conjugate of the given real involution, not the displayed presentation of H. If `q|P+1` this is an m-th root of `−1`, so QUAD §3 with `2m` gives the last assertion (or the parity assertion for `m=1`).

**Limit.** This forces all the indicated decomposition images into the same *kind* of subgroup, not density of ordinary Frobenius, and not that all residue fields are finite or have two squareclasses. It does not show that the unused free factor from P is impossible. A contradiction would follow from a suitable generation or detection result using precisely these fibres and a quotient killing H but not that factor. No such result is assumed.

## 5. Divisors with no residue-field assumption

**Theorem.** Under the same all-squares hypothesis on P, take any ordinary `N=2^r`, `r≥1`. For any positive odd element d of R coprime to P,

```
              z^N ≡ −P (d)    ⇒    d ≡ 1 (2N).
```

In particular every positive odd divisor of `P+1` is 1 at **all** ordinary dyadic precisions. No assumption on primes over d, or existence of a factorization. The `N=2` case follows already from Jacobi; here we retain the higher powers.

Use `B=A[T]/(T^N+P)`, finite étale over A. It is connected by Eisenstein: the polynomial is irreducible over K by the usual monic factor argument over the normal domain R at the prime element P. Its Galois closure has 2-power degree as in §4. The ideal `I=(d,T−z)` is invertible. Indeed `B/I=A/dA`, and locally over a maximal containing I the identity for the difference of N-th powers shows `T−z` belongs to the ideal generated by d, since `N z^(N−1)` is a unit modulo that maximal. Its ideal norm to A is dA, also seen by taking the determinant of the kernel of evaluation modulo d in the power basis (one diagonal d, the rest 1). Ideal norms here are determinants relative to B, multiplicative by localizing at each maximal of A and using principality of a line over a semilocal ring.

By §2 the Picard group is 2-divisible, hence N-divisible by r iterations. Take `I=(β)J^N` for β in the fraction field of B and an invertible fractional B-ideal J. Write the norm of J as wA by Bézout. Then

```
                      Norm(β) w^N = d u
```

for an A-unit `u=±2^a P^b` with **ordinary** integer exponents (QUAD §11). The sign is positive since `T^N+P` has no real roots in the chosen ordering and N is even.

Do **not** specialize a fraction of arbitrary denominator to `ℚ₂`. Work over the punctured valuation ring `W=R_(2)[1/2]`. Over its semilocal algebra above choose a generator γ of J. Then `βγ^N` and `Norm(γ)/w` are units there and in W respectively, since d is odd. Hence the identity

```
              Norm(βγ^N) = d u (Norm(γ)/w)^N
```

can be specialized along `W→ℚ₂`. The algebra specializes to `ℚ₂(ζ_{2N})` since P specializes to 1 and `T^N+1` is the cyclotomic polynomial. The odd unit part of any norm to `ℚ₂` from this field is `1 mod 2N` by ordinary cyclotomic local reciprocity (2 itself is the norm of `1−ζ_{2N}`). The odd unit part of an N-th power in `ℚ₂` is also `1 mod 2N`, by successive squaring. And u specializes to a power of 2. Thus d has the required ordinary residue.

**Boundary.** Taking d to be the entire odd part of `P+1` only recovers a known congruence of P. The point is the restriction on *every* divisor, with no transfer of ordinary finite-field counting to those divisors. No contradiction with the all-ordinary-congruences profile `P≡1` is asserted.

## 6. A cyclotomic shadow at every prime

Write `χ:G→ℤ₂×` for the 2-adic cyclotomic character. This factors as indicated because all the 2-power cyclotomic extensions are étale here with 2-power Galois groups. For **every** positive odd prime element `q≠P` we have

```
 q₂ ∈ closed subgroup generated by  ⋃_{g∈G} χ(D ∩ gHg⁻¹),          (6)
```

where `q₂` is its image in `ℤ₂×`, not an asserted Frobenius value. In particular if `q₂≠1` and D is abelian (e.g. there are only two unit squareclasses), the conclusion `D⊆gHg⁻¹` of §1 holds **without** any assumption on J. Indeed at least one intersection is nontrivial, and a free factor in a free pro-2 product is malnormal (the Herfort–Ribes intersection theorem; here we do use `G=H*⟨τ⟩` of QUAD §11). Commuting with a nonidentity member of such a conjugate forces membership in it.

Here are the details for (6). First let B be any 2-cover, corresponding to an open subgroup U′. Suppose there is an A-algebra map `B→A/dA` for positive odd d coprime to P. The kernel I is invertible of ideal norm `(d)` in A. In fact, modulo d the map is projection to a direct factor by the open and closed section of a finite étale map. Hence I is generated locally by d along the chosen section and is the unit ideal elsewhere. As an A-module kernel it has the claimed determinant: B is free and the surjective row modulo d can be reduced over each local ring of A above d using a unit pivot.

For every `N=2^r` the §5 argument applies to I, up to two changes. First, the sign of u might now be negative. This can only happen if the generic field has a real embedding above the chosen order, in which case `−1` is already in one of `χ(U′∩gHg⁻¹)` by the real involution in §1. Second, the dyadic norm is a product from the various local factors. For a finite extension L of `ℚ₂` its norms have odd parts in `χ₂(Gal(ℚ₂bar/L))` by ordinary local reciprocity and functoriality, where `χ₂` denotes the local cyclotomic character. For the dyadic factors here these images are precisely `χ(U′∩gHg⁻¹)` as g ranges over double coset representatives, by the stabilizer calculation of §3. Since N-th powers have odd parts 1 modulo `2N`, we conclude for all r that

```
 d₂ mod 2N ∈ subgroup generated by  ⋃_{g∈G} χ(U′ ∩ gHg⁻¹) mod 2N.
```

Apply this to `d=q` and `U′=D V` as V runs over open normal subgroups of G: the identity coset gives the required k-point. For fixed r the sets in the union, taken **together** modulo `2N`, shrink to exactly the corresponding union for D. Indeed each surviving value is realized by a pair `(x,g)` with `x∈D V` and `g⁻¹xg∈H`, and the simultaneous closed conditions have the finite intersection property on compact `G×G`. The target modulo `2N` is finite, so the union stabilizes before we take the generated subgroup. Vary r to get (6).

**Consequence for arbitrary divisors.** For any fixed ordinary positive m one can replace `−P` by `−P^m` in the §5 theorem. Use the algebra `A[T]/(T^N+P^m)`, a 2-cover: the Galois closure has 2-power degree as in §4 and the dyadic field fibre forces connectedness (each connected factor has positive constant rank). The kernel ideal and norm proof in §5 works unchanged: all real factors are complex, and the dyadic specialization is still `ℚ₂(ζ_{2N})`. This proves the claimed restriction on all odd divisors of `P^m+1`. The integer m is external; no internally indexed family or bound for the dyadic precision in terms of d is obtained.