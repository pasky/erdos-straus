# QUAD — standard orders acting on nonstandard ideals

## 0. Checkpoint

Result: U forces the fixed cyclotomic congruences, hence the dyadic part of P−1 infinite at an all-squares prime P; a relative norm descent and Stepanov argument force the odd part infinite subject to a 2-adic unit hypothesis.            Label: PROVED rel. the inputs below for §§1–5,7; CONDITIONAL on 2-Leopoldt for §§6,8 as specified.
Scope: Signed discretely ordered rings satisfying U; a fixed-order answer to the fourth/eighth-root questions of Smith (1993), not nonresidue existence for arbitrary odd primes, not either ES decision, not a single assertion with variable cyclotomic order. No priority claim.
Review: cross-model report `data/z110/xreview/REVIEW_QUAD.md` (coverage per report).
Triage: RECORD candidate (logic); priority unchecked, no record claim outside the repository.
STATUS delta: proposed §2 item 4 — For each fixed m≥3, U proves n|Φ_m(z), (n,m)=1, n>0 ⇒ n≡1 mod m. Thus in an all-squares model P−1 has infinite dyadic part; the odd part is infinite too conditional on 2-Leopoldt for the ordinary pure fields of §8 (also uses ordinary Dirichlet GRH).

Inputs: `notes/z83/IE1_DECIDER.md` §10 for U and the comparison of theories; `notes/z79/IE1_BASE.md` §4 and `notes/z84/IE1_ALGO.md` §§4–4.1 for Bézout, division and LLL. Compare the passage to ordinary integral lattices in `notes/z109/MODEL.md` §2. Here the determinant need **not** be standard. The ordinary algebra used below includes irreducibility of cyclotomic polynomials, Galois correspondence, Smith normal form and lying over for integral extensions. §§5–8 also use ordinary Dedekind ideal theory, ray class field theory, Dirichlet's unit theorem, and the classical prime number theorem in progressions under Dirichlet GRH (external unrefereed Lean check as reported in `notes/z84/LIT_SCOUT.md` §2). No nonstandard prime counting. For the input in §6 see the exact injectivity assumption there; the December 2026 announcements listed in `notes/z99/LIT_UPDATE.md` §§1,6 are **not** taken as a verification of that assumption.

**Screen (`FRONTIER.md` §4, `data/z58/screens/`).** This is a §4.18 attack via *necessary* conditions at one prime. Neither a positivity proof by reciprocity (§4.9) nor an ordinary-input adversary is being used.

| Test | Scope |
|---|---|
| F1 odd squares | The root implication works for composite moduli as well. A square >1 cannot be the putative prime. |
| F2 numerator 8 (131, 241) | No positive statement about any numerator. |
| F3 composite zeros | No primality inference from existence or absence of a particular ES witness. |
| F4 restricted zeros | No `(★)`, `R₈` or other chart hit required or asserted. |

## 1. Why the quantifiers matter

Use U in the language of ordered arithmetic, with signed presentation as usual. `IE₁ ⊢ ES` iff `U ⊢ ES` by the bounded-existential conservation theorem of z83 §10 (credited there to Kaye): sorted ES witnesses have ordinary fixed polynomial bounds. By `notes/z108/COMPLEX.md` §§2–2.1 and `notes/z109/MODEL.md` §§2–3,5–6, a model of U with an odd prime P at which every unit is square would refute that provability: for `P≡3 (4)` already `−1` is nonsquare, and for `P≡1 (4)` an ES triple yields a unit t with both signs nonsquare. This use of conservation is for **ES**, not for the assertion `∀p (odd prime → ∃t unit ∀y y²≢t (p))`. The latter displayed assertion is not a `∀E₁` search. We work directly in arbitrary models of U.

## 2. A transfer lemma for ordinary orders

**Lemma.** Let R be such a model. Let A be a fixed ordinary order of rank d in a totally imaginary number field F. Suppose `n>0` and there is a unital ring homomorphism `A → R/nR`. Then for **each ordinary** `h≥2` coprime to n there exists a nonzero ordinary ideal J of A such that

```
                           |A/J| ≡ n (h).
```

This is an external conclusion, with no counting in R. In particular J is not asserted to lift the given map, nor to have a norm bounded independently of h.

**Proof.** Write `K=Frac(R)`. The only elements of K algebraic over ℚ belong to ℚ. Indeed a suitable ordinary integer multiple of any such element is integral over ℤ, so belongs to R by Bézout (write a reduced fraction in a monic equation). The ordinary polynomial root bound and discreteness make this multiple an ordinary integer. Thus an ordinary irreducible polynomial remains irreducible over K: coefficients of a monic factor are algebraic over ℚ. In particular `K⊗F` (tensor over ℚ) is a field. In a real closure of K, the scalar extension of F is a product of d/2 copies of the quadratic extension by i: factor an ordinary defining polynomial, which has no real roots. Hence the determinant norm of every nonzero element of `K⊗F` is **positive**.

Fix an ordinary integral basis of A starting with 1 (the copy of ℤ is primitive). Write `T_j` for the multiplication matrices of the basis elements. Extend the map to `R⊗A → R/nR` (tensor over ℤ). Its kernel L in `R^d` has explicit basis

```
               n e₀,   e_j − z_j e₀   (1≤j<d),
```

where `z_j` lift the indicated images. Write `B₀` for this column matrix; `det B₀=n`. For any nonzero `a∈L`, multiplication by a sends `R^d` into L, so its matrix factors as `B₀Y` with Y integral over R (entries in R). Thus

```
             n ≤ N(a) ≤ C · ‖a‖^d
```

with an ordinary constant C, by positivity, discreteness and the fixed determinant polynomial. Use the ordinary Euclidean norm in the displayed coordinates, computing lengths in the real closure.

Apply z84 §4 LLL to `B₀`, obtaining `B=B₀U₀` with `U₀∈GL_d(R)`, hence an R-basis of L with determinant `±n`. Let `g_i` be its Gram–Schmidt lengths. Then `g₁≥(n/C)^{1/d}` and `g_{i+1}≥g_i/√2`, while `∏ g_i=n`. Hence all `g_i` are bounded above and below by ordinary positive constants times `n^{1/d}`. Size reduction gives the same upper bound for every column length. Each `T_j` preserves L. Consequently

```
                       T_j B = B S_j
```

with `S_j` over R. In fact **all S_j are ordinary**: entries of `B⁻¹` are `O(n^{-1/d})` by cofactors, entries of B are `O(n^{1/d})`, and the `T_j` are fixed. Here and only here the constants in these estimates need be ordinary, not elements depending on n.

The simultaneous equations `T_j X=X S_j` are ordinary homogeneous linear equations. By integer Smith normal form and torsion-freeness of R, B is an R-linear combination of ordinary integral solutions. Reducing the coefficients of that combination modulo h gives an ordinary integral solution B' congruent to B modulo h. It is nonsingular since its determinant is coprime to h. The signs of the determinants agree: `B' B⁻¹` commutes with every multiplication matrix and hence is multiplication by a nonzero element of `K⊗F` (evaluate on 1). Its determinant is positive as above. Thus `|det B'|≡n (h)`. The ordinary image lattice of B' is an ideal J by the same equations. This proves the lemma.

**Sign variant.** Even for general F one can preserve the sign. Use `|N(a)|` in the lower bound. On the ordinary space of solutions of the intertwiner equations there exists an ordinary integral point C whose determinant has the sign of `det B`: a point over the real closure of K is supplied by B, transfer to ℝ by real closed fields, approximate the coordinates in an ordinary integral solution basis by rationals using strictness, and scale by a positive integer. Add `htC` to B' with a large ordinary positive t. This preserves the equations and congruence and gives the desired sign. We will not need this variant.

## 3. Fixed orders and the dyadic question

**Theorem.** For each fixed ordinary `m≥3`, in U,

```
     n>0,  (m,n)=1,  n | Φ_m(z)     ⇒     n≡1 (m).
```

Apply §2 to `A=ℤ[ζ_m]`, `h=m`, evaluating `ζ_m` at z. In the **ordinary finite** quotient A/J, the cyclic group generated by `ζ_m` acts freely off zero: for `1≤j<m`, `1−ζ_m^j` divides m in A by `∏_{j=1}^{m−1}(1−ζ_m^j)=m`, and m is invertible there. Thus `|A/J|≡1 (m)`, proving the implication. It is universal with the divisibility witnesses supplied (or use division for the ordinary residues), and first-order completeness suffices for provability. No primality or factorization of n is required. At a prime not dividing m this applies in particular to an element of exact order m by the cyclotomic factorization in the residue field.

For every **fixed ordinary** `r≥1`, if n is odd and `x^{2^r}≡−1 (n)` then `n≡1 (2^{r+1})`. Thus U, IE₁⁻, IE₁ and IΔ₀ exclude fourth roots of `−1` at `n≡5 (8)`, eighth roots at `n≡9 (16)`, and `2^r`-th roots when `2^r∥n−1`. This answers the explicit fourth-root question in Smith, NDJFL 34 (1993), Question 5.3, and the eighth-root case discussed on p. 430 (`data/z66/ie1/smith1993_NDJFL_quadres_fulltext.md`, lines 560,268). The local OCR of the generalization in Q5.3 reads `m = 2 r s` with s odd; we state the generalization for **n−1**, matching the examples, not as a verbatim quotation. The literal even modulus `2^r s` for `r≥2` would already be excluded modulo 4; `r=1,n=2` would be false. The original PDF and subsequent literature were not checked.

## 4. Every ordinary odd-order restriction

**Corollary.** If all units are square at an odd prime P in a model of U, P is infinite and for every ordinary m≥2 its residue modulo m has **odd** order. In particular `2^r | P−1` for every ordinary r, and also `ℓ|P−1` for every ordinary Fermat prime ℓ.

Indeed ordinary odd primes have nonsquares by ordinary finite counting. Thus `(P,m)=1` for every ordinary m≥2. Put `k=R/PR`, a field of characteristic zero by Bézout and infinitude. It is quadratically closed: the hypothesis covers all nonzero elements, and 0 has root 0. It contains a copy of every fixed number field obtained from ℚ by successive quadratic extensions: at each step take a root of the image of the radicand. For `m≥3` let H be the odd-order subgroup of `(ℤ/m)×` and take `F=ℚ(ζ_m)^H`. This field has a tower of the required kind, and is totally imaginary since complex conjugation is not in H and the Galois group is abelian. Put `A=ℤ[ζ_m]^H`, an order (clear ordinary denominators in a basis). Apply §2 to its embedding into k with `h=m`.

Every simple A-module factor of the ordinary finite quotient A/J is a finite field as A-module, of some cardinal Q prime to m. Extend the corresponding map from A into an algebraic closure of this finite field to `ℤ[ζ_m]` by lying over. The image w of ζ has order exactly m by the product identity in §3. Since `∏_{j∈H}(X−ζ_m^j)` has coefficients in A, `w^Q` belongs to `{w^j:j∈H}`. Thus `Q mod m∈H`, and multiplying over the ordinary composition series gives `P mod m∈H`. The case `m=2` is immediate.

In Smith's notation `P=1+ab`, a odd and b a power of 2 in the divisor sense, this forces b infinite whenever such a decomposition is given: all ordinary powers of 2 divide b. The existence of that decomposition in IE₁ is reported by Smith (pp. 429–430); no transfer of this existence assertion to U is needed. The fixed-rank proof does **not** take `m=2b` or count roots of nonstandard order.

**Limitation.** Congruences at ordinary moduli alone cannot decide the main question. Even in elementary extensions of true arithmetic one can have an infinite prime congruent to 1 at every ordinary modulus (ordinary Dirichlet and compactness), with nonsquares. Nor does §2 give a model of U realizing the all-squares hypothesis. The missing step is to treat arithmetic data of unbounded complexity at the same prime, or produce a countermodel closed under all the local searches of `notes/z105/CLOSURE.md` §§19–25.

## 5. Descending an element, not just its rational norm

The congruence transfer in §2 did not track relative norms. Even for a fixed number field, moving a principal ideal without its generator would lose precisely the information needed here. The following supplies that information **up to ordinary units**.

**Ray lemma (PROVED relative to the stated ordinary inputs).** Suppose P is an all-squares odd prime of R. Let F be a fixed ordinary totally imaginary field of degree d, A its full integer ring, `S=A⊗R`, and let `α∈S` satisfy

```
              N(α)=P,      |σ(α)| ≍ P^{1/d}   at all embeddings σ.
```

As before the bounds on the ratios are by ordinary positive constants in the real closure; absolute values use complex modulus. For every ordinary integer `h≥2`, the image of α in `(A/hA)× / image(A×)` has **odd order**. Reduction of S here is to `A/hA` by ordinary division in R, and α is invertible there by its norm. The `A×` in the conclusion means ordinary units, not units of S.

*Proof.* First, `S/αS=k` canonically as an R-algebra. Multiplication by α has determinant P, so its cokernel is killed by P by the adjugate formula. The rank modulo P is exactly `d−1`: otherwise there are two independent left null rows over k, which can be completed to an invertible matrix there and lifted entrywise over R. The resulting product has two rows divisible by P, impossible by taking determinants. Thus this quotient is one-dimensional over k and has an identity. Its map on A embeds F into k, since every nonzero ordinary element has nonzero ordinary norm.

Let L/F be the ordinary maximal 2-power subextension of the ray class field modulo `hA` (finite part, no real places), `e=[L:F]`, `E=O_L`, `T=E⊗R`. Extend the embedding of F to L in k by a tower of quadratic extensions. Write J for the kernel of the resulting homomorphism `T→k`. As in §2, J has a balanced R-basis B of `de` columns with determinant `±P` and all multiplication matrices ordinary in that basis. Obtain the ordinary matrix B' as in §2, congruent modulo h, with image an ordinary ideal J' of E of norm prime to h.

Fix an ordinary F-basis of L. Let D be the fractional A-ideal of relative determinants of E, i.e. generated by determinants of e elements in these coordinates. For each selection I of e columns from B, write `d_I` for the relative determinant in the same coordinates (over `F⊗K`, where `K=Frac(R)`). Then

```
                       Σ_I S d_I = α (D⊗R).                       (5.1)
```

Indeed, the columns generate J over S since they already generate it over R. As an S-module T is finite projective of rank e by base change. Localize at any maximal ideal of S. Where α is invertible, `J=T` locally since `T/J=S/αS`. Else choose a local basis of T; the surjective row to `S/αS` has a unit entry locally. By an invertible change it is reduction of the first coordinate, so a basis for its kernel scales just that coordinate by α. Taking top exterior powers proves (5.1), since the determinant ideal of T is the base change of D. All these modules lie in their ambient vector spaces: R is torsion-free over ℤ and `F⊗K` and `L⊗K` are fields by §2.

Now `c_I=d_I/α` belongs to `D⊗R` and is in fact **ordinary**. Every column of B has length `O(P^{1/(de)})`, so the relative coordinates, which are fixed linear forms, are of that size at each embedding. Thus `|σ(d_I)|=O(P^{1/d})`, and balance of α bounds every `|σ(c_I)|` by an ordinary constant. The ordinary embedding matrix on a ℤ-basis of D is invertible, so every R-coordinate is bounded and ordinary. Moreover the `c_I` generate D over A. Otherwise the quotient by their span, a nonzero finitely generated abelian group, would stay nonzero after tensoring with R (use ordinary division for the finite cyclic factors), contradicting (5.1).

The matrix `B' B⁻¹` is multiplication by a scalar `λ∈(L⊗K)×` by the commutant argument. Hence **all** the relative minors `d'_I` of B' satisfy

```
                  d'_I = β c_I,        β = α N_{L⊗K/F⊗K}(λ).
```

One nonzero `c_I` shows `β∈F`. The ordinary determinant ideal of J' is therefore `βD`, so the relative ideal norm of J' is `(β)` and `β∈A`. Here the ordinary determinant-ideal formula follows by localizing at each prime of A: the valuation of the ratio of determinant ideals is the length of `E/J'` there, the sum of ideal exponents weighted by residue degrees. Also `d'_I−d_I∈h(D⊗R)` by multilinearity. Since the `c_I` generate D and D is invertible, `β≡α mod hS`.

By ordinary Artin reciprocity the ideal norm of J' has trivial image in `Gal(L/F)`: it is prime to h and each norm of a prime above a prime of A raises Frobenius to its residue degree. Thus `(β)` has odd order in the ray class group. Raising to that odd power gives a generator congruent to 1 modulo `hA`, differing from the corresponding power of β by an ordinary unit. This proves the ray lemma. The crucial bounded quantities were the **ratios of minors** in (5.1); ordinary coefficients of an unbalanced generator would not follow.

## 6. Removing the unit ambiguity (conditional)

Write `G{2}` for the maximal 2-primary quotient of a finite abelian group. Assume for this F the following ordinary **2-Leopoldt** input, in unit form:

```
      lim_j A×/(A×)^{2^j}  →  lim_j (A/2^j A)×{2}    is injective.     (L₂)
```

Limits are inverse limits, with the natural continuous map. This is the usual 2-adic unit injectivity (rank version together with the injection on 2-primary roots of unity: use Dirichlet's unit theorem and the local 2-adic logarithm on sufficiently deep principal units). No induction in R about units or p-adic functions is involved.

If α of §5 also satisfies `α≡1 mod 2^j S` for all ordinary j, then for **every** ordinary odd prime ℓ, its residue in `(A/ℓA)×` has odd order. Indeed apply §5 with `h=2^jℓ` for all j. On the two 2-primary quotients at `2^j` and at ℓ there is an ordinary unit mapping to 1 and to the class of α, respectively. These are nested nonempty closed conditions on the compact group on the left of (L₂), since every map to a finite abelian 2-group factors through that completion. Their intersection maps trivially on the right, so it consists of the identity. This proves the assertion. **Not** deduced from the complex Schanuel check or mere finiteness of the ordinary ideal class group.

## 7. A finite-field obstruction (unconditional)

**Lemma.** For all sufficiently large ordinary `N=2^r`, let ℓ be a prime with

```
               ℓ≡−1 (2N),     N^{9/4} ≤ ℓ ≤ 2N^{9/4}.
```

For **every** `w∈𝔽_ℓ×`, some root x of `X^N=w` in `𝔽_{ℓ²}` has `1−x` zero or of even multiplicative order.

*Proof.* Since `ℓ≡3 (4)`, write `w=ε v^N` with `ε=±1` and v in the odd-order subgroup of `𝔽_ℓ×`. The N roots are `vu` with `u^N=ε`. All these **u** lie in the norm-one group in `𝔽_{ℓ²}` since `2N|ℓ+1`. Suppose all `1−vu` are nonzero of odd order. Then

```
      f(u)=(1−vu)^{ℓ−1}=(u−v)/(u(1−vu)),     f(u)^M=1,   M=(ℓ+1)/N.
```

Indeed `u^ℓ=u⁻¹` and the odd part of `ℓ+1` divides M. None of the u are poles or zeros of f. If `v=±1`, the function simplifies to `±1/u`; the values cannot all have odd order since ratios include an element of order N. So assume `v²≠1`.

Here are the Stepanov details. Use ordinary integer parameters

```
          D=A=⌊√N⌋,       B=⌊D/5⌋,       C=⌊DN/(10M)⌋.
```

Since `M≍N^{5/4}`, for large N we have `ABC>D(A+D)`, `AB≤M`, `A<N`, `A+BN<ℓ`, `D<ℓ` and `A+BN+2CM<DN`. Over `𝔽_{ℓ²}` seek

```
             Q(X) = Σ_{i<A,j<B,k<C} c_{ijk} X^{i+jN} f(X)^{kM}
```

with indices nonnegative. For `Δ=X(X−v)(1−vX) d/dX`, applying `Δ^t` to a summand multiplies its monomial by a polynomial of degree ≤2t, by logarithmic differentiation and induction. At the specified u replace `X^{jN}` by `ε^j` and `f(X)^{kM}` by 1 **after** differentiation. Making the resulting polynomial identically zero for each `0≤t<D` costs at most `Σ_{t<D}(A+2t)≤D(A+D)` linear conditions, so nonzero coefficients exist.

The resulting rational function is not identically zero. Take the least k with a nonzero coefficient. Its polynomial `Σ c_{ijk} X^{i+jN}` has vanishing order at v at most `AB−1`: the exponents are distinct modulo ℓ, and the first AB powers of `X d/dX` evaluated at `v≠0` give a Vandermonde system. The function f has a simple zero at v, so all higher k terms have strictly higher valuation there. On the other hand each u is a zero of Q of order ≥D since the differential multiplier is nonzero there and `D<ℓ`. Clearing by `[X(1−vX)]^{(C−1)M}` gives a nonzero polynomial of degree ≤`A+BN+2CM<DN` with at least DN zeros counted with multiplicity. This is impossible.

## 8. Smith's odd factor

**Theorem (CONDITIONAL on (L₂) for the indicated ordinary fields; rel. §5 and ordinary Dirichlet GRH).** In a U-model with an all-squares odd prime `P=1+ab`, `a,b>0`, a odd, b dyadic (no odd divisor greater than 1), **a and b are both infinite**. For the conclusion that a cannot be a given ordinary integer it suffices to assume (L₂) for the fields generated by roots of irreducible `X^N+a·2^e`, `0≤e<N`, for one sufficiently large ordinary power of two N as below. Smith asks about both factors on p. 430; §4 did not require (L₂) for b.

*Proof.* Suppose a ordinary. For a sufficiently large ordinary `N=2^r` choose ℓ as in §7, `ℓ>a`. This uses the classical Dirichlet GRH bound `ψ(X;2N,−1)=X/φ(2N)+O(√X log²(2NX))` at the two endpoints, subtracting also `O(√X log² X)` for prime powers. Only ordinary inputs occur. In U we can write

```
                         b=2^e s^N,    0≤e<N.
```

Indeed for fixed N the alternative search on positive b returns an odd divisor >1 with cofactor, or this decomposition, an open bounded-witness test by finite cases. In IE₁ in the absence of an odd divisor minimize `t>0` in `b=s^N t` by bounded-existential leastness (Smith 1993 §2, Wilmers). The cofactor has no odd divisor >1; unless among `{2^e:0≤e<N}`, N successive halvings replace s by `2s` and decrease t. Transfer the alternative search by z83 §10, not the leastness assertion. The resulting s is infinite, dyadic, thus divisible by every ordinary power of two and not by ℓ.

The ordinary polynomial `X^N+a·2^e` must be irreducible over ℚ. Otherwise a monic integral factorization would factor `1+a·2^e s^N=P` by evaluating the reciprocal polynomials at s, with both absolute values infinite since both constant terms before reversal are nonzero. Put `F=ℚ(A)` for a root A, a totally imaginary field. In `S=O_F⊗R`,

```
                       α=1−As,         N(α)=P.
```

It is balanced since all conjugates of A have the same ordinary nonzero absolute value. It is 1 at every ordinary dyadic precision. By §6, modulo ℓ it has odd order. Every root y of `X^N=−a·2^e` in the algebraic closure of `𝔽_ℓ` is the image of A under a map from `O_F` (start on `ℤ[A]`, then use lying over). Hence **all** `1−ys` have odd order. But `ys` ranges over the roots of `X^N=−ab` modulo ℓ, a nonzero right side. This contradicts §7.

**Scope.** The §8 argument really uses ordinary a; both the defining field and every rank are fixed before LLL is invoked. It does not show existence of a dyadic split in every U-model, nor that the two infinite factors cannot occur. Even the unconditional §4 and conditional §8 together are not a nonsquare at every odd prime.

**Replay.** No computational input. Check §2's determinant bounds and lift, §5's relative minor identities and §7's inequalities; the only nonstandard uses of LLL are fixed rank.
