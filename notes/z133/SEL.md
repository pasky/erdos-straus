# SEL — which Selberg statement reaches the varying-numerator problem?

## §0

Result: The last conjunct of the pinned GLN `Results.ramanujan_selberg`, with scalar congruence spectral theory, gives (SEL_m) simultaneously for every m.

Label: CONDITIONAL on the pinned GLN `Results.ramanujan_selberg.2.2.2.2.2` (formal proofs externally checked against the specification; unrefereed), using elliptic regularity and the Roelcke–Selberg spectral theorem. Independently of GLN, the residual exclusion (§3), χ-Parseval measure `dt/(4π)` over singular cusps and scattering unitarity (§4) are PROVED rel. scalar spectral theory as in Müller §3 and Södergren (4.1)–(4.7).

Scope: The projection and mathematical dictionary are internal paper arguments, not a local Lean run, kernel replay or adoption of GLN. §4 checks the measure, scattering and χ-preserving reflection used in TTL Prop. 5.1 Steps 1, 7 and 6 respectively. No other density step, fixed-prime ES result or priority claim.

Review: cross-model Opus, all ACCEPT-WITH-FIXES. At `9777c4cd0`, [A](../../data/z133/xreview/REVIEW_SEL_OPUS.md) (`59883bb2e`): §§1–3, initial §4 conventions and interface; [B](../../data/z133/xreview/REVIEW_SEL_OPUSB.md) (`34e6b802f`): §§1–3 incl. Müller, applicability to MN4 §2.2, not §4. Both checked provenance, projection, selected Mathlib locators and cusp/residual arguments. At `afd6c82ad`, [C](../../data/z133/xreview/REVIEW_SEL_OPUSC.md) (`754baf900`): added §4 derivation incl. Södergren, reflection and selected §§2–3 checks, not GLN. No Lean replay, full Mathlib locator audit, downstream large-sieve or arithmetic review here. Subsequent edits not separately reviewed.

Triage: RECORD candidate input only (paired with [UNIFORM](UNIFORM.md) at `def434d3b`).

STATUS delta: none alone. This is the alternative (SEL_m) route, not a dependency of UNIFORM's independent (EFF) route.

**Interface.** For every integer `M≥1`, every `q|M`, `q≥1`, and every even Dirichlet character χ mod q, put `Γ=Γ₀(M)` and impose `f(gz)=χ(d)f(z)` for `g=[a,b;c,d]∈Γ`. In `L²(Γ\ℍ,χ; dx dy/y²)` the Friedrichs extension of `−y²(∂ₓ²+∂ᵧ²)` from smooth χ-automorphic functions of compact support modulo Γ has spectrum in `{0} ∪ [1/4,∞)`. The zero space consists of constants for principal χ and vanishes otherwise. **Equality at 1/4 is allowed** (`t=0` in `λ=1/4+t²`). No restriction to newforms, simultaneous Hecke eigenvectors, squarefree M, or bounded levels. This is an exclusion, not a numerical estimate with a hidden level-dependent constant. It gives [MN4 §2.2](../../EXCEPTIONAL_MN4.md#L121) and [the density paper §9](../../paper/es-mn-short-note.tex#L1719) by `M=mdq²`, in particular at `q=1`.

The all-level conclusion would give Selberg's eigenvalue conjecture for every congruence subgroup of `SL₂(ℤ)`, not merely a special case for MN4. Indeed the `Γ₁(N²)` space splits into even character spaces for `Γ₀(N²)`, and `diag(1,N) Γ(N) diag(1,N)⁻¹` **contains** `Γ₁(N²)`. Thus an exceptional eigenfunction on any group containing `Γ(N)` would lift, after conjugation, to level `Γ₁(N²)`. This conclusion depends on the unrefereed GLN input; the verification report is not a community assessment of Selberg's conjecture.

## 1. Pin and narrow projection

[GLN](https://github.com/constantterm/gln/tree/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474) means only the identified input at this pin. [Sutherland's report](https://math.mit.edu/~drew/gln/), retrieved 2026-12-30 16:42 UTC (page stamp **15:40 UTC**, HTML SHA-256 `ea1c6721c0130a36fa2e3795a45b3e706253c7154e7a81cb10a5c24fa73adf13`), records six passes: challenge export, comparator, con-leche comparison, Lean paranoid, nanoda, con-leche. Two con-ron runs give **no verdict** (size limit), not a rejection. This hash is for the live page, not the earlier cached 15:04 UTC page (also six passes). The listed con-leche and con-ron runs used Lean v4.37.0-rc2; those bundled with v4.36.0 separately declined the export for an unsupported inductive kind, not a rejection. The successful comparator run (v4.36.0, library and challenge built with v4.34.1) used `MIMALLOC_GENERIC_COLLECT=1000000` for the kernel; [log](https://math.mit.edu/~drew/gln/record/check-gln/Results-comparator-collect/log) ends with kernel acceptance and exit 0 at 13:01:48 UTC. The default-setting unfinished attempt is not a pass. These are reported checks against a specification, with `propext`, `Classical.choice`, `Quot.sound` allowed. They do **not** check the interpretation below.

I inspected the cached [challenge](https://math.mit.edu/~drew/gln/challenge/Challenge.lean) and [configuration](https://math.mit.edu/~drew/gln/challenge/comparator.json) (rehashes match [z132 GLN §1](../z132/GLN.md#L15) and the report). `comparator.json:7` names `Results.ramanujan_selberg`. The challenge contains placeholders; the [solution wrapper, lines 127–130](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/Results/Main.lean#L127-L130) supplies the last of six conjuncts by `MainClauses.ArithmeticGeometry.Congruence.result.1`. No export downloaded; no Lean invocation. The rest of the inspection uses **statement** lines in `Challenge.lean`.

Write `C = MainClauses.ArithmeticGeometry.Congruence`. The precise projection in its notation is

```
∀ M : ℕ, 0 < M → ∀ (χ : DirichletCharacter ℂ M) (μ : ℂ) (f : ℍ → ℂ),
  C.IsMaassForm 0 χ μ f → f ≠ 0 → C.AtLeast (1 / 4) μ.
```

Here evenness need not be assumed: `−I` forces it for a nonzero f. Only the endpoints [`C.IsMaassForm`, 31107–12](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/Challenge.lean#L31107-L31112) at weight zero and `C.AtLeast`, with their Mathlib conventions, require a classical interpretation. `family`, `IsForm`, `IsMaass` and `Hyperbolic` are internal to the deduction. The following is the proof path, not a claim about a typechecked script.

1. Take `S := Results.ramanujan_selberg.2.2.2.2.2`, [37630–32](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/Challenge.lean#L37630-L37632). The quantification over local Langlands data is **inside another conjunct**. By [31131–32](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/Challenge.lean#L31131-L31132), `R := S.2 M hM` gives `C.Rational M` and `H := (S.1 ℚ).2.1` gives `C.Hyperbolic ℚ`.
2. For `hf : C.IsMaassForm 0 χ μ f`, put `P := R.forms 0 χ μ f` ([31120–22](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/Challenge.lean#L31120-L31122)). Then `Q := P.1.mp hf` is `C.IsForm` for the family `C.family f` at constant weight 0 and constant eigenvalue μ. By contraposition of `P.2.1.mp`, the family is nonzero if f is. Thus some `𝔞 : C.Ideals ℚ` has `ha : C.family f 𝔞 ≠ 0`, by function extensionality. `Q.maass 𝔞` ([31023](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/Challenge.lean#L31023)) is the hypothesis needed next. No converse adelization, Hecke hypothesis, or choice of a principal generator is needed.
3. Set `w := ⟨Rat.infinitePlace, Rat.isReal_infinitePlace⟩` of type `FlathDecomposition.RealPlace ℚ` (30821; witness also used at 31115; Mathlib `NumberTheory/NumberField/InfinitePlace/Basic.lean:549–569`). Apply the first projection of `H.real (fun _ => 0) (fun _ => μ) (C.family f 𝔞) w (Q.maass 𝔞)` to `ha` ([31004](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/Challenge.lean#L31004)). The second alternative requires `2≤l≤|0|` in ℤ. The first is the goal: by [30937](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/Challenge.lean#L30937), `μ.im=0 ∧ (1/4:ℝ)≤μ.re`.

Crucially one may feed in a *putative* exceptional eigenvalue μ. `R.zero χ μ f` identifies the hypothesis with [`GeneralLinearForms.MainStatements₂.Classical2.IsMaassForm`, 20454–59](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/Challenge.lean#L20454-L20459); do **not** start from that namespace's `IsForm (.maass t)` at 20488–90, which already builds in real t.

## 2. Dictionary and cusps

Source locators below are files under [Mathlib v4.34.1](https://github.com/leanprover-community/mathlib4/tree/d13f23b723b8a846827a245b89c10fc7d3f11612/Mathlib); the tag resolves to the commit in [GLN's manifest](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/lake-manifest.json#L5-L14). I checked these definitions against 20454–59 and 31107–12:

* `Analysis/Complex/UpperHalfPlane/Basic.lean:26–38,67–73,213–230`, `Topology.lean:141–164`: `ℍ` is the open upper half-plane, `x +ᵥ z` is `x+z`, `ofComplex` inverts its inclusion there. Arbitrary values of the extension elsewhere cannot enter a derivative at a point of this open set. `Analysis/Calculus/ContDiff/Defs.lean:91,462–473,549`: `(⊤ : ℕ∞)` coerced to the differentiability parameter denotes all finite orders, not analyticity.
* `Analysis/InnerProductSpace/Laplacian.lean:139–141,229–236`: `Laplacian.laplacian` on `ℂ → ℂ` is the sum of the second **real** derivatives on `(1,1)` and `(I,I)`. [Lean v4.34.1 notation](https://github.com/leanprover/lean4/blob/v4.34.1/src/Init/Notation.lean#L291-L293) gives power precedence 80, unary minus 75. Thus `-(z.im : ℂ) ^ 2` multiplies this sum by `−y²`, not `+y²`; the first-order term vanishes and both phase powers are one at weight 0. No factor of 4 or different Casimir normalization.
* `Analysis/Complex/UpperHalfPlane/MoebiusAction.lean:283–290,308–314`, `NumberTheory/ModularForms/CongruenceSubgroups.lean:77–101`, `Data/ZMod/Basic.lean:513`: the action is `(az+b)/(cz+d)`, `Gamma0 M` requires `M|c`, `γ 1 1` is the integer **d** cast to `ZMod M`. The determinant gives `ad≡1 (M)`. `NumberTheory/DirichletCharacter/Basic.lean:40,66–77,89–91,104–111` and `NumberTheory/MulChar/Basic.lean:69–73`: multiplicative characters extend by zero on nonunits; apply `changeLevel` along `q|M`. It evaluates to χ(d) on these integers, and is principal iff χ is. No equality on all of ℤ is required. The `q=1` character is principal. The homomorphism `g↦d mod M` hits every unit (choose `c=M` and `ad−1=bM`), so nonzero constants occur exactly for principal χ. With the opposite convention use `χ̄` throughout.
* `Analysis/Complex/UpperHalfPlane/FunctionsBoundedAtInfty.lean:30–42`, `Analysis/Asymptotics/Defs.lean:69–89`: after each `γ∈SL₂(ℤ)`, polynomial growth is required uniformly over **all x** for y high enough. `MeasureTheory/Integral/IntervalIntegral/Basic.lean:659–679`: the integral is the ordinary real interval integral up to `(M:ℝ)`; the integrand is continuous on a compact interval.

**Passing from spectral functions to the predicate.** A nonzero L² eigenvector has a smooth nonzero representative by elliptic regularity, also at elliptic points by lifting to ℍ (or the smooth finite cover in §3). Automorphy then holds pointwise. Growth follows even before cuspidality: in any integral cusp coordinates `F(z)=f(γz)`, the lift to the principal cover of level `K=3M` is K-periodic. A hyperbolic ball of radius one about `x+iy` high in the cusp lies in heights `≍y` and spans `O(1+y)` period strips, each with squared integral bounded by the squared norm upstairs. The interior elliptic L²-to-point bound on the ball (move its center to i by an isometry) gives `|F(x+iy)|≪_{λ,γ,M,f}(1+y)^{1/2}`; take exponent 1. This bound is only to verify a predicate, never used quantitatively.

For `γ=[a,b;c,d]`, `T:z↦z+1`, the width at `γ∞` is `w=M/gcd(M,c²)` since

```
γT^jγ⁻¹ = [1−acj, a²j; −c²j, 1+acj].
```

Thus `F(z+w)=ξ F(z)` with `ξ=χ(1+acw)` and `ξ^{M/w}=1`, since `γT^Mγ⁻¹∈Γ(M)`. If `ξ=1` (χ-singular cusp), zero constant term in normalized coordinates `γ(wz)` gives zero integral over **any** w-interval at every height, by scaling, periodicity and continuity. This also holds for any representative change (a translation, sign and unit multiplier). If `ξ≠1` (irregular for χ), summing the `M/w` translates of the first integral gives zero by a geometric sum, without imposing a short-period integral. This verifies 20459 for every γ and every starting point. Conversely a zero M-period integral gives the usual cuspidality at every singular cusp. For example `M=q=9`, `γ=[1,0;3,1]`, `w=1`, admits even χ with `χ(4)≠1` (4 generates the order-three quotient modulo sign).

**Simplification specific to MN4.** In fact `q²|M` forces **all** cusps χ-singular: `q² | c²w` implies `q | cw`, hence `ξ=1`. This uses neither squarefreeness nor the coprimality hypotheses of the sieve. Infinity always has width one. Compare [Drappeau §4.1.1](https://arxiv.org/pdf/1504.05549v4#page=8) for the singular-cusp criterion.

## 3. Scalar spectrum and residual check independent of GLN

Use the classical spectral theorem on a **principal cover**, not a pole assertion inferred from the name “Selberg.” See [W. Müller, *Weyl's law in the theory of automorphic forms*, §3 pp. 11–14, Prop. 3.1 and the residual-space paragraph p. 14](https://arxiv.org/pdf/0710.2319v1#page=12): the scalar spectrum consists of point spectrum and absolutely continuous spectrum `[1/4,∞)`, and the point space splits into cuspidal and the span of residues of cusp Eisenstein series at real `1/2<s≤1`. Use width-one scaling and the positive Laplacian. This source gives the spectral reduction; here is a direct proof of the required pole exclusion, without needing Huxley's determinant formula or the unverified book locators in HN.

From here on write `Γ=PΓ₀(M)` for the projective image (χ is even). Set `H` equal to the image of `Γ(K)` for `K=3M`. It is normal of finite index in Γ, every element has a unique lift congruent to `I mod K`, and it is torsion-free: a lift `I+KB` of determinant 1 has trace `2−K² det B`; finite order forces trace 2 and hence the identity. All H cusp widths in integral coordinates are K by normality. The width-normalized scalar Eisenstein series at `α=γ∞` is, for `Re s>1`,

```
E_{H,α}(z,s) = K^(−s) ∑_{u primitive, u≡v (K)} Q_z(u)^(−s),
v = (0,1)γ⁻¹,     Q_z(c,d) = |cz+d|² / y,     y=Im z.
```

Indeed the bottom rows of `γ⁻¹h`, `h∈Γ(K)`, index the stabilizer cosets. Complete any such primitive row to an integral determinant-one matrix; modulo K the prescribed and actual first rows differ by a multiple of the bottom row (use the basis from `γ⁻¹`), so left multiplication by a translation achieves the desired congruence. Remaining choices differ by left `T^{jK}`. There is no ± duplication since `K≥3` and v is primitive. The factor `K^(−s)` comes from scaling by `γ(Kz)`.

For fixed z, `Q_z≤X` is an ellipse of area `πX`. In any residue class modulo K the count of **nonzero** lattice points therein is `πX/K² + O_{z,K}(1+√X)` by covering with K-squares and bounding the boundary strip. For primitive points in class v, Möbius inversion involves only divisors b coprime to K, with `b≪_z√X`; use class `b⁻¹v` and ellipse bound `X/b²`. Thus for `X≥1` the count is

```
A_v(X) = (πX/K²) ∑_{(b,K)=1} μ(b)/b² + O_{z,K}(√X log(2X)).
```

The completed main-term tail costs `O_{z,K}(√X)`. Partial summation (`K^(−s) s∫₀^∞ A_v(X) X^{−s−1} dX`, integrand zero near 0) continues the series to `Re s>1/2` with only the pole at 1, whose residue is independent of z. The estimates are locally uniform in z. Thus the residual space upstairs consists of constants only. This argument uses the series themselves, not absence of poles in a determinant, where cancellation could matter.

A χ-function lifts to the χ-subspace upstairs with squared norm multiplied by `D=[PΓ₀(M):H]`. The finite deck action is unitary and commutes with the Laplacian, so this is a reducing subspace. Lifting divided by `√D` identifies the downstairs Friedrichs extension with the restriction upstairs: it preserves the Dirichlet form, and finite character projection preserves smooth compact support, giving a form core on the subspace.

An eigenvector with `0<λ<1/4` belongs upstairs to the point space, orthogonal by self-adjointness to the residual constants of eigenvalue zero; thus it lies in the cuspidal summand. Its width-normalized constant terms at representative cusps `γ_k∞` vanish for almost all heights, hence all heights by continuity. For arbitrary integral γ with `γ∞=hγ_k∞`, `h∈H`, one has `γ=±hγ_kT^j` using integral lifts. Periodicity removes this translation and any real shift of the start of integration. Thus the K-period integral vanishes for every γ and every starting point; it is three times the M-period integral by automorphy under `Γ(M)`. Now §§1–2 exclude this eigenvector. The scalar continuous spectrum provides no spectrum below `1/4`, and the scalar zero space is constants. This proves the interface, with no numerical bounds needed in the descent.

## 4. Continuous normalization in the application

The character-space continuous Parseval term in [TTL Prop. 5.1 Steps 1 and 7](../../EXCEPTIONAL_TYPEI_LOGLOG.md#L217) has measure `dt/(4π)` summed over singular cusps, `s=1/2+it`. See [Young, *Explicit calculations with Eisenstein series*, §§3.1, 8.3, (8.6)–(8.7)](https://arxiv.org/pdf/1710.03624v2#page=21) for the formula for arbitrary nebentypus, [Humphries §2 pp. 4–5](https://arxiv.org/pdf/1609.06740v4#page=5) for its Fourier and multiplier conventions. Do not invoke [Duke–Friedlander–Iwaniec, *The subconvexity problem for Artin L-functions*, pp. 503–505, Prop. 4.1](https://www.math.ucla.edu/~wdduke/preprints/Subconvexity.pdf#page=15) alone: their §4 assumes primitive conductor equal to level `D≥3`; that restriction does not fit here, and a principal character requires removal of constants.

**Derivation from the scalar formula.** Use [A. Södergren, *On the uniform equidistribution of closed horospheres in hyperbolic manifolds*, §§2.1, 4.1 pp. 15–17](https://arxiv.org/pdf/1103.3444v1#page=16) on the H-cover with `n=1` (his `A_k` sends the cusp to infinity, normalized cell length one, pp. 7–8). His (4.6)–(4.7) give scalar Parseval with `dt/(2π)` on `t>0` for the raw pairings, equivalently `dt/(4π)` on ℝ by (4.2), (4.5): the sum of their squares in modulus is even by the functional equation and unitarity, also for complex test functions.

Here are the factors in passing to χ. Let `D=[Γ:H]`. Write `σ_α(z)=γ(w_α z)` for the width-normalized scaling at each Γ-cusp `α=γ∞`, and `r_α=K/w_α`. Its lifts `δα` are indexed by `δ∈H\Γ/Γ_α`, numbering `D/r_α` because the image of the stabilizer in `Γ/H` has order `r_α`. Scale upstairs by `δσ_α(r_α z)`. For singular α the classical series satisfies

```
E_α^χ(z,s) := ∑_{g∈Γ_α\Γ} χ̄(g) Im(σ_α⁻¹gz)^s
            = r_α^s ∑_δ χ(δ) E_{H,δα}(z,s).
```

Split `g=δ⁻¹h` with `h∈H` modulo the stabilizer, initially at `Re s>1`, then continue. Since `E_{H,δα}(δz,s)=E_{H,α}(z,s)`, the upstairs pairings for a χ-test f are `χ(δ)⟨f,E_{H,α}⟩_H`, with the first argument linear. They vanish for nonsingular α by applying this to an element of `Γ_α` with nontrivial multiplier. For singular α this gives

```
D ⟨f,E_α^χ⟩_Γ = r_α^(s̄) (D/r_α) ⟨f,E_{H,α}⟩_H,
∑_δ |⟨f,E_{H,δα}⟩_H|² = D |⟨f,E_α^χ⟩_Γ|²      (Re s=1/2).
```

Work first with smooth tests compactly supported modulo Γ (already sufficient for TTL's `P_χ`, Step 0) and then by L² extension. The factor D cancels the norm change, so the measure is unchanged. The discrete part restricts orthogonally to the χ-subspace in each eigenspace. The constant projection for principal χ is separated; one can pair the uncentered compact test with all nonconstant terms.

For `t≠0`, write the constant term at a singular cusp β of `∑ c_α E_α^χ` in normalized coordinates as `c_β y^s + b_β y^(1−s)`. The first coefficient follows at once from the lift formula and the scalar expansion (Södergren p. 16). At each lift `δβ`, the two coefficients are `χ(δ) r_β^s c_β` and `χ(δ) r_β^(1−s) b_β`; this follows by scaling the period average. Over nonsingular cusps both vanish by cancellation. Each vector of coefficients therefore gains the same squared-norm factor D upstairs. Scalar unitarity (4.5) gives `∑|b_β|²=∑|c_β|²`. Write `Φ^χ_{αβ}` for the coefficient of `y^(1−s)` at β of `E_α^χ`, so `b_β=∑_α c_α Φ^χ_{αβ}`. There are equally many incoming and outgoing coordinates, so the scattering matrix for χ is unitary. Each row and each column has squared norm one; in particular `∑_α |Φ^χ_{α∞}|²=1` for the infinity column in TTL Step 7, with no factor for cusp count. The point `t=0` is immaterial for this integral, not discarded from the discrete spectrum.

**Sign convention.** The linear reflection `u(z)↦u(−z̄)` switches the Fourier signs while preserving **the same** χ, since it conjugates `g` to `[a,−b;−c,d]`. This is the existing [TTL2 correction](../../EXCEPTIONAL_TYPEI_LOGLOG2.md#L94) to [TTL Step 6](../../EXCEPTIONAL_TYPEI_LOGLOG.md#L243); likewise read the optional parenthesis at [HN line 1061](../../paper/es-typei-heegner-note.tex#L1061) with unchanged χ. [Drappeau Prop. 4.7 (4.24)–(4.25)](https://arxiv.org/pdf/1504.05549v4#page=14) already allows both signs separately. No bound changes.

**Significance / screens.** The exclusion applies before averaging, at each specified `(m,d,q,χ)`, including the trivial character, and the same exclusion holds for every level attached to any fixed p. It removes the exceptional terms in [HN's variance calculation](../../paper/es-typei-heegner-note.tex#L972); this is not a lower bound for any divisor count. The density application averages over primes. The spectral statement does not distinguish odd squares or near-squares (F1), `8/131,8/241` (F2), composites `105,4545` (F3) or restricted-family failures at `409,2521,3361` (F4). No 4-specific law, class selector or recovery of one p is supplied. Thus it cannot serve on its own as an ordinary-ES argument (B2/B3/B6 in [FRONTIER](../../FRONTIER.md#L921)).
