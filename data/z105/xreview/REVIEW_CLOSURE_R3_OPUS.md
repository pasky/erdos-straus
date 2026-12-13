# Cross-lab hostile review R3 (Claude Opus): z105 `notes/z105/CLOSURE.md` §§12–15 at e4f864006

Reviewer: Claude Opus 5.5.
- **Assigned:** `git diff ed8c73497 e4f864006`, i.e. commits 96cb00c9b (new §§12–15) and e4f864006 (retained-preparation convention and R2 scope fixes). Final text read at **e4f864006**.
- **Earlier reviews:** R1 `e69f9363c` and R2 `2766b16f9`. I note the director's marked erratum to R2: the intended quantity is `det(BᵀDB/m)=det(BᵀDB)/m⁴=9`. Its sympy reproduction agrees with my R2 replay.
- **Protocol:** STOP was absent at the start and at the end. I ran small exact checks (§6). No origination.

## 0. Verdict

**§§12–14: ACCEPT as CONDITIONAL.** The label is correct, and I found no mathematical error in the reductions.
- The weight rests on the §6 interfaces plus a **new** extension of the z81 §7 moving-centre freeze to a *nonconstant* Gram sphere (§12.2). The note presents that extension as proposed and conditional, which is appropriate.
- I re-derived every algebraic and local step in §§12–14 and found them correct.
- **The exact unconditional fragments** are listed in §4 below.

**§15:** its scope statement is accurate.

**Prior fixes: all applied.**
- The §11 label lists the Hamilton-similar twist hypothesis (via the §7 Lag witness), the §3 Brauer injection, the conic kernel, the `[D₃]` transfer and Chevalley.
- §5 points to the §11 sanity script.
- §9.1 states Hamilton splitting over the residue field.
- §11 states that the repair's twists are all of §7 type.
- The §6 interface list now names geometric UFD/persistence (including `A∞[√−1]` and the finite splitting fields) and density of scalar points.

**Correction to my R2 fix suggestion.**
- R2 suggested descending the twist geometry "along line/row edges by faithful flatness". That is **not valid in general**.
- A row with coprime but non-comaximal pivots is the `𝔸¹`-bundle over `D(a)∪D(b)`. It removes `V(a,b)` and is not faithfully flat over the starting spectrum, as the note now observes.
- The note's **retained-preparation convention** is the correct fix: the actual stage includes the finite floor/row prefix before the twist is installed, so only the finite étale constant extension has to be descended.

**Triage:** METHOD-CX. STATUS delta none.

| part | verdict |
|---|---|
| §0 Linked/Further repair labels | accurate (CONDITIONAL; scope: reserve-square determinant in rank 4, reserve determinant in ranks ≤3) |
| §6 retained-preparation convention | correct; resolves R2 item 2 properly |
| §12.1 `G=HᵀMH/m`, `Δ=(αβδ)²`, `δ∈F*`, torsor `ZᵀGZ=1`, real and scalar points | correct |
| §12.2 baseline, bad-cohort centres, chart left inverse, freeze | internally correct; conditional on the z81 §§7,12 mechanism in a new nonconstant-Gram use |
| §13 `U_z`, `W`, success branch, finite stabilizer, torus with orientation | correct (rel. z101 §§15–17, z82 §3.1 interfaces) |
| §14 Brauer class, bounded presentation `(−α,−β)`, two-sided step over `R[C⁻¹]`, rank-3 reduction | correct |
| §15 limits | accurate |

## 1. §12.1 (re-derived and checked)

* **Determinants.** `det(HᵀMH)=(αβ)²det(H)²` gives `Δ=det G=(αβ·det H/m²)²`. I checked this on 100 random integral right lattices `yD+zD` in `D=(−α,−β)`, `(α,β)∈{(1,1),(1,3),(2,5),(3,7)}`.
* **`δ` is a unit of `S`.** Locally the lattice is `Y·M₂(𝒪)` and the Gram ideal is `(det Y)` (2 is a unit). The 4×4 determinant ideal is `(det Y)²`, and the splitting matrix has determinant `4αβ`, a unit. So `δ` is a unit of `S`, hence in `F*` by the upper-unit and initiality interfaces.
  * In all 100 toy lattices, `δ`'s prime support lies inside `2αβ`.
* **The torsor.** `(det W)²` generates `(δm²)=(m²)` upstairs, so `det W` can be normalized to `m` by a constant unit, and `ZᵀGZ=1` becomes `det X=1`. ✔
* **Scalar points.** Rational points of `ZᵀGZ=1` exist for every positive definite rational `G`: `ZᵀGZ−w²` is indefinite in five variables, hence isotropic by Hasse–Minkowski, and `w≠0` by definiteness. This is the note's alternative argument. Hasse–Schilling also works because the discriminant is a square. The fixed arithmetic statement transfers to `B`. ✔

## 2. §12.2 (proposed freeze): local prerequisites checked

* **Baseline.**
  * At `q∤2Δ`, some coordinate vector or pair sum has unit `G`-value by polarization, so a unit pivot exists.
  * The conversion between monic and harmonic coefficients is integral away from the ordinary `L_e` and `Δ`. It uses the Fischer formula verified in R2.
  * Smooth residue points come from finite-field transfer. ✔
* **Bad-cohort centres.**
  * For an ordinary `q` and an integral nondegenerate quaternary `G₀`: `G₀[y]−w²` (dimension 5) has a primitive zero.
  * If `v(w)>b=v(2det G₀)`, then `y` is primitive, and the adjugate gives `min v(2G₀y)≤b`. Replacing `w` by `q^{b+1}` leaves an error of value `≥2b+2>2·b`, so Hensel applies.
  * Hence `v(w)≤b+1≤2b=v(B₀)`, and `z=(B₀/w)y` is integral with `zᵀG₀z=B₀²`.
  * The scalar representatives modulo `D⁸` keep the determinant valuation. The norm `≡1 mod D⁴` has a square root near 1, which also works at 2 because `v₂(D⁴)≥4`.
  * True in ℤ, first-order, transfers. ✔
* **Chart.**
  * `G[R_Y(a)]=1` holds exactly (checked on random rational `G,Y,a`).
  * With the homogeneous Laplacian tests appended, the chart map has full column rank at every complex point of `{YᵀGY=1, det G≠0}`. This holds by dominance of the chart and uniqueness of the harmonic decomposition over ℂ.
  * The maximal minors then generate the unit ideal of `ℚ[G,Y,1/det G]/(YᵀGY−1)`. The adjugate-built left inverse has ordinary rational coefficients, and its cost at the centres is `≤v(L_e D^{c_e})` because `B₀Y` is integral.
  * This is a good, genuinely uniform replacement for centre-dependent minors. ✔
* **Freeze step.** `a=M₀⁸z` gives `v≡0 mod M₀⁴`: the projection costs at most `B₀²=D⁴`, and `D|M₀`. The denominator is a unit, and `B₀Y` is preserved modulo `M₀`. The primitivity/Vandermonde argument bounds some grid value below `c'_e v(M₀)`.
  * These are the z81 §7 freeze mechanics with the scaled polynomial `B₀^e f`. I checked the bookkeeping. I did **not** replay z81 §7's look-ahead and the simultaneous-precision proofs in this nonconstant-Gram setting. The note correctly puts those in the conditional scope.

## 3. §§13–14 (re-derived)

* **§13 identities.** `U_z=H⁻¹L_{Hz}` equals the four right-action matrices applied to `z`. Also `U_zᵀGU_z=(zᵀGz)M`, so `=M` on the torsor, and `det U_z=(zᵀGz)²/δ`, so `=1/δ` on the torsor. All checked exactly on the 100 toy lattices.
  * `W=L_{Hz₀}⁻¹H` satisfies `WᵀMW=G` and `det W=δ`.
  * `WU_z=L_{(Hz₀)⁻¹Hz}` has unit norm.
  * `F_f(Z)=W₀(WZ)` by equivariance of the harmonic extension under the isometry `W:(G)→(M)`.
  * The success branch reads `W⁻¹=U_Z`, which is integral up to `C` by (iv) on linear functions, and `δ` is a unit. Correct.
  * Points with denominators bounded by `(2Δ)^{1/2}` exist at every scalar place. The pivot argument above shows some coordinate or pair-sum value has valuation `≤v(2Δ)`.
* **Finite stabilizer.** `det(dW)=d⁴δ`. At a comparison valuation `(det Y)²∼d⁴δ` with `δ` a unit, so `det Y=d²` after a unit rescale. The z101 §15 collision applies. ✔
* **Torus.**
  * `A=W⁻¹L_hW` and `A²=−N(h)`.
  * The `h′`-stability of `J=dL_k⁻¹WR⁴` follows from `L_{h′}L_k⁻¹=L_k⁻¹L_h`.
  * `det J_b=n²δ` with `n=d²/N(k)`. A unit pivot is legitimate at comparison valuations, where `C` is inverted.
  * The common reserve scaling of `h′,ρ` and the z82 §3.1 root are correct relative to their interfaces.
* **§14 presentation.** The rational statement is that a definite algebra unramified outside `2s` has a maximal order with trace-form determinant `disc²≤(2s)²`. LLL plus integrality bounds the lengths, the pure vectors `2x−tr x` are integral, and orthogonalizing without division gives anticommuting `p₁,p₂′` with `(−N(p₁),−N(p₂′))`. Correct.
  * Numerically, for every `s≤40` and every admissible ramification set, a presentation exists with `max(α,β)≤s²`.
  * The transfer is of a fixed bounded statement. ✔
* **Two-sided step over `R[C⁻¹]`.** `2αβs` are units, `G` is unimodular there, and `dU` has the shape `A M₂ B′`, so (4) holds. The scale's fourth power is scalar, so the scale is scalar by regularity. ✔
* **Rank ≤3.**
  * Form `G⊕[s]` and reduce it by scalar LLL; its entries lie in `C`.
  * The appended vector has coordinates bounded by `C` members via the adjugate, hence they are in `C`, because `C` is initial in the ring.
  * Its orthogonal complement is the scalar Hermite kernel extended to `R`. Correct.

## 4. Exact unconditional fragments (true independently of the tower interfaces)

1. `Δ=(αβδ)²`, and over any ring where `2αβ` is a unit, `δ=det H/m²` is a unit (local `M₂` argument).
2. The local lemma: there is an integral `z` with `zᵀG₀z=B₀²`, `B₀=(2 det G₀)²`, at every prime of `2det G₀`, for integral nondegenerate quaternary `G₀`. With CRT this is a true ℤ-statement, transferred to `B`.
3. The chart identity `G[R_Y]=1`, and the existence of a polynomial left inverse in `(G,Y,1/det G)` with ordinary rational coefficients (Nullstellensatz). This is a fixed algebraic identity.
4. Rational points of `ZᵀGZ=1` for positive definite rational `G`, transferred to `B`.
5. The §13 matrix identities (`U_z`, `W`, `A²=−N(h)`, `WU_z` a left multiplication) and the equivariance of the harmonic extension.
6. The bounded presentation of a definite rational quaternion class unramified outside `2s` with parameters `≤poly(s)`, transferred to `B`.
7. The rank-3 reduction, *given* the quaternary conclusion and initiality of `C`.

These hold regardless of whether the tower exists. Everything asserting that a model meets the tasks is CONDITIONAL.

**Scope note (not an error).** The §11-type obstruction with `D_r` for a scalar `r>C` is not covered by §§12–14 (they need `s∈C`). It is also not a PROVED obstruction: the LLL multiplier `j≤√(8r)` need not be scalar or lie in the norm core once `r∉C`. A future note should not treat it as either a repair or a barrier.

## 5. Fixes

**Required:** none for the mathematics.

**Recommended label precision (optional):** in §0 "Further repair", name the §12.2 variable-Gram freeze explicitly as a **new** proposed extension of z81 §§7,12, part of the conditional hypotheses. At present this is clear only from the §12 header and §15.

**Optional:**
- Add the remark above on `D_r` with `r` beyond the reserve.
- In §12.1, prefer the five-variable isotropy argument for rational points, since it needs no square-discriminant input.

## 5a. Not checked

- A replay of z81 §7's moving-precision and look-ahead proofs, and of the z81 §12 pair embeddings, for nonconstant Gram spheres.
- The z101 §§15–17 selection and comparison and the z82 §3.1 interfaces in this inventory.
- Purity and Hochschild–Serre details for the twisted forms over non-closed fields, beyond the standard statements.

## 6. Replay (throwaway exact checks, not committed)

- (a) `G[R_Y(a)]=1` exactly, for 20 random rational instances.
- (b) 100 random integral right lattices in four algebras: `Δ=(αβδ)²`; integral right-action matrices; `U_z=[ρ_k z]`; `U_zᵀGU_z=(zᵀGz)M`; `det U_z=(zᵀGz)²/δ`; prime support of `δ` inside `2αβ` (0 exceptions).
- (c) Minimal presentations `(−α,−β)` for all definite quaternion algebras ramified inside `primes(2s)∪{∞}`, `s≤40`: `max(α,β)≤s²`.

No provider, auth or quota error occurred.
