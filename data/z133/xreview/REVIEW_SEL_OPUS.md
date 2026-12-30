# Hostile cross-lab review: z133 `notes/z133/SEL.md` at 9777c4cd0 (Opus)

Reviewer: Claude Opus (side agent z133-rsel), 2026-12-30. Author lane: Astra.
Object: `git show 9777c4cd0:notes/z133/SEL.md` (the diff `64dabdfcc..9777c4cd0` is this one file; no scripts or data).
Verdict: **ACCEPT-WITH-FIXES**. No CLAIMED proof of ES, and no major flaw.
Triage: agree with RECORD candidate *input* (paired with UNIFORM), no standalone STATUS change. Label fix required (F1).

## 1. What I checked, and how

| item | method | result |
|---|---|---|
| Pins: `Challenge.lean` 7192667d…, `comparator.json` ed38cb3f… | `sha256sum` of cache in `campaign-z133/gln/` against `SHA256SUMS` | match |
| Report page hash `ea1c6721…`, stamp 15:40 UTC, "6 of 8 checks passed" | live fetch (one small file) | match. The cached `status.html` (a7ebcc…) is an earlier 15:04 UTC snapshot that also says 6/8 |
| `check.log`: comparator-collect run, exit 0 at 13:01:48Z, "Lean default kernel accepts the solution" | read | match (156 GB RSS, 18.5 h wall time) |
| `comparator.json`: `Results.ramanujan_selberg` listed (line 7); permitted axioms `propext, Quot.sound, Classical.choice`; 3858 names | parsed | match. The `sorry` instances in the challenge (`infPl`, `instPrimeNumbers`, `Fibres.inst`) are Prop-valued and listed as theorems to prove, so they are not data holes |
| Solution wrapper `Results/Main.lean` 127–130 ends with `Congruence.result.1`; GLN `lean-toolchain` v4.34.1; manifest Mathlib `d13f23b7…` | fetched the three small raw files at the pin | match |
| Statement 37630–32: six conjuncts, last `Congruence.SelbergBoundClassicalForms`; `.2.2.2.2.2` selects it | read | correct |
| 31131–32 `SelbergBoundClassicalForms = (∀F, (∀n>0, Selberg F n) ∧ Hyperbolic F ∧ Hecke F ∧ …) ∧ ∀N>0, Rational N`; `S.2 M hM`, `(S.1 ℚ).2.1` | read | correct |
| `Rational.forms` (31122): `IsMaassForm k χ μ f ↔ IsForm … (fun _=>k) (fun _=>μ) (family f)` ∧ `(family f = 0 ↔ f = 0)` ∧ … | read | correct: `P.1.mp`, `P.2.1` used correctly |
| `IsForm.maass 𝔞 : IsMaass k μ (f 𝔞)` (31023) | read | correct |
| `Hyperbolic.real` (31004): `IsMaass k μ f → (f ≠ 0 → AtLeast (1/4) (μ w.1) ∨ ∃ l:ℤ, 2≤l ∧ l≤|k w| ∧ …)` | read | at k=0 the second disjunct is empty, so the goal follows. `AtLeast` (30937) is `c.im = 0 ∧ x ≤ c.re` |
| `Congruence.IsMaassForm` (31107–12): smooth, Laplace equation, `Gamma0 N` modularity with `χ (γ 1 1)`, growth `=O[atImInfty] im^m` for every γ ∈ SL₂(ℤ), `∫₀^N f(γ(x+z))dx = 0` for every γ and z | read | matches the note |
| `Classical2.IsMaassForm` (20454–59) has the same fields at k=0; `IsForm (.maass t)` (≈20488) builds in real t | read | the note's warning is correct |
| Lean notation: `infixr:80 " ^ "`, `prefix:75 "-"` (v4.34.1 `Init/Notation.lean:291,293`) | local toolchain source | `-(z.im:ℂ)^2 * Δ` = `−y²Δ`. The sign is correct: μ is the eigenvalue of the **positive** Laplacian |
| Mathlib at d13f23b7 (local `lean/ES/.lake`, same commit): `laplacian_eq_iteratedFDeriv_complexPlane` (`∂_{1,1}+∂_{I,I}`, real); `Gamma0` (`(g 1 0 : ZMod N) = 0`); `atImInfty = comap im atTop`; the SL₂ action through GL₂(ℝ) is `(az+b)/(cz+d)` for det > 0 | read | match. I did not open the other cited Mathlib locators (UpperHalfPlane/Basic, ContDiff/Defs, DirichletCharacter, MulChar, IntervalIntegral) |
| §2 algebra: `γT^jγ⁻¹=[1−acj, a²j; −c²j, 1+acj]`; width `M/gcd(M,c²)` is the minimal j; the MN4 claim `q²\|M ⇒ q\|acw` | brute force, M ≤ 60, all a, c with a completed γ (182 526 cases) | 0 failures. Hand proof of MN4: q² \| c²w ⇒ q² \| (cw)² ⇒ q \| cw |
| §2 example M=q=9, γ=[1,0;3,1], w=1: even χ with χ(4)≠1 | hand: (ℤ/9)ˣ=⟨2⟩, 4=2², −1=2³ | correct |
| §2 cuspidality for both ξ=1 and ξ≠1 (geometric sum, ξ^{M/w}=1 since Γ₀(M)→d mod M is a homomorphism) | hand | correct |
| §3: Γ(K) torsion-free for K≥3; no ± duplication (2v≡0 mod K is impossible); ellipse area πX independent of z (the map (c,d)↦(cx+d, cy) has determinant y); Möbius over (b,K)=1; error √X log X; continuation to Re s>1/2 with a simple pole at 1 and a residue constant in z | hand, plus a numeric count (K=6, z=0.2+1.3i, X=4·10⁴, all 24 primitive classes) | counts 3179–3189 against the predicted 3183.1, i.e. within 0.03√X |
| §3: K-period integral = 3 × M-period integral (F is M-periodic because γTᴹγ⁻¹ ∈ Γ(M) and χ(d)=1 there) | hand | correct |
| §4: Parseval measure dt/(4π); the reflection `[a,b;c,d]↦[a,−b;−c,d]` keeps d and hence χ | hand, plus a read of TTL l.217, TTL2 l.94, HN l.968–975 and l.1061 | consistent with existing notes. The HN l.1061 parenthesis ("χ̄") is harmless because every even χ is covered |

**Not checked:** I ran no Lean, downloaded no export and performed no kernel replay, so I rely entirely on Sutherland's report for the kernel checks. I did not open the page locators in Müller (pp. 11–14), Young, Humphries, Drappeau or DFI. I did not read the GLN proofs or the rest of `Results.*`. I did not audit the MN4 and paper-§9 deduction beyond confirming that (SEL_m) as stated there, "no eigenvalue in (0,1/4)" for Γ₀(mdq²) and even χ mod q, is what the interface delivers. The interior elliptic estimate in §2 I checked only by hand.

## 2. Substance: main deductions

**(a) The projection is sound, and robust to the meaning of the intermediate definitions.** I followed the path line by line (table above). The key point, which the note implies but does not state, is this: the derived statement `∀ M>0 χ μ f, C.IsMaassForm 0 χ μ f → f ≠ 0 → C.AtLeast (1/4) μ` mentions only `Congruence.IsMaassForm`, `phase`, `AtLeast` and Mathlib. `IsForm`, `family`, `IsMaass` and `Hyperbolic` occur only inside the proof term. Whether they mean what their names suggest is therefore irrelevant, provided the GLN theorem was proved and the kernel is sound. I checked the semantic faithfulness of the endpoint definitions myself:

* The Laplacian is the positive one, with no factor of 4.
* Modularity uses χ(d) with the standard action.
* Cuspidality is a zero integral over an N-period at every height, which is implied by classical cuspidality at every cusp, including irregular ones.
* Growth is polynomial and uniform in x.

Even if `(⊤:ℕ∞)` meant analyticity, Maass forms are real-analytic, so nothing would change. The predicate is satisfiable, and its hypotheses are not stronger than "classical Maass cusp form". The exclusion therefore covers every classical exceptional cusp form at every level M and every character mod M, including nonprimitive characters and non-newforms.

**(b) The step from L² to the predicate (§2) is correct.** It uses the smooth representative, the polynomial bound via a hyperbolic ball and an L²→point estimate, and the cusp argument. The argument requires that the eigenvector be cuspidal, which §3 supplies.

**(c) The residual exclusion (§3) is correct and genuinely independent of GLN.** It is the standard fact that, for congruence groups, the residual spectrum consists of constants. The lattice-point proof is a clean way to avoid citing book locators. The deduction chain is: an eigenvector in (0,1/4) ⇒ discrete spectrum, since the continuous spectrum is [1/4,∞) ⇒ orthogonal to residual = constants ⇒ cuspidal upstairs ⇒ cuspidal for Γ₀(M), χ by the periodicity factor 3. Every link holds.

**(d) Scope and screens (§4).** These are honest. It is an exclusion inside a density argument and gives no pointwise ES. The FRONTIER F1–4/B2/B3/B6 screens apply. The note makes no ES claim.

**(e) Where the risk actually sits.** All of the weight rests on the soundness of one external machine proof. The same theorem bundle claims GRH-type and RH statements, Ramanujan for GLₙ over all number fields, and Selberg's 1/4 conjecture, all unrefereed. The evidence is:

* one Lean-kernel comparator pass, which needed a non-default allocator setting and ran for 18.5 h at 156 GB;
* passes by other checkers (Lean paranoid, nanoda, con-leche) as reported;
* no verdict from con-ron, because the export exceeds its size limit.

The checks are against a specification. The interpretation risk for our narrow conjunct is now low, given (a). The residual risks are kernel or checker bugs and the provenance link between the hashed `Challenge.lean` and the exported challenge. Both are external and outside this lane. The note says the checks "do **not** check the interpretation", which is correct. Its label should still reflect that the input is unpublished (F1).

## 3. Required fixes (by location)

* **F1 (§0 Label), required.** The line reads "PROVED rel. that external Lean-checked input … specified in §3; source and verification report in §1: Assessment". The trailing "Assessment" is garbled: it is unclear whether §1 is an Assessment or the result is. There is also a policy problem. AGENTS §3 reserves "PROVED rel." for *named published* theorems, and z132 `GLN.md` labelled the same input CONDITIONAL. Write "CONDITIONAL on the pinned GLN `Results.ramanujan_selberg` (external kernel checks 6/8 passed, 2 with no verdict; unrefereed) and the classical inputs in §3". Alternatively, keep "PROVED rel." only if the orchestrator or user explicitly adopts a convention for Lean-checked unpublished inputs. Either way, STATUS §1A must not say "(SEL_m) proved" without qualification.
* **F2 (§1, line citations), required (minor).** "30999–31024" spans `Hyperbolic` through `IsForm.law`. Cite 31004 (`Hyperbolic.real`) and 31023 (`IsForm.maass`) separately. "31107–24" for `R.forms` should be 31120–22 (`Rational`, `forms`), with 31107–12 for `IsMaassForm`.
* **F3 (§1), recommended.** Add the robustness sentence from §2(a): only `Congruence.IsMaassForm`, `AtLeast` and Mathlib carry meaning, and the intermediate definitions are proof-internal.
* **F4 (§1), recommended.** State which report snapshot was hashed. The live page is 15:40 UTC, ea1c6721…, and I confirmed it. The cached `campaign-z133/gln/status.html` is the 15:04 UTC snapshot a7ebcc…. Both say 6/8.
* **F5 (Interface/§3), minor.** Name the self-adjoint realisation (the Friedrichs extension from C_c^∞, i.e. the closure of the automorphic Laplacian). Note that restricting the cover operator to the χ-isotypic reducing subspace gives the downstairs operator, so eigenvalues correspond.

## 4. Recommended triage / STATUS delta

The triage is RECORD candidate input; it goes to STATUS only together with UNIFORM, after the gate. Proposed wording for the §1A candidate-input clause: "`constantterm/gln` (pinned 2e2c0bfd) `Results.ramanujan_selberg` was externally kernel-checked (6/8 passed, 2 with no verdict; unrefereed). Its last conjunct implies (SEL_m) for every m, level and nebentypus (z133 `notes/z133/SEL.md`, CONDITIONAL on GLN; cross-reviewed)." The density transition stays CONDITIONAL on GLN until the user decides how to treat unpublished machine-checked inputs.
