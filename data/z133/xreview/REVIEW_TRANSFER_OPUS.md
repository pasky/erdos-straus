# Hostile cross-lab review: `notes/z133/TRANSFER.md` at `7a4c4710b`

Reviewer: Claude Opus 5.5 (side agent z133-rtransfer), 2026-12-30. Author lane: Astra.
Object: `git show 7a4c4710b:notes/z133/TRANSFER.md` (96 lines; the commit touches only this file, with no scripts or data).
External input: pinned `Challenge.lean` at `.pi/side-agents/campaign-z133/gln/` in the main repo. I checked its SHA-256 (`7192667d…1e54b1d`), which
matches the note and `SHA256SUMS`.

## Verdict

**ACCEPT-WITH-FIXES.** The mathematics of §§1–4 holds up line by line. I found no gap in the deductions from the GLN
clause, and the converse is correct and independent of GLN. Most fixes are about form and scope: the §0 framing
("only vanishing, not positive exponents") oversells; the label should be split; and one dangling notion should be defined.
There is **no CLAIMED proof**: the result is an equivalence/reformulation, CONDITIONAL in one direction, with all
difficulty in supplying ρ. I agree with the triage: **NULL** for STATUS, with STATUS delta none.

## What I checked, and how

### A. Lean interface (§2), by reading the pinned source
I read the following definitions, and the note's line references are correct to within a few lines:
* `ProPLawWithCuspsAtEveryPrime` (37204–07): `IsProHyperbolic p X → IsGeometricWithCusps p X → IsPuncturedCurve p X`, for all primes p (including 2) and number fields K. It is a conjunct of `section_conjecture_theorem` (stated at 37699; the conjunct is at line 37713). ✓
* `Extension` (29580–606): a compact T2 totally disconnected topological group E, with a continuous surjective `proj` to `Gal(K̄/K)` and `cuspGroups`. `Δ = ker proj`. ✓ The fibre product `Aut(F)×_{Out(F)}G_ℚ` qualifies: it is profinite, and proj is surjective because `Aut→Out` is.
* `HasProType`/`IsProSurfacePresentation`/`IsProHyperbolic` (36412–28). With g=0, `surfaceWord` is `(List.ofFn c).prod`, which is the ordered product, consistent with "in the indicated order". The universal property among finite p-groups, together with "all open normal quotients are p-groups", characterizes the free pro-2 group of rank 7. The cusp groups are the closures of `zpowers(d c_i d⁻¹)`, d∈Δ. Both this and `conj_mem` follow from `φ_g(c_i)=h_i c_i^χ h_i⁻¹` with χ a unit. ✓
* `IsUnramifiedAt` (36101–03) together with `IsInertia` (29537): for an e over an inertia element at v, conjugation on Δ is inner. For v∉Σ, ρ is trivial on inertia, so this holds. `Place K` is `HeightOneSpectrum (𝓞 K)` (finite places only). ✓
* `IsGroupOfCurve` (36429–37). C is smooth of relative dimension 1, separated, quasi-compact and geometrically connected, and f is a map π₁ → E compatible with θ. D is the geometric subgroup (`Above γ 1`), `f(D)=Δ`, and `ker(f|D)` is the pro-p kernel. The cusp groups are the images of `cuspidalInertia`.
  * Global case (θ=id): the image of f contains Δ and maps onto G_K, so f is surjective. Its kernel lies in D, so f induces E ≅ the geometrically pro-2 quotient, as the note says.
  * Local case: the note's map (conjugation on F, θ-restriction) satisfies all clauses. In particular `ker(f|D)` is the pro-2 kernel because F is centreless.
  * `cuspidalInertia`/`IsCusp` (29681–700). I hand-checked the note's dictionary: closed points give trivial V (V ⊇ k inside an algebraic extension), so they are not cusps. At the generic point, the V that contain k and have no centre are exactly the prolongations of the DVRs at the omitted points. The condition `v(sa−a)<1 ∀a∈V` is the inertia group: sV ⊆ V forces sV = V by incomparability, and s acts trivially on the residue field. The quantifier over all isomorphisms p of fibre functors gives π₁-conjugates; under f these are Δ-conjugates of the same cyclic groups. ✓
* `IsGeometricWithCusps` (36442–44): cofinite `IsUnramifiedAt`, plus a local curve realization at every finite place above p. ✓
* Genus and count after GLN. For n ≥ 1, `rank Δ^ab = 2g+n−1`, and the inertia classes span a subspace of rank n−1. In E the cusp classes span all of `ℤ₂⁷`, so n=8 and g=0. Since each Δ-conjugacy class of cusp groups is G-stable, each cusp is rational, so the curve is P¹ minus 8 rational points. ✓ No uniqueness clause is needed (`PuncturedCurveIsUnique` is unused, as the note says).
* `BothCasesOccurWithCusps` (36454) asserts unramified-everywhere non-curve X′. This shows the hypothesis at ℓ is essential, and the note uses it essentially. ✓

Not checked in the Lean: Mathlib conventions (`GeometricallyConnected`, `SmoothOfRelativeDimension`, `AlgebraicClosure` of
`adicCompletion`, the Krull topology instance on `GaloisGroup`), the `Above` constant-cover test beyond a reading, and any
part of the GLN *proof* or its verification status. The z132 GLN.md caveats apply unchanged: the con-ron verdict is pending, and
"formal object ≠ intended mathematics".

### B. Cocycles and Kummer classes (§3), by hand
* (3) is well defined. h_i is determined up to `C_F(c_i^χ)=⟨c_i⟩`; this is a correct statement for primitive elements, and the F₂-Magnus argument is valid because the mod-2 Magnus map is injective on free pro-2 groups. Since λ_ab(c_i)=0 for i∉{a,b}, the ambiguity is killed. Inner changes cancel in the difference.
* The cocycle identity: from `h_i(gg′)=φ_g(h_i(g′))h_i(g)` and `λ∘φ_g=χ(g)λ` (λ factors through F^ab, where φ_g acts as χ(g)), we get `J(gg′)=χ(g)J(g′)+J(g)`. ✓
* Common unit. For new generators `d_i c_i^{u_i} d_i⁻¹` that satisfy a product relation, homology forces all the u_i to be equal, which rescales λ by u⁻¹. ✓
* (4) is the standard Kummer computation on the cover `Z^{2^m}=f_ab`, with tangential base points; the base cocycle cancels. ✓ (The sign convention is absorbed into the unit.)
* (5), hand-derived from (4) with `f_{a∞}=T−a`: `J_{a∞;i0}=κ(i−a)−κ(−1)−κ(a)`. ✓ Under a common unit e the κ(−1) term becomes `(1−e)κ(−1)=0`, since e is odd and `2κ(−1)=0`. The claim "odd units fix κ(−1)" is correct and needed.
* Inflation from G_Σ(2) to G_ℚ is injective on H¹ because ℚ_Σ(2) ⊇ ℚ(μ_{2^∞}), so the kernel acts trivially on ℤ₂(1). The Kummer limit needs Mittag-Leffler, which holds because H⁰ is finite. ✓ (The note leaves this implicit; harmless.)

### C. Calibration and payment (§4), by hand
* `κ₂(d′)=eκ₂(d)` with `e=e_loc/e_glob∈ℤ₂^×`. From `v₂(w)=2` (p odd), `2e∈ℤ`, so e∈ℤ is an odd integer. `ℚ₂^×` injects into its 2-adic completion, so `w′=w^e` and `1−w′=(1−w)^e` as rationals. The function `e↦w^e+(1−w)^e` is strictly decreasing for real e, so e=1. This includes negative e. ✓ Then `R′−r′=1` and `S′−s′=1` follow from the local marks. These are the **only** place where the nonlinear relation u=1−t enters.
* (6): for v<0, `v(1−t)=v(t)`; for v>0, 1−t is a unit and `v(u/t)=−v(t)≠0`. So the equivalence holds. ✓ The sign is preserved by odd e. ✓ Together these give positive integers x, y, z with sum 4/p. ✓
* The alternative "global constraints" variant (also used in F2 for 8/p via `v_p(8/p)=−1`) also checks out. ℚ^× injects into `lim ℚ^×/ℚ^{×2^m}`, and the v_p calibration forces e⁻¹∈ℤ odd, so e=1 as before. (For 8/p the v₂ route alone would fail, because 3e∈ℤ allows e=1/3∈ℤ₂^×. The note correctly switches to v_p.)
* Converse bounds: `x≤3p/4`, `y≤3p²/2`, `z≤9p⁴/8`, and `pxyz≤(81/64)p⁸`, so every difference has numerator and denominator `<4p⁸`. ✓ (The denominators divide pxy.) Good reduction outside Σ, prime-to-q specialization, and the pro-2 image (trivial on the Frattini quotient, with a pro-2 kernel) are all standard. ✓

### D. Replays (scratch `mktemp -d`, `ulimit -v 1e6`, <5 s each, `uv run --offline --no-project`)
* Converse at p ∈ {5,7,11,13,131,241,409,2521,3361,10007}, using the first ES triple found. The script asserted: the size bounds; that all 21 differences of finite marks are nonzero with `|num|,den ≤ 4p⁸` and `|v₂| ≤ D`; that `u=1−t` and `t>0` for the three pairs; that `v₂(t)≤0`; and that the disjunction (2) holds at every odd prime of t and u. **All passed.**
* F2 control: exhaustive search shows that **8/131 and 8/241 have no 3-term representation** (and 8/137 does). So the 8/p version of the test must fail there, as claimed.

## Findings and required fixes

1. **§0 Result framing (form, required).** "At other finite places one need only require vanishing, not positive exponents" is cosmetic. Under GLN, the disjunction (2) is *exactly* `v_q(t′)≤0`. The inequality is not removed. It is relocated into the nonlinear identity `u′=1−t′`, which comes only from the 2-adic marks plus GLN. Reword: "an equivalent (under GLN) reformulation in which the integrality inequality is encoded as a disjunction of two tame vanishings, given the 2-adic identity R=1+r. All difficulty lies in supplying ρ."
2. **§0 Label (required).** Split the label:
   * the converse (ES ⇒ data) is PROVED, relative to standard étale theory (specialization, the Kummer computation (4));
   * sufficiency is CONDITIONAL on the unadopted external `ProPLawWithCuspsAtEveryPrime`, plus a pencil-only Lean→classical dictionary (§2).

   Add one sentence: this is an unrefereed external formal claim of an open anabelian/Fontaine–Mazur-type statement, and pro-p anabelian statements over number fields can fail elsewhere (nongeometric pro-p sections, Hoshi 2010; locator not rechecked). So the sufficiency direction should be read as "if GLN's clause stands". Update `Review:` to point to this file.
3. **§1 "compact version" (required, minor).** The bound `|v₂(d)|≤D` is called a "compact version" but is never defined or used. Either define what is compact about it, or drop it and keep D only in the converse.
4. **§2 notation (minor).** The Lean `p` is the note's ℓ=2, while p is the ES prime. Say "Lean's `p := 2`" once. Note that `Place` is finite-only, so the real place enters only through the sign tests, not through GLN.
5. **§2 surjectivity of f (minor).** "f induces an isomorphism" relies on f(π₁) ⊇ Δ together with the projection compatibility. State this one-liner.
6. **New caution (recommended, Assessment).** At the 2-step-nilpotent (Kummer) level, the J-classes can be chosen freely subject to their linear relations. The restriction `ℤ₂⊗ℤ[1/Σ]^× → ℤ₂⊗ℚ₂^×` has kernel of rank ≥ |Σ|−2, so the 2-local hypothesis leaves the odd-q valuations of K(t) and K(u) unconstrained. Consequently, fake metabelian data exist for 8/131 as well. The forcing is purely higher-nonabelian, so any supply route must work at full depth and must explain why it fails at 8/131 and 8/241. This sharpens the last two sentences of the Screens paragraph and the contrast with z77 DISPROOF_KUMMER. I did not verify the details of this caution beyond the rank count.
7. **Screens (minor).** FRONTIER §4 item 2 also lists 8/11 and 8/17. Mention them, or say "the numerator-8 controls".

## Triage

I agree with **NULL** for STATUS, with STATUS delta none. The note is a reformulation and an interface for LIFT and TWODIC. At most it merits one
FRONTIER §6 line if a supply route is later attempted. Nothing here bears on ES at any p unconditionally. No CLAIMED proof.
