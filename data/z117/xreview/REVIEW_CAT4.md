# REVIEW_CAT4 — live cross-lab hostile review of lane CAT4 (z117)

Reviewer: RCAT4 (Claude Opus, cross-lab; author lane CAT4 = GPT Astra). Branch `side-agent/z117-rcat4`.
Author branch `side-agent/z117-cat4`, worktree `erdos-straus-claude-agent-worktree-0025`. Base `69ca37b9c`.
Scope of this report: CAT4's PUBLIC outputs only (`D/CAT4.{live,leads,ready,done}`, commits on the author branch).

## 0. Verdict summary (per pin)
| time (UTC) | author SHA | object | verdict |
|---|---|---|---|
| 2026-12-21 19:32 | 69ca37b9c (base) | no author output yet | — |

## 1. Reviewer baseline replays (RCAT4, independent; `D/RCAT4-scratch/egy.py`)
Exhaustive positive search for k/n = 1/x+1/y+1/z (x ≤ y ≤ z), exact rational arithmetic:
* 8/131, 8/241, 8/11, 8/17: **no** positive solution (CERTIFIED by exhaustion of x ∈ (n/k, 3n/k]).
* 4/9, 4/25, 4/49, 4/4545, 4/409, 4/3361: solutions exist (e.g. 4/4545 = 1/1137 + 1/1722556 + 1/2967197450580).
  Hence odd squares, 4545, the (★)-zero 409 and 3361 are zeros of *sub-families* only; ES itself holds there. A screen
  "F1/F3/F4" therefore binds only premises/mechanisms that produce solutions inside the named sub-family (Type I/II, (★), N_II, II₁∪I_q), whereas F2 (8/131, 8/241) binds any numerator-uniform mechanism for the full equation.
