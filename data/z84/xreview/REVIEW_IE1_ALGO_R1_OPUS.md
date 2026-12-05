<code-review reviewer="anthropic/claude-opus-5-5" mode="smart" since="main">
A separate reviewer subagent was asked to review the changes in `git log main..`. Its request and review follow.

Request: review changes since main carefully (both form and substance) - analyze, critique, debate and challenge

Additionally (this augments, and must not weaken or replace, the baseline review above): Hostile cross-lab Claude Opus review of notes/z84/IE1_ALGO.md and scripts/z84_ie1_algo_*. Check every proof step, F1-F4 falsifiers, scope, priority/literature, and replay key checks (cap any replay at <=15 min).

Commit log:
commit 0ac3a611026df508e85504a16285798452b90f45
Author: Petr Baudis <pasky@ucw.cz>
Date:   Sat Dec 5 00:53:58 2026 +0100

    z84 IE1: separate pointed and global QR repairs and screen invariant lattice loops

 data/z84/ie1_algo/composite.txt   |   2 +
 data/z84/ie1_algo/metric.txt      |   3 +
 data/z84/ie1_algo/panel.txt       |  47 ++++++++++++++
 notes/z84/IE1_ALGO.md             | 129 ++++++++++++++++++++++++++++++++++++++
 scripts/z84_ie1_algo_composite.py |  24 +++++++
 scripts/z84_ie1_algo_metric.py    |  84 +++++++++++++++++++++++++
 scripts/z84_ie1_algo_river.py     |  47 ++++++++++++++
 7 files changed, 336 insertions(+)

Review:
**Verdict: ACCEPT WITH FIXES.** I found no fatal error in any step I could check. The load-bearing interface in §2 that reuses the z81–z83 tower is still unverified, so the "cross-review owed" status should stay until that interface has its own audit. Nothing in this branch claims ES. The work is countermodels and traps with stated scopes, so the CLAIMED protocol does not apply.

## Replay (all three exact matches, about 22 s in total)
I ran `river`, `metric` and `composite` under `ulimit -v 6000000`. All three exit with code 0, and their stdout is byte-identical to `panel.txt`, `metric.txt` and `composite.txt`. The panel numbers quoted in the note are consistent with the data:
- 14 (★) primes; 9601, 83449, 1724209, 1726201 and 21841 have no hits.
- The two largest hard primes have 16 and 127 hits.
- The odd squares, 11 and the eight Z₇ numbers (including 4545) have 0 hits.
- 17 has the single word (3,2,4).

## Steps I checked line by line (they hold)
- **§1, two squares at P.** Thue applied to a root of −1 gives `x²+y²=P` (P is not a square, so the sum cannot be 2P). 11 is the least QNR because 1–10 are all built from the supplied classes and `√11∉KL`. The ultraproduct step is fine with its no-Łoś caveat.
- **§2, algebra.**
  - K is regular over ℚ by transfer from `B≡ℤ`.
  - The norm form N is irreducible over K(S) because Galois permutes its linear factors transitively.
  - The leading coefficient `L₀^d` and the bound "primes ∤ L₀ exceed d" are correct.
  - The inversion of `w=v²` (degree-k part equals `(2L₀)^k f_k`) is correct.
  - The fibre field is exactly `E₀(w₁…)`: the stabilizer of `Σb^j w_j` is trivial.
- **§2, ES exclusion.**
  - The associated graded `K(S)[w]/(N)` is a domain, so minus degree is a valuation.
  - Nonconstant reciprocals have positive value and sum to zero, which positivity rules out.
  - `A∩K(P)=K[P]`.
  - Setting `w_{j>0}=0` gives `G_i(w₀^d)`, so the coefficients lie in B′.
  - The step showing `D|F_i(m²)`, the clopen positivity ray, and the m²-multiple / coprime-to-m dichotomy are all correct.
  - The pattern matches strict Type I/II in `LOGIC_SPLIT_SQUARE_TEST`, and that lemma applies to odd composite n, so it holds at m².
- **§3.**
  - The norm bound gives `0<|k|≤1+|e|`.
  - P-orders of norms are even, and divisible by d in the higher-degree case.
  - The LLL bound `‖a‖^d≤2^{d(d−1)/4}q`.
  - q divides the resultant.
  - Sphere units stay constant after a √e extension (the split quadric `uv+st=c`).
- **§4.**
  - LLL potential: the ratio `h²_{i+1}/h²_i+μ²<3/4`, the integer product strictly drops, and `h_i²≤M`.
  - Finite overlap of reduced bases and CVP ties: both inequalities `C_k⁻¹λ_i≤h_i≤C_kλ_i` are justified, the block-cut span argument holds, and so does the triangular back-substitution.
  - The least QNR is exactly l by reciprocity on the progression.
  - No polynomial slot can give a root of a nonsquare.
  - I confirmed that z83 C uses squareness only at termination, as the note says.
- **§4.1.**
  - The parity block structure of the limit matrix and the kernel shear lowering degree are correct.
  - The `bℤ^k ⊆ V⁻¹ℤ^k ⊆ b⁻¹ℤ^k` Hermite step is correct.
  - The 7/8-vs-3/4 slack correctly handles the ±½ rounding tie.
- **§4.2.** `P(T_j)=B_j²` holds, and `B_s` is a unit when s is a profinite unit (via the order in the unit group modulo scalars). The section is correctly labelled CONDITIONAL only for the supply of prime values.
- **§5.**
  - No request polynomial h can have `1−θβ′=0`, since that would make `h=Φ₈₄₀`.
  - `c_j` has finite support and `c_j≡1 (mod 840)` because the order of T is exactly `840·2^j`.
  - The local unit-square conditions hold, including at 2 via `8ℤ₂`.
  - The prime elements are exactly the standard primes and the π_j.
  - `π_j=A²+B²` is consistent, as the relative norm over ℚ(i).
  - Composite transparency: there is one degree-1 prime above each `l|n`, the tame symbol is `(H(t)/l)^{v_l(n)}`, and the remaining Hilbert symbols are trivial.
  - Type II has equal P-orders, and the Jacobi sign contradiction goes through.
- **§6.**
  - The divisor conditions `v′|u+1` and `v′|p−1` and their converse hold.
  - In the Dickson family, every factor of `p+v` is a QR mod p.
  - Admissibility holds: the value is 1 at z=0, and 29 is handled by z=13.

## Issues

**Major**
1. **The §2 tower-reuse paragraph is an assertion, not a proof.** I spot-checked z82 §9, and its descent does only need a polynomial seed, so that much carries over. However, the note separates the order data (fresh residues `w=Hη`) from the valuation data (pullback through the `Z` lines). It never checks that no z81 invariant ties the two together, for example PA profiles against cut heights, or the local-pair embeddings of z81 §12. Required fix: an explicit invariant-by-invariant check against z81 §§3–5 and §12 before this is promoted to RECORD.
2. **Prior-art comparison for §5 is missing.** `LOGIC_JOINT_NR_TS` (in FRONTIER, Opus-reviewed) already has global prime two-squares with IOpen, internal Dirichlet, Lag and ¬ES(P). §5 compares itself only with §1. As written, the STATUS delta ("global Q₂,₃+TS+supplements … coexist with ¬ES(P) without IOpen") could read as if global TS with ¬ES were new. What is new is supplements + Q₂,₃ + all Th(n) + Farey/lattice/DL together. Also credit the z83 C "Host version" ring (same construction, parsimonious there).
3. **The STATUS delta wording overclaims.**
   - "A supplied least QNR at P": in §1 the least QNR is simply a standard prime l in the model (or a nonstandard one in an ultraproduct that is not the power cut), and reciprocity with 11 is explicitly not claimed. Use "least QNR at P equal to any prescribed standard prime".
   - "In the z83 power cut": the model is not an end extension of `T_Π`. Use "in a z83-style norm-seed power cut".
   - Add "IE₁⁻/U status unknown".
4. **Triage RECORD is debatable.** These are scoped countermodels to relaxations. At most this is a replacement of the existing z83 power-cut row, and it needs a GPT-lab review of the §2 interface first. The cited file `data/z84/xreview/REVIEW_IE1_ALGO_R1_OPUS.md` does not exist yet.

**Minor**
- The heading of §5 says "QR+TS", but only the supplements hold; reciprocity fails badly in R, as the note admits deep in the text. Retitle it.
- In F2, the phrase "no factor 8 in 3,2,4,5,7" is unexplained (what are 5 and 7?), and 241 is listed but never discussed.
- In F3, "4545 and the eight Z₇" double-counts, since 4545 is one of the eight.
- In `metric.py`, `assert 9>3` is a tautology. The script tests CVP ties at one diagonal metric; it does not exercise the §4.1 symbolic descent. Say so.
- The note is extremely compressed: several "PROVED" paragraphs, notably the end of §4.1 and §5 "All primes", are proof sketches. Expand them before any external use.
- The literature checks out: BGW arXiv:1909.04762 is the parametric-LLL/SVP/CVP paper, and Smith 1993 Thms 3.11 and 4.2 and Question 5.1 match the archived text. Macintyre–Marker (residue-field prescription in IOpen) should be cited alongside `LOGIC_PRESCRIBED_FIELD_AT_P` in §1.

**Form:** the lane discipline is respected (no edits to master files). The §0 block is present, and the label correctly separates PROVED from CONDITIONAL.

I did not save this review anywhere. The note expects it at `data/z84/xreview/REVIEW_IE1_ALGO_R1_OPUS.md`, which is a file only the orchestrator should write.
</code-review>