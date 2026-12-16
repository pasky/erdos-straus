# REVIEW_FREY — independent hostile review of `notes/z111/FREY.md`

Reviewed pin: `3a4fa3af34ed28b934b7342df6e07e5da0252025` (`git show <sha>:notes/z111/FREY.md`, 167 lines; scoped
diff since `0421c518db074e47580d6bcfcd2d5f2c0c8d274a` is this one file).
Reviewer: Claude (cross-lab to the Astra author). Single timeboxed audit, Dec 16 2026, started 00:42 UTC: one full
pass and a second pass on the fragile points (listed at the end); short wall-clock time. Proof reading
from first principles only; no computation (the note has no computational component), no network, no subagents, no
other review read.

## Verdict

**ACCEPT, relative to the inputs listed below, with minor revisions R1–R7 (none mathematical).**
I tried to break §§1–7 and found **no gap**. Scope accepted: *for each fixed ordinary n>2 separately*, every signed
model of U has no positive solution of `x^n+y^n=z^n`, hence `U ⊢ FLT_n` by completeness and so do IE₁⁻, IE₁. This is
**not** a single varying-exponent theorem, **not** a statement about ES, and decides nothing about ES or IE₁-provability
of ES. One short timeboxed audit of a claim this strong is not sufficient for unqualified promotion: keep
"PROVED rel. inputs; one timeboxed cross-lab review" until the second review and a slower replay of the items in
"Limitations" exist.

## What was checked, section by section (independent re-derivation)

**§1 (FÉt(ℤ[1/h]) ≃ FÉt(R[1/h])). Correct.** Checked: `ℚ` algebraically closed in K (normality + root bound +
discreteness); A-units are ordinary (a divisor of `h^k` is bounded by it); B free (Bézout); Λ multiplication-closed
with ordinary nonzero discriminant; canonical norm submultiplicative; `‖x‖≥1` on Λ∖0 from `|N(x)|≥1` and AM–GM (E is a
field so N(x)≠0); K dense in L because R is an integer part of L (IOpen), so the K-approximation H exists;
`b₁≥1/2`, `b_{i+1}≥b_i/2`, `∏b_i=det H≤2^d|disc|` give two-sided ordinary bounds, hence ordinary structure constants;
`Λ[1/h]=B`; discriminant unit over A₀. Full faithfulness: generic by regularity, integral by normality. Gluing bullet
(local finite étale extensions at all primes ⇒ global) is right: quasi-compactness plus uniqueness as integral closure;
no purity over R is used. Specialization bullet: `R/vR≅ℤ/v`, `R→ℤ_v` by remainders is a ring map with nonzero kernel
`𝔭=∩v^kR`; `R_(v)[1/v]→ℚ_v` is well defined and the composite `Spec ℚ_v→Spec A→Spec A₀` is the standard point, so
descended objects restrict to the ordinary local objects.
*Inherited:* fixed-rank **Gram LLL as a ∀E₁ theorem of U** (z84 `IE1_ALGO.md` §4.1 "Gram version", quoted in STATUS)
and Bézout in U (z79). §1 stands or falls with these. I read the z84 statement and proof sketch (one IR loop on the
positive integer potential `∏D_i`, which drops by ≥1 per swap; open terminal tests; polynomial state bounds; the Gram
version bounds coordinates by `|v_i|²≤(S⁻¹)_{ii}vᵀSv`, `det S≥1`). It supplies exactly what §1 uses — a unimodular
change over R making an integral positive definite Gram matrix size-reduced and `3/4`-Lovász — and I see no problem,
but this was a reading, not a hostile replay of z84.

**§2 (D(K)/m ↪ Sel_m(D/ℚ)). Correct.** K-points extend over A (primitive coordinates; A a domain). `P^*[m]` is a
finite étale `D[m]`-torsor over A when `m|h`; torsor structure descends by full faithfulness. Local condition at every
finite v (including `v|h`) holds because the pullback of the torsor along `A→ℚ_v` is the Kummer torsor of the
specialized point `P_v∈D(ℚ_v)` — this needs no embedding of K. Real place: `ℝ_alg⊂L`, canonical
`H¹(ℝ_alg,D[m])=H¹(L,D[m])=H¹(ℝ,D[m])`, and "∃ point with torsor ≅ T₀" is a first-order statement with `ℝ_alg`
parameters, so Tarski transfer applies. Well-definedness/injectivity: inflation `H¹(ℚ,D[m])→H¹(K,D[m])` is injective
(`G_K↠G_ℚ`) and Kummer over K is exact. Transition for (1): `δ_q(P)=(q^{r−1})_*δ_{q^r}(P)` and on `H¹(ℚ,D)` this is
multiplication by `q^{r−1}` on `Sha[q^r]`; so (1) holds when `Sha[q^∞]` is finite. Sanity: consistent with models of
true arithmetic (`D(ℚ*)/m=D(ℚ)/m`) and with the reviewed z110 UNITS unit/class persistence (the 𝔾_m analogue).

**§3 (rank-zero rigidity; theorem rule). Correct.** Forms: `t_T^*L≅L` after replacing L by a multiple of the
exponent (`φ_{L^n}=nφ_L`), `[q]^*L≅L^{q²}` over ℚ (Pic(D)→Pic(D_ℚ̄) injective since D has a rational point),
projective normality gives degree-`q²` forms with no common zero on D. (2) is the standard Nullstellensatz lower bound;
I re-derived it: the gcd of the `f_i(x)` divides a because the `x_j^e` generate the unit ideal. Units ±1 make H well
defined.
*Theorem rule.* The predicate `¬V(B,s₀) ∨ ∃s∈Box(B)[valid(s) ∧ H(s)+j≤B]` is genuinely E₁ (`¬V` open, validity open:
equations, Bézout row, `s≠T` for the finite list D(ℚ) by nonvanishing minors). "valid" ⇔ `s∈D(K)∖D(ℚ)` ⇔ nonordinary,
because a point with ordinary coordinates is in D(ℚ). The successor implication is true in **every** model of U
(vacuous in ℤ; in other models by (1)+(2): `Q∉D(ℚ)`, `H(Q)` above all ordinary integers so `H(Q)^{d−1}>C`, hence
`H(Q)<H(P)`; its row compresses into the box), so it is a U-theorem by completeness and IR applies to theorems, as
z83 `IE1_DECIDER` §10 requires. No induction under a hypothesis, no external iteration of a strict decrease. At `j=B`
one would need `H≤0`. This is the same pattern as reviewed z110 UNITS §5.

**§4 (X₀(l)(K)=X₀(l)(ℚ), l≥17). Correct rel. the external rank-zero theorem.** Genus ≥1 for l≥17; `(0)−(∞)≠0` in J;
Abel–Jacobi ⇒ the functional `∫_0^{i∞}` is nonzero ⇒ some newform has `L(f,1)≠0` (all forms new at prime level).
External input as I know it: Kolyvagin–Logachev (1989) for `A_f`, with Gross–Zagier, Bump–Friedberg–Hoffstein /
Murty–Murty for the auxiliary field, and Shimura algebraicity for the conjugates: `L(f,1)≠0 ⇒ A_f(ℚ)` and `Sha(A_f/ℚ)`
finite. This is applicable in the stated form. `X₀(l)→J₀(l)→A_f` is nonconstant.

**§5 (E[l] finite étale over R[1/2l]). Correct.** At a prime of `R[1/2l]` at most one of a,b,c lies in it (pairwise
coprime); I checked all three collision cases: `t=(−a/b)^l`, `(−b/a)^l`, `(−c/a)^l` respectively, with `1−t` a unit
and twist by the unit third difference (2 inverted ⇒ twist is finite étale). Universal step: on
`S=Spec ℤ[1/2l][s,1/(1−s^l)]` the only codimension-one point outside `s≠0` is the generic point of `s=0`, a DVR of
residue characteristic 0; `c₄=16(t²−t+1)` is a unit so the model is minimal, `v(q)=v(Δ)=2l`, `q^{1/l}=s²·(unit)^{1/l}`
is unramified; purity is applied only on the regular excellent S. Pullback along `s∈R_𝔪` needs no discreteness of the
valuation. Generic fibre of the pullback is the actual torsion because `s≠0` in K. `det ρ=χ_l` by Weil pairing and
`G_K↠G_ℚ`.

**§6 (local conditions, Serre, reducible case). Correct.**
* Identification of `ρ|G_{ℚ_v}`: nonzero case — all of a,b,c are units of `R_(v)[1/v]`, E is an elliptic curve there,
  so `ρ|G_{ℚ_v}=Ē[l]` for the specialized Frey curve with `ā^l+b̄^l+c̄^l=0` in `ℤ_v`, at most one of them divisible by
  v. Zero case — the other two specialize to v-adic **units** (Bézout relation specializes), ρ_v is the fibre of the
  universal étale family at `(0,ū)`; local constancy of fibres of a finite étale cover of a smooth `ℚ_v`-variety
  (Isom-scheme finite étale + implicit function theorem) is correct and uses no embedding of K. As a cross-check I
  computed the `s=0` fibre directly: `q∼t²/256`, so it is (up to the stated twists) the extension of `ℤ/l` by `μ_l`
  with Kummer class `2^{−8}`: peu ramifié at l, tame unipotent at 2. This agrees with both bullets.
* At l: multiplicative with `l | v(q)` (or good) ⇒ finite flat; twist unramified since ū is an l-adic unit. ✓
* At 2: the note rightly does **not** treat `u=A≡−1 (4)` as an unramified twist (it is ramified, and the Legendre
  curve at small t is additive at 2); it computes with the actual `Y²=X(X−A)(X+B')`. I rechecked the substitution
  `X=4x,Y=8y+4x`, `c₄'=A²+AB+B²` odd, `v₂(Δ')=2lj−8>0` (needs `lj≥5`, fine), conductor exponent 1. ✓
* Serre (Khare–Wintenberger + Kisin, strong form via Ribet/Edixhoven/…; l≥5): odd, abs. irreducible, `det=χ`, finite
  flat at l, `N(ρ)|2` ⇒ arises from `S₂(Γ₀(2))=0`. Applicable as stated; it is applied to an honest ordinary
  representation of `G_ℚ`. Reducible ⇒ `𝔽_l`-line (odd, l odd) ⇒ K-rational l-isogeny ⇒ noncuspidal point of
  `X₀(l)(K)=X₀(l)(ℚ)` ⇒ `j∈ℚ` ⇒ `t∈ℚ̄∩K=ℚ` ⇒ `b/a,c/a∈ℚ` ⇒ ordinary FLT_l. ✓

**§7.** Exponent 4 descent re-derived (parities, coprime-product-square in a Bézout domain with units ±1, `a<z`,
`g²|z` by normality): correct; bounded-state rule as in §3. Odd primes ≤13 are **inherited** from z110 `UNITS.md`
(different method; I did not re-audit it here). Reduction of general n is trivial.

## Requested revisions (all editorial/scope; none blocks the mathematics)

* **R1 (inputs list, §0 and STATUS delta).** Name every dependency of the headline in one place: internal — z84
  `IE1_ALGO` §4.1 Gram LLL as ∀E₁ theorem of U, z79 Bézout, z83 §10 rule, z110 UNITS for l∈{3,5,7,11,13}; external —
  Kolyvagin–Logachev (+Gross–Zagier, BFH/Murty–Murty, Shimura), Khare–Wintenberger/Kisin with weight/level
  optimisation, Wiles/Taylor–Wiles (used in the reducible case), Zariski–Nagata purity, Tate uniformization,
  Koizumi/Mumford projective normality. The STATUS delta currently omits ordinary FLT and the z84 LLL input.
* **R2 (§0 wording).** "the ordinary quotient of the étale fundamental group off ordinary primes is the entire group"
  is opaque; state `FÉt(ℤ[1/h])→FÉt(R[1/h])` is an equivalence for each fixed ordinary h.
* **R3 (Triage).** This is a positive theorem about U (a test every U-model passes), replacing the "regular primes"
  clause in STATUS logic item 4; BARRIER-BROAD is a questionable class. Director's call; whatever class is used, the
  row must keep "each fixed n", "rel. Serre modularity + KL", "no ES consequence".
* **R4 (§3).** Say explicitly (one line each): validity `s≠T ∀T∈D(ℚ)` is equivalent to nonordinary; the step is
  vacuous in the standard model; `[q]^*L≅L^{q²}` and `t_T^*L≅L` hold over ℚ, not only over ℚ̄.
* **R5 (§4).** Give the rank-zero input a citation-grade statement (authors/years as in R1) rather than
  "equivalently the standard rank-zero consequence".
* **R6 (§6).** State that in the zero-specialization case the two remaining entries are v-adic units by the
  specialized Bézout identity (it is used for "unramified twist at l" and for `1−s^l` invertible), and that the
  relevant prime of `R[1/2l]` is `𝔭=ker(R→ℤ_v)`, which need not be maximal (§5 is phrased for maximal ideals; the
  argument is identical at any prime).
* **R7 (Review line).** Coverage of this report: proof reading of §§1–7 at the single pin above; inherited inputs
  not replayed.

## Independent vs inherited coverage; limitations

* Independent (this report): every step of §§1–7 re-derived by hand, including one cross-check not in the note
  (explicit `s=0` fibre). No same-engine computation exists or was needed.
* Inherited without replay: z84 Gram LLL in U; z79 Bézout/remainders in U; z83 §10 rule and conservation; z110 UNITS
  (small primes) and BRAUER §1 (template for the LLL rigidity argument, which I did re-derive in the present setting).
* External theorems are used as I know them, without consulting sources (no external actions). Residual risk is
  concentrated in: (i) exact hypotheses of Kolyvagin–Logachev for higher-dimensional `A_f`; (ii) the z84 LLL theorem.
  A failure of (i) would affect only l≥17 via §4, not §§1–3.
* Timeboxed and short. No literature/priority check. Not a Lean formalisation.
* Second-pass targets, all re-confirmed: (a) `2l` invertible in `R_(v)[1/v]` and uniqueness of finite étale
  extensions over that normal ring, so `𝒢_E` there is `E[l]` (nonzero case) or the universal pullback (zero case);
  (b) the root bound for algebraic elements holds in any ordered field, so regularity of K/ℚ is sound; (c) the IR
  predicate's box contains the successor state (coordinates `<B`, row polynomial in `1+H(Q)`); (d) inertia at the
  generic point of `s=0` is computed for the `ℚ(s)`-algebra of `E[l]`, which is what purity needs; (e) hypotheses of
  the Heegner/Kolyvagin–Logachev package at prime level l (auxiliary field with l split exists; conjugates covered);
  (f) `S₂(Γ₀(1))=S₂(Γ₀(2))=0`.
* Reviewer-originated remark (unverified, for the director, not part of the accepted proof): Mazur's Eisenstein
  quotient (1977) may give §4's rank-zero quotient with a finite primary part of Sha without Kolyvagin–Logachev.

## Why this is not ES

No divisor at a moving modulus, no numerator-uniform statement, nothing at restricted zeros (F1–F4 table in the note
is accurate). The result constrains U-models (finite étale covers, Selmer classes, rank-zero rigidity, FLT_n); ES and
`IE₁ ⊢ ES` remain open.

## Addendum: final pin `b4520216e5f79cd004305206146b650d58518a49`

Rechecked Dec 16 2026, ~00:52 UTC. Diff against the first pin `3a4fa3af34ed28b934b7342df6e07e5da0252025` read in full
(word diff; one file, 167 → 169 lines; `git diff --check` clean; scoped diff since `0421c518d` is still only
`notes/z111/FREY.md`). Everything not listed here is unchanged, so the body of this report applies verbatim.

**Verdict for `b4520216e…`: ACCEPT, relative to the inputs now listed in the note's §0. No blocking issue.**
Same promotion caveat as above: short timeboxed cross-lab review; scope "each fixed ordinary n>2 separately"; no ES
or IE₁-provability-of-ES consequence; inherited z84 Gram LLL, z79 Bézout, z83 §10 rule and z110 UNITS (l ≤ 13) not
hostile-replayed here; external theorems used as known, sources not consulted.

Changes and their check:

* **New mathematical paragraph (§6, Mazur–Kenku alternative). Correct.** Once `t=−B/A∈ℚ` (t≠0,1 since `B≠0`,
  `A+B=−c^l≠0`), E is the quadratic twist by A of the ordinary Legendre curve `E_t/ℚ`, so `E[l]≅E_t[l]⊗χ_A` over K
  and the stable line is stable in `E_t[l]`. `G_K` acts on `E_t[l](ℚ̄)` through `G_K↠G_ℚ` (regularity), hence the line
  is `G_ℚ`-stable. `E_t` has full rational 2-torsion; a rational point of order 2 plus the order-l subgroup is a
  rational cyclic subgroup of order `2l≥34`. Mazur–Kenku: rational cyclic N-isogenies exist only for
  `N≤10, 12, 13, 16, 18, 25, 11, 14, 15, 17, 19, 21, 27, 37, 43, 67, 163`; the note's "at most 19 or in
  {21,25,27,37,43,67,163}" is a superset of this list, which is all the argument needs, and no even `2l≥34` lies in
  it. This removes ordinary FLT from the reducible case as an alternative; the chain up to "t rational" (§§1–4, (3))
  is unchanged and still needed. It does not remove the Serre-modularity input of the irreducible case.
* **§0 Result wording (R2):** "`π₁(Spec R[1/h])→π₁(Spec ℤ[1/h])` is an isomorphism for fixed ordinary h>0" — correct
  restatement of §1 (`Spec R[1/h]` is connected; equivalence of finite étale categories). Resolved.
* **Label/Inputs/STATUS delta (R1, R5):** now name strong Serre modularity (Khare–Wintenberger, Kisin, level/weight
  results), the rank-zero package (Gross–Zagier, Kolyvagin–Logachev, Bump–Friedberg–Hoffstein or Murty–Murty, Shimura),
  ordinary FLT or Mazur–Kenku, Zariski–Nagata purity, the modular interpretation of `X₀(l)`, z84 LLL and z110 UNITS;
  and state "a transfer to U, not a new proof of ordinary FLT". Resolved.
* **Triage (R3):** changed to RECORD with "no external priority check, no ES record". Acceptable; note AGENTS §3
  asks two independent reviews for a claimed improvement of a *published* record — the note makes no such claim, the
  comparison is repository-internal. Director's call.
* **§3 (R4):** added that the line-bundle identities hold over ℚ (a line bundle on a proper geometrically integral
  variety that is trivial over ℚ̄ is trivial: a nonzero rational section of the one-dimensional `H⁰` is nowhere
  vanishing) and that the Nullstellensatz identity is modulo the homogeneous ideal of D. Both correct. The
  "valid ⇔ nonordinary; vacuous in ℤ" one-liner was not added; it is immediate from the text and **not blocking**.
* **§6 (R6):** added "the other two are v-adic units by the specialized Bézout rows", "the kernel need not be
  maximal", and the explicit warning that the twist by `A≡−1 (4)` is not unramified at 2. Correct. Resolved.
* **R7:** the Review line points to this report; coverage is as stated here.

Outstanding (non-blocking): the R4 one-liner; residual risks exactly as in "Limitations" above. Both reviewed author
SHAs: `3a4fa3af34ed28b934b7342df6e07e5da0252025` (ACCEPT with minor revisions) and
`b4520216e5f79cd004305206146b650d58518a49` (ACCEPT).
