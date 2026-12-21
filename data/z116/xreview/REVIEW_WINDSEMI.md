# REVIEW_WINDSEMI — cross-lab live hostile review of WINDSEMI (z116)

Reviewer: RWINDSEMI (Claude Opus 5.5), cross-lab to WINDSEMI (GPT Astra). Branch `side-agent/z116-rwindsemi`.
Investigator: WINDSEMI, branch `side-agent/z116-windsemi`, worktree `…-agent-worktree-0030`. Base `99d80fbd4`.
Scope: WINDSEMI's PUBLIC work only (D/WINDSEMI.live, .leads, .ready, .done; committed `notes/z116/WINDSEMI.md`).
Replays in `D/RWINDSEMI-scratch/` (D = `.pi/side-agents/campaign-z116`), own pure-Python exact (Fraction/integer) code.
Reviewer-originated mathematics is marked **[RWINDSEMI, unverified by author]**.

**Status: FINAL** — author `.done` 17:46 UTC, final author SHA `5e36785605020a4856e12f907de99fdec71b535e` (math unchanged since
`3e821e079`), audited 17:47 UTC: all ten author replays diff-clean at the final SHA, `git diff --check 99d80fbd4..HEAD` clean.
Overall verdict **ACCEPT** (all requested fixes applied); RECORD candidate §19 (odd ν≪p^{1/11}, ineffective, geometry by reading);
no ES claim, no CLAIMED. (Author had provider blocks 14:21–15:28 UTC, D/incident-WINDSEMI.)

## 0. Calibration (independent engine)
* `wl.py`: free-word decomposition in Γ(2)=⟨A=L²,B=R⁻²⟩, Rademacher Φ (product law checked on 2000 random pairs), ν via EISEN (5).
  ν=1 and cone membership on every Type II pair at 13, 17, 29, 409, 3361 (EISEN Thm 6.1 replayed).
* `cone.py`: paired-positive cone via EISEN §9 even-digit endpoints; min ν: 1 at 13, 409, 3361, 105; 2 at 4545, 25, 625;
  min odd ν at 4545 is 3 (11,6,10) — agrees with EISEN §9 / RMINWIND #5.
* `nuw.py`: on 514 cone loops (p=13,17,29 and 4545, q≤301) the real shear winding w of the positive nullword f·D⁻¹g⁻¹D equals ν
  exactly (exact crossing count; float angle sums are unreliable at exponents ~p²).

## 1. Pins reviewed
| UTC | SHA | content | verdict |
|---|---|---|---|
| 12:44 | `7f50108816c2193001a6c7f3e9eeedc57d12b27f` | §1 positive six-run nullwords in A^{1/p},B^{1/p} ⟺ ES(p) (decode to I/II by p-valuation); §2 width one, I and II as the two cut types; §3 width-one w=1 ⇒ N∈{6,8,10}, f∈{2,3,4} | **ACCEPT-WITH-FIXES** (§3.1); fixes applied in 8211768c1 |
| 13:02 | `8211768c17665dee09522b4320937a8f2a5a2928` | §5 Ω=K(a,2i), α=H−J Hardy lifts; §6 based width-one exact-denominator monoid, 4w=Σ(Ω(X)−Ω(Y)), w even at odd squares; §7 two-bridge law H_u+H_r=2−2w, single-II identities (8) | **ACCEPT-WITH-FIXES** (minor wording, §3.2); fixes applied in 68ca3f432 |
| 13:27 | `68ca3f432c886b3aff64670b0d483ba6096ec4f9` | §8 projective six-line extraction (R=4·ES denominator/p, (9), height bounds); §9 p-uniform locality (≤3200 factors); §10 supplied gcd-one submonoid ⟨X₂,X₃,revs⟩ at 3361 and a progression ⊂1 (840) with no extraction | **ACCEPT** (two wording notes, §3.3); onset wording amended in 87f5ba29f |
| 14:15 | `87f5ba29f2c63dca72a010021843aa9b6a3d7da1` | §11 T_p and Φ at Type II labels, (14); §12 two-candidate divisor decoder per C; §13 ≤2 primitive Type II triples per inverse class [a/b], one per c parity, common integer entry | **ACCEPT** (§3.4) |
| 14:34 | `36b8d019f828af3fdcd5c40dbe5610901e10b0bf` | §14 coupled-period gap UV/(4C³) ≤ 9/16 or =1 (peak ⟺ 2k | q+1), path rule (19), negative-peak exit = Type II lines c=1 or a=1, c≡2 (4) | **ACCEPT** (§3.5); wording fixed in 4a0f7b337 |
| 15:08 | `4a0f7b3375de930e98526a1892ce92f24ed07dee` | §15 cut/record arithmetic, record-product bound (20), negative cut graph diameter ≤3, simultaneous interior contact theorem (rel. Burgess–Vinogradov), descent screen (EVIDENCE); §14 wording | **ACCEPT** (§3.6) |
| 16:01 | `b12b9edf0e1f7121261795871fe940ae6f18f412` | §16 two parabolic traces ±2 on a Hardy pair with H/J/L cusp readings (24)–(26); §17 both traces on one pair ⟺ c=1 Type I/II for p≡1 (8), y/i≤969 (Pell exceptions beyond) | **ACCEPT** (§3.7) |
| 16:15 | `b41e008f0375fef367a4ebe2154294108ac1817a` | §18 one-index quadratic Hardy score R: at p≡1 (8), H_p(y)=−1, J_y>0 ⇒ R=1 (⟺ I/II with outer pair (1,y)) or R<3/4; R≥1/2 ⇒ explicit ES decode | **ACCEPT** (§3.8) |
| 16:42 | `c0758539b6b61def853931f59d4f5f27c4ff29dc` | §19 RECORD candidate: odd paired-positive based winding ≪p^{2/15}log²p at primes ≡1 (4) (trimmed directed coarea; rel. EISEN §§5–12, MINWIND §8) | **ACCEPT-WITH-FIXES** (by reading, §3.9); superseded by ecd23ec6b |
| 16:45 | `ecd23ec6b8d2e619c88aef8a08e1638d728b41c4` | §19 improved: odd winding ≪p^{1/10}√log p (side detours to P=1, deleted mass O(p log p/T), per-cut T=√(p log p/Q_j)) | **ACCEPT-WITH-FIXES** (by reading, §3.10); fixes applied in 6adbb3529 |
| 16:50 | `6adbb35298421697c14fced865c3befd2e8bc120` | wording fixes for §19 (ineffective, by reading, explicit imbalance inequality, multiplicities) | **ACCEPT** |
| 17:01 | `fae8c1ca34849de6f36e0729dca57d9f4241dee9` | §19.6 pressure step: the EISEN 400² block system has pressure root >9/11 (tangent sums at t=1/20 after x↦x/(6−x)); (34) ν≪p^{(1−δ)/2}√log p ⇒ ν≪p^{1/11} | **ACCEPT** (§3.11) |
| 17:03 | `0219f5a1382512c4c3866f997ce7cd6e53dc808e` | Review line; explicit cusp-fan coordinates for the §19.2 grid squares; no estimate changed | **ACCEPT** |
| 17:10 | `1e053fad7408cf683741e3b17f1cda0aaab88dbe` | §19.7 corollary: ≫p^δ edge-disjoint middles of length ≪p^{1/11} (residual min-cost flow + same cuts), prefix-free g words, ≫p^{8/11} free generators at one odd winding | **ACCEPT** (by reading) |
| 17:12 | `f72e205eb1dadb2d0821272d003283d0114904c2` | Review line; prefix code read letterwise | **ACCEPT** |
| 17:41 | `b248a06b09b379dfc86f44b094b2a4433733ac24` | §20 forced top of the signed Hardy spectrum: max of H_p on χ=−1 exactly at (p+q)/2 and partner; ordered layers 2H−2=p/r+O(r log²p) through q²; dual-peak exit at the top; CRT/Dirichlet failure through q^{2−ε} | **ACCEPT** (§3.12) |
| 17:44 | `3e821e07947546eaeceeffd8c75202ec6b0a0726` | §20.2–3: elementary O(N+|D|) layer error (replaces Fourier), exact selection rule (38) γ=1, α | N+1 up to p^{1/2−η} | **ACCEPT** (§3.12) |
| 17:45 | `5e36785605020a4856e12f907de99fdec71b535e` | FINAL: Review line only (records #45) | **ACCEPT** |

## 2. Live critiques (summary; full text in D/WINDSEMI.review)
* #1 12:31 — dictionary replayed; triage NULL; Bass–Serre: Type I is a length-2 tree path, not a Θ-loop, so EISEN/MINWIND
  winding results do not transfer; F1 must be run on longer nullwords.
* #2 12:33 — 8-run positive nullwords at 9. Its claim "no six-run at 9" was **wrong**, retracted in #3.
* #3 12:40 — retraction; six-run words with gcd(e,n)=1 exist at 9, 25, 49 (4 fractional runs): the six-run target holds at squares;
  only the I/II decode is prime-only.
* #4 12:49 — ν=w exactly; width one on the whole Θ-cone (proof sketch); Σ(h−1)<4w on 514 loops, attained at 4w−2; semigroup warning.
* #5 12:52 — pin review 7f5010881 (below).
* #6 12:57 — (1,2,1,2)-shape search: at 25, 49 every width-one exact hit has even w; odd-w hits exist but fail width; shape occurs at w=2.
* #7 13:06 — pin review 8211768c1 (below).
* #8 ≈13:12 — pre-pin requirements for the extraction barrier (which polygon, which reorderings, target completeness, uniformity, scope).
* #9 13:22 — 241 finite barrier replayed to length 3 with positive control (ν=1 element gives hits).
* #10 ≈13:35 — 3361 finite base replayed (all 4-subsets, 84 products, 0 matches).
* #11 ≈13:50 — pin review 68ca3f432 (below).
* #12 ≈14:00 — G−H hits: Type I or J_i+J_y=1 (no third kind, 13 primes); the e-relation needs ± orientation.
* #13–#16 14:05–14:15 — T(q) identity replayed (868 tuples); "T>0 odd" holds at exactly (p−1)/4 residues (character-level, not selective);
  ≤2 divisors per class mod 4C−1 replayed; ≤2 Type II per inverse class true only for primitive tuples.
* #17 ≈14:18 — pin review 87f5ba29f (below).
* #18–#20 14:22–14:33 — UV gap replayed (primes <2600; all classes C≤100); k=1 peaks are the (★) a=1 line (absent at (★) zeros);
  χ=− peaks decode and exist at all tested zeros.
* #21 ≈14:37 — pin review 36b8d019f (below).
* #22 14:41 — the §14 exit is López's Conjecture 1 (prior) with the A-branch restricted to even cofactor (applied in 4a0f7b337).
* #23–#24 14:45–15:04 — redistribution descent: screens to run; least-element logic (one-step descent ⟺ short word exists).
* #25 ≈15:12 — pin review 4a0f7b337 (below).
* #28 ≈16:05 — pin review b12b9edf0 (below).
* #29 ≈16:14 — pre-pin R-score data (4545 R=1 exactly at its two Type I tuples; squares empty).
* #30 ≈16:17 — pin review b41e008f0 (below); a=1 I∪II union has no prime zero ≤3·10⁶.
* #31–#33 16:19–16:37 — a=1 union zero range via prior census; extremal-maximizer route falsified by 6 exceptions; ground rules for the coarea RECORD.
* #34 ≈16:46 — pin review c0758539b (below).
* #35 16:48 — parameter warning for the 1/10 attempt (imbalance ≍ cut at T≍p^{1/10}√log p).
* #36 ≈16:49 — pin review ecd23ec6b (below); #35 resolved by per-cut T.
* #37 ≈16:52 — 6adbb3529 applies all §19 fixes; §19 ACCEPT (by reading).
* #38 ≈17:03 — independent mpmath check of the 9/11 tangent sums; exponent bookkeeping (34).
* #39 ≈17:05 — pin review fae8c1ca3 (below).
* #40 ≈17:06 — 0219f5a13 ACCEPT (text); all nine author replays diff-clean at this SHA.
* #41 ≈17:11 — 1e053fad7 §19.7 ACCEPT (by reading).
* #42 ≈17:13 — f72e205eb ACCEPT (letterwise prefix code).
* #43 ≈17:40 — maximizer replay (184/186 primes ≡1 (8) <6000).
* #44 ≈17:43 — pin review b248a06b0 (below).
* #45 ≈17:45 — pin review 3e821e079 (below); (38) replayed on 565,756 splits.
* final 17:47 — 5e3678560 audited: ten replays clean, diff-check clean.
* #26–#27 ≈15:30–15:48 — pre-pin EVIDENCE for the unpinned §16 idea: δ=(dd′−s²)/m always integral; all 448 δ=0 cases decode in HPARITY form.

## 3. Pin reviews
### 3.1 `7f5010881`
Replays: author `z116_windsemi_null.py` diff-clean. Independent: the 13 and 73 words are null, w=1, width one; the 5 word fails
width; the 9 word (9,18,9,3,54,3) has denominators 3. A Type I six-run word at 73 was built from (3). At n=9,25,49,121 (box 300) there is
no six-run solution with all fractional exponents of exact denominator n. An 8-run (1,2,2)-shape search (`s8.py`) finds 0 at 9,25,49 and
both hits at 13 (EVIDENCE).
Read line by line: §1 decode, §1 sign rigidity, §2 width/adjacency/h=1⇒p|k, (3) both ways, §3 half-plane lemma, alternate rescaling,
gap inequality and the three case analyses — all correct.
Fixes: (1) the F1 row claims square obstruction "restored" but this is proved only for N=6; (2) put the level hypothesis in the theorem;
(3) expand the proof of (4); (4) §0 should say the 8/10 shapes are undecoded.

### 3.2 `8211768c1`
Replays: author `bridge`/`null` scripts diff-clean. Independent: (5) on 3000 random Γ(2) words (Ω=K, α=±(H−J), H≡Jacobi mod 4),
0 failures; (6) on all exact-denominator cone loops at 13, 29, 25, 45, 4545, 625 (q≤201; 493 loops) and on the 13/73 one-turn words, two
25 w=2 words and a 73 Type I word, 0 failures, every bridge Y integral, Σ≡0 mod 8 at squares; (7) table reproduced.
Read: §5 proof, §6 monoid closure (correct basepoint discipline: the junction bridge is unchanged under based concatenation), angle-lift
correction, square parity, (8) matrix identity. Correct.
Fixes: scope the §0 "odd-square obstruction" to width-one exact-denominator words (odd w occurs at squares without width one, #6); state
(−1)^w as a product of bridge Jacobi characters; call (7) a necessary condition (241 example), not a supply.

### 3.3 `68ca3f432`
Replays: author shells/bridge/null diff-clean. Independent: (10) chain set = polygon ray set up to projectivity (8 products, `chain.py`);
(12) holds with exponents ≈±1 on 30 random products (`t12.py`); base case 0 matches on all 4-subsets of all 84 products of length ≤3
(`extract3.py`, controls at 241); coprimality: 258,624 raw chord determinants (all products of length ≤4) nonzero mod 3361 at some
deformed T (`coprime2.py`); merger nonvanishing conditions checked.
Read: §8 ratio/height bounds, §9 run bound, (11)–(13), factor-height growth, §10 m² bound, transfer, polynomial-template argument,
Gauss integrality, degree growth. No gap. Notes: mark the §10 threshold ineffective; triage METHOD-CX/BARRIER-SCOPED, §9 is the reusable part.
Assessment (RWINDSEMI): this barrier only concerns keeping six existing lines; it says nothing about the full cone (which has ν=1 at 3361)
or about surgeries that create new lines.

### 3.4 `87f5ba29f`
Replays: author labels/shells/bridge/null diff-clean. Independent: (14) both formulas (868 and 1128 primitive tuples); the §12 decoder equals
the true divisor set on 20,127 (p,C) pairs (primes <1500); ≤2 primitive triples per class, one per c parity (primes <6000); common entry
on all 103 doubles (primes <1500).
Read: (14) proofs in full, §12 both readings, §13 reduction and word-overlap argument (intricate; numerically corroborated).
Assessment: NULL for forcing. §§11–13 bound multiplicity per label and decode a supplied C; choosing C/q is B2.

### 3.5 `36b8d019f`
Replays: author labels/peak diff-clean. Independent: (18) from T and Φ without the path rule, C≤100 (`gap.py`); (19) = (15) on 5,910
classes C≤60 (`path.py`); exit decode at 11 primes (`peaks2.py`); q≤400k peak scan hits all 14 (★), 38 G*, 12 R₈ zeros and 5 U₇/C
exceptions, misses 4545, 105 and odd squares (`peakscan.py`).
Read: threshold count, H splitting rule, K₀=v, m≥4 coefficient bound (one clause on linear coefficients is terse), m=2,3 certificate logic.
Assessment: the exit is an elementary Type II subfamily passing F1–F4; the gap is a margin, not a supply. NULL for forcing; possible TARGET.

### 3.6 `4a0f7b337`
Replays: author labels/peak/cut diff-clean. Independent (`rec.py`, p=73,89,113, all A): HJ record chain = lower records ⊇ all cut
(u,y); (20) never fails.
Read: cut↔record bijection, (20), diameter ≤3, contact theorem (CRT count, Burgess–Vinogradov θ=1/(4√e), margins positive).
Assessment: NULL for forcing; qualitative connectivity and contact abundance only.

### 3.7 `b12b9edf0`
Replays: author labels/peak/cut/parabolic diff-clean. Independent (`par17.py`, `parL.py`): (24)/(25) H,J readings on all 3,215 parabolic
lifts, L and (26) on 2,738 lifts, §17 equivalence on 313,554 pairs (315 hits both sides), 0 failures.
Read: (21)–(26), parabolic classification, §17 Pell argument and 8-adic exclusion, numerical bound 972. Correct.
Assessment: NULL for forcing; supplied-pair criterion with c=1 I/II exits.

### 3.8 `b41e008f0`
Replays: author parabolic/score diff-clean. Independent (`score18.py`, primes ≡1 (8) <2500, y<500, 5,126 cases): R=1 ⟺ (1,y) I/II
payment with 3-syllable core; no R∈[3/4,1); all 188 half cases decode to valid tuples; all n≥5 cores have R<1/2. `a1sieve.py`: the
union of the a=1 lines of both types has no prime zero ≤3·10⁶ (validated on the II-only zeros 193, 2521, 66529).
Read: (28)–(29), decode, K4 parity, n=5 certificate, n≥7 bounds (constants not all re-derived).
Assessment: NULL for forcing; cleanest exit of the lane (one supplied index with R≥1/2).

### 3.9 `c0758539b` (§19, RECORD candidate on a relaxation)
Replays: no new code; earlier scripts diff-clean; grid moves commute and preserve ad+bc (own check).
Read in full: layer growth from out-edges at level j, imbalance lemma (deletion μ≤2/T, exception sums 1–3), weak comparisons
(corner/opposite chords, f middle segment, √T loss), area matching of anchors, tail-side charging and deleted-corner subcases,
strong comparisons from MINWIND §8.3. No gap found. Exponent = (2/3)(1−δ) with MINWIND's δ=4/5.
Fixes: mark constants ineffective (inherited from MINWIND §8), write w(out) ≥ B/2 − Σ|div|, state uniformity of the O(1) label
multiplicities, note that a chord in an f tile is a single segment. Verdict ACCEPT-WITH-FIXES; STATUS §1B candidate (replace MINWIND
§8's p^{1/5}), "reviewed by reading, no machine check", NOT winding one.

### 3.10 `ecd23ec6b` (§19, p^{1/10}√log p)
Read the diff in full: deleted-mass bound O(p log p/T); B ≤ 2Q_j + Σ|div|; (33) with exceptions O(p log p/T) via side detours
(new bullets re-derived: ac/p ≤ c/d, ac/p ≤ a/d from ab ≥ cd/4, s/t-sharing weights, bracketing f segment); per-cut
T=√(p log p/Q_j) and the dyadic level count. No gap found. Same wording fixes as 3.9 plus a Review-line note.

### 3.11 `fae8c1ca3` (§19.6)
Replays: author pressure script diff-clean; own `ifs.py` (mpmath, 30 digits) gives tangent values 1.030166/1.022854 and direct
endpoint values 1.0326/1.0459 at s=9/11; closed forms for b,c match my conjugated block matrices. Pressure ⇒ finite iterate with
Σ min-derivative^δ>1 (δ>9/11), blocking preserves EISEN/MINWIND hypotheses; (34) bookkeeping re-derived. ACCEPT.

### 3.12 `b248a06b0` (§20)
Replays: author scripts diff-clean; maximizers (184/186 primes ≡1 (8) <6000; ties at 17, 73); layer formula (37) with error
≤0.0075·r log²p at p≈10⁵–10⁶ (`hmax.py`, `layer.py`). Read: transfer (35)/(36), Fourier cot formula, collinearity and box counts,
layer ordering via Burgess–Vinogradov, top-layer exit, CRT failure construction. ACCEPT; NULL for ES.
`3e821e079`: elementary progression proof of (37) with O(N+|D|) error read in full; selection rule (38) replayed (`sel38.py`,
primes ≡1 (8) <2·10⁵, all primitive odd splits r≤p^{0.4}: 565,756 splits, 0 mismatches with (35)). ACCEPT.

## 4. Overall verdict (at final `5e3678560`) and scope
**ACCEPT** for §§1–20 (§19 = RECORD candidate odd ν≪p^{1/11} at primes ≡1 (4), ineffective; geometry §§19.1–5 by reading,
pressure step §19.6 machine-checked by two engines; §19.7 corollary: ≫p^δ edge-disjoint short middles, ≫p^{8/11} free generators at one
odd winding ≪p^{1/11}) as labelled (all fixes requested in #5, #7, #11, #21–22 applied). No ES, Type II or eventual-ES claim; no CLAIMED.
Triage I agree with: §§1–7 NULL (six-run dictionary ES(p) ⟺ positive six-run nullword in A^{1/p},B^{1/p}; width-one shape lemma
N∈{6,8,10}; Hardy lifts Ω=K, α=H−J; based width-one exact-denominator monoid with (−1)^w a product of bridge Jacobi symbols and even w
at odd squares). §§8–10 BARRIER-SCOPED/METHOD-CX (p-uniform locality of six-line projective extraction; a supplied gcd-one ⟨ν=2,ν=3⟩
submonoid with no extraction on a progression ⊂1 (840), ineffective onset). §§11–15 NULL for forcing (exact T/Φ values at Type II labels,
two-candidate decoder per C, ≤2 primitive Type II triples per inverse class, 9/16 coupled-period gap with exit = López's Conjecture 1
restricted to even A-cofactor, cut/record arithmetic, diameter ≤3 and interior-contact abundance rel. Burgess–Vinogradov; §§16–17
cusp readings of the two parabolic traces and the same-pair criterion = c=1 Type I/II with Pell exceptions; §18 one-index
score R with peak = the a=1 lines of both types and a ≥1/2 sufficient exit at p≡1 (8); §20 forced maximizers of the signed Hardy
spectrum and a CRT failure of their dual peaks through q^{2−ε} — NULL for ES, scoped barrier).
Export suggestions (Assessment): STATUS §1B: replace MINWIND §8's odd-winding bound p^{1/5} by p^{1/11} (§19; ineffective,
reviewed by reading, relaxation only) (fixes of #36 applied at 6adbb3529); a second (Astra) reader at export is advisable; otherwise no STATUS change; FRONTIER §6 one line for §§8–10 (extraction locality + supplied-submonoid CX);
optionally a FRONTIER §7 pointer that the §14 exit gives an analytic 9/16 margin for a restricted López U_II (prior conjecture)
and §18 a 1/2-vs-3/4 one-index margin whose peak locus (a=1 lines of I and II) has no prime zero ≤2·10¹¹ (López Type A census + the three
I-side hits; reviewer sieve ≤3·10⁶ consistent).
Not independently re-derived in full: the §13 LR-word overlap argument and the §14 m=2,3 polynomial certificate (both numerically
corroborated by independent replays).

## 5. Leads inventory (public .leads / .live)
* KEEP (author): width-one based monoid with fractional B base (pinned §6).
* KEEP (author): §14 period-product peak as a 9/16 margin for restricted López U_II — margin only, no averaging threshold known.
* KEEP (author): §15 redistribution abundance at negative anchors — conditional on short words existing.
* RETIRED (author): raw Hardy transfer on extracted indices (241 counterexample); optimistic reading of one-step descent data
  (least-element logic, #24); geometric 8/10→6 deletion keeping directions (§§8–10); Fricke-symmetric amplification (forces square D, fails 3361).
* PINNED since (b12b9edf0): §16–17 parabolic Hardy/HPARITY bridge (reviewed #28).
* KEEP (author): §18 one-index score R≥1/2 exit; forcing a single such y is the open step.
* KEEP (author): §19 directed coarea + pressure (record), with (34) ν≪p^{(1−δ)/2}√log p for any available anchor exponent δ.
* OPEN (author .leads 17:07, not a theorem): polylog route allowing one exact cusp alignment in the retained core; the near-axis
  boundary with a short lattice row is the stated difficulty. EISEN's O(log p) initial allowance blocks any ES deduction anyway.
* RETIRED (author): global maximizer of jk/(x+y) (6/295 exceptions, #32); uniform linear conductance for arbitrary sublevel sets
  (long cusp grids are the obstruction).

### Addendum to §3: §19.7 `1e053fad7` / `f72e205eb`
Read in full (#41–#42): residual min-cost-flow cuts (no flow enters S_j; exactly k used arcs leave; unused anchors on the correct
sides), unused outflow ≥ Q_j/2, residual sink distance O(p^{1/11}), successive shortest paths and decomposition, letterwise prefix
code from O(1/p) slit intervals around −x, pigeonhole to ≫p^{8/11} free generators at one odd ν₀. ACCEPT (by reading).
