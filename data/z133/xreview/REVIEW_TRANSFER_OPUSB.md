# Hostile cross-lab review of z133 TRANSFER (Opus, reviewer B)

Target: `notes/z133/TRANSFER.md` at `7a4c4710b` (the diff `64dabdfcc..7a4c4710b` touches only this note: 96 lines, with no scripts or data).
Author: Astra. Reviewer: Claude Opus (independent, hostile). Date: 2026-12-30.
Lean specification consulted: `campaign-z133/gln/Challenge.lean` (SHA-256 `7192667d…0e54e1d`, matches note and SHA256SUMS). Lean was not run.

## Verdict: **ACCEPT-WITH-FIXES** (all fixes minor or editorial)

* **No CLAIMED proof. No ES inference.** The note is an exact *reformulation* of "4/p has a positive Egyptian representation" as the existence of a pro-2 outer Galois action with local and tame conditions. It is conditional on one GLN clause. The converse is classical. The label (CONDITIONAL), scope ("not a construction") and triage (NULL for STATUS, STATUS delta none) are correct.
* The main deduction chain (§2 Lean projection → genus 0, 8 rational cusps → §3 character reading → §4 scalar calibration → (6) → integrality) is **sound** on line-by-line check. I found no gap that breaks it. The fixes below concern presentation, one mis-statement and one oversell.

## 1. What I checked, line by line

### 1.1 The GLN clause and its Lean meaning (§2)
Read in `Challenge.lean`: `ProPLawWithCuspsAtEveryPrime` (~37203), `IsProSurfacePresentation`/`HasProType`/`IsProHyperbolic`/`IsGroupOfCurve`/`IsPuncturedCurve`/`IsGeometricWithCusps` (36412–48), `Extension` (29590ff), `IsCusp`/`cuspidalInertia` (29681–700), `IsUnramifiedAt` (~36100), `surfaceWord`, `Place` (= `HeightOneSpectrum`, finite places only), and the conjunct in `Results.section_conjecture_theorem` (37699–37713).
* The conjunct is **unconditional** inside the theorem statement. There is no `IsLocalLanglandsData` or similar hypothesis, as the note says. ✓
* `Place K = HeightOneSpectrum (𝓞 K)`, so there is no condition at ∞ and the local-geometric condition is imposed only at places over ℓ (for K=ℚ, ℓ=2: only at 2). ✓
* **Constructing E.** `E = Aut(F) ×_{Out(F)} G_ℚ` is compact, Hausdorff and totally disconnected, `proj` is surjective, and `Δ = ker proj = Inn(F) ≅ F` because F is centreless. `HasProType` with g=0, n=8: the presentation c₀⋯c₇=1 gives free pro-2 of rank 7, matching `surfaceWord` with `Fin 0` commutators. `conj_mem` holds because any representative of ρ(g) sends c_i to a conjugate of c_i^{χ(g)}, a generator of the same closed subgroup. `IsUnramifiedAt` holds off Σ because ρ factors through the Σ-ramified quotient, so inertia maps to Inn. ✓
* **Local condition at 2.** The map π₁(C_{ℚ₂}) → E, γ ↦ (conjugation on F_loc ≅ F, restriction of σ along θ), lies in E exactly when ρ|_{G_{ℚ₂}} is the local outer action, which is the hypothesis. Then f(D)=Inn F, and ker(f|D) is the pro-2 kernel. The cusp sets agree when the identification matches inertia subgroups up to conjugacy, which is also the hypothesis. ✓
* **`cuspidalInertia` dictionary.** I re-derived this. At closed points, V ⊇ k and V is algebraic over k, so V is the whole field and has a centre, hence no cusp. At the generic point, the cusps are exactly the valuations centred at omitted points. The condition `v(sa−a)<1 ∀a∈V` gives s(V)⊆V, so s lies in the decomposition group and in inertia. Such s fix k̄ (nonzero elements of k̄ are V-units), so cuspidal inertia lies in D. ✓
* **Conclusion.** `IsGroupOfCurve p X id C` gives a continuous f over G_ℚ with f(D)=Δ and ker(f|D) the pro-2 kernel. Hence f induces π₁(C)/ker ≅ E (injective because ker f ⊂ D; surjective because the image contains Δ and maps onto G_ℚ). So the outer action of C is ρ, with cusp classes matched. ✓

### 1.2 Genus and cusps (§2, last paragraph)
The conclusion is correct but the argument is garbled (Fix 2). Clean version: C is smooth, geometrically connected and of finite type (smooth plus quasi-compact). D^{(2)} ≅ F is free pro-2 of rank 7, so C is not proper (surface groups are not free), n≥1 and 2g+n−1=7. The 8 subgroups ⟨c_i⟩ are pairwise non-conjugate (distinct ℤ₂-lines in H₁: e₀,…,e₆, −Σe_i) and nontrivial. Each must be the image of some cusp inertia, so n≥8, hence g=0 and n=8. The cusps are rational because ρ fixes each class and distinct cusps have distinct classes. The genus-0 curve with a rational point is ℙ¹, normalised by labels 0,1,∞. ✓ `PuncturedCurveIsUnique` is not needed, as the note says. ✓

### 1.3 Character reading (§3)
* λ_ab is a homomorphism (the images sum to 1−1=0 on the relation). ✓
* Well-definedness: h_i is ambiguous up to right multiplication by the centraliser of c_i^{χ}, which is the closure of ⟨c_i⟩ (pro-2 Magnus argument; c_i^{u} and c_i generate the same closed subgroup). λ_ab vanishes there because i,j∉{a,b}, and this is why the note needs four distinct labels. Inner changes cancel in the difference. ✓
* Cocycle: h_i(gg′)=φ_g(h_i(g′))·h_i(g), and λ∘φ_g=χ(g)λ on F^{ab}, so J(gg′)=J(g)+χ(g)J(g′). ✓
* Common unit: positive loops of any geometric model are c_i^{u_i} up to conjugacy. Both families satisfy a product-one relation and H₁ has only the sum relation, so all u_i are equal. ✓ This unit ambiguity is **genuine, not cosmetic**: any σ∈G_ℚ with χ(σ)=u realises c_i ↦ (conj. of) c_i^{u}. Calibration (§4) is therefore necessary. The note handles it.
* (5): f_{a∞}=T−a gives (i−a)/(−a), so κ(i−a)=J+κ(−1)+κ(a). Scaling by u⁻¹ fixes κ(−1) because it is 2-torsion and u is odd. ✓
* (4): the standard tangential-base-point Kummer computation. I checked the sketch for consistency only and did not prove it in full. The sign convention is absorbed by the common unit. *Not independently proved* (Fix 6).

### 1.4 Calibration and payment (§4)
* κ₂(d′)=e·κ₂(d) with e=u_g/u_l∈ℤ₂^×. Restriction to G_{ℚ₂} does not depend on θ, because G_ℚ acts trivially on its own H¹. ✓
* v₂(w)=2 gives v₂(w′)=2e∈ℤ, and since ½∉ℤ₂, e∈ℤ. ✓ (The parenthetical "the integer on the left is even" is circular; see Fix 4.)
* ℚ₂^× = 2^ℤ×{±1}×(1+4ℤ₂) and 1+4ℤ₂ ≅ ℤ₂, so the Kummer map to the 2-adic completion is injective. Hence w′=w^e and 1−w′=(1−w)^e in ℚ, and w^e+(1−w)^e=1 with 0<w<1 forces e=1 (strictly decreasing in e). ✓ It follows that all differences d′=d, so the local marks are rational and R′=1+r′, S′=1+s′. ✓
* (6): v_q(t)=0 ∨ v_q((1−t)/t)=0 ⇔ v_q(t)≤0. I checked this by hand and replayed it (20k random rationals, q=3,5,7). ✓ Off Σ the classes are unramified, so v_q(t′)=0. At 2 it holds by the local hypothesis. The sign at ∞ is positive because K(t)≡κ(t′) mod 2 (u odd). So t′>0 with v_q(t′)≤0 for all q, i.e. t′=1/n. ✓
* The pairs in (1) are (t,1−t): R−s=1−(s−r) and S−w=1−(w−s). ✓
* **Converse.** x≤3p/4, y≤2px/(4x−p)≤3p²/2, z≤pxy≤9p⁴/8, so pxyz≤(81/64)p⁸. All marks lie in (0,2), so every numerator and denominator is <2.6p⁸<4p⁸. ✓ Good reduction off Σ; the outer action is unramified at odd q by tame specialisation. The image is pro-2 (trivial mod 2 on F/Φ(F) because the marks are split and χ≡1 mod 2; the kernel of Aut→Aut(F/Φ) is pro-2). ✓ My replay over all solutions for p≤43 found 8 distinct marks, all |differences|<2, and a maximum of max(|num|,den)/p⁸ of 5·10⁻⁵ (the bound is very loose). ✓

### 1.5 Screens
* F2: I replayed that 8/131 and 8/241 have **no** three-term representation. ✓ The same sweep (primes <400) also finds 8/11 and 8/17. This is not an error; the note cites only the campaign controls (optional mention).
* For 8/p the dyadic route alone gives only 3e∈ℤ. e=1/3 is a 2-adic unit, so the 2-adic step does not calibrate by itself. Rationality closes the gap (w′³=w^k forces 3|k), and so does v_p, which the note uses. ✓
* F3/F4 (4545; 409, 2521, 3361) refer to campaign controls. I did not check them; the criterion is exact, so it trivially "makes no prediction" there.

## 2. Substantive critique (debate)
1. **The content is an equivalence; leverage is unproven.** Under GLN (plus the classical converse, or GLN's own `PuncturedCurvesAreGeometric`), the ρ satisfying §1 correspond to ES configurations at p with support Σ. "Supplying ρ" is therefore exactly as hard as supplying (x,y,z). No known tool builds locally-geometric pro-2 outer actions except from curves, and depth-wise lifts with unbounded support do not give the §2 hypothesis (the note's last sentence; compare z77 DISPROOF_KUMMER). The note says this honestly in Scope and F2. The §0 *Result* sentence still reads more promising than the content (Fix 1).
2. **"Only vanishing, not positive exponents" is a re-encoding, not a relaxation.** (2) is *equivalent* to v_q(t)≤0, i.e. to integrality of 1/t at q. The disjunction just hides which side is non-unit. The §0 phrase "one need only require vanishing, not positive exponents or a prescribed divisor" should not be read as weakening the arithmetic content (Fix 1).
3. **"One place" is literal only for the geometricity hypothesis.** The global data ρ already carry all the arithmetic (its Kummer classes *are* κ(r′), κ(s′−r′), …). The local marks r,s∈ℚ₂ are forced to equal the rational ones. No information is localised.
4. **On truth of the clause.** Pro-p anabelian statements over number fields are delicate: there are nongeometric pro-p sections (Hoshi 2010; I recall this and did not re-verify it). The clause escapes this only through the local-geometricity hypothesis at ℓ. The note correctly conditions on the clause and does not adopt it. Adoption remains for the GLN gate (definitional faithfulness, which §1.1 found faithful on the pieces read, and the external verification status).

## 3. Required fixes (by location)
1. **§0 Result.** Make the conditionality explicit ("conditional on GLN `ProPLawWithCuspsAtEveryPrime`, would imply…"). Replace "need only require vanishing, not positive exponents…" with wording that (2) is an *equivalent* encoding of v_q(t)≤0 by vanishing conditions (see (6)), with no change of arithmetic content.
2. **§2, last paragraph (genus/cusps).** Replace the "n cannot be 0,1 or 2 … for n≥3 distinct" passage with the clean count of §1.2: rank 7 free, so n≥1 and 2g+n−1=7; the 8 nontrivial, pairwise non-conjugate (distinct H₁ lines) classes must each be the image of a cusp, so n≥8, giving g=0 and n=8.
3. **§2, "The projection from G_{ℚ₂} need not be injective".** As written this is wrong or misleading: G_{ℚ₂}→G_ℚ via θ *is* injective (ℚ̄ is dense in ℚ̄₂). If the intended statement was that π₁(C_{ℚ₂})→E need not be injective, say so.
4. **§4.** Replace "(the integer on the left is even)" with "since 2e∈ℤ and e∈ℤ₂, with ½∉ℤ₂". Optionally add one sentence saying the common unit is realised by Galois (χ is surjective), so calibration is essential.
5. **§1, D / "compact version".** D is used only for an undefined "compact version" and is not needed for sufficiency. Either define that version (finite depth?) and what it buys, or drop D from §1 and keep it only in the converse.
6. **§3, (4).** Label it as a classical computation that has only been sketched here, and add a reference (tangential-base-point Kummer properties; e.g. Anderson–Ihara/Nakamura), or mark it "not independently checked".
7. **§0 Review line.** Update it to cite this review (and the paired reviewer's, if any).

## 4. Triage
NULL for STATUS; STATUS delta none (agree). This is a WAVES line only, at most a FRONTIER §7 pointer as an "interface". It is not a BARRIER and not a RECORD. No master-file correction is owed: nothing in STATUS or FRONTIER is refuted.

## 5. Coverage pin
* **Checked:** all of §§0–4, line by line. Lean definitions listed in §1.1 (read, not run). Hand derivations: λ_ab, well-definedness, cocycle, unit agreement, (5), calibration, (6), converse bounds, cusp count.
* **Replayed** (uv, one process, <1 GB, <90 s, mktemp scratch): equivalence (6) on random rationals; all ES solutions for primes 5–43 (mark distinctness, |d|<2, 4p⁸ bound); 8/p unsolvability at 131 and 241 (with 11 and 17 found as well, among primes <400).
* **Not checked:** the full proof of (4) and the continuity of J (sketch only); Mathlib semantics of `Above`/`fibre` beyond reading; the GLN solution's soundness and external verification status (no Lean run); the F3/F4 campaign controls; the Hoshi recollection.
