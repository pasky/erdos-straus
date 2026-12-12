# Hostile cross-lab review of `notes/z93/GLUE.md` (R1a)

**Reviewer:** Claude Opus (author lane is the other lab). **Assigned range:** `5ac2b3180..ea7e1744f`. It has two commits,
`dfac4c62a` (§§1–2, first §3 proposition, §4) and `ea7e1744f` ("opposite pair" paragraph via CRT). I read the file with
`git show ea7e1744f:notes/z93/GLUE.md` and reviewed no uncommitted state. **Date:** 2026-12-12 UTC.
**Read for context:** `ZAREMBA_TRANSFER.md` §§1–6, `notes/z86/WILD.md` §§2–3 (and the §0 header), FRONTIER §M1/Zaremba
paragraph (around line 600), Zhang arXiv:2605.02518v2 pp. 11–12, and Shkredov arXiv:2603.14116v2: Assumption 22 (p. 16),
the start of Lemma 32 and its proof (pp. 24–25), Prop. 35 with the first page of its proof (pp. 29–30), §5.4 (pp. 34–35)
and the Appendix opening (p. 38). All of these came from `sources/z53_lit/*.pdf` via `pdftotext -layout`.

**Overall verdict: ACCEPT. The mathematics is correct as scoped (PROVED rel. Tao's noncommutative BSG, Helfgott's product
theorem and Frobenius' dimension bound). I found no error that would change a stated result.** Wording fixes W1–W3 below
are recommended. W2 should go in before anything from §2 is quoted outside the note. Triage NULL / STATUS delta none is
acceptable. One optional FRONTIER/erratum item (O1) is suggested. **No ES claim; no CLAIMED event; no ALERT.**

## 1. §1 Twisted boxes (1) and the operator bound (2): VERIFIED

**(2) ‖ρ(μ)‖ ≤ p^(−c₀(s)) in every unitary rep without invariants.** I checked each step.
* *Nonconcentration.* U_jSU_k = [[j, jk−1],[1,k]], so (j,k) ↦ g is injective. If two k occur for the same j, then
  U_{k'−k} ∈ L, so L ⊇ upper unipotent group (prime field). A second j then puts S⁻¹U_{j'−j}S, a nontrivial lower
  unipotent, in L, so L = G. Hence a left coset has mass ≤ 1/H (the note says 2/H, which is harmless). Right cosets are
  left cosets of conjugates. Under convolution, (μ*ν)(gL) ≤ sup ν(coset). ✓
* *Flattening derivation.* B = {P²/K⁴ ≤ π ≤ K²P²}. Light part ‖·‖₂ ≤ P/K², heavy part ‖·‖₁ ≤ 1/K². I expanded
  π*π − π_B*π_B = π_r*π + π_B*π_r and bounded the four Young terms. Each is ≤ P/K², giving 4P/K² as stated.
  The pointwise bound π_B*π_B ≤ K⁴P⁴·1_B*1_B gives E(B) ≥ K^(−10)P^(−6)/4. |B| ≤ K⁴/P² gives ≥ K^(−22)|B|³.
  E(B) ≤ |B|³ gives |B| ≫ K^(−10/3)P^(−2), so π(gD) ≥ (P²/K⁴)·K^(−O(1))|B| ≫ K^(−O(1)). ✓
* *BSG → Helfgott.* For K = p^δ, gD has mass p^(−O(δ)) > 2/H = 2p^(−s/2), so ⟨D⟩ = G. The singleton bound gives
  |D| ≫ HK^(−O(1)). Use the Helfgott alternative in the form "generating, |D³| ≤ K^{O(1)}|D| ⇒ |D| ≤ K^{O(1)} or
  |D| ≥ K^(−O(1))|G|". The first branch contradicts the singleton bound for small δ. The second contradicts
  |D| ≪ K^{O(1)}|B| ≤ K^{O(1)}p^(5/2) when ‖π‖₂ ≥ p^(−5/4). So squaring loses a factor p^(−δ) while above p^(−5/4): at most
  ⌈5/(4δ)⌉ squarings, a number depending only on s. ✓
* *Plancherel / quasirandomness.* Σ_ρ d_ρ‖ρ(π)‖²_HS = |G|‖π‖₂² and d_ρ ≥ (p−1)/2 give ‖ρ(π)‖ ≪ (p³·p^(−5/2)/p)^(1/2)
  = p^(−1/4). This matches "≪ p·p^(−5/4)" in the note. Then ‖ρ(μ)‖^(2m) = ‖ρ(ν^(*m))‖ by positivity. ✓
* *Uniformity.* c₀ depends on s only, through δ(s, η_Helfgott, BSG exponents). It is uniform in p. ✓

**Twisted model.** χ-homogeneous functions on F_p²∖0 (counting norm on the p+1 representatives) form a unitary G-space.
It has no invariants because SL₂ is transitive on nonzero vectors and χ is nontrivial. I recomputed the pairing with
ρ(g)F = F(g⁻¹·):
(ρ(S)F)(b,1) = F(1,−b) = χ(−b)F(−1/b,1), and ⟨ρ(S)1_A, 1_{−B}⟩ = Σ_{c∈B, c⁻¹∈A} χ(c). ✓ With the other convention there
is a global χ(−1) factor. That does not matter, because the twisted pairing is pure error and each sign gets half the main
term.

The smoothing claims also hold. Translations act on (a,1) without a sign, and ‖ρ(U_k)1_A − 1_A‖₂ ≤ (2H·#intervals)^(1/2)
≤ (2H|A|/p^s)^(1/2). This gives O(p^(−s/4)√(|A||B|)). The difference between 1/(p+1) and 1/(p−1) is O(1), which is
absorbed. ✓

**Hidden character-sum input: none.** The only χ-input is "χ nontrivial ⇒ no invariant vector". There is no Burgess,
Pólya–Vinogradov or Weil step, and no per-interval statement. I checked the note's claim that (1) says nothing about a
single short interval. With A a single interval of length p^s and B = [1,p−1], the error p^(−c)√(p^(1+s)) beats the main
term p^s unless c > (1−s)/2. ✓ The input is T1-compatible: at q = m² the Jacobi twist is trivial on units, so there is no
no-invariant twist, as the note's F1 screen says.

**Comparison with `ZAREMBA_TRANSFER.md` §4.** Item 1 (the window conflict) excluded only *per-interval* inputs and
explicitly left averaged inputs open (R276 D7). (1) is such an averaged input. Item 2 said the missing ingredient must
"control χ on A∩B⁻¹ itself … not addressed in either preprint" and called it a "Burgess/Weil-type" cancellation. (1)
supplies exactly this aggregate χ-control, from expansion in a *twisted* representation, with no Burgess/Weil. See O1.
Novelty against the outside literature was **not** checked: a spectral gap in the quadratic principal series is standard
Bourgain–Gamburd material, and the note claims no priority.

## 2. §2 Critical-window counterpressure: VERIFIED (mathematics); wording W2

* *|A| ≥ p^(1−d).* The digit ≥ M+1 subcylinder has relative length (q_n+q_{n−1})/((M+1)q_n+q_{n−1}) ≤ 2/(M+1), over
  O(log p) steps. Component lengths are ≍_M p^η. ✓
* *Ends outside the window are bounded by M+2.* The left end is bounded by stopping. On the right, |y| < T and
  a⁻¹y ≡ ±x. The best-approximation bound y‖yα‖ ≥ 1/(c_k+2) ≥ 1/(M+2) (k ≤ n since y < T ≤ q_n) and c ≤ p/(x|y|)
  give c ≤ M+2. ✓ (Replayed; see §5.)
* *Ubiquity of power-large even-index digits.* I checked each step:
  * Dirichlet with D = p^((1−σ)/2−α/2), Q = p^((1−σ)/2+α). The v<D cover has measure O(D/Q + D²p^(σ−1)) = O(p^(−α)),
    which is negligible against p^(−d) chunks' worth because d < α/2.
  * For v ≥ D, p/(DQ) = p^(σ−α/2) = o(p^σ).
  * The window [p/(8Q²p^α), p/(4Q²p^α)] has length ≍ p^(σ−3α) ≥ p^(σ/2) (α < σ/10). There,
    |a/p − u/v| ≤ 1/(4Q²p^α) < 1/(2v²) (Legendre).
  * The complete quotient is ≥ 4Q²p^α/v² − 1 ≥ 4p^α − 1.
  * u/v above a/p ⇔ odd convergent index ⇒ the next digit has even index.
  * T < D because σ + α < η, and Q < p/T. Also D > (M+1)T, so u/v is a later convergent than the stopping one, which is
    consistent with a lying in the cylinder.
  * The contradiction: (1) with s = σ/2 gives main term ≥ p^(1−2d−3α) against error p^(1−c). This works because
    2d + 3α < 4α < c(σ/2). ✓
* *Parameter match with the preprints (checked in the PDFs).* Zhang §4 p. 11 has t < q^(1/2−ε₀), t²N ≍ q, H = N^(9/20),
  intervals λ + [0, N^(1/10)] and N* = N^(1/100). So tH = √q·N^(−1/20), p^η = N^(1/10) ⇒ η = 2ε₀/10, and
  p^σ = N^(1/100) ⇒ σ = 2ε₀/100. The note is correct. Shkredov Assumption 22 uses subintervals of length N^(1/100), and
  (120) gives |I| ≍ N/(δ⁶⁰M̃H²) = N^(1/10)/(δ⁶⁰M̃). This is consistent.

  **Caveat.** GLUE needs M ≥ M₀(σ,η), where M₀ is governed by the gap c(σ/2) at support exponent ε₀/100. This is
  presumably far larger than the preprints' explicit M (Shk (158): 2^(2000)). The stress test therefore applies to the
  preprints' mechanism at *some* fixed large M, not to their stated constants. The note says "for M sufficiently large";
  W2 asks for this caveat to be made explicit.
* *Characterisation of the sources.*
  * **Zhang** pp. 11–12: the text is "if all such I₁ contains a critical denominator, it is then possible to find a,b,c
    ∈ I well separated … [contradiction]". The note correctly calls this an *outline*, not a theorem statement.
  * **Shkredov** Prop. 35 (p. 29): the text is "Either I does not satisfy δ-Assumption, or there is an
    a ∈ I∩Z_M⁻¹(t) such that for some q(a) ∈ [√(qN)/H, √(qN)] one has [a digit] ≥ M*". The proof begins "for all
    a ∈ I∩Z_M⁻¹(t) we have a ∈ Z_{M*}⁻¹(√(qN)/H)". The note's paraphrase ("the other alternative concerns some a in I
    with a⁻¹∈Z_M(t), not necessarily a⁻¹∈Z_{M*}(tH)") is accurate.
  * The note states it uses no critical-window assertion from either preprint. That is true: §§1–3 use none.

**What §2 actually implies (stronger than the note says; this is W2).** §2 holds for **both** signs ("also with +1"), so it
is not specific to ZQ. It shows the following. For A = Z_M(t)∩Z_M(tH), restricting the points of Assumption 22 further to
I∩A⁻¹ (so a fortiori to I∩Z_M⁻¹(t)), δ-Assumption holds with δ = 1−o(1) on all but o(1) of the components. The relevant
critical denominators are Type I and M̃-critical for any constant M̃, and M ≥ M₀ as above. Consequences:
* A valid critical-window step cannot derive its contradiction from bad points in most chunks alone, with or without a
  sign restriction. It must use the universal hypothesis ("all a ∈ I∩Z_M⁻¹(t) …"), or land in Prop. 35's second branch.
* Shkredov §5.4 (p. 35) reads: "if a ∈ Z*∩Z*⁻¹ then x(a) ≤ … < √(qN)/H. By Proposition 35 … subintervals … cannot
  satisfy δ-Assumption". The note's sentence "Selecting a subset with the latter condition does not logically remove
  that alternative" is in effect a comment on this step, though the note does not cite §5.4.
* My own bounded reading of the Prop. 35 proof (pp. 29–30) and Lemma 32 (pp. 24–25) did not locate where the universal
  hypothesis is used beyond the selected a (the selected a's digits beyond √(qN)/H, Lemma 32's hypothesis). On a literal
  reading, therefore, §2 is in **tension** with a restricted-points version of Prop. 35.
* I did **not** resolve whether this is a gap in Shkredov's §5.4 counting argument, a misreading on my part, or a
  parameter mismatch. The Appendix single-a prime case uses a different, universal hypothesis on A∩A⁻¹.

This is not a refutation of either preprint's theorem, and must not be propagated as one without a dedicated audit of Shk
Lemmas 25–35, §5.4 and the Appendix. GLUE itself depends on none of it.

## 3. §3 Cantor construction and one-wing propositions: VERIFIED

* *Cantor intervals.*
  * Centres a/(mv) with m v² ≤ R^n/4 are ≥ 4R^(−n) apart, since m v v′ ≤ R^n/4 by AM–GM in the form
    mvv′ ≤ √(mv²·mv′²).
  * The radius 1/(R³mv²) is < 4R^(−n−2).
  * A parent (length R^(−n)) therefore meets at most one forbidden interval per m, and that interval kills at most 2
    children (R > 8). So at most 4 children are lost per parent. ✓
  * Coverage: the dyadic-in-R ranges tile mv² ∈ (1/4, R^(n_f)/4] ⊇ [1, qT²], so all v ≤ T for both m = 1 and m = q are
    covered. The convergent inequality gives digits < R³. The {qx} version follows by translating integer numerators. ✓
  * Measure (1−4/R)^(n+1) ≥ r^(−δ/2) and component length ≍ r^η/(R²q) ≥ r^(η/3) for q ≤ r^(η/2). ✓
  * No bound on q is assumed. ✓
* *First proposition (fixed r).*
  * z = −u/p is a bijection on units. X = u gives Y′ = z⁻¹ = qw, so the pair is (z, qw); X = qu gives (qz, w). ✓
  * The map z ↦ 1/(qz) equals S∘diag(−q,1). Conjugating gives U_jSU_{−qk}D. The coset proof is unchanged, since
    U_{−q(k′−k)} ≠ I. D is a fixed permutation preserving constants and norms. ✓
  * Words: X ≤ qr, Y = r, p > (qr)³, so b ≥ q²r is uniquely the largest letter, and the words are distinct. Each X comes
    from at most two u. The count is r^(1−2δ)/2 ≥ r^(1−d). ✓
  * Exactly one of X = u or X = qu is negative because χ(q) = −1. ✓
* *Opposite pair (`ea7e1744f`).*
  * The class t mod q fixes b ≡ t′ mod q. I re-derived k ≡ −t′/q + q^(−2)/(j+t/q) (mod u) by hand.
  * The j- and k-sets are unions of intervals of length ≍ u^η/q ≥ u^(η/2) and total size ≥ u^(1−δ).
  * The pole is the non-unit; cyclic intervals are fine.
  * Dilation by q transfers the prefix of a/(qu) to {a/u}. The §2 best-approximation argument does not need a prime
    modulus (only a unit a). ✓
  * The claim "uses no composite-modulus expansion" is correct: the count is per t at prime modulus u.
* *Scope.* "Not a two-wing bound" and "Where the joint step is missing" are accurate. For the record: the bounded digits
  are outside the window [T, X/T] only, so the controlled wing can still have length up to ~X^η. No λ bound follows, and
  none is claimed (§0: "not a new upper bound on λ").

**Comparison with z86 `WILD.md`.** GLUE §3 neither supersedes nor duplicates WILD §3.2. WILD controls the X-wing length
for all but O(U/R) of Y at separated moduli (ABH-type typical bound, log U log₂ U). GLUE gives Zaremba-type bounded digits
outside a power window on a power-sparse set, uniformly in p and in q ≤ r^(η/2). Neither gives both wings on one pair. The
§4 screens' distinction ("(1) has a power loss, not an ABH exception estimate") is correct. The note does not touch WILD's
λ records.

## 4. Required / recommended changes

* **W1 (recommended).** §0 *Result* mentions only §§1–2. Add the §3 one-wing propositions, and change the Label to "PROVED
  rel. Tao's noncommutative BSG, Helfgott's product theorem (SL₂(F_p)) and Frobenius' bound". The proof also uses
  quasirandomness.
* **W2 (recommended; required before any quotation of §2 outside the note).**
  * State that §2 holds for both signs and that it shows Assumption 22 (even restricted to I∩A⁻¹) to hold on almost all
    components for M ≥ M₀(ε₀) ≫ the preprints' explicit M.
  * Cite Shk §5.4 p. 35 for the "subset" remark.
  * Add an explicit disclaimer: "no claim that either preprint's theorem or proof fails; the tension with a
    restricted-points reading of Prop. 35 is unaudited."
* **W3 (optional).**
  * "≤2/H" can be sharpened to ≤1/H.
  * In §2, "all but o(1)" should say "all but a proportion o(1) of the chunks".
  * In §3, say that "bounded" means bounded by R³+2 with R = R(η,δ).

## 5. Independent replay (bounded, scratch under /tmp; not committed per instructions)

* **(a) §1/§2 at p = 200003 (M = 6) and p = 1000003 (M = 4), η = 1/2, T = p^(1/4).** Full enumeration of A (bounded
  prefix through T):
  * p = 200003: |A∩A⁻¹| = 27978 vs |A|²/p = 27988, split 13984 negative / 13994 positive.
  * p = 1000003: 32858 vs 32483, split 16450 / 16408.
  * The deterministic claim (every digit with preceding denominator outside [T, p/T] is ≤ M+2) had **0 violations**
    (maximum digit 7 and 5 respectively).
* **(b) §3 Cantor construction with r = 100003, q = 7, R = 12, η = 1/2.** Exact rationals.
  * At most 2 children were lost per parent per step. The measure kept was 0.945.
  * Over all 94522 integer points z/r, the worst digit of z/r and {qz/r} with preceding denominator ≤ T was 1612 < R³ =
    1728. ✓
  * My first scratch version reported 2499 > R³. That was a bug in *my* overlap search (it checked only the last 3
    forbidden intervals by left endpoint). After the fix, there is no violation.
* The asymptotic exponents (c(s), α ≪ σ) are not observable at these sizes. The replay checks only the deterministic
  digit lemmas and the sign balance.

## 6. Not checked

* Outside literature, novelty and priority.
* The exact theorem numbers in Tao's BSG paper and Helfgott 2008; I used their standard published forms.
* The full proofs of Shk Lemmas 25–34 and Prop. 35, §5.4 and the Appendix, and Zhang §4 beyond the outline.
* The quantitative relation between M₀(σ,η) and the preprints' M.
* §4's screen-table assertions (F2–F4, Z68_SIGN, OVERLAP, DEDEKIND_ES Cor. 4.6) beyond plausibility.
* No Lean.

## 7. Per-result verdict and promotion

| item | verdict | promotion |
|---|---|---|
| (1)/(2) twisted inverse gluing at a prime | correct, PROVED rel. BSG + Helfgott | NULL is fine. Optional O1: erratum to `ZAREMBA_TRANSFER.md` §4 item 2, "χ-control on A∩B⁻¹ is available in aggregate via the quadratic principal series (`notes/z93/GLUE.md` (1)); ZQ_M remains open at the critical window". Not STATUS. |
| §2 counterpressure | correct; scope W2 | at most one FRONTIER §6 line (BARRIER-SCOPED: "signed critical-window step cannot run on bad points in most chunks; GLUE §2"). No preprint-gap claim. |
| §3 one-wing propositions (both) | correct | NULL; no λ improvement, no STATUS change |

Dependencies: Tao (Combinatorica 2008) BSG, Helfgott (Ann. Math. 2008), Frobenius' dimension bound, Legendre's criterion,
and `WILD.md` §2 gluing (already reviewed in z86). No preprint inputs.
