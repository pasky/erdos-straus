# A constant Pell test that excludes every rational mark

## 0. Result

Result: No nonstandard signed U-model has a unital ring map to ℚ, or even to any finitely generated field of characteristic zero. In fact its positive norm-one Pell group for 2 has **no nonzero homomorphism to ℤ**.
Label: PROVED via the z75 Pell window argument and, for U and IE₁⁻, z83 conservation; absolute for IE₁ subject to the ordinary inputs; further algebraic-field exclusions rel. ordinary height results as indicated in §4.
Scope: A necessary test for U and thus for IE₁⁻ and IE₁. Applies also to a map with nonzero kernel and rational, not necessarily integral, values. Not a construction of a U-model, not a solution of ES or of its provability question.
Review: cross-model, `data/z111/xreview/REVIEW_PELL.md` (coverage there).
Triage: BARRIER-BROAD (logic: rational or small-field marks)
STATUS delta: none; FRONTIER logic screen. Any proposed nonstandard U-model admitting a unital map to ℚ fails the constant Pell window or the single filtered halving search of §1.

**Inputs and motivation.** Use signed rings, as in z83 `IE1_DECIDER.md` §10 (U, the equivalence on `∀E₁` sentences, and bounded ring certificates). The group quotient calculation below can use z110 `UNITS.md` §1, but we need only z75 `IE1_ES.md` §2, the one fixed Pell window; compare `IE1_PUSH2.md` and z77 `IE1_NONPID.md` for the group of growth scales. A prompt for the test was the rational anchor in the method of z111 `GHOST.md` and its distinction between the marks: a rational anchor need not map to the ordinary integers even at one fixed prime, so the elementary coprime-cofactor obstruction at an integral mark does not directly apply to it. We do not use the validity of any proposed model. No priority claim. All arguments replay on paper.

| Screen (`FRONTIER.md` §4 and `data/z58/screens/`) | Application |
|---|---|
| F1 odd squares | The theorem is about **nonstandard rings**, not positive answers on any input class. |
| F2 numerator 8 | No numerator-dependent inference or claim of a solution, including at 131 or 241. |
| F3 composite zeros | No inference to positive witnesses at composites. |
| F4 restricted zeros | No assertion on the restricted menus; a Pell test of the ambient arithmetic only. |

## 1. Two requirements

Let R be a signed discretely ordered ring satisfying `IOpen`. Put `ε=3+2√2`, and write

```
    G = { X+Y√2 : X,Y∈R,  X>0,  X²−2Y²=1 }.
```

We work in the formal quadratic algebra; no irreducibility over the fraction field is needed. The two evaluations at the positive and negative root in the ordered real closure are positive and inverse to one another; the pair of evaluations determines the coefficients. Multiplication and inversion stay within the group. We use the ordinary Pell fact `G(ℤ)=ε^ℤ`.

We need just:

* **IW₂:** for `n≥1`, there is such a pair with `Y≥0` and `n<X≤7n` (a harmless adjustment of the initial bound of the z75 window).
* **H:** for any `X,Y>0` with `X²−2Y²=1`, there is a positive pair A,B with

```
          A²−2B²=1,     Y=B C,     C>0,     5∤C,      4∤B.            (1)
```

The second is a genuine bounded existential search with an open guard. `A≤X`, `B,C≤Y` suffice (with ordinary quotient witnesses for remainders). It is not the existence of an internally coded path of halvings.

**U proves both.** For the first, run the z75 induction with these bounds directly. Start at `X=3,Y=2` for `n=1`, retain a solution with `X>n+1` and otherwise multiply by ε when `X=n+1`: `n+1<3X+4Y≤7(n+1)` since `0≤Y<X`. Here is a proof of H. In a model with the window, any `γ∈G` and ordinary `k≥1` admit a decomposition

```
                     γ = ε^a β^k,     a∈ℤ,   β∈G.                    (2)
```

Indeed invert γ if necessary to put `γ≥1` in the positive embedding. Take an integer part of `γ^{1/k}` in the real closure (Shepherdson). The window gives β with size between fixed positive ordinary multiples of `γ^{1/k}`: its size lies between its X-coordinate and twice that coordinate. Thus `γ/β^k` and its inverse are bounded by ordinary constants depending on k, so both coefficients are ordinary. Use the ordinary Pell fact. The same argument shows the residue of a mod k is unique: a k-th root of an ordinary Pell unit has both evaluations ordinarily bounded, hence is ordinary itself. We need no induced internal logarithm.

For `k=2` the second coordinate of a square is `2XY`, divisible by 4, since Y is even by squares mod 4. Multiplication by ε toggles this second-coordinate test between 0 and 2 modulo 4 since X is odd. Thus a pair with `4|Y` is a square in G. For `Y>0`, its positive square root `A+B√2` has `0<B<Y`, `Y=2AB`; `5∤A` since `−2` is nonsquare modulo 5. This is the key retained information in division by two.

Now in **IE₁** take the least positive B such that `A²−2B²=1`, `Y=B C`, `5∤C`, with the bounds above (without the last test `4∤B`). This is `LE₁` with parameters, available there (Wilmers' least-number result, as used in z110 RISE §2; `IE₁` and `IU₁` are equivalent by reversing a bounded interval); the initial pair works. If `4|B` the preceding square root decreases B, multiplying C only by a number prime to 5. This contradiction proves H. Transfer only H, a `∀E₁` sentence, by z83 §10. In particular no induction in an expanded sign or exponent language is needed.

## 2. A nonordinary exponent is forced

Use (2) to define the **external** residue homomorphism `λ:G→Ẑ`, by the exponent modulo each ordinary k. Uniqueness gives compatibility and additivity. We have `λ(ε)=1`. For any ordinary `m>1` take k a multiple of the exponent of the finite unit group of `(ℤ/m)[√2]`. Then the reduction of γ modulo m is the reduction of `ε^a` for `a≡λ(γ) (k)`. Indeed R has exactly the ordinary residues modulo m, and β reduces to a unit. In particular if `λ(γ)` is the diagonal integer n then **at every ordinary modulus** both coordinates of γ match `ε^n`.

**Theorem.** Under `IOpen+IW₂+H` in any nonstandard R, `λ(G)≠ℤ` (the diagonal copy).

*Proof.* Suppose the image is diagonal. By the window take a γ of infinite size. Dividing by the ordinary unit `ε^{λ(γ)}` leaves an infinite unit of exponent 0. Write it as `X+Y√2`, with `Y>0` divisible by every ordinary power of 5. Apply H. By (1), B is still divisible by every ordinary power of 5: C is invertible modulo each. So the ordinary unit matching `A+B√2` must have second coordinate zero, since an ordinary integer divisible by all `5^j` is zero. But the same match holds modulo 4, contradicting (1). ∎

Thus the window, even together with fixed-power extraction, cannot carry the whole content of the descent. The obstruction uses **one** coefficient coprimality at 5, not a complete factorization into prime powers.

## 3. No map to a finitely generated field

**Corollary.** For such R, `Hom(G,ℤ)=0`. For any homomorphism f, (2) gives `f(γ)=λ(γ) f(ε)` in `Ẑ`. If `f(ε)≠0` this puts every `λ(γ)` in the intersection of `ℚ` with `Ẑ` inside the finite adeles, which is ℤ. Otherwise all values of f vanish. ∎

Suppose `φ:R→F` is any unital ring map to a field of characteristic zero. Choose a root of 2 in `F'=F(√2)` and evaluate Pell units there using φ. This is a homomorphism from G to `F'×` taking ε to the same ordinary unit in `L=ℚ(√2)` (embedded via the chosen root).

If F is finitely generated over ℚ there is a homomorphism `F'×→ℤ` nonzero on ε. To see it, take the norm to `L(T)` for a finite transcendence basis T of `F'/L`, then the leading-coefficient homomorphism to `L×` in a monomial order (on quotients use the ratio). Finally project to ℤ by a homomorphism nonzero on ε: the ordinary unit group has rank one, and that projection extends since the group of principal fractional ideals is a subgroup of a free abelian group, hence free. The first map raises ε to a positive ordinary power. This contradicts the corollary.

This argument does not require the kernel of φ to be nonzero, a chosen input to have any particular image, or a family of compatible maps to ordinary local fields. It rules out, for example, the **single rational anchor** even if separate exceptional marks are p-adic. It also rules out purely transcendental fields of arbitrary rank by the same leading-coefficient argument (use one compatible monomial order on every finite subset). No exclusion of general characteristic-zero residue fields follows: the target multiplicative group need not admit such a projection.

## 4. Even an algebraic image requires small heights

Let F now be algebraic over ℚ. We show that `F'=F(√2)` contains non-torsion elements of arbitrarily small absolute logarithmic Weil height. In particular it cannot have the Bogomolov property. Thus one may not use even an arbitrary abelian extension of ℚ (relative to Amoroso–Dvornicich, the positive height gap in `ℚ^ab`, since √2 is already abelian). Likewise one cannot use a totally real algebraic extension of ℚ, by Schinzel's height bound, since adjoining √2 preserves total reality.

Take `γ∈G` with nonintegral profinite exponent and write α for its image. If α and ε are multiplicatively independent modulo torsion, for each ordinary large k use (2), and by ordinary pigeonhole take `1≤m≤⌈√k⌉` and integer r with `r≡ma (k)` and `|r|≤⌈√k⌉`. Indeed compare the first `⌈√k⌉+1` multiples of a modulo k in `⌈√k⌉` intervals. Then `α^m ε^{−r}` is non-torsion and has a k-th root in `F'`. Its root has height at most `(m h(α)+|r| h(ε))/k`, tending to zero.

Otherwise `α^A ε^B=1` for ordinary integers `A≠0,B`, after killing torsion. Then `A λ(γ)+B` is nonzero in `Ẑ` by the intersection argument of §3. Choose a prime ℓ where the component has finite valuation v. Take `k=ℓ^n`, `n>v`; (2) implies `ε^{Aa+B}` has a k-th root in `F'`. Since `(Aa+B,k)=ℓ^v`, ordinary Bézout gives a k-th root there also for `ε^{ℓ^v}`. These are non-torsion with heights tending to zero. ∎

This argument asserts no height bound on a variable element **of R** and no failure of any specific field without a height gap. It is an obstruction on a putative ordinary algebraic *target*.

## 5. What a replacement for the rational mark would require

**Valued marks.** Suppose `F` has a valuation trivial on ℚ with residue field a finitely generated extension of ℚ, or an algebraic extension of ℚ having the height gap of §4 after adjoining √2. If the value group Γ satisfies `⋂_{k≥1} kΓ=0` (ordinary k), then **there is no** unital map `R→F` for the nonstandard rings of §2. There is no assumption that the image consists of integral elements at this valuation. For example iterated Laurent series in finitely many variables over ℚ cannot replace the rational mark.

Indeed extend the valuation to `F'=F(√2)`; its value group still has trivial intersection (the old group has finite index, so multiply a hypothetical infinitely divisible value by that index). The chosen square root is a unit. The residual extension is either trivial or obtained by adjoining √2: if the residual polynomial is split, its roots are simple, so each extension embeds locally into the henselization, an immediate extension; if not, use the degree bound. Every Pell unit of §3 now has value in `kΓ'` for all k by (2), since ε and its inverse are integral over ℚ. Thus **on G** there is a reduction homomorphism to the multiplicative group of the residue field, preserving ε and all of (2). The arguments in §3 or §4 apply to this homomorphism alone, giving a contradiction.

**A forced tower.** In particular suppose instead that a map into a field F of characteristic zero does exist and ℚ is relatively algebraically closed in F. Choose γ as in §4 and write `a_k∈{0,…,k−1}` for its exponent modulo k. Then its image α in `F'=F(√2)` is transcendental over `L=ℚ(√2)`. In fact L is relatively algebraically closed in F′ by regularity in characteristic zero. If α were algebraic, (2) would put α and all the corresponding roots β in L. The exponent argument of §3 would already be contradictory just for this γ (apply the unit projection there to its identities for all k).

Consequently F′ contains a copy over L of the tower

```
    L(T_k),          T_m = ε^{(a_n−a_m)/m} T_n^{n/m}        (m | n),
```

where `T₁=α` and `T_k` is the image of the unique β in (2) for the representative `a_k`. The uniqueness follows from positivity, and it gives the displayed compatibility before taking images. These are rational function fields and each indicated extension has degree `n/m`. The exponent profile is **not** an ordinary integer, so these compatibilities do not admit a simultaneous choice of nonzero L-values (again §3). Thus simple transcendence of the new mark is not the whole requirement. A rational function field itself, even in arbitrarily many indeterminates, is different from this direct limit of rational function fields.
