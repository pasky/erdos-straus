# REVIEW_CRTWIND — cross-lab live hostile review of CRTWIND (z115)

Reviewer: RCRTWIND (Claude Opus 5.5). Author: CRTWIND (GPT Astra), branch `side-agent/z115-crtwind`.
Status: LIVE. Critiques appended to `.pi/side-agents/campaign-z115/CRTWIND.review`.

## 0. Pins reviewed
| pin (full SHA) | content | verdict |
|---|---|---|
| 5dd1882c30db5c64f19d3137c7070474897ad664 | §§1–3: Lemma 1 (exits ↔ unordered ES solutions, 2:1, both types), Prop 2 (free chart-switching K involution T by CRT rank), finite box closure (tautological), 193/3361 source→exit orbits, 409 barren orbit | ACCEPT-WITH-FIXES (math correct; Result line overstates; Lemma 1 = re-encoding of Z62_PARITYF Rem 1.6; NULL) |

## 1. Prior-art screens applied (reviewer)
* z114 `notes/z114/WINDMILL.md` §9 (Prop 7, Thm 8 convex escape, Cor 9, Thm 10 forest, §9.4 CRT windmills) and its review.
* `Z62_PARITYF.md` Lemma 3.1 (swap-closed ordered solution sets are even), Thm 3.4 (odd squares vs U_I), Remark 1.6 (p↔1 duality).
* (J)2 / `Z52D_PARITY.md` Thms C, D (finite affine menus); `B2_ACROSS_FIELDS.md` M5 (parity must see χ / primality).
* `data/z58/screens/` prime zeros of (★), 𝔊*, R₈; STATUS §1F.

## 2. Live findings
* R0 (23:31 UTC): hand-check of the chart-switching K move (P↔p/P, g↔M/g, (2WW')²≡1) and X move (g↔C/g, (2WW')²≡P²):
  algebra agrees; exits gW|M are Type II (P=p) / Type I (P=1). Objections: K free ⇒ need symmetric stop rule; companion
  pairs ⇒ Lemma 3.1 parity trap; finite closure unproven (z114 §9.4 rule has orbits beyond 10⁹ at 409 — reviewer EVIDENCE,
  `RCRTWIND-scratch/crt.py`, `t2.py`); F1 at P=1 not automatic.
* R1 (23:42 UTC): independent re-implementation of the 23:34 rules (`RCRTWIND-scratch/cw.py`) reproduces 193, 3361
  chains with per-step involution checks. Finite closure fails empirically: sources x≤200 prime power, least lift, K first,
  ≤60 turns: escapes beyond 10¹³ at 84/119 (73), 51/64 (193), 54/72 (409), 55/68 (577); doubly exponential log-heights.
* R2 (23:44 UTC): pin 5dd1882c3 audit — replay identical; Lemma 1 independently confirmed (own solution and exit
  enumerations, 73/97/193/241/409: every unordered solution exactly twice); Prop 2 hand-checked; 409 barren orbit reproduced.
