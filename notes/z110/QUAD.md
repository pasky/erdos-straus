# QUAD — standard orders acting on nonstandard ideals

## 0. Checkpoint

Result: For each fixed ordinary m≥3, U proves that a root of Φ_m modulo n>0 coprime to m forces n≡1 mod m; an all-squares prime must have odd multiplicative order at every ordinary modulus.            Label: PROVED rel. z79 Bézout, z84 fixed-rank LLL and ordinary cyclotomic theory.
Scope: Signed discretely ordered rings satisfying U; in particular a fixed-order answer to the fourth/eighth-root questions of Smith (1993), not nonresidue existence for arbitrary odd primes, not either ES decision, not a single assertion with variable m. No priority claim.
Review: cross-model report `data/z110/xreview/REVIEW_QUAD.md` (coverage per report).
Triage: BARRIER-SCOPED (fixed-order test for U; applies also to IE₁⁻ and IE₁).
STATUS delta: none.

Inputs: `notes/z83/IE1_DECIDER.md` §10 for U and the comparison of theories; `notes/z79/IE1_BASE.md` §4 and `notes/z84/IE1_ALGO.md` §§4–4.1 for Bézout, division and LLL. Compare the passage to ordinary integral lattices in `notes/z109/MODEL.md` §2. Here the determinant need **not** be standard. The ordinary algebra used below includes irreducibility of cyclotomic polynomials, Galois correspondence, Smith normal form and lying over for integral extensions.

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

**Lemma.** Let R be such a model. Let A be a fixed ordinary order of rank d in a totally imaginary number field F. Suppose `n>0` and there is a unital map `A → R/nR`. Then for **each ordinary** `h≥2` coprime to n there exists a nonzero ordinary ideal J of A such that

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

Apply z84 §4 LLL to `B₀`, obtaining a basis B with determinant `±n`. Let `g_i` be its Gram–Schmidt lengths. Then `g₁≥(n/C)^{1/d}` and `g_{i+1}≥g_i/√2`, while `∏ g_i=n`. Hence all `g_i` are bounded above and below by ordinary positive constants times `n^{1/d}`. Size reduction gives the same upper bound for every column length. Each `T_j` preserves L. Consequently

```
                       T_j B = B S_j
```

with `S_j` over R. In fact **all S_j are ordinary**: entries of `B⁻¹` are `O(n^{-1/d})` by cofactors, entries of B are `O(n^{1/d})`, and the `T_j` are fixed. Here and only here the constants in these estimates need be ordinary, not elements depending on n.

The simultaneous equations `T_j X=X S_j` are ordinary homogeneous linear equations. By integer Smith normal form and torsion-freeness of R, B is an R-linear combination of ordinary integral solutions. Reducing the coefficients of that combination modulo h gives an ordinary integral solution B' congruent to B modulo h. It is nonsingular since its determinant is coprime to h. The signs of the determinants agree: `B' B⁻¹` commutes with every multiplication matrix and hence is multiplication by a nonzero element of `K⊗F` (evaluate on 1). Its determinant is positive as above. Thus `|det B'|≡n (h)`. The ordinary image lattice of B' is an ideal J by the same equations. This proves the lemma.

## 3. Fixed orders and the dyadic question

**Theorem.** For each fixed ordinary `m≥3`, in U,

```
     n>0,  (m,n)=1,  n | Φ_m(z)     ⇒     n≡1 (m).
```

Apply §2 to `A=ℤ[ζ_m]`, `h=m`, evaluating `ζ_m` at z. In the **ordinary finite** quotient A/J, the cyclic group generated by `ζ_m` acts freely off zero: for `1≤j<m`, `1−ζ_m^j` divides m in A by `∏_{j=1}^{m−1}(1−ζ_m^j)=m`, and m is invertible there. Thus `|A/J|≡1 (m)`, proving the implication. It is universal with the divisibility witnesses supplied (or use division for the ordinary residues), and first-order completeness suffices for provability. No primality or factorization of n is required. At a prime not dividing m this applies in particular to an element of exact order m by the cyclotomic factorization in the residue field.

For every **fixed ordinary** `r≥1`, if n is odd and `x^{2^r}≡−1 (n)` then `n≡1 (2^{r+1})`. Thus U, IE₁⁻, IE₁ and IΔ₀ exclude fourth roots of `−1` at `n≡5 (8)`, eighth roots at `n≡9 (16)`, and `2^r`-th roots when `2^r∥n−1`. This answers the explicit fourth-root question in Smith, NDJFL 34 (1993), Question 5.3, and the eighth-root case discussed on p. 430 (`data/z66/ie1/smith1993_NDJFL_quadres_fulltext.md`, lines 560,268). The local OCR of the generalization in Q5.3 reads `m = 2 r s` with s odd; we state the generalization for **n−1**, matching the examples, not as a verbatim quotation. The literal even modulus `2^r s` for `r≥2` would already be excluded modulo 4; `r=1,n=2` would be false. No claim about subsequent literature.

## 4. Every ordinary odd-order restriction

**Corollary.** If all units are square at an odd prime P in a model of U, P is infinite and for every ordinary m≥2 its residue modulo m has **odd** order. In particular `2^r | P−1` for every ordinary r, and also `ℓ|P−1` for every ordinary Fermat prime ℓ.

Indeed ordinary odd primes have nonsquares by ordinary finite counting. Put `k=R/PR`, a field of characteristic zero by Bézout and infinitude. It contains a copy of every fixed number field obtained from ℚ by successive quadratic extensions: at each step take a root of the image of the radicand. For `m≥3` let H be the odd-order subgroup of `(ℤ/m)×` and take `F=ℚ(ζ_m)^H`. This field has a tower of the required kind, and is totally imaginary since complex conjugation is not in H and the Galois group is abelian. Put `A=ℤ[ζ_m]^H`, an order (clear ordinary denominators in a basis). Apply §2 to its embedding into k with `h=m`.

Every simple A-module factor of the ordinary finite quotient A/J is a finite field as A-module, of some cardinal Q prime to m. Extend the corresponding map from A into an algebraic closure of this finite field to `ℤ[ζ_m]` by lying over. The image w of ζ has order exactly m by the product identity in §3. Since `∏_{j∈H}(X−ζ_m^j)` has coefficients in A, `w^Q` belongs to `{w^j:j∈H}`. Thus `Q mod m∈H`, and multiplying over the ordinary composition series gives `P mod m∈H`. The case `m=2` is immediate.

In Smith's notation `P=1+ab`, a odd and b a power of 2 in the divisor sense, this forces b infinite whenever such a decomposition is given: all ordinary powers of 2 divide b. The existence of that decomposition in IE₁ is reported by Smith (pp. 429–430); no use of conservation for the displayed power predicate is needed. The fixed-rank proof does **not** take `m=2b` or count roots of nonstandard order.

**Limitation.** Congruences at ordinary moduli alone cannot decide the main question. Even in elementary extensions of true arithmetic one can have an infinite prime congruent to 1 at every ordinary modulus (ordinary Dirichlet and compactness), with nonsquares. Nor does §2 give a model of U realizing the all-squares hypothesis. The missing step is to treat arithmetic data of unbounded complexity at the same prime, or produce a countermodel closed under all the local searches of `notes/z105/CLOSURE.md` §§19–25.

**Replay.** No computation. Check the determinant bounds and simultaneous integral lift in §2, then only ordinary finite quotients in §§3–4.
