# Hostile cross-lab review — z133 SIGNATURE (Opus) of `d5079e0e6:notes/z133/SIGNATURE.md`

Reviewer: Claude Opus (side agent z133-rsignature). Author lab: Astra (GPT). Diff `64dabdfcc..d5079e0e6` = the note only
(53 lines); no scripts or data were added, so nothing to replay from the lane.

**Verdict: ACCEPT-WITH-FIXES.** The mathematics of §2 (auxiliary dyadic twist ⇒ Waldspurger Thm 1 applies, so (H2), the
L-anchor and (W-loc) are unnecessary on unit square classes) is correct as far as I can check, and matches the primary
statement. No CLAIMED proof of ES, no major flaw. Fixes are about wording, scope pinning and export guidance.

## 1. Primary source check (Waldspurger 1981, pp. 376–379)
Downloaded the PDF named in the note (`mktemp -d` scratch) and text-extracted pp. 376–379. Confirmed verbatim:
* (H2): "L'une des conditions suivantes est vérifiée : (a) la composante locale φ₀,₂ n'est pas supercuspidale ; (b) **le
  conducteur de χ₀ est divisible par 16** ; (c) M(φ₀) est divisible par 16." The note uses (b) for χ′₀ — correct.
* χ₀(n) = χ(n)(−1/n)^{(k−1)/2}; φν = newform with λ_p(φν) = ν(p)λ_p(φ) for almost all p (so "G" is the newform of the
  eigensystem; no naive-vs-primitive twist ambiguity); L(φ,s) has only a Γ factor, no conductor power ("no factor of the
  conductor" is right).
* Thm 1 (needs (H1),(H2)): ∃ A^{φ₀} on squarefree integers with A(t)² = L(φ₀χ₀⁻¹χ_t, ½)ε(χ₀⁻¹χ_t, ½), and for **every**
  N, S_{k/2}(N,χ,φ₀) = ⊕_{N(φ₀)|E|N} U(E,φ₀,A^{φ₀}). Local functions c_p are ℤ_p^{×2}-invariant; c_p = c_p⁰ (=1 for
  v_p ∈ {0,1}) in the general case p ≠ 2, p ∤ M(φ₀), p ∤ cond χ₀. Text after Thm 1: the Shimura lift level divides N/2.
* Prop 2 (Flicker): S(N,χ,φ₀) ≠ 0 for some N iff (H1). Cor 2 needs only (H1). Implicit: 4 | N, cond χ | N.
WALDS §2's transcription (W-P1, W-C2, W-T1) agrees with this.

## 2. Line-by-line on §2 (the substance)
* **η.** (ℤ/2^r)^× = {±1}×⟨5⟩, ⟨5⟩ of order 2^{r−2}; η even with η(5) of exact order 2^{r−2} has conductor 2^r; η² has
  η²(5) of order 2^{r−3} and conductor 2^{r−1} (needs r−1 ≥ 3). ✓
* **Twist level/nebentypus.** F′ = Σ η(n)a_n qⁿ ∈ S_{k/2}(NQ², ψη²). This is Shimura 1973 (Ann. Math. 97) Lemma 3.6;
  the note's sketch is the standard proof: [1,a/Q;0,1]γ = γ′[1,a′/Q;0,1], a′ ≡ ad² (Q); d′ = d − c a′/Q with
  c/Q divisible by NQ, so d′ ≡ d mod 8, mod N and mod every odd prime of c; ε_d and (c/d) unchanged; reindexing
  η̄(a) = η̄(a′)η²(d). ✓ (Recommend citing Shimura's lemma; the sketch alone is terse on signs/c<0.)
* **Hecke.** For ℓ ∤ NQ the three-term formula gives T′(ℓ²)F′ = η²(ℓ)(T(ℓ²)F)′ (checked each term: η(ℓ²n),
  ψη²(ℓ)η(n), ψ²η⁴(ℓ)η(n/ℓ²) = η²(ℓ)·ψ²(ℓ)η(n)). So the lift is φ⊗η² (Waldspurger's φν convention). ✓
* **Weight 3/2 unary part.** Σ ξ(m) m q^{sm²} has T(ℓ²)-eigenvalue ξ(ℓ)ℓ + ψ(ℓ)(−s/ℓ) = ξ(ℓ)(1+ℓ), modulus ℓ+1;
  F′ has eigenvalue of modulus ≤ 2√ℓ (weight-2 Ramanujan). Theta subspace and complement are Hecke-stable, so the
  theta projection of F′ is an eigenvector with an impossible eigenvalue, hence 0. ✓
* **(H1), (H2) for the new space.** F′ ≠ 0 ⇒ (H1) for φ′ by Prop 2. cond(ψ₀) 2-part ≤ 2^{v₂(N)} < 2^{r−1} = cond(η²),
  so the 2-conductor of ψ′₀ = ψ₀η² is exactly 2^{r−1} ≥ 16: (H2)(b). ✓
* **Compensation.** φ′⊗(ψ′₀)⁻¹ has eigenvalues η²(ℓ)λ_ℓ(φ)ψ₀⁻¹(ℓ)η⁻²(ℓ) a.e. = those of G; by multiplicity one the
  newforms coincide. Central character ψ²·ψ₀⁻² = 1 (χ₋₄² = 1). ✓
* **Constancy on C.** Level primes of NQ² = primes of N, so the class C is unchanged; c_p(t) constant on C for p | N
  (units, ℤ_p^{×2}-invariance; at 2 the class is t mod 8). For p ∤ N: e_p = 0, p ≠ 2, p ∤ cond χ′₀ and p ∤ M(φ′)
  (M(φ′) | NQ²/2), so p is in the general case and c_p = c_p⁰ = 1 at v_p(t) ≤ 1. ✓ (The note's parenthetical "the
  newform level divides the level of any nonempty summand there" is an obscure way of saying this; fix F3.)
* **Linearity / K / B.** Odd t only, a_t(F′) = η(t)a_t(F); a_t(F′) = K′(F′)A′(t)t^{(k−2)/4}; K(F) := K′(F′) linear;
  B = A′/η, |B|² = |L(½,G⊗χ_t)|·|ε| = |L| (primitive Dirichlet ε has modulus 1). F ↦ F′ is not injective (kills even
  indices) — irrelevant on odd C, and the "all F′ zero ⇒ K = 0" case is handled. ✓
* **Consequence (class of 1).** t ∈ ℚ_q^{×2} for q | N ⇒ t ≡ 1 (8), (t/q) = 1; t ≡ 1 (4) so χ_t has conductor t,
  coprime to cond G (whose primes divide N); IK 14.20 factor χ_t(−1)∏χ_t(q)^{v} = 1. Sign constant ⇒ ε(G) = −1 kills
  all of 𝒞₁ for every F, with no (W-loc). If K(F) ≠ 0 and a_1(F) = 0 then L(½,G) = 0 with sign +1 ⇒ even order ≥ 2. ✓
  This makes WALDS Remark W3 unconditional, and the W1′ dimension bound and W4(b)/(c) hold for every contributing φ.

No counterexample or gap found in §2. Plausible failure points stressed and cleared: naive vs primitive twisted L
(Waldspurger uses the newform of the eigensystem); 2-adic local functions after twisting (still ℤ₂^{×2}-invariant);
new level primes (none); conductor arithmetic of ψ₀η² (strict inequality makes it exact); unary-theta leakage (eigenvalue
modulus); non-injectivity of the twist (only even indices lost).

## 3. §1 (decoder) and screens
* Algebra hand-checked: f, k integral by (1); fk > (p+4eb²)/(4eb) > b so d > 0; ebd = (A+1)k/4 − eb² = (p+k)/4;
  1/(p·ebf) + 1/(p·edf) = k/(px) = 4/p − 1/x. ✓ KIT §1 mapping (G=e, u=b, T₀=p, gcd(b, x/e) = b, credit eb, debt 1,
  k ≡ 3 (4) automatic) ✓.
* F1 hand-checked: for n = m² in place of p, gcd(m,A) = 1 (A ≡ −1 mod 4eb), so (−e/A) = +1, while A ≡ −1 (4e) gives
  (e/A) = +1 (both e odd and e even cases), (−e/A) = −1. ✓ Wording is cryptic (fix F5).
* **Replay** (uv, ulimit −v 2 GB, < 45 s, one process): all Type II solutions of 4/p for the 86 primes p ≡ 1 (8),
  p ≤ 2600 (925 solutions) decode into (1) with an asserted check of (1) and kf = b+d (0 undecoded); every such p has one.
  p = 3361: both Type II solutions decode, (e,b,f,d,A) = (29,1,10,29,1159), (5,5,1,34,99). p = 409 decodes with b = 1;
  p = 2521 decodes only with b = 2 (consistent with the b = 1 miss). Supports "(1) allows full Type II" (EVIDENCE at this
  range; F4's misses at 409/2521/3361 are inherited, not re-certified here).
* F2 row: "no even normalized level e·gcd(b,d)² is forced" uses an undefined term; "the 4 decoder does not give 8 at 241
  or 131" is trivially true (the decoder only outputs 4/p). Neither is wrong; neither is a real F2 screen of §2, which
  makes no positive claim, so screens are only formally needed.

## 4. Scope: source vs note vs WALDS
Source (Thm 1) covers any odd k ≥ 3, any even χ, under (H1)+(H2). The note's (2) covers any odd k ≥ 3, any even ψ, any
class C of squarefree units, with no (H2) — strictly more than WALDS (k = 3, ψ quadratic, 𝒞₁(2N)), and consistent with
the source after twisting. Specialisation to WALDS: h = 1, ψ₀ = ψχ₋₄, G = G_φ ✓. The sign conclusion is only for the
class of 1 (sign constancy is proved only there); §0's "that whole local square class" should say so (fix F1). Note the
phase: W4(b)'s exact formula A_φ(t)² = L·ε(½, ψχ₋₄χ_t) is **not** what is proved; only |B|² = |L| with a different
ε-phase (from (ψ₀η²)⁻¹χ_t). Export must state W4(b) in the modulus form (fix F4). Label "PROVED rel. …, no GLN/GRH"
is appropriate; triage BARRIER-SCOPED (merge with WALDS) and STATUS delta none are right (STATUS does not quote (W-loc);
FRONTIER l. 726/733 do). Formally this is an upgrade CONDITIONAL → PROVED of WALDS Remark W3, so it goes via export.
Priority: the twist-to-get-(H2) trick is plausibly folklore; the note already disclaims priority.

## 5. Required fixes (by location)
* **F1 §0 Result**: replace "that whole local square class" by "the unit class 𝒞₁ of 1 (t ∈ ℚ_q^{×2} at every q | N)";
  for other unit classes only (2) is claimed.
* **F2 §0 Label**: add Shimura 1973 Lemma 3.6 (twist) as the citable source of the level/nebentypus step; "Deligne" is
  used only for weight-2 (k = 3) Ramanujan — say so.
* **F3 §2 proof, "Away from the level…"**: replace the parenthetical by the explicit reason (p ∤ N ⇒ p ≠ 2, e_p = 0,
  p ∤ cond χ′₀, p ∤ M(φ′) since M(φ′) | NQ²/2 ⇒ general case, c_p = c_p⁰ = 1 at v_p ≤ 1).
* **F4 export guidance (§2 Consequence or §0)**: list the master passages to rewrite at export — FRONTIER l. 726 "(or
  satisfying Waldspurger's (H2))" and l. 733 "needs (H2), else CONDITIONAL on (W-loc)"; W4(b) only with |A|² = |L|;
  `data/z59/walds/lit_verify.md` last paragraph and `Z60_SIGNED.md` §5 l. 323 hypothesis become automatic (pointer, not
  erratum).
* **F5 §1 table F1/F2 rows**: F1 — state "for an odd square n = m² in place of p, (1) has no solution: …"; F2 — define
  "normalized level" or drop it; say plainly that the decoder outputs only 4/p.
* Optional: say in §0 that §1 restates GEOM_LATTICE §§2–4 + the KIT mapping (no new claim), and set Review to this file.

## 6. Coverage and what was not checked
Checked: every displayed step of §2 by hand; primary statements of (H1), (H2), Thm 1, Prop 1–2, Cor 2 from the PDF text
layer (OCR quality moderate; the (H2) and Thm 1 lines were legible); §1 algebra, KIT mapping, F1 reciprocity by hand;
decoder replay as in §3. Not checked: Waldspurger's proofs (§§II–VIII, definition of U_p); Shimura's Lemma 3.6 text (from
memory); IK 14.20 (inherited from WALDS); GEOM_LATTICE §§2–4, HINGE §6; the ★/II₁ miss lists; whether the twist trick
appears in the literature; no Lean.
