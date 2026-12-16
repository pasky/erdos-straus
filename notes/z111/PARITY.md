# PARITY — forcing local patterns without counting in the arithmetic

## 0. Checkpoint

Result: Under ordinary splitting as in §9 (in particular at an all-squares prime), from one three-square point small conjugations force simultaneous real and profinite weak approximation **within the same parity type**; §8 gives Zariski density under weaker splitting, §§1–7 handle four squares.
Label: PROVED rel. z83 conservation, Bézout in U and the ordinary inputs in §§1,8,9, including strong approximation and PNT in progressions; §10 disjunction also `notes/z110/RISE.md` §1 (internal; no priority claim).
Scope: Signed models of U. §10 includes an **ordinary** ineffective result: at every sufficiently large prime `p≡1 (8)` passing the specified finite split test, from every supplied triple a norm `≤p^ε` rotation hits the prescribed real cap and compatible fixed congruences of its type and odd position. In U at these primes above an ordinary bound, either `(G)_b` or that patch conclusion (with the cutoffs of §10's disjunction). Outside expert check and literature comparison owed. No ternary type switch, general nonsquare theorem, Lagrange, or decision on ES.
Review: cross-model reports `data/z111/xreview/REVIEW_PARITY.md` and `data/z111/xreview/REVIEW_PARITY2.md`, coverage per report.
Triage: BARRIER-BROAD (necessary existence principle for U-models).
STATUS delta: Logic, if promoted: in U one four-square point at an infinite prime forces norm points in every compatible fixed real cap and ordinary residue pattern, even via norm `≤P^ε` left/right intertwiners for each fixed `ε>0` (§§1–7); under §9 splitting (e.g. all-squares) the same holds from a triple by short conjugations for every compatible patch **of its type and odd position**, not an opposite type.

| Screen (`FRONTIER.md` §4 and `data/z58/screens/`) | Application |
|---|---|
| F1 odd squares | The rank-four parity can hold at squares, e.g. `25=1+4+4+16`. It is **not** negative Jacobi data. §1 requires a nontrivial point; §2 uses the prime to ensure one. |
| F2 numerator 8 | No numerator conclusion, in particular none at 11, 17, 131 or 241. No C-even inference at the `r8_zeros_1e10` primes. |
| F3 composite zeros | No `(★)` or ES restriction is derived from these representations, at the 285 listed composites or elsewhere. |
| F4 restricted primes | Compatible with every `star_prime_zeros` and `gstar_zeros` miss; e.g. even a ternary switch at 409 would not be a tied divisor. |

This targets §4.18, not a bypass of §4.4 or §4.9. Compare `notes/z110/QUAD.md` §18: at a prime `P≡1 (8)` given one triple, the missing type is equivalent to an odd `d≡3 (4)` with `−P` square modulo d, even with `d²<P`. At an all-squares prime the root of `−1` supplies the first triple (`notes/z109/MODEL.md` §4) and the other type is excluded there by K (§§3,6). Unlike negative proofs of inclusion or exclusion, here we need an **existence** argument. None of the counts of points, lines, ideal classes or neighbors in a nonstandard model is available. See also `notes/z110/RISE.md` §§2,4–5 on the quantifiers and `notes/z105/CLOSURE.md` §§19–25 on bounded descents.

## 1. Two finite descent statements

Use the signed presentation of U of `notes/z83/IE1_DECIDER.md` §10. Use integer division, Bézout (`notes/z79/IE1_BASE.md` §4), and the z83 comparison with IE₁ on universally closed bounded-existential searches. We may minimize a bounded-existentially specified positive gcd in IE₁ (`LE₁` with parameters, as in Smith 1993 §2, Wilmers; see `notes/z110/QUAD.md` §8), transferring only the **positive search with supplied inputs**. A gcd of a nonzero vector is witnessed by common divisibility and a Bézout row; reduced two-entry rows and fixed-length iteration give polynomial bounds. All new coordinates of a fixed norm n are bounded by n for `n≥1`. Ordinary inputs for §§2–6: strong approximation for the simply connected group `SL₁` of the rational Hamilton algebra off a split prime; splitting of Hamilton at odd primes with Lipschitz order locally maximal there; ordinary Minkowski's first theorem; Skolem–Noether; elementary compact dynamics (the orbit-closure step is proved below). All topological groups in the proof are **ordinary external groups**.

Write `O` for the Lipschitz quaternions, with coefficients in the indicated ring; `NQ=Q Q̄` is the sum of four squares. For a quaternion W with nonzero vector part write g for the positive gcd of those three entries. A basic tool: if `3|g`, some pure B of norm 3 makes `B W B̄/3` integral with the same scalar part and vector gcd exactly `g/3`. Indeed for `v=Im(W)/g` choose a signed triple `b=(±1,±1,±1)` with `b·v` nonzero modulo 3 (span modulo 3). The vector part of `B v B̄` is `2(b·v)b−3v`, nonzero modulo 3, and its content divides 9 by multiplying back. Thus it is primitive.

**Four-square parity.** Suppose `n≡1 (8)`, `3∤n`, and n is supplied as a sum of four squares with at least two nonzero terms. Then there is a representation with two coordinates `2 mod 4`. In any representation the odd coordinate is unique by reduction modulo 4 and the even coordinates are all `0 mod 4` or two are `2 mod 4` by reduction modulo 8.

Put the odd coordinate first. If every such Q were scalar `±1 mod 4`, then for every pure B as above one could write

```
                     B Q = Q' B',   NQ'=n,    NB'=3,
```

with Q' also normalized odd-first. Here are details of the small factor exchange. Modulo 3 the algebra is `M₂(𝔽₃)`, BQ has rank one, and one needs a B' with the same kernel line, so `BQ B̄'≡0`. The four pure sign triples up to overall sign have distinct kernel lines: the product of one with the conjugate of another is nonzero modulo 3 (already its scalar part is `±1` for distinct lines of triples). These exhaust the four lines. Now divide `BQ B̄'` by 3. Multiplying Q' on the right by a coordinate unit and B' on the left by its inverse normalizes Q'. Reduction modulo 4 forces `B'≡±B`, hence `B'=±B` since the coordinates have absolute value at most 1. Thus `B Q B̄/3` is integral for **every** b. The formula above forces `3|g` for every such Q of nonzero vector part. Minimize g, then shrink it, a contradiction. This proves the guarded assertion in IE₁ and hence in U.

**Simpler two-way move when `n≡1 (3)`.** In this branch all four mod-4 patterns of the even coordinates occur with the odd coordinate first. First get a representation with all four coordinates nonzero modulo 3. Otherwise each has exactly one such entry; minimize the positive gcd of the three others (nontriviality). The basic tool on those three preserves the distinguished entry and shrinks the gcd. Now fix any one coordinate and pick signs on the remaining three v so that the signed entries are all equal modulo 3. The reflection through the signed line, `v↦2(b·v)b/3−v`, is integral. Fixing the odd coordinate keeps the three even coordinates unchanged modulo 4. Fixing any even coordinate toggles **the other two** even coordinates between 0 and 2 modulo 4, since now `(b·v)/3` is odd. This gives all four patterns, a guarded positive search as before. In contrast a **triple** at `n≡1 (3)` has exactly one unit mod 3 and cannot use this all-nonzero move.

**Escape at 9.** Let `𝒟` consist, up to overall sign, of all ordinary quaternions with exactly one, two or four nonzero coordinates, each `±1`. They have norms 1, 2 or 4. Their projective directions modulo 3 are distinct and exhaust the nonisotropic ones (just count nonzero coordinates modulo 3). Each D normalizes the Lipschitz order by conjugation: coordinate units do so; conjugation by `1+i` rotates the other axes by a quarter-turn; by `(1+i+j+k)/2` it cycles the axes. Permutations and signs in these descriptions follow also from the signed permutation matrices of their conjugations by the quaternion formula.

Suppose `3∤n` and we have a point Q of norm n **not** proportional over the fraction field to any D. Then there is a point of norm n whose reduction modulo 9 is not proportional to any D (i.e. not a unit multiple modulo 9). Otherwise fix D picked by the supplied direction modulo 3. Minimize the positive vector gcd of `W=Q D̄` for norm-n points in that direction with nonzero vector part of W. Each W is scalar modulo 9. Apply the basic tool to W and put

```
              Q' = B Q (D⁻¹ B̄ D)/3,        Q' D̄ = B W B̄/3.
```

The first numerator is integral and divisible by 3 (multiply by D̄ and use its invertibility modulo 3). The second identity shows that Q' is in the same projective direction modulo 3, since `9|g` and the scalar part is unchanged. This contradicts minimality. Only the finite positive escape conclusion transfers; nonproportionality of the supplied point is open, by minors. To specify the transfer literally, for each search quantify universally over `n≥1` and Q with integer coordinates; use these open guards (after the finite residue splits, or supplying quotient witnesses):

```
    NQ=n,  3∤n,  n≡1 (8),  at least two coordinates of Q nonzero
       ⇒  ∃ |Q'_i|≤n : NQ'=n and two Q'_i ≡2 (4);
    NQ=n,  n≡1 (24),  at least two coordinates of Q nonzero
       ⇒  ∃ four norm-n points with odd entry first and all four patterns on the other entries (bounds n);
    NQ=n,  3∤n,  for every D in the fixed list some 2×2 minor of (Q,D) nonzero
       ⇒  ∃ |Q'_i|≤n : NQ'=n and Q' mod 9 outside all unit multiples of the list.
```

Residue tests in the outputs use quotients bounded by `n+1`. Neither guard holds at `n=1`; neither says a square or twice a square must have a qualifying input. The output need not be reachable by an externally finite iteration from the supplied point. In particular at an infinite prime P any norm-P point qualifies for the second guard: proportionality to D would give `P=N(D) t²` with t integral, impossible.

## 2. Weak approximation statement

Let R be any signed model of U, P a positive infinite prime and suppose `NQ=P` has a point in `O(R)`. Write `P_ℓ∈ℤ_ℓ` for the compatible ordinary remainders for each ordinary rational prime ℓ; all are units by primality and Bézout. For Q use `Q_ℓ` likewise and put `Q_∞=st(Q/√P)` coordinatewise, taking standard parts in the ordered real closure (bounded elements give real numbers via rational cuts). Consider the compact space

```
   S³ × ∏_ℓ { q ∈ O(ℤ_ℓ) : Nq=P_ℓ } .                         (1)
```

**Theorem (external, about every such model; not a single `∀E₁` assertion).** The images of all the norm-P points in R are dense in (1). Thus all nonempty ordinary open caps and simultaneously all compatible **fixed** ordinary congruences are attained. Compatibility means coming from an actual local point of (1), not just solving one congruence with no lift promised. No equidistribution, uniformity in a growing modulus or radius, or exact slicing is asserted. For example an all-squares model cannot hide P by making the four-square points all scalar at a fixed ordinary prime, or by omitting even one fixed patch on the ordinary sphere. If the zero slice has the requisite local points, a pattern can include a zero modulo any one fixed ordinary modulus together with an arbitrarily small fixed cap around a point of its real zero slice.

The infinite prime assumption is used only for the unit remainders and to supply §1's nonproportionality guard. The escape at 9 is essential: as a comparison suggested by the reviewer, `ℤ+tℚ[t]`, t positive infinite, has `P=t²+1` prime (evaluation at i has image `ℚ(i)` and kernel `(P)`, since a polynomial quotient by P retains integral constant term). The point `1+t i` qualifies but every norm-P point specializes at `t=0` to a coordinate unit, and this specialization gives all its ordinary remainders. There is no escape at 9. This comparison ring is **not** a model of U.

The issue is not finding an orbit in one elementary extension of the ordinary integers. We have no point-count or transfer theorem from such an extension to R. The method is instead to saturate the **external** set of shadows by all rational left and right moves that land integrally. A finite union of exceptional arithmetic orbits at 3 would have to remain finite even when moves at every other odd prime are allowed. The escape at 9 rules this out.

## 3. Rational moves

For odd ordinary ℓ let `Γ_ℓ=O(ℤ[1/ℓ])¹`, superscript 1 denoting reduced norm one. At ℓ use a splitting identifying `O(ℤ_ℓ)` with `M₂(ℤ_ℓ)`, and thus the norm-one group over `ℚ_ℓ` with `SL₂(ℚ_ℓ)`. The real norm-one group is `K=SU(2)`. We use three facts:

1. If B,C are in `Γ_ℓ` and `B Q_ℓ C` is integral, then `B Q C` is in `O(R)` with norm P. Indeed clearing denominators requires only ordinary powers of ℓ, tested by those remainders. The actions on all shadows are multiplication by the same B,C.
2. For any local g of ℓ-adic unit norm (i.e. its norm lies in `ℤ_ℓ×`) there exists `C∈Γ_ℓ` with `gC` integral. Take the ordinary lattice of elements of `O(ℤ[1/ℓ])` lying in `g⁻¹ O(ℤ_ℓ)` at ℓ. It has covolume 1: the only changed local lattice has multiplier determinant `Ng⁻²` of absolute value 1 (equivalently compare indices modulo a sufficiently high ordinary power of ℓ after scaling). Norms on this lattice are integral, by integrality away from ℓ and the local unit norm. Ordinary Minkowski gives norm 1 since the real open ball of radius `√2` has volume `2π²>16`. In particular `Γ_ℓ` is cocompact in `SL₂(ℚ_ℓ)` by taking g of norm one, and discrete since ℓ-adic boundedness in `Γ_ℓ` bounds denominators while the real coordinates are bounded.
3. By the Kneser–Platonov strong approximation theorem with `S={ℓ}` (**real place in the target**), `Γ_ℓ` is dense in `K × ∏_{r≠ℓ} O(ℤ_r)¹`. Indeed `SL₁` is an absolutely almost simple simply connected group split at ℓ, and the indicated integral subgroups are compact open even at 2. At 3 we may also pass to any finite-index congruence subgroup Λ; its real projection is dense by connectedness of K. We use subgroups contained in the kernel modulo 5 so they are torsion-free (the ordinary 5-adic principal matrix subgroup has no torsion, by the binomial expansion).

Below we need no effective constants in any of these facts.

## 4. An ordinary double-orbit lemma

Here are details to avoid needing an orbit theorem with unspecified treatment of compact factors. Set `F=ℚ₃`, `G=SL₂(F)`, `L=G×K`. Take discrete subgroups `Λ_i⊂L` whose projections to G are injective, torsion-free cocompact lattices and whose projections to K are dense. Put `X_i=L/Λ_i`, and let `X_i⁰` be the quotients with the K factor forgotten. These spaces are compact metrizable. In `X₁×X₂` let Y be closed and invariant under diagonal G. Then:

* either Y is the whole product;
* or its projection in `X₁⁰×X₂⁰` is a finite union of compact diagonal G-orbits, on each of which the two stabilizers in G are commensurable.

**One factor.** Write `U(s)=[[1,s],[0,1]]`, `D(t)=diag(t,1/t)`; these act in the G factor only. The upper unipotent group acts minimally on each X (every orbit is dense). To see this take a nonempty compact minimal unipotent set M, and `z∈M`. Returns to any relative neighborhood of z are syndetic in F: finitely many translates of the neighborhood cover M by minimality and compactness. In particular for `|s_j|₃→∞` we can arrange

```
              U(s_j)z=(g_j,k_j)z,            (g_j,k_j)→1.
```

The lower left entries `c_j` of `g_j` are nonzero eventually. Otherwise `g_j⁻¹ U(s_j)` is in a conjugate of the projected lattice and is upper triangular with unit diagonals in `ℤ₃×`. Its powers are bounded by the ultrametric inequality, so it has finite order by discreteness and is trivial, impossible. For each `t∈F×` choose `a_j,b_j` by row and column addition so

```
             U(a_j) g_j U(−b_j) = [[t,0],[c_j,1/t]].
```

Take an accumulation point of `U(b_j)z` in M. Its translate by `D(t)` belongs to M by the identity and `k_j→1`. Since the diagonal normalizes the unipotents, minimality gives `D(t)M=M`. Thus M is invariant under the upper triangular group.

That group acts minimally on X: equivalently the projected lattice acts minimally on `ℙ¹(F)×K` with its accompanying K rotations (invert representatives to interchange left and right). For clarity, write Γ for the projection in G, and `ρ:Γ→K` for those rotations. Given a target boundary point `g∞`, decompose `g D(t_j)=γ_j h_j`, `γ_j∈Γ`, `|t_j|₃→∞`, with `h_j` precompact by cocompactness. Pass to limits `h_j→h`, `ρ(γ_j)→k`. For any initial x and any `γ∈Γ` such that `γ x≠h0`, one has `γ_j γ x→g∞` by the diagonal action. Such `ρ(γ)` are dense in K: the forbidden set, if nonempty, is a coset of a solvable subgroup, whose closure in K is still solvable and hence has empty interior (K connected and nonsolvable). This also permits arbitrary approximation of the K target. This proves minimality, since compact minimal sets exist inside each nonempty closed invariant subset.

**Two factors.** Call a point of Y isolated transversally if, in a product chart centered at it, all nearby points of Y have the same G displacement in both factors (no condition on the compact displacements). This is an open property in Y, invariant under diagonal G. If every point has it, finitely many such neighborhoods cover Y. The projected set is a finite union of diagonal orbits, with finite fibres over either coordinate: one can take the charts small with displacements injective at the projected basepoints. Each orbit is compact: over the identity coset of one coordinate its fibre is a finite orbit of the lattice stabilizer, so the common stabilizer has finite index in that lattice. This also proves commensurability.

Otherwise take a point `z=(z₁,z₂)` in a compact minimal diagonal-unipotent set among the nonisolated points. By normalizing the first G displacement using diagonal G, there are points of Y

```
          ((1,k_j)z₁,(δ_j,l_j)z₂),      k_j,l_j→1,     1≠δ_j→1.
```

We can arrange that `δ_j` is not upper unipotent. If not, throughout a sufficiently small chart at z every pair of G displacements `(g,h)` satisfies `g⁻¹h` upper unipotent. Take a large simultaneous return `U(s)z` in this chart, with displacements g,h so close to 1 that g cannot be upper triangular, by the bounded-powers argument for the first factor. Now apply this same `U(s)` to the displayed nearby points. They are still in the chart for large j; because the `δ_j` commute with `U(s)`, the displacements are `g, δ_j h`. Hence `g⁻¹δ_j g` is upper unipotent. The unique fixed point of a nonidentity upper unipotent on `ℙ¹` is ∞, forcing g upper triangular after all.

Write `δ_j=[[a,b],[c,d]]`, suppressing j. At least one of c and `d−a` is nonzero for large j, since a triangular determinant-one matrix near 1 with equal diagonals is unipotent. Choose powers `λ_j` of 3 with absolute values tending to infinity so `λ_j(d−a),−λ_j² c` are bounded with maximum absolute value bounded below (take the largest scale with maximum at most 1). Pass to limits `α,β`, not both zero. For any `t∈F` choose returns `s_j` with `s_j/λ_j→t` and `U(s_j)z→z`, by syndetic returns in that minimal set. Indeed for any fixed neighborhood the required correction to `λ_j t` is bounded; shrink neighborhoods sufficiently slowly. Conjugation gives

```
              U(s_j) δ_j U(−s_j) → U(αt+βt²).
```

The off-diagonal entry is `b+(d−a)s_j−cs_j²` and `cs_j→0`. Compact displacements commute with G. We conclude that Y contains `(z₁, U(αt+βt²)z₂)` for every t. The polynomial image contains balls of arbitrarily large additive radius: immediate for a linear map, and for a quadratic complete the square and use `1+3ℤ₃ ⊂ (F×)²`. By minimality and syndetic visits in the second individual factor, Y contains `{z₁}×X₂`. Diagonal invariance and first-factor minimality give the whole product.

## 5. Ruling out the exceptional orbits

Identify norm-`P₃` local quaternions with matrices of determinant `P₃`. First consider the union of double cosets

```
                  Γ₃ Q₃ Γ₃
```

over all norm-P points in R. The union is taken in the **field** group, without imposing integrality yet. We claim it cannot be contained in finitely many such double cosets of projectively rational quaternions. Here projectively rational means a scalar times a nonzero rational Hamilton quaternion.

Suppose otherwise and fix a point with `Q₃` projectively represented by rational A, chosen primitive integral. For an odd ordinary `ℓ≠3` and **any** `B∈Γ_ℓ`, choose `C∈Γ_ℓ` with `B Q_ℓ C` integral by §3. Then `B Q C` is a point, so `B A C` is projectively in one of finitely many `Γ₃` double cosets over `ℚ₃`. This projective equality between rational quaternions is already over ℚ (compare one nonzero entry), hence holds over `ℚ_ℓ`. In particular `B A C` stays bounded at ℓ: `Γ₃` consists of integral units there, and the scalar is bounded by taking norms since `N(B A C)=NA` is fixed. The inverse of `B Q_ℓ C` is integral since `P_ℓ` is a unit. Thus

```
            B (A Q_ℓ⁻¹) B⁻¹ = (B A C)(B Q_ℓ C)⁻¹
```

stays bounded for every such B. By cocompactness it stays bounded for the full local norm-one group (write a group element as a compact multiplier on the left times B). Conjugating by upper and lower unipotents shows `A Q_ℓ⁻¹` scalar. Therefore at every odd ℓ, **including** 3, A is projectively `Q_ℓ`, and has unit norm there by primitivity and `P_ℓ∈ℤ_ℓ×`.

It follows that NA is a power of 2. Since a sum of four integer squares divisible by 8 has all coordinates even, A is one of `±𝒟`. Thus **every** Q has one of the forbidden directions at 9, contradicting §1. This is the point of using the other ordinary primes as well as 3: a rational commensurator at 3 alone could have other poles.

## 6. Prescribing all ordinary places

Fix a desired basic open set in (1). Choose an ordinary modulus m prime to 3, divisible by 5, capturing all requested finite precisions away from 3. Use `Λ=Γ₃(m)` (identity modulo m). There are finitely many residue classes of Q modulo m. By §5 one such class has its `Q₃` not contained in any finite union of projectively rational `Γ₃` double cosets. Fix `B₀∈Γ₃` such that left multiplication by `B₀` puts this class in the requested residues modulo m. This uses §3.3: multiply a desired local point by the inverse of the original local point, of the same unit norm. This preliminary multiplier is not yet required to land integrally at 3.

For this class put `q=(B₀ Q₃,B₀ Q_∞)` and fix `f=(f₃,1)` with `det f₃=P₃`. Thus `x=q f⁻¹∈L`. Apply §4 to the closure of the union of diagonal **L** orbits of

```
             (Λ, x (fΛf⁻¹))     in    (L/Λ) × (L/(fΛf⁻¹)),
```

using graph embeddings at 3 and infinity. If its projection had the finite-orbit description, every `B₀ Q₃` would commensurate the projected Λ and these matrices would lie in finitely many projected Λ double cosets (compare fibres with first coset fixed). Such a commensurator is projectively rational. Indeed it conjugates a finite-index subgroup of Λ into the rational quaternion algebra. That subgroup generates the algebra over ℚ: its real projection is dense by connectedness, so its real linear span is the whole quaternion space. Thus conjugation is a rational algebra automorphism, inner by Skolem–Noether; after removing a rational quaternion it is scalar at 3. This contradicts the choice of class.

Consequently the orbit union is dense. By the open quotient maps this means `Λ q Λ` over the indicated points is dense in the determinant-`P₃` fibre times K: on two representatives take the inverse of the first times the second, then multiply by f. In particular choose B,C in Λ and such a Q with `B B₀ Q₃ C` **integral** in the desired 3-adic neighborhood and with real direction in the desired cap. By §3.1 the rational move `B B₀ Q C` lands in `O(R)`; it satisfies the prescribed residues at every prime of m as well. This proves §2.

**Replay.** No numerical computation. Check the two content descents and the mod-3 kernel exchange in §1, the three rational-move facts in §3, the triangular and quadratic shears in §4 and the order of the two compactness arguments (§5 uses all ordinary odd primes before §6 fixes a congruence subgroup). None asserts that R has an internal sequence of moves. The orbit argument involves only ordinary rational denominators. The remaining difficulty for `QUAD` §18 is an exact ternary slice, not an ordinary local condition.

## 7. A moving-height theorem: small intertwiners from **every** starting point

**Theorem.** Under §2's hypotheses fix any norm-P point `Q₀`. For each fixed ordinary `ε>0`, density in (1) still holds if we restrict to Q with an intertwining

```
              B Q₀ = Q C,        NB=NC=m,      1≤m≤P^ε,             (7)
```

for integral B,C. Use a smaller positive rational exponent if necessary to read the bound in the real closure. This is not a claim that one witness works for all ε, nor a bound for unbounded local precisions. Unlike qualitative density, (7) links the output to the supplied point. If `Q₀=a+b i`, for instance, **all four** coordinates of `m Q` are linear combinations of a,b with coefficients bounded in absolute value by m, by `m Q=B Q₀ C̄` and multiplicativity of the norm.

**A local-or-global alternative from §§3–6.** Let T be any nonempty family of points closed under §3.1's moves, at all odd ordinary primes. Then it is dense as in §2, or **each** Q in T has some `D∈𝒟` (depending on Q but not on the prime) such that `Q_r` is projectively D at **all** odd ordinary r. Indeed if the 3-adic double cosets are not contained in a finite union of projectively rational ones, §6 works unchanged within T. Otherwise §5 up to its last contradiction gives the claimed alternative. The escape at 9 alone would not dispose of a restricted family: minimizing a gcd over all points need not stay in T.

For this proof take T to consist of the points (7) with `m/P^ε` infinitesimal, i.e. smaller than every ordinary positive rational. It contains `Q₀`. It is closed under the required moves: for rational norm-one elements U,V with denominators supported at the prime in §3.1, clear denominators by one ordinary f; use `f U B, f V⁻¹ C` for `U Q V`, with norm `f²m` (here the prime in §3.1 is always ordinary). Suppose T satisfies the exceptional alternative. Fix D for `Q₀` and put

```
                W₀=Q₀ D̄ = t + v,         g=content(v)>0.
```

The positivity follows by the nonproportionality guard in §1, and `g²≤4P`. At every odd ordinary prime r the r-adic image of W₀ is scalar. Hence `t_r²=N(D)P_r`.

Now consider points Q of T for which `Re(Q D̄)=t`. For each such point the vector part of `Q D̄` is zero in **every odd ordinary completion**: its squared length there is `N(D)P_r−t_r²=0`, and it is a scalar times the vector part of an **ordinary rational quaternion** by the exceptional alternative. That rational vector has vanishing rational sum of squares; no anisotropy over `ℚ_r` is being assumed.

**Peeling lemma (in U).** Let ℓ be any odd ordinary prime, `H,M≥1` in R with `ℓ∤M`. With initial `Q₀,D,t,g` as above (only `g>0` required) there are `m,B,Q` and a positive g' such that

```
   NB=m,  1≤m<ℓH,  (m,M)=1,   g=m g',
   B Q₀ = Q (D⁻¹ B D),   Re(Q D̄)=t,   content(Im(Q D̄))=g',
   either m≥H or ℓ∤g'.                                           (8)
```

This is a new bounded-existential search; in particular `m` is **not** required to be a pure ℓ-power. For implementation one may supply the initial gcd row and all initial data with open guards, take the fixed conjugation `D⁻¹ B D` as a signed permutation, and bound `|B_i|≤ℓH`, `|Q_i|≤NQ₀`, `g'≤g`. Content and coprimality are certified as in §1. The equality of norms of Q and `Q₀` follows by cancellation.

To prove (8) in IE₁ minimize the positive g' in the first two lines; the identity move starts the search. If `m<H` and `ℓ|g'`, let `w=Im(Q D̄)/g'`, primitive. There exists an ordinary quaternion A of norm ℓ with `A w Ā` nonzero modulo ℓ. Indeed in `M₂(𝔽_ℓ)` the nonzero traceless matrix w is nonscalar, so has a non-invariant line. A norm-ℓ matrix quaternion with that kernel exists: the ordinary inverse image lattice of the equations annihilating the line has index `ℓ²`, and all its norms are divisible by ℓ. Apply ordinary Minkowski with squared radius `2ℓ`, getting norm ℓ. Now `im Ā=ker A` proves nonvanishing. The content of `A w Ā` is 1, since it divides `ℓ²` by multiplying back.

Replace `B,m` by `A B,ℓm` and Q by `A Q (D⁻¹ Ā D)/ℓ`. This last quaternion is integral by the mod-ℓ scalarity of `Q D̄` and invertibility of D there. Its product on the right by D̄ is `A (Q D̄) Ā/ℓ`, preserving the scalar part and reducing content to `g'/ℓ`. All other conditions persist, contradicting minimality. Only (8) transfers to U, by §1's comparison. In particular we did not assume externally that the minimizing B is a product of an ordinary finite sequence of steps.

**Simultaneous use.** Pick an ordinary positive integer k with `1/k<ε` and put `H=⌊P^{1/k}⌋`. Choose `k+1` distinct odd ordinary primes `ℓ_i`. Apply (8) in turn, always to the original point, with

```
                 M_i = ∏_{j<i} m_j · ∏_{j>i} ℓ_j .
```

This is prime to `ℓ_i` because all earlier searches protected the future primes. All resulting Q are in T by `m_i<ℓ_i H`. By the scalar-part observation all resulting vector contents are divisible by `ℓ_i`, so every `m_i≥H`. The `m_i` are pairwise coprime divisors of g. Thus `g≥H^{k+1}` contradicts `g²≤4P` at an infinite P. This rules out the exceptional alternative and proves (7).

**Why the extra guard matters.** External iteration by a fixed prime cannot strip an infinitely divisible component, and (8) by itself does not give a pure prime power near an arbitrary H. Coprimality with earlier outputs and later primes replaces that unavailable specification. The argument uses a fixed finite number of instances of (8), not induction on the infinitesimal condition defining T. The m in (7) can be nonstandard. The argument also reproves §2 without using the special escape at 9.

## 8. Actual triples: short conjugations escape every algebraic curve

**Theorem.** Let P be a positive infinite prime of R with a supplied integral triple `v₀·v₀=P`. Assume there are infinitely many **ordinary** primes `ℓ≡1 (4)` where `−P` is square modulo ℓ. For every fixed ordinary `ε>0` consider the integral triples v obtained by

```
              v = Ad(B) v₀ := B v₀ B̄ / m,        B∈O(R),
              m=NB ≡1 (4),        1≤m≤P^ε .                         (9)
```

Identify triples with pure quaternions. Then `st(v/√P)` for these triples is **Zariski dense** in the ordinary real unit sphere. Equivalently for any real polynomial not identically zero there, there is a triple as in (9) whose real shadow avoids its zero set. We may choose the exponent positive rational below the specified ε. Section 8 allows any residue class of P. At `P≡1 (8)` all these triples have the original type: one odd coordinate of B gives a rotation matrix with odd diagonals and zero off-diagonals modulo 4. In particular at a hypothetical all-squares prime the root of −1 supplies `v₀`, and the ordinary-prime hypothesis follows by `notes/z110/QUAD.md` §4 and ordinary Dirichlet (or the elementary infinitude of primes `1 mod 4`). Thus even there the triples cannot all stay in one finite collection of cones cut out by polynomial equalities, e.g. coordinate planes. This is **not** ordinary topological density or even a second type.

Ordinary inputs here beyond the elementary ones of §1: ordinary finiteness of the invertible ideal class group of an imaginary quadratic order, basic algebraic geometry of curves over ℂ (finitely many irreducible components, proper closed subsets of an irreducible curve finite), and ordinary compactness/elementary extension. There is no spectral gap, quantitative mixing, internal counting, or theorem on Hecke orbit closures assumed. The proof does not need §§4–6.

**Bookkeeping.** Suppose a nonzero restriction of a real polynomial to the sphere vanishes on all the directions in (9); write Z for its zero set on the sphere. Fix an ordinary integer `k≥2` with `1/k<ε`. In every elementary extension with the old inputs, any point reached with `m≤P^{1/k}` still has shadow in Z: a shadow outside would belong to a smaller ordinary rational open ball with closure disjoint from Z. Membership for the scaled vector in that smaller ball is first-order (clear radicals or use ordered real closed field elimination), as are the identities and bounds. Transfer back to R. We will use at most two nonordinary moves, each of norm `≤P^{1/(4k)}`, and externally finite products of ordinary moves. In one limiting operation the resulting **cumulative** bound is checked separately. Products compose the conjugations and multiply norms.

### 8.1. Rays and the bounded-direction test

Fix one of the indicated ℓ and a current v. In the usual local splitting at ℓ the traceless `v_ℓ` has two distinct eigenvalues `±√(−P_ℓ)` with unit difference (ordinary Hensel), so choose an eigenbasis matrix `E∈GL₂(ℤ_ℓ)` in either order. For each ordinary n≥0 take an ordinary integral quaternion `B_n` of norm `ℓⁿ` killing the first eigenvector modulo `ℓⁿ`, starting with `B₀=1`. For existence take the inverse image lattice as in §7: its index is `ℓ^{2n}` since the vector is primitive; its determinants are divisible by `ℓⁿ`, and ordinary Minkowski gives the required norm. Equivalently,

```
      B_n = E_n diag(ℓⁿ,1) E⁻¹,            E_n∈GL₂(ℤ_ℓ).             (10)
```

The `v_n=Ad(B_n)v` are integral: denominators can occur only at ℓ and the local expression with `E_n` is integral. This is just an ordinary residue check in R. The steps `B_{n+1} B_n⁻¹` are likewise ordinary integral quaternions of norm ℓ, and in general the segment `B_j B_i⁻¹` for `j>i` has (10) with `E_i,E_j,j−i` in place of `E,E_n,n`. It is primitive at ℓ; in particular its real rotation is not the identity. Call the sequence a ray. Its first eigenline at stage i is the first column line of `E_i`.

For an ordinary rational vector u, if `Ad(B_n)u` stays ℓ-adically bounded on any unbounded subsequence then u, as a traceless matrix, preserves the first eigenline. Indeed in (10) the lower left entry in the E basis is multiplied by `ℓ^{−n}`. Conversely preservation gives boundedness on the entire ray. In this case the ordinary rational images of u form a **finite set**, since denominators outside ℓ remain bounded and real lengths are constant. If boundedness holds on both rays (one for each eigenline), u is diagonal in the E basis and, for nonzero u, `v_ℓ` is proportional to u. All these statements also apply starting at an intermediate stage.

**A real consequence.** Put `x=st(v/√P)` and `x_n=Ad(B_n)x`. If a value occurs twice, the intervening nonidentity rational rotation fixes that value, so it and hence x lie on rational axes (a rational matrix with one-dimensional 1-eigenspace has a rational eigenvector). If any value occurs infinitely often, write x as a real multiple of a rational u. The rational images of u then repeat infinitely often, so by the test they form a finite set along the whole ray. Thus an infinite real ray (infinitely many distinct points) visits every given real point only finitely often.

### 8.2. Peeling off an axis

Let u be an ordinary primitive integer vector, `d=u·u>0`. Suppose `v_q` is proportional to u at every q in an infinite subset of our split primes. One may reserve any finite list of ordinary primes, excluding them from this subset. Then there is a conjugation fixing u, with norm `1 mod 4`, at most `P^{1/(4k)}`, coprime to the reserved primes, making the new `v'_q` **not** proportional to u at some q in the subset. Proportionality at a reserved prime where it held is retained.

To see this put `g=content(u×v)`. It is positive: otherwise v is an integral multiple of u by a Bézout row and `P=d t²`, impossible. Also `g²≤d P`. Take an indicated `q∤d`. Since `v_q` is a unit multiple of u and `−P` splits at q, `−d` is square modulo q. There is an ordinary quaternion `A=s+t u`, `s,t∈ℤ`, of norm `q^h` for some ordinary positive h, primitive at q. Indeed in the quadratic order `ℤ[√−d]` take one of the two coprime ideals above q (invertible since `q∤2d`), to the power h equal to its order in the ordinary class group. Its generator has norm `q^h` and is not divisible by q. Both A and Ā commute with u.

If `q^h|g`, one of `Ad(A), Ad(Ā)` acts integrally on v and cuts g to `g/q^h`. First, v is scalar times u modulo `q^h` by the minors and a Bézout row, so both results are integral. For `w=(u×v)/g` choose a local basis diagonalizing u. This is possible with unit difference of eigenvalues. The matrix w has zero diagonal since it anticommutes with u, and at least one off-diagonal entry is a unit. The diagonal entries of A have valuations 0 and h in some order by primitivity and norm. Consequently for one of the choices `A w Ā` is nonzero modulo q and hence primitive by multiplying back (content divides `q^{2h}`). Rotations preserve the cross product and fix u, proving the claim.

With parameters `H,M≥1`, `q∤M`, this gives a version of (8) in U:

```
     NB=m≡1 (4),    1≤m<q^h H,   (m,M)=1,   B u=u B,
     v'=Ad(B)v integral,      g=m g',   g'=content(u×v')>0,
     either m≥H or q^h∤g'.                                           (11)
```

Again minimize g' in the first two lines in IE₁; composition on the left by the indicated A or Ā gives the step, and `q≡1 (4)`. Transfer (11) only. The guard just supplies a nonzero cross product and its gcd data, with `H,M` as stated. All coordinates are polynomially bounded as in (8), since `v'·v'=v·v` and `q^h` is ordinary. The local calculation can equivalently be made modulo `q^h` and q inside that argument; no infinite split hypothesis is used in the transfer.

Take `H=⌊P^{1/(8k)}⌋`, use `8k+1` such primes, and use §7's coprimality guards including the reserved primes in every M. As there, not all m can reach H. Any smaller output gives the required escape since the cross product remains nonzero modulo `q^h`. This is a genuine change of ordinary local direction by one possibly nonordinary move. At the reserved primes the inverse of B is integral and B commutes with u, as required.

### 8.3. An infinite ray produces a circle

If every real ray from `v₀` is finite, §8.1 first gives a rational axis u for its real shadow, then by the test on both rays `v₀,ℓ` is proportional to u at every indicated ℓ. Take u primitive. Apply §8.2 once. The new real direction is unchanged, and at the escaped prime one of the two real rays must be infinite by the same test. Thus, with or without this first peeling, we have an infinite real ray contained in Z.

Complexify the sphere equation and the equation defining Z. Since the affine quadric is irreducible and our restriction is nonzero, we have only finitely many curve and point components. The finite set of ordinary rotations of norm ℓ used for the steps gives only finitely many exceptional intersections: for each component curve and each step, the points landing in a given component (even the same one or a point) form a finite set unless the whole curve is mapped onto that component. Include intersections of distinct components and the point components. By §8.1 the infinite ray eventually avoids these exceptional points. Thus along its tail whole curves are mapped to whole curves.

Some curve is visited infinitely often, and infinitely many distinct rational rotations preserve it (products from one such visit to the others; images of the real point take infinitely many values). It is a circle on the real sphere with a rational axis. Indeed the stabilizer contains nonidentity rational rotations arbitrarily close to the identity by compactness, taking quotients. Such a sufficiently close rotation has infinite order, since for finite order its rational trace is an algebraic integer and hence an integer. The powers are dense in the circle group about its rational axis. A real point of the curve off the axis sweeps out a circle of positive radius, and its complex plane section is an irreducible curve, necessarily our component. Write u for a primitive integral vector along this axis.

The return segments send u to `±u`. Choose a visit i with infinitely many later returns j for which the intervening rotation fixes u (split by the sign relative to a fixed visit). By §8.1, u preserves the first eigenline at i. Choose one such j and put `D=B_j B_i⁻¹`. It commutes with u; the two eigenlines of u over `ℚ_ℓ` are distinct because `u²=−d≠0` and one eigenline is rational over `ℚ_ℓ`. D preserves that first line and acts on it by a scalar of valuation `j−i` by (10), since it sends a primitive generator to `ℓ^{j−i}` times a primitive generator. On the other eigenline its eigenvalue is a unit.

In this eigenbasis of u the matrix of `v_{i,ℓ}` is upper triangular. Conjugation by D multiplies its upper right entry by a scalar λ of absolute value less than 1. Thus the powers converge locally to a scalar multiple of u. They also stay integral in the **original** lattice: the difference of the r-th iterate from `v_{i,ℓ}` equals the difference of the first iterate from it times `1+λ+⋯+λ^{r−1}∈ℤ_ℓ`. The first iterate was integral, and no other denominators occur. The real rotation has infinite order by the unequal local eigenvalue valuations (no positive power is scalar). It fixes u, and the real angle with u stays nondegenerate.

Pass to an elementary extension realizing this limit at ℓ, for example the ultrapower along positive ordinary powers of D with a nonprincipal ultrafilter. Each point comes with its cumulative intertwiner of norm at most `P^{1/(3k)}`: for every ordinary exponent the extra factor is ordinary and the possible first peeling used at most `P^{1/(4k)}`. Thus the same bound holds in the extension. We have reached a triple w in that extension with `w_ℓ` proportional to u, real shadow off its axis, and rotations by D available.

### 8.4. Propagation and contradiction

At **any** such point, with cumulative norm `≤P^{2/(3k)}`, the ordinary powers of D act integrally since its ℓ-adic direction is u. They fill a dense subset of the real circle around u through its real shadow. This remains true using only powers congruent to 1 modulo any fixed ordinary integer prime to ℓ: a positive power is the identity modulo that integer, and a positive power of an infinite-order rotation still has infinite order.

Take any other indicated q and either q-ray from this point. For a fixed n all the rotations by D just described with `D^r≡1 mod qⁿ` preserve the legality of the n-th q-ray move, since its norm is `qⁿ` and integrality tests only this modulus. Thus Z contains the image of the **whole circle** by that move, by closedness and §8's bookkeeping. There are only finitely many circles of positive radius in Z by the component argument. The rational images of u must therefore form a finite set along both rays (length fixed, axes determined up to sign). By §8.1 the local vector at q is proportional to u. This holds for every such q.

Apply §8.2 to w, reserving ℓ. The new point still has local direction u at ℓ and the same nondegenerate real angle. Its cumulative norm satisfies the bound of the preceding paragraph since `1/(3k)+1/(4k)<2/(3k)`. Propagation says its directions at **all** the other indicated primes are parallel to u. This contradicts the escape. The contradiction proves §8.

**Replay.** Check (10) and the bounded-direction test first. In (11) the power h is fixed for each q and u before applying the bounded search. In the circle argument the one fixed real axis comes from an exact recurrent component; no assertion that a dense set has an actual prescribed angle is made. Only one ordinary-place limit needs an elementary extension, with its cumulative bound checked before transfer.

## 9. Full weak approximation within the ternary type

**Theorem.** Take §8's hypotheses with `P≡1 (8)` and strengthen the supply of ordinary split primes to

```
    𝒮={q ordinary prime : q≡1 (4), −P square mod q},
    # {q∈𝒮 : q≤M} ≥ M^δ      for all sufficiently large ordinary M          (12)
```

for some fixed `δ>0`. This is a hypothesis only on **ordinary M**, using only the ordinary residues of P. In particular this holds under all-squares, by §8 and ordinary PNT in the progression `1 mod 4`. Then for each fixed ordinary `ε>0` the points in (9) are dense in

```
   S² × ∏_r { w∈ℤ_r³ : w·w=P_r },                                         (13)
```

where **at 2** require also the same odd coordinate position and the same type as `v₀`. Here r runs over the ordinary primes. Again compatibility is with actual local points. At an all-squares prime there is consequently **no finer obstruction by fixed real caps and fixed congruences** among the integral triples of type 0 (permute the initial triple for the odd position). The opposite type remains excluded under that hypothesis. This strengthens §8 there, but not for arbitrary infinite sets 𝒮.

The proof uses §8.2, not the algebraic-curve argument; also §3.3 strong approximation, §4 one-factor minimality, and the indicated §8/ordinary prime count for the all-squares application. Additional ordinary external inputs are elementary local matrix theory, ordinary measure and entropy theory (regular conditional probability on compact metric spaces, martingale convergence, Birkhoff, Lusin, Shannon entropy rules, the variational principle and affinity of dynamical entropy on invariant measures). All the entropy is on **ordinary compact spaces** obtained after taking shadows, with no counting hypothesis in R. The method is related to low-entropy/unipotent shearing arguments in homogeneous dynamics; we give the needed rigidity step directly rather than invoking a measure classification theorem. Here the large supply of distinct auxiliary prime moves at each scale replaces a recurrence-rate hypothesis. Upper semicontinuity of the entropy is deduced in §9.3 from a clopen symbolic factor with the full entropy.

### 9.1. The compact shadow and an irrational direction

Fix ε. Take the closure Y of the **union** over ordinary `0<η<ε` of the joint shadows of (9) with `m≤P^η`. A fixed ordinary extra multiplier is harmless since the exponent can be raised slightly. This set is closed under the following move at any `q∈𝒮`: take an ordinary integral quaternion B of norm q, conjugate at every place including the real one, provided the q-component stays integral. Indeed the condition is clopen, tested modulo q, and on actual triples it suffices for integrality in R. The same applies to fixed ordinary prime-power denominators with norm a power of q. We use both orientations of these moves.

For **some** `ℓ∈𝒮` there is a point in Y with ℓ-direction not proportional to a rational vector. To see it, start with `v₀`. If its direction at a split prime r is rational, say u primitive integral, then `v₀,r` is a unit multiple of u there: the scalar is integral by primitivity and its squared norm is a unit. In particular `r∤d=u·u` and `−d` splits at r. As in §8.2 there is an ordinary quaternion `D=s+t u` primitive at r, of norm `r^h`, acting by a rotation of infinite order (the two local eigenvalues have different absolute values). If necessary apply §8.2 once, reserving r, so there is another split ℓ where the resulting vector is not parallel to u. More precisely, if one is already available take it without peeling; otherwise all other split directions are parallel to u and the peeling applies, with `1/(4k)<ε`. Now the ordinary powers of D all act integrally since r remains aligned. At ℓ their orbit on this nonparallel direction has uncountable closure. Indeed the rotation powers have infinite compact group closure there, and a rotation fixing both u and the given nonparallel vector is trivial: in the local splitting over an algebraic closure, rotations about the nonisotropic u scale the two off-axis coordinates by reciprocal characters, faithfully as rotations. An infinite compact metrizable group is uncountable by Baire. This gives the desired point of the closed Y. If the starting direction was already irrational the first assertion needed no argument.

**Ordinary dynamics proposition (proved in §§9.2–9.6).** Start with arbitrary local units `P_r∈ℤ_r×`, `P₂≡1 (8)`, with (12) read at these units. Let Y be a nonempty closed subset of (13) with one fixed type and odd position at 2. Require it to be invariant under all legal norm-q moves of §9.1 for `q∈𝒮`, including both orientations, and to have an irrational ℓ-direction somewhere for one `ℓ∈𝒮`. Then Y is the whole type-restricted product. There is no nonstandard hypothesis in this proposition. A packet at a single ordinary integer has only rational directions (and at its prime factors fails the unit requirement). All nonstandard input to §9 is in constructing Y and the irrational direction.

### 9.2. Frames and commuting maps

Fix this ℓ and put `G=PGL₂(ℚ_ℓ)`, `K₀=PGL₂(ℤ_ℓ)`. The ℓ-direction is a traceless matrix of determinant `P_ℓ`, conjugate under `K₀` to a fixed diagonal `H=diag(s,−s)` with `s²=−P_ℓ`. Use **all** frames g in `K₀` with direction `g H g⁻¹`. Denote by Z the product of all other direction spaces, including the real sphere and initially the unrestricted norm shell at 2. Let Γ be the projective image of `O(ℤ[1/ℓ])×`, acting by conjugation on Z, hence isometrically for the product of the usual real and local metrics (the local units act integrally with integral inverse). Work on

```
                   X = Γ \ (G × Z),             γ(g,z)=(γg,γz).
```

Each point has a representative in `K₀×Z`, unique up to the projective coordinate units V. In fact to bring g into `K₀`, clear the elementary divisors of its lattice: after projective scaling that lattice has local basis `E diag(ℓ^n,1)`, E integral invertible; take a norm `ℓⁿ` quaternion killing the second column modulo `ℓⁿ` as in (10). The stabilizer of the standard vertex in Γ is V: scale by a power of ℓ to be primitive integral at ℓ, then determinant a unit forces norm 1. This also shows discreteness, and X is compact metrizable. The frames of Y thus give a closed subset `𝒴⊂X`, independent of the V ambiguity.

Right G acts on frames. Write `a=diag(ℓ,1)` and `U(t)=[[1,t],[0,1]]`. The map `T:x↦x a` preserves 𝒴 in both directions. Indeed in an integral frame g the re-normalization for `g a` takes a quaternion of norm ℓ killing the second column of g modulo ℓ; this eigenline condition gives precisely a legal move on Y. Likewise for the inverse with the other column.

For each `q∈𝒮∖{ℓ}` choose one of the two eigenvalues at q once and for all. There is a homeomorphism `T_q` of X given by left multiplication on g and simultaneous rotation of Z by an ordinary integral quaternion B of norm q killing the corresponding eigenline of the q-component modulo q. Such B exists by (10), is unique up to left multiplication by a unit (`B' B̄/q` is integral), and acts integrally on this component. The opposite eigenline move is inverse, as follows by writing (10) at q and using B̄. These maps preserve 𝒴, commute with right G and commute with one another. Here are the consistency checks. With a change of representative by γ, the new B' satisfies `B' γ B⁻¹∈Γ` projectively: at q the line is carried by γ to the specified one, so division by q cancels, and away from q and ℓ the factors are units. Its norm is that of γ. Similarly two distinct primes give products in either order with the same kernels at the two primes, so their ratio is a coordinate unit. The rule is continuous by clopen choice of B, and independent of g before normalization, proving the commutation claims. Unlike Γ on Z, `T_q` need not be isometric on the auxiliary coordinates: conjugation at q can lose a q-adic digit.

### 9.3. Positive entropy without counting triples

Use the finite clopen partition `𝒫` by the integral frame modulo `ℓ^b`, up to V, for a fixed `b≥2`. Choose canonical representatives by fixing the left-V ambiguity already modulo ℓ, where V acts freely. If two frames have the same names at times `−n,…,n`, their directions at time zero are congruent modulo `ℓ^{n+b}` in these representatives. In fact the relative matrix h on the right, initially identity modulo `ℓ^b`, changes to `a⁻¹ h a` under the map, and to `a h a⁻¹` under the inverse. The new relative matrix is still identity modulo ℓ, so no different V normalization intervenes. The names force both off-diagonals of h to vanish modulo `ℓ^{n+b}`. The diagonal part commutes with H, giving the assertion.

Write `N(n)` for the number of these two-sided `𝒫`-names on 𝒴. Suppose they grew subexponentially. At a fixed irrational ℓ-direction from §9.1 apply `T_q` with `q≤ℓ^{n/5}` as in (12), omitting ℓ. There are at least `⌊ℓ^{n/5}⌋^δ−1` choices, so for every sufficiently large n there are two distinct q giving identical names. Absorb the canonical V adjustments into their multipliers `B_1,B_2`. Thus the ordinary quaternion `D_n=B̄_2 B_1`, of norm `q_1 q_2`, commutes with the initial ℓ-direction modulo `ℓ^{n+b}`. Its vector part is nonzero (norm not a square) and every entry is at most `ℓ^{n/5}` in absolute value. The local centralizer modulo `ℓ^{n+b}` is diagonal in the given eigenbasis, since the eigenvalue difference is a unit. Thus `D_n,D_{n+1}` commute modulo `ℓ^{n+b}`, hence exactly for large n by the size bound on the products. Their nonzero rational vector parts are proportional. A single rational axis therefore works for every large n. Even dividing out the content of each vector part loses at most `n/5` digits by the same height bound. Hence that fixed axis commutes exactly with the initial ℓ-direction, making it rational, a contradiction. Thus for unbounded n, `N(n)≥⌊ℓ^{n/5}⌋^δ−1` (otherwise the same collisions work at every large n). By subadditivity of log word counts this clopen symbolic factor has positive topological entropy, hence so does T on 𝒴. The variational principle gives an invariant probability of positive T-entropy there.

We detail two entropy facts to handle the compact fibres and the direction of conditioning. Use `U_j={U(t):|t|_ℓ≤ℓ^j}` for every integer j; `T` expands this right action by one index. On X the unipotent action is free: a nonidentity unipotent stabilizing a point would be conjugate to a projective rational Hamilton quaternion with repeated eigenvalue, necessarily scalar by the sum of squares. Let `ℬ` be the sigma-algebra of the quotient by `U_{−b}`. Use all probabilities as probabilities on X, supported on 𝒴, **not** assuming 𝒴 invariant under U. For every T-invariant probability μ,

```
     h_μ(T) = h_μ(T,𝒫),        h_μ(T,𝒫) ≤ H_μ(𝒫₁ | ℬ),                  (14)
```

where `𝒫_i` observes time i. In canonical frames, normalize a unit entry in column one to 1, with pivot chosen modulo ℓ. Then ℬ is specified by the current label, Z, and the full first column and determinant of this normalized matrix. Indeed the remaining freedom is addition of a multiple of the first column with coefficient in `ℓ^b ℤ_ℓ` to the second. Within such a fibre the next label separates exactly the `U_{−b−1}` cosets by the relative-matrix computation.

To verify (14), on a given label the re-normalizing norm-ℓ multiplier B for T can be fixed: `B g a/ℓ` has reduction modulo ℓ determined by the label, so even the V adjustment is fixed. The new first column is B times the old first column, rescaled by a unit pivot, and the determinant is changed by the corresponding square of a unit. Thus finite digits of these two data propagate from the same precision and the label, and Z is rotated isometrically according to the label. For the first equality, refine the frame label to arbitrarily high precision and observe any fixed finite partition of Z with null boundaries for the projected measure. On a block of length n the extra frame digits are determined by the coarse name and the finer frame digits at the two endpoints: conjugation of h scales one off-diagonal up and the other down, so agreement to the finer precision at both ends suffices. For Z, an arbitrarily fine initial net label of finite entropy predicts every observation given the preceding frame labels, with uniformly small error by isometry, invariance and null boundaries. The entropy cost per symbol of an error of probability e in an alphabet of size L is at most the binary entropy of e plus `e log L`. Thus conditional on the block name, the refinement costs `O(1)+o_e(1)n` bits. These refinements can generate the Borel sets, proving the equality.

For the inequality approximate ℬ by a finite observation R of the indicated data (finite digits and a null-boundary partition on Z), including `𝒫`. Encode the n labels by the chain rule, paying also for a fixed finite initial observation of first column, determinant and sufficiently precise Z. From this and the labels through time i one can predict `R_i` with arbitrarily small error as above. Thus each subsequent label costs at most `H_μ(𝒫₁ | R)` plus the arbitrarily small entropy cost of the error in `R_i`. Divide by n, take limits and refine R to ℬ. This proves (14).

In particular entropy is upper semicontinuous on the T-invariant probabilities here (infimum of normalized block entropies for a finite clopen partition). Average the positive-entropy probability over finite boxes in the commuting `T_q`, increasing the side lengths and exhausting the primes. Each pushforward has the same T-entropy by commutation and invertibility, so the finite averages do too by affinity. We use (14) for **all** invariant measures here, not invariance of the partition under `T_q`. A weak limit along a subsequence is then a T-invariant probability μ on the closed invariant 𝒴 of positive T-entropy, invariant under every `T_q`.

### 9.4. Conditional balls and good radii

For each j let `ν_{x,j}` be the probability on `|t|_ℓ≤ℓ^j` given by the conditional distribution of μ on the `U_j` orbit through x, in coordinates `t↦x U(t)`. The quotients are compact metric, so regular conditional distributions suffice. Use versions assigning the same orbit probability at all points of a good orbit before translating to these coordinates. For μ-almost every x they are supported on points of 𝒴. We use:

* `ν_{T_q x,j}=ν_{x,j}` almost surely, by commutation and invariance. T pushes the probability at j to that at `j+1` by `t↦t/ℓ`.
* For `j≥0` the conditional probability on each smaller `U₀` suborbit of positive mass is the normalized restriction, translated to the new origin. This holds for almost every parent orbit by disintegration (the refinement has finite index). Similarly for consecutive indices.

All almost-everywhere requirements used for countably many indices and prime moves may be imposed simultaneously. Let `p_j(x)=ν_{x,j}(|t|_ℓ≤ℓ^{j−1})`, the probability of the child's coset at x. It is positive almost surely. By (14) and the next-label separation,

```
                     ∫ −log p_{−b}(x) dμ(x) = H_μ(𝒫₁ | ℬ)>0.
```

Consequently for a set of positive μ-measure the averages of `−log p_j(x)` for j increasing to infinity tend to a positive number (apply Birkhoff for `T⁻¹`). On this set one can make the proportion of k with

```
                 ν_{x,k}(|t|_ℓ≤ℓ^{k−L}) > 1/4                         (15)
```

arbitrarily small by choosing a sufficiently large **fixed** L, up to shrinking to a positive-measure subset. Indeed the left side is a product of the last L child probabilities. For each L apply Birkhoff to the indicator of the bad block; its limiting frequency is its conditional expectation on the invariant sigma-algebra. Those conditional expectations decrease to zero on the positive-average set by Birkhoff for the log in the other time direction and monotone convergence.

Here is the simultaneous version we need. For any sufficiently small prescribed `ρ>0` choose L, a compact set K of measure arbitrarily close to one where `x↦ν_{x,0}` is weakly continuous (Lusin, within the full-measure set where the underlying conditional distribution is constant on each good compact orbit and supported on 𝒴), a set E of positive measure and an ordinary threshold J such that for every x in E:

1. For `N≥J`, at most `ρ N` of `1≤k≤N` satisfy (15).
2. For `k≥J`, `ν_{x,k}{t : x U(t)∈K}>9/10`.

For 1 use the preceding limits and choose a uniform threshold on a positive-measure subset. For 2, the displayed probabilities are conditional expectations of `1_K` along the decreasing sigma-algebras of the compact orbit quotients. The reverse martingale theorem gives a limit of integral `μ(K)`. If the set from 1 has measure a, take `1−μ(K)<a/20`; then the limit is at most `9/10` on a set of measure less than `a/2`. Thus one may retain positive measure and increase J. Impose also the full-measure consistency requirements above.

### 9.5. Shearing with many auxiliaries

We show that 𝒴 contains a nontrivial open piece of a unipotent orbit. Fix `ρ<δ/100` and then L,K,E,J as in §9.4. At each stage choose a closeness threshold on X, requiring in particular agreement of canonical frames modulo `ℓ^M` with `M>4L+6`. Let M tend to infinity through the stages and take N sufficiently large **after** fixing this threshold. By invariance, for each sufficiently large N there exists x with at least `μ(E) #𝒬_N` of the points `T_q x` in E, where `𝒬_N={q∈𝒮∖{ℓ}: q≤ℓ^N}`. Choose x in the full-measure set where all these conditional probabilities are carried correctly. Select a cluster of such images close to each other at the prescribed threshold, losing at most a fixed finite cover factor. In particular all their probabilities `ν_{·,k}` are identical at each k. For arbitrarily large N the cluster size is `≥ℓ^{δ N/2}` by (12).

For two distinct primes in the cluster let their frames be g and `g h` with relative matrix, projectively normalized,

```
       h = [[1,b'],[c,d]],     r = min(v_ℓ(d−1), ⌊v_ℓ(c)/2⌋).
```

The relative matrix is locally conjugate, up to a unit scalar, to `B̄_1 B_2` with `NB_i=q_i`, again absorbing the V adjustments, since the initial frame was the same. The scalar making the top left entry 1 is a unit since the unscaled relative matrix is scalar modulo ℓ with unit determinant. Its discriminant `(d−1)²+4b'c` therefore has valuation at most `2N+log_ℓ 4`: before local unit scaling this is the nonzero ordinary integer `−4‖Im(B̄_1 B_2)‖²` of absolute value at most `4q_1 q_2` (a scalar product quaternion would have square norm). Thus `r≤N+2`. There are **linearly many distinct r** among pairs, not just one large r. Inside the projective kernel modulo ℓ the conditions

```
                 d≡1 mod ℓ^j,       c≡0 mod ℓ^{2j}             (j≥1)
```

specify nested subgroups with successive indices at most `ℓ³`. Closure follows by multiplication and renormalization; the index follows by counting the two new digits of c and one of d in any sufficiently deep finite quotient (the free upper right entry is unchanged in the count). The cluster lies in a single coset even at level `⌊M/2⌋`. At level `N+3` its frames are separated. A level can branch into at most `ℓ³` parts per coset, and any branching at j realizes depth `r=j`. Thus at least `δ N/6` depths occur.

Discard depths below `J+L+2`; we can take N so large that `δN/6−2ρ(N+2)>M+J+L+2`. Apply property 1 with `N+2`: there is a remaining depth r with **both** `k=r` and `k=r−L−2` avoiding (15), since all the cluster probabilities agree. Choose a pair y,y' at this depth. One of the corresponding disjoint shells `ℓ^{k−L}<|t|_ℓ≤ℓ^k` avoids equality of magnitudes of the two terms in

```
                      (1−d)t−c t².
```

On it the absolute value of this expression is at most 1 and at least `ℓ^{−(4L+6)}`, by the definition of r and ultrametric domination. The shell has conditional mass at least `3/4` and by property 2 both translated points `y U(t), y' U(t)` lie in K simultaneously for some t in it. We may choose t with identical `ν_{·,0}` at these two translated points: use the common parent probability at k and its normalized restrictions to translates of the unit ball, for almost every t. These choices do not use invariance under U.

Repeat with threshold tending to zero, N sufficiently large at each stage and r tending to infinity. In fact the cluster starts together in a coset of the displayed subgroup at a level tending to infinity, and `|b'|_ℓ≤ℓ^{−M}` is below the shear lower bound and tends to zero. In the relative matrix `U(−t) h U(t)` the upper right entry is `b'+(1−d)t−ct²`, while the lower left and both diagonal errors tend to zero. Pass to a subsequence with the matrix tending to `U(s)` for `0<|s|_ℓ≤1`. Thus the two translated points have limits `z,z U(s)` in K along a subsequence. Indeed the auxiliary coordinates were close and remain so under the same left Γ re-normalization (isometries), and the relative frame after that re-normalization is exactly the displayed matrix. Their unit-ball conditional probabilities coincide by continuity on K. On this **same** compact orbit the two probabilities in their own coordinates differ by translation by s. Hence the probability is invariant under `s ℤ_ℓ` by density of integer multiples, and its nonempty support gives the promised open unipotent piece in 𝒴.

### 9.6. From a piece to the whole patch

Expand this piece by positive powers of T, taking an accumulation point of its centers. Closedness gives a point whose **entire** right unipotent orbit belongs to 𝒴. Project away all auxiliary places except the real place and any fixed finite congruences away from ℓ. In this statement one may retain finite residue sets even at 2. We spell out the needed minimality.

Fix an integral frame g at the center and auxiliary coordinates z. Act first by any ordinary norm-one quaternion γ with denominators supported at ℓ on these representatives, giving `(γg,γz)`. In the projected space the unipotent orbit closure contains **all** triples of data consisting of a frame `h g` with `h∈SL₂(ℚ_ℓ)` projectively, any real direction, and the finite residues of `γ z`. Indeed use the graph lattice of §4 for a torsion-free congruence subgroup of the norm-one group trivial at the retained finite levels. Its quotient with the real compact group maps to this projected space by sending `(h,k)` to the frame `h g`, real direction rotated by k from a fixed basepoint, and those constant finite residues (use left lattice quotient, by inversion). This is equivariant for the right unipotent action after conjugating the unipotent by g; the conjugated group is also a full unipotent subgroup, conjugate by an element of `SL₂(ℚ_ℓ)`. The point with frame `γg` and real direction of `γz` lies in the image. Now apply the one-factor minimality of §4 with ℓ replacing 3 (take an auxiliary congruence prime `≥5` different from ℓ for torsion-freeness).

At ℓ the integral frames in this conclusion give every desired direction: the ambient frames are projective, but given a representative of g in `GL₂(ℤ_ℓ)` one can rescale a column of the desired eigenbasis by a unit so the relative matrix h is in `SL₂(ℤ_ℓ)`. At the other finitely many places use strong approximation as in §3 to choose γ. At an odd prime the integral norm-one rotations are transitive on the local shell: the characteristic polynomial has unit discriminant, and one can choose a cyclic basis modulo the prime and lift it, giving integral conjugacy. Correct the determinant by a centralizer unit, since the split or unramified quadratic algebra has surjective norm on local units.

At 2 any two local vectors v,w of the specified parity pattern differ modulo 4 at most by signs. Use coordinate-unit conjugation (changing two signs) to match the odd coordinate, so `v≡w mod 4`. Then `v·w≡P₂ mod 8` by the norm of the difference. The integral quaternion `(P₂−w v)/(2P₂)` intertwines v with w and has unit norm `m=(P₂+v·w)/(2P₂)≡1 mod 4`. The centralizer of v represents m as `t²+P₂ s²`: take `s=0` or 2 to make `m−P₂ s²≡1 mod 8`. Right division by this centralizer element gives norm one. The odd position and type are fixed throughout by §8. Thus every requested finite congruence and real cap is attained in the projection of 𝒴, proving (13) for the actual triples by the defining closure.

**Replay.** In §9.3 use both positive and negative frame times but only forward time for the conditioning estimate. In §9.5 the q shifts are applied to a common point, not to independent draws; the depth count uses the nonzero discriminant of a rational quaternion with nonsquare norm. Conditional probabilities here live on ordinary compact orbits; none are being assigned to a nonstandard set of triples in the arithmetic.

## 10. A finite alternative, including the prime without small nonsquare signs

**Corollary of §9.** Fix ordinary `ε,δ>0`, an ordinary lower cutoff `M₀≥1`, a nonempty ordinary open cap Ω on the real unit sphere and a fixed ordinary modulus m. There exist ordinary `M₁≥M₀,p₀` so that, at **every** prime `p>p₀`, `p≡1 (8)`, satisfying the lower bound in (12) throughout the finite range `M₀≤M≤M₁` (integer M), the following holds. From **each** triple `v₀` of norm p and for each compatible residue pattern modulo m of its type and odd position, one can reach a triple in that pattern with `v/√p∈Ω` by an integral quaternion of norm `≤p^ε`, `1 mod 4`, as in (9). This is an existence theorem, without effective thresholds or a distribution count. The same choice of cutoffs works across all models of U. No priority claim, even for the ordinary consequence.

Indeed, if not, take a sequence of counterexamples in models of U with `M₁,p₀→∞` and an ultraproduct along a nonprincipal ultrafilter. Each contains the supplied triple and has compatible local data, i.e. (13) with the usual p-adic remainders at the ordinary primes dividing m; for the finite-prime versions we may assume `p₀>m`. Pass to a constant pattern and odd-position/type along the ultrafilter. Compactness of the finitely many local shells in the ambient products `ℤ_r³` gives the required local points for the ultraproduct by taking limits, since P has exactly the limiting ordinary remainders. There P is an infinite prime satisfying (12). Section 9 with a smaller positive rational exponent and a smaller rational open patch with closure inside Ω gives first-order witnesses, hence witnesses back in the factors, a contradiction. For precision, for finite p in a model cap membership is the ordinary one, and for infinite p it is defined by the real shadow as in §8; a rational patch test in the ordered real closure transfers by real closed field elimination. For an irrational ε in the model version it suffices to prove the assertion with a smaller rational ε.

**A disjunction in U.** In particular one may fix `δ=1/2` and take `M₀` so large that the ordinary primes `q≡1 (4)` alone number at least `M^{1/2}` up to every `M≥M₀`, by ordinary PNT in progressions. A failure of this finite split test at a larger prime P supplies an ordinary prime `q≤M₁`, `q≡1 (4)`, at which P is nonsquare. Thus it gives bounded genus data `(G)_b` by the fixed-prime exits of `notes/z110/RISE.md` §1 (increase `p₀` over this finite list). In the other branch we have the cap-and-congruence conclusion **from a supplied triple**, not a new sign. In particular at any infinite prime `P≡1 (4)` missing `(G)_b` that has a triple, not only at an all-squares prime, the full same-type result applies (`P≡1 (8)` by the `5 mod 8` exit of `RISE` §1). Neither branch here proves ES.
