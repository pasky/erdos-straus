# QUAD — standard orders acting on nonstandard ideals

## 0. Checkpoint

Result: At an all-squares odd prime P in U, P−1 has infinite dyadic divisibility and a divisor >1 coprime to any prescribed ordinary integer, and the pro-2 group away from 2 and P is a free pro-2 product with a dihedral quotient (§§10–13); in Smith's dyadic split both factors are infinite, and in IE₁ the odd factor has an infinite prime divisor.
Label: PROVED rel. z79 `IE1_BASE` §4 Bézout, z84 `IE1_ALGO` §4 LLL in U, z83 `IE1_DECIDER` §10 conservation and the ordinary inputs below. §8 (odd factor, coprime divisor) and the §9 nonstandard prime use also Chang Corollary 11, the latter also Wilmers. No GRH or Leopoldt assumption. §§10–13: PROVED rel. also internal z110 `BRAUER` §§1–2,6–7 at `03abc1e43`, `HOLZER` §3 at `5a54c535f` and the ordinary inputs in §10, separately from §§5–9. §§14–17: PROVED rel. §§10–11 and, where specified, the two properties of internal z110 `FIBRES` at `8ff5c523b` (additional inputs listed in §14). §18: PROVED rel. z109 `MODEL` §2 and ordinary Minkowski, independently of the pro-2 results. §§19–20: PROVED rel. same inputs as §§14–17 (also Wilmers for the IE₁ application). §21: CONDITIONAL on an all-squares U-model with the indicated prime-preserving true-arithmetic embedding; rel. §§10–11, `BRAUER` §7 and `FIBRES` part 2. No claim about the prior status of the resulting conditions over ℚ.
Scope: Signed discretely ordered rings satisfying U; a fixed-order answer to the fourth/eighth-root questions of Smith (1993), not nonresidue existence for arbitrary odd primes, not either ES decision, not a single assertion with variable cyclotomic order. §§10–17 and §§19–21 are structure/tests under an all-squares hypothesis not known consistent: even §13's splitting at every ordinary prime is not a contradiction. §18 is a separate U-theorem without that hypothesis. No priority claim.
Review: cross-model reports `data/z110/xreview/REVIEW_QUAD.md`, `data/z110/xreview/REVIEW_QUAD2.md` (coverage per report; both through §9 at `6b4eaf5c7`, through §13 at `fb32767b7`, §§14–15 at `7d2e2585b`, §§16–20 at `1a6d2096c`, relative where indicated to (F),(I). §21 at `8a6eb648d`: first report light review only (`de6f26870`), second ACCEPT (`424bf1aa1`). Not audits of the z110 inputs).
Triage: RECORD candidate (logic §§2–9); §§10–21 separately BARRIER-SCOPED (tests for the all-squares programme); priority unchecked, no record claim outside the repository.
STATUS delta: proposed §2 item 4 — For each fixed m≥3, U proves n|Φ_m(z), (n,m)=1, n>0 ⇒ n≡1 mod m. At a hypothetical odd all-squares prime P, if P−1=ab with a odd and b dyadic then b is infinite; a is infinite too (rel. also ordinary class field theory, Kummer theory and Chang Corollary 11), and in IE₁ has a nonstandard prime divisor (rel. also Wilmers).

Inputs: `notes/z83/IE1_DECIDER.md` §10 for U and the comparison of theories; `notes/z79/IE1_BASE.md` §4 and `notes/z84/IE1_ALGO.md` §§4–4.1 for Bézout, division and LLL. Compare the passage to ordinary integral lattices in `notes/z109/MODEL.md` §2. Here the determinant need **not** be standard. The ordinary algebra used below includes irreducibility of cyclotomic polynomials, Galois correspondence, Smith normal form and lying over for integral extensions. §§5–8 also use ordinary Dedekind ideal theory, ray class field theory, Dirichlet's unit theorem, elementary Kummer theory, the local tame inertia relation and (only to produce ordinary auxiliary primes in §8) Chang's ordinary least-prime bound cited there. The exact prime input sufficing in §8 is: for arbitrarily large ordinary `N=2^r` some prime `ℓ≡−1 mod 2N` satisfies `ℓ≤N^{49/20}`. No nonstandard prime counting. Thanks to the director for independently highlighting norm coherence of the unit corrections and pointing out the Chang substitution. §6 replaces a single-field 2-Leopoldt hypothesis by a direct argument in a tower. No general Leopoldt theorem is claimed or invoked.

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

## 6. Removing the unit ambiguity in a tower

Write `G{2}` for the maximal 2-primary quotient of a finite abelian group and `Ê(F)=lim_j O_F×/(O_F×)^{2^j}` for the pro-2 completion of the ordinary units (inverse limits). For a single α in §5 there exists `η∈Ê(F)` matching α in `(O_F/hO_F)×{2}` simultaneously at all ordinary h. Indeed §5 matches any finite list using one common multiple; these are closed conditions on a compact group by Dirichlet's unit theorem. If `α≡1` at every ordinary dyadic precision then η maps trivially into the pro-2 completions of all dyadic local unit groups, by ordinary Chinese remaindering at powers of 2. Injectivity of this localization at a single field would suffice to remove η. We do **not** assume it.

**Tower lemma (ordinary number fields).** Suppose

```
       F₀=ℚ,      F_r=ℚ(A_r),    [F_r:ℚ]=2^r,     A_r^{2^r}∈ℚ×,
                         A_{r+1}²=t_r A_r,        t_r∈ℚ×.
```

If `η_r∈Ê(F_r)` are norm compatible and each maps trivially to the pro-2 completion of `∏_{v|2} O_{F_r,v}×`, all `η_r=1`. Recall that `Ê(ℚ)={±1}`.

**Proof.** The point is to take moments in the *embedding* direction, not to assume the fields are Galois or contain a cyclotomic tower. We include the Kummer and compatibility details. Fix an algebraic closure of ℚ containing the tower, a dyadic decomposition group `D₂⊂G=Gal(ℚbar/ℚ)`, compatible primitive `2^j`-th roots of unity and the corresponding cyclotomic character `χ:G→ℤ₂×`. Put `X_r=Hom(F_r,ℚbar)` and `M_r=ℤ₂(1)[X_r]`, the free module on the embeddings with G acting by permutation and also multiplying by χ. Transition maps send each basis element to its restriction, thus summing coefficients above each embedding.

For clarity, each `η_r` supplies a continuous 1-cocycle `d_r:G→M_r` up to coboundary. Represent its level j by a unit `ε_j` and take `u_{τ,j}^{2^j}=τ ε_j` at each embedding τ. The cocycle modulo `2^j` has coordinates

```
                         g(u_{g⁻¹τ,j}) / u_{τ,j}
```

in roots of unity, identified additively by the chosen generators. The cocycle identity is immediate. One may choose compatible roots since `ε_{j+1}=ε_j δ_j^{2^j}` with `δ_j` a unit: impose `u_{τ,j+1}²=u_{τ,j} τδ_j`. Changes of representatives and roots affect only a coboundary modulo each `2^j`, hence a coboundary in the inverse limit by compactness of `M_r` (the possible corrections modulo successive powers give nested nonempty closed subsets). If the cocycle is a coboundary then each `ε_j` has a `2^j`-th root in `F_r`: adjust to an equivariant tuple of roots and use the stabilizer of the inclusion embedding. Such a root is a unit by integrality in both directions. Thus the construction detects `η_r`.

Dyadic triviality lets us choose `d_r` zero on `D₂`. Indeed at level j the units `ε_j` are `2^j`-th powers in every dyadic completion (local units modulo `2^j`-th powers form a finite 2-group; use the local unit filtration or Hensel on sufficiently deep principal units). Each `D₂`-orbit of embeddings therefore has a tuple of equivariant roots: take a local root fixed by the stabilizer at one embedding and translate. These algebraic roots may be viewed in the chosen algebraic closure via the place defining `D₂`. Thus the restriction is a coboundary at each level, and again use compactness. This normalization of the cocycle is **unique**: `M_r^{D₂}=0` since an open subgroup fixes the finite set of embeddings and still has infinite cyclotomic image. Multiplying the roots over all embeddings above each τ gives the cocycle of the norm, up to coboundary, by the displayed formula. By uniqueness the normalized `d_r` are exactly compatible. Also `d₀=0`, since the units `±1` of ℚ inject into the dyadic local pro-2 group.

Index `X_r` by `i mod 2^r` via `A_r↦ζ_{2^r}^i A_r`. The restriction maps reduce i by the given relations. The G-action on the inverse limit `ℤ₂` of these index sets is affine:

```
                   i ↦ κ(g)+χ(g)i,
```

where `κ(g)` records `g(A_r)/A_r` at all levels. Regard the compatible coefficient lists of `d_r(g)` as the masses of a `ℤ₂`-valued measure `μ_g` on the residue classes in `ℤ₂`. Integrate a continuous `ℤ₂`-valued function by locally constant approximation; the masses are integral so uniform errors stay bounded by the same 2-adic errors. The moments `c_m(g)=∫i^m dμ_g` are continuous in g, by the same uniform approximation. They detect all coefficients: if every moment vanishes then so do integrals of integer-valued rational polynomials (clear denominators). Modulo 2, `binom(i,2^j)` is the j-th binary digit by Lucas and continuity. Products of such polynomials and their complements therefore detect the mass of each residue class modulo 2. All masses are even; divide the measure by 2 and repeat, giving zero.

If some `d_r` is nonzero choose the least m with `c_m` not identically zero. Then `m≥1` since `d₀=0`. The cocycle identity, the affine action and the binomial theorem give

```
            c_m(gh)=c_m(g)+χ(g)^{m+1} c_m(h),        c_m|D₂=0.
```

For every odd prime ℓ the character χ is unramified there, so `c_m` restricts on inertia to a homomorphism, killing wild inertia. Conjugation by an arithmetic Frobenius acts on this homomorphism's values by `ℓ^{m+1}` by the cocycle equation, but by ℓ by the tame inertia relation. Hence the values vanish, since `ℓ^{m+1}≠ℓ` and `ℤ₂` is torsion-free.

The image of `g↦(c_m(g),χ(g)^{m+1})` in the affine group `ℤ₂⋊ℤ₂×` is pro-2 and unramified outside 2 at finite places. The image of `D₂` must be the whole image. Otherwise some finite 2-group quotient has proper image of `D₂` by compactness, hence an index-two subgroup containing it. This would give a quadratic field unramified at all odd primes and split at 2; none of `ℚ(i),ℚ(√2),ℚ(√−2)` qualifies, and these exhaust the possibilities by the quadratic discriminant formula. Thus `c_m=0`, a contradiction proving the tower lemma.

**Consequence.** In such a tower, suppose for each `r≥1` there are balanced `α_r∈O_{F_r}⊗R` as in §5, of the same norm P, with `α_r≡1` at all ordinary dyadic precisions and `N_{F_{r+1}/F_r}(α_{r+1})=α_r`. Then every `α_r` has odd order modulo every ordinary h. Indeed the compact nonempty sets of matching pro-2 units above map into each other by norms, since norms commute with reduction (use the determinant on the finite projective module, also after scalar extension). At level zero use `η₀=1`, forced by dyadic triviality. Choose a coherent sequence by compactness: for a finite set of constraints start at its highest index and norm down. The tower lemma makes all corrections trivial. This conclusion requires the entire ordinary tower, not a single level of any large fixed degree.

## 7. A finite-field obstruction (unconditional)

**Lemma.** For all sufficiently large ordinary `N=2^r`, let ℓ be a prime with

```
               ℓ≡−1 (2N),     ℓ ≤ N^{49/20}.
```

For **every** `w∈𝔽_ℓ×`, some root x of `X^N=w` in `𝔽_{ℓ²}` has `1−x` zero or of even multiplicative order.

*Proof.* Since `ℓ≡3 (4)`, write `w=ε v^N` with `ε=±1` and v in the odd-order subgroup of `𝔽_ℓ×`. The N roots are `vu` with `u^N=ε`. All these **u** lie in the norm-one group in `𝔽_{ℓ²}` since `2N|ℓ+1`. Suppose all `1−vu` are nonzero of odd order. Then

```
      f(u)=(1−vu)^{ℓ−1}=(u−v)/(u(1−vu)),     f(u)^M=1,   M=(ℓ+1)/N.
```

Indeed `u^ℓ=u⁻¹` and the odd part of `ℓ+1` divides M. None of the u are poles or zeros of f. If `v=±1`, the function simplifies to `±1/u`; the values cannot all have odd order since ratios include an element of order N. So assume `v²≠1`. If `M<N/3`, the N inputs u must map to at most M values; each fibre has size at most two by the nonconstant quadratic rational formula (clear the denominator). This is already impossible.

Here are the Stepanov details for `M≥N/3`. Use ordinary integer parameters

```
          D=A=⌊√N⌋,       B=⌊D/5⌋,       C=⌊DN/(10M)⌋.
```

Here `N/3≤M≤2N^{29/20}`, so `C≫N^{1/20}` and `ℓ=MN−1≫N²`. Thus for large N we have `ABC>D(A+D)`, `AB≤N/5<M`, `A<N`, `A+BN<ℓ`, `D<ℓ` and `A+BN+2CM≤A+2DN/5<DN`. Over `𝔽_{ℓ²}` seek

```
             Q(X) = Σ_{i<A,j<B,k<C} c_{ijk} X^{i+jN} f(X)^{kM}
```

with indices nonnegative. For `Δ=X(X−v)(1−vX) d/dX`, applying `Δ^t` to a summand multiplies its monomial by a polynomial of degree ≤2t, by logarithmic differentiation and induction. At the specified u replace `X^{jN}` by `ε^j` and `f(X)^{kM}` by 1 **after** differentiation. Making the resulting polynomial identically zero for each `0≤t<D` costs at most `Σ_{t<D}(A+2t)≤D(A+D)` linear conditions, so nonzero coefficients exist.

The resulting rational function is not identically zero. Take the least k with a nonzero coefficient. Its polynomial `Σ c_{ijk} X^{i+jN}` has vanishing order at v at most `AB−1`: the exponents are distinct modulo ℓ, and the first AB powers of `X d/dX` evaluated at `v≠0` give a Vandermonde system. The function f has a simple zero at v, so all higher k terms have strictly higher valuation there. On the other hand each u is a zero of Q of order ≥D since the differential multiplier is nonzero there and `D<ℓ`. Clearing by `[X(1−vX)]^{(C−1)M}` gives a nonzero polynomial of degree ≤`A+BN+2CM<DN` with at least DN zeros counted with multiplicity. This is impossible.

## 8. Smith's odd factor

**Theorem (PROVED relative to the §0 inputs).** At an all-squares odd prime P in a U-model, for each fixed ordinary positive integer M there is a divisor `d>1` of `P−1` with `(d,M)=1`. In particular if `P=1+ab`, `a,b>0`, a odd, b dyadic (no odd divisor greater than 1), **a and b are both infinite**. This addresses Smith's question about both factors on p. 430. Infinitude of b already followed from §4. If a were ordinary take `M=2a`; d would be odd and divide b.

*Proof.* Suppose the divisor assertion fails for M, which we can take even. Write `S₀` for its finite set of ordinary prime divisors. For each fixed ordinary `N=2^r` write

```
              P−1=a_r s_r^N,      a_r=∏_{q∈S₀} q^{e_{r,q}},     0≤e_{r,q}<N.
```

Here is the justification **in U**. On a positive input b the alternative search returns a divisor >1 coprime to M with cofactor, or such a decomposition of b, a bounded open test by ordinary finite cases. In IE₁ in the absence of a coprime divisor minimize `t>0` in `b=s^N t` by bounded-existential leastness (Smith 1993 §2, Wilmers). No `q^N` for `q∈S₀` divides t or we could replace s by `qs`. Remove at most `N−1` copies of each q from t; what remains is coprime to M, hence 1. Transfer the alternative search by z83 §10, not the leastness assertion. In IE₁ itself this transfer is unnecessary. At `r=0` use `N=1`, `a₀=1`, `s₀=P−1` (so `A₀=−1`, `α₀=P` below).

Each `s_r` is infinite and divisible by every ordinary power of 2 (use §4 and the ordinary bound on the exponent of 2 in `a_r`; a failure would bound the exponent in `P−1` by ordinary finite divisions). Moreover

```
           a_{r+1}=a_r t_r^N,        s_r=t_r s_{r+1}²,
```

with `t_r` an ordinary positive integer. Indeed the ratio of the two a's is the N-th power of `s_r/s_{r+1}²`, hence this last fraction is rational by §2. Ordinary valuations and the residue ranges of the exponents now give both assertions.

For each `r≥1` the ordinary polynomial `X^N+a_r` must be irreducible over ℚ. Otherwise a monic integral factorization would factor `1+a_r s_r^N=P` by evaluating the reciprocal polynomials at `s_r`, with both absolute values infinite since both constant terms before reversal are nonzero. Choose roots `A_r` with `A₀=−1`, `A_{r+1}²=t_r A_r`. For `F_r=ℚ(A_r)`, totally imaginary at `r≥1`, put

```
                  α_r=1−A_r s_r,            N(α_r)=P.
```

These are balanced since all conjugates of `A_r` have the same ordinary nonzero absolute value. They are 1 at every ordinary dyadic precision. Relative norms to the preceding fields take `α_{r+1}` to `α_r` by multiplying the two signs. Thus §6 applies.

Now take sufficiently large ordinary `N=2^r`. Set `q=2N ∏_{3≤p≤√log N} p` (ordinary primes p). Chang, *Short character sums for composite moduli*, author's preprint Corollary 11 (`sources/lit2026/chang-short-character-sums-composite-moduli.txt:162–164,3258ff`; internal source audit `reviews/pointwise-size-step1-review.md:442–477`) gives a prime `ℓ≡−1 mod q`, hence `ℓ≡−1 mod 2N`, with `ℓ<q^{12/5+o(1)}≤N^{49/20}`. Indeed `q=N^{1+o(1)}`, `−1` is a unit and `max_{p|q} log p=o(log q)`; the corollary imposes no squarefreeness or exceptional-zero exclusion. Padding keeps `log rad(q)≍√log N` by the ordinary prime number theorem, avoiding the degenerate printed `log log rad(q)` of Theorem 10 at the bare power of two. We cite the corollary, not a reconstruction from the individual zero-free regions. No effective onset is claimed. Thus §7 applies, and `ℓ≥2N−1>M` for large N (here M is the **fixed support bound** of §8, not §7's quotient), so `ℓ∤P−1` by the supposed failure. Every root y of `X^N=−a_r` in the algebraic closure of `𝔽_ℓ` is the image of `A_r` under a map from `O_{F_r}` (start on `ℤ[A_r]`, then use lying over). These N roots are distinct since `ℓ∤N a_r`. By §6 **all** `1−y s_r` have odd order. But `y s_r` ranges over the roots of `X^N=1−P` modulo ℓ, a nonzero right side. This contradicts §7.

**Optional alternative, not used.** Under Dirichlet GRH one can instead take `N^{9/4}≤ℓ≤2N^{9/4}` in §7 (a subwindow for large N). The ordinary bound `ψ(X;2N,−1)=X/φ(2N)+O(√X log²(2NX))` at both endpoints leaves a main term of order `N^{5/4}` against `O(N^{9/8} log² N)` error, including removal of prime powers. This gives another route to the required input, with no assertion of an unconditional prime in this narrower interval.

**Scope.** The divisor theorem gives a U consequence for each fixed ordinary M by completeness, with the all-squares hypothesis retained, not an assertion that the resulting sentence is `∀E₁`. It does not supply a nonstandard prime divisor in U, exclude two infinite factors, or show existence of a dyadic split in every U-model. The fields used in §§2–8 and the ranks at each invocation of LLL are ordinary. Norm coherence, the inverse limit and the moment argument are **external**, not encoded sequences in the arithmetic. Neither ES nor unrestricted nonsquare existence has been deduced.

## 9. Two strengthenings and the missing uniformity

**Nonstandard prime (PROVED relative also to Wilmers' PA initial segment theorem as reported in `notes/z76/IE1_BREAK.md` §4 and `data/z66/ie1/dAquino1997_NDJFL_tennenbaum_fulltext.md`).** In an **IE₁** model, P as above forces `P−1` to have a nonstandard prime divisor. Otherwise all its prime divisors are ordinary. Take a nonstandard element H of a nonstandard PA initial segment C. Then `D=gcd(P−1,H!)` lies in C and is divisible by all of those primes. Indeed ordinary primes divide `H!` computed in C. If `D>1`, its largest prime divisor in C is also prime in the full model by initiality, hence ordinary by assumption. Thus in either case the prime divisors of `P−1` lie in a fixed finite set. This contradicts §8: take M to be their product; a divisor >1 coprime to M has a prime divisor in IE₁ by leastness on its divisors >1. The nonstandard prime necessarily divides a in Smith's split since b has no odd divisor >1. This is a statement about nonstandard models, not about ordinary primes.

**Power-class version (PROVED with §§4–7, not using the progression theorem).** Suppose in a U-model with such P one has `P−1=a_r s_r^{2^r}` for every ordinary r, with `s_r∈R` positive, `a_r` ordinary positive, **without** a common support restriction. Then **every** prime ℓ in the window of §7 for any sufficiently large ordinary `N=2^r` must divide `P−1`. Indeed absorb ordinary N-th powers in `a_r` into `s_r` so every ordinary exponent is below N. The compatibility calculation of §8 still applies (for adjacent levels take the union of their two finite supports), as do irreducibility, balance, and the tower lemma. At any ℓ in the window not dividing `P−1` the same contradiction follows. In particular with the §8 progression input there are infinitely many ordinary prime divisors. This test does not exclude `P≡1 mod h` at all ordinary h, and the reduction to ordinary fields fails if some required power class of `P−1` has no ordinary representative.

## 10. A moving-prime test: the full pro-2 group

**Theorem.** Suppose P is an all-squares odd prime of R. Put `K=Frac R`, `A=R[1/(2P)]`. Then the maximal pro-2 quotient G of the étale fundamental group of `Spec A` has the following **free pro-2 product** presentation:

```
              G = ⟨c⟩ * ⟨x⟩ * ⟨τ⟩ ≅ C₂ * ℤ₂ * ℤ₂.
```

Here c is a conjugate of complex conjugation from the given ordering. The image of `Gal(ℚ₂bar/ℚ₂)` under ordinary dyadic specialization equals the first two factors taken together, and is already the image of dyadic inertia. The last generator τ comes from inertia at P in the sense defined below. Choices of base points are understood up to conjugacy. The discriminant here is **not** ordinary. A consequence (§13) is an infinite dihedral quotient with a cyclic tower invisible at **every ordinary prime** over `K(√−P)`, not just at a prescribed finite list.

**Inputs for §§10–13.** Internal `notes/z110/BRAUER.md` §§1–2,6–7 (`03abc1e43df295e0784077a54b35f2c8a7876013`, division corner, local patching, ordinary-pole descent; `data/z110/xreview/REVIEW_BRAUER.md`, review pin `dac670581`) and `notes/z110/HOLZER.md` §3 (`5a54c535f925eae14dbca0563b3d649017c68f97`, ternary isotropy with supplied roots; `data/z110/xreview/REVIEW_HOLZER.md`, clarification of `467966872` used at the first §§10–13 pin). Standard external algebra: finite étale fundamental groups, Galois crossed products, cyclic-algebra residue formula, corestriction and its base-change property, ordinary Brauer–Hasse–Noether, integral closure of Prüfer domains in algebraic extensions, complete DVR ramification, pro-2 Frattini, and open-subgroup Kurosh and H² additivity for free pro-2 products. The dihedral quotient was also obtained independently by the director. We give the arguments for the ring-specific comparisons. They do not use §6's tower lemma or Chang.

**Local convention.** For any prime element p of R put `V=R_{(p)}`, `J=⋂_{j≥1} p^j V` (ordinary j), `W=V[1/p]`. This V is a valuation ring with principal maximal ideal. Every element of V outside J is an ordinary power of p times a V-unit. So J is prime, `D=V/J` is a DVR, W is local with maximal ideal J (`J=pJ`), `W/J=Frac D`, and V is the inverse image of D in W. By specialization at p on the punctured spectrum we mean the map

```
            W → Frac D → H_p = Frac(completion of D).
```

For ordinary p, `H_p=ℚ_p` by ordinary remainders. For P the residue field is the quadratically closed field k of §4, characteristic zero. The local maximal pro-2 Galois group of `H_P` is `ℤ₂` and all inertia: every finite Galois 2-extension is totally tamely ramified, hence cyclic, and the field contains all 2-power roots of unity by Hensel, with extensions obtained by extracting 2-power roots of the uniformizer. These are ordinary complete DVR facts, applied **after** passing through J.

**Filling a pole.** If an Azumaya algebra over W splits after the indicated specialization to `H_p`, its generic class extends over V. Indeed reduce its free module and multiplication to `Frac D`. In the completion fix a splitting to matrices. Approximate the matrix units by elements over `Frac D`, to positive valuation precision in every matrix coordinate. These elements form a basis, with integral multiplication and identity coefficients over D (integral in the completion and in the fraction field); their reduction gives the matrix algebra. Lift the basis over the residue field of W to a W-basis. The coefficients lie in V by the inverse image description, and the canonical Azumaya determinant is a V-unit by the same reduction. This gives the required order. In particular at P every algebra splitting over a finite étale 2-group torsor over W meets the criterion: after specialization the splitting field can be taken cyclic of 2-power degree, and every element is a norm. Indeed norms cover the value group by total ramification (the norm of an even-degree radical of the uniformizer is minus the uniformizer), and every unit is a power of the degree by Hensel and the residue hypothesis. This last assertion is about `H_P`, not K.

## 11. One relation and the dyadic image

**Generators.** The quadratic characters of G are the square classes of A-units by Kummer (2 invertible and `Pic A=0` by Bézout). They have basis `−1,2,P`: a unit is `±2^i P^j` with ordinary integer exponents since its numerator divides an ordinary power of `2P`; independence follows by signs and the two local valuations. The three generators may initially be taken as real complex conjugation `c₀`, a dyadic element x detecting 2 and killing `−1`, and a generator τ of the P-inertia image from §10 (meaning the image of a generator). At 2, `P≡1 (8)` is a square and `−1,2` are independent; at P all units are squares in `H_P`. Thus the values on the three square classes give the identity matrix and these elements generate by Frattini.

**Central obstruction.** Restriction to `⟨c₀⟩` detects `H²(G,𝔽₂)`, continuous cohomology. Here are details avoiding any assumption on cohomological versus Azumaya Brauer groups. A cocycle factors through a finite quotient Q of G. The connected finite étale Q-torsor T over A gives a crossed product over A with this sign cocycle. It is Azumaya (check after étale trivialization of the torsor) and its class is killed by 2, as can also be checked over K by the ordinary crossed-product rule and injectivity for Bézout rings (`BRAUER` §1). Restriction zero on `⟨c₀⟩` implies splitting over the real closure of K. At P the algebra extends across the pole by §10. Thus it extends over `R[1/2]` (primes under `(2)` avoiding 2 were already covered, since they avoid P) by `BRAUER` §7(1) with ordinary base field ℚ, and comes from a rational algebra by §7(2). This rational class is zero. At each odd ordinary prime ℓ its specialization splits since the order over `R[1/2]` maps to the ordinary local integers. To compare with the rational algebra, spread that algebra out after inverting an ordinary integer, use generic injectivity over the corresponding localization of R, and specialize to `ℚ_ℓ`. At infinity the real splitting likewise tests the ordinary real class. This leaves only 2, so use ordinary reciprocity. Therefore the crossed product splits over A by the same injectivity.

For clarity, this splitting kills the **pro-2** obstruction itself. Write the split algebra as `End_A(M)` with M free of rank `|Q|`. Then M as a T-module is a line (after trivializing the torsor the idempotent summands are permuted transitively). The crossed-product operators act semilinearly on M with exactly the stipulated sign cocycle. On `M⊗_T M` their squares in the tensor sense give honest descent data. The descended A-line is trivial, hence there is a Q-equivariant trivialization of the tensor square. Frames of M whose square is 1 in this trivialization form an étale double cover of `Spec T`; acted on by the operators and their negatives, this is a torsor over A under the central extension of Q represented by the cocycle. On geometric fibres the kernel acts simply transitively over each point and Q acts simply transitively on the underlying fibre. Choosing a point over the original base point lifts the quotient map to this finite **2-group**, so the inflated class is zero.

**Presentation.** For any finite 2-group, arbitrary images of the three generators with the first squaring to 1 define a homomorphism. Induct on the target order, quotienting by a central subgroup of order 2. Lift the resulting map: the central obstruction restricts trivially on the involution since the prescribed lift there has square 1. Thus it vanishes by the preceding paragraph. Adjust the generator values of a lift by a quadratic character, using the basis calculation. Passing to inverse limits of finite 2-groups gives the universal property of the claimed free product for `c₀,x,τ`.

**Dyadic factor.** Let H be the closed image from `ℚ₂`. For an open subgroup U' of G, `H²(U',𝔽₂)` is detected on the conjugates of `⟨c₀⟩` contained in U': by the open-subgroup pro-2 Kurosh theorem the only factors besides free ones are these conjugate factors, and central extensions split on the product if they split on its factors (lift free generators). Consequently on H any cup of the character of 2 with another quadratic character is zero. Indeed the other character extends to some open subgroup `HN` with N open normal in G and `H∩N` in its kernel: use `HN/N`. On every conjugate involution the character of 2 vanishes, proving the assertion already there on `HN`.

The local group has square classes generated by `−1,2,5`. If H had three independent characters, inflation would include 5, contradicting the nontrivial ordinary Hilbert symbol `(2,5)₂`. Thus H has rank two on characters. It contains a conjugate c of `c₀`: the cup of `−1` with itself is nonzero after local inflation by `(−1,−1)₂`, so each open subgroup containing H must contain such a conjugate. Use compactness of the conjugacy class and intersect. Therefore `c,x` generate H; the presentation proof for G still applies with c since conjugation preserves the character values and detection. Finally dyadic inertia maps onto H since none of `−1,2,−2` gives an unramified quadratic extension of `ℚ₂`. This proves §10's theorem.

## 12. The variable imaginary order

Put `E=K(√−P)` and `S=A[√−P]`, finite étale over A. We show **squaring is surjective on `Pic S`**. This uses actual all-squares at P and the moving-discriminant theorem `HOLZER`, not finite residue profiles. Write `B=R[√−P]`. The rings B and S are Prüfer. For B one can check integral closure locally: off `2P` it is étale over a normal domain, and at P and 2 use the valuation description in §10. More explicitly write `w=√−P`. If `a+bw` is integral over the local base V, trace gives `2a∈V`, and norm gives `a²+P b²∈V`. At P this implies `b∈V` since `P b²∈V` and the principal maximal ideal rules out a valuation strictly between 0 and that of P. At 2 it gives `2b∈V`; if either doubled coordinate is a unit the sum of their squares weighted by P is nonzero modulo 4 (`P≡1 (4)`), a contradiction. Thus both lie in `2V`. This proves normality, and the integral closure of a Prüfer domain in an algebraic extension is Prüfer.

A class over S is represented by an invertible ideal over B, by clearing denominators in a finite generating set. Choose a representative I integral and prime to `2P`: in the fractional inverse of an initial representative pick an element generating it at all the finitely many maximals over 2 and P (CRT; indeed the reductions of `X²+P` have a single root and are squares at each of these two primes), and multiply the representative by it. Divide out the content of all R-coordinates by Bézout, retaining coprimality. Now `n=D(I)>0`, the absolute R-basis determinant, is prime to `2P`, and `B/I≅R/nR` as R-algebras. Indeed the second coordinates of the elements of I alone generate the unit ideal: they include also the first coordinates by multiplication by w. Hence I has a basis `(n,0),(z,1)` by subtracting multiples of the latter vector from a finite R-generating set; the resulting first coordinates generate `I∩R`, principal by Bézout. In particular `−P` is square modulo n.

Apply `HOLZER` §3 to `X²+P Y²=n Z²` using this root and a root of n modulo P. It gives a nonzero solution, so `Z≠0` by positivity and `n=N_{E/K}(α)` for `α=(X+wY)/Z`. In the ideal group, `I Ī=nB` by the determinant norm formula: localize at each maximal of R, where the semilocal extension makes I principal and the formula is just the multiplication determinant. Thus `L=I/(α)` has `L L̄=B`, and with `J=B+L` we have `L J̄=J`. This J is invertible by the Prüfer property. Since `J J̄` is principal by the same norm formula, `[I]=[J]²`. This even proves the assertion over B; extend to S.

## 13. A dihedral quotient invisible at ordinary primes

Map G onto `ℤ₂⋊{±1}` (sign acting by inversion), taking

```
                 c ↦ (0,−1),   x ↦ (0,+1),   τ ↦ (1,−1).
```

The sign is the quadratic character of `−P`. Thus over S this gives compatible cyclic étale covers of degrees `m=2^j`, with first layer adjoining i (the translation parity detects P). At the dyadic and P specializations over E the tower splits completely, since each corresponding decomposition image over K maps into a single reflection subgroup on which the sign is injective.

**Claim.** Over S the tower also splits completely on every fibre at an ordinary **odd** prime (at 2 the assertion is the preceding one on the complete field). At a *nonstandard* prime element q of R different from P and split in S, a failure of splitting in the tower over a prime above q gives a nontrivial Brauer residue supported at q alone in the sense below. There is no assertion for inert nonstandard q: the image of the absolute Galois group of the residue field then contains a reflection but need not itself be cyclic.

**Proof for split q, ordinary or not.** Let λ be a prime above q, so `S/qS` is a product of two copies of the residue field. It is invertible, e.g. generated by q and `w−t` for a chosen root t. For `m=2^j` write χ for the character of the cyclic m-cover over S. By §12 write

```
                      λ = (β) J^m
```

for an invertible fractional S-ideal J and `β∈E×`. Corestrict the cyclic algebra `(χ,β)` from E to K, obtaining a class C. It extends locally at every maximal of R except possibly `2,P,q`. Indeed at a localization of A the extension by S is semilocal, so J becomes principal with a generator γ. Replacing β by `βγ^m` does not change the class, and off q this is a unit. The cyclic algebra of an étale character and a unit is Azumaya there and corestriction along the finite étale extension preserves this property (tensor the conjugate algebras and descend by swapping).

At P use `W=R_{(P)}[1/P]` and likewise at 2. The same semilocal argument works over W and the class there splits after specialization to the complete field, by base change of corestriction and the reflection description. Therefore §10 fills both poles. It also splits at infinity since E is imaginary. At q the class extends over `R_{(q)}[1/q]`; to compute its specialization use the semilocal argument over `R_{(q)}` itself. The adjusted `βγ^m` generates λ locally. In the two factors over the completed DVR its valuations are 1 and 0, and the characters are unramified. Thus the residue of C is χ on the λ fibre, up to convention of sign, by the usual residue formula for cyclic algebras over a complete DVR (q is odd). In particular nontriviality prevents extension over `R_{(q)}`, whose classes specialize to unramified classes. This uses injectivity on the punctured valuation ring to compare extensions. This is the asserted single-place obstruction.

If q is ordinary, `BRAUER` §7 applied over `R[1/q]` now descends C to ℚ. For this application the local extensions do give extensions at every maximal after inverting q: under the maximal `(q)` use the order over `R_{(q)}[1/q]`, elsewhere localize an existing order. As in §11 all ordinary places other than q, and infinity, split. By ordinary reciprocity q splits too, so the residue character at λ is zero for every m. This proves the claim at split ordinary q; at inert ordinary q Frobenius maps over K to a reflection, whose square is the identity over E.

**Limitation.** The argument does not eliminate single nonstandard ramification, nor does triviality at all ordinary primes make the tower trivial. The group theorem is an implication of the all-squares hypothesis, not a construction or refutation of that hypothesis.

## 14. Separating the two dyadic branches

Here use the **real** field `L=K(v)`, `v²=P`, and `S₊=A[v]` (not S of §12). It is quadratic since P is prime and R normal. Write `a₂` for the image of `a∈R` in `ℤ₂`. By §4 we have `P₂=1` exactly. For `α=x+yv` with `x,y∈R` write

```
      b_± = x₂ ± y₂     in ℤ₂,           e_± = sign(x ± y√P)  at the given order.
```

Assume `b₊ b₋≠0`. Put `odd(b)=2^{−ord₂ b} b` in `ℤ₂×`. From now on **D** denotes the dyadic image (called H in §11 and `FIBRES`), reserving H for a subgroup over L. We use two inputs:

* (F) For each ordinary odd q, its Frobenius image in G is conjugate into the dyadic image D of §11.
* (I) For `N=2^r`, `r≥1` ordinary, squaring on `Pic(S₊[Z]/(Z^N+P))` is onto.

These follow from `notes/z110/FIBRES.md` at `8ff5c523bab9af8f3c5df5033d1fd472fb37ecbe` §§1–4, parts 2 and 1 respectively (`data/z110/xreview/REVIEW_FIBRES.md` at `9cf73afe7`, rel. also `BRAUER` §§3–5, Kummer, Gabber, Merkurjev and the comparison in `FIBRES` §2). No circularity: that input uses only the earlier group and congruence sections of QUAD. For (I), the algebra is a finite étale 2-cover, or apply part 1 to each component: the splitting field lies in the compositum obtained by adjoining the 2-power roots of unity of order up to `2N`, an N-th root of `−P` and v, of 2-power degree. The proof uses the character of one branch suggested by the split free product and the relative norm construction (compare the director's test with `Z^N+P`). The sign in the conclusion will be the **actual real sign**, not an independent ambiguity at each place.

**Principal divisor test.** Put `N=2^r`, `r≥1` ordinary. Suppose in the fractional ideal group of `S₊` that

```
                    (α) = f J^N
```

where f is a product of finitely many maximal ideals above ordinary odd primes with nonnegative ordinary exponents and J is invertible. Every ordinary odd q splits in `S₊` by §4. Assuming (F) for just the primes of f, one can mark the two places above each q by `+` and `−`, independently of α and r, so that

```
       odd(b_±) ≡ e_± ∏_{q} q^{ord_{q,±} f}   (mod 2N).            (14)
```

For `f=1` this needs only §§10–11 and `BRAUER` §7, not (F) or (I). In particular any `S₊`-unit with integral coordinates has signed powers of 2 as its two specializations (apply for every r).

*Proof.* Let `H=ker χ_P` in G, with `χ_P` the quadratic character of P; it is trivial on D and nontrivial on τ. Then

```
             H = D * τDτ⁻¹ * ⟨τ²⟩
```

by the index-two Schreier calculation in §10's presentation (the relators are the two conjugate involution relators). This is the pro-2 group over `S₊`: taking the normal closure upstairs of a 2-cover over an index-two cover still gives a 2-cover in the sense of a 2-group Galois closure. Indeed intersect the two conjugate open normal subgroups of the index-two subgroup. The two dyadic images in H are the two indicated conjugates of D. Label D by the dyadic root +1, changing the choice of prolongation if necessary. Then its c also corresponds to the **positive** real root of P. To check the matching, apply the quadratic character of the `S₊`-unit v. It vanishes on D since v specializes to 1 there, so vanishes on c. A real prolongation of complex conjugation acts trivially on `√v` just at the positive real embedding. The other dyadic and real choices correspondingly match as well. This check is needed since §11 only placed a conjugate of real complex conjugation in D.

For a character `a:(ℤ/2N)×→ℚ/ℤ`, define `ρ` on H by a applied to the cyclotomic character on D and by zero on the other two factors. It is killed by N. At the positive dyadic branch its pullback is the ordinary local cyclotomic character composed with a, and at the positive real embedding it takes the value `a(−1)` on conjugation. It vanishes on both negative branches and on the image over P. For q as in (F), take a Frobenius element in H, conjugate into D in G. Of its two H-conjugacy classes at the two primes above q, one has a representative in D and the other in `τDτ⁻¹`; mark the first `+`. There is no ambiguity: the retraction of H onto D killing the other factors distinguishes them, since the cyclotomic value q in `ℤ₂×` is not 1. Thus the two values of ρ are `a(q),0`.

Corestrict `(ρ,α)` to K. As in §13, local generators of J remove N-th powers. The class extends outside `2,P` and the indicated ordinary q's, and fills at P by §10 since ρ restricts trivially there. Thus it descends to an ordinary class by `BRAUER` §7 after inverting 2 and the ordinary q's (at primes under the inverted ones use the extensions on the corresponding punctured valuation rings, as in §13). As in §§11,13 its ordinary local invariants are computed after specialization, using base change of corestriction. At a listed q the sum is `a(q) ord_{q,+} f` by the unramified formula. At 2, α is already a unit over the punctured valuation ring after extending by v: its norm has nonzero image in `ℚ₂`, hence is a unit of W of §10. The contribution is `−a(odd(b₊))` by ordinary local cyclotomic reciprocity (arithmetic Frobenius convention: units act by inverse, the uniformizer 2 acts trivially on the 2-power roots of unity). At infinity the contribution is `a(e₊)` by the real norm test. These conventions give total zero on ordinary rational arguments: on an odd prime the finite contributions cancel, on `−1` the real and dyadic ones cancel. Summing and varying a proves (14) at +. Conjugate the element and ideals for −. Only ordinary local class field theory is used in this invariant calculation.

## 15. Moving support and near squares

**Extension of (14).** Allow instead

```
                (α)= f d J^N,
```

where d is an integral invertible ideal of `S₊`, a unit ideal over W at 2, and `−P` is an N-th power modulo d. Then (14) still holds under the additional hypothesis (I). This allows **arbitrary moving primes** in d with no squareclass assumption on their residue fields.

Indeed put `T=S₊[Z]/(Z^N+P)` and take `I=(d,Z−t)` for the given root. This is an invertible ideal with norm d: T is finite étale over the Prüfer domain `S₊`, hence a product of Prüfer domains, and the quotient by I is `S₊/d` by evaluation (or use the basis `1,Z−t,…,Z^{N−1}−t^{N−1}` for the determinant). By (I) write `I=(β) C^N`. We can arrange β a unit over W at 2: T over W is semilocal, I is the unit ideal there, and a generator of C there can be absorbed to the N-th power in β, with the corresponding adjustment of C. Such a generator belongs to the total fraction algebra since W here is a localization. Then `γ=Norm β` is a unit over W and totally positive since all extensions of the two real places are complex. At both dyadic embeddings the algebra upstairs specializes to `ℚ₂(ζ_{2N})` because `P₂=1`. Thus each specialized value of γ has odd part 1 modulo `2N`, by local cyclotomic reciprocity. Now `α/γ` has ideal `f (J Norm C)^N` and the previous proof applies unchanged: it only needs the element nonzero in the real fields and a unit after passing to W at 2, not integrality at other places. Dividing by γ did not change either side of (14).

**Two consequences** (relative to §§10–11 and as indicated).

1. If `m=x²−P y²` is a nonzero **ordinary** integer, then under (F) both `b_±` are ordinary signed integers dividing m, with signs `e_±`. Indeed the ideal of α divides `(m)` and is supported at ordinary odd primes after localization. More explicitly each such q splits, and reduction modulo each ordinary `q^j` gives two copies of `ℤ/q^j` by Hensel and ordinary remainders. So the exponents in f are ordinary and sum in each pair to the exponent of q in m. Use (14) for every r. Thus `x₂,y₂` are themselves ordinary integers (halve the sum and difference; a rational half-integer in `ℤ₂` is integral). In particular `P=x²+c` with fixed ordinary `c≠0` requires `1−c` an ordinary square. For `m=±2^j`, j ordinary nonnegative, **no (F) or (I) is needed**. With `y=1`, the two signed powers of 2 differ by 2, so the only possibilities for c are `1,−8` (opposite signs force `1,−1`; equal signs give `4,2` or `−2,−4`).
2. If `0≠x²−P y²` divides a fixed ordinary power of `P+1`, then under (I) alone both `b_±` are **signed powers of 2**, again with signs `e_±`. Indeed the norm has nonzero dyadic image since `P₂+1=2`. The ideal `(α)` itself may be taken as d in the extension for every r: `−P≡1 (P+1)`, and t lifts through any fixed ordinary power by Newton correction since N is a unit in `S₊`. In particular for positive x,y with `|x²−P y²|` dividing `P+1` itself, this norm is odd (valuation 1 is impossible by reducing squares modulo 4). So `x₂=1,y₂=0` when the norm is positive and `x₂=0,y₂=1` when negative. With `y=1` a positive norm is excluded altogether. These are constraints, not existence of an element with the forbidden profile.

## 16. A moving modulus with four squareclasses

**Theorem (PROVED rel. §§14–15, (I) at N=2, and `BRAUER` §§3–4).** Suppose

```
              x≡2 (4),   y≡1 (4),    x,y>0,     d=P y²−x²>0.
```

Then `1,−1,2,−2` are in four distinct unit squareclasses modulo d, whether or not d is prime. If `(x,y)=1`, d is **not** a sum of two squares even over K. In particular every even coordinate of every integral three-square representation of P must be divisible by 4. No ordinary support or smallness of x is needed.

*Proof.* Take `α=x+yv`. If `−1` had a square root modulo d, then `−P` would have one modulo `(α)` in `S₊`, by multiplying by v. Apply §15 with `N=2`, `f=J=1`, and the ideal `(α)` itself in the role of d there (its determinant norm is an odd unit at 2). But `x₂+y₂≡3 (4)` whereas `e₊=+1`, a contradiction to (14). Also `d≡5 (8)`, so neither 2 nor `−2` is square by the supplements. This proves pairwise distinction since the three nonidentity classes multiply in pairs to the third. The same argument for d does not require d coprime to P: it uses the root only **after** inverting P. For example `P−4` would have all four classes, not merely the nonsquare 2 forced by its ordinary congruence. A prime of this shape in the model would fail the converse `1 mod 4 ⇒ −1 square`.

If d were a sum of two squares over K, write `d w²=g²(a²+b²)` with w,g positive, `(a,b)=(g,w)=1`, by clearing denominators and removing contents. Then `g²|d` and `−1` is square modulo `d₀=d/g²`, by the two coprime coordinates a,b and `d₀|a²+b²`. For `(x,y)=1` the two conjugate ideals of α are comaximal over `S₊` by addition and subtraction. Hence

```
                   (α) = (α,d₀) (α,g)²
```

by checking locally: at any maximal containing α its conjugate is a unit and `(α)=(d)` locally. The first ideal has the required `−P` root. Apply §15 again, now taking `(α,g)` for J, giving the same contradiction. For the last assertion take `y=1` and x the absolute value of a putative coordinate `2 mod 4`; the remaining sum cannot be zero since P is prime.

## 17. Higher near powers

**Theorem (PROVED rel. §14's (F) and §§10–11).** For each fixed ordinary `k=2^j`, `j≥1`, if `P=x^k+c` with `x>0` and nonzero ordinary integer c, then `1−c` is an ordinary **k-th power**, and in fact `x₂` is an ordinary integer greater than `−1`.

The extension `M=K(t)`, `t^k=P`, is of degree k by the monic-factor/Eisenstein argument at P over the normal domain R. The cover `A[t]` is finite étale with 2-power Galois closure. At 2 take the point `t=1`; for G this gives a stabilizer H of the chosen root containing D. By the open-subgroup Kurosh theorem D occurs as a free factor of H (the identity double coset). Equivalently one can retract H by restricting the retraction of G killing τ, but in the following character we specifically use the free factor: put `a∘cyclotomic` on D for any ordinary finite 2-power cyclotomic character as in §14 and zero on the other Kurosh factors. Use one double coset for each field of the dyadic fibre, with factors the intersections of H with the conjugates of D; the remaining factors from τ and the free part are also killed. This character restricts only on the chosen dyadic field and only at the corresponding real lift. Indeed all real lifts come from fixed cosets for the involution c, hence inside the D-orbits of the dyadic fibre. The singleton for D gives just one such coset; on every other orbit the c-restriction vanishes by construction. The matching real root is positive: the Kummer character of the unit t is zero on D, hence on c, as in §14.

Apply the same corestriction calculation to `α=x−t`, norm `−c`. Its principal ideal is a product of ideals over the finitely many ordinary odd primes of c in the cover ring, with ordinary exponents. Indeed modulo each ordinary prime power involved the ring is finite étale over `ℤ/q^h` and a product of unramified local rings whose ideals are powers of q. At P the pole fills by §10: the character is zero at all points over P, since the stabilizers are intersections with conjugates of the τ factor. At any ordinary odd q dividing c, (F) gives an element `g∈D` conjugate to its Frobenius, with cyclotomic value q. The primes over q correspond to g-orbits on the cosets; an orbit of length f gives the character on a conjugate of `g^f` in H at its Frobenius. Only the identity coset, fixed by g, contributes, since all other D-orbits are killed by the character. Denote the ordinary valuation of α at this prime by `j_q`. The choice of g can be fixed independently of the conductor of a. Finally at the real lift let `e=sign(x−P^{1/k})`, and at the dyadic lift `x₂−1≠0` since the norm is ordinary nonzero. Ordinary reciprocity gives

```
             odd(x₂−1) = e ∏_{q|c, q odd} q^{j_q}    in ℤ₂×
```

by varying a over all ordinary precisions, as in (14). Hence `x₂` is an ordinary integer. Write it as b. We have `b^k=1−c`, and `sign(b−1)=e`. For `c<0` this gives `b>1`. For `c>0`, `b^k≥0` forces `c=1` and `b=0`. This leaves the square-shift profile `P=x^k+1−b^k`, not an exclusion there.

## 18. An exact parity switch

This gives a second view of §16's three-square test and its converse at the level of a particular nonsquare certificate. **Do not assume all-squares** in the theorem. Let P be any positive prime `1 mod 8` in a U-model. In a representation `v·v=P` by three squares there is one odd coordinate; the others are either both `0 mod 4` (type 0) or both `2 mod 4` (type 2), by reduction modulo 8.

**Theorem (PROVED rel. z109 `MODEL` §2 and ordinary Minkowski).** Given at least one such representation, the following are equivalent:

1. Both types occur.
2. There exists positive `d≡3 (4)`, coprime to P, with `−P` square modulo d.
3. As in 2, with `d<P`.

**2 ⇒ 1.** Use Hamilton quaternions with R-coordinates and the usual sum-of-four-squares norm; identify triples with pure quaternions. Take `r²≡−P (d)` and the lattice

```
                L={Q∈R⁴ : vQ≡rQ (d)}.
```

This lattice has a basis of determinant of absolute value `d²`. Indeed modulo d the condition describes the image of the idempotent `(1+v/r)/2` acting by left multiplication, since r is a unit. Thus L is finitely generated by lifts of its columns and `dR⁴`, hence free by Bézout. At each maximal ideal containing d the idempotent over the localized quotient has rank 2: it splits off a free summand over the local ring and has trace 2; among ranks 0 through 4 only 2 has this trace in residue characteristic different from 2. Lift a basis adapted to the projection to a basis over the localized R. The preimage scales precisely the two kernel coordinates by d. Elsewhere L is full, proving the determinant assertion by equality of principal ideals locally and the R-unit group `±1`.

For `Q∈L`, taking norms gives `P N(Q)≡r² N(Q) (d)`, so `d|N(Q)` by coprimality with `2P`. Polarize to see that L with inner product divided by d is integral, positive and unimodular of rank four. By `notes/z109/MODEL.md` §2 this Gram matrix has an ordinary integral representative. That representative takes the value 1 by the ordinary Minkowski convex body theorem (the open ball of radius `√2` has volume `2π²>16` at covolume 1). Thus some Q has `N(Q)=d`. This is the only short-vector step; no quaternion factorization or counting of lines over a residue field is used.

Then `Q̄ v Q/d` is integral by the defining congruence, pure, and of norm P. Its rotation matrix has odd diagonal entries modulo 4 and off-diagonal entries `2 mod 4`: indeed Q has three odd coordinates and one even, and each off-diagonal numerator is twice a signed sum of the two products from a partition of the four coordinates into pairs. Division by odd d is harmless modulo 4. Thus the odd coordinate remains odd and each even coordinate toggles between 0 and 2 modulo 4. This proves 1.

**1 ⇒ 3.** For v of type 0 and w of type 2 permute w so the odd coordinates are in different positions. Then `v·w≡2 (4)`; change the overall sign of w so this dot product is negative. Put `h=P+v·w`, positive since `2h=‖v+w‖²` and `v≠−w`. We have `h<P`, `h≡3 (4)`. Divide `v+w` by its coordinate gcd g, odd, obtaining a primitive vector U. Then `g²|h`, and with `d=h/g²` we have

```
              U·U=2d,       v·U=g d,        d≡3 (4).
```

Modulo d, `U×(v×U)=0`. A Bézout row for U therefore gives `v×U≡rU (d)` for some r (the minors vanish, so contract them with that row). Applying `v×` again gives `r² U≡−P U (d)`. Contract again for the claimed root. The remaining implication is immediate.

**Shorter bound.** In 3 one may even require `d²<P`. For the transfer use the open input guard `n=8a+1, d=4b+3, 0≤z<d, n+z²=hd` with all inputs nonnegative; no primality or coprimality. Seek `1≤e≤d, e≡3 (4), e²≤n` and `0≤w<e` with `n+w²=ke` (supply the residue quotient and `k≤n+d²`). In IE₁ minimize the modulus among such root certificates **without** the square bound, starting with d. If this minimum m has `m²>n`, take the odd r among the reduced root and its complement in m (allow `r=m` at zero). Then `t=(n+r²)/(2m)` is a positive integer strictly below m, and `mt≡1 (4)` since `n+r²≡2 (8)`. Thus `t≡3 (4)` and r reduced modulo t gives another certificate, impossible. Transfer just the guarded bounded search by z83 §10 to U. At `n=P` prime the output inequality is strict and coprimality automatic.

**Meaning.** At an all-squares prime the root of `−1` gives a two-square representation by `MODEL` §4 and hence a type-0 triple by padding with zero. But 3 would give a z109 genus certificate with `t=(P+d)/4`, `u=1` and root `r/2` modulo d, impossible by `MODEL` §3. This reproves the three-square exclusion without §§10–17. Conversely both types occur for **every ordinary prime** `1 mod 8`: use two squares and an ordinary positive prime d congruent to 3 modulo 4 and a nonsquare modulo P by CRT and Dirichlet; reciprocity gives `−P` square modulo d. This last supply step is not available here at a nonstandard P. In particular a proof in U of the type-2 assertion for primes `1 mod 8` would rule out the all-squares construction. No equivalence between this particular genus certificate and unrestricted nonsquare existence, or ES, is asserted.

## 19. A signed specialization on a 2-cover

Return to the all-squares hypothesis. Here is a general form of §17, including the class of nonordinary support from §15. Let `B` be any **connected finite étale 2-cover algebra of A** (as in `FIBRES` §1) with a chosen point over the dyadic specialization to `ℚ₂`. Choose base points so D fixes the identity coset, i.e. `D⊆H=π₁(B)(2)⊆G`. There is a matched real point over the chosen real closure of K, the fixed coset for c at the same identity coset. Denote the two evaluations by `δ,σ`. The respective maps of B take values in `ℚ₂` and the real closure; the first need not embed B. The ring B is a normal domain and Prüfer by finite étale base change and integral closure. All norms of ideals here are determinant ideals.

For **each ordinary odd q**, mark one of the places of B over q of residue degree one. The choices can be made so the following holds simultaneously for all `α∈B`, `δα≠0`, and ordinary `N=2^r`, `r≥1`. Write `m_q` for the multiplicity at this marked prime in a finite product f of primes of B over ordinary odd primes, with ordinary nonnegative integer exponents. Suppose

```
              (α)= f d J^N,         J invertible fractional,
```

with d invertible integral, becoming the unit ideal over W at 2. Require either that `−1` is an N-th power modulo d or that `−P` is. Then

```
                odd(δα) ≡ sign(σα) ∏ q^{m_q}   (mod 2N).            (19)
```

*Proof.* The character on H used in §17 is available verbatim: in the open-subgroup Kurosh decomposition take `a∘cyclotomic` on D for a character a modulo `2N`, zero on the other factors. Its real and dyadic evaluations vanish off the specified points, its pullback at P is zero, and it gives `a(q)` at the marked degree-one point over q and zero at all others. To mark that point take a conjugate of Frobenius lying in D by (F) and use the identity coset; this works for all a simultaneously by the orbit argument of §17. Thus for `d=1` the corestriction calculation of §14 gives (19). To clarify the dyadic localization when α can vanish on **other** dyadic branches: write J over the semilocal algebra above W using a generator j. The adjusted `α/j^N` is a unit there by the ideal equality. On the specified branch j is itself a unit locally (its N-th power is a unit since `δα≠0`), and N-th powers do not affect the invariant. The other summands vanish by the character, without evaluating j in those fields.

For general d adjoin a root of `Z^N+1` or `Z^N+P` to B as appropriate. These finite étale algebras are products of 2-covers: take the compositum of a Galois closure with the 2-power cyclotomic and radical extensions. Apply `FIBRES` §2 componentwise for N-divisibility of their Picard groups. As in §15 the ideal above d from evaluation at its supplied root has norm d, and writing it as principal times an N-th power removes d from the formula by dividing α by a relative norm γ. Again γ may be chosen a unit above W at 2. The real norm is positive and the local norm has odd part 1 modulo `2N` in either case. The computation for `d=1` uses fractional elements as well, as long as they remain units locally at the specified branch. This proves (19).

**Actual landing.** On the multiplicative group of units of `B⊗ℚ` (i.e. after inverting all ordinary nonzero integers), δ takes values in `ℚ×`, with sign given by σ. Indeed δ already extends to that localization, and the ideal of any such unit in B is supported on a finite ordinary product: clear an ordinary denominator on it and its inverse, then reduce modulo an ordinary integer, as in §17. Apply (19) after clearing denominators and use all N. Thus the **ring** generated over ℚ by those units maps to ℚ by this single specialization. If a unit of the localization is also integral over R then its δ-value is an ordinary integer: it is 2-adically integral by the monic equation, and integral in the marked valuations over ordinary odd q by the same reasoning, so the exponents obtained by clearing denominators are nonnegative. In particular every unit of B itself gives a signed ordinary power of 2. This does not make δ an order-preserving embedding of the generated ring: it sends P to 1, for example. It preserves signs on the stated units.

## 20. Disjoint moduli even at high powers

**Theorem.** For any fixed `k=2^s`, `s≥2` ordinary, suppose `x>0`, `x≡21 (32)` and `x^k<P`. At our hypothetical P put

```
                            d=(P−x^k)/2^{s+2}.
```

Then d is a positive integer `5 mod 8`, has the four distinct unit classes of §16, and is not a sum of two squares over K. In particular, even though P is a k-th power mod d, `−1` is not square there. These are moving composite-modulus tests as well as tests at any prime instance.

*Proof.* `x²≡57 (64)` and `x⁴≡49 (128)` by the chosen residue, so `x^k≡1+3·2^{s+2} (2^{s+5})` by squaring. Use §4. In the cover `B=A[t]`, `t^k=P`, with dyadic root 1, take `α=x−t` as in §17. Its matched real sign is negative, but `odd(δα)≡1 (4)` since `x≡21 (32)`. Its ideal quotient is `B/(α)≅A/dA` by evaluation. A root of `−1` modulo d would contradict (19) with `N=2`, using the full ideal `(α)` for the supported part and empty f. The two other nonsquares follow by the ordinary supplements as in §16.

For a rational sum of squares write `d=g² d₀` with `−1` square modulo `d₀` by §16. Then

```
                       (α)=(α,d₀)(α,g)².
```

Indeed at a maximal containing α, if d is not already a unit, x is a unit since `P=t^k` is. The factor `(x^k−t^k)/(x−t)` (polynomial quotient) reduces to the unit `k t^{k−1}`, so α generates the ideal of d locally. Elsewhere both sides are unit ideals. This gives the same contradiction via (19).

**IE₁ consequence (rel. also to Wilmers).** Let C be a nonstandard PA initial segment as in §9. Then `P>C`: otherwise PA inside C supplies a nonsquare, with roots modulo P reducible to that initial segment. For every infinite `H∈C` one obtains an H-indexed family of pairwise coprime d as above, all avoiding every prime `≤(64H)^k`. Let a be the odd part in C of `((64H)^k)!`, and take

```
       x_i=a(32i+j),       0≤i<H,      1≤j<32,      aj≡21 (32).
```

These powers are all in C. The d avoid 2 and are coprime to a. For distinct indices any common prime divisor would divide the nonzero difference of the k-th powers of `32i+j`, of absolute value at most `(64H)^k`, hence divide a or be 2. Use prime divisors in IE₁ to conclude coprimality. Each d has a prime divisor q at which `−1` is nonsquare. Indeed take the greatest divisor b on which it is square by bounded-existential maximization. If `b<d`, take any prime q of `d/b`. If q divides b, lift the root one step to `bq` by adding a multiple of b and using invertibility of twice the root modulo q; else a root modulo q would combine by CRT. Both contradict maximality if q has a root. Thus in particular q is nonstandard, and different indices require different primes. No coding of a list of the primes or counting argument inside U is used. There is no contradiction from the number of these moduli: P is beyond C.

## 21. What a true-arithmetic host would have to realize

**Conditional test.** Motivated by the distinction between ordinary adversaries and arbitrary ordered diagrams in `notes/z83/U_TRAP.md` §§1–2, suppose in addition that R embeds as an ordered ring in a model of true arithmetic, with the image of P **still prime there**. Both requirements matter: embedding entails that R satisfies the universal theory of the ordinary ordered integers, and even with such an embedding the subring need not see all potential factors in the host. Then, for **every** finite 2-group Q generated by `c′,x′,t′` with `(c′)²=1` (allow trivial generators), and every ordinary bound B, there are arbitrarily large ordinary primes p and Q-Galois extensions of ℚ with the following simultaneous properties, subgroups or elements being taken up to conjugacy:

* Unramified at every finite prime outside `2,p`. Complex conjugation is `c′`.
* At 2, decomposition equals inertia and is `⟨c′,x′⟩`. At p, decomposition equals inertia and is `⟨t′⟩`.
* Every odd prime `q≤B` has Frobenius in a conjugate of `⟨c′,x′⟩`. One may require `p≡1` at any fixed dyadic precision and that p be a square modulo each such q.

This implication uses §§10–11 and (F). It is **not** an unconditional existence theorem over ℚ or a statement that all subring approaches require a host-prime. We do not make a claim about the prior status of these inverse-Galois conditions.

**Proof.** Map G onto Q by the three prescribed values in order. Take the associated Q-torsor over A. Its finite algebra is free over A by Bézout. In an A-basis retain the multiplication, unit and action tables. The torsor identities, including invertibility of the canonical map from the tensor square to the product over Q, are finitely many ring identities with the inverse matrix supplied. Write every entry as an R-numerator divided by a fixed ordinary power of `2P`. Consequently, any ordinary integer specialization of these finite data satisfying the cleared identities and taking P to an odd prime p gives a finite étale Q-torsor over `ℤ[1/(2p)]` (the free algebra has the same positive rank). Here a finite constant group torsor is étale, whether or not its generic fibre remains connected.

The following checks explain why the additional local conditions can be imposed by **finitely many** ordered-ring requirements true of the data in R.

1. At odd ordinary `q≤B` use exactly the residue tables modulo q and require `p>B` and `p≡P mod q`. These determine the unramified torsors at q. Use §4 and (F). At infinity keep the real torsor isomorphism type. This is an existence test for an invertible matrix over the real closure respecting the operations and action, comparing to the algebra defined by `c′` (split real and complex factors with permutations and conjugations). Real closed field elimination gives a quantifier-free test with rational coefficients, cleared of denominators. Ordinary dyadic congruences on P are immediate.
2. For the other two local comparisons we detail the finite-precision argument. If U and V are Q-torsor algebras over an infinite characteristic-zero complete discretely valued field, their equivariant-isomorphism scheme is the quotient of the product of the two torsors by simultaneous translation. Its algebra is `(U⊗V)^Q`: on geometric points, a pair determines the equivariant identification taking the first point to the second. An isomorphism therefore amounts to a rational point of this finite étale algebra. When it exists, choose an invariant element with distinct nonzero geometric values by avoiding finitely many proper linear conditions. Its characteristic polynomial on the invariant algebra has a simple nonzero root in the field. Equivalently, on the full tensor square-sized space use multiplication by the element composed with the averaging projector; this just adds zero roots. Conversely a **nonzero simple** rational eigenvalue gives a fixed geometric point and hence the isomorphism. The element itself may be specified by averaging arbitrary coordinates, so all these matrix and polynomial formulas have fixed rational coefficients in the tables and auxiliary coordinates.
3. At 2 the reference V is the actual ordinary `ℚ₂`-torsor from the given specialization of the original data. The preceding simple-root condition persists under sufficiently close changes of the tables of U by Hensel's lemma (keep V and the auxiliary coordinates fixed). This costs only congruences on the finite R-numerators modulo an ordinary power of 2, since the denominator valuations are bounded and P is odd. It preserves the entire local torsor, not just its quadratic characters.
4. At P put `m=ord(t′)`. Over `H_P` the Q-torsor is induced from the cyclic Kummer torsor `Z^m=P`, using a suitable primitive m-th root ζ to describe the action of `t′` by multiplication. This follows from the procyclic description in §10; a change of primitive root accounts for any choice of generator. For `m=1` use the split torsor. Use this induced torsor as V. Its tables are polynomials in P and ζ (one copy per coset, use the power basis). The characteristic polynomial test in step 2 now has a simple nonzero root over `H_P`.

   To spell out uniformity as the residue characteristic changes, approximate the auxiliary coordinates and the root by elements of `W=R_{(P)}[1/P]`, whose image is dense in `H_P`. One can scale the invariant element and its root first by the same sufficiently large power of P to take the root and auxiliary coordinates integral; use approximations in `R_{(P)}`. Multiply the characteristic polynomial by a fixed power of P and clear fixed rational denominators to get integral coefficients. The scaling and clearing can be fixed before approximation because all original table denominators are bounded powers of `2P` and the reference tables are integral. With F the cleared polynomial and b the approximate root, retain the finite valuations `ord b=h`, `ord F′(b)=j` and `ord F(b)>2j+h+1`. These inequalities hold for sufficiently good approximations and imply a nonzero simple root by Hensel. Approximate ζ also in `R_{(P)}` to precision strictly exceeding `2j+h+1`, retaining the equation `ζ^m=1` to that precision and exact order m on the residue. All integral calculations are continuous to this precision; a lift of the approximated root of unity to an actual one preserves the tests. In ordinary specializations impose `p>2m` and larger than all fixed denominator primes. Then the root of unity lifts by simple Hensel, and the same polynomial test works in `ℚ_p`. All required finite valuations on coefficients and evaluations can be expressed in R after clearing denominators outside `(P)`, using divisibility witnesses and Bézout rows certifying units modulo P. Thus these tests survive the embedding into the host. This does **not** assert there is a homomorphism `K→H_P` or a common completion at the varying ordinary p.

In the true-arithmetic host all the finite tests hold, with primality by hypothesis, and P exceeds every ordinary bound. Each such existential test with the primality condition therefore holds over ℤ. For any resulting ordinary p, at p the Kummer extension is totally ramified of degree m, and the two local images at 2 and p are conjugates of the prescribed ones. They generate Q even with independent conjugations, by passing to the Frattini quotient. Thus the global Q-torsor is connected, completing the proof.

**A class-number consequence.** Take the dihedral quotient of §13 with translation subgroup `ℤ/2^j`, `j≥1`, and choose `p≡1 (8)`. Require also that the quadratic subcover of the sign character is the one defined by `−p`: in R the given isomorphism with the `−P`-cover is an additional finite table isomorphism over A (invariants for the translation subgroup use its averaging projector). The resulting cyclic extension of `ℚ(√−p)` is unramified everywhere, with complete splitting above 2 and p by the two reflection images. Above each odd `q≤B` the Frobenius over ℚ is conjugate into a reflection subgroup; the sign is injective on this subgroup, so Frobenius is trivial at split primes, and at inert primes its square is trivial. Thus these primes also split upstairs. By ordinary class field theory the class group of discriminant `−4p` would admit a cyclic quotient of order `2^j` killing all those small prime classes, for arbitrarily large ordinary p at each fixed `B,j`. This uses the **host hypothesis** above; we have not produced such a host or proved that the consequence fails.

**Assessment.** For an unrestricted attack, §18 isolates a bounded positive certificate worth targeting: produce the missing parity type from a given two-square representation and the prime condition, without assuming Dirichlet in the model. In contrast §21 tests only the host-prime route. Splitting of p in an ordinary fixed layer unramified outside 2 would not by itself control Frobenius words in layers which already ramify at p.

**Replay.** No computational input. Check §2's determinant bounds and lift, §5's relative minor identities, §6's dyadic normalization and first nonzero moment, then §7's inequalities and §8's fixed-degree alternative searches. For §§10–13 check the crossed product lifting, subgroup cups, ideal square root, and cyclic algebra residue separately. For §§14–20 check the signs at both real branches, the dyadic norm subgroup, the parity switch and each use of (F) and (I). In §21 the two local nonzero simple-root certificates and the host-prime requirement are essential.
