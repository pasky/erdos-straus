# REVIEW_CRTWIND — cross-lab live hostile review of CRTWIND (z115)

Reviewer: RCRTWIND (Claude Opus 5.5). Author: CRTWIND (GPT Astra), branch `side-agent/z115-crtwind`.
Status: LIVE. Critiques appended to `.pi/side-agents/campaign-z115/CRTWIND.review`.

## 0. Pins reviewed
| pin (full SHA) | content | verdict |
|---|---|---|
| 5dd1882c30db5c64f19d3137c7070474897ad664 | §§1–3: Lemma 1 (exits ↔ unordered ES solutions, 2:1, both types), Prop 2 (free chart-switching K involution T by CRT rank), finite box closure (tautological), 193/3361 source→exit orbits, 409 barren orbit | ACCEPT-WITH-FIXES (math correct; Result line overstates; Lemma 1 = re-encoding of Z62_PARITYF Rem 1.6; NULL) |
| 3151b1aed800d5ad2c71f8b693a4ba8ddd0fabf8 | §4 small-flag selection; Prop 3 finite two-type chamber, marks ↔ unordered solutions; §5 Lemma 4 (q+2 ≤ √(p+8)) and Cor 5 (4e*+7 ≤ √(p+32), capped relaxation, RECORD secondary); §6 projected windmill (193, 3361 paths; 2017/2377 component counterexamples) | ACCEPT-WITH-FIXES (minor proof wording in Cor 5; priority of Lemma 4 not established; §6 METHOD-CX correct) |
| 58cedc99276df47d7aff9b2db1b0acbb631af7bc | §§7–8: Theorem 6 (U = {2xz=p+D²}: #U = h(−4p)/2−1 odd, unique Pell fixed point, Q-graph = cycles + one odd path), Prop 7 (second incidence involution exists iff odd component has a mark), refutations at 28921, 51913 | ACCEPT-WITH-FIXES (Thm 6 hand-checked, swap=·L step to be written out; Rédei/§4 item 9/Z52D prior art to cite; falsifiers independently reproduced) |
| 447ac32f45dd8f7e21da1fcd4b8b0ad8374dc0e8, d10660927598512f4d52d2bc973e2eed534ded45 | §9 Theorem 8 (two 5-rotations: 41q² ≤ 9p for p≡1 (8), ±1 (5); cap 4e*+3 ≤ 3√(p/41), p≥41), Gaussian valuation budget; §7 explicit L-swap matrix, Rédei/item-9 prior art | ACCEPT (RECORD-secondary; LIT priority check owed before STATUS §1B) |
| 693a2507f0d62ec958c7b75941c9ab5e76012a43 | §10 Hecke-5 + G=1 transposition repair; Prop 9 (odd component ⊇ attachments of coset Q⟨Q²,F⟩; II₁ suffices when that is the whole genus); direct test (4) misses 3361, 229681, 270001, 610681, 684961 ≤10⁶; χ-matched calibration shows no advantage | ACCEPT (EVIDENCE/NULL; replay needs data/z58/screens in cwd) |
| 64c39317e06cea9ac93abfd9e0338cbcc6fd311d | §11 Theorem 10: constructive descent inside each negative ⟨L,F⟩-packet to a token with t ≤ 3√(p/41), d>s, O(log p) stages × O(log p) rotations; least odd norm of every packet ≤ 3√(p/41); minima barren at 3361, 28921, 58321 | ACCEPT (NULL; contraction inequality hand-checked; orbit bound independently checked, `orbit5.py`) |
| 71b68b0d77fe93039ef6ef79f36c59a0c06fe998 | §12 Prop 11 (four doubly short z114 §9.1 lifts per negative token); one-step all-sign Type I/II contact test; METHOD-CX at 13148689 (46 QB tokens, 1394 I + 95 II flags unmarked) while the full §10 graph reaches a mark via label 10123 | ACCEPT (Prop 11 hand-checked; 13148689 coset barrenness and the 10123 path independently verified) |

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
* R3 (23:59 UTC): small-exit selection (exactly one of each Type II companion pair has 4GW²<p) hand-proved + checked
  (`small.py`, 73…577). Hostile: the b=1 (G=C) slice only has exits with W=1, i.e. x | p+1, x≡3 (4) — zero at 73, 193, 409,
  577; it can only be transit.
* R4 (00:11 UTC): author's lemma q+2 ≤ √(p+8) (q least prime ≡3 (4) nonresidue, p≡1 (8)) hand-checked; C check over all
  1,439,970 primes p≡1 (8) ≤ 10⁸, 0 violations, equality only at 17. Improves the repository explicit cap bound
  4e*+3 ≤ √(4p/3) to 4e*+5 ≤ √(p+8) (free carrier). Priority NOT established (Pollack 2018 has only (p+1)/2 / √(4p/3)
  for p≡1 (4); classical-type argument). The anchor row (G=1, t=q) pays directly iff q | p+4 (r=1).
* R5 (00:13 UTC): anchor row pays iff (p+q)/4 has a divisor ≡ r (mod q); reviewer computation: pays at 73, 241, 409, 577,
  9601, 21841; misses at 97, 193, 2017, 2521, 3361, 5569. Symmetric row mark ⇒ fixed flags come in pairs ⇒ even Fix J ⇒
  S needs non-anchor fixed points: path-following from a selected anchor, not parity, unless one flag per marked row.
* R6 (00:25 UTC): pin 3151b1aed audit. Replays identical, diff --check clean. Prop 3 independently confirmed
  (`rows.py`: own rows, marks, Fraction checks; #marks = #unordered solutions, each solution once, at 73, 97, 193, 241,
  409, 577, 2017). Lemma 4 and Cor 5 re-derived by hand (free carrier details incl. j odd, j−b even, a≠p,q). 2017 and 2377
  anchor components reproduced with own ranked-T projection (`comp.py`): no marked row.
* R7 (00:32 UTC): U is odd also at many odd squares ≡1 (24) (49, 289, 529, 961, …) — F1 must be carried by the q-attachment;
  x≡3 (4) tokens with 2z<x−1 do not map to d≥0 rows ((19,7,5) at 241 etc.) — author now swaps first.
* R8 (00:36 UTC): giant-component caution; asked for per-component token/mark profiles.
* R9 (00:44 UTC): pin 58cedc992 audit. |U| = h(−4p)/2−1 on all 796 primes p≡1 (8) < 3·10⁴ (own h count); Theorem 6
  hand-checked; 28921 anchor component and 51913 all-negative-token union (31 rows, 0 of 88 marks) reproduced
  independently (`comp.py`, `comp2.py`). Prior art: |U| odd ⇔ Rédei 4 | h(−4p); FRONTIER §4 item 9 and Z52D Task 2 apply.
* R10 (00:45 UTC): 5-rotation lemma (p≡1 (8), ±1 (5) ⇒ p ≥ 4q²+2q−1) hand-checked incl. the need for a FIXED rotation R;
  C check over 719,752 primes ≤ 10⁸, 0 violations (equality at 41).
* R11 (00:51 UTC): second 5-rotation (p ≥ 41q²/9, cap 4e*+3 ≤ 3√(p/41)) hand-checked; C check 0 violations ≤ 10⁸; own
  iteration replay (`rot5.py`, 2212 primes < 2·10⁵) asserts every per-step invariant.
* R12 (00:55 UTC): pins 447ac32f4/d10660927 audit — all four replays identical; L-swap matrix and Gaussian multiplier
  (1−2i)/(1+2i) verified by hand; p≡±2 (5) Type I state (1,21/k,k,5,1) verified. ACCEPT.
* R13 (01:08 UTC): Hecke-5 edges only merge components (parity fine) but inflate toward a giant component ((J)82).
* R14 (01:16 UTC, reviewer EVIDENCE, `crit2.c`): superset criterion (all negative tokens, labels t, x_r, x_s, direct Type II
  exit at a label) misses, among ALL primes p≡1 (24) ≤ 3·10⁷ (≈232k primes), exactly 193, 3361, 12433, 73417, 549553.
* R15 (01:20 UTC): pin 693a2507f audit — replays identical; Prop 9 and (4)-sufficiency hand-checked; superset passes the 26
  S₁ zeros ≤10⁸ except 3361. ACCEPT.
* R16 (01:35 UTC): orbit-local bound 41m² ≤ 9p checked with own Gauss composition on all 268 primes p≡1 (8), ±1 (5) < 2·10⁴.
* R17 (01:45 UTC): pin 64c39317e audit — six replays identical; Theorem 10 contraction f(M)=37M/78+3p/(26M) hand-checked. ACCEPT.
* R18 (01:55 UTC): 13148689 — own class-group code: h(−4p)=1288, ⟨Q²,F⟩ of order 92, 46 of 322 negative tokens in QB, no
  direct Type II hit in QB, 17 outside (`qb.py`).
* R19 (01:57 UTC): pin 71b68b0d7 audit — seven replays identical; Prop 11 hand-checked; 10123 collision path and final
  solution verified exactly. ACCEPT.

## 3. Independent reviewer replays (all in `.pi/side-agents/campaign-z115/RCRTWIND-scratch/`, reviewer code)
| script | what it checks | result |
|---|---|---|
| `crt.py`, `t1.py`, `t2.py` | z114 §9.4 CRT maps from the note text; orbit escapes | reproduces 73/2521/241 orbits; escapes >10⁹ at 409 |
| `cw.py`, `cw_t1.py`–`cw_t3.py` | CRTWIND ranked chart-switching K/X turns (from .live text) | 193, 3361, 409 orbits exact; per-step involution asserts; doubly exponential escapes (R1) |
| `lem1.py` | Lemma 1: exits ↔ unordered ES solutions (2:1) | exact at 73, 97, 193, 241, 409 |
| `small.py` | one small exit per Type II companion pair | 73…577 |
| `rows.py` | Prop 3: rows, marks ↔ unordered solutions (bijection) | exact at 73, 97, 193, 241, 409, 577, 2017 |
| `comp.py`, `comp2.py` | §6/§8 component counterexamples | 2017, 2377, 28921 anchor components; 51913 union of negative-token components: 31 rows, 0/88 marks |
| `U.py`, `hcheck.py` | Theorem 6: #U = h(−4p)/2−1, unique Pell point; U at odd squares | 796 primes < 3·10⁴; one fixed point < 2·10⁴; #U odd at many squares (F1) |
| `qbound.c`, `q5.c`, `q41.c`, `rot5.py` | Lemma 4 and Theorem 8 bounds; rotation invariants | 0 violations ≤10⁸; per-step invariants on 2212 primes |
| `orbit5.py` | orbit-local 41m² ≤ 9p via own class-group composition | 268 primes < 2·10⁴, 0 violations |
| `qb.py` | coset Q⟨Q²,F⟩ membership and direct hits at 13148689 | 46/322 in QB, 0 hits in QB, 17 outside |
| `crit.c`/`crit2.c`, `crit5.py` | superset of the §10 label criterion | misses only 193, 3361, 12433, 73417, 549553 among p≡1 (24) ≤3·10⁷ |
