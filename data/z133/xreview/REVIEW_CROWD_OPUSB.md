# Hostile cross-lab review: z133 `notes/z133/CROWD.md` at 36c72072c (Opus, B)

Reviewer: Claude Opus (side agent z133-rcrowdb), 2026-12-30. Author lane: Astra.
Object: `git show 36c72072c:notes/z133/CROWD.md` (170 lines). `git diff c4ee8cc52..36c72072c` touches only this file:
§0 Result/Label, plus a new §5 (+44 lines). There are no scripts or data to replay.
Context read: MOMENT at c35893769 (cited by §5) and at b5074d9cb (§§0–6, the compatibility target), SMOOTH §§2–3 at
64dabdfcc, REFRESH §§0–3 at d1473cfc5, and the earlier review `REVIEW_CROWD_OPUS.md` (a4bc8b252) of CROWD §§1–4 at
c4ee8cc52. This review covers **§5 and the changed §0 only**. For §§1–4 I rely on that earlier review and did not redo it.

**Verdict: ACCEPT-WITH-FIXES.** There is no CLAIMED proof of ES and no major flaw. I checked §5 line by line. As a
conditional implication it holds: (S−) + (B₀) restricted to full-rank n-tuples, plus the inherited inputs, give the reset
and recover the output half of (1) afterwards. The fixes concern labels, pins, cross-references and notation.
**Triage:** NULL, STATUS delta none, as the note says. All of §5 still rests on open inputs: MOMENT (S−), and (B₀)/(RL₀).
Under (RL₀), MOMENT §6 at b5074d9cb already gives the same handoff by another route.

## 1. What §5 does

The aim is to drop the *output* half of (1) (`w I_high(u) ≪ T_i`). §2 used it only to count cells (`exp(O(T_i))`
choices of H). §5 recovers it afterwards:
1. Sparse pairs (`K ≤ R_*`) are deleted by MOMENT (S−) plus the CRT tail on `N(c) ≥ m − wδ/2`, using
   `I(u) ≥ I₀+.30δ`. Exceptional `n₀` (more than w² prime factors) are dropped, and so are pairs that are at least half
   exceptional.
2. At a crowded pair, take the **largest** H-cell instead of summing over cells. Its size is at least
   `K/(2A(u))`, where `A(u)=∏_high binom(hw u_v, j)`.
3. In that cell, fix the band part. Then greedily pick n tags whose low rows are affinely independent over every
   `F_ℓ`, `ℓ|φ(D)`. Each cell has at least `C_*^n e^{−O(n w^.3 log w)}` such ordered tuples.
4. Full rank forces SMOOTH §3's κ to be n−1, so the matrix bound has no `max(1,·)` and no `log D` floor. Hence
   (5) holds with `I′ → Δ_low(u)`.
5. Hölder against MOMENT (4) gives at least `(X_i/E)e^{−wΔ_low−log A−O(T_i)}` reached c. The CRT upper count on u then
   gives `w(I−Δ_low) ≤ log A + O(T_i)`. Combined with `log A ≤ .5wI_high + O(w^.98)`, this yields `wI_high(u)=O(T_i)`,
   `I(u) ≤ I₀+O(δ)`, and the population reset.

## 2. Line-by-line checks

| item | method | result |
|---|---|---|
| V1 scales: `R_*=exp(w^.98(log w)²)`, `log R_*=o(wδ_i)` | `wδ_i=√(wT_i) ≥ w^.99` since `T_i ≥ w^.98` (growing); `wδ_i ≥ w^.9925` (SMOOTH α) | correct |
| V1 is "widened" relative to MOMENT c35893769 (`log R_*=O(T_*)`) | MOMENT b5074d9cb §2 itself relaxes this to `log R_*=o(wδ)` and uses this exact `R_*` in §6 | consistent; the author's relaxation independently corroborates CROWD's claim that `o(wδ)` is the only requirement |
| Sparse tail: `O(R_*)` per c on `N(c) ≥ m−wδ/2` costs `o(M)` | ratio `D·exp(−.3wδ + log R_* + C₀wδ_{i−1} + B + O(σ))` with every term `o(wδ)` | correct |
| `>w²`-factor deletion; `≤ e^{O(w^.7 log w)}` s per (P,q) | `s<S=L^{log2+o(1)}`, so prime factors are `≤ L` and exponents are `O(w)`; `binom(w², w^.7)·O(w)^{w^.7}` | correct. Deleting whole pairs costs `≤ 2×` the deleted records, and `XL^{−20} ≪ M ≈ XL^{−.39−o(1)}` |
| (8a) `log A ≪ w^.98 log w` (V2: `w^.96 log w`) | there are `j·N_high ≈ 9w^.98` high primes; `u_v ≤ 100/h` | correct |
| (8b) `log A ≤ .5wI_high + O(w^.98)` | `log binom(hwz, hwa) ≤ hwH_a(z)`; `H_a(z) ≤ z log2 ≤ .5𝒟(z)+1.5` (equality at z=4, so C=3/2); `w·h·N_high = O(w^.98)` | correct (numeric replay below) |
| Large cell: `R_*/(2A) > exp(2w^.9)` | V1: `w^.98(log w)² − O(w^.98 log w)`; V2: `w^.97 − O(w^.96 log w)` | correct, eventually (V2 needs `w^.01 ≫ log w`; no onset is claimed) |
| Greedy rank: at most `2^n` binary rows per affine span; `O(1+log D)` fields; excluded tags `≤ e^{O(w^.7 log w)} ≪ C_* e^{−O(w^.3 log w)}` | pivot-coordinate injectivity; `ω(φ(D)) ≤ log₂ D` | correct. The span actually has dimension `≤ k−1`, so the bound is `2^{k−1}` |
| Full rank over every `F_ℓ` ⇒ fraction `φ(D)^{−(n−1)}` and real rank n−1 | SMOOTH §3's Smith-form argument on every primary factor; F_ℓ-rank ≤ ℚ-rank for integer matrices | correct (exact replay below). Band and H columns are constant across the cell, so they vanish in A |
| Matrix bound `e^{O(w)} e^{(n−1)w(Δ_low(y)+h)} φ(D)^{−(n−1)}`, without max | SMOOTH §3 partial summation `κw(Δ+h)` at κ=n−1; `Δ_low(y) ≤ Δ_low(u)` because `H_a′=log(z/(z−a))>0`; spare `φ(D)` is `e^{o(w)}` since `log D=o(wδ)` | correct |
| Upper sum over all cells vs. largest cell per pair | `(c,m)` ↦ `(c,q,H)` is injective on original labels; summing the largest cells ≤ summing all cells | correct |
| (B₀)'s `e^{w^{1.05}}` per tuple, multipliers `e^{O(nw^.7 log w)}`, matrix `e^{O(w)}` | all `≤ e^{O(nw^.96)}` with `n=⌈w^.1⌉` | correct |
| Hölder exponent | with `M=X/(DE)e^{−wI−B−O(σ)}`: `wI` and `D^n` cancel; the `1/(n−1)` excess is `O(w^.9 + w^.88 log w)` | correct, `≥(X_i/E)e^{−wΔ_low−log A−O(T_i)}` |
| Reverse step `I(u)−Δ_low(u) ≥ I_high(u)` | `H_a−1 ≤ 𝒟` (identity `H_a−1=𝒟(z)−𝒟(a)−𝒟(z−a)`) and `𝒟≥0` | correct; then `.5wI_high ≤ O(T_i)` |
| Population reset `−wΔ_low − log A ≥ −wI(u) − O(w^.98)` | `Δ_low ≤ I_low`, (8b) | correct (the note says this only implicitly, in "support lower bound resets") |
| Constant uniform in i | `C_new ≤ c_abs + C_prev·T_{i−1}/T_i`, with `T_{i−1}/T_i→0` uniformly (REFRESH `T_{i−1}=σ_i/τ`) | correct |
| V2: `Z′,Y′` | low top `≤ L e^{−w^.98−w^.96+O(log w)}`; `O(w²)` factors `<(Z′)^.01`; last block `> L e^{−w^.98−hw}`, `hw<2w^.9`; `U ≥ Y′/2 ≫ Z′`, so BT on l still gives `1/φ(K)` | correct |
| V2 list size `D₀ e^{O(Le^{−.4w^.96})}` | `k ≈ .05e^{w^.98+2w^.9}`, so `k log Z′ ≈ .05Le^{2w^.9−.5w^.96}` | correct. The union-bound heuristic for (RL₀) is still not falsifying |
| Incoming (1) under V2 | shorter suffix ⇒ smaller `I_high(t)` | correct |

## 3. Challenges and debate

* **C1. What does §5 add?** It removes the a-priori output high-occupancy bound. It does not remove an open input.
  MOMENT §6.2 at b5074d9cb reaches the same a-posteriori reset by a different device. There, the low-prefix
  actual-integer inverse bound forces `wΔ_low ≥ log D` at crowded pairs. Here, rank extraction removes the floor. Both
  are valid. CROWD §5 says the MOMENT §3-style alternative "would follow", but it does not cite MOMENT §6, which already
  does it. The real increments are V2, which keeps MOMENT's original (S−) cutoffs, and the narrower set of W on which
  (B₀) is needed. NULL is right.
* **C2. Does V1 reduce to (RL₀) alone?** At b5074d9cb, MOMENT §6.1 claims (RL₀) ⇒ (S) over all records, with exactly
  V1's `Z₀`, the 9w^.98 suffix and this `R_*`. CROWD §4 gives (RL₀) ⇒ (B₀). So V1 is conditional on (RL₀) plus the
  inherited inputs, but only if MOMENT §6.1 holds; I did not audit §6.1. V2 has no such reduction, so (S−) at the
  original cutoffs stays a separate open input. CROWD's "Do not mix" warning is apt. It should say this explicitly.
* **C3. Does the full-rank restriction weaken (B₀) materially?** Only mildly. W ranges over lcm's of affinely
  independent tuples, which are typical. The restriction does not touch the large-discriminant root-equidistribution
  core flagged in REVIEW_CROWD_OPUS C1.
* **C4. Hidden reliance on REFRESH (A′)?** No. §5 uses MOMENT (S−) in place of REFRESH §3's good-profile test, which
  is where (A′) enters. It still uses REFRESH §§1–2,4: the forward supply and cuts, and the `H(P)≪M(P)` grid lemma,
  which REFRESH states as proved. Through MOMENT §0 it also inherits GRH, the Hughes internals, INTERSECT (9) and
  SIDESTEP (4). The CROWD §0 sentence "§5 instead uses MOMENT…" leaves both points implicit.
* **C5. Circular pins?** No. CROWD §5 pins MOMENT at c35893769, which predates MOMENT §6. MOMENT §6 pins CROWD at
  c4ee8cc52, which predates CROWD §5. The two lanes are separate branches, and neither tree contains the other's
  file, so the relative links `MOMENT.md`, `RECIP.md` and `REFRESH.md` dangle until merge.

## 4. Required fixes (by location)

1. **§0 Label.** Add a separate sentence for §5: "§5: (S−) + (B₀) restricted to full-rank tuples ⇒ reset and (1) a
   posteriori — PROVED relative to MOMENT §§1–3,5, SMOOTH §3, CROWD §§2–3. The handoff is CONDITIONAL on (S−) and
   (B₀)/(RL₀) (open), on REFRESH §§1–2,4 forward inputs **but not (A′)**, and on GRH, Hughes, INTERSECT (9) and
   SIDESTEP (4) via MOMENT §0." (C4)
2. **§0 Result.** Replace "With sparse control only, full-rank extraction works…" by a scoped statement, for example
   "Assuming MOMENT (S−) and (B₀) (both open), full-rank extraction makes the crowded reset independent of any a-priori
   output high-block bound." Also bring the Result down to one sentence (carried over from REVIEW_CROWD_OPUS fix 2).
3. **§0 Review.** Change `none` to point at REVIEW_CROWD_OPUS.md and this file.
4. **§5, first bullet.** Re-pin to MOMENT b5074d9cb, where §2 already permits `log R_*=o(wδ)`; the word "widened" is
   then unnecessary. Add the C2 sentence: under V1, MOMENT §6.1 would supply (S) from (RL₀), whereas V2 needs (S−)
   separately.
5. **§5, "Cost and reset".** Cite MOMENT §6.2 at b5074d9cb as the parallel derivation (low-prefix inverse bound in
   place of rank extraction), so that readers of both notes see one result proved twice, not two results. (C1)
6. **§5, notation.** In §5, `K(c,q)` (record count) collides with the modulus K of (B₀) and (4). `A(u)` collides with
   §4's `A=EW`. "(4)" means CROWD (4) in one sentence and MOMENT (4) in the next. MOMENT's `Z(v)` and `B₀` clash with
   CROWD's Z and (B₀). Rename them (for example 𝒦(c,q), 𝒜(u)), and always qualify cross-note equation numbers.
   This adds to REVIEW_CROWD_OPUS fix 3.
7. **§5, small precision.** Say "within a cell (H fixed), fixing the low row and band part fixes P". Use `2^{k−1}` per
   field, as stated. State explicitly the step `−wΔ_low−log A ≥ −wI(u)−O(w^.98)` used for the population reset.

The fixes of REVIEW_CROWD_OPUS (a4bc8b252) for §§0–4 are still owed at 36c72072c; that review postdates this commit.

## 5. Coverage and replay

Checked by hand: everything in the §2 table. Also checked: the §0 changes, the "Do not mix" scoping, the F1–F4 screens
(§5 needs no new screen), and the MOMENT c35893769 → b5074d9cb interface (§0, §2 cutoffs, §5, the §6 statement and
parameters).
**Not checked:** CROWD §§1–4 (see REVIEW_CROWD_OPUS); the proof of MOMENT §6 (only its interface); MOMENT §3's
exceptional-`n₀` and band estimates; QUADRATIC §3 resultants; SMOOTH §4 and MESH §§1–4; REFRESH (5)–(12); RECIP §2
internals; INTERSECT, SIDESTEP, Hughes and GRH inputs; later lane commits f3b1a1c2e and 9ff965f4b (CROWD) and
1caa8dd6e (MOMENT).

Replay: scratch directory `/tmp/tmp.MpJdjvqTEp` (`mktemp -d`), one process, `ulimit -v 1000000`, `timeout 45`,
`uv run --offline --no-project python chk.py`. It took a few seconds and exited 0. The inline script was not committed.
Results:
* `H_a(z) ≤ z log2 ≤ .5𝒟(z)+1.5` on 2×10⁵ random `a∈[.5,2.5]`, `z∈[a,a+300]`: worst slack −7×10⁻⁹, so the bound is
  tight at z=4. The identity `H_a−1=𝒟(z)−𝒟(a)−𝒟(z−a)` holds to 5×10⁻¹³.
* The entropy bound `log binom(N,K) ≤ N·H(K/N)` has 0 violations for N<200.
* The binary-points-in-affine-span bound (at most `2^{k−1}`) has 0 violations over F₂, F₃ and F₅, with 7 columns and
  450 random spans.
* The unit-assignment fraction was computed exactly for D∈{7,9,15,16}, n=3, 4 columns, 48 random matrices:
  `frac·φ(D)^κ ≤ 1` always. In all 40 cases that were full rank in every ℓ|φ(D), the fraction was exactly
  `φ(D)^{−(n−1)}`.
