# REVIEW_UNITS2 — independent hostile audit of `notes/z110/UNITS.md` (z110, second reviewer)

Reviewer: Claude (other lab than the author, Astra). One scoped audit, 15 Dec 2026, 21:02–21:11 UTC.
Reviewed pin: `6224c10b2d234250209679dd952ef1d51caf7e55` (campaign/z110-units), `notes/z110/UNITS.md` §§0–5, 137 lines.
Ancestry from `8167c131b`: OK; scoped diff = that one file only (no scripts, no data); `git diff --check` clean.
Direct inputs audited for applicability at their pins: `5a54c535f:notes/z110/HOLZER.md` §1, `03abc1e43:notes/z110/BRAUER.md` §7
(both pins are ancestors of campaign/z110 and the two files there are byte-identical to the pins; they are **not** in the tree
of the reviewed pin itself, so the note's pointers resolve only after integration).
Independence: I read no other reviewer's report or review file for UNITS, HOLZER or BRAUER, and no failed/suspended work.

## Verdict

**ACCEPT — the proof is correct relative to its stated inputs; label "PROVED rel. the inputs" stands. No MUST fix.**
Five SHOULD items (exposition and export wording) below. ES is untouched; nothing here is an ES result.

Exact statements I confirm (R any signed model of U, F its fraction field, K the ordered real closure; L a **fixed ordinary**
number field, O its integers, B=O⊗R):
1. Extension gives isomorphisms `Cl(O)→Pic(B)` and `O^×/(O^×)^k→B^×/(B^×)^k` for each fixed ordinary k≥1. External
   statements, one field at a time. Not claimed and not true in general: `O^×→B^×` surjective, or B^× finitely generated.
2. For each fixed ordinary odd prime l with `l∤|Cl(ℤ[ζ_l])|` (l=3 included), U proves
   `∀x,y,z (xyz≠0 → x^l+y^l+z^l≠0)` in signed form; hence so do IE₁⁻, IE₁, IE₂ (U ⊆ IE₁⁻ ⊆ IE₁ ⊆ IE₂, `IE1_DECIDER` §10),
   and likewise for ordinary multiples of l. A schema over l, not one sentence with variable l.

## What was checked, line by line (independent re-derivation)

**Inputs / applicability.**
* BRAUER §7, integral-closure paragraph only: re-derived. F∩ℚ̄=ℚ (normality of Bézout R + root bound + discreteness), so
  E=L⊗F is a field with d distinct embeddings in K(i); trace duality puts integral elements in δ⁻¹B; reduction to ordinary
  coordinates mod δ^d shows they lie in B. Uses only: R normal Bézout, discretely ordered, remainders by ordinary integers.
  Prüfer follows from the classical integral-closure theorem (not re-proved). The Brauer parts of §7 are not used by UNITS.
* HOLZER §1: re-read the proof. It is stated for an arbitrary invertible d×d matrix over K with d ordinary, and the proof
  (rational metric within factor 2, fixed-rank Gram LLL in U, bounded reduced basis, Minkowski for the closed cube as one RCF
  sentence with a finite disjunction) has no standardness hypothesis on M. UNITS applies it to the embedding matrix of an
  R-basis of I with rows divided by arbitrary positive `t_σ∈K`; |det| = (ordinary constant)·D(I) because both rows of a complex
  pair carry the same t and ∏_σ t_σ=1. Applicable. `IE1_ALGO` §4/§4.1 (LLL as one IR use, Gram version) and `IE1_BASE` §4
  (Bézout, division) were read for statement match only, not re-audited.
* Classical external facts taken as cited, not re-proved: finiteness of Cl(O); Hilbert class field of ordinary ℚ(ζ);
  Kronecker; Shepherdson; Minkowski; Prüfer closure theorem. All are used over ordinary objects only — confirmed.

**§1.** D(I) well defined (f.g. torsion-free over Bézout is free; rank d; R^×=±1). Multiplicativity via localisation at
maximals of R (B_m semilocal ⇒ invertible ideals principal) — correct. (1) and its lower bounds (`D(I) | N(x)`) — correct.
`D(J)≤C^d` ⇒ D(J)=m ordinary, `mB⊆J`, `B/mB=O/mO` ⇒ J extended: correct, gives surjectivity on Pic. Unit balancing
(`u=x^h/δ`, finite list of ordinary ideals of norm ≤C^d, constants independent of t **and of the model**) — correct.
Injectivity on Cl (balance the generator, contract modulo a common ordinary multiple) — correct. Unit map: surjective by
balancing `|σ(ε)|^{1/k}` (product 1 since N(ε)=±1), injective since a bounded k-th root is ordinary — correct.
Pair balancing: targets are positive because E is a field — correct.

**§2.** `B/λ^jB=O/λ^jO` for ordinary j; bar commutes with conjugation of K(i)/K in every embedding (a root of unity ω in
K(i) has ω·conj(ω)=1). Coprime products: `(b_j,t)^l=b_jB` checked at each valuation ring B_P; then uses both surjectivity
and injectivity of (2) plus `l∤h` — correct; `t~∏w_j` by normality. Primary units: reduction to ε₀∈O^× with
`ε₀≡w^l mod λ^l` in O is correct; this is then the classical Kummer lemma (ε₀≡c^l, c∈ℤ, mod λ^l ⊂ lO). The in-note sketch
also checks: k-th coefficient of g has λ-valuation k−1 for 1≤k<l, g≡X^l+(unit)w^{l−1}X+c mod λ, g′ a unit constant.

**§3.** gcd removal, pairwise coprimality, `l|x ⇔ λ|x`. l=3: sums of three unit cubes mod 9 are {±1,±3}. l≥5: comaximality of
the l factors; product is `(−z)^l`; `u/ū` ordinary, ≡1 mod λ, so ζ^r; congruence mod lB; coefficient comparison forces r=1,
x≡y — correct. Then 3x≡0 mod l is impossible.

**§4.** λ|x+y; exactly one index with λ²|x+ζ^jy; B_j pairwise comaximal and nonzero; `λ|w_0`, `|N(w_0)|≤|N(z)|/l`;
identity `B_1+ζB_{−1}=(1+ζ)B_0`; `η≡(−w_1/w_{−1})^l mod λ^l` (l odd, w_0^l≡0 mod λ^l); new tuple satisfies every clause of (3)
including comaximality and λ∤x′y′; indices 0,±1 distinct for l=3 too. (4): re-derived from `(a+b)^l≤2^{l−1}(a^l+b^l)` and
`|x+ζ^jy|²≤2(|x|²+|y|²)`, with ∏|σ(u_1)|=1, ∏|σ(λ)|=l — correct, orientation correct.

**§5.** `H≤T`, `T≥(2^{l+1})^d` ⇒ `H′^l≤T²≤T^l`. Normalisation preserves H (N(v v̄)=1) and |N(z)|. Coordinate bounds for
x,y,z,ε,ε⁻¹, compressed Bézout row, λ-quotients and residues: polynomial in D+T with constants depending only on l. The
induction: V(j,p) = ¬Valid(p) ∨ ∃ state in Box(D,T) [open certificate ∧ |N(z)|+j≤D ∧ H≤T] is E₁ with open Valid; base and
step hold in every model of U (the step is unconditional in j: a state always shortens), hence are U-theorems by completeness;
one IR application; V(D,p) contradicts |N(z)|≥1. No circularity (the step does not use the conclusion), no induction on a
non-well-ordered valuation, no hereditary/hypothetical use of IR. Correct.

## Independent computation (reviewer scratch, not committed; no author scripts exist, so no same-engine replay)

`uv` Python, <1 s, ulimit 2 GB: brute-force first-case comparison in 𝔽_l[ζ] for l=5,7,11,13 (all r,x,y: relation ⇔ r=1,x=y:
0 exceptions); unit cubes mod 9; per-embedding form of (4) on 2·10⁵ random complex samples for each l=3,5,7 over 6 orders of
magnitude (max lhs/rhs 0.750, 0.904, 0.950, never >1); N(λ)=l, N(1+ζ)=1, N((1−ζ^k)/(1−ζ))=1 and ≡k mod λ for l≤11;
λ-valuations of the Kummer polynomial; T-closure. These are sanity checks of identities, not evidence for the theorem.

## Falsification attempts (none succeeded)

* Consistency with Shepherdson/Smith: IOpen and IOpen+GCD models with Fermat counterexamples or trivial Pell groups do not
  contradict (1)–(2): the proof needs the fixed-rank box principle (an IR/LLL theorem of U), not only Bézout.
* Rank-2 instance of unit balancing (Pell units of every size) is directly an IR theorem — consistent.
* Looked for hidden use of well-ordering of λ-adic valuation, of nonstandard class field theory, of a moving field, of
  model-dependent constants in the box, of `t` or M being standard: none found.
* Irregular l (e.g. 37): correctly excluded; both `Pic(B)[l]=0` and the primary-unit lemma genuinely need `l∤h`.

## Issues

No MUST.

SHOULD
1. **Export wording / priority.** Via U ⊆ IE₁ ⊆ IE₂ the result is a positive answer to Smith 1993 Q5.5 and, for regular
   primes, Q5.6 *as posed in 1993* (archived text: Smith had exponent 3 only in IE₂). The note rightly makes no priority
   claim and has not checked later literature; any master-file line must keep exactly that caveat, say "for each fixed
   regular l" (schema), and should not say "answers/resolves" until priority is checked (AGENTS §3). Treat as a major
   weak-arithmetic claim for gating purposes.
2. **§5, write V once explicitly** (as above): Valid(p) contains D≥1, T≥(2^{l+1})^d, |N(z₀)|≤D, H₀≤T and all certificates;
   say that the box polynomial and C′ depend only on l, uniformly in the model (true, but it is what makes V one formula);
   say the step is proved for all j, so no cap is needed.
3. **§3 wording.** "impossible since cubing is not needed here" is garbled; say the product of the factors is `(−z)^l`.
4. **§2.** Name the classical statement used (Kummer's lemma for a unit ≡ rational integer mod l) next to the sketch.
5. **§0.** Add "Replay: none (no computation)"; note that `HOLZER.md`/`BRAUER.md` are siblings on campaign/z110, pins
   `5a54c535f`, `03abc1e43`. Triage BARRIER-BROAD is acceptable only in the sense written ("arithmetic available in every
   U-countermodel"); it is a positive tool, not a no-go.

## Coverage summary

Independent: full proof §§1–5; BRAUER §7 closure paragraph; HOLZER §1 argument and its applicability; numeric identity checks.
Read for statement match only: `IE1_DECIDER` §10, `IE1_BASE` §4, `IE1_ALGO` §4–4.1. Not covered: literature after 1993;
a fully syntactic E₁ write-out of V; Lean; the classical theorems listed above. No ES claim reviewed or made.
