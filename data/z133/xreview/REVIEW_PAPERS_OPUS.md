# Cross-lab hostile review (Opus): z133 paper consistency edits at `e48a75d76`

Reviewer: Claude Opus (Pi side agent `z133-rpapers`), for Astra-authored edits.
Object: `git diff 64dabdfcc..e48a75d76 -- paper EXCEPTIONAL_MN2.md EXCEPTIONAL_MN4.md EXCEPTIONAL_TYPEI_LOGLOG.md notes/z132/GLN.md`, read against `notes/z133/UNIFORM.md` and `notes/z133/SEL.md` (identical at `e48a75d76` and this branch's base) and their §0 review lists. Files were read via `git show e48a75d76:…`, since this worktree's base does not contain that commit.

**Verdict: ACCEPT-WITH-FIXES.** None of the fixes is mathematical. I found no error in the m/p paper's transfer, in the changed estimates, thresholds or coprimality handling (huge m included), or in the overall statement. No serious error or provider issue.

## 1. Checked (m/p paper `paper/es-mn-short-note.tex`, priority)

* **Spectral transfer (§9 sketch vs UNIFORM §§1–3, HN §9).**
  * I re-derived the three remainder terms from (2) and the bracket in (3): `mq²√(D(1+λ)/A)`, `m^{1/2}q^{3/2}N^{1/200}F'^{1/2}/A` and `m^{5/8}q^{5/4}F'^{1/4}D^{1/8}/A^{1/2}`.
  * The reduction to `mq²N^{−δ/4}` follows from `F'≪A√(mD)` and `(1+A/F')^{1/2}≪N^{δ/4}`, with `A≥N^{.30}` absorbing `N^{1/200}`.
  * The (b2), (b3) and (b5) scale choices are consistent with UNIFORM §1.
  * The (SEL_m) alternative's ordinary-only bound `q√m N^{−δ/4}` (Remark `rem:seluncond`) re-derives correctly.
  * HN numbering cited by the paper matches the compiled HN PDF: Cor. 9.1 = `E:DI7` (any subset of levels `M≤M₀`, `q₀|M`, even χ), Prop. 9.4 = `E:var`, Thm A.1 = (EFF) with `C_ε≤exp(exp(A₀/ε))` for `ε≤1/4`, uniform in `q₀` and χ, Thm 1/Thm 2 = 9.9(ii)/(i).
  * The levels `mdq²` are distinct in d at fixed `(m,q)`, so positivity gives the subset use. `M₀=2mDq²` majorizes them.
  * The cusp-singularity argument (`q²|r²w ⇒ q|rw` for squarefree q) is correct.
* **Parameter chain.** With `w=128A₀/log L` and `ε=w/64`, the onset `log log N₀≥512A₀` gives `w≤1/4` and `C_ε≤exp(√L)`.
  * On `δ≥w`, `N^{2ε}≤N^{δ/32}`, and `Σ_{q≤Q}3^ω q²≪L^BQ³` with `Q=N^{δ/64}≤N^{1/50}`. Together they give `N^{−δ/4+3δ/64+2δ/64}=N^{−11δ/64}`, which is `≪1/(δL)`.
  * The strip costs `(N/m)L(wL+1)log L≪A₀NL²/m`.
  * All of this matches HN Thm 9.9(iii): `log G(64/w)=√L≤wL/16` for large L.
* **Changed estimates.**
  * Thm `selI`: `NL²/m`. `L log²m≤25L(log L)²` and `Nm^{.014}/(Lφ(m))≪NL²/m` hold for `m≤L⁵`. The claimed gain over `Nm^{−.35}/L` exactly for `m>L^{3/.65}` is right.
  * Thm L″: dividing by `π*(N)≫N/L` gives `L³/m`, using `m^{.02}≤L^{.1}`.
  * Cor. `sharp`(a): `ρ≤C max(c_ε³,m^{−.35})` holds, and the choices of `c_ε` and `m_ε` work.
  * Cor. `sharp`(b) matches the proof of Theorem U (lines 1308–16), including `A_ε=max(C₁s^{4/3},log N₀(s))` for all `m≥4`.
  * `ρ≪A³ ⟺ A≥m^{−2/15}` is right.
* **Thresholds and case split in the proof of Thm L″.**
  * (i) `m>L⁵, log m>L/10`; (ii) `m>L⁵, log m≤L/10`; (iii) `m≤L⁵`. The three cases are exhaustive.
  * In (iii), `log m>L/10` occurs only for `N<N₀`, where it is trivial.
  * The `L<L₀` fallback in (i) uses `m≤3N` if `ρ>0`, which is correct.
* **Coprimality.**
  * The §8.3 dichotomy for `p∤m` is correct: `m≥4` excludes p dividing all three denominators, and at least one denominator is divisible by p.
  * `log m≤L/10` gives `m≤N^{1/10}<N/2` for `N≥16`, so `p∤m` holds automatically in the dyad.
  * Lemma `hugem`:
    * A represented `p|m` has `m/p∈{1,2,3}`, so there are at most two such primes, and they cost `O(N/m)` since `m≤3N`.
    * The Type I modulus `mad≤3N` and the Type II modulus `mab≤2N` (`e≤a+b≤2ab≤mabd/2`) give `N/q+1≪N/q`.
  * Prop. `typeII`: the parametrisation `(dab,pdac,pdbc)` satisfies `p+e=mabd`, `a+b=ce`, and `mabd≤2p` holds.
  * Reduction in the `selI` sketch: `0<f≤p+c/b≤p+2` (from `c≤a+b≤2b`), and `(p,md)=1` is right.
* **Overall statement.**
  * Abstract, introduction, Status, §8.4 gap, Remark `rem:sel`, C2 tails and Problem `prob:gap` now consistently say: matching **order** `L≍m^{1/3}`, no threshold constant or profile, upper side ineffective, lower side relative to the internal (EFF) chain, (SEL_m) a separate route.
  * GLN is explicitly neither adopted nor relied on.
  * `L/m^{1/3}→0` forces `m→∞` (since `N≥16`), so "tends to zero" is correct in both ranges.
  * No stale "conditional on (SEL_m)" claim remains (grep of `Selberg`, `SEL`, `conditional`, `open`).
  * The Akaka implication of Theorem U's conclusion checks out at `X=N/2`, given `m≤L³/A³`.
* **HN edits.**
  * Remark `E:mn4` is consistent with UNIFORM (4)–(6).
  * The reflection correction at l.1061 is right: conjugation by `diag(1,−1)` fixes `γ₂₂`.
  * The `𝓛` convention change matches the proof of `E:perd` (`𝓛≍log N` large enough).
  * The pointers to SEL §§3–4 match SEL's content: principal cover `K=3M`, `dt/(4π)`, unitarity.
* **Errata in the notes.** The MN2, MN4, TTL and GLN errata agree with UNIFORM §§3,5, SEL §4 and the paper. I spot-checked the TTL erratum for Thm 6.2 (`q^{−1/2}λ^{−ε}≪F^ε` for `ε≤1/2`) and the h_q weights. `paper/README.md` scopes the revision correctly (TeX only; PDFs predate it).

## 2. Required fixes (minor, editorial or labelling)

1. **`paper/es-mn-short-note.tex`, header of Thm `selI` (l.1765).** The old header said "proved in [MN4] … only sketched here" (R120 repair). The new header drops where the full proof lives, while the paper gives only a "Sketch of proof". Write e.g. "\status{proved} relative to (EFF) and the inputs of [Uniform, §0]; full argument in [Uniform, §§1–4], sketched here".
2. **Revision-history wording in paper bodies.** Rephrase each so that it stands alone (no "earlier"/"former" items the reader never saw).
   * `paper/es-typei-heegner-note.tex` l.2305–09: "The earlier general-numerator problem is answered…" refers to a problem deleted from the draft. Suggested: "For general numerators see Remark `E:mn4` …".
   * `paper/es-mn-short-note.tex` l.2203–04: "The former part (i) …" in Problem `prob:gap` has the same issue.
3. **`paper/README.md` l.5.** The list of changed HN sections omits §1 ("Literature and scope", Math Notes comparison). Make it §§1,5,9,11.

**Optional:**
* Abstract l.77–79: the lower side also uses HN's ordinary spectral large-sieve argument (Prop. 5.1 with Drappeau Prop. 4.7), not only (EFF). "uses the spectral argument of … with its quantified estimate (EFF)" would be more exact.
* Thm L″ header: add the §8.3 dichotomy to its listed inputs.

## 3. Coverage and nonchecks

**Covered:**
* The full diff of all seven files.
* The final text of es-mn §§1 (abstract, intro, status), 8.3–8.5 (Type II, `hugem`, L′ proof context, gap, PW), 9 (all), 11 (literature and later comparisons), the open problems and the new bibliography entries.
* HN §§1, 5, 9 (Cor. 9.1, Thm 9.8/9.9 text) and Remark `E:mn4` and §11.
* Read-only use of the existing HN PDF to confirm numbering (`pdftotext`). No build and no new computation.

**Not checked:**
* Full re-proofs of the inherited HN/TTL3 estimates, (EFF)/Appendix A, MN4 §§1–3 mass lemmas, MN3 Prop. 2.3, Theorem U or Drappeau. The paper sketch was matched to UNIFORM, not re-proved from the sources.
* PW, Drappeau, Trybushnyi, Akaka, Liu or Math Notes locators and statements (no web or source reading).
* Bibliography formatting, the PDF rebuild and line-number drift in the notes' pointers.
* SEL §§1–2 (the GLN projection) and Sutherland's report.
* Priority.
