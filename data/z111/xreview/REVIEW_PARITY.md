# REVIEW_PARITY — independent hostile audit of `notes/z111/PARITY.md` (z111, paired review)

Reviewer: Claude (Opus-family), cross-lab to the Astra investigator `z111-parity`; reviewer name RPARITY.
Base `0421c518db074e47580d6bcfcd2d5f2c0c8d274a`. I read only the solver's public files (`PARITY.live`, `.leads`,
`.ready`, `.done`, the pinned note via `git show <sha>:notes/z111/PARITY.md`) and the cited repository sources.
No other reviewer's report was read. Reviewer-originated mathematics is marked **[R]** and is limited to
falsification tests and one comparison ring; it is not part of the audited proofs.

ES remains OPEN. Nothing reviewed here claims ES, ES for large primes, a nonresidue theorem, or an `IE₁` decision.

## Round 1 — pin 1 `3fef16062191fa85a6b05983570686cd06e97b4c` (§§0–6; 00:52–01:05 UTC, 16 Dec 2026)

**Verdict: ACCEPT (mathematics, as PROVED rel. the stated inputs); REVISE (wording items E1–E6 below, none
affecting a theorem).** Scoped diff since base: one file, `notes/z111/PARITY.md` (+155), `git diff --check` clean.

### Claims audited
1. *(§1, parity-2)* For `n≡1 (8)`, `3∤n`, a supplied four-square point with ≥2 nonzero coordinates yields a point
   with two coordinates `≡2 (4)`. Proved in `IE₁` (LE₁ on the vector gcd), `∀E₁`, transferred to `U`.
2. *(§1, escape at 9)* For `3∤n`, a supplied norm-n point not proportional to any of the 24 directions `𝒟` yields a
   norm-n point whose residue mod 9 is not a unit multiple of any `D∈𝒟`. Same proof/transfer pattern.
3. *(§§2–6, external theorem about models)* In a signed model R of U with an infinite prime P and one point of
   `NQ=P` in the Lipschitz order, the shadows of all norm-P points are dense in
   `S³ × ∏_ℓ {q∈O(ℤ_ℓ): Nq=P_ℓ}`.

### What I checked, and how
* **§1 basic tool.** `B v B̄ = 2(b·v)b − 3v` for pure sign triples (verified symbolically by hand and on 200 random
  integer instances); content of `B v B̄` divides 9 and is prime to 3 when `b·v≢0 (3)`; the eight sign triples span
  `𝔽₃³`. Correct.
* **§1 factor exchange.** The 32 Lipschitz elements of norm 3 are exactly units × the four pure sign triples (up to
  sign); for every residue `Q mod 3` with `3∤NQ` and every pure B there is exactly one pure `±B′` with
  `B Q B̄′≡0 (3)` (exhaustive, 48·4 cases). The mod-4 step (`B″≡±B (4)` ⇒ `B″=±B`) is immediate. The contradiction
  is drawn at the LE₁-minimal point, not at a finite iterate: correct in a nonstandard model.
* **§1 escape.** 𝒟 has 24 members up to sign, with 24 distinct directions = all non-isotropic points of `ℙ³(𝔽₃)`;
  each D normalizes the Lipschitz order (exhaustive check `D̄ X D ∈ N(D)·O` on the basis); the identity
  `Q′D̄ = B W B̄/3` and divisibility of the numerator by 3 are correct; `9|g` under the contradiction hypothesis,
  so the direction mod 3 is preserved and g strictly drops. Guards: fails at `n=1`, at exact multiples of D
  (`n∈{t²,2t²,4t²}`), as it must.
* **∀E₁ form and transfer.** Both sentences have open guards and outputs bounded by n with bounded quotient
  witnesses. LE₁ with parameters is available in `IE₁` (LE₁⇔IU₁⇔IE₁ by the reversal `χ(y)=¬φ(a−y)`), gcd/Bézout
  via `U⊆IE₁` and z79. Transfer is by `notes/z83/IE1_DECIDER.md` §10 (read, statement applicable; not re-audited).
* **[R] Ordinary falsification of the two sentences.** Parity sentence: every `n≡1 (8)`, `1<n<20000` (also `3|n`
  and squares) has a `(odd,2,2,0)` point. Escape sentence: for every `3∤n<1500`, guard ⇔ output. No counterexample.
* **§3.** Fact 1 (integrality of `BQC` is decided by the ℓ-adic shadow) uses only division by ordinary integers.
  Fact 2: the lattice `O(ℤ[1/ℓ]) ∩ g⁻¹O(ℤ_ℓ)` has covolume 1 and integral norms; ball of radius `√2` in `ℝ⁴` has
  volume `2π²>16`: norm 1 exists. Fact 3 is Kneser strong approximation for `S={ℓ}` with the real place in the
  target; the congruence-subgroup statement follows by intersecting with an open set. Torsion-freeness mod 5: fine.
* **§4 (double-orbit lemma; self-contained replacement for Ratner/Margulis–Tomanov plus a Mozes–Shah-type step).**
  Checked as written: syndetic returns; bounded powers of an upper-triangular element with unit diagonal in a
  discrete torsion-free group; the row/column normalisation to `[[t,0],[c,1/t]]`; B-minimality through the
  Γ-action on `ℙ¹(F)×K` (forbidden γ form one coset of a solvable stabiliser, closure has empty interior in
  `SU(2)`); transversal isolation ⇒ finitely many compact orbits with finite fibres and commensurable
  stabilisers; non-isolated case: non-unipotent `δ_j` can be arranged, the conjugate `U(s)δU(−s)` has corner
  `b+(d−a)s−cs²`, the scaling `λ_j` gives `U(αt+βt²)` with `(α,β)≠0`, the image contains arbitrarily large balls
  (`1+3ℤ₃⊂(ℚ₃^×)²`), syndetic visits then give `{z₁}×X₂` and the product. I also checked that the statement agrees
  with the orbit-closure classification those theorems give (intermediate subgroups between `ΔG` and
  `G×G×K×K`). No gap found.
* **§5.** Under the finiteness hypothesis, for each odd `ℓ≠3`, `B(AQ_ℓ⁻¹)B⁻¹=(BAC)(BQ_ℓC)⁻¹` is bounded on `Γ_ℓ`,
  hence on `SL₂(ℚ_ℓ)` by cocompactness, hence `AQ_ℓ⁻¹` is scalar; so `N(A)` is a unit at every odd prime, A
  primitive of norm 1, 2 or 4, i.e. `A∈±𝒟`, contradicting escape at 9. The rationality of the projective scalar
  and the ℓ-adic bound on `Γ₃ A_i Γ₃` are correct.
* **§6.** Double cosets ↔ diagonal orbits, commensurator ⇒ projectively rational (finite-index subgroup spans the
  rational algebra; Skolem–Noether), openness of `(a,b)↦a⁻¹b`, and the final move `B B₀ Q C` (integral at 3,
  prescribed mod m, prescribed real cap) are correct. The 2-adic factor is handled with exact local points.
* **[R] Comparison ring.** `ℤ+tℚ[t]`, `P=t²+1` (prime): every norm-P shadow is a Lipschitz unit. Hence density
  fails without LE₁; in the note the only step failing there is escape at 9 (the vector gcd `t` is 3-divisible
  forever). The solver adopted this in §2; it is a scope control, not part of the proof.
* **[R] Ordinary sanity of the statement.** For `p=2003, 4001, 6007` all classes of the local spheres mod 9
  (648) and mod 5 (120) are hit; mod 8 exactly the 256 classes that lift to 2-adic points are hit (the other 256
  classes with `N≡p (8)` have `N≡p+8 (16)`); this is why "compatible" must mean "residue of a local point" (E2).

### Requested edits at pin 1 (posted to `PARITY.review` 01:00 UTC)
* E1. §0 "forces both parities": §1 proves only the parity-2 type from a nontrivial point.
* E2. §2 "compatible congruences": define as residues of actual local points of (1).
* E3. Name the sources for LE₁-with-parameters and gcd/Bézout in `IE₁`; say §2 is an external model theorem.
* E4. Cite strong approximation with the real place in the target.
* E5. (optional) Theorem holds for any `n>0` prime to all ordinary primes with a non-proportional point.
* E6. Triage: positive necessary test for U-models rather than BARRIER-BROAD; director decides.

### Why this is not ES, and what remains
The theorem gives fixed real caps and fixed ordinary congruences for four-square points; it gives no exactly
vanishing coordinate, hence no ternary point of the missing type (`notes/z110/QUAD.md` §18), no certificate `(G)`,
no quadratic nonresidue and no ES statement. It does not exclude an all-squares prime in a U-model.

## Round 2 — pin 2 `15c542041def206e1d0464f1c3737901be9cde35` (01:14–01:25 UTC)

**Verdict: ACCEPT.** Delta `3fef16062..15c542041` is one file, +6/−4 lines; `git diff --check` clean on the scoped
range since base. E1–E4 of round 1 are resolved (Result wording; compatibility = actual local point; LE₁ source and
"external theorem" header; Kneser–Platonov with the real place in the target). §§4–6 are byte-identical to pin 1.

* **New claim (§1, "two-way move when n≡1 (3)").** For `n≡1 (24)` and a supplied point with ≥2 nonzero
  coordinates, points of both mod-4 types (all four position patterns, odd coordinate first) exist.
* **Check.** (i) For `n≡1 (3)` a point has 1 or 4 coordinates prime to 3. If every point had exactly one, the
  vector gcd of the other three is positive (nontriviality) and divisible by 3 at its LE₁-minimum; the basic tool
  lowers it: contradiction. (ii) With all four coordinates prime to 3, fix one coordinate and choose signs
  `b_i v_i≡1 (3)` on the other three; `v↦2(b·v)b/3−v` is an integral reflection. (iii) If the fixed coordinate is
  even, `(b·v)/3` is odd and exactly the two moving even coordinates toggle `0↔2 (4)`; if it is the odd one, nothing
  changes mod 4. The three even-fixing moves are all applied to the same base point (the image can lose the
  all-nonzero property), which is enough to reach both types from either. Correct; `∀E₁` form as before.
* **[R] Ordinary replay.** All 1999 integers `n≡1 (3)`, `n<6000`, with a nontrivial point have an all-nonzero-mod-3
  point; for those with `n≡1 (8)` the three moves from it give both types.
* **Residue (optional).** The literal list of transferred guards in §1 still displays two sentences, not the third.
  E5 (generalisation off primes) and E6 (triage wording) are left to the author/director.

## Coverage and limitations
* Independent (own derivations and own exact-integer scripts in `RPARITY-scratch/`, not committed): all of §§1–6.
  The note has no computational claims, so there is no same-engine replay.
* Checked for applicability only, not re-audited: `notes/z83/IE1_DECIDER.md` §10 (conservation),
  `notes/z79/IE1_BASE.md` §4 (Bézout in U), Kneser strong approximation, Minkowski, Skolem–Noether.
* Not checked: priority/novelty (none is claimed).
