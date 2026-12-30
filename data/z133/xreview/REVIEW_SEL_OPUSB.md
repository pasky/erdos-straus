# z133 SEL — independent hostile cross-lab review (Opus 5.5, reviewer B), 2026-12-30 UTC

Target: `notes/z133/SEL.md` at `9777c4cd0` (the only file in `64dabdfcc..9777c4cd0`; no scripts or data in the diff).
Scope requested: §§1–3 (projection, dictionary/cusps, scalar spectrum/residual), applicability to MN4 §2.2. **§4 not reviewed.**
Author: Astra (GPT). Reviewer: Claude Opus. No edits to the note or master files; this file only.

**Verdict: ACCEPT-WITH-FIXES.** I found no mathematical error in §§1–3. The fixes concern the label and how it is worded,
one dangling pointer, and three places where the exposition is too compressed. No CLAIMED proof of ES; nothing here is one.
**Triage: RECORD-candidate input** (a possible label upgrade of the conditional STATUS §1A lower-side row once
paired with the downstream uniformity audit). Not HEADLINE.

## 0. What I checked and how (coverage)

Scratch: `mktemp -d` → `/tmp/tmp.WILBbGhz3I` (≈2.5 MB of downloads, nothing committed from it). One process, `ulimit -v 2000000`, `timeout ≤90 s`.

| item | method | result |
|---|---|---|
| `Challenge.lean` at pin `2e2c0bfdd88e` (1.93 MB) | downloaded raw, SHA-256 | `7192667d…7e1d`, matches z132 GLN §1 and Sutherland's page |
| `comparator.json` | downloaded, SHA-256, line 7 | `ed38cb3f…b18e` ✓; line 7 = `"Results.ramanujan_selberg"` ✓ |
| Sutherland page | downloaded, SHA-256, read text | `ea1c6721…adf13` = note's hash (page unchanged since 15:40 UTC); "6 of 8 passed, 2 no verdict, nothing rejected" ✓ |
| comparator log | downloaded (1.8 KB) | "Lean default kernel accepts the solution", `exit=0 2026-12-30T13:01:48Z` ✓ |
| `Results/Main.lean` 120–135 | read | 6th conjunct supplied by `MainClauses.ArithmeticGeometry.Congruence.result.1` ✓ |
| Challenge 20454–59, 20488–90, 30821, 30904–31136, 37630–32 | read line by line | all locators in §1 correct (see §1 below) |
| Mathlib `d13f23b7` = GLN manifest rev | manifest read | ✓; `lean-toolchain` = v4.34.1 ✓ |
| Mathlib `Laplacian.lean` 130–145, 225–240; `CongruenceSubgroups.lean` 75–102; `FunctionsBoundedAtInfty.lean` 28–44 | read | Laplacian = canonical-tensor second derivative, `(1,1)+(I,I)` on ℂ ✓; `Gamma0` = `{g | (g 1 0 : ZMod N)=0}` ✓; `atImInfty = comap im atTop` (uniform in x) ✓ |
| Lean v4.34.1 `Init/Notation.lean` 285–295 | read | `^` is `infixr:80`, prefix `-` is 75 ⇒ `-(y:ℂ)^2*Δ` = `−y²Δ` ✓ (lines 291, 293 as cited) |
| Müller arXiv 0710.2319v1 §3 pp. 11–14 | pdftotext | Prop. 3.1 (Roelcke) and residual-space paragraph p. 14 say what the note says ✓ |
| §3 lattice count | script (below) | main term `(π/K²)∑_{(b,K)=1}μ(b)/b²`, independent of v ✓ |
| §2 widths / ξ / MN4 singularity | hand + script | ✓ |

**Not checked:** no Lean build or replay (neither the export nor a narrow projection lemma); MoebiusAction/ZMod/DirichletCharacter/
MulChar/intervalIntegral Mathlib line locators (only the four files above); Drappeau §4.1.1, Young, Humphries, DFI locators;
the sorry-inventory of `Challenge.lean` beyond the Congruence namespace (see §1.4); MN4 §§3–5, TTL, HN, the density paper beyond
§9's definition; §4 of the note entirely; correctness of anything in GLN other than the formal statement of the clause used.

## 1. §1 — the projection (substance: correct)

1. `ramanujan_selberg` (37630–32) is a 6-fold conjunction; `.2.2.2.2.2` is `Congruence.SelbergBoundClassicalForms` ✓.
   Its definition (31131–32) is `(∀ F [NumberField F], (∀ n>0, Selberg F n) ∧ Hyperbolic F ∧ Hecke F ∧ …) ∧ ∀ N>0, Rational N`.
   So `(S.1 ℚ).2.1 : Hyperbolic ℚ` and `S.2 M hM : Rational M` ✓. No local-Langlands hypothesis on this conjunct ✓.
2. `Rational.forms 0 χ μ f` (31120–24): `.1 : C.IsMaassForm 0 χ μ f ↔ IsForm (span{N}) (onIdeals χ) (fun _=>0) (fun _=>μ) (family f)`,
   `.2.1 : family f = 0 ↔ f = 0` ✓. (The note writes "by `P.2.1.mp`, the family is nonzero if f is" — this is the
   contrapositive of `.mp`; harmless.) `IsForm.maass 𝔞 : IsMaass k μ (family f 𝔞)` (31033) ✓.
3. `Hyperbolic.real` (31009–11): `IsMaass k μ f → (f≠0 → AtLeast (1/4) (μ w.1) ∨ ∃ l:ℤ, 2≤l ∧ l≤|k w| ∧ …)`. With `k≡0`
   the second disjunct is empty ✓. `AtLeast x c := c.im = 0 ∧ x ≤ c.re` (30937) ✓. `RealPlace` (30821) ✓.
4. **Statement fidelity.** The chain uses `family`, `IsForm`, `IsMaass`, `slash`, … only as intermediates appearing in two
   *proved* clauses (`Rational`, `Hyperbolic`), so their meaning is irrelevant to soundness. Fidelity rests only on
   `C.IsMaassForm` (31107–12) / `Classical2.IsMaassForm` (20454–59) and `AtLeast`. I read both predicates: smooth on the
   open half-plane; `−y²Δf (+ i k y ∂ₓf) = μ f` with μ:ℂ **arbitrary** (good: not the `IsForm (.maass t)` route at
   20488–90, which hard-codes `1/4+t²`, t real — the note's warning is correct and important); `f(γz)=χ(γ₁₁)·phase^k·f(z)` on
   `Gamma0 N`; polynomial growth after every γ∈SL₂(ℤ) along `atImInfty`; `∫₀^N f(γ(x+z))dx = 0` for **every** γ and every z.
   At k=0 the two predicates coincide literally (phase⁰=1, k-term vanishes), so `R.zero` is not even needed.
   No `sorry` occurs in lines 30891–31139. Per Sutherland's page, comparator requires every constant used by the
   challenge statements to be *identical* in the solution and lists the 3,858 `sorry` placeholders as theorems/`_proof_N`
   to be proved; the 76 `instance … := sorry` lines I listed are Prop-valued classes (NumberField, Fact, IsLocalization, …).
   I did not exhaustively classify them, but none touches ℍ, SL₂(ℤ), `Laplacian`, measures on ℝ or Dirichlet characters.
5. Provenance claims in §1 are accurate. Omission (minor): the page also reports that the con-leche/con-ron **bundled with
   v4.36.0** declined the export (unsupported inductive kind; "not a rejection"), and comparator ran under a v4.36.0
   toolchain on a v4.34.1-format export. Neither changes the verdict, but §1 lists checks exhaustively and should say so.

**Hostile framing point (required, see F1).** Because the Lean predicate quantifies over every N>0 and every χ mod N, and
`L²(Γ₁(N)\ℍ)=⊕_χ L²(Γ₀(N)\ℍ,χ)`, and `Γ(N)` is conjugate into `Γ₁(N²)`, the clause *is* Selberg's eigenvalue conjecture for
every congruence subgroup of SL₂(ℤ) (cuspidal part). That is a famous open problem. The kernel checks make a formal-level
error very unlikely, and the fidelity of this clause now checks out at the statement level. Still, the whole note is
exactly as strong as the GLN artifact, which is unrefereed. The note never says this in one plain sentence, and it should.

## 2. §2 — dictionary and cusps (substance: correct)

* Sign/normalization: verified as above; −y²·(∂ₓ²+∂ᵧ²) is the positive Laplacian, eigenvalue λ=μ, no factor 4 ✓.
* `χ(γ 1 1)` = χ(d mod M); d is a unit mod M on Γ₀(M); `changeLevel` along q|M gives χ(d mod q) ✓. Surjectivity of
  Γ₀(M)→(ℤ/M)ˣ (c=M, ad−bM=1) ⇒ constants are χ-automorphic iff χ principal ✓. Odd χ: −I∈Γ₀(M) kills f ✓.
* Conjugation identity `γT^jγ⁻¹=[1−acj, a²j; −c²j, 1+acj]` re-derived by hand ✓. Minimal width `w=M/gcd(M,c²)` ✓
  (minimality asserted by brute force for every M=mdq² in the sweep below, all c mod M; infinity: c=0 ⇒ w=1 ✓). `j↦1+acj` is a homomorphism into (ℤ/M)ˣ on multiples of w
  because `(acw)²=a²(c²w)w≡0 (M)` — the note asserts `ξ^{M/w}=1` via `γT^Mγ⁻¹∈Γ(M)`, which is also correct.
* Irregular cusps: geometric-sum cancellation over M/w translates ✓. Singular cusps: zero w-period ⇒ zero M-period ✓.
  Every starting point: the predicate is `∀ z`, and periodicity handles it ✓.
* Example M=q=9, γ=[1,0;3,1]: w=1, ξ=χ(4); 4 has order 3 in (ℤ/9)ˣ and generates (ℤ/9)ˣ/±1, so both cubic (even)
  characters have χ(4)≠1 ✓ (script: `cusp_data(9,3,1)=(1,4)`).
* MN4 simplification `q²|M ⇒ q|cw ⇒ ξ=1`: v_p(q)≤v_p(c)+v_p(w)/2 ✓; brute-force over q∈{3,5,15}, md≤5, all c mod M,
  a≤30: 0 violations ✓.
* Growth: L²-to-pointwise on a unit hyperbolic ball in the cusp, O(1+y/K) period strips ⇒ `|F|≪(1+y)^{1/2}` uniformly in x
  for large y ✓; this is exactly what `atImInfty` needs ✓. Smoothness/pointwise automorphy by elliptic regularity ✓.
  (If `∞` had meant analyticity it would still hold: eigenfunctions of Δ are real-analytic.)

## 3. §3 — residual and continuous spectrum, principal cover, inflation (substance: correct)

* **Principal cover.** H = image of Γ(K), K=3M. Choosing 3M (instead of z132's "Γ(M)") is right: it handles M=1,2, where
  Γ(M) contains −I or torsion. Torsion-freeness: `tr(I+KB)=2−K²det B ≡ 2 (mod 9)`; finite-order traces are −2,−1,0,1,2 and
  only 2 (identity) survives ✓. Unique lift ≡I since K≥3 ✓. Widths all K: `γT^jγ⁻¹≡I (K)` iff K|j using gcd(a,c)=1 ✓.
* **Eisenstein series.** Coset parametrisation by primitive bottom rows u≡v (mod K): two SL₂(ℤ/K) matrices with the same
  bottom row differ by a left upper-unipotent (I re-derived: `AB⁻¹` has bottom row (0,1), det 1 ⇒ `[1,t;0,1]`) ✓. No ±
  duplication (2v≢0 mod K) ✓. `K^{−s}` from `σ_α=γ·diag(√K,1/√K)` ✓. Ellipse `Q_z≤X` has area πX (det of the form = 1) ✓.
* **Count.** Möbius over b: b with (b,K)>1 contributes nothing since v is primitive mod each p|K ✓. Error
  `Σ_{b≪√X}(√X/b+1) = O(√X log X)`, tail `O(√X)` ✓. Numerical replay (z=0.3+1.7i, K∈{6,9,12}, six classes v each, X=10⁵):
  ratios to `(π/K²)∏_{p∤K}(1−p⁻²)·X` lie in [0.993,1.0014], uniform in v ✓. Partial summation ⇒ continuation to Re s>1/2 with
  a single simple pole at s=1, residue constant in z ✓. A pole of E_α at s₀∈(1/2,1) with nonzero residue function would
  be visible at some fixed z, so none exist; the argument correctly avoids the scattering determinant ✓.
  This is a clean, self-contained replacement for the Huxley/Iwaniec citation that z132 had not checked. Good.
* **Inflation / reducing subspace.** The χ-isotypic subspace for the finite deck group PΓ₀(M)/H is reducing for the
  self-adjoint Δ_H, and equals L²(Γ₀(M)\ℍ,χ) up to the index factor ✓. Continuous spectrum ⊂[1/4,∞) and absolutely
  continuous, so it has no eigenvectors ✓. Zero space = constants ⇒ principal χ only ✓.
* **Compression gaps (exposition, not errors) — F3:**
  (a) "An eigenvector in (0,1/4) would therefore be cuspidal upstairs" silently uses: eigenvector ⇒ in L²_pp = L²_cus ⊕ L²_res
  (Müller p. 14), L²_res = ℂ·1 has eigenvalue 0 ≠ λ, and L²_res is Δ-invariant ⇒ eigenvector ∈ L²_cus. One sentence.
  (b) Müller defines L²_cus by vanishing of width-normalised constant terms at the *representative* cusps for *almost all*
  y. The predicate needs every γ∈SL₂(ℤ), every y, every start x. Fill: continuity in y; `γ∞=hγ_k∞ ⇒ γ=±hγ_kT^j`;
  `∫₀^K = 3∫₀^M` by Γ(M)-periodicity with χ trivial there. (§2 makes the analogous remark downstairs, §3 does not.)
  (c) `[Γ:H]`: Γ is Γ₀(M) in the Interface but §3 says "normal of finite index in Γ" (true also for SL₂(ℤ)). Write `[PΓ₀(M):H]`.
* Interface claim "spectrum ⊂{0}∪[1/4,∞), equality at 1/4 allowed" ✓; below 1/4 the spectrum is discrete, so "no eigenvalue
  in (0,1/4)" and the spectral inclusion are equivalent ✓.

## 4. Applicability to MN4 §2.2 and the density paper §9 (correct)

(SEL_m) needs, for M=mdq² with q squarefree and (q,2md)=1, d≥1 and m≥4: no eigenvalue in (0,1/4) on `L²(Γ₀(M)\ℍ,χ)` for
every even χ mod q, including q=1. The Interface covers every q|M and every even χ mod q, with no squarefree or
coprimality hypothesis, so it covers this. The group MN4 actually uses is
`G_{M,q}=⊕_{χ even mod q}` of these χ-spaces (MN4 l. 131–133), and `G_{M,q}⊇Γ₁(M)` anyway. The z-side group
`Γ⁰(t)∩Γ(q)` is conjugate (by S, Γ(q) normal) to `Γ₀(t)∩Γ(q)` and, after `u=w/q`, to `±G_{M,q}`, so its spectrum is the
same. The residual spectrum of G_{M,q} is also covered, since the Interface excludes **every** eigenvalue in (0,1/4), not just
cuspidal ones. The DI/Drappeau large-sieve constants are untouched; only the exceptional factor disappears.
Not checked: the downstream use (TTL Steps 0–7, m-uniformity, R117/R120). The note correctly scopes this out.

## 5. Form, labels, scope

* **F1 (required) — §0 Label line.** It currently reads "PROVED rel. that external Lean-checked input (unrefereed), …;
  source and verification report in §1: Assessment." The trailing ": Assessment" is ungrammatical and ambiguous: is the
  label PROVED, or Assessment? AGENTS §3 reserves "PROVED rel." for *named published* theorems. There is a precedent for
  "rel. Lean-checked" external input (STATUS l. 198, openai/math 386). Either use that form with the exact object, e.g.
  *"PROVED rel. the pinned GLN clause `Results.ramanujan_selberg.2.2.2.2.2` (unrefereed; kernel-checked by third parties,
  statement fidelity of this clause checked here) and the Roelcke–Selberg spectral theorem"*, or use CONDITIONAL on that
  clause. Add one sentence saying that the clause is Selberg's eigenvalue conjecture for all congruence subgroups of
  SL₂(ℤ), so that no reader of STATUS takes "PROVED" to mean the community considers Selberg settled. Keep the §3
  residual-pole lemma as PROVED (classical, no GLN).
* **F2 (required) — §0 Triage** "paired with UNIFORM": no `notes/z133/UNIFORM.md` exists at `9777c4cd0`. Give the
  planned path or remove the reference.
* **F3 (required, small) —** the three §3 compression gaps (a)–(c) above.
* **F4 (minor) — §1** should mention the declined v4.36.0-bundled con-leche/con-ron runs and the comparator toolchain
  version, for completeness of the "six passes" list.
* **F5 (recommended before any STATUS promotion, not for note acceptance)** — a narrow Lean projection
  `SelbergBoundClassicalForms → ∀ M>0 χ μ f, IsMaassForm 0 χ μ f → f≠0 → AtLeast (1/4) μ` against `Challenge.lean` alone
  (as a hypothesis, with no need for the solution export). It is ~10 lines given an elaborated Challenge and would turn §1
  from "paper projection" into a checked one. The paper derivation is correct, so this guards only against
  elaboration surprises (implicit arguments, coercions).
* Scope statement is accurate. "No fixed-prime result" ✓. Nothing in §§1–3 bears on ES pointwise, odd squares, 8/131-type
  screens, or B2; FRONTIER §4 screens not engaged.
* Master-file staleness, not the note's fault: STATUS l. 65 still says "External Lean checks in progress at snapshot". At
  the next export, after F1, it should say 6/8 passed, 2 no verdict, nothing rejected (page 15:40 UTC, hash above).

## 6. Debate: strongest objections I tried and why they fail

1. *"The GLN predicate is only for cusp forms, so residual exceptional eigenvalues slip through."* Handled by §3's
   independent pole exclusion on Γ(3M). Correct.
2. *"The cuspidality predicate integrates over [0,N], which is not the cusp width; for irregular cusps a genuine cusp
   form might fail it, making the GLN hypothesis unsatisfiable for some forms (vacuity)."* Fails: the geometric-sum argument
   shows every L² cusp form satisfies it at every γ and start point. Conversely, the predicate implies cuspidality at
   singular cusps, so the predicate class *equals* the classical cuspidal class.
3. *"Eigenvalue parametrisation hides t∈ℝ, so exceptional μ are excluded by fiat."* This applies to `IsForm (.maass t)`, not
   to `IsMaassForm χ μ f` with μ:ℂ, which is the route used. Correct and explicitly flagged in the note.
4. *"Sign of the Laplacian / precedence."* `-x^2` parses as `-(x^2)` (verified in Notation.lean). Even the reverse would have
   made the kernel-checked theorem false for existing Maass forms, which is a consistency sanity check.
5. *"Level-dependent constants."* The input is an exclusion, so none arise ✓.
6. *"Data placeholders in the challenge could redefine notation."* Comparator demands identical constants. There are no
   `sorry`s in the Congruence namespace, and the sampled instance placeholders are Prop-valued. Residual risk is low and is
   recorded under "Not checked".

## 7. Replay script (inline, scratch only)

`chk.py` in the scratch dir: primitive-vector count in residue classes mod K inside `|cz+d|²/y≤X` vs
`(π/K²)∏_{p∤K}(1−p⁻²)X` (K=6,9,12; X=2·10⁴,10⁵); minimal cusp width and ξ; `q²|M ⇒ ξ≡1` sweep (q∈{3,5,15}, md≤5,
a≤30). Output: ratios 0.978–1.005 at 2·10⁴, 0.993–1.0014 at 10⁵, uniform in v; `(w,1+acw)=(1,4)` for M=9, γ=[1,0;3,1];
0 violations. Under 90 s, <2 GB.
