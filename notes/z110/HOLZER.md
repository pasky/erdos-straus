# Small zeros in theorem-rule arithmetic

## 0. Result

Result: U proves Legendre's ternary criterion with Holzer's bound, and the Cassels small-zero bound in every fixed dimension from a supplied zero. Label: PROVED rel. z79, z83, z84 and the ordinary inputs specified below.
Scope: Signed discretely ordered rings satisfying U, hence also IE₁⁻, IE₁ and IΔ₀. No assertion for varying dimension, existence of modular roots in general, or the Erdős–Straus conjecture.
Review: cross-model, `data/z110/xreview/REVIEW_HOLZER.md` and `REVIEW_HOLZER2.md` (two independent audits; coverage there).
Triage: BARRIER-BROAD (logic: necessary tools in every U-countermodel, not an ES theorem)
STATUS delta: Logic §2 item 4, compress into the list of U theorems: Legendre with Holzer bound and fixed-dimension Cassels from a supplied isotropic vector.

**Comparison.** These bounds and forms of descent are classical in ordinary arithmetic. Bovenzi–D'Aquino, *A theorem of Legendre in IΔ₀+Ω₁*, arXiv:1405.4367, Thm 2.1 and concluding remarks pp. 18–19 (`data/z66/ie1/bovenzi_daquino_legendre_1405.4367.pdf`), give the criterion in IΔ₀+Ω₁, discuss the size cost, and suggest proving a linear bound in IΔ₀+Ω₁ or IΔ₀ without full pigeonhole. Here the base is even weaker and the diagonal bound retains the specified residue orientations in the lattice before any primitive normalization. The argument does **not** prove unrestricted pigeonhole. It uses ordinary finite-dimensional geometry only after reductions justified in weak arithmetic. For the in-lattice bound in ordinary arithmetic see in particular Cochrane–Mitchell, *Small solutions of the Legendre equation*, JNT 70 (1998), 62–66, as quoted in `data/z64/equiv/sources/precedent_nt.md` §3. Compare `DETERMINISTIC_EXISTENCE.md` §3 on Holzer, and the unimodular reduction in `notes/z109/MODEL.md` §2. No claim about priority or the intervening literature.

**Inputs.** `notes/z83/IE1_DECIDER.md` §10 for U and the comparisons; `notes/z79/IE1_BASE.md` §4 and `notes/z84/IE1_ALGO.md` §4.1 for Bézout, division and fixed-rank positive Gram LLL in U. Classical external inputs: Shepherdson's integer part criterion, elementary real closed field transfer, and Minkowski's first theorem **over the ordinary integers only**. All dimensions in the proof are standard finite. We work in an arbitrary signed model R of U, with fraction field F and ordered real closure K. All coordinate bounds with radicals can be written by clearing powers, so the resulting ring assertions follow by completeness. No numerical input. More precisely §1 over K and §2 are external tools. In §3 sufficiency is one `∀E₁` search: supply universally the roots, congruence quotients and coprimality rows and return the bounded oriented solution (congruence quotients polynomially bounded from the displayed bounds). For necessity given a nontrivial zero and coprimality rows one can equally ask for either a nonunit square divisor of one of the three coefficients or roots reduced modulo them; all certificates are polynomially bounded. The proof uses completeness for the ring sentences and inclusion of U in the stronger theories, not conservation applied to an unbounded squarefreeness search. In §4 the initial zero is supplied universally. Here and below `∀E₁` refers to signed coding as in `IE1_DECIDER` §10.

| Screen (`FRONTIER.md` §4, `data/z58/screens/`) | Check |
|---|---|
| F1 odd squares | Local conditions and an isotropic point do not imply a nonsquare unit. Squarefreeness is used for necessity in §3 only. |
| F2 numerator 8 | No numerator-specific solution or C-even line claimed, in particular none at 131 or 241. |
| F3 composites | The sufficiency calculation needs pairwise coprimality, not primality or internal factorization. |
| F4 restricted zeros | No inference from ternary isotropy to a restricted solution. |

This targets §4.18 of the checklist. `DETERMINISTIC_EXISTENCE.md` §3 explains why small zeros of the usual auxiliary ternaries are not the missing tied divisors. We need a geometric argument that works **in** the weak theory before using quadratic spaces to attack the model problem.

## 1. Exact box principle

For an invertible `d×d` matrix M over K there exists `0≠v∈R^d` with

```
                     ‖Mv‖_∞ ≤ |det M|^(1/d).
```

This is an external statement about each such model; in particular one can use it with rational matrices and ordinary algebraic operations on parameters.

Normalize to absolute determinant one. Apply Gram LLL to the identity basis with a metric H over F satisfying `G/2 < H < 2G`, `G=MᵀM`, after clearing denominators and undoing the scaling. Indeed F is dense in K by the integer part property (scale up by an element of R larger than the reciprocal tolerance), and these conditions are open by principal minors. If the first resulting basis vector v has `G[v]≤1`, we are done. Otherwise the squared Gram–Schmidt lengths for H have first term `>1/2`, successor at least half the previous one, and product `det H≤2^d` by determinant monotonicity on positive forms. Hence all are bounded above and below by positive ordinary constants, and the size coefficients are at most `1/2` in absolute value. Writing U₀ for this unimodular R-basis, the entries of `B=M U₀` are bounded by an ordinary integer C depending only on d, and `|det B|=1`.

For **ordinary real** matrices in this box, ordinary Minkowski applied to the closed cube gives a nonzero integer vector w with `‖Bw‖_∞≤1`. This includes equality at the critical volume by discreteness. Every such w has `‖w‖_∞≤d! C^(d−1)` by cofactors. Consequently the assertion for these matrices is a single real closed field sentence using a **finite disjunction** over ordinary w. It transfers to K. Now take `v=U₀w`. The normalization can use any positive d-th root in K. There is no assumption of standardness of the original M or its reducing basis.

## 2. The sharp ternary step

**Lemma.** Let A be a symmetric integral unimodular matrix over R of signature `(2,1)`. Let S be a positive F-metric obtained by simultaneously diagonalizing A by a change of basis over K and replacing the negative diagonal entry by its absolute value, in the same coordinates (equivalently `A=Pᵀ diag(1,1,−1) P` and `S=PᵀP` for one invertible P over K). There is `0≠u∈R³` with

```
                       A[u]=0,        S[u]≤2.                (H)
```

**Reduction.** We have `det S=1` and `|xᵀAy|²≤S[x]S[y]`. Apply Gram LLL directly to S after scaling. If the first basis vector v has `S[v]<1`, then `A[v]=0` by integrality. Otherwise, as in §1, the **entire** Gram matrix for S in the new basis has ordinarily bounded entries. All the A entries in that basis are therefore ordinary integers. This is the important extra control on the metric: reducing A alone without keeping S bounded would not suffice.

**Ordinary change.** Every ordinary integral unimodular matrix of this signature is integrally congruent to `diag(1,1,−1)`. Here is a short check. Take an ordinary real positive majorant as above with determinant 1. The open ellipsoid of squared radius 2 has volume `4π·2^(3/2)/3>8`; ordinary Minkowski gives a primitive vector of square `0,1` or `−1`. A unit square splits off orthogonally. If it is positive the remaining indefinite binary lattice has determinant `−1`, hence a primitive isotropic vector by the quadratic formula. A primitive isotropic vector in either dimension splits off a plane `[[0,1],[1,j]]`, `j=0,1`, by pairing to 1, reducing the second square modulo 2 and splitting by unimodularity. Its complement in the ternary lattice is a positive unit line. In this sum a negative unit vector exists: subtract the second plane vector from the first and, if `j=0`, add the positive unit vector. Finally the complement of a negative unit vector is positive binary unimodular, hence standard by ordinary Minkowski (open disk of squared radius 2, area `2π>4`) and splitting a unit. All changes here are ordinary, so S still has ordinarily bounded entries.

**Critical bound.** Now write the form as `⟨x,x⟩=x₁²+x₂²−x₃²`. We have `S[x]=⟨x,x⟩+2⟨x,w⟩²` for a K-vector w of square `−1`, with `w₃>0`, by the defining simultaneous diagonalization. Its coordinates are ordinarily bounded by evaluation at the basis vectors. Among **ordinary** integral vectors t of square `−1`, `t₃>0`, minimize `−⟨t,w⟩`. This is a finite comparison: the value at `e₃` is `w₃`, and every competitor has value at least

```
           t₃ (w₃−√(w₃²−1)) = t₃/(w₃+√(w₃²−1)).
```

Take t as the new negative unit vector and use an ordinary orthonormal integral basis of its positive complement as above. Write w in this basis as `(x,y,z)`, arranging `x≥y≥0` by ordinary isometries. Here `z>0` and future directions are preserved since two timelike vectors with positive third coordinate have negative inner product, and conversely for unit timelike vectors relative to the chosen future t. Comparing to the ordinary unit timelike vector `(2,2,3)` gives `3z−2x−2y≥z`, hence `x+y≤z`. Thus `2xy≤1` and `y²≤2x` (use `0≤y≤x` and `y²≤xy≤1/2`). It follows that `0<z−x≤1`. The null vector `(1,0,1)` now has S-square `2(z−x)²≤2`, as required. Pull back by the chosen bases.

## 3. Legendre with Holzer bounds and given orientations

Let `a,b,c>0` be pairwise coprime in R. Suppose roots are **supplied**:

```
            r_a² ≡ bc (a),      r_b² ≡ ac (b),      r_c² ≡ −ab (c).
```

Then there is a nonzero solution of `aX²+bY²=cZ²`, with

```
           X² ≤ bc,     Y² ≤ ac,     Z² ≤ ab,                (L)
           bY ≡ r_a Z (a),   aX ≡ r_b Z (b),   aX ≡ r_c Y (c).
```

In fact the congruence lattice has an R-basis matrix T of determinant of absolute value abc: choose Z freely, then Y in one residue modulo a, then X in one residue modulo bc by CRT, the chosen residues linear in the earlier variables. This gives a triangular basis including unit-modulus cases. On the lattice the form `Q=aX²+bY²−cZ²` **and its symmetric pairing** vanish modulo each of a,b,c by the respective linear congruences (substitute in the two slots separately; no division by 2). Thus

```
           A=Tᵀ diag(a,b,−c) T/(abc),    S=Tᵀ diag(a,b,c) T/(abc)
```

meet §2 with `det A=−1`. For the vector in (H) put `(X,Y,Z)ᵀ=T u`. On the null cone Z cannot vanish at a nonzero vector, and `S[u]=2Z²/(ab)`, which proves all of (L). Changing orientations independently does not change the proof. Dividing by a common factor to obtain a primitive solution is not asserted to preserve these orientations.

If a,b,c are also squarefree (no square of a nonunit divides), the three root conditions are necessary. Divide a nontrivial solution by the positive gcd of its coordinates. For `g=(a,Y)`, reduction gives `g|Z²` and thus `g|Z`: a squarefree divisor g of `Z²` divides Z by taking `j=(g,Z)` and noting `g/j` divides j by cancellation, so `(g/j)²|g`. Now `g²|aX²`, `(g,X)=1`, so `g²|a` and `g=1`. This supplies the inverse of Y modulo a, giving the required root after multiplying the congruence `bY²≡cZ²` by c. Permute the roles with their signs to get the other two. Thus the usual criterion, up to permuting coefficients and common sign, holds. If squarefreeness is phrased using only prime elements, the equivalence of the two conventions uses prime-divisor existence, available in IE₁ by least divisor, not assumed in U.

## 4. General fixed-rank small-zero descent

For each fixed `n≥2`, let Q be a nonzero quadratic form with symmetric R-matrix A (double a form with odd cross coefficients first) and let `M=Σ_{i,j}|A_ij|`. If Q has a nonzero R-zero then it has one of height H (maximum absolute coordinate) satisfying

```
                            H² ≤ (3M)^(n−1).                (C)
```

**Shortening (classical Cassels reflection).** Given a zero above this threshold (`H≥2` since `M≥1`), first remove any nonunit common divisor if present, already a strict shortening. Otherwise it is primitive. Arrange its coordinates as `x=(x',H)`, changing overall sign and permuting. Here `x'≠0` by primitivity. The lattice `R^(n−1)+R x'/H` has absolute determinant `1/H`. Indeed by unimodular operations reduce `x'` to `(g,0,…,0)` and use `(g,H)=1` by primitivity. By §1 take a nonzero element represented by the first coordinates of `e=y−t x`, with `y∈R^n`, `t∈(1/H)R`, `e_n=0`, `‖e‖_∞≤H^(−1/(n−1))`. Subtract a multiple of x from y to arrange `|t|≤1/2`. With B the symmetric pairing of Q, use the integral vector

```
                  z=Q(y)x−2B(x,y)y=Q(e)x−2B(x,e)e.
```

It satisfies `Q(z)=0` by expansion and `‖z‖_∞≤3MH·H^(−2/(n−1))<H`. If z vanishes, independence of x,e gives `Q(e)=B(x,e)=0`, so y is a nonzero zero with `‖y‖_∞≤H/2+H^(−1/(n−1))<H` for `H≥2`. Thus in every model of U an oversized zero has a smaller one. All comparisons used in this conclusion are ring-expressible.

**Termination inside the theory.** Shortening is a first-order consequence of U by completeness. Given an initial nonzero zero of height D, at level `j≥0` ask for a nonzero zero of height at most D which either satisfies (C) or has height `≤D−j`. Include open exits for invalid input (zero form or not a nonzero zero); all state coordinates have the fixed polynomial bound from the initial vector. Base and successor are theorems of U by the shortening implication. Thus its bounded-existential rule applies and `j=D` forces (C). There is no least-set assumption and no coding of the trajectory. The zero form separately has a unit vector zero.

**Limit.** At rank three (C) is a linear bound in the input height. It is not a procedure to find an initial zero without information such as §3's roots. Conversely §3 does not require the initial zero and obtains a stronger bound in its diagonal situation. Neither implication supplies the missing root data at arbitrary moduli, nor does either turn a local squareclass into a specific divisor.