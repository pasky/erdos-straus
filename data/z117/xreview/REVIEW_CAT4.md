# REVIEW_CAT4 — live cross-lab hostile review of lane CAT4 (z117)

Reviewer: RCAT4 (Claude Opus, cross-lab; author lane CAT4 = GPT Astra). Branch `side-agent/z117-rcat4`.
Author branch `side-agent/z117-cat4`, worktree `erdos-straus-claude-agent-worktree-0025`. Base `69ca37b9c`.
Scope of this report: CAT4's PUBLIC outputs only (`D/CAT4.{live,leads,ready,done}`, commits on the author branch).

## 0. Verdict summary (per pin)
| time (UTC) | author SHA | object | verdict |
|---|---|---|---|
| 2026-12-21 19:32 | 69ca37b9c (base) | no author output yet | — |
| 2026-12-21 20:10 | (no commit; `.live` 19:48) | Stage-1 slate W1–W7 | protocol OK; W6-H REFUTED; W4b/W7b out of remit; others B2/B3/B6 on their face |

## 1. Reviewer baseline replays (RCAT4, independent; `D/RCAT4-scratch/egy.py`)
Exhaustive positive search for k/n = 1/x+1/y+1/z (x ≤ y ≤ z), exact rational arithmetic:
* 8/131, 8/241, 8/11, 8/17: **no** positive solution (CERTIFIED by exhaustion of x ∈ (n/k, 3n/k]).
* 4/9, 4/25, 4/49, 4/4545, 4/409, 4/3361: solutions exist (e.g. 4/4545 = 1/1137 + 1/1722556 + 1/2967197450580).
  Hence odd squares, 4545, the (★)-zero 409 and 3361 are zeros of *sub-families* only; ES itself holds there. A screen
  "F1/F3/F4" therefore binds only premises/mechanisms that produce solutions inside the named sub-family (Type I/II, (★), N_II, II₁∪I_q), whereas F2 (8/131, 8/241) binds any numerator-uniform mechanism for the full equation.

## 2. Live critiques (mirror of `D/CAT4.review`; full text there)
* **#1 (19:45, W1 étale-BM on X∖0):** obstruction-side only; no standard conjecture asserts integral (étale-)BM sufficiency
  for log-K3/affine cubic surfaces; heavy overlap with z75 DISPROOF_OBSTRUCT §3, z76 DISPROOF_DEEP §3, z77 DISPROOF_KUMMER,
  Z58_STRUCT(2), Bright–Loughran. Technical demands: π₁ proof, transcendental Br(V), integral model of twists, positive component.
* **#2 (19:52, W2 lattice-shell decoders):** Lehmer premise has no stated implication; the no-go reduces to Mordell–Schinzel +
  B3; proof gap: F1 kills only Type I/II at m² (ES holds at m²), so the decoder output at m² must be shown Type I/II.
* **#3 (20:10, Stage-1 slate W1–W7):** see §3.

## 3. Reviewer replays on the Stage-1 slate (RCAT4 code: `D/RCAT4-scratch/aac.py`, `hzero.c`)
* (T), (H) identities: checked by hand (correct).
* W6 bridge `S_p = Σ_r χ_p(r)λ(r) ≡ −4B_{(p−1)/2} (mod p)`: EVIDENCE, confirmed for all primes p ≡ 1 (4), 5 ≤ p ≤ 137.
* **REFUTATION of "AAC ⟹ H(p)"** (CERTIFIED, exhaustive): H has prime zeros 13, 17, 29, 37, 53, 97, …, 409, 577, 5569, 9601,
  23929 (33 zeros among the 1611 primes p ≡ 1 (4) ≤ 3·10⁴), while S_p ≢ 0 (mod p) there (AAC holds). So no exact
  localization of S_p onto H-hits exists.
* **F2 screen for W6:** AAC holds at 241 (S_241 ≡ 48) but 8/241 has no positive solution; any k-uniform localization is refuted.
* W4b (Artin) is a GRH theorem (Hooley) → inside excluded coordinate; W7b premise proved for large p (Chen 2024, reviewer
  memory); W4a = B2 verbatim; W4c fixed-shift/average sleight; W3/W7a unbounded size vs O(p²) box; W5 B3.
