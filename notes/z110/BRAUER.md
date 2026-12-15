# Reciprocity without a computed character

## 0. Result

Result: Every signed model R of U has trivial Azumaya Brauer group and admits a simultaneous expansion by all the Jacobi laws of z108 COMPLEX §1, including its extra modulus law. Over each fixed totally imaginary number field one can even impose higher reciprocity on variable elements (§§6–10). Label: PROVED rel. the inputs below.
Scope: External expansion in the original ring structure; no induction in the expansion, definability, uniqueness, detection of all nonsquares, general nonsquare existence, or ES decision.
Review: cross-model, `data/z110/xreview/REVIEW_BRAUER.md` (coverage and verdict there).
Triage: BARRIER-BROAD
STATUS delta: Logic, §2 item 4: replace the z109 K consequence with the stronger conservative external Jacobi expansion; no nontriviality assertion at a general odd prime.

Inputs: `notes/z83/IE1_DECIDER.md` §10 for U and conservation; `notes/z79/IE1_BASE.md` §§4,8 for Bézout and (Sep) (bounded row and divisor certificates; hence in U); `notes/z84/IE1_ALGO.md` §4.1 for fixed-rank positive Gram LLL in U. IOpen supplies the integer part of the ordered real closure by Shepherdson's criterion. Classical algebra is used externally: Artin–Wedderburn, the real closed classification of central simple algebras, basic Azumaya algebra and module theory, and `Br(ℤ)=0` (Brauer–Hasse–Noether, unramified at every finite place). No global class field theory for the nonstandard field is assumed. The rank-bounding idea builds on `notes/z109/MODEL.md` §2, which handles unimodular forms, not multiplication. The target sign laws are **those specified** in `notes/z108/COMPLEX.md` §1. No literature priority claim. Arguments about models use ordinary external choice (maximal ideals, basis or homomorphism extension). For §§6–10 also use the classical Prüfer integral closure theorem, ordinary local Brauer invariants and Brauer–Hasse–Noether for number fields, symbol algebra identities and, for the two-variable quartic comparison only, ordinary quartic reciprocity.

| Screen (`FRONTIER.md` §4, `data/z58/screens/`) | Check |
|---|---|
| F1 odd squares | The sign at a square modulus is trivial on units by multiplicativity. The ES decoder has a factor exit. |
| F2 numerator eight | No numerator-uniform transport or solution. In particular no positive result for 8/131, 8/241 or the C-even line. |
| F3 composites | The simultaneous laws include composite odd moduli, without factoring them or asserting a two-squareclass property. |
| F4 restricted zeros | No sign-to-divisor implication, restricted-line existence or claim about any zero. |

This targets the logic screen §4.18. Even an actual character in ℕ does not supply a divisor in the prescribed class. The question here is whether failures of *formal sign coherence* could be used to produce weak-arithmetic countermodels.

## 1. Integral rigidity for algebras

Let R be any signed model of U, F its fraction field, K the ordered real closure of F. All dimensions below are ordinary finite. F is dense in K: scale any positive tolerance by a sufficiently large positive element of R, and use integer parts. All R-elements of bounded ordinary absolute value are ordinary integers. We use `Br` for the Azumaya Brauer group.

**Division corner.** Suppose A is Azumaya over R with generic fibre a matrix algebra over a central division algebra D over F. We may replace A by an Azumaya order in D in the same class. Here are details valid also over any localization of R. A finite projective module is free over a Bézout domain (a finitely generated torsion-free module embeds in a finite free module by clearing denominators, and one splits off its first nonzero coordinate ideal, then repeats). Take a minimal nonzero right ideal in the generic fibre and intersect it with A, giving I. The quotient A/I is finitely generated torsion-free, hence free, so this inclusion splits as modules over the base. It splits also on the right over A by separability: average a projection P using a separability element `Σ x_i⊗y_i` by `a ↦ Σ P(a x_i)y_i`. The resulting right-linear projection is left multiplication by an idempotent e; `I=eA`. This nonzero free summand stays nonzero on every fibre, so e is full by simplicity on fibres and Nakayama applied to `A/AeA`. The corner eAe is Azumaya, Morita equivalent to A, with generic fibre D. In particular if D=F then the corner is just the base (the unit map is an isomorphism on every fibre).

**Rigidity lemma.** An Azumaya R-order L with generic fibre D a division algebra is obtained by scalar extension from an Azumaya algebra over ℤ.

Put `d² = dim_F D = r`. The reduced trace pairing `T(x,y)=Trd(xy)` is perfect on L: this can be checked after étale splitting, where it is the ordinary matrix trace pairing. In any R-basis its determinant is a unit of R, hence `±1` by discreteness. On `D ⊗ K` choose the positive adjoint `*`: matrix transpose over K or quaternionic conjugate transpose over the Hamilton quaternions over K. The positive definite Gram form `G(x,y)=Trd(x y*)` has determinant 1 since the involution has determinant `±1`. In these coordinates its norm is the Frobenius norm (multiplied by `√2` in the quaternionic case); in particular

```
                ‖xy‖ ≤ ‖x‖ ‖y‖,       ‖1‖ = √d.
```

This follows entrywise by Cauchy and multiplicativity of quaternion norm; no assumption that the adjoint preserves L. Every nonzero x in L has `‖x‖ ≥ 1`: left multiplication on L has nonzero integral determinant since D is division, and the determinant is bounded in absolute value by `‖x‖^r` in a G-orthonormal basis by Hadamard.

Approximate G in the original basis by a symmetric F-matrix H with `G/2 < H < 2G` as quadratic forms. This is possible by density in the finitely many entries and strict positivity of the leading principal minors defining the two open conditions. Its determinant is between `2^(−r)` and `2^r`. Clear denominators by one positive factor to run Gram LLL on the identity basis, and undo the scaling. In the resulting basis the H-squared Gram–Schmidt lengths `b_i` have product `det H`, `b_1 ≥ 1/2` and `b_{i+1} ≥ b_i/2`. Hence they have positive ordinary lower and upper bounds. The size coefficients are at most `1/2` in absolute value. Thus the basis vectors have bounded ordinary G-norm. A vector of bounded ordinary G-norm has bounded ordinary coordinates in this basis, by back substitution in H-orthogonal coordinates.

In particular the coordinates of the unit and **all products of basis vectors** are ordinary integers. They define an ordinary free unital associative ℤ-algebra L₀, since the finite identities hold in R. The determinant of the canonical map

```
          L₀ ⊗ L₀^op  →  End_ℤ(L₀),       (a⊗b)x = axb
```

is an ordinary integer which becomes a unit over R by the Azumaya hypothesis. Thus it is `±1`, proving that L₀ is Azumaya. This proves the lemma.

It follows that **`Br(R)=0`**: use the division corner, then the lemma, then `Br(ℤ)=0`. For the last input, an ordinary Azumaya algebra splits over each `ℤ_ℓ` by splitting on the finite residue field and henselian lifting (equivalently lift a point of the smooth splitting torsor). The only possible remaining local invariant is at infinity, so it too vanishes by ordinary reciprocity. The corner argument shows injectivity into the generic Brauer group here as well.

## 2. Passing from local extension to global triviality

For each maximal ideal M put `E_M = im(Br(R_M) → Br(F))`. Then

```
                         ⋂_M E_M = 0.                       (A)
```

We give the gluing argument because neither a PID nor a finite list of prime divisors of each element is available. Given a class in the intersection, fix its central division representative D. The division corner over `R_M` gives a full free Azumaya order in D there. This spreads to a principal neighborhood `D(s)` of M: in a basis retain the finitely many unit and product coefficients and the inverse determinant of the Azumaya map, all in `R_s` after a choice of `s∉M`. Here `D(s)` denotes the open subset of primes avoiding s, not the division algebra. A finite collection of these neighborhoods covers `Spec R`. Denote the corresponding orders by `L_i` and the functions by `s_i`. In a fixed F-basis of the algebra, clear the finitely many changes of basis and their inverses. Thus for some `0≠g∈R` divisible by all `s_i` the orders coincide over `R_g`.

The closed `V(g)` admits a finite disjoint clopen partition subordinate to these `D(s_i)`. Indeed in `R/gR` the idempotents separate distinct maximal ideals by `IE1_BASE` §8: for coprime elements respectively in the two maximals, apply (Sep) to `|g|` and take the CRT idempotent for the two coprime parts. The maximal spectrum is quasi-compact and thus compact Hausdorff with a clopen basis (it embeds by these idempotents into a product of two-point spaces). Take a finite refinement using Boolean combinations of the idempotents and disjointify. The same partition works on all primes of the quotient: a prime and any maximal containing it agree on idempotents, and `D(s_i)` is stable under generalization. For unit g there is nothing to partition.

Lift each piece to an open in `Spec R` by a representative of its idempotent and intersect with the assigned `D(s_i)`. Together with `D(g)` these opens cover. Distinct pieces overlap only off `V(g)`, where the orders already agree inside D. They therefore glue to a finite locally free Azumaya R-algebra (ordinary Zariski gluing on the affine scheme). Its generic class is the prescribed one. Now apply §1. This proves (A).

## 3. A character on formal pieces of the obstruction

Use additive notation for 2-torsion. Write `(a,b)` for the quaternion symbol in `Br(F)[2]` on nonzero entries. We use its classical field identities: symmetry, bilinearity modulo squares, `(x,1−x)=0` where defined, and `(x,−x)=0`. For example the last two are the norm criterion using `1+√x` and `√x`. In

```
              V = ∏_M Br(F)[2] / (Br(F)[2] ∩ E_M)
```

(the product of the indicated quotients), denote the diagonal image of a class C by `[C]`, and the tuple restricted to a set S of maximal ideals and zero elsewhere by `[C]_S`. Use `V(t)` as subscript for the maximal ideals containing t. This is a **product**, not a direct sum or a sum of local invariants. By (A) the diagonal map is injective. On its image take the linear functional given by extension to K, with split class sent to 0 and Hamilton class to 1. Extend it to an `𝔽₂`-linear functional L on V by vector-space basis extension. Thus

```
               L([(a,b)]) = 1  iff  a<0 and b<0.             (B)
```

We do not assert uniqueness. Use the following local observations in `R_M`. By an equality locally we mean equality in the quotient defining the M-coordinate of V, not necessarily in `Br(F)`.

* A symbol on two units vanishes locally when 2 is a unit. At any M, `(u,v)` vanishes locally for `u=1+4s` a unit and v a unit: the algebra given by the quadratic étale algebra with polynomial `X²−X−s` and cyclic parameter v is Azumaya with this generic symbol. Indeed the discriminant u is a unit and after étale splitting the crossed product is the two-by-two matrix algebra. This also yields the first assertion for odd M.
* For any nonzero t in `R_M` and `w=1+4tc` a unit, `(w,t)` vanishes locally at every M containing `2t`. For c a unit this follows from `(w,−4tc)=0`, so `(w,t)=(w,−c)` in the field. For c a nonunit factor w as `(1+4t)(1+4t(c−1)/(1+4t))`; both coefficients of `4t` are now units. In particular at odd M containing t we may freely replace the first entry of `(u,t)` by a unit congruent to u modulo t for u a unit.

There is exactly one maximal ideal over 2, namely `2R`, by ordinary remainders. There the local symbol on odd units u,v is

```
                (u,v) = ε(u) ε(v) H,      H=(−1,−1),
```

where `ε(u)=0,1` for `u≡1,−1 (4)` respectively. Indeed remove signs to have units `1 mod 4`. Also `(u,2)=0` locally if `u≡1 (8)` by the second observation with `t=2`; and `(−1,2)=0` already in the field. Since `(3,−2)=0` in the field we have `(3,2)=(3,−1)=H` locally. This determines `(u,2)` for all four odd residues mod 8. The tuple `[H]` is supported at `2R` alone and has value 1 under L by (B).

## 4. All the Jacobi laws simultaneously

For odd positive n set `J(a,n)=0` for nonunits modulo n and `J(a,1)=1`. For `n>1` and `(a,n)=1` (here meaning coprimality), define

```
                  J(a,n) = (−1)^L([(a,n)]_{V(n)}),           (C)
```

where inside square brackets the pair is a quaternion symbol. This distinguishes a side of the symbol by **where it is kept**, not by ordering its entries.

* This depends only on the numerator modulo n by §3; on units it is multiplicative in the first entry. It is also multiplicative in the second: for coprimality to nm, on `V(n) ∩ V(m)` use bilinearity, on `V(n) ∖ V(m)` discard the unit-unit symbol `(a,m)`, and symmetrically on the other difference. The zero cases follow by the unit test.
* For odd positive coprime a,n the only possible support of `[(a,n)]` is `V(a)`, `V(n)` and `2R`, disjoint sets. Its total L-value is 0 by (B), and the last part gives `ε(a) ε(n)`. Hence `J(a,n)J(n,a)=(−1)^{ε(a)ε(n)}`. Likewise for `a=−1,2` the support is confined to `V(n)` and `2R`, so `J(−1,n)=(−1)^{ε(n)}`, and `J(2,n)` is negative exactly at `n≡3,5 (8)`. This includes the modulus-one conventions.
* Let `t>0`, d,n positive odd and `d≡σ n mod 4t`, `σ=±1`. If either symbol `J(t,d),J(t,n)` is zero so is the other. Otherwise on **all** of `V(2t)` the tuples of `(t,d)` and `(t,n)` differ by the tuple of `(t,σ)`, by §3 applied to `σ d/n`. The latter tuple is supported on `V(2t)` and has total L-value zero by (B), as do both original tuples. Outside `V(2t)` these original tuples are supported on `V(d)` and `V(n)` respectively, disjoint from `V(2t)`. Thus `J(t,d)=J(t,n)` even without decomposing t into its dyadic and odd parts.

This proves the stated expansion. One can use the coherent signs in external arguments about an arbitrary model, or deduce consequences in the original language by completeness. One cannot apply induction with J in the formula. In particular no Euler criterion, counting principle, or theorem that positive signs give roots has been shown. For ordinary n the rules recover the usual Jacobi symbol (ordinary finite Euclidean computation on remainders).

## 5. What this buys and what it does not

`notes/z108/COMPLEX.md` §§1–2 now applies with the full simultaneous sign laws to *every* such ring, not only to the specially constructed expansions. For example at `p≡1 (4)` prime every ES answer forces the indicated unit to be negative in **every** expansion obeying the laws. Thus one gets the nonsquare exclusion of `notes/z109/MODEL.md` with coherent signs rather than just the separate exclusion. Explicitly in z109 (G), `J(−t,d)=1`, `J(t,d)=−1` when `n≡1 (4)`, and `J(t,n)=J(t,d)` by the modulus law. This re-derives K with a different classical input. At two coprime positive moduli both `3 mod 4`, a root of one modulo the other forces no root in the reverse direction, even when both are nonstandard. Every ring-language consequence of U together with these sign laws (without extended induction) is already a consequence of U. More generally any finite inconsistent diagram of supplied roots, factorizations and residue tests under these sign laws is impossible. These assertions are not the converse to Smith's standard-prime theorem: a positive sign at a nonstandard prime need not have been shown to imply a square root.

A putative all-squares prime P must have `J(t,P)=1` for every unit t. Since then `P≡1 (4)`, reciprocity gives `J(P,n)=1` at every odd positive n coprime to P in the model. This does **not** by itself yield a contradiction. Indeed the weaker-base examples of `COMPLEX` §3 already accommodate a simultaneous calculus and an all-squares prime. We need information beyond sign coherence, for instance on **which** local classes can be supported at a single nonstandard prime by a global algebra. No computational evidence is used. To replay, the essential checks are the division-corner reduction, the bounded structure constants, the patching over `V(g)`, and the symbol calculation at 2 in §3.

## 6. Beyond signs: separation over finite free algebras

Here is a version that works after passage to the integers of **any fixed ordinary number field**. The first step also applies to variable multiplication tables.

**Lemma.** For any commutative unital R-algebra B free of fixed finite positive rank d over R, any `h>0` in R, the idempotents of `B/hB` separate its distinct maximal ideals.

Take `x+y=1` in B. We construct an idempotent on which x is invertible and on whose complement y is invertible, in `C=B/hB`. This suffices by choosing x and y in the two respective maximals. Begin with the ideal `I=B`; maintain `hB ⊆ I ⊆ B` and `I+yB=B`. Replace I by

```
                           I' = x I² + hB.
```

This lies in I and still sums with yB to B by reduction modulo y. Use only ideals given by R-bases of d elements. For a strict decrease the positive absolute determinant of a basis increases by at least 1: the change matrix has entries in R with nonzero nonunit determinant. Each determinant divides `h^d` by the lower inclusion. At equality the image J of I in C is finitely generated and `J=xJ²`, so `J=J²`. It is generated by an idempotent e: write a finite generator column v as `Mv` with entries of M in J, then `1−e=det(1−M)` annihilates J and `e∈J`. We have `e∈xJ` and `1−e ∈ yC` as desired.

Here termination means a **theorem-rule** argument, not actual convergence of an externally run loop. Details:

* A lattice generated by any fixed number of columns including `h` times the standard basis admits a triangular basis with positive diagonal ≤h and entries bounded by h. Project to the first coordinate, use successive two-column Bézout changes to obtain the positive gcd and zeros (there is a nonzero entry), then do the same on the remaining rows of the kernel columns. At each stage the remaining lattice contains the corresponding h-multiples. Reduce subdiagonal entries by the later columns using division in increasing row order. This is a fixed finite argument. For `I'` use the products of pairs of the given basis elements multiplied by x, and the h-multiples: they span over R by bilinearity.
* At level j the bounded existential state is either a finished idempotent with the two divisibility witnesses in C, or a basis as above defining I with `|det|≥j`. Certify inclusion of `hB`, closure under the d basis elements of B and `I+yB=B` by congruences or rows. In detail the preimages of the h-multiples under the nonsingular basis matrix are bounded by cofactors times h, and after this test membership of other elements only needs coordinates modulo h. All residue representatives for membership, inverses on components and the idempotent use coordinates in `[0,h)`; exact congruence quotients are bounded by the polynomial expressions being divided in absolute-value majorants. Thus all bounds are fixed polynomials in the absolute input magnitudes, including the ring table and identity. Invalid table, h or `x+y=1` data are open guards. The base and successor are consequences of division and Bézout without the desired assertion: for `j` below the determinant keep the basis, otherwise take the step above, using the old basis as well if testing equality by equal determinants. At equality the determinant trick gives the finished data, which persist. At `j=h^d+1` only finished data are possible. This is exactly the bounded-existential induction on theorems of U with all parameters, as in `IE1_DECIDER` §10.

We use this lemma only for separation, not an assertion that individual prime supports are open.

## 7. Descent with bounded ramification

Let L be an ordinary number field, O its integers. Put `B=R⊗_ℤ O`, `E=F⊗_ℚ L`, and let h be a **positive ordinary integer**. Then:

1. `B` is a Prüfer domain with fraction field E. A class in `Br(E)` extending over the local rings at every maximal of `B[1/h]` extends to `B[1/h]` itself.
2. Every such class comes from a central simple algebra over L. In fact its division representative is obtained by scalar extension from L.

**Integral closure.** F has no new algebraic numbers over ℚ: scale to an algebraic integer, use normality of the Bézout domain R, and the ordinary root bound. A monic irreducible polynomial over ℚ remains irreducible over F since the coefficients of a monic factor would be algebraic. Thus E is a field. In the integral basis of O, the coordinates of an element integral over R have denominators dividing `δ=|disc O|`, by trace duality and normality. Write it as `b/δ`, `b∈B`. Replace the coordinates of b by ordinary integers congruent modulo `δ^[L:ℚ]` (meaning δ to the power `[L:ℚ]`). The characteristic polynomial coefficients of the resulting element with denominator δ are still integral over R in the sense that they belong to R: the j-th has denominator `δ^j` and the numerator is an integral polynomial in those coordinates. They are rational, hence ordinary integers. Thus the replacement lies in O. So `b/δ` belongs to B too. This proves that B is the integral closure of R and hence Prüfer (the integral closure of a Prüfer domain in an algebraic extension is Prüfer). In particular finitely generated torsion-free modules are projective, also after localization. This suffices for §1's corner argument, with constant positive rank on a domain replacing freeness.

**Patching.** A nonzero g of `B[1/h]` can be multiplied by a power of h to belong to B. Its norm to R is nonzero and belongs to gB for this integral representative. Distinct maximal ideals of `B[1/h]` containing g contract to primes in B which lie under **distinct** maximals: primes under a common maximal are comparable by the valuation property, so the two localized maximals would agree. Apply §6 at the absolute norm to separate the two by an idempotent, then reduce modulo g and localize. Thus §2's finite partition and gluing work over `B[1/h]`. In spreading a division corner one uses a basis at each local ring, where finite projectives are free. This proves 1.

**Descent.** Take the Azumaya division corner A over `B[1/h]`, of rank `r=d²` there. It is free over `R[1/h]`. In an `R[1/h]`-basis the determinant of

```
           (x,y) ↦ Tr_{E/F} Trd(xy)
```

is `δ^r` times a unit of `R[1/h]`, by the perfect reduced trace pairing and the ordinary trace discriminant. Indeed one can check the determinant ideal locally on `R[1/h]`, where the finite algebra above the local ring is semilocal and A has a free basis of constant rank over it. Every such unit is ordinary rational since its numerator divides an ordinary power of h. Multiply the original basis vectors by one sufficiently large ordinary power of h so their R-span Λ is closed under multiplication, by clearing structure-coefficient denominators. The determinant in this basis is still nonzero ordinary rational. The lattice need not contain 1, but it contains an ordinary multiple of 1 and of each chosen ordinary integral basis element of O in the centre.

Pass to K as in §1. The real factors have the same adjoints as there; on the complex matrix factors use conjugate transpose, with norm squared twice the sum of squared entry moduli (field trace). The product metric, summing squares of factor norms, is submultiplicative. Its determinant is the absolute trace determinant just computed since the adjoint is an involution. Left multiplication by any nonzero lattice vector has nonzero determinant in R on Λ. Thus §1 applies unchanged with ordinary determinant bounds. All multiplication constants are ordinary in the resulting R-basis. The specified ordinary multiples of central basis elements also have bounded norm (their coordinates at all embeddings are ordinary algebraic), hence ordinary coordinates. In the rational span of the ordinary multiplication table we therefore have a unit and a central copy of L. This L-algebra becomes the original division algebra on scalar extension to E, hence is central simple by field descent. This proves 2. In particular at `h=1` the same basis without scaling also descends the integral order, although only the generic assertion will be needed.

## 8. A single functional imposing the ordinary local invariants

Assume from now on that L is totally imaginary. For every maximal M of B take the quotient `W_M=Br(E)/im Br(B_M)` and put `W=∏ W_M`. Use bracket notation as in §3. There exists a homomorphism

```
                       I : W → ℚ/ℤ
```

vanishing on all diagonal classes and realizing the usual local invariant at each ordinary finite place **on the finite-pole part specified below**. No assertion identifying all of `W_M` with a local Brauer group is needed.

Indeed every ordinary finite place v above a rational prime ℓ gives a maximal `M=v B` (writing v also for its ordinary prime ideal). These exhaust the maximals over ℓ by `B/ℓB=O/ℓO`. Ordinary remainders give `R→ℤ_ℓ`, hence a local homomorphism `B_M→O_v` to the completed ordinary integers, and `B_M[1/ℓ]→L_v`. This is not a map on all of E. On the subgroup of `W_M` coming from `Br(B_M[1/ℓ])`, specialization to `Br(L_v)` followed by `inv_v` is well-defined: generic restriction is injective on the source Brauer group by the division corner, and `Br(O_v)=0`. This is the finite-pole part. The ordinary invariant sum on the direct sum of these subgroups agrees with zero on its intersection with the diagonal:

* For a diagonal class C in this direct sum, take h the product of the finitely many ℓ in the support (empty product 1). The class extends at every prime of `B[1/h]`: contract to B and choose an overlying maximal M. If M is outside the support, localize the extension from `B_M`; otherwise localize the extension from `B_M[1/ℓ]`. The contracted prime avoids h.
* By §7, C comes from an ordinary class over L. Its ordinary local invariants are exactly the specializations just described, **including zero off that support**: `B_M[1/ℓ]` contains L since all other ordinary primes are units already, and generic restriction is injective. The sum is zero by ordinary global reciprocity (there are no real places).

Define I on the sum of the two subgroups accordingly, then extend to W by injectivity of the divisible group `ℚ/ℤ`. This constructs a simultaneous functional, not a series over a possibly infinite support.

## 9. Higher reciprocity at variable elements

Fix `m≥2` with a primitive m-th root ζ in L. Write `{a,b}` for the degree-m symbol algebra over E with `X^m=a`, `Y^m=b`, `YX=ζ XY`. Use the usual additive identities (bilinearity, skew symmetry and Steinberg), and the convention for ordinary local invariants in which unramified arithmetic Frobenius with a uniformizer gives `1/m`. For `0≠n∈B` coprime to m and a coprime to n, put

```
             [a/n]_m = ζ^(m I([{a,n}]_{V(n)})).
```

Here `m I` means the exponent modulo m obtained from an m-torsion element of `ℚ/ℤ` by multiplying a representative by m. For unit denominator use 1, also at `a=0`. Coprimality here and below means generating the unit ideal. Then:

* The symbol is multiplicative in both entries and depends on a only modulo n. In particular it is 1 on m-th powers modulo n. Indeed on a localization at M away from m the symbol algebra on two units is Azumaya (étale splitting by adjoining a root of a unit). For `n∈M` and `w=1+nc` one has `{w,n}=−{w,−c}` if c is a unit, by Steinberg. For c a nonunit factor w as `(1+n)(1+n(c−1)/(1+n))`. Thus `{w,n}` vanishes locally in either case. Now use §4's support arguments.
* At ordinary n this gives the ordinary power residue symbol. Reduce a modulo n to an ordinary element (n divides an ordinary nonzero rational integer). The only M in `V(n)` are ordinary, and at these places the unramified Kummer calculation gives the usual Frobenius exponents with the multiplicities of n. Explicitly at v of residue size Q, a unit a and a uniformizer in the second entry, the Frobenius multiplier on the root reduces to `a^((Q−1)/m)`; multiplying the second-entry valuation multiplies this exponent. This also fixes the normalization if using the opposite sign convention for cyclic algebras.
* For nonzero pairwise coprime a,n,m, the ratio `[a/n]_m / [n/a]_m` is the **ordinary** reciprocity correction at the primes above m, computed on the images of a,n in the completions:

```
             ζ^(−m Σ_{v|m} inv_v {a,n}).                    (D)
```

Indeed the full diagonal vanishes under I; away from `V(m)` its only contributions come from the two disjoint supports. At `v|m` the entries are units in `B_M`, so the algebra extends after inverting ℓ and §8 applies. Similarly if a is supported only at the primes over m (e.g. `a=2, m=4`), coprime to n, the same correction gives `[a/n]_m` itself for ordinary nonzero a of that kind. This latter assertion uses the finite-pole condition, not any extension of the specialization through arbitrary denominators.

For example in `R[i]`, coprime odd primary elements α and β (`1 mod (1+i)^3`) of norms both `5 mod 8` cannot both be fourth powers modulo each other. In (D) for `m=4` the correction is `−1`: approximate the two dyadic units by ordinary primary Gaussian integers modulo 32, keeping them mutually coprime by CRT (choose the first nonzero, then the second a unit at its odd factors). The correction is unchanged since ratios congruent to 1 modulo 32 are fourth powers over `ℚ₂(i)` by Hensel at 1. Apply ordinary quartic reciprocity to those two elements. Neither variable element has to be prime. This is only an exclusion, not an assertion that an arbitrary positive symbol supplies a root.

## 10. An all-squares test beyond the rational modulus class

**Corollary.** In U, if `a` is odd and `b≡4 (8)` then **2 has no fourth root modulo `a²+b²`**. Thus at an all-squares odd prime P, in every representation `P=a²+b²` with a odd one has `8|b` (already `4|b` from `P≡1 (8)`; existence follows from the root of `−1` and `MODEL` §4). The congruence on P alone does not distinguish `b≡0,4 (8)` modulo 8: e.g. 17 has the latter, 73 the former.

Take `n=a+bi` in §9, `m=4`, `ζ=i`. A purported root would give `[2/n]_4=1`. At the dyadic place write `n=a(1+it)` with `t=b/a≡4 mod 8`. The factor a contributes trivially in the correction: approximate it by an ordinary odd rational integer modulo 32. The ordinary symbol of 2 at a rational odd denominator is 1 by cancellation of conjugate split primes, and at an inert prime q one has `q−1 | (q²−1)/4`. Thus by §9 it suffices to compute `[2/(1+it₀)]_4` at the ordinary residues `t₀=4,12,20,28` modulo 32. Again Hensel justifies this precision. All four values are `−1`. Here is the full small calculation; for each prime q of the norm, `i≡−1/t₀ mod q`, and e is the discrete log of `2^((q−1)/4)` to this i:

| t₀ | `(q, i mod q, 2^((q−1)/4) mod q, e)` |
|---|---|
| 4 | `(17,4,16,2)` |
| 12 | `(5,2,2,1), (29,12,12,1)` |
| 20 | `(401,20,400,2)` |
| 28 | `(5,3,2,3), (157,28,129,3)` |

The listed primes multiply to `1+t₀²` in each row; trial division through 20 suffices. The sum of the exponents is always 2 modulo 4. This proves the exclusion. No claim that a general P must have a representation failing this test: even an arbitrarily large **fixed** dyadic precision does not replace a nonsquare construction.
