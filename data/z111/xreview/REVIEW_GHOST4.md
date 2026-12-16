# REVIEW_GHOST4 — focused cross-lab hostile review of `notes/z111/GHOST.md` §§18–22 (model 4 and variants)

Reviewer: GHOST4 (Claude; author lane GHOST is Astra-authored). Internal review only; not externally refereed.
Scope of this report: **only** the model-4 addition (§§18–22: relative Picard frame tower, archimedean norm, abelian
height windows, the two variants, the Pell/PW separation) and its compatibility with the invariants of models 1–3.
§§1–17 (models 1–3) are taken as **inputs and are not audited here**; see `REVIEW_GHOST.md`/`REVIEW_GHOST2.md` for those
(not read by this reviewer, by instruction). ES remains OPEN; nothing below bears on ES in ℕ or on `IE₁ ⊢ ES`.

## Pins reviewed

| pin | author SHA | verdict for §§18–22 |
|---|---|---|
| R4 | `3ba5e7d5f8d5009eec80530c9e873c6ff5b4a52b` | REVISE (wording/scope A1–A4; no mathematical error found); coverage partial |
| R5 | `2d5ce1b0e091f43a1fdb07ca12dd07b457188aea` | §§18–22 byte-identical to R4 (diff = §0 Review line + appended §§23–29): same verdict, A1–A4 open. Model 5 (§§23–29) is outside this report's scope and **not audited here** |
| R5a | `a395c3d3be3560f693f7a9859b15c28fe668b8df` | **ACCEPT at the label stated in the note** (A1–A4 all applied and checked); coverage partial (C2, C4); not a STATUS row; model 5 not audited here |
| main | `579f2e656eb8349e4399ba7ae8554b6cc10cc8fe` | §§18–22 byte-identical to R5a (diff touches §§0,7,15,23,29 only): **ACCEPT at the stated label**, coverage partial; model 5 not audited here |
| main′ | `fa0f5710d5d817259ff666ce82740f4f50361bcd` | §§18–22 hash-identical to R5a and `579f2e656` (diff touches §0 Label and §§23–27 only): **ACCEPT at the stated label**, coverage partial; model 5 not audited here |
| leads | `fb0006bbcb3179caeffc7ea1675966a129fcbb49` | §§18–22 hash-identical (diff = one §7 lead paragraph, G10/AXIS, **not verified here**): **ACCEPT at the stated label**, coverage partial |

## Verdict at R5a (02:52 UTC)

All four required revisions A1–A4 below were applied in `a395c3d3b` and re-checked against the diff
`2d5ce1b0e..a395c3d3b` (§0, end of §9.2, §§18, 19.1, 19.2, 20.3, 21, 22). §§18–22 are **ACCEPTED at the label the note now
states**: PROVED rel. the model-3 proof re-read under §18's changed invariant plus the §18 abelian inputs; internal;
sketch-level; partial cross-review; explicitly not an additional STATUS row. Theorem 4a (unrestricted) and 4b (selective)
are now separate; both are claimed to fail PW only with the initial free line of §22. The history of the first pass is
kept below.

## Verdict at R4 (first pass, 02:33 UTC)

No blocking error found in §§18–22. The added operation is, as far as I could check, correct at proof-sketch level.
It is acceptable to record as **PROVED rel. model 3 re-read under the §18 relaxation + the §18 inputs (internal)**, with
coverage partial. It is **not** acceptable to promote it as a theorem "relative to model 3" in the sense of inheriting
the model-3 audits unchanged, because §18 weakens a model-3 invariant (finite-level geometric factoriality → `Pic Dbar=0`
at unions) and thereby re-uses every proof of §§8–17 under a different hypothesis (A2).

### A. Required revisions (no new mathematics)
* **A1 scope.** The §18 Theorem and §0 Result conflate two models. Unrestricted: (5) for every A, new Fermat-cubic point,
  not U by FLT3 and PW. Selective: (5) only for A with `A(ℚ)` infinite (on the identity component of the Zariski closure),
  no new field points on B with `B(ℚ)` finite, not U by PW only. "For every fixed ordinary abelian variety A" is false in
  the selective model.
* **A2 dependency.** List every use of finite-level factoriality in §§8–17 with its replacement. I checked §8.2 (Pic D=0
  descent), §9.2 (content division), §10 (row Picard), §10.1 (exceptional divisors), §11.2 (S-torsor and Laurent Picard),
  §12.1–12.2 (generators at the union): each needs only local Cartier data and Pic at the union.
* **A3 §22 scope.** PW fails for the models *with the initial free line*; say so. PW∈U via IR with a universally closed
  parameter tuple (`notes/z83/IE1_DECIDER.md` §10, `notes/z75/IE1_PUSH2.md` §1) — verified by me.
* **A4 §21.** Write the exact `Ell_E` check of `notes/z78/IE1_UNITS.md` §7 (H=O(2·O), `(b,a)` both ≍n², marks `(0,±1)`,
  `c_y` by normality, `|c_y|≤√3H²`, window `[n,K(n+1)⁴]`). I checked it holds.

### B. Independently verified (own derivation)
B1 lattice recipe and divisibility in §19.1 (`Λ_{i+1}=rG`, `m∈2r·i!ℤ`, theorem of the square; `w([m]^*λ)=m²w(λ)`).
B2 geometric units old (homogeneous unit trivializes `L_λ`). B3 `Pic=0` at the new union. B4 (A) and the punctured
`H¹,H²` on W unchanged (Serre spectral sequences along the tower; `[m]^*=m^b` on `H^b(A)`; π₁ exact sequence).
B5 affineness via the row. B6 separated pullbacks, jets and the uniform order bound (content/independent-basis argument;
order of `Σc_α u^α` is `min(ord c_α+|α|)`; tower maps smooth/flat). B7 the translate formula (7) (ratio kills `K(L₀)⁰`,
lies in `im φ_{L₀}`, lift by `π₁(Dbar)=1`), `L₀²` generated. B8 the finite-elements estimate (residue lower bound, no
cancellation at generic angles, Galois norm of `a c_j^l` would be a nonzero infinitesimal of old D). B9 Fermat-cubic
point. B10 selective variant (translate∘homomorphism over ℚ kills A when `A(ℚ)` is dense; `A₁(ℚ)` dense in `A₁`).
B11 §22 (relative units are characters fixed by the quadratic involution; norm one kills them; base units `±u^k`),
given the unit inventory of the earlier operations as input.

### C. Not verified (exact places)
C1 §§10.2–10.3, 11, 12.3, 13, 17 were re-read (02:46 UTC) for uses of finite-level factoriality or of anything the
A-operation changes; none found beyond the A2 list (the genus argument needs only (A), `H¹(Wbar)=⟨P⟩`, the `(P,T)`
description of `H²(Wbar)` and `P=1` at marks, all unchanged by B4). §16.2 and the correctness of those sections
themselves remain unaudited inputs. C2 §20.2: the compactness
and real-component mechanism was checked, the alternative "small-logarithm cocycle" route was not. C3 §20.1:
comparability of local norms under the universal rigidified isomorphisms accepted from projectivity of the parameter
spaces (for `[m]`-pullback: an isomorphism of line bundles on `A×A^∨` over `ψ(ξ)=mξ+const`); the note does not write it out. C4 all of §§1–17 is input.

### Engines
Pure proof reading and independent derivation. A trivial sanity script (theorem-of-the-square coefficients and lattice
divisibility, `Ell_E` bounds under doubling on `y²=x³−2`, `T_k(P)` Pell units; scratch only, not committed) passes; it
certifies nothing about the construction (the note itself states no numerical experiment certifies §§18–22). Same-engine coverage: none. Independent coverage: B1–B11 above.

### Why this is not ES / what remains
Model 4 is a model of a *relaxation* (IOpen + Bézout + (Sep) + DL⁺ + fixed-rank Gram LLL + fixed abelian windows), not
of U: the unrestricted variant violates the U-theorem FLT3 (`notes/z110/UNITS.md`) and both variants (with the initial
free line) violate supplied-unit PW at `d=P²−1`. No decision of `IE₁ ⊢ ES`. Remaining obstruction named by the author:
relative (moving) norm tori.
