# REVIEW_PARITY — independent hostile audit of `notes/z111/PARITY.md` (z111, paired review)

Reviewer: Claude (Opus-family), cross-lab to the Astra investigator `z111-parity`; reviewer name RPARITY.
Base `0421c518db074e47580d6bcfcd2d5f2c0c8d274a`. I read only the solver's public files (`PARITY.live`, `.leads`,
`.ready`, `.done`, the pinned note via `git show <sha>:notes/z111/PARITY.md`) and the cited repository sources.
No other reviewer's report was read. Reviewer-originated mathematics is marked **[R]** and is limited to
falsification tests and one comparison ring; it is not part of the audited proofs.

ES remains OPEN. Nothing reviewed here claims ES, ES for large primes, a nonresidue theorem, or an `IE₁` decision.

**Final author pin: `46b34f7ccd39fdb3fa87d82660fe10a8f7bf8f6b` (pin 7; director closure in `PARITY.done`, 02:38 UTC,
after a provider interruption of the solver). Final verdict: ACCEPT for §§1–8 and §10 rel. §9 as PROVED rel. the
stated inputs; ACCEPT for §9 on one full hostile pass with no gap found, subject to the limitation stated in
round 5 (long self-contained entropy/shearing proof; second independent audit and outside expert/literature check
owed before promotion). No REVISE or REJECT item is outstanding on the mathematics. Outstanding: (i) triage wording
(positive necessary tests for U-models rather than BARRIER-BROAD) is the director's call; (ii) unused leads exist
only in the control files and in "Leads inventory" below, since the solver could not add them to the note.**
Coverage is cumulative: round 1 audited pin 1 in full; rounds 2–7 audited each delta in full; the seven commits are
linear, each touches only `notes/z111/PARITY.md` (+415 lines in total), and `git diff --check` is clean on
`0421c518d..46b34f7cc`.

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

## Round 2 — pin 2 `15c542041def206e1d0464f1c3737901be9cde35` (01:14–01:21 UTC)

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

## Round 3 — pin 3 `c910a6af1d67d62698c73cf5d6a1e0ca50cac6ef` (01:36–01:40 UTC)

**Verdict: ACCEPT.** Delta `15c542041..c910a6af1`: one file, +51/−3 (Result/STATUS-delta wording, third displayed
search in §1, new §7); `git diff --check` clean on the scoped range since base. §§2–6 unchanged.

* **New claim (§7).** For every norm-P point `Q₀` and each fixed ordinary `ε>0`, density in (1) holds among points
  Q with `B Q₀ = Q C`, B, C integral, `NB=NC=m≤P^ε`.
* **Check.**
  (a) *Alternative for a move-closed family T.* §5 and §6 use only the moves of §3.1 at odd ordinary primes, so
  both run inside T: either T is dense, or every `Q∈T` is projectively one `D∈𝒟` at all odd ordinary primes.
  (b) `T={Q : (7) with m/P^ε infinitesimal}` contains `Q₀` and is closed (`fUB`, `fV̄C`, norm `f²m`).
  (c) For `Q∈T` with `Re(QD̄)=t`, `Im(Q_rD̄)` is a scalar times a rational vector of length² `N(D)P_r−t_r²=0`,
  hence zero at every odd ordinary r. Correct; no anisotropy over `ℚ_r` is used.
  (d) *Peeling (8).* `QD̄=B W₀ B̄/m`, so the scalar part is automatic; the search is `E₁` with bounded witnesses.
  At the LE₁-minimal `g′` with `m<H` and `ℓ|g′` an ordinary A of norm ℓ with `AwĀ≢0 (ℓ)` exists (kernel lattice
  of index `ℓ²`, Minkowski with radius² `2ℓ`), `AQ(D⁻¹ĀD)/ℓ` is integral, `m′=ℓm<ℓH`, `(m′,M)=1`, content
  `g′/ℓ`: contradiction. `∀E₁`, transferred as in §1.
  (e) *Simultaneous use.* `M_i` is prime to `ℓ_i`; all outputs lie in T; by (c) `ℓ_i|g′_i`, so `m_i≥H`; the `m_i`
  are pairwise coprime divisors of g, so `H^{k+1}≤g≤2√P`, impossible for `H=⌊P^{1/k}⌋`, P infinite. Only `k+1`
  instances of one scheme are used; no induction over the external family T.
* **[R] Replay.** For `ℓ∈{3,5,7,11,13}` every nonzero pure residue w has a Lipschitz A of norm ℓ with
  `AwĀ≢0 (ℓ)` (exhaustive). (8) holds on 103 random ordinary instances by exhaustive search over B.
* **Scope.** The intertwiner norm is bounded by `P^ε` for each fixed ordinary ε, not by an ordinary integer; no
  single witness for all ε; no exact zero coordinate. [R] remark: §7 applied to T = all points gives §2 without
  the escape at 9 (not needed for the verdict).

## Round 4 — pin 4 `c8293a745c1fc808d3fe0de41506a8081e78a907` (01:51–02:01 UTC)

**Verdict: ACCEPT.** Delta `c910a6af1..c8293a745`: one file, +78/−5 (§0 Result/Label/Scope/STATUS-delta wording, one
sentence at the end of §7, new §8); `git diff --check` clean on the scoped range since base. §§1–6 unchanged.

* **New claim (§8).** P an infinite prime of a U-model with a supplied triple `v₀·v₀=P`, and `−P` a square modulo
  infinitely many ordinary primes `ℓ≡1 (4)` (true at a hypothetical all-squares prime by `notes/z110/QUAD.md` §4,
  whose statement I read). Then for each fixed ordinary `ε>0` the real directions of the integral triples
  `B v₀ B̄/m`, `m=NB≡1 (4)`, `m≤P^ε`, are Zariski dense in the sphere. For `P≡1 (8)` all of them have the type of
  `v₀` (one odd coordinate of B ⇒ rotation ≡ diagonal ±1 mod 4): no second type is produced.
* **Check, by subsection.**
  *Bookkeeping.* "Some (9)-point with `m≤P^{1/k}` has `v/√P` in a rational ball whose closure misses Z" is a
  first-order sentence with parameters, false in R, hence false in every elementary extension. All points used
  later have norm `≡1 (4)` and cumulative norm ≤ ordinary·`P^{2/(3k)}`.
  *8.1.* (10) from `B_nE=[ℓⁿa,b]`; `v_n=E_n diag(λ,−λ)E_n⁻¹` integral; segments `E_j diag(ℓ^{j−i},1)E_i⁻¹`; the
  bounded-direction test is vanishing of one matrix entry; bounded rational images are finite; a repeated real
  value lies on a rational axis; hence an infinite real ray meets each real point finitely often.
  *8.2.* `g=content(u×v)>0` by primality, `g²≤dP`; `−d` is a square mod q because `v_q∝u`; `A=s+tu` of norm
  `q^h` from a principal power of a prime above q in `ℤ[√−d]` (`q∤2d`); if `q^h|g` both `Ad(A)v`, `Ad(Ā)v` are
  integral and one of them lowers the content by exactly `q^h` (in u's eigenbasis w is off-diagonal with a unit
  entry, A is `diag(unit, valuation h)`). (11) by LE₁ as for (8), `∀E₁`, transferred. With `8k+1` primes and
  `H=⌊P^{1/(8k)}⌋` not all `m_i≥H`; an output with `m<H` has `q^h∤content(u×v′)`, i.e. `v′_q` not parallel to u.
  *8.3.* All rays finite ⇒ rational axis u for the real point and `v₀,ℓ∝u` at every split ℓ ⇒ one peeling gives an
  infinite ray. Tail of an infinite ray maps whole components to whole components; a recurrent component has
  infinitely many rational stabilisers, hence one of small angle and infinite order (rational trace of a finite-
  order rotation is an integer), hence is a circle with rational axis u; return rotations send u to ±u; a return
  `D=B_jB_i⁻¹` fixing u has eigenvalue valuations `(j−i,0)` on the two eigenlines of u; `Ad(D^r)v_i` stays
  integral (geometric-sum identity) and converges ℓ-adically to a multiple of u; the ultrapower point w has
  `w_ℓ∝u`, intertwiner norm `≤P^{1/(3k)}`, real point on the circle.
  *8.4.* `D^r≡1 (qⁿ)` keeps the n-th q-move legal, so Z contains the image of the whole circle; Z has finitely
  many circles of positive radius, so `±Ad(B_n)u` is finite on both q-rays and `w_q∝u` for every split q. A second
  peeling (reserving ℓ) produces a point of the same kind with some `w′_q` not parallel to u: contradiction.
* **[R] Replay.** Rays for `(p,v,ℓ)=(1009,(28,15,0),5)`, `n≤3`, and `(1013,(22,23,0),13)`, `n≤2`: every Lipschitz
  B of norm `ℓⁿ` with `B(v+λ)≡0 (ℓⁿ)` gives an integral triple, consecutive steps are integral of norm ℓ. The
  A/Ā alternative is exhaustive for six axes u and all split `q≤41`.
* **[R] Scope control.** In the ℤ-ring `ℤ+tℚ[t]`, `P=t²+1`, every triple of norm P is `e+t·w` with e a signed
  coordinate vector and `w∈ℚ³` a unit vector orthogonal to e; all real directions lie on `xyz=0` although `−P` is
  a square modulo every `ℓ≡1 (4)`. So §8 needs U, and the only step unavailable there is (11).
* **Wording requests (no verdict impact).** W1 exceptional set in 8.3 should name same-component non-preserving
  steps and preimages of point components; W2 state `q∤2d` and the definition of h in 8.2; W3 say the density is
  inside the `m≡1 (4)` subfamily and the "same type" remark is for `P≡1 (8)`.
* **Why not ES.** Same-type ternary directions only; the missing type of `QUAD` §18 (equivalently a certificate
  `d≡3 (4)` with `−P` square mod d) is not produced, so an all-squares prime in a U-model is not excluded.

## Round 5 — pin 5 `bde8c75be9aa918edfec1c52e2c3af86d42d27a5` (02:04–02:15 UTC)

**Verdict: ACCEPT on one full hostile pass (no gap found), with the explicit limitation that §9 is a long
self-contained entropy/shearing argument which I verified once; a second independent audit of §§9.3–9.5 before any
promotion is appropriate. Clarifications C1–C8 requested (text only).** Delta `c8293a745..bde8c75be`: one file,
+130/−3 (§0 wording, new §9); `git diff --check` clean on the scoped range since base. §§1–8 unchanged.

* **New claim (§9).** `P≡1 (8)` infinite prime of a U-model, a supplied triple `v₀`, and a set 𝒮 of ordinary primes
  `q≡1 (4)` with `−P` a square mod q and `#{q∈𝒮: q≤M}≥M^δ` for all large ordinary M (true at an all-squares prime).
  Then for each fixed ordinary `ε>0` the triples `B v₀ B̄/m`, `m=NB≡1 (4)`, `m≤P^ε`, are dense in
  `S² × ∏_r {w∈ℤ_r³: w·w=P_r}`, with the type and odd position of `v₀` at 2.
* **Check, by subsection.**
  *9.1.* The closed shadow set Y is stable under ordinary norm-q moves; if a split direction is rational, one
  peeling (§8.2) and the infinite compact closure of `Ad(D^n)` (acting freely on a non-parallel vector) give
  uncountably many ℓ-directions, hence an irrational one.
  *9.2.* `X=Γ\(G×Z)≅V\(K₀×Z)` is compact; T (right multiplication by `diag(ℓ,1)`) and the `T_q` are well-defined
  homeomorphisms preserving the frame set 𝒴, commuting with right G and with each other.
  *9.3.* Equal two-sided names force the relative matrix to be diagonal mod `ℓ^{n+b}`; a collision among the
  `≥ℓ^{δn/5}` images `T_q y₀` gives an ordinary quaternion `D_n` of norm `q₁q₂` and height `≤ℓ^{n/5}` commuting with
  the direction mod `ℓ^{n+b}`; consecutive `D_n` commute exactly, share a rational axis, and that axis is then
  parallel to the direction: contradiction with irrationality. Hence positive topological entropy of the name
  shift and an invariant measure with `h(T,𝒫)>0`. Inequality (14) (`h≤H(𝒫₁|ℬ)`, ℬ = `U_{−b}`-orbits) by the chain
  rule, since first column, determinant and Z at time i are functions of the initial ones and earlier labels.
  Averaging over the commuting `T_q` and upper semicontinuity give μ with positive entropy, invariant under all `T_q`.
  *9.4.* Leafwise conditionals `ν_{x,j}` satisfy `ν_{T_q x,j}=ν_{x,j}`; `∫−log p_{−b}dμ=H(𝒫₁|ℬ)>0`; the frequency
  of scales with inner-ball mass `>1/4` tends to 0 as `L→∞` on a set of positive measure; Lusin set K with
  reverse-martingale control.
  *9.5.* Among `≥ℓ^{δN/2}` mutually close images `T_q x∈E`, the relative matrices are conjugate to non-scalar
  ordinary quaternions of norm `q₁q₂`, so their depth is `≤N+2`; the subgroups `{d≡1 (ℓ^j), c≡0 (ℓ^{2j})}` have
  successive index `≤ℓ³`, so `≥δN/6` depths occur and one has two good scales; on one shell
  `ℓ^{−(4L+6)}≤|(1−d)t−ct²|≤1` while the rest of `U(−t)hU(t)` tends to the identity; equal parent measures give
  equal unit-ball conditionals at the two sheared points; in the limit `ν_{z,0}` is invariant under `sℤ_ℓ`,
  `s≠0`: an open unipotent piece in 𝒴.
  *9.6.* Expansion by T gives a full unipotent orbit; §4 one-factor minimality on `Λ\(SL₂(ℚ_ℓ)×SU(2))`, strong
  approximation and local transitivity (odd primes: cyclic basis; 2: the intertwiner `(P−wv)/(2P)` of norm
  `≡1 (4)` corrected by `t+sv`) give every patch.
  All displayed inequalities and each implication were verified; the structure matches the low-entropy method
  (equal leafwise measures along commuting measure-preserving maps; exceptional returns excluded by the
  discriminant bound).
* **Clarifications requested.** C1 `T_q` is not an isometry of Z (not used, but say so); C2 K inside the good set
  for conditional measures; C3 depths `≥j₀→∞` and `b′→0` as the threshold shrinks; C4 two-sided name count and
  symbolic variational step; C5 Y as closure of the union over `η<ε`; C6 (12) concerns ordinary M only, and the
  theorem has a finitary ordinary corollary ("from every triple, by conjugations of norm `≤p^ε`, every fixed patch"
  for large primes with enough small split primes) which I cannot match to a published statement — no novelty
  claim, natural target for the second audit; C7 PGL₂ vs SL₂ in 9.6; C8 list the entropy inputs in the Label.
* **Why not ES.** Density is inside the supplied type and odd position. At an all-squares prime the other type is
  excluded by `QUAD` §18 with K, so no contradiction arises; no certificate `(G)`, nonresidue or ES statement.

## Round 6 — pin 6 `e0b0374402ea9ef101f3176e6700619084074972` (02:18–02:25 UTC)

**Verdict: ACCEPT (delta), with the standing §9 limitation of round 5.** Delta `bde8c75be..e0b037440`: one file,
+20/−12 (clarifications in §§8–9, new §10); `git diff --check` clean on the scoped range since base.

* W1–W3 and C1–C8 are resolved in the text. The reworded count in §9.3 is correct: if `N(n)<⌊ℓ^{n/5}⌋^δ−1` for
  all large n, collisions occur at every large n and the rational-axis contradiction follows; hence the bound holds
  for unbounded n and subadditivity gives positive topological entropy of the name shift.
* **§10 Corollary (finite form).** For fixed ordinary `ε,δ,M₀,Ω,m` there are ordinary `M₁,p₀` such that in every
  U-model (including ℕ), at every prime `p>p₀`, `p≡1 (8)`, with the lower bound of (12) for `M₀≤M≤M₁`, every triple
  reaches every compatible same-type pattern mod m inside Ω by a conjugation of norm `≤p^ε`, `≡1 (4)`. Ultraproduct
  proof checked: P infinite prime, (12) for all ordinary `M≥M₀`, local point for the constant pattern by
  compactness, §9 with a smaller rational exponent and a rational patch with closure in Ω, Łoś. Correct rel. §9.
* **§10 Disjunction in U.** Failure of the finite split test (δ=1/2, `M₀` from PNT in `1 mod 4`) gives an ordinary
  `q≤M₁`, `q≡1 (4)`, with P a nonresidue mod q, hence `(G)_b` by `notes/z110/RISE.md` Prop. 1.1 (statement read
  and applicable above an ordinary bound). Otherwise the §9 conclusion from a supplied triple. Correct rel. §9.
* **[R] Adversarial ordinary test** (not a proof): triples `(a,Q^k b′,Q^k c′)` with Q the product of small split
  primes make all small-prime moves rotations about one axis; blocking every such prime up to norm `p^ε` requires
  `Σ_{q|Q} log q ≤ log 5/(2ε)`, so only boundedly many primes can be blocked — consistent with the corollary and
  with the coprime-peeling count in §8.2.
* **Edits requested in §0.** Z1 Result/Label omit §10 and its inputs (RISE §1, PNT in progressions); Z2 Review
  line should name the second report commissioned by the director; Z3 STATUS delta must not read as covering the
  opposite type or as an ordinary bound on m.

## Round 7 — pin 7 `46b34f7ccd39fdb3fa87d82660fe10a8f7bf8f6b` (02:29–02:37 UTC)

**Verdict: ACCEPT (delta), with the standing §9 limitation of round 5.** Delta `e0b037440..46b34f7cc`: one file,
+14/−12 (§0 Label/Scope/Review, precision edits in §§9–10); `git diff --check` clean on the scoped range since base.

* Z1–Z3 resolved. The new "Ordinary dynamics proposition" (arbitrary local units `P_r`, a closed set Y of one
  type invariant under all legal norm-q moves, one irrational ℓ-direction ⇒ Y is the whole type-restricted
  product) is exactly what §§9.2–9.6 prove; it contains no nonstandard hypothesis. V-invariance of Y follows from
  legality of all unit multiples of a move and both orientations.
* Checked constants: Markov bound for the Lusin set; order of choices `ρ→(L,K,E,J)→M>4L+6→N`; `|b′|≤ℓ^{−M}` below
  the shear lower bound `ℓ^{−(4L+6)}`; `δN/6−2ρ(N+2)>M+J+L+2`; unit scalar for the normalisation;
  discriminant `−4‖Im(B̄₁B₂)‖²`; `P≡1 (8)` in §10 from the `5 mod 8` exit of RISE Prop. 1.1.
* **[R] Literature-class cross-check (plausibility only).** For `S={ℓ,q}` the space is a compact S-arithmetic
  quotient of the definite quaternion group by an irreducible lattice with two commuting rank-one tori; "invariant
  measure of positive entropy ⇒ unipotent invariance" is the conclusion of the Einsiedler–Lindenstrauss low-entropy
  method for products of rank-one groups. §9 is a shortened argument that uses many primes q for positive entropy
  and for good shear scales. I did not verify §9 by citing that theorem; I verified the argument as written.
* **Leads inventory at this pin** (public `PARITY.leads`, L1–L16): in the note — L3, L4, L11, L13, L14. Not in the
  note — L1, L2, L5, L6, L7, L8, L9, L10, L12, L15, L16 (negative or open). I asked for a closing section recording
  them before the final pin.

## Final coverage at `46b34f7ccd39fdb3fa87d82660fe10a8f7bf8f6b`

| Section | Claim (scope) | Label as audited | Verdict |
|---|---|---|---|
| §1 | three `∀E₁` searches in U: parity-2 point (`n≡1 (8)`, `3∤n`, nontrivial point); both types (`n≡1 (24)`); escape at 9 | PROVED rel. z83 §10 conservation, Bézout | ACCEPT |
| §§2–6 | infinite prime P with one four-square point: shadows dense in `S³×∏_ℓ` local shells | PROVED rel. §1, strong approximation, Minkowski, Skolem–Noether; §4 self-contained | ACCEPT |
| §7 | same density from any `Q₀` by intertwiners of norm `≤P^ε` | PROVED rel. §§3–6 and search (8) | ACCEPT |
| §8 | triples: Zariski-dense real directions by conjugations of norm `≡1 (4)`, `≤P^ε`, under infinitely many split `ℓ≡1 (4)`; same type | PROVED rel. search (11), class-group finiteness, an ultrapower | ACCEPT |
| §9 | triples, `P≡1 (8)`, split supply (12): density in every compatible patch of the supplied type and odd position | PROVED rel. §§3.3, 4, 8.2 and ordinary entropy theory | ACCEPT on one pass; second audit and expert check owed |
| §10 | finite uniform form (also an ordinary statement in ℕ); in U either `(G)_b` or the §9 conclusion | PROVED rel. §9, RISE Prop. 1.1, PNT in progressions | ACCEPT rel. §9 |

* **Independent vs same-engine.** The note has no computational input. Everything above was re-derived by me;
  the finite sub-claims were replayed with my own exact-integer scripts (rounds 1–4). No same-engine replay exists
  or was needed. Inputs read for applicability only are listed under "Coverage and limitations".
* **Hypotheses actually used.** U enters only through the bounded searches of §1, (8) and (11) (LE₁ in `IE₁`, then
  `∀E₁` conservation) and division by ordinary integers; primality of P only through "prime to every ordinary
  prime" and non-proportionality to a rational axis (`P≠d t²`); the all-squares hypothesis only to supply a triple
  and the split primes.
* **Why this is not ES, and what remains.** All conclusions concern fixed real caps and fixed ordinary
  congruences. For triples they stay inside the supplied mod-4 type. The missing type at a prime `≡1 (8)`
  (`notes/z110/QUAD.md` §18: equivalently `d≡3 (4)` with `−P` a square mod d) is not produced, so no certificate
  `(G)`, no nonresidue, no exclusion of an all-squares prime in a U-model, and no statement about ES or its
  provability in `IE₁`. The ordinary corollary of §10 is an unrefereed internal statement with no priority claim.
* **No promotion without:** the second audit of §9 agreeing, and the outside literature comparison the note
  itself says is owed.

## Leads inventory (public `PARITY.leads`, L1–L16)

In the final note: L3 (§1), L4 (§§2–6), L11 (§7), L13 (§8), L14 (§§9–10). L1, L2, L6, L7, L8, L10 are recorded in
`PARITY.leads` (archived by the director under `incident-PARITY2/`) as stalled or retired, with their gaps.
At the director's request the substance of five unused leads is recorded here. **They are the solver's
unreviewed, unfinished suggestions, not theorems; I did not verify any of them.**

* **L5 (retired as standalone).** View a norm-P quaternion through its left and right projective lines over
  `k=R/P`; equality of the two lines means trace zero (by size), i.e. a triple. On a generic line with no ordinary
  stabiliser two distinct rational-Hecke orbits can be exchanged freely, so the ordinary action alone forces no
  fixed point. The rank-four patches of §§2–7 are also compatible with squares `P=m²` and with finitely many
  conditions `[P/d]_{2^r}=1` when m is a high power; an extra descent using primality or a growing datum is needed.
* **L9 (open).** Moving weak approximation: §5 excludes rational directions via one prime plus support at all
  other odd primes, so each fixed patch is forced by a finite covering of the compact adelic shell; for a PA
  initial segment C of R this should give C-relative finite certificates. Open: push effectivity beyond the cut,
  ideally to scale `√P` for one coordinate (which is what an exactly vanishing coordinate would need).
* **L12 (retired).** Abelianisation of the quaternion unit groups modulo `2^k` (`K₁` of Lipschitz units together
  with ordinary units) kills the parity class; a finite check for `k=2,3,4` was reported from scratch only, with
  norm compatibility needed modulo `2^{k+1}`. Congruence-level `K₁` of the non-maximal order already admits strong
  approximation by stabilised ordinary units, so no parity obstruction or forcing comes from this side.
* **L15 (open).** Fractional Hecke powers: under all-squares the class `λ_q` of a split prime in
  `Pic(R[√−P])` has arbitrary dyadic roots, while `λ_q` acts on embeddings by the q-rays (entropy `log q` on the
  framed shift). A continuous root on the same shift would meet dimension/periodic-point restrictions, but the
  arithmetic root acts through a nonstandard ideal of size `≳√P` and need not be continuous or single-valued on
  shadows; the suggestion is to look for an algebraic joining instead.
* **L16 (retired as direct route).** Lifting to `q²P` with `q≡3 (4)` non-split gives primitive triples of type 2;
  the local condition "q divides all coordinates" would descend to P, but crossing the q-tree to the imprimitive
  locus costs an odd q-valuation and toggles the type back. Ordinary weak approximation from these moves cannot
  repair this.

No result that reached pin quality was left out of the note. The solver's last `.live` (02:28 UTC: quartic roots at
a moving modulus from a binary frame of determinant P with square off-diagonal) was an unstarted direction, not a
result; per the director it is not reconstructed here.

## Coverage and limitations
* Independent (own derivations and own exact-integer scripts in `RPARITY-scratch/`, not committed): all of §§1–10 (§§9–10 by derivation only; no numerical content).
  The note has no computational claims, so there is no same-engine replay.
* Checked for applicability only, not re-audited: `notes/z83/IE1_DECIDER.md` §10 (conservation),
  `notes/z79/IE1_BASE.md` §4 (Bézout in U), `notes/z110/QUAD.md` §4 (odd order of P mod m at an all-squares prime), `notes/z110/RISE.md` Prop. 1.1 (flat exits),
  Kneser–Platonov strong approximation, Minkowski, Skolem–Noether, finiteness of class groups of quadratic orders.
* Not checked: priority/novelty (none is claimed).
