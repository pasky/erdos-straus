# Reciprocity without a computed character

## 0. Result

Result: Every signed model R of U has trivial Azumaya Brauer group and admits a simultaneous expansion by all the Jacobi laws of z108 COMPLEX §1, including its extra modulus law. Label: PROVED rel. the inputs below; independent audit pending.
Scope: External expansion in the original ring structure; no induction in the expansion, definability, uniqueness, detection of all nonsquares, general nonsquare existence, or ES decision.
Review: cross-model, `data/z110/xreview/REVIEW_BRAUER.md` (coverage and verdict there).
Triage: BARRIER-BROAD
STATUS delta: Logic, §2 item 4: a U-countermodel must even admit a coherent Jacobi calculus on all odd moduli. No nontriviality assertion at a general odd prime.

Inputs: `notes/z83/IE1_DECIDER.md` §10 for U and conservation; `notes/z79/IE1_BASE.md` §§4,8 for Bézout and (Sep) (bounded row and divisor certificates; hence in U); `notes/z84/IE1_ALGO.md` §4.1 for fixed-rank positive Gram LLL in U. IOpen supplies the integer part of the ordered real closure by Shepherdson's criterion. Classical algebra is used externally: Artin–Wedderburn, the real closed classification of central simple algebras, basic Azumaya algebra and module theory, and `Br(ℤ)=0` (Brauer–Hasse–Noether, unramified at every finite place). No global class field theory for the nonstandard field is assumed. The rank-bounding idea builds on `notes/z109/MODEL.md` §2, which handles unimodular forms, not multiplication. The target sign laws are **those specified** in `notes/z108/COMPLEX.md` §1. No literature priority claim.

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

`notes/z108/COMPLEX.md` §§1–2 now applies with the full simultaneous sign laws to *every* such ring, not only to the specially constructed expansions. For example at `p≡1 (4)` prime every ES answer forces the indicated unit to be negative in **every** expansion obeying the laws. Thus one gets the nonsquare exclusion of `notes/z109/MODEL.md` with coherent signs rather than just the separate exclusion. At two positive primes both `3 mod 4`, a root of one modulo the other forces no root in the reverse direction, even when both are nonstandard. More generally any finite inconsistent diagram of supplied roots, factorizations and residue tests under these sign laws is impossible. These assertions are not the converse to Smith's standard-prime theorem: a positive sign at a nonstandard prime need not have been shown to imply a square root.

A putative all-squares prime P must have `J(t,P)=1` for every unit t. Since then `P≡1 (4)`, reciprocity gives `J(P,n)=1` at every odd positive n coprime to P in the model. This does **not** by itself yield a contradiction. Indeed the weaker-base examples of `COMPLEX` §3 already accommodate a simultaneous calculus and an all-squares prime. We need information beyond sign coherence, for instance on **which** local classes can be supported at a single nonstandard prime by a global algebra. No computational evidence is used. To replay, the essential checks are the division-corner reduction, the bounded structure constants, the patching over `V(g)`, and the symbol calculation at 2 in §3.
