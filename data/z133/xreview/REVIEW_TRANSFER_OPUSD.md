# Hostile cross-lab review: z133 TRANSFER at `4acf2e0af` (§0 addendum, §4 screen edit, new §§5–6)

Reviewer: Claude Opus (side agent z133-rtransferd). Author: Astra. Object: `git show 4acf2e0af:notes/z133/TRANSFER.md`,
diff `7a4c4710b..4acf2e0af` (only `notes/z133/TRANSFER.md` changed; no scripts or data in the diff). Context read:
`notes/z133/TWODIC.md` at pin `3417508f6`.

**Verdict: ACCEPT-WITH-FIXES.** No mathematical error found in §5 (moving-prime lemma) or §6 (local metabelian
obstruction (10), its finite version, and the application (11) to TWODIC). All required fixes concern form, explicitness
and scope. **No CLAIMED proof of ES. ES remains open.** Nothing here moves STATUS.

Triage proposal: §5 is NULL/interface (WAVES line only). §6 is BARRIER-SCOPED / METHOD-CX against the TWODIC single-edge
point-pushing construction: one FRONTIER §6 line, **merged** with the TWODIC line (same construction). STATUS delta: none
(agree).

---

## 1. Coverage

| item | how checked | result |
|---|---|---|
| §5 normalization (7): existence, uniqueness, stability under composition | by hand (centralizer of `c₀^χ` is `⟨c₀⟩`; `λ_{0∞}(φ_g(h′))=χ(g)λ_{0∞}(h′)=0`) | correct; normalized lifts form an honest homomorphism `G→Aut(F)` |
| `A_ij` well defined, = χ⁻¹·coeff of `X_jX_i` in image of `c_i` | Magnus expansion of `h(1+X_i)^χh⁻¹` by hand | correct, and independent of the choice of `h_i` (so no centralizer ambiguity in `F_n`) |
| `A` is a 1-cocycle with action χ | by hand | correct |
| dictionary vs §3: `K(i)=−A_{i0}`, `K(i−j)=−A_{ij}+κ(−1)+K(j)` | from (3), (5), (4) (`f_{a∞}=T−a`) | correct; κ(−1) correctly dropped only on inertia |
| hypothesis 1 ⇒ all off-diagonal `A_ij(τ)=0` | case split `A_{0j}` (normalization), `A_{10}` (normalization), `A_{i0}` (K(i)), `A_{i1}`,`A_{1j}`,`A_{ij}` (K(i−j)) | all pairs covered |
| degree-2 triviality of τ | by hand | correct |
| inductive step: degree-(d+1) part of `στσ⁻¹` is `q^dL`, of `τ^q` is `qL` | by hand, including contributions of σ's nonlinear terms and of lower-degree errors that are only ≡0 mod `2^m` | correct; loss `v₂(q^{d−1}−1)`, formula (9) correct |
| LTE bound `≤ v₂(q²−1)+v₂(j−1)` and sufficiency of (8) | by hand | correct (even slightly generous) |
| "existing action ⇒ automatically unramified" remark | over ℤ₂: `(q^{d−1}−1)L=0 ⇒ L=0`; wild inertia dies because inertia acts trivially on `F^{ab}` (χ unramified) so lands in the pro-2 kernel | correct |
| extraction: f.g. of `G_{ℚ,Σ}(2)`, König, conjugator compactness, disjunctions, signs | by hand | correct |
| local-at-2 survival (compact configuration space, local constancy, compact identification space) | read; accepted as standard (Krasner/Hensel on a finite étale cover with a locally constant Q₂-base point) | plausible and standard; **not** verified in every detail |
| Scope remark `q≡1 mod 2^n` gives no degree-3 precision | (9) with d=2 | correct |
| (10) proof | full hand replay (below) | correct |
| finite version: orbit lengths of `i↦qi+b mod 128` divisible by 64 for `q≡3 mod 8`, b odd | hand (LTE: `v₂(1+…+q^{j−1})=1+v₂(j)` for even j) + script, q∈{3,11,19,43,59}, b∈{1,3,5,127} | correct |
| `P/(H′H^{64})` finite, Galois-stable, metabelian quotient; coordinates (first mod 64, second mod 128) factor | by hand | correct |
| (11) test values for z=0,1,r,R | by hand (`S≡1+w`, `r≡w−1/y` mod Q) | correct |
| arranging failure (k=4 via z=1, k=8 via z=0) by QR/CRT/Dirichlet | by hand (Q≡3 mod 8 ⇒ `(−1/Q)=(2/Q)=−1`) | correct |
| concrete instances of the TWODIC seed + failing test | script (exact `Fraction` arithmetic): (p,k,g,Q) = (13,4,71,139), (29,4,263,3331), (131,8,239,691), (241,8,463,22171); all seed identities, Q-unit conditions and `v_Q(S−w)=0` verified; Legendre symbol of the test value = −1 in each; `v₂(Q−1)=1` | correct; includes the F2 controls 131, 241 |

Replay: one Python process (`uv run --offline --no-project --with sympy`), `ulimit -v 2000000`, `timeout 45`, mktemp scratch; ran in
well under a second. Not committed (trivial; the table above lists exactly what it checked).

**Not checked:** §§1–4 beyond spot checks (§4 calibration `e=1` argument re-derived and correct; (5) re-derived from (4));
the GLN `Challenge.lean` line references and SHA; the F2 claim that the `8/p` test fails at 131, 241; literature priority of
(10); every detail of the dense local-constancy paragraph in §5.

## 2. §5 — the moving-prime lemma

The lemma is correct as stated. Its mechanism is a clean weight argument: once the class-two inertia data vanish, Frobenius
acts on the degree-(d+1) correction of τ by `q^d` while the tame relation demands `q`, so the 2-adic loss per degree is
`v₂(q^{d−1}−1)`. Bounded `v₂(q²−1)` across the auxiliaries then makes every fixed truncation `M_a` unramified at all
auxiliaries for large n. The extraction then runs over the fixed f.g. group `G_{ℚ,Σ}(2)`.

**Challenge: is it applicable to anything currently on the table?** It is not, and the note should say so explicitly.
Hypothesis 1 requires every first Kummer character to be unramified at the auxiliaries. TWODIC's single-edge displacement
`z` (with `v_Q(z)=32`, trivial at 2 and at the real place, unramified at the old odd primes other than Q) **must** be
ramified at some auxiliary. If it were not, z would lie in `H¹(G_{ℚ,{2,Q,∞}},ℤ₂(1)) = ℤ[1/2Q]^×⊗ℤ₂`, so
`z=eκ(−1)+aκ(2)+32κ(Q)`. Triviality at 2 forces `a=0` (2-adic valuation), and then `±Q^{32}` would be trivial in
`(ℚ₂^×)^∧₂`, which is false. So the TWODIC route violates hypothesis 1 at every large n, independently of §6. This is the
same point as TWODIC's "cannot be the Kummer class of a rational number", seen from §5. §5 therefore only gives freedom in
the **nonabelian** higher-degree parts at auxiliaries, never in the first characters. The Scope paragraph says this
("does not allow free movement of the first characters"), but the §4 screen sentence "see §5 for a sufficient uniformity
condition" reads more hopeful than warranted.

Minor:
* (5) is used on inertia without κ(−1); say "(5) evaluated on inertia" to avoid a reader thinking κ(−1) was lost.
* `A_ij` should be **defined** as χ⁻¹ times the `X_jX_i` coefficient, with `λ_{j∞}(h_i)` given as its interpretation. In
  `F_n` the centralizer of `c_i^χ` can exceed `⟨c_i⟩`, so the λ-form is only well defined through the coefficient. The note
  says "Indeed the coefficient … is exactly χA_ij", which is the right fact in the wrong logical order.

## 3. §6 — the metabelian local obstruction (10)

Hand replay. Let the section be `s(g)=(c(g),g)` in `P⋊G_{ℚ_q}` (base point −1, integral, distinct from 0,1,∞ mod q). Inertia
acts trivially on P, so `c|_I` is a homomorphism killing wild inertia. Put `x=c(τ)` and `s(σ)=(y,σ)`. Then
`yσ_*(x)y⁻¹ = x^q` **exactly**, comparing P-components of `s(σ)s(τ)s(σ)⁻¹ = s(τ^q·wild)`. The abelian coordinates of x
are `(v_q A, v_q B)`, because the base-point classes κ(−1), κ(2) are unramified. In the cover `y^N=1−t` (genus 0, cusps
y=0, ∞ and μ_N), `H^{ab}` has basis the loop at 0 and the N loops at μ_N. The latter map to conjugates of `c₀`, so their
coefficients in x sum to `v_q A`. Under `Φ=inn(y)∘σ_*` the μ_N loops are permuted by `i↦qi+b`.

I re-derived `b` with explicit origin bookkeeping: with a path identifying fibres by a shift c, one gets
`b = B(σ)+(q−1)c`. That is exactly "B up to changing origin", a coboundary, so `v₂(b)=v₂(B(σ))<v₂(q−1)` when B is a
nonzero unramified class. The orbit criterion `v₂((1+…+q^{j−1})((q−1)i+b)) ≥ n` and the LTE growth follow. Coefficients are
constant on orbits (ℤ₂ torsion-free, q a unit), which gives the contradiction. `P″⊂H′` because `P′⊂H`. **(10) is correct.**

Sanity check against geometry: for honest points (10) is the obvious statement (v(t)>0 ⇒ 1−t∈1+qℤ_q is pro-q, so B=0). For
the cuspidal sections `x=c₀^a`, the forced Frobenius twist is `y∈c₀^ℤu⁻¹`, so B=0. Both are consistent. (10) is strictly
sharper than the class-2 (cup-product/tame-symbol) test, which only sees `a·B(σ)` mod `2^{v₂(q−1)}`. The note's remark on
this is right, and it is precisely why TWODIC survives through class three: with `v_Q(A)=32` and `v₂(Q−1)=1` the cup
vanishes.

**Finite version.** Verified by hand and by script. The application needs `v_Q(A)=E=32≢0 mod 64`, but the note never
writes "64∤32"; it jumps from (10) to "even to the displayed finite metabelian quotient". This is a required explicitness
fix.

**Application.** The (11) values and the Legendre arrangements are correct. Four concrete seeds, two at the F2 controls
131 and 241, exhibit the failing test exactly. The obstruction uses only the abelian Kummer coordinates (A mod 64, B mod
128), so it excludes **any** local section at Q of that finite quotient of Π with the displaced first coordinates, not
merely lifts of the TWODIC class-three section. This is slightly stronger than stated. Scope ("not a no-go for arbitrary
peripheral outer actions, another seed or moving several characters"; "No ES conclusion") is correct and adequately
hedged.

**Screens.** §6 kills the construction equally at k=4 and at the k=8 failures 131, 241. That is consistent with F2: the
earlier warning sign, that TWODIC "succeeded" at numerator-8 failures, is now explained by its non-extendability. The
obstruction does not discriminate controls, and it should not be read as evidence for or against ES.

**Further remark (not required).** If the §1 action's forgetful image on the 7-punctured group is itself geometric, a pro-2
Birman-type exact sequence would turn a peripheral outer action into a section of the moving-point group, and (10) would
apply directly. In §1 all marks are free, so this does not apply as is. Recorded as a possible direction only, unverified.

## 4. Required fixes (by location)

1. **§0 Review / Triage.** Set `Review:` to point to this file. Change Triage to "NULL for STATUS; §6 BARRIER-SCOPED (merge
   with the TWODIC FRONTIER §6 line); §5 interface". The "Additional results" line says "PROVED relative to the classical
   inputs cited there", but §§5–6 cite none. Add an Inputs line, as TWODIC does: pro-2 Magnus embedding and pro-p
   Nielsen–Schreier/Hopficity; prime-to-p good-reduction specialization of π₁ (SGA1 XIII) and Riemann existence;
   finite generation of `G_{ℚ,Σ}(2)`; LTE; Krasner/Hensel local constancy; QR, CRT, Dirichlet. Add "no priority claim;
   literature (e.g. Wickelgren's nilpotent obstructions for ℙ¹−{0,1,∞}, Hoshi's non-geometric pro-p sections) not
   checked".
2. **§4 Screens, last sentence.** Replace "see §5 for a sufficient uniformity condition" with wording that §5 needs the
   first characters to be unramified at auxiliaries, so it does not apply to TWODIC-type displacements (§2 above).
3. **§5 Scope.** Add the one-line argument that a single-edge displacement with `v_Q=E≠0`, trivial at 2 and unramified at
   the old primes, is necessarily ramified at an auxiliary, so it violates hypothesis 1.
4. **§5 normalized test.** Define `A_ij` via the `X_jX_i` coefficient first (§2 minor). Mark (5) as evaluated on inertia.
5. **§6 Application.** State explicitly: k=4 uses z=1 and k=8 uses z=0, and the contradiction is `v_Q(A)=32≢0 mod 64` in
   `P/(H′H^{64})` with `B` an odd (nonsquare) unramified class. Optionally state the stronger form (any local section of
   that finite quotient with those abelian coordinates).
6. **§6 notation.** τ and σ are used both for Galois elements and for the P-component, respectively
   `inn(y)∘σ_*`. Introduce `x=c(τ)` and `Φ` (or say so in one sentence).

None of these changes a conclusion or a label.

## 5. Labels and scope summary

* §§1–4: CONDITIONAL on GLN `ProPLawWithCuspsAtEveryPrime` (unchanged; this review spot-checked only).
* §5: PROVED rel. classical inputs (after fix 1). Sufficient condition only; inapplicable to first-character
  displacements.
* §6 (10) and its finite version: PROVED rel. classical inputs. Priority unchecked.
* §6 Application: PROVED, scoped to the TWODIC §§1–3 seed with a single-edge displacement and z∈{0,1}; failing instances
  exist for arbitrarily large Q (CERTIFIED examples above).
* No ES, family, or density statement.
