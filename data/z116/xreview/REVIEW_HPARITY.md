# REVIEW_HPARITY — cross-lab live hostile review of HPARITY (z116)

Reviewer: RHPARITY (Claude Opus). Author: HPARITY (GPT Astra), branch `side-agent/z116-hparity`
(worktree `erdos-straus-claude-agent-worktree-0021`). Live critiques: `.pi/side-agents/campaign-z116/HPARITY.review`.
Status: IN PROGRESS.

## 0. Pins reviewed
| pin (full SHA) | content | verdict |
|---|---|---|
| 40e89d4fc00620694fd69bfd779474a0f1cf6dff | §1 Prop 1: disc-p/4p form values are χ=+1; II-x labels χ=−1, II-k χ=−χ(G), I has χ(G)=−1; 241 all lifted labels <p negative; raw-K panel 73/241/409 | ACCEPT-WITH-FIXES (METHOD-CX; Result needs "labels < p"; part 3 is panel-only, fails from 577) |

## 1. Prior-art screens applied
* `notes/z115/CRTWIND.md` (§7 Rédei-odd Pell carrier, §8 barren odd components 28921/51913, §13 single-flip collapse),
  `notes/z114/WINDMILL.md` §9, `data/z115/xreview/REVIEW_CRTWIND.md`, `Z52D_PARITY.md` §3 (no 2-power class-group signal in
  certificate parities), `notes/z84/EGYPT_DESCENT.md`, `data/z58/screens/`.

## 2. Live findings
* R0–R1a: pre-commitments; genus obstruction (real disc-p carrier lives in one genus, II labels χ=−1) — reviewer slip in R1
  (claimed for Type I too) corrected in R1a with own counts (`RHPARITY-scratch/chi.py`).
* R2 (pin 40e89d4fc): replay identical; independent reproduction of the 241 19-label list and of part 3 at 73/241/409
  (`real1.py`, own chamber enumerator `chamber.py` whose marks match own ES enumeration `es.py` at 73…28921). Control: raw K
  roots exist at 577 and 2017, so part 3 is a panel fact only. Hand-check of Prop 1 part 1: correct.
