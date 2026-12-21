# REVIEW_LADIC — cross-lab live hostile review of LADIC (z115)

Reviewer: RLADIC (Claude Opus 5.5). Author: LADIC (GPT Astra), branch `side-agent/z115-ladic`, worktree `…-agent-worktree-0018`.
Base `31fba10c0`. Critiques in full: `D/LADIC.review` (D = `.pi/side-agents/campaign-z115`). Replays: `D/RLADIC-scratch/`.
Status: FINAL. Final author SHA `470041e1adf25f893ff1952706c871dec246f8c9` (01:59 stable checkpoint; author stopped after a third provider
"Request blocked" at ~02:13 UTC, no LADIC.done; director designated this SHA as final). Tree clean at that SHA.

## 1. Pins reviewed
| UTC | SHA | content | verdict |
|---|---|---|---|
| 23:48 | `4fff055df84599ee2cf03fad4e4e38ec3d4d6de1` | notes §§0–4 (affine symbol (1), Heisenberg/Merel compact-lift criterion, Fricke coefficient (4)), `scripts/z115_ladic_symbols.py`, `data/z115/ladic/symbols.txt` | ACCEPT-WITH-FIXES (§6.1) |
| 00:18 | `7e1209baf04b69405752345bda416f1f0a6594cb` | §5 extremal cyclotomic trace (5), `scripts/z115_ladic_trace.py`, `data/z115/ladic/trace.txt`; §1/§3 wording fixes | ACCEPT-WITH-FIXES (§6.2) |
| 00:27 | `1e636aba7d3c9fbe3f697dcdb3e050b7607762bc` | §6 Hardy separation (7), Dedekind lift (8); §7 Siegel periods (9), Hecke transfer (10), scale spectrum (11); `scripts/z115_ladic_hecke.py`, `data/z115/ladic/hecke.txt` | ACCEPT-WITH-FIXES (§6.3) |
| 00:36 | `960855d7485ee20d5f3909894b698acc378c92ed` | §8 divisor-free Type I/II matches (I),(II) for unit pairs at any n≡1 (L); `scripts/z115_ladic_match.py`, `data/z115/ladic/match.txt` | ACCEPT-WITH-FIXES (§6.4) |
| 00:55 | `04b372b11e47fdd2b122ea6057a083027b346b69` | §9 factor-three gap (12)–(14); `scripts/z115_ladic_gap.py`, `data/z115/ladic/gap.txt`; §8 retitled per #14 | ACCEPT-WITH-FIXES (§6.5) |
| 01:18 | `03067b8479595aa4c3ac53ae9b5038917293fff0` | §10 positive cap 5S≤d+4 (15), 1/5 family at n=24k+1, transfer identities; gap script/data extended | ACCEPT-WITH-FIXES (§6.6) |
| 01:29 | `3be14e43f4165a352ad0d5872d937bbb82d424ba` | §11 common-dilation transfer (16), square-wave residue formula (17); `scripts/z115_ladic_projection.py`, `data/z115/ladic/projection.txt` | ACCEPT-WITH-FIXES (§6.7) |
| 01:42 | `93ecb229d9e6bc2014f282a2c4d2dc4b0a906ccc` | §12 regularised Hardy sums at shifted levels, A_g, Möbius projector (20); `scripts/z115_ladic_projector.py`, `data/z115/ladic/projector.txt` | ACCEPT-WITH-FIXES (§6.8) |
| 01:53 | `7e4f7184b5672a4d5ae71b9352059e0af8774b05` | §13 sparse additive-mode leakage bound (21)–(22); R24 fixes in §0/§12 | ACCEPT (§6.9) |
| 01:59 | `470041e1adf25f893ff1952706c871dec246f8c9` | Review-line update only (§0); FINAL author SHA | ACCEPT-WITH-FIXES overall (§5); all 7 replays OK |

## 2. Live critiques (summary)
* #1 23:31 — Heisenberg lift: H²(Γ₀(p)/±;F_ℓ)=0 for ℓ≥5 (free product) ⇒ non-cuspidal lift always exists, ambiguous by H¹;
  only the cocycle (determinant) term is canonical; Z is homological on ker(dlog,Ψ) cover; class-2 finite quotient ⇒
  EISEN Thm 7.1 realisability (cannot obstruct ν=1); Merel identification must be sourced/normalised.
* #2 23:35 — group-ring lift C is Shapiro-homological on ±Γ₁(p) (Stevens/Busuioc–Sharifi Eisenstein class); additive
  real functionals on Θ from it are only the ψ=1 part ⇒ X₀(p) pullback ⇒ §13 cap; selector splits need a random null.
* #3 — record/zero-slack characterisation is `notes/z110/FREE.md` Records (priority); "≤1 interior zero slack" is B2 verbatim;
  normalisation of C replayed (twisted triangle/inversion exact at 13,17,29).
* #4 — pin 1 audit (below); hostile notes on the P_A(t) mod-p trace plan (weighted count, degree ≫ p, linear relations
  cannot localise record zeros).
* #5 — Siegel-period/Hecke direction: classical linear object; the rectangle "positive avatar" is the q+1-sublattice partition
  identity (tautological positivity; zeros propagate downward, wrong direction for "few contacts"); level-qp summands leave
  the prime-level decoder.
* #6 — N(q) rectangle formula replayed (564 brute-force tests, 0 mismatches); corner r_t=s_t=1 with 4t|q is the standard
  Type II tuple (a,b,d,D₀)=(i,y,t,q/4t) — re-encoding; heuristic "min q* ≡0 (4)" counterexample 114601 checked (prime, ≡1 (8),
  χ(87·412)=−1, 87·412·16−87−412=5p, q/t=16/5).
* #7 — U_iU_y support criterion replayed: exact pairwise bijection with ordered coprime Type II pairs at all 59 primes
  p≡1 (4) below 700 (828 pairs). Dictionary; support patterns are not finitely many character conditions; demand F2/4545
  discipline for the planned polynomial/rank step.
* #8 — ε-inequality replayed pre-pin; only the phase ε=+ on m≡0,1 (4) works.
* #9 — pin 2 audit (§6.2).
* #10 — Hardy-sum separation Z=J_i+J_y−1 replayed (all pairs), f≡(i/p) mod 4; "4iy | f(i)+f(y)>0" hits include non-primitive
  pairs, primitive projections = coprime Type II pairs (59 primes <700). Covering-congruence shape (J_i depends on p mod 4i)
  ⇒ B1 for finite pair sets, B2 at a prescribed p.
* #11 — pin 3 audit (§6.3).
* #12 — automatic positivity, J reciprocity and the Type I/II divisor-free pair forms replayed (16504 pairs); identified as the
  ET e-slice forms of FRONTIER §2 with e eliminated — B2 moved to the pair search with tied modulus 4iy.
* #13 — pin 4 audit (§6.4).
* #14 — deflation: at a fixed pair ET's e is already forced (least positive residue of −n mod M, since e≤u+v<M), so
  "divisor-free" is no structural gain; the real content is J_i+J_y=(i+y)/e₀ (author agreed 00:44).
* #15 — square-wave autocorrelation S=Σcos(π⌊Va/d⌋/2) replayed (3864 pairs) and the 1/3 gap (d<400); rigidity of a single
  pair; any use needs weights concentrated on solutions (B3).
* #16 — pin 5 audit (§6.5); R16.4 Hecke (10) analytic check.
* #17 — 1/5 resonance family replayed; higher modes cannot cross the gap; any a/b→1/1 transfer must fail at 8/241, not apply at 4545.
* #18 — positive cap (d+4)/5 replayed pre-pin.
* #19 — pin 6 audit (§6.6).
* #20 — non-primitive t-class transfer replayed (28119 pairs, error bound nearly sharp; t|g ⇒ primitive pays, 32/32);
  never passes at 625/4545; it is a resolution identity for the primitive (u,v) condition, not supply.
* #21 — pin 7 audit (§6.7).
* #22 — level-shift tower: a detector of the (already decidable) fixed-pair condition; aggregate over pairs is B3.
* #23 — bookkeeping of the Möbius projector; screens for any evaluation (625 must give 0; mean-square formulas are square-blind).
* #24 — pin 8 audit with the requested stress tests (§6.8).
* #25 — the "coherent high-frequency summation" requirement is B3 in Fourier form.
* #26 — pin 9 audit (§6.9).
* #27 — fix ledger at stable 470041e1a (only optional pin-2 F1 sentence outstanding).
* #28 — L=4ℓ statistic: at the UNSHIFTED level its matches are Type II with ℓ|D₀ (false at 13, 37, … for ℓ=3; 41, 61, … for
  ℓ=5; computed); with shifted levels (as proposed) this objection does not apply (R28.2 correction).

## 3. Independent replays (RLADIC engine: pure Python/sympy, `D/RLADIC-scratch/`)
| claim | script | result |
|---|---|---|
| board collision pairs (26881: 114/21237; 15121: 1375/602) χ, HJ, A¹² | `hj.py` | reproduced |
| parity law Ψ/gcd(12,p−1) odd ⇔ χ=−1, p≡1 (8) | `eis.py` | 0 mismatches at 17,41,73,89,97,113 (all A) |
| Merel-degenerate pairs p<4000 | `merel.py` | 73 pairs incl. board 23/23 subset |
| R ≡ −4M/3 mod ℓ | `rcheck.py` | 291/291 pairs, p<1500 |
| records of Aj mod p = HJ length (FREE §1) | `rec.py` | all A at 17,41,101,409,1009 |
| twisted relations of (1) | `gring.py` | exact over ℚ[G], all x at 13,17,29 |
| §1 crossed hom via independent Schreier evaluator | `crossed.py` | 0/40 random-product failures at 13,17,29; generators recovered |
| §3 formula (4) | `coef4.py` | 0 mismatches, all (A,j), p=13,17,29,41 |
| §4 board pairs (a,b,Z) | `heis.py` | (5,4,1)/(5,4,5) at 15121; (4,4,2)/(4,4,0) at 26881 |
| pinned script | `pin1/s.py` in repo layout | REPLAY-OK (5.5 s) |
| rectangle count N(q)=q−1+2Σ(q+1−e_t)₊ (live 00:07) | `rect.py`, `rect2.py` | 357+207 brute-force tests, 0 mismatches |
| 114601 heuristic counterexample (live 00:07) | inline sympy | confirmed |
| U_iU_y support ⇔ coprime Type II pair (live 00:11) | `gr4.py`, `gr4c.py` | exact equality of pair sets, 59 primes <700 |
| §5 (5): Z≤d−1, equality ⇔ Lh|q, primitive counts | `ztrace.py` | L=4: 8 primes ≤113; L=8: 6 primes; 0 violations/mismatches |
| §5 Galois form of W | inline | all k at 13,17,29,41 |
| pinned script pin 2 | `pin2/t.py` | REPLAY-OK (4.9 s) |
| Z=J_i+J_y−1; f(i)≡(i/p) mod 4 (live 00:20) | `hardy.py` | all pairs at 13,17,29,41 |
| Hardy criterion ⇔ Type II (primitive projection) | `hardy2.py` | 59 primes p≡1 (4) <700, 0 mismatches |
| §6 separation at L=8; (8) three forms + congruences | `sep8.py` | all pairs at 17,41,73; all i at 13,17,29,41,409 |
| §7 (9) vs numerical Siegel-unit periods | `siegel.py` (mpmath) | 512 tests, max err 3e−28 |
| §7 Hecke transfer (10) with ANALYTIC periods (not via (9)) | `hecke10.py` (mpmath) | p=13,17, q=2,3,5, 336 tests, max err 6e−24 |
| pinned scripts pin 3 (trace, hecke) | `pin3/` | REPLAY-OK; composite controls 625, 4545: 0 matches |
| positivity automatic; J_i(p)=J_i(p⁻¹ mod 4i); pair forms ⇔ ET e-slice (live 00:28–00:30) | `recip.py` | 0 failures (6 primes; 5669; 16504 pairs) |
| §8 (I),(II), divisor recovery, inversion, mod-4 law; composite n, L=4,8, non-coprime | `sec8.py` | 14496 pair tests, 0 failures |
| pinned script pin 4 | `pin4/m.py` | REPLAY-OK (2.4 s) |
| mixed edge at 8/241 (42,53,e=95) (live 00:44) | inline | 336|336, 424|22896 ✓ |
| S=J_i+J_y square-wave formula; S/d≤1/3 unless V≡1 (4d) (live 00:51) | `sq.py` | 3864 pairs; d<400 max 1/3 at (3,5) |
| §9 dichotomy (12) for d_I, d_II, composite n incl. 625, 4545 | `gap9.py` | 51022 tests, 160 matches (S=d), 0 violations |
| pinned script pin 5 | `pin5/g.py` | REPLAY-OK |
| 1/5 family (1,(p+3)/4), p≡1 (24) (live 01:11) | inline | S/d_II→1/5⁻ at 12 primes 73…673 |
| §10 (15) cap + equality classification | `cap5.py` | all d<300: 0 violations, 117 equality cases exact |
| §10 "only V∈{5,5⁻¹} above 1/5" for d≥200 | `cap5np.py` (numpy) | d∈[200,700]: 0 exceptions, max other 0.12 |
| §10 example n=24k+1 incl. squares | inline | 25, 49, 73, 241, 625 exact |
| pinned script pin 6 | `pin6/g.py` | REPLAY-OK (1.3 s) |
| non-primitive t-class approx. and t|g payoff (live 01:28) | `gtrans.py`, `gtrans625.py` | 28119 tests 0 violations; 32/32 pay; 0 passes at 625, 4545 |
| §11 (17) + error bound | `f17.py` | 16242 random cases, 0 failures |
| §11 necessary g | hD | `ghD.py` | 54/54 transfers |
| pinned script pin 7 | `pin7/pr.py` | REPLAY-OK |
| §12 (14) at shifted levels incl. nonunit | `reg12.py` | 25344 summands (2890 nonunit), 0 failures |
| §12 A_g vs Σ W_g(t)/t⁴; A_g≥1 on true pairs; W gcd-dependence | `ag12.py` | 512 cases, max scaled err 0.051; 0 violations |
| pinned script pin 8 | `pin8/` | REPLAY-OK |
| §13 (21) constant sanity | `b21.py` | 288 cases, ratio ≤0.025 |
| all 7 pinned replays at stable `470041e1a` | `final/` | symbols, trace, hecke, match, gap, projection, projector: all OK |
| primes with no Type II tuple having ℓ|D₀ (ℓ=3,5) | inline (`gr4.typeII`) | 24 (p≡1 (12)) and 21 (p≡1 (20)) below 1500 |

## 4. Reviewer lemmas [RLADIC, unverified by author unless noted]
* **Free lifts (R1.1).** Γ₀(p)/±1 is a free product of ℤ/2's, ℤ/3's and ℤ, so H²(Γ₀(p)/±1;𝔽_ℓ)=0 for ℓ≥5: Heisenberg lifts of
  two characters always exist and are ambiguous by H¹; only the cuspidal lift is obstructed (one class; = §2's Merel sum).
* **Secretly homological (R1.2, R2.2).** The class-2 coordinate Z is a homomorphism on ker(L₀,Ψ mod ℓ); the group-ring
  cocycle C is, by Shapiro, a class on ±Γ₁(p). (Author agreed.)
* **Additive ⇒ augmentation (R2.3).** A real λ∘C additive on Θ must be G-invariant (d:Θ→G onto), hence an X₀(p) pullback,
  hence under EISEN §13's m/2−1 cap. (Author adopted in §1.)
* **Nilpotent realisability (R1.3).** Finite class-2 images cannot obstruct ν=1 (EISEN Thm 7.1 pattern).
* **Sublattice partition (R5.2).** Σ_{L⊃qΛ, [Λ:L]=q} #(L∩Ω) = #(Λ∩Ω)+q#(qΛ∩Ω): the "positive Hecke avatar" is tautological and
  propagates emptiness downward. (Author adopted in §7.)
* **Forced e (#14).** In ET Lemma 1.2 at a fixed pair, e≤u+v<M and e≡−n (resp. −n⁻¹) mod M force e; §8's gain is only the
  formula (u+v)/e=(J_i+J_y)/g. (Author adopted.)

## 5. Final verdict (at `470041e1a`)
**ACCEPT-WITH-FIXES as scoped, Triage NULL.** No CLAIMED item; no ES / Type II / eventual-ES claim is made or supported.
What the lane established (author labels; my audit in brackets):
1. *ℓ-adic layer (PROVED, elementary).* An explicit group-ring crossed symbol C (Siegel-unit periods) on Γ₀(p); its mod-ℓ
   Heisenberg layer (L₀, −Ψ/12, Z) has a forced cusp central value R/2=−2M/3, so a cuspidal lift exists iff the Merel sum
   M≡0 (ℓ) [independent Schreier evaluator; R≡−4M/3 on 291 pairs]. This is a p-invariant at the cusp, **not** a
   loop-local constraint; additive real shadows on Θ are augmentation only (§13 cap applies).
2. *Dictionaries (PROVED).* (4): Fricke coefficients = inversion counts, contacts = FREE §1 records; (5): Type II ⟺
   equality in a pointwise-bounded box sum ("cyclotomic trace"); (7)/(8): Hardy-sum separation Z=J_i+J_y−1 and the
   integer lifts F_i≡(i/p) (4); §8: ET Lemma 1.2 Type I/II tests at a pair with the cofactor (u+v)/e computed by J_i+J_y
   (e was already forced at a fixed pair, #14); §9: factor-three rigidity gap; §10: positive cap (d+4)/5 with the square-blind
   1/5 family; §11: common-dilation transfer to the primitive pair, paid for by g|hD on the witness; §12: Möbius-projected
   quadratic detector = weighted Type I+II pair count at p with O(p⁻³) leakage (no lower bound — B3); §13: sparse additive
   modes (≤p^{3−η} per cell) contribute o(1) — the independent-evaluation attempt ends at B3.
**Labels.** §§1–4, 5, 6, 8, 9, 11, 12 (as identity), 13 (for that expansion): PROVED, elementary/rel. ET Lemma 1.2; §7: PROVED
rel. classical θ/η transformations (formula (9) and Hecke (10) independently confirmed numerically by me to 1e−24…1e−28);
§10: PROVED (lattice argument d≥200 + exhaustive d<200; my scans d<300 and [200,700]); board splits, first-corner tables,
114601/225289 min-q counterexamples, composite controls: EVIDENCE. Merel's rank criterion is cited via Lecouturier
arXiv:1709.09114 Thm 1.1 (Merel 1996 unopened); the lane's own statement (cuspidal lift ⟺ M≡0) is proved elementarily.
**Remaining fix (optional, minor):** pin-2 F1 — one sentence after (5) that the bound is pointwise and equality is the B2
atom (present in the proof, not in the statement). No other open objection. [all replayed independently; composite and
   L=8 controls behave as F1/F2/F3 require]
3. *Kills / METHOD-CX (EVIDENCE).* Board collision pairs split by Z (selector only); minimum-q corner rule fails at 114601
   (and 225289); mixed Type I/II edges exist at 8/241 (no payoff); P_A(t) trace retired (no evaluation, degree ≫p).
**On the lane's question** (can ℓ-adic / nonlinear Eisenstein functionals force ν=1 at a prescribed p?): no forcing found.
The ℓ-adic content collapses to a cusp-supported p-invariant (Merel sum); every loop-level object produced is either linear
on a cover (group-ring cocycle = Γ₁(p) homology) or an exact re-encoding of Type II/ET whose attainment is the B2 atom
(tied modulus 4iy / records). Proposed FRONTIER §6 line (one, merged): "ℓ-adic/Heisenberg Eisenstein lifts at level p:
the cuspidal obstruction is the Merel sum (peripheral, p-invariant); the group-ring Siegel-period symbol yields exact
Type II/ET dictionaries (records, box trace, Hardy-sum pair test with forced cofactor, 1/3 rigidity gap) but no attainment
— B2 (`notes/z115/LADIC.md`)." STATUS: none.

## 5a. Leads inventory (from D/LADIC.leads, pinned material only; reviewer opinion)
| lead (author) | author | reviewer |
|---|---|---|
| §2 depth-two (Heisenberg) obstruction = Merel sum at the cusp | keep | keep as dictionary/p-invariant; not loop-local, no forcing |
| §§1,3 affine group-ring selector, (4) contacts | keep | keep as exact dictionary (= FREE §1 records); selector only |
| low-jet equality / board-panel splits | retire | agree (generic-coordinate splitting) |
| P′_A(t) trace, Gram form of N | retire raw trace | agree (no evaluation; degree ≫p; linear relations can't localise zeros) |
| §§6–9 Hardy separation, divisor-free ET forms, 1/3 gap | keep | keep as dictionary + rigidity; attainment is B2 |
| direct unweighted sum >1/3; uncoloured mixed I/II transfer | retire | agree (B3; mixed edges at 8/241 don't pay) |
| §10 1/5 secondary mode | keep classification; retire same-e conversion | agree; square-blind (625) |
| §11 common-dilation transfer | keep, g|hD stronger than B2 | agree (harder than a match) |
| §12 Möbius quadratic detector | keep as detector only | agree: weighted pair count, lower bound ⟺ ES(p) = B3 |
| §13 sparse additive evaluation | retire | agree (B3 in Fourier form) |
**Excluded (unpinned, post-01:59 `.live` only, not audited as results):** the 02:10 "L=4ℓ generalized Hardy first harmonic /
weighted reflection kernel / linear independent evaluation" attempt. Reviewer notes on it (#28): at the unshifted level an
L=4ℓ statistic detects only Type II with ℓ|D₀ (false at 24 primes p≡1 (12) <1500 for ℓ=3, 21 primes p≡1 (20) for ℓ=5);
with shifted levels that objection lapses and the R23.2 screens (625→0, square-blindness, B3) apply. Retain only as an idea.

## 6. Pin reviews
### 6.1 Pin 1 — `4fff055df`
**Claims.** (§1) C_x of (1) extends to a crossed hom Γ₀(p)→ℤ[1/6p][G] with C(T)=0 (presentation via Schreier, relations (2));
(§2) for ℓ≥5, ℓ|p−1, H=(L₀,−Ψ/12,Z) is a Heisenberg lift; its central value at the cusp γ(1)=L^p is forced =R/2=−2M/3, so a
cuspidal lift exists iff the Merel sum M≡0 (ℓ); (§3) exact formula (4) for every coefficient of C(Wγ(A)W⁻¹), slack N_A(j)≥0,
contacts = records; (§4) board-pair splits, controls. Labels PROVED / EVIDENCE.
**Audit.** All replays above independent (own word/Schreier evaluator, own Dedekind sums). §2 argument read and correct
(ℓ≥5 needed for the ×3 and ×2 divisions and to kill elliptic images). §3 final summation read; carry lemma accepted on
exhaustive numerics at 4+8 primes and structure.
**Scope findings.** (4) is an exact dictionary: zero-slack set = record set of FREE §1, so the five-slice B2 target is
unchanged ("χ(A)=−1 with ≤1 interior contact"). Board-pair splits are selector data (one extra F_ℓ coordinate splits a pair
w.p. ≈1−1/ℓ generically; 22/24 at ℓ=5,7 and 256/339 long/long controls are consistent with that). The group-ring
cocycle is linear on the ±Γ₁(p) cover (Shapiro) and its additive real shadows on Θ are only augmentation (author agrees,
§1). Nothing here forces a short loop; author's Triage NULL is right.
**Fixes.** F1 dictionary wording; F2 priority caution (Stevens, Sczech, Busuioc/Sharifi, Fukaya–Kato); F3 keep Merel as
cited-via-Lecouturier; F4 note cover-additivity. **Verdict: ACCEPT-WITH-FIXES.** (F1, F4 applied in pin 2.)

### 6.2 Pin 2 — `7e1209baf`
**Claim (§5, PROVED).** L∈{4,8}, p≡1 (L) prime: for all 1≤i,y<p with q=i*+y* mod p, 0≠q≡0 (L), Z=Tr(W(ζ⁻¹)U_iU_y)/p
≤ d−1, Z integral, equality ⟺ Lh|q; some equality ⟺ L-Type II tuple (EISEN §6 for L=4 ⟺ ν=1).
**Audit.** Independent box enumeration (ztrace.py) at 8 (L=4) / 6 (L=8) primes, all ordered pairs: 0 violations, 0 equality
mismatches, primitive counts equal to the pinned table; F2: 241 has 4 primitive L=4 equalities and none at L=8 ✓. Proof read.
**Scope findings.** Pointwise bound: Z=g−1+Σ_{interior}f(m), f≤1 with equality only at m≡1 (L); so equality = "all interior
lifted box points ≡1 (L)" — the B2 atom in a new index set. The trace is an orthogonality rewrite of a coefficient sum;
no ℓ-adic/Eisenstein input. Triage NULL agreed (dictionary). Possible next lever (secant-weighted Dedekind reciprocity)
flagged with its expected collapse.
**Fixes.** F1 pointwise/B2 wording in §0/§5 and softer title; F2 honest §0 line on the ℓ-adic premise; F3 (advice);
F4 4545 control run. **Verdict: ACCEPT-WITH-FIXES.** (F2, F4 applied in pin 3.)

### 6.3 Pin 3 — `1e636aba7`
**Claims.** (§6, PROVED) Z=J_i+J_y−1 for all pairs; Type II at numerator L ⟺ F_i+F_y a positive multiple of Liy for some
i,y (primitive projection gives the tuple); for L=4 the Dedekind/half-sum forms (8) and F_i≡χ(i) (4) by Gauss's lemma.
(§7, PROVED rel. classical θ/η transformations + elementary Euler–Maclaurin) Siegel-unit period formula (9); the §1 symbol
coefficients are shifted Siegel periods; Hecke transfer (10); scale-spectrum formula (11); EVIDENCE: first-corner table,
minimum-q rule refuted at 114601 (and 225289).
**Audit.** All formulae replayed independently (sep8.py, hardy*.py, siegel.py numerically to 3e−28; rect.py for (11)).
Proofs of §6 read (anti-real kernel argument; threshold count; Gauss lemma parity) ✓. §7 cusp evaluation read in outline,
covered by the numerical test of (9).
**Scope findings.** (7) is an exact reformulation of Type II with tied modulus 4iy (FRONTIER §2 normal-form family); each
fixed pair sees only p mod lcm(Li,Ly) (B1), so attainment at a prescribed p is B2. The lane's ℓ-adic content is confined
to §2 (peripheral central value ∝ Merel sum; no loop-local constraint). Triage NULL agreed.
**Fixes.** F1 priority (Hardy↔Dedekind; generalized Dedekind sums for Siegel periods); F2 §0 sentence on tied modulus and
level-agnosticism. **Verdict: ACCEPT-WITH-FIXES** (minor). (F1 applied in pin 4.)

### 6.4 Pin 4 — `960855d74`
**Claim (§8, PROVED rel. §§5–6 and ET via CONDITIONAL_ES Lemma 1.2).** For L∈{4,8}, n≡1 (L), any positive unit pair (i,y),
g=gcd, M=Lguv: Liy | F_i+F_y ⟺ ∃e|u+v, M|n+e (Type II form); Liy | G_i+G_y (G_i=ni+J_i) ⟺ ∃e|u+v, M|ne+1 (Type I form);
a match forces J_i+J_y>0 and e=(i+y)/(J_i+J_y); J_i(n′)=J_i(n) for nn′≡1 (Li). At primes p≡1 (4): ES(p) ⟺ some match.
**Audit.** sec8.py independent over composite n (incl. 625, 4545, 45, 105, 225, 49), both L, non-coprime and above-n
indices: 14496 tests, 0 failures. Proof read. Citation checked (CONDITIONAL_ES l.76–82).
**Scope findings.** Exact dictionary: the ET divisor (e or t) is computed by a Hardy sum at a fixed pair; the pair search
with tied modulus Liy is untouched (B2). F1/F3 controls behave as they must (625 none; 4545 Type I only). NULL.
**Fixes.** F1 §0 dictionary/B2 clause; F2 keep L=8 claims tuple-level only; F3 priority "not checked".
**Verdict: ACCEPT-WITH-FIXES** (minor). (#14 deflation — e already forced at a fixed pair — applied in pin 5.)

### 6.5 Pin 5 — `04b372b11`
**Claim (§9, PROVED + finite check d<15).** L=4, any unit pair: S=J_i+J_y equals d∈{d_I,d_II} on a match of that type,
else 3|S|≤d (sharp at n=41,(1,13)); via (13)–(14) S is the square-wave autocorrelation under V=1−qi on ℤ/4d.
**Audit.** gap9.py: 51022 independent tests incl. composite n; sq.py: square-wave bound for all d<400. Proof read.
**Scope findings.** |S|≤i+y−2 makes the dichotomy contentful only for d<3(i+y), i.e. only at pairs that are already ET
near-solutions; it is a rigidity of the single pair, not an enlargement of the target. Forcing via averages is B3
(#15). NULL agreed.
**Fixes.** F1 small-d scope sentence; F2 §0 keep the dictionary summary of §§5–8. **Verdict: ACCEPT-WITH-FIXES** (minor).
(F1, F2 applied in pin 6.)

### 6.6 Pin 6 — `03067b847`
**Claim (§10, PROVED: lattice argument d≥200 + exhaustive d<200).** Off a match 5S≤d+4, equality iff d≡1 (5) and V∈{5,5⁻¹};
for d≥200 only V∈{5,5⁻¹} exceed 1/5; uniform near-cap family n=24k+1, (1,6k+1), also at squares; transfer identities
4Ai=ap+e, 4By=bp+e, 4(A+B)=qe; direct e=3 transfer fails at p=73.
**Audit.** cap5.py (d<300), cap5np.py (d∈[200,700]) independent; example replayed at 25,49,73,241,625; proof read.
**Scope findings.** Rigidity only; the near-cap value is square-blind (attained at 625), so the cap can never be the T1-false
step. NULL agreed. **Fixes.** F1 square-blindness sentence; F2 finite-check range in the theorem line.
**Verdict: ACCEPT-WITH-FIXES** (minor). (F1, F2 applied in pin 7.)

### 6.7 Pin 7 — `3be14e43f`
**Claim (§11, PROVED).** For i=gu, y=gv, d=gh: |J_i+J_y|/d > 1/B(g)²+1/(2g) ⇒ the primitive (u,v) matches (same type), via the
exact class decomposition (17) and |S/d−[t odd]/t²|≤(t−1)²/(2td); example 337,(15,255)→(1,17); necessary g|hD.
**Audit.** f17.py, gtrans.py, ghD.py independent; pinned script replayed; proofs read.
**Scope findings.** The vanishing threshold is bought with the condition g|hD on the primitive witness — strictly stronger
than a match; no supply. NULL agreed. **Fix.** Put the g|hD cost in §11's opening and §0 Scope.
**Verdict: ACCEPT-WITH-FIXES** (minor). (Fix applied in pin 8.)

### 6.8 Pin 8 — `93ecb229d`
**Claim (§12, PROVED as an identity).** With regularised J° at shifted levels N_r=n+4uvr, A_g=Σ_{r,h}(S/(gh))² ≥1 on true pairs;
P(H,L)=Σ_{m≤H}Σ_{a|m}μ(m/a)A_{aL} = 1_match·Σ_{odd t|(u+v)/e}φ(t)/t⁴ + O(H^{−2+ε}+H log L/L), uniform in the pair; summed over all
needed pairs (height ≤p²) with H=p⁴, L≈p¹² the leakage is O(p⁻³). No lower bound.
**Audit.** reg12.py (nonunit regularisation, 2890 cases), ag12.py (A_g asymptotics, W gcd-dependence, A_g≥1) independent;
Möbius/W_t(t) step read; pinned script replayed.
**Scope findings.** Exact weighted count of Type I+II pairs at p; "≥1/2" is equivalent to ES(p) and is precisely B3. Finite-
parameter projections can be negative. NULL agreed. **Fixes.** F1 explicit B3 label; F2 sign only asymptotic; F3 screens.
**Verdict: ACCEPT-WITH-FIXES** (minor). (F1, F2 applied in pin 9.)

### 6.9 Pin 9 — `7e4f7184b`
**Claim (§13, PROVED for this expansion).** Imposing nh≡−s (M) and expanding the remaining mod-g divisibility in additive
characters, retaining even p^{3−η} arbitrary modes per cell yields o(1) in total at H=p⁴, L≈p¹² (bounds (21), (22)).
**Audit.** (21) constant sanity-checked (b21.py); (22) and the final exponent read. **Scope.** Limitation of one expansion; the
B3 wall in Fourier form. **Verdict: ACCEPT.**
