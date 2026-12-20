# REVIEW_WINDMILL — cross-lab live hostile review of WINDMILL (z114)

Reviewer: RWINDMILL (Claude Opus 5.5). Author: WINDMILL (GPT Astra), branch `side-agent/z114-windmill`.
Status: in progress. Critiques appended live to `.pi/side-agents/campaign-z114/WINDMILL.review`.

## 0. Pins reviewed
(none yet)

## 1. Prior-art screens applied (reviewer)
* Z62_PARITY Lemma P0/P1 (any windmill ⇒ weighted certificate identity; (★)-supported ⇒ must vanish at 14 (★) prime zeros).
* WINDMILL.md Lemma 1, §2 (affine symmetries of Type II polynomial: order 4), §0.5 (always-odd sets explained by central/ambiguous points).
* (J)2 Thm 6.1 / Z52D_PARITY Thms C, D (finite affine menus barred, CONDITIONAL on BH).
* DEDEKIND_ES Thm 4.5, Cor 4.6 (five slices ⟺ λ(p) ≤ 3), reversal parity on L₃(p).

## 2. Live findings (reviewer; mirrors WINDMILL.review R0–R2)
* **Model check (reviewer replay, `RWINDMILL-scratch/chains.py`).** S(n)={x,y,u,v≥1 : xu+yv=n}; F = subtractive Euclid on (u,v),
  A≡u/y (mod n) invariant. Exhaustively at n∈{13,17,41,73,97}: S(p) is exactly the disjoint union of the p−1 A-chains from
  (1,1,A,p−A) to (−A⁻¹ mod p, ·, 1, 1). |H(n)| (u>v part, Heilbronn-minus set) ≡ #{a>b≥1 : a²−b²=n} (mod 2) via the swap
  (a,b,c,d)↔(c,d,a,b) — odd at every prime AND every prime square (F1 must come from the χ side).
* **F3 target (reviewer replay, `RWINDMILL-scratch/five.c`, exact).** Among non-square n≡1 (4), n≤3·10⁶, the five slices
  + λ=2 boundary vanish only at n=105 (extends DK §9.1 / Conj SQ₅ from 10⁶). Any χ-uniform construction must break at 105.
* **q-star localisation (author claim 19:07; reviewer hand proof in R2.1; replay `qstar2.py`, p≡1 (8) < 3·10⁴, 0 violations).**
  Every QNR word of HJ length ≤3 has min(A,A*) ≤ p/q (q least QNR), except at most one explicit word (t,u₀,q), u₀=(−p mod q),
  existing iff u₀ | p+q. PROVED (elementary). Scope: localisation only; λ(p)≤3 restated; least-nonresidue rooting is a known
  dead selector family (FRONTIER §6 z58, (J)106).
