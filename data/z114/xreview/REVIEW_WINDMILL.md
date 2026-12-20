# REVIEW_WINDMILL — cross-lab live hostile review of WINDMILL (z114)

Reviewer: RWINDMILL (Claude Opus 5.5). Author: WINDMILL (GPT Astra), branch `side-agent/z114-windmill`.
Status: FINAL (author .done 21:49 UTC). Critiques R0–R18 appended live to `.pi/side-agents/campaign-z114/WINDMILL.review`.

**Final verdict at author SHA `e2d876b2b93232f89d501a2bf142d3e5236d74e3`: ACCEPT-WITH-FIXES** (minor, listed in §11).
No ES proof, disproof or CLAIM; none warranted. Labels in the note are correct after the live fixes: §§1–8 NULL
(localisation/transport; §8 Thm 6 PROVED rel. Lean-checked unrefereed Dirichlet GRH, reviewer outline-check only of the
GRH prime input), §§9.1–9.2 BARRIER-SCOPED (Prop 7, Thm 8, Cor 9 PROVED elementary, hand-checked + independent replays),
§9.3 classification NULL (Thm 10 PROVED; G=1 root count h(−4p)/2 independently replayed on 89 primes), §9.4 finite
examples NULL (independently re-implemented). STATUS delta: none.

## 0. Pins reviewed
| pin (full SHA) | content | verdict |
|---|---|---|
| 52a8a80896df946eb4d8a1accafe3c600892394b | note §§1–4: Euclid-cut paths (Lemma 1), positive diagonals ↔ disc-4p forms injective (Lemma 2), q-star (Prop 3), GF(2) marking nulls (§4) | ACCEPT-WITH-FIXES (localisation, NULL; no forcing) |
| f509e5ac2f655819cfaebb4877d94d908a00a1c5 | R3 fixes; §5 Lemma 4 polarized Type II reflection; §6 reduction-cycle transport, 409 bridge; §7 Props 5–6 rel. Lean-checked GRH (negative) | ACCEPT-WITH-FIXES (NULL + METHOD-CX; demote Props 5–6 or justify) |
| 420b986c4faccd4b7b220a1af3a54dcae56564c3 | §7 Prop 5 anchor (one kept a=b diagonal) + path-built J; §8 Thm 6 seven-step transport rel. Lean-checked GRH; Props 5–6 of f509e5a superseded | ACCEPT-WITH-FIXES (math OK; Result line misleading — J is built from a known exit; Thm 6 is reachability) |
| d7b1ec83ebd469f02eddcbbc8c6943157d41ba24 | R11/R12 fixes (F1 lemma, sign chamber remark, tautological-J relabel); §9 Prop 7 local root involutions; Thm 8 convex escape | ACCEPT-WITH-FIXES (Thm 8 PROVED, BARRIER-SCOPED) |
| befbaf2003b60b842bf1752730591cf99ddf7902 | Corollary 9: S-fixed sources can pay only immediately ((★)) or at the first K turn (López b=1 line) | ACCEPT (hand-checked; 3001 control verified) |
| d32e4e15ded82a933584af943fc5c7eb9715a805, f957c306b1994c48657bf0b2a2056a39db79fec0 | §9.3 Theorem 10 (forest, one root per component, all exits at root K vertex); G≥2 infinitely many roots per class; G=1 roots = h(−4p)/2 | ACCEPT-WITH-FIXES (minor; CLASSIFICATION/NULL) |
| f96b68c57c39e83ed4b47b572f901e677591f6f0, d7dbaaae98b0c57ff1ad4459a1ee736bfce906c4, e2d876b2b93232f89d501a2bf142d3e5236d74e3 (FINAL) | R17 fixes; §9.4 mixed-sign CRT involutions, 3-state windmills at 73, 2521, even barren orbit at 241; exact scope of K fixed points (prime-power k, companions in one interval) | ACCEPT-WITH-FIXES (one sentence owed, §11) |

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

## 3. Pin 52a8a80896df — detailed audit
* Replay `scripts/z114_windmill_cuts.py | diff -u data/z114/windmill/cuts.txt -`: identical (5.9 s).
* Lemma 1 (PROVED, agree): independent replay `RWINDMILL-scratch/lem12.py`, p≡1 (8) < 4000, every A: L=ℓ(A)−1, R=ℓ(p−A)−1, 0 failures.
  Proof of the move counts is a sketch — fix (b).
* Lemma 2 (PROVED, agree; hand-checked): x−u, y−v strictly increase along paths; transfer matrices are products of
  [[1,0],[1,1]], [[1,1],[0,1]], with M^T acting on (u,v); b≥1 ⇒ v > b x′ ≥ b²y; b=0 ⇒ (det 1) a=d=1 ⇒ x′=x, sign clash.
  Replay: 11 477 positive diagonals, 0 orbit collisions. Fix (a): make "det ⇒ a=d=1" explicit.
* Prop 3 (PROVED, agree; hand-checked, R2.1 independent proof): exceptional word has A=(p+u₀)/q=T+1, covered by the cap.
* §3 parity problem: correctly labelled open and correctly noted equivalent to the target under arbitrary selection.
* §4: EVIDENCE nulls, one engine; adequately scoped.
* Fixes requested: (a) det remark; (b) expand Lemma 1 counts; (c) cite least-nonresidue-rooted dead selectors (FRONTIER §6
  z58, (J)106) and distinguish containment from selection; (d) say cap flags are outside S.

## 4. Live findings after the pin (reviewer)
* **R4 (reviewer EVIDENCE, `RWINDMILL-scratch/classes.py`).** Positive Lemma-2 diagonals grouped by class of disc 4p
  (p≡1 (8) < 3000, 101 primes): principal-class count odd at 48/101, no fixed odd-class pattern. Assessment: at h⁺(p)=1
  primes "h⁺ odd" carries no information, so gemini-3's h⁺ anchor cannot be the operative parity input; the parity must
  come from an explicit fixed-point count. Author concurred (live 19:34; "paired proper cycles don't cancel at 577").
* **R5 (reviewer replay, `RWINDMILL-scratch/t2par.py`, exact).** Unordered Type II solution count of 4/p is odd at only
  48/101 primes p≡1 (8) < 3000. Hence the polarized reflection w→−w (Fix = exactly Type II) cannot be half of a
  two-involution argument with a known odd fixed-point count on any X whose w=0 slice is all of Type II (bijective
  normalization); only a reflection-stable odd sub-selection could, which is Z62 P0 again.
* **R6 (reviewer, PROVED-elementary objection).** Lateral pencil p+4D=kf+4w² (D=Ga², f=4Lc−1) checked. In the k–D
  incidence graph, w↦−w maps each edge to a parallel edge between the same vertices, so it acts trivially on vertices and
  components; deg(k) ≡ #{w=0 flags at k} (mod 2) and handshake is tautological. GRH bounded-radius connectivity is a
  reachability statement ((J)82 pattern) and cannot force w=0 without an independent degree-parity evaluation (B2).
  Any write-up of the linkage must be labelled rel. Lean-checked, unrefereed GRH.

## 5. Pin f509e5ac2f65 — detailed audit
* Replays: `z114_windmill_pencils.py` and `z114_windmill_cuts.py` diff-clean.
* R3 fixes (a)–(d) all incorporated (det remark, Lemma 1 count proof expanded, Z58_WITNESS/(J)106 cited with containment vs
  selection distinction, cap flags outside S).
* Lemma 4 (PROVED rel. Z62_PARITYF Prop 1.2/Cor 1.4): independent replay `t2par.py` gives the same Type II counts at all 10
  panel primes (2,3,2,4,6,7,3,2,10,6). At composite 105 the raw count (11) differs from the normalised one (2): state it.
* (2), Q_K/Q_D discriminants, central sign χ(kD)=−1, R-invariance, 409 bridge (exact rational check of the endpoint): hand-checked.
* Prop 5 (rel. Lean-checked GRH, unrefereed): key congruences, shear identities, height bound, w≠0 and sign compatibility
  hand-checked; GRH prime-count input standard. Prop 6: outline only.
* Main objection: Props 5–6 prove only NEGATIVE method statements; a certified single instance would refute the same
  implication unconditionally. Recommend demotion (LANE: no safe-lemma sprawl).
* **R8 (reviewer, on live 20:19).** Directed arcs k→D (k|w), D→k (L|w): opposite arcs at a pair ⇔ kL | M_k+D ⇔ Type II
  (hand-proved, agree; 149713 4-cycle hand-checked). Each arc is one CRT half of the Type II divisibility plus a QR
  condition; digraph structure forces cycles, not 2-cycles; pigeonhole needs per-pair arc density > 1, available only for
  L=1 (the k | p+4 family, which fails i.o.). Reformulation of B2, not a forcing.
* **R9 (reviewer replay `RWINDMILL-scratch/aeqb.py`).** a=b states of the shifted set (w>0) are odd at only 127/267 primes
  p≡1 (24) < 2·10⁴; k=3 a=b states not unique (241, 433). Swap a↔b has no known-odd fixed set; the k=3 least-w₀ anchor is
  a selection, and the deleted diagonals must be accounted for by the second structure.
* **R10.** The H/V moves of live 20:42 are relations, not involutions; "all small states within ≤7 moves of the anchor"
  (rel. GRH) is reachability (retired by the author at 20:33; R6/R8). Requested decisive test: degree parities in the
  H∪V multigraph (handshake form of Z62 P0(b)).

## 6. Pin 420b986c4fac — detailed audit
* Replays `z114_windmill_{anchor,pencils,cuts}.py`: all diff-clean.
* Prop 5 (PROVED, agree): anchor exists (w₀²≡M₃ mod 9, M₃≡1 (3)); S has exactly one fixed point; |X| odd by construction.
  The constructive half (J) presupposes a path to a centre — tautological; the converse half (odd anchor component ⇒
  a J with only central fixed points forces a centre there) is correct and trivial.
* Thm 6 (PROVED rel. Lean-checked GRH, unrefereed; reviewer outline-check): steps 1–3 hand-checked (congruences, CRT
  sizes kmd ≤ k⁴p^{4η}=o(√p), refactor admissibility m≡k (4L), step-3 divisibility a | G′). No error found.
* Author's own data: anchor has even degree in the shear/swap key graph, other odd non-centres 5/8/14/21 at
  73/193/241/409 — handshake dead.
* F1 sharpening (reviewer, PROVED-elementary): at odd squares n≡1 (24) the anchor exists, |X(n)| odd, X(n) has no
  centre (T1) ⇒ no involution with only central fixed points exists on X(n). Any uniform J must use primality in its
  definition; transport theorems whose algebra is n-uniform cannot be completed into forcing.
* Fixes: (a) remove "certificate-fixed second involutions on the panel" from the Result line / relabel as tautological;
  (b) say |X| odd is by construction; (c) state the F1 lemma above; (d) Thm 6 = reachability, Triage NULL/METHOD-CX.

## 7. Pin d7b1ec83ebd4 — detailed audit
* Replays roots/anchor/pencils/cuts: diff-clean.
* R11 fixes: Result line no longer advertises the panel J; panel construction relabelled tautological; F1 lemma stated
  (odd squares ≡1 (24): odd |X|, no centre ⇒ no exit involution); sign-chamber remark (empty at squares by Jacobi);
  Thm 6 relabelled as permissive reachability. R12: χ-chamber GRH transport dropped.
* Prop 7 (PROVED, agree): (4) is an involution on root classes, K side free (b²≡−1 mod k≡3 (4) impossible), X side odd
  iff x is a prime power with χ(x)=−1.
* Thm 8 (PROVED elementary, agree; full hand check in WINDMILL.review R14). Independent replay `thm8.py`:
  8 210 400 first K-turn lifts from all non-exit edges with x≤√p, p≡1 (24) <1500: 0 exits; (7) never violated
  (min ratio 1.0000068). Scope: only starting edges with x₀≤√p; only alternating (4)-turns.
* Fixes (minor): explicit induction step; scope note for x₀>√p; FRONTIER §6 merged one-liner.

## 8. Pin befbaf2003b6 — Corollary 9
* Hand-checked in full (WINDMILL.review R15): t≥2, k=t+b², M=tC, p+k−1>2x, (7)+(8) induction; both exit
  presentations verified algebraically; 3001 control (G,A,B,c)=(3,252,1,11) verified.
* Reading: exits from S-fixed odd sources form a sub-family of (★) ∪ (López b=1 line) (PROVED); that sub-family is
  empty at all 8 panel primes (author EVIDENCE) — S-fixed sources fail as forcing sources there.

## 9. Pins d32e4e15ded8 / f957c306b199 — §9.3
* Replays diff-clean at f957c306b.
* Theorem 10 (PROVED, agree; hand-checked in WINDMILL.review R17): forest structure, unique root per component, all Type II
  exits incident at the root K vertex; 409 examples verified.
* G≥2: explicit unipotent I+nuv^T gives infinitely many root components per proper class (checked) — no finite count.
* G=1: ordered roots = h(−4p)/2 (PROVED rel. Gauss reduction + genus theory; hand-checked). Independent replay
  `RWINDMILL-scratch/g1count.py`: equality at all 89 primes p≡1 (24) < 6000, and all G=1 exits on root K labels.
* Prior art: forms [x,4GW,Gk] of disc −4Gp are WINDMILL_REDUCTION §2 Lemma 2.4 ES-forms (cited by author). §9.3 is a
  sharpening (exits confined to roots), not forcing; root-count parity is a Rédei-type question ((J)93) and cannot see
  exits (193: one root, no exit).

## 10. Final pins f96b68c57 → e2d876b2b (FINAL)
* Replays at e2d876b2b: roots/anchor/pencils/cuts all diff-clean; `git diff --check 063c7bff1..e2d876b2b` clean; only lane
  files touched (notes/z114/WINDMILL.md, scripts/z114_windmill_*.py, data/z114/windmill/*). No master-file edits.
* R17 fixes incorporated (W>√p remark with 937 (67,79,33); Result line covers §9.3; Triage split).
* §9.4 (PROVED by substitution): independently re-implemented from the note's text (`RWINDMILL-scratch/crt94.py`, own
  CRT + half-bit code, back-step involution assertions): 73/G=2 and 2521/G=11 three-state orbits end in K-fixed exits
  ((G,a,b,c)=(2,5,2,1) at 73); 241/G=2 two-state orbit ends X-fixed non-exit. "Exact scope of the new fixed points"
  (K-fixed ⇔ exit with k a prime power and W,V in one interval (hk,(h+1)k)) hand-checked: W′=V, k|W+V, W unit mod k,
  a one-factor flip equals −r mod k only if that factor is all of k.
* Hostile reading (R18): X fixes every state whose x is a prime power, so Fix(X) contains a large non-certificate set
  of uncontrolled parity; forcing would need the same unevaluated source count as Prop 7.

## 11. Outstanding fixes (minor; none blocks export)
1. §9.4: add the R18 sentence (X fixes all prime-power-x states; their count is the unevaluated parity).
2. Review line: §9.4 now reviewed (R18, this report).
3. §8 Thm 6: keep "outline-checked GRH input" in any export wording.

## 12. Leads inventory (from WINDMILL.leads at 21:48 UTC; reviewer assessment)
* KEEP (author): local root arithmetic imbalance (Prop 7 odd X sources vs free K) — genuine but local; any use needs a
  finite truncation where residue classes lift with controlled parity (R13.2) — that is the B3/B2 core.
* KEEP (author): mixed-sign CRT transfer of §9.4 (not its stopping rule) — escapes sterile trees but preserves sf(G);
  no global finiteness/oddness.
* KEEP (author): χ-chamber source (F1 repaired by construction, set empty at squares) — no second involution.
* RETIRED (author, reviewer agrees): q-star selection/descents (2521/9601/21841 failures); GF(2) marking dictionaries
  (3361); h⁺-only hook on diagonals (R4); reflection w↦−w on full Type II (R5); k–D incidence connectivity (R6);
  directed arcs (R8, CRT split of B2); anchored transport Thm 6 as forcing (R10/R11); exact complementary-divisor
  lifts (Thm 8/Cor 9); square-factor toggles inside a component (Thm 10); §9.4 stopping rule (zero K fixed points at
  577, 3361, 5569, 9601, 21841).
* Root cause of every death (Assessment, author and reviewer agree): the simultaneous mark kL | M_k+D (B2); parity
  sources available here are either by construction (selected anchor) or local (residue classes), never a global
  odd count tied to exits.
* Suggested FRONTIER §6 merge (into the windmill/parity line): "z114 `notes/z114/WINDMILL.md`: Heilbronn/Euclid-cut
  and polarized Type II windmills localise targets (q-star, PROVED) and classify exits (one K root vertex per
  reduction tree, PROVED; G=1 trees = h(−4p)/4), complementary-divisor root involutions escape convexly (PROVED), but no
  uniform exit involution: every forcing reduces to kL | M_k+D (B2); gemini-3's h⁺ anchor is vacuous at h=1."
