# z111 hostile cross-lab audit: PELL

Reviewer: Claude (Opus), independent of the author lab (Astra). Single audit, no other reviewer files, GHOST or other worktrees read.
Reviewed pins (both on `campaign/z111-pell`, only `notes/z111/PELL.md` changed since base `0421c518db074e47580d6bcfcd2d5f2c0c8d274a`):
* `7cfd8589d30bae1cb69d4344f3cb4ee4e91b6260` (§§0–4): **ACCEPT** (§§1–4 of this report).
* `a47d5eb944a8741984c55d287fc7d03ac592e31e` (descendant; adds §5 only, 16 lines, §§0–4 byte-identical): **ACCEPT** (§5 of this report). This is the current verdict for the note.
Sources checked on main: `notes/z75/IE1_ES.md` §2 (the window `W₂`), `notes/z83/IE1_DECIDER.md` §10 (U, IR, the `∀E₁` conservation), `notes/z110/UNITS.md` §0–1 (the signed-U convention), `FRONTIER.md` §3 item 18.

**Verdict on §§0–4: ACCEPT** (mathematics correct as stated; four minor, non-blocking clarifications and one export correction below). Label PROVED is justified **relative to** z75 §2, z83 §10 (Kaye conservation, which is itself credited with the original unseen), Shepherdson's criterion, classical Pell, Amoroso–Dvornicich and Schinzel. No ES and no IE₁/IE₁⁻ provability decision is claimed, and none follows.

## 1. Line-by-line check

**Setup.** G is a group in `R[t]/(t²−2)`; the two real evaluations are inverse, so norm-one elements with bounded evaluations have bounded, hence ordinary, coefficients (discreteness). `G(ℤ)=ε^ℤ` with `ε=3+2√2=(1+√2)²` is the positive norm-one group (1+√2 has norm −1). Correct.

**IW₂ (exact base needed).** z75 §2 gives, over IOpen, base and step for `W₂(n)=∃u,v≤7(n+1)[n≤u ∧ u²=1+2v²]`, so U (closure of IOpen under IR) proves `∀n W₂(n)` directly; no conservation is needed for IW₂. The note's normalization `n<X≤7n`, `Y≥0` is indeed harmless but is not literally z75's: if `u=n` multiply by ε (`X'∈(n,5.83n]`); if `u>7n` (so `v≥2`) divide by ε, `X''=3u−4v ≥ (2u−1)/(2ε) > n`, `X''≤(7n+7)/ε+1 ≤ 7n`, `Y''=3v−2u≥0` iff `v²≥4`. *Fix F1:* spell this out in one sentence (open algebra only).

**Decomposition (2).** Checked: R ⊨ IOpen is an integer part of its real closure (Shepherdson); with `n=⌊γ^{1/k}⌋≥1` the window gives β with `β∈[X_β,2X_β)⊂(n,14n)`, so `γβ^{-k}` and its conjugate lie in `(14^{-k},2^k)`, hence ordinary, hence `ε^a`. Uniqueness of `a mod k`: a ratio whose k-th power is ordinary is ordinary. Correct; the external λ is well defined, compatible and additive.

**H and the fixed Pell division.** Correct. For `β=P+Q√2∈G`, P odd and Q even (mod 8), so squares have second coordinate ≡0 (4) and `ε^{±1}·square` ≡2 (4); hence `4|Y` ⇔ even exponent ⇔ square in G. The positive root `A'+B'√2` satisfies `B=2A'B'`, `0<B'<B`, `A'<A≤X`, `5∤A'` (`5|A'` would force `B'²≡2 (5)`, a nonresidue; the note's "−2 nonsquare" is the same fact), and the new cofactor `2A'C` is prime to 5 and `≤Y`. So the least-B minimization contradicts `4|B`. The search formula `∃A≤X ∃C≤Y (A²−2B²=1 ∧ Y=BC ∧ 5∤C)` is E₁ with bounded remainder witnesses. In ℤ, H is also true independently: `v₂(Y_n)=v₂(n)+1` and the rank of apparition of 5 is 3, so `B=Y_t` (t the odd part of n) works; replayed numerically for `n<40` (`chk.py`, scratch).
*Fix F2:* "LE₁ with parameters, available there" deserves one line of justification: LE₁ follows from IU₁ (induct on `∀x≤y ¬φ(x)`), and IU₁ ≡ IE₁ by the reflection `z↦a−z` written as `∃w≤a(w+z=a∧…)`. Standard, but it is the step where full parameterized IE₁ (not IE₁⁻) is used.

**LE₁ → ∀E₁ transfer.** H is `∀X,Y[open → E₁]`, a ∀E₁ sentence after writing `4∤B`, `5∤C` with bounded quotient/remainder witnesses; all variables are positive, so the z83 §10 semiring-language statement applies verbatim. The transfer `IE₁ ⊢ H ⇒ U ⊢ H` is exactly z83 §10's conservation. *Scope nuance F3:* for **models of IE₁** the theorem needs neither conservation nor §10 (IE₁ ⊢ IW₂ and LE₁ directly); for **IE₁⁻ and U models** it is relative to the z83 §10 Kaye conservation (credited via Jeřábek, original unseen, free-cut argument verified internally in z83). The label should say "rel. z83 §10 for U and IE₁⁻; unconditional for IE₁".

**§2 profinite exponent.** `R/mR≅ℤ/m` (division in IOpen), so G reduces to `((ℤ/m)[√2])^×`; with k a multiple of its exponent, `γ≡ε^a (m)`. (Exponents replayed for m=4,5,25,8,9,7,125: 4,24,120,8,24,6,600.) Theorem: if λ(G)⊂ℤ, an infinite γ (window at nonstandard n) divided by `ε^{λ(γ)}` and inverted if needed is `X+Y√2`, Y>0, ≡1 mod every m; H gives B with `5^j|B` for all j (C a unit mod 5^j); then `A+B√2≡ε^{λ}` with ordinary second coordinate divisible by all `5^j`, so λ=0 and `B≡0 (4)`, contradicting `4∤B`. Correct. (Since λ(ε)=1, "λ(G)≠ℤ" means λ(G)⊄ℤ.) Sanity: in a nonstandard PA model G≅(signed R,+) and Hom(R,ℤ)=0 by the same residue argument — consistent.

**§3 Hom(G,ℤ)=0 and fields.** `f(γ)=λ(γ)f(ε)` in Ẑ; `c·x=d` with `c≠0` in torsion-free Ẑ forces `c|d` and `x=d/c∈ℤ`; else all values lie in `⋂kℤ=0`. Correct. Field step: G→F'^× is a homomorphism via the formal algebra; norm `F'→L(T)` sends ε to `ε^{[F':L(T)]}`; leading coefficient for any total monoid order on monomials is multiplicative; `L^×≅O_L^××P` (P principal fractional ideals, free) and `O_L^×=±(1+√2)^ℤ`, ε↦2≠0. Correct, including arbitrary-rank purely transcendental fields (any total order on `ℤ^{(T)}`).
*Reviewer-originated remark (not author's claim; trivial, flag for director only):* the same norm + leading-coefficient argument covers any F with `[F:ℚ(T)]<∞` for some transcendence basis T of arbitrary cardinality. The note's limitation "no exclusion of general characteristic-zero residue fields" remains correct (e.g. targets with divisible multiplicative group modulo torsion, such as ℚ̄ or real closed fields, are not excluded by §3; §4 handles ℚ̄ subfields only via heights).

**§4 height gap.** Case 1 (α, ε independent mod torsion): Dirichlet pigeonhole on `0,a,…,Ma mod k`, `M=⌈√k⌉`, gives `1≤m≤M`, `|r|≤M`, `r≡ma (k)`; `γ^mε^{-r}=(ε^{(ma−r)/k}β^m)^k`, so `α^mε^{-r}` is a non-torsion k-th power with root height `≤(M+1)(h(α)+h(ε))/k→0`. Case 2: torsion killed, `α^A=ε^{-B}`, `A≠0`; `Aλ(γ)+B≠0` (else λ(γ)∈ℚ∩Ẑ=ℤ); at a prime ℓ with finite valuation v, `ε^{Aa+B}=φ(β)^{-Ak}` with `k=ℓ^n`, and Bézout gives an `ℓ^n`-th root of `ε^{ℓ^v}`, heights `ℓ^{v−n}h(ε)→0`. Correct. Consequences: `F⊂ℚ^ab ⇒ F(√2)⊂ℚ^ab` (√2∈ℚ(ζ₈)), contradicting Amoroso–Dvornicich; F totally real ⇒ F(√2) totally real, contradicting Schinzel's bound. Correct. The disclaimer (no height bound on elements of R; only a target obstruction) is accurate.

## 2. Limitations (confirmed)
* A necessary condition on putative nonstandard U/IE₁⁻/IE₁ models (and so on countermodel constructions with rational, finitely generated, abelian or totally real marks); it constructs no model and constrains no proof of ES.
* Not excluded: characteristic-p marks (R/pR=𝔽_p always exists), char-0 fields not finitely generated over a purely transcendental base, algebraic targets lacking Bogomolov (e.g. ℚ̄, ℚ(2^{1/∞})-type fields), and p-adic/local marks. The note says this.
* No independent machine replay is possible beyond finite ℤ sanity checks (IW₂ for n<10⁵, H and the 4|Y⇔square criterion along `ε^i`, i<40, unit-group exponents); all main steps were replayed on paper by the reviewer.

## 3. Export (F4)
Triage BARRIER-BROAD is defensible: FRONTIER §3 item 18 (nonzero dyadic kernel, no external PID/rank-one order) does **not** already exclude a ring map to ℚ (e.g. image ℤ[1/2] is compatible with `J≠0`). But per AGENTS §3 a BARRIER-BROAD item goes to FRONTIER §3 (append to item 18) plus a §4 checklist line, and STATUS changes only if §0's "where everything ends" paragraph changes; the note's STATUS delta is not a replacement row. Recommend **STATUS delta: none**; FRONTIER item 18 sentence: "(z111, PROVED rel. z75 §2, z83 §10; `notes/z111/PELL.md`) a nonstandard U-model has `Hom(G_{Pell,2},ℤ)=0`, hence no unital ring map to any finitely generated char-0 field, nor to an algebraic F with F(√2) Bogomolov (e.g. abelian or totally real F)." Novelty against the literature was not checked (no network); the note makes no priority claim.

## 4. Outstanding issues (all minor, none blocking ACCEPT; G1–G3 from §5 below)
F1 spell out the window normalization; F2 justify LE₁ in IE₁; F3 label dependency (IE₁ unconditional, U/IE₁⁻ rel. z83 §10); F4 STATUS delta → none, FRONTIER §3 item 18 + §4 line.
G1 §0 (Result/Label/Scope) does not mention §5; add its scope and inputs (extension of valuations, fundamental inequality, Hensel/henselization, regular extensions in characteristic 0).
G2 the last sentence of §5 should say what is meant: §3 already excludes purely transcendental F; the forced direct limit `⋃L(T_k)` has transcendence degree 1 and is not finitely generated, hence not purely transcendental over L; it is a statement about a subfield of F′, not a new exclusion of F.
G3 (optional) the valued-marks paragraph could add "valuations nontrivial on ℚ (p-adic marks) and value groups with nonzero ⋂kΓ (e.g. Puiseux/Hahn fields) are not covered" next to the Laurent example.

## 5. Pin `a47d5eb944a8741984c55d287fc7d03ac592e31e`: §5 (valued marks, forced twisted tower)

**Verdict: ACCEPT.** Both claims are correct as stated; checked on paper (no computation is relevant). Inputs beyond §§1–4: ordinary valuation theory and regularity of extensions; same dependency on z83 §10 for U/IE₁⁻ (F3).

**Valued marks with small residue fields.** Hypotheses: v on F trivial on ℚ; residue field `k_v` finitely generated over ℚ, or algebraic with `k_v(√2)` having the Bogomolov property; `⋂_k kΓ=0` over ordinary k. Checked:
* Extension to `F'`: `e=[Γ':Γ]≤2`; if `x=k y_k` for all k in Γ′ then `ex=k(e y_k)∈kΓ` for all k, so `ex=0`, and Γ′ is torsion-free, so `x=0`. Correct.
* `v(√2)=v(2)/2=0`; v is trivial on L (value group of an algebraic extension of a trivially valued field is torsion, hence 0), so L embeds in the residue field and ε reduces to ε.
* Residue field k′ is `k_v` or `k_v(√2)`: if `t²−2` splits over `k_v`, simple roots lift to the henselization, so √2∈F^h and each extension is immediate (f=1); otherwise the residue of √2 forces f=2 and `k'=k_v(√2)` by `ef≤2`. Correct. Hence k′ is finitely generated, respectively has the height gap (and contains √2, so §4's adjunction is harmless).
* For γ∈G, (2) gives `v(φγ)=a·v(ε)+k·v(φβ)=k·v(φβ)∈kΓ'` for every ordinary k, so `φ(G)⊂O'^×` and reduction is a homomorphism `G→k'^×` with ε↦ε. §3 (hom `k'^×→ℤ` nonzero on ε, contradicting `Hom(G,ℤ)=0`) or §4 (only needs a hom `G→F''^×`, F″ algebraic, ε↦ε) applies. Correct. No integrality of φ(R) is assumed: the Pell image is automatically a unit. Correct.
* Example: `ℚ((t₁))…((t_n))` with the rank-n valuation has Γ=ℤⁿ (lex), `⋂kΓ=0`, residue field ℚ. Correct. Not covered (and not claimed): p-adic valuations (nontrivial on ℚ), divisible-ish Γ such as Puiseux or Hahn series fields (G3).

**Forced twisted tower.** Hypotheses: φ:R→F, char 0, ℚ relatively algebraically closed in F (so √2∉F and `F'=F⊗L`). Checked:
* F/ℚ regular (char 0) ⇒ L is algebraically closed in `F'=FL`. Standard. Correct.
* If α=φ(γ) were algebraic, then α∈L and each `T_k=φ(β_k)` (with `T_k^k=αε^{−a_k}`) is in L; with ψ:L^×→ℤ, (1+√2)↦1, ±1↦0, P↦0, `ψ(α)≡2a_k (k)` for all k, so `2λ(γ)=ψ(α)` in Ẑ and λ(γ)∈ℤ, contradiction. Correct.
* Uniqueness of `β_k` for fixed `a_k`: a ratio ρ∈G with `ρ^k=1` is positive in the real closure, so ρ=1. Compatibility: `a_n≡a_m (m)` by λ's compatibility, so `β_m^m=(ε^{(a_n−a_m)/m}β_n^{n/m})^m`, and uniqueness gives the displayed identity before taking images. `T₁=α` (a₁=0, β₁=γ). Each `T_k` is transcendental, `[L(T_n):L(T_m)]=n/m`. Correct.
* No nonzero L-values: from m=1, `t₁=ε^{a_n}t_n^n` in L^× gives `ψ(t₁)≡2a_n (n)`, so λ(γ)∈ℤ, contradiction. Correct, and it is the same §3 mechanism.
* *Reviewer-originated remark (director only, not the author's claim):* hence the only L-rational places of `M=⋃L(T_k)` send α to 0 or ∞, whereas the untwisted Kummer tower `⋃L(S^{1/k})` also has `S↦1`; so M is not L-isomorphic to the untwisted tower. This sharpens "twisted" but is not needed for the note.
* Limitation (accurate in the note): this is a necessary structure inside F′, not an exclusion of any F. In particular it is compatible with large fields (e.g. ones containing all compatible roots of a transcendental), and F with algebraic numbers beyond ℚ is outside its hypothesis (there α may be algebraic, handled only by §4).
