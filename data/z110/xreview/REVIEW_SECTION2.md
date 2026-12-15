# REVIEW_SECTION2 — second independent hostile review of `notes/z110/SECTION.md`

Reviewer: Claude Opus (cross-lab to the Astra author), side agent `z110-rsection2`, 15 Dec 2026 ~22:30–22:50 UTC.
**Pins and verdicts.**

| author SHA | content | verdict |
|---|---|---|
| `4ccec0d4d69c7825c02da064a635862191b98353` | §§0–5 (theorem and proof) | **ACCEPT**, no MUST (§§1–7 below) |
| `8f28f674eaf1b995bcd446775ceb9c78a2be0fcf` | diff over the above: §0 review pointer, new §6 (signed Pell branch at every ordinary place) | **ACCEPT**, no MUST (§8 below) |
| `6cefd39a1cdeac3009188e543d274cfbb3ec2dec` | final editorial diff over `8f28f674e` (14 lines) | **ACCEPT**, no MUST (§9 below) — final pin |

Reviewed author pin: **`4ccec0d4d69c7825c02da064a635862191b98353`** (`notes/z110/SECTION.md`, 110 lines; the only
path changed relative to base `8167c131b`, which is an ancestor — checked with `git merge-base --is-ancestor`). No
scripts or data in the diff. Inputs read at their pins: `UNITS.md` §1 at `d52e8c9c3`, `BRAUER.md` §§1,6–7 at
`03abc1e43`, `QUAD.md` §§10–11 at `fb32767b7`. I did not read any other reviewer's report or suspended work.

**Verdict: ACCEPT (proof-level, rel. the stated inputs and classical results) — no MUST fix. Several SHOULD fixes
(citations/exposition) below.** No ES/IE₁ decision, no CLAIMED condition: the result is a structural constraint on
a hypothetical countermodel, scoped correctly as such. Coverage is proof-checking only (no computational content exists
to replay); independent of the author's reasoning, same classical literature.

## 1. Statement and scope

Checked: R signed U-model, P an all-squares odd prime (so P non-standard, `k=R/PR` char 0, `k^×=k^{×2}`; hence k has
no Galois 2-extensions, as every such has a quadratic subextension), S finite ordinary with 2∈S,
`Π=π₁(Spec R[1/hP])(2)`, `G=G_S(2)` over ℚ. Claim: a section `s:G→Π` matching all ordinary local maps (S, off S,
∞) up to `N=ker π`, unique up to N among sections matching at S, with `Π=s(G)*⟨τ⟩`, compatible in S. Scope lines
(§0, end "Scope") do not overclaim. The §0 sanity check agrees with Kummer counting: `dim H¹(Π,𝔽₂)=#S+1=
dim H¹(G,𝔽₂)+1`, and for S={2} it reproduces QUAD §10's `C₂*ℤ₂*ℤ₂` since `G_{{2}}(2)=C₂*ℤ₂`.

## 2. §2 (kernel N): checked in detail

* **Open subgroups vs. covers.** For F/ℚ Galois with 2-group, `π₁(X_F)(2)` is the open subgroup `Π_F` (the kernel of
  `π₁(X_F)→π₁(X_F)(2)` is characteristic, so normal in `π₁(X)` with pro-2 quotient). Correct ("cores"). Non-Galois F are
  harmless since Galois F are cofinal.
* **Injectivity `H²(Π_F,𝔽₂)→H²_et(B₁,μ₂)`.** Correct; the clean reason is Hochschild–Serre for the pro-2 universal
  cover X̃ with `H¹(X̃,𝔽₂)=0` (every 𝔽₂-torsor of a finite level has 2-power Galois closure over X). The note's
  "torsor exact sequence" sentence says this but is loose (SHOULD S2).
* **Structure of B, B₁.** `B/PB=F⊗k=k^{Hom(F,k)}` uses only that F's normal closure is a 2-group and k is a ℚ-algebra
  with no Galois 2-extensions: correct. λ = (P,e) with e a lifted idempotent; `e(1−e)∈PB` and `1−e∉λ` give `λB_λ=PB_λ`.
  Maximals over hP are exactly the λ's and the `vB`, `B/ℓB=O/ℓO`. Correct.
* **Support convention.** a is ordinary because localization at hP uses ordinary exponents; in a valuation ring with
  principal maximal ideal πV, `0≤v(x)≤a·v(π)` forces `v(x)∈{0,…,a}·v(π)` by a-fold division. Correct.
* **Picard term.** `Pic(B₁)` is a quotient of `Pic(B)=Cl(O)` (UNITS §1 (2) + Prüfer localization). The 2-part of
  `Cl(O_F)` capitulates already in the Hilbert 2-class field (Furtwängler transfer applied to the 2-group
  `Gal(F^{(2)}_2/F)`), which lies in `ℚ_S(2)` after normal closure (2-power, unramified outside S∪∞). Correct.
* **Brauer term.** Br(H)[2]=0 for the completion H at λ: Witt sequence `0→Br(k)→Br(H)→H¹(k,ℚ/ℤ)→0` (char 0 residue),
  `H¹(k,ℤ/2)=k^×/k^{×2}=0`, `Br(k)[2]=0` by Merkurjev. Correct. The QUAD §10 pole-filling transfers verbatim to
  `V=B_λ`: it only uses that V is a valuation ring with principal maximal ideal PV (so `J=⋂P^jV` is prime, `V/J` is a DVR
  with residue k, W=V[1/P] is local with maximal ideal J, V is the preimage of V/J). Patching by BRAUER §7(1), descent to
  an ordinary class by §7(2), local invariants at v∤h are 0 (spec. into `O_v`, Br(O_v)=0) and at v|h are 2-torsion
  (specialization of a 2-torsion class), F totally imaginary, hence the ordinary class is 2-torsion by BHN and dies in
  `F(μ_{2^n})` for n large (local degrees at all v|h become even: ramified growth at 2, Frobenius order of `|O/v|`
  modulo 2^n at odd v). Generic injectivity over the Prüfer localization B₁ (BRAUER §1/§7 corner) closes it. Correct.
  The order "Brauer first, then Picard" in the Kummer sequence is right.
* **Gabber `Br=Br′`.** Used for the non-Noetherian affine Spec B₁. I believe Gabber's affine theorem has no Noetherian
  hypothesis, but the note should pin the exact form, or (simpler) bypass it: every class in `H²(Π_F,𝔽₂)` is directly
  represented by a crossed product over a finite 2-group torsor, exactly as in QUAD §11. (SHOULD S1.)
* **Generators, (2).** Parity vector well defined (invariant under `(J,β)↦(γJ,γ²β)`), equals the inertia values by
  local Kummer. Zero vector ⇒ extends to B₀ ⇒ ordinary (UNITS §1 for `Pic` and units mod squares; the v-support is
  absorbed into an ordinary ideal, principal over O by injectivity of `Cl(O)→Pic(B)`) ⇒ dies up the tower. Surjectivity:
  product of selected λ's is a square times a principal ideal after capitulation; λ splits with e=1 since P generates
  every λ′. Inverse limit of `Hom(F,k)` is `Hom(ℚ_S(2),k)`, a G-torsor (all embeddings of the normal field have the same
  image). So `H¹(N,𝔽₂)=C(G,𝔽₂)` G-equivariantly, τ ↦ point mass. Correct. `cd₂ N≤1` from `H²(N,𝔽₂)=lim H²(Π_F)=0`.

## 3. §3 (layers): checked in detail

* `G₀=Gal(ℚ_S(2)/ℚ(i))=ℚ(i)_S(2)` (maximality ⇒ normal over ℚ with 2-power degree). `cd₂≤2` (NSW 10.9/8.3 for totally
  imaginary base, S⊇S₂∪S_∞) ⇒ torsion-free. Inflation `G₀→Γ` iso in degrees ≤2 on 2-primary modules: standard (NSW
  Cor. 10.4.8); the note's sketch is fine but a citation should be added (SHOULD S4).
* **Graded algebra.** `gr N` = free restricted Lie algebra on `N/Φ(N)` (Jennings–Lazard in finite rank, inverse limits
  in infinite rank); the identification is functorial because gr N is generated in degree 1, so the G-action on `M_j` is
  the functorial one. Computing with the cofinal family `𝔽₂[G/V]` instead of basis projections is legitimate (both are
  cofinal among finite linear quotients; `L_j` preserves surjections). N is free on a basis converging to 1 (cd≤1); the
  note should say so explicitly since Π is not a priori countably based (SHOULD S9; harmless — N/Φ is countably based).
* **`(M_j)^T=0`.** Re-derived: for V ⊲ G, the T-stabilizer of any tuple in `(G/V)^j` is `T∩V`, so all T-orbits at stage
  V have size `[T:T∩V]`, and choosing V′ with `T∩V′⊊T∩V` (T infinite) makes every fibre of the orbit map even. Correct.
* **Stabilizers shrink.** Compactness argument re-derived: from `g_V∉W` stabilizing multisets one gets
  `(g,x)∈(G₀∖W)×G^j` with `gx=σx` (finitely many σ, nested conditions), then `g^{ord σ}` fixes `x₁` so `g^{ord σ}=1`,
  contradiction with torsion-freeness. Correct. Note the essential role of working over G₀: over G, complex conjugation
  swaps letters of `{x,cx}` and `M₂` would acquire nonzero `⟨c⟩`-cohomology — the note's G₀-then-descend design is
  necessary, not cosmetic.
* **Killing classes.** Shapiro: the image of a class c (with normalized cocycle factoring through `G₀/W`) in the orbit
  summand `Ind_{Stab μ′}(L_{μ′}^∨)` is a push-forward of `res_{Stab μ′}c`, which factors through `res_W c=0`. Correct, for
  every positive degree. Hence `H^a(Γ,M_j^∨)=0`, a=1,2.

## 4. §4 (lifting, relative obstruction, uniqueness): checked in detail

* The relative cocycle (global 2-cochain, local 1-cochains to the fixed actual lifts) and its coboundaries (global
  1-cochain, local 0-cochains in A) are set up correctly; vanishing ⇔ a global lift matching up to A-conjugation.
* `H²_c(G_S,A)≅H¹(G_S,A′)^*` with `A′=Hom(A,μ_{2^∞})=A^∨` (A elementary abelian, μ₂ trivial): standard Poitou–Tate
  (F₀ totally imaginary, 2∈S). Functoriality: obstruction at A = image of obstruction at A′; `H²_c(A′)→H²_c(A)` is dual
  to `H¹(A^∨)→H¹(A′^∨)`, which is 0 for a suitable refinement by `H¹(Γ,M_j^∨)=0` and finiteness. Correct.
* Lifts Γ→E_A factor through G₀ (pro-2 target). `Z¹(G₀,A)` finite (G₀ finitely generated), so inverse limits of
  nonempty finite solution sets are nonempty. `⋂N_j=1` in the free pro-2 group (image of N_j in any finite 2-quotient
  lies in its j-th Zassenhaus term). Local conjugators by nested compact sets. Correct.
* **Uniqueness.** Local conjugator m between two sections equal mod N_j centralizes a subgroup projecting onto the
  infinite local image T_w (cyclotomic ℤ₂-extension), so m∈N_j layer by layer from `(M_i)^T=0`. Global class lies in
  `ker(H¹→⊕H¹_loc)=im H¹_c`, dual to `H²(Γ,A^∨)`, killed by refinement. Re-derived; correct. Trivial centralizers of
  `s(T)` in N for infinite closed T≤G₀: correct by the same layer argument.

## 5. §5 (descent, free product, all places, compatibility): checked

* Normalizer: for x∈Π over g, `γ↦x s(g⁻¹γg) x⁻¹` is a section over G₀ matching at all places over S (places over each
  rational prime are permuted; representative changes conjugate both sides). Uniqueness ⇒ N-conjugate; `N∩N_Π(J)`
  centralizes J (fibres of J over G₀ are singletons) ⇒ trivial. So `N_Π(J)≅G`. Correct.
* Matching at v∈S on the full D_v: the discrepancy on another coset centralizes `s(loc(D_v′))`, infinite image in G₀ ⇒
  trivial. Correct. Uniqueness over G likewise.
* Free product: `G*ℤ₂≅F(G)⋊G` with F(G) free pro-2 on the profinite space G (universal property checked). The kernel map
  `F(G)→N` is an iso on Frattini quotients (equivariance + τ ↦ δ_origin), hence surjective; iso because N is free (a
  splitting `N→F(G)` is Frattini-surjective, so an iso) — simpler than the note's graded argument, which is also valid.
* Real place: Herfort–Ribes (finite subgroups of free pro-p products are conjugate into a factor), ⟨τ⟩ torsion-free;
  `n=x s(π x)⁻¹∈N` gives the N-conjugation. Correct.
* S⊂S′: composite `G_{S′}→Π_{S′}→Π_S` kills `I_v` (v∈S′∖S, the actual local map factors through ℤ_v), hence factors
  through `G_S`; matching preserved; uniqueness ⇒ N-conjugate; this also yields matching off S. Inverse limit of compact
  N-orbits with continuous transition maps: correct.

## 6. Required fixes

No MUST.

* **S1** Pin Gabber `Br=Br′` for arbitrary (non-Noetherian) affine schemes, or bypass via QUAD §11 crossed products
  (only classes from `H²(Π_F,𝔽₂)` are needed).
* **S2** Replace the "torsor exact sequence" sentence by Hochschild–Serre with `H¹(X̃,𝔽₂)=0`.
* **S3** State that QUAD §10's local convention is used for the valuation ring `B_λ` with maximal ideal `PB_λ` (all
  steps only use valuation + principal maximal ideal).
* **S4** Cite NSW Cor. 10.4.8 (inflation `G_S(p)→G_S`) and the `cd_p G_S(p)≤2` theorem with exact references.
* **S5** §5 kernel isomorphism: optionally use the one-line splitting argument.
* **S6** §0 Review pointer should list `REVIEW_SECTION2.md` too.
* **S7** "Ordinary local subgroups cannot normally generate a quotient detecting that generator" is unclear; rephrase
  (e.g. "the normal closure of the ordinary local images lies in a conjugate-closed proper part and never meets ⟨τ⟩'s
  Frattini image" or delete).
* **S9** Say explicitly that N (cd≤1) is free on a basis converging to 1.

## 7. Novelty / logic

No priority claim made; none endorsed. The statement is the expected "adding a prime whose local group is pure tame
inertia with all 2-power roots of unity adds one free generator" phenomenon, established here with full local
conditions for a non-standard ring. It is a constraint on, not a contradiction for, a hypothetical all-squares model.
Triage BARRIER-BROAD (logic) is reasonable.

## 8. Addendum: diff `4ccec0d4d..8f28f674eaf1b995bcd446775ceb9c78a2be0fcf` (§6)

Ancestry checked (`4ccec0d4d` is an ancestor of `8f28f674e`); the diff touches only `notes/z110/SECTION.md`: the §0
Review line (now lists this report — resolves S6) and a new §6. §§1–5 are unchanged, so §§1–7 above cover them at the
new pin.

**Claim.** For `x,y∈R` with `m=x²−Py²` a nonzero ordinary integer: `b:=x₂+y₂` is an ordinary integer, `b|m`,
`sign b=sign(x+y√P)`, and `(x_ℓ+y_ℓρ_ℓ)/b` is a unit with odd-order reduction at every odd ℓ (ρ_ℓ the root of `P_ℓ`
with odd-order reduction, ρ₂=1).

**Check, step by step (re-derived).**
* Inputs: QUAD §4 at the pinned `fb32767b7` gives `P mod m` of odd order for every ordinary m≥2, hence `P₂=1` in ℤ₂ and,
  at odd ℓ, `P_ℓ` an odd-order-reduction unit; its two square roots are ±r and exactly one has odd-order reduction
  (−1 has order 2). Existence/uniqueness of ρ_ℓ: correct.
* Section lands in `Π_Y`, `Y: t²=P`: `χ_P∘s` is a character of G; it is unramified at odd ℓ∈S (matching; `P_ℓ` a unit;
  conjugation by N does not change a character), trivial at 2 (`P₂=1`), unramified off S (§5). A rational squareclass
  unramified at all finite primes is 1. Correct. Note `N⊄Π_Y` (τ is P-inertia, `χ_P(τ)≠0`), so the matching conjugators
  may swap sheets; the note handles this correctly by letting matching *define* the local root and then identifying it.
* Kummer classes: for `u=t` or `u=x+yt` (units on Y: `t²=P` with P inverted, and `(x+yt)(x−yt)=m` with all primes of m in S), the
  `μ_{2^r}`-torsor becomes a 2-group cover after the ordinary cyclotomic cover, so `κ(u)∈H¹(Π_Y,μ_{2^r})`; pullback by s
  and inflation give a class in `ℚ^×/ℚ^{×2^r}`. Its localization at ℓ is the pullback along `nρ_ℓn⁻¹`, which (n∈N acts
  trivially on `μ_{2^r}`) is the Kummer class of u at the specialized point with the root of t fixed by n. Same n for t
  and for x+yt. Real place likewise with the positive root. Correct.
* Class determination: `ℚ^×/ℚ^{×2^r}=±1×⊕_ℓ ℤ/2^r` by sign and valuations mod 2^r. For t: valuations 0, sign + ⇒ class 1
  for all r ⇒ chosen root lies in `⋂_r ℚ_ℓ^{×2^r}`, which is {1} in ℚ₂ (forcing root +1=ρ₂) and the odd-order-reduction
  units at odd ℓ (forcing ρ_ℓ). For x+yt: `0≤v_ℓ(x_ℓ+y_ℓρ_ℓ)≤v_ℓ(m)` from the two integral factors of m, so
  `b=sign·∏ℓ^{v_ℓ}` (a signed divisor of m, independent of r) represents the class for every r; the ratios are in
  `⋂_r ℚ_ℓ^{×2^r}`, giving `x₂+y₂=b` exactly and the odd-ℓ statement. Correct.
* Sanity: m=1 (Pell) forces b=±1, `y₂=0`, `x₂=±1`, i.e. `2^r|y` for all ordinary r — strong but consistent with
  `P≡1 (2^r)` ∀r; trivial solutions `y=0, x²=m` give `b=x`, as they must. No numerical replay is meaningful (no standard
  all-squares prime exists); coverage is proof-level.

**SHOULD for §6.**
* **S10** "the signed ordinary landing at 2 in QUAD §15": QUAD at the note's pinned input `fb32767b7` has only §§0–13.
  §6's proof explicitly does not use §§14–15, so this is context only, but either pin the QUAD commit containing §15
  or drop the pointer.
* **S11** Spell out in one sentence that the n∈N used for t and for x+yt at each ℓ is the same, and that n may lie
  outside `Π_Y` (sheet swap) — currently implicit in "using the same matching for all the elements below".
* **S12** Optionally record the immediate corollary `x₂,y₂∈ℚ∩ℤ₂` (`x₂=(b+m/b)/2`, `y₂=(b−m/b)/2`), which makes the
  strength of the constraint visible.

Verdict for `8f28f674eaf1b995bcd446775ceb9c78a2be0fcf`: **ACCEPT** (§6 PROVED rel. §§1–5 and QUAD §§3–4), no MUST.
Scope remains a constraint on a hypothetical all-squares model; no ES decision, no CLAIMED condition.

## 9. Addendum: final editorial pin `6cefd39a1cdeac3009188e543d274cfbb3ec2dec` (diff from `8f28f674e`)

Ancestry checked (`8f28f674e` is an ancestor); only `notes/z110/SECTION.md` changes, 14 lines replaced. Every hunk checked:

* §0: Result sentence mentions §6; **Triage downgraded to BARRIER-SCOPED, STATUS delta none** (merge into FRONTIER §3
  all-squares test). Acceptable and more conservative.
* Inputs: QUAD §§3–4 now pinned at `fb32767b7` (they are there: §3 cyclotomic congruence, §4 odd-order residues, `2^r|P−1`).
  Gabber stated in the quasi-compact separated + ample line bundle form, no Noetherian hypothesis — this is the
  Gabber/de Jong theorem and covers affine Spec B₁ (S1 resolved; citing de Jong's "A result of Gabber" would pin it
  exactly). Merkurjev, Herfort–Ribes, NSW, Ribes–Zalesskii named (S4 resolved at book level; no theorem numbers — minor).
* §2: "if its global étale obstruction class vanishes" — clearer; still the torsor-sequence phrasing (S2 optional, fine).
  New sentence "maximals of B₀ over P are exactly the λ; B_λ valuation ring, maximal ideal P, residue k" — correct (§2
  of this report), resolves S3.
* §3: canonical restricted-Lie map basis-independent and Π-equivariant — correct (gr N generated in degree 1). "stages
  V⊂W" — harmless strengthening.
* §4: paths chosen so the projected actual lift equals the ordinary local map exactly — possible (conjugate by a lift in Γ
  of the G₀-conjugator, Γ→G₀ onto). "N acts trivially on M_j" by `[N,N_j]⊆N_{j+1}` — correct. Uniqueness: an ordinary
  integer q>1 has infinite order in ℤ₂^× (torsion is ±1) — correct; dyadic places covered by ramified cyclotomic growth.
* §6: a priori existence/uniqueness of ρ_ℓ (unique odd-order square root in a cyclic group of even order, Hensel) —
  correct. QUAD §15 now pinned at `1a6d2096c` as "compare": I checked that §15 consequence 1 there is the signed dyadic
  landing (under its hypothesis (F)), so the pointer is accurate; SECTION §6 does not use it (S10 resolved). Sheet-swap
  and single-conjugator handling made explicit; `t↦−t` exchange statement correct (S11 resolved).
* Scope: replaced unclear sentence by "the quotient killing the ordinary factor retains ℤ₂ but kills every ordinary local
  image" — correct: `Π/⟨⟨s(G)⟩⟩≅ℤ₂` from the free product, and every ordinary local image (all finite places and ∞) is
  N-conjugate into s(G) by §5 (S7 resolved).

No new issues; nothing outstanding beyond optional S2, S5, S9, S12 and theorem-number precision for book citations.
Verdict for `6cefd39a1cdeac3009188e543d274cfbb3ec2dec`: **ACCEPT**, no MUST. Final reviewed pin of SECTION.
