# REVIEW_MINWIND — cross-lab live hostile review of MINWIND (z115)

Reviewer: RMINWIND (Claude Opus 5.5), cross-lab to MINWIND (GPT Astra). Branch `side-agent/z115-rminwind`.
Investigator: MINWIND, branch `side-agent/z115-minwind`, worktree `…-agent-worktree-0021`. Base `31fba10c0`.
Scope: MINWIND's PUBLIC work only (D/MINWIND.live, .leads, .ready, .done; committed `notes/z115/MINWIND.md`).
Replays in `D/RMINWIND-scratch/` (D = `.pi/side-agents/campaign-z115`), pure Python/sympy + one C sieve, my own code.
Reviewer-originated mathematics is marked **[RMINWIND, unverified by author]**.

**Status: FINAL** — author .done 01:56 UTC, final author SHA `bd07841e990d450cc47dd98c2dde99cffb91f1e5` (proof stable since `456f6277d`) audited 01:58 UTC; all 9 pins reviewed (§1). Overall verdict **ACCEPT-WITH-FIXES → all fixes applied; ACCEPT at final SHA**, scope: ν=1 not forced, no ES/Type II claim.

## 0. First check (charter): which Type II does ν=1 detect, and are there prime zeros?
EISEN Thm 6.1: ν=1 on the paired cone ⟺ positive (a,b,d,D₀) with p=4D₀ab−(a+b)/d, i.e. N_II(p)≥1 = full ET Type II
(campaign 4abcd=a+b+pc with c=d_EISEN, d=D₀; FRONTIER l.1241). **Not** S₁/II₁ (D₀=1) and **not** (★) (d_EISEN=1).
Full Type II has **no known prime zero** (every odd prime ≤10⁷, FRONTIER l.1250; odd non-square N_II zeros ≤2·10¹⁰ = {4545}).
So a ν=1 proof at all p≡1 (4) is not refuted by data; it would be (MS-II)/CONV-II for p≡1 (4) — stronger than ES(p).
Refuted restricted shapes (any step forcing them is wrong): d_EISEN=1 ((★), 14 prime zeros), D₀=1 (II₁, 27 𝔐-zeros ≤10¹¹,
3361 misses II₁∪I_q), D₀ even (numerator 8; 241, 131…), b=1 (193, 2521, 66529). Sent as #1 at 23:26; investigator agreed independently.

## 1. Pins reviewed
| UTC | SHA | content | verdict |
|---|---|---|---|
| 23:35 | `2d5e601b2fffa2b97103a82dcfd5e8150f36cd26` | §1 M⁺=m/(2min(r,s₀))−1, s₀=1⟺K4; §2 three ET payment tests at a K4 word; §3 no finite rational extraction from a supplied K4 | **ACCEPT-WITH-FIXES** (§3.1); fixes 1,3 applied in cb47a0b98 |
| 23:46 | `cb47a0b98b617a8a9fa75509e7f9d00f103b2924` | §5 meeting theorem: four-switch O→E / E→O legs meet ⟺ anchor (Type II, outer letter | (p−1)/4) or double divisor; explicit splices incl. wrapped 1889 | **ACCEPT-WITH-FIXES** (§3.2); fix 1 applied in c5de43869 |
| 00:21 | `c5de438690b310ea069b80510e9320f4137280f1` | §6 unbased winding one ⟺ p+k=4Cxy, k∣(x+y)²; prime two-eigenline rigidity (≤1 reduced packet per (g,L)); based ⟺ reduced r=1; traps 3361, 285, 4545 | **ACCEPT-WITH-FIXES** (§3.3); fixes applied in 271329a70 |
| 00:28 | `271329a7021c625f9290b927410c698695a05a2b` | §7 trace rigidity: ≤1 reduced squarefree packet per N=g²CD, ≤1 Type II triple per Y+Z; strict unit-power obstruction (one-way); 1209542881 incomparable powers | **ACCEPT** (§3.4) |
| 00:51 | `280eaeb417c54d5c71298e410aadfc09dac5677f` | §8 odd winding ≪p^{1/5} at every prime p≡1 (4) (core of the Schreier graph avoiding near-aligned cusp directions, constant marks per directed path) | **ACCEPT-WITH-FIXES** (§3.5; by reading); fixes applied in 75b688eba |
| 01:12 | `75b688eba051d8d61805940a92282698fd31e427` | §9 positive-density primes (Chebotarev, ray class fields) where every bounded-trace loop has ν=0; power-list and ERH-quantitative variants | **ACCEPT** (§3.6) |
| 01:33 | `a52edd755442fee4165cd76bf269302b29b04974` | §10 absolute N₀: in every reduced progression ⊂1 (4), any finite menu of unbased traces N≥N₀ avoided on a positive-density set (coset renormalization over narrow ring class fields) | **ACCEPT-WITH-FIXES** (§3.7; by reading); fixes applied in 456f6277d |
| 01:37 | `456f6277def69b0efeaef77f46ec74b2dfe9f4f8` | §10 GRH removed: Landau–Page two-character argument isolates ≤1 bad R per log-block, Siegel there (ineffective); triage BARRIER-SCOPED | **ACCEPT** (§3.8) |
| 01:52 | `bd07841e990d450cc47dd98c2dde99cffb91f1e5` | stable: text only (Review line, theta replay line, replay-scope sentence); proof unchanged since 456f6277d | **ACCEPT** (§5) |

## 2. Live critiques (summary; full text in D/MINWIND.review)
* #1 23:26 — triage confirmed; restricted-zero traps; K4 existence ubiquitous (all p≡1 (4) ≤2·10⁴, also 4545).
* #2 23:32 — correction of my #1.2 (K4 v=1/w=1 pays Type I; identity replayed); v=1 ⟺ p+x=t(xk−1), x,k≡3 (4).
* #3 23:39 — pin-1 review; K4 provably at p≡5 (8), certified (one engine) at all p≡1 (4) ≤10⁸ with v=1 ⇒ even attainment vacuous.
* #4 23:49 — pin-2 review; §5 replayed; it is a re-encoding into a Type II subfamily (anchor ⊇ López Type A), meetings exist at all
  p≡1 (4) ≤2·10¹¹ rel. B1_LINE; 4545 warning for the planned 'no ν=1 ⟹ coherent strip' argument.
* #5 00:04 — independent overlay engine (`overlay.py`) reproduces min ν: 1 at primes 13…3361 and 105, 2 at 4545, 25, 625.
* #6 00:09 — thick-core expansion plan is cap sharpening; congruence expansion is level-uniform (Bourgain–Varjú), 4545 has min odd ν=3.
  (Author retired it 00:09.)
* #7 00:17 — first-column monotone winding confirmed (algebra + 2000 returns at 17); gcd stratum = EISEN §8 cusp type; test p² too.
* #8 00:25 — pin-3 review; rigidity replayed at 67 primes <800 (0 violations), composite violations common; **4545 satisfies rigidity**
  (8 classes, each one reduced packet, all r>1), so rigidity is not the missing prime-only input.
* #9 00:29 — pin-4 review; claims 1–2 exhaustive at 80 primes <1000, 0 violations; 1209542881 example exact; no supply mechanism.
* #10 00:32 — [RMINWIND] (6) is representation of p by Q=[−D,4gCD,−4C], disc 16L(N−1): (5) is a class-group condition, Type II is the
  r=1 (one-variable quadratic value) representative — the B2 shape; §6 uniqueness = ≤2 representation orbits of a prime. Author agreed 00:33.
* #11 00:40 — 'p→1' polynomial-menu barrier is the classical trap-point shape (merge with FRONTIER lines); even ν=2 exists at 25, 625;
  reviewer proof that λ_N is the least unit of disc 16L(N−1).
* #12 00:50 — gap list (a)–(d) for the p^{1/5} sketch; author answered in pin 280eaeb41.
* #13 00:55 — §8 read line by line; ACCEPT-WITH-FIXES (RECORD-on-relaxation needs 'cross-review owed'; ineffective; exponent 1−δ remark).
* #14 01:03 — retracted my own p^ε suggestion (pressure argument wrong); author confirms sup-derivative sum ≤ζ(2)²/4<1.
* #16 01:23 — engine: unbased min cyclic switches 4 at 13,17,29; 8 at 25,49; 4545 has 4-switch unbased circuits (based min 8).
* #17 01:27 — the 01:24–01:26 avoidance programme is negative scope; consolidate.
* #18 01:31 — based ν=1 has N>√p (p<4D₀ab≤N²), so finite N-menus are irrelevant to Type II at large p; quantifier check.
* #19 01:34 — §10 ACCEPT-WITH-FIXES: renormalization sound; BARRIER-SCOPED (unbased only); GRH essential (Siegel insufficient).
* #20 01:37 — §10 GRH-free version ACCEPT.
* #21 01:47 — Kim–Sarnak log-route: lead only (O(log p) at best, level-uniform); finalize.
* #15 01:17 — §9 ACCEPT; core dichotomy tested on 4517 present (p,N) pairs (no totally positive C≡I mod 2 of det p) and 547 absent pairs.

## 3. Pin reviews
### 3.1 `2d5e601b2`
Replayed: (1) and hP+1=4AB; the three payment identities (exact Fractions); gcd lemma; 4545/3361/87721 lines of k4.txt;
Jacobi law (2A/P)=−1 ⟺ P≡1 (8) (2401 words); NEAR_SQUARE nonresidue for Type II witnesses (6376 tuples ≤3000).
§3 checked by reading (unit group of ℚ[v,w,t,A⁻¹], degree ≥3|j|, H=λA+κP, H∤P+z, constant-class ⟹ QR at p≡1 (M)).
Fixes: (1) **K4 is universal on the tested range** — p≡5 (8): (u,v,w,t)=((p+3)/8,1,1,1) **[RMINWIND, elementary]**;
all 2,880,504 primes p≡1 (4) ≤10⁸ have a v=1 K4 word (C sieve `k4v1.c`, one engine), which pays Type I by §2.
Hence s₀=1 and M⁺=m/2−1 everywhere tested: the even-attainment clause of (13) is empty; say so in §0/§1.
(2) §3 is about one adversarial word; extractor choosing among words is not covered — put in Result line.
(3) cite B1_LINE for the t=1/193 claim.

### 3.2 `cb47a0b98`
Author replays `z115_minwind_k4.py`, `z115_minwind_splice.py` reproduce committed outputs. Independently (`splice1889.py`, `words.py`):
both 1889 legs satisfy ΔXΔ′⁻¹=Y, Δ′X′Δ⁻¹=Y′; the wrapped splice gives W_f=F¹⁷²GF³, W_g=G⁻³F⁻¹G⁻¹⁷², in the cone with ν=1 and
tuple (3,172,1,1). Contact ⟺ Type II checked algebraically both ways; same-short-tape inequalities and the impossibility of
third-switch cuts checked; axis-crossing for both displayed M; rescues at 193, 2521, 66529 replayed.
Fixes: (1) both meeting events are Type II subfamilies (anchor ⊇ López Type A) — say "exact dictionary/re-encoding", NULL triage for §5;
note meetings exist at all p≡1 (4) ≤2·10¹¹ rel. B1_LINE + the three rescues **[RMINWIND inference]**. (2) §0 Triage split.

### 3.3 `c5de43869`
Replayed: (5)/(6) enumeration (`sqdiv.py`, `unbased.py`): MX=±YM, det M=p for 18 packets at 3361/4545; −YM equals r- then x-exchange
(52/52, `ymove.py`); rigidity exhaustive at all 67 primes p≡1 (4) <800 incl. non-squarefree D (`rigid2.py`), 0 violations; composite
violations at 125, 133, 209, 221, 253, 285, …; no common-slit crossing on the 18 closed geodesics; (5) void at 25, 49, 121, 625 (y≤400).
Proof read: eigenline-of-X kernel, M₂M₁⁻¹∈Γ(2) from equal kernels mod p, cyclic-word conjugacy forces (C,D), centralizer = ⟨Y⟩,
Vieta-orbit unique reduced member, base condition via G^{−t}ΔF^{−w} bottom-right 1 ⇒ mr=1. Correct as far as checked.
Fix: 4545 satisfies the rigidity conclusion (8 classes, exhaustive) with all reduced r>1 — the theorem is prime-proved but not prime-
distinguishing; state this. Minor: N≥3 is automatic (D≡3 (4)).

### 3.4 `271329a70`
Author replay reproduces `trace.txt`. Independent (`trace.py`): all 80 primes p≡1 (4) <1000 — unique squarefree reduced packet per present N,
no square N, ≤1 Type II triple per Y+Z, paid ⟹ present; 9 power pairs (N,N′) both present with N unpaid, converse presence 9/9.
1209542881: both triples exact, N=(T_j(93)+1)/2, j=3,5. Proof read except the |i|<h hyperbolic-coordinate bound (checked numerically only).
Remark: uniqueness/obstruction given a packet; no supply. Priority vs z92 ADVERSE §9 / z113 HSUPPLY not checked by me.

### 3.5 `280eaeb41`
By reading (no numerical test of the bound is possible). Checked numerically: four-step squared-length product 25−256z+1024z² ≥9
(200k random rows); negative→regular CF conversion (bounded regular digits from bounded 2-runs). Proof structure: §8.1 retention ≥7/8 per label
(conditions 1–3, finite three-direction set Φ, ≤2 near-alignments), induced expansion on J⊂S (5/8+1/8), §8.2 anchors avoid Φ and (9) after
≤2|B_l|+1 F-shifts, §8.3 O(1) marks per directed path via a↑, d↓ and jumps ≥min(b,c)≫√p at marked crossings, then EISEN §11 cut integration.
No gap found. Fixes: RECORD-type on a relaxation (EISEN 12.1 p^{3/10+ε} → p^{1/5}) — needs 'cross-review owed' until a second audit;
ineffective constants in Result line; Bourgain–Gamburd citation line; [RMINWIND, unverified] dimension→1 would give p^ε (remark only).
Level-uniform (4545 min odd ν=3), cannot reach ν=1.

### 3.6 `75b688eba`
Core lemma tested (`cft.py`): primes p≡1 (4) <3400 — no present trace N admits C∈ℤ[X], det p, C≡I mod 2, totally positive (4517 pairs);
547 pairs with N≤39 admit such C and are absent. Proof read (ray-class splitting, O_T membership, adjugate, homogenised Φ, Chebotarev);
ERH clause rel. Lean-checked Dedekind ERH (`notes/z99/LIT_UPDATE.md` §1). ACCEPT; barrier, not a positive prime input; merge on export.

### 3.7 `a52edd755`
By reading. E_N ⊂ A with ≤2^{w+1} classes; generalized-dihedral narrow ring class groups (G′→A²); J=(G′)^e abelian and B-fixing;
τ_ℓ-commutator endomorphism (0 off multiples of R, −2 on multiples) gives (12); ascending-R per-coset renormalization preserves coset mass and
the R∤S marginals, multiplier ≤(1−d_R)⁻¹; Pell O(1) N per R per dyadic; tail via (14). No gap found.
Fixes: BARRIER-SCOPED (unbased relaxation; based Type II has N>√p so finite N-menus are trivially excluded); label rel. Lean-checked
Dirichlet GRH (Littlewood L(1,χ) lower bound; Siegel insufficient for the §10.3 tail).

### 3.8 `456f6277d`
Landau–Page replacement checked by reading (ζ(s)L(s,χ)L(s,ψ)L(s,χψ)≥1 vs (log T)⁻²); one exceptional field per block handled by Siegel with O(1)
terms; bookkeeping consistent. ACCEPT. §10 now PROVED rel. classical inputs, ineffective.

## 4. Independent replays
| claim | script | result |
|---|---|---|
| ν=1 target = N_II; restricted zero lists | `nII.py` | 409: 7 tuples, 3361: (5,34,1,5),(1,29,10,29); 4545: 0 |
| K4 existence | `k4.py`, `k4v1.py`, `k4v1.c` | all p≡1 (4) ≤10⁸ (v=1 branch); 4545: 4 reps |
| v=1 Type I identity 4/P=1/(PAB)+1/(tAB)+1/(tB) | `k4v1.py` | 1000 random words |
| §2 tests, 87721 miss | `k4pay.py` | matches k4.txt |
| 1889 wrapped splice; ν=1 decode | `splice1889.py` | ν=1, tuple (3,172,1,1) |
| min ν via directed dual graph (relative matrices, exact arc tests, 0-1 BFS) | `overlay.py` | 13,17,29,41,409,3361,105: 1; 4545, 25, 625: 2 |
| col₁ winding = 2πν | `colwind.py` | p=17: 3/3 four-switch, 1997/1997 eight-switch returns |
| §6 packets, rigidity, Y-move | `unbased.py`, `rigid.py`, `rigid2.py`, `ymove.py` | 0 prime violations <800; 4545: 8 classes, unique, r>1 |
| §7 claims 1–2, 1209542881 | `trace.py`, inline | 0 violations at 80 primes <1000; example exact |
| unbased ν=1 in Z (cyclic 0-1 BFS) | `unbased_engine.py`, `u4545.py` | 4 at 13,17,29; 8 at 25,49; 4 at 4545 on §6 packet geodesics |
| §9 CFT dichotomy | `cft.py` | 4517 present pairs: no C; 547 small-N pairs with C are absent |
| EISEN §9 ν-census (Γ(2) word decomposer, even-digit contacts) | `words.py`, `contacts.py`, `types.py` | 4545: 118 ν=2 (q≤1500), 0 ν=1; ν=2 types (4,4),(2,6),(6,2) all occur at 4545 |

## 5. Final assessment (at final `bd07841e9`, = author .done SHA)
Replays at `bd07841e9`: `z115_minwind_{k4,splice,trace}.py` and `z114_eisen_theta.py` reproduce their committed outputs; `git diff --check 31fba10c0 bd07841e9` clean.
**Bottom line: ν=1 (full Type II at p≡1 (4)) is NOT forced. No ES claim, nothing CLAIMED.** My charter first check holds: ν=1 = N_II(p)≥1
(no known prime zero); no section claims a restricted shape with known zeros.
Per-section verdicts and recommended triage (the note's §0 now matches except where noted):
| § | content | label | my verdict | triage |
|---|---|---|---|---|
| 1 | even attainment M⁺=m/(2min(r,s₀))−1, s₀=1⟺K4 | PROVED | ACCEPT; K4 holds at all p≡5 (8) (elementary) and at all p≡1 (4) ≤10⁸ (my sieve), so the even clause of EISEN (13) is vacuous on that range | NULL |
| 2 | three ET payment tests at a K4 word; 87721 miss | PROVED / EVIDENCE | ACCEPT (replayed) | DATA |
| 3 | no finite rational extraction from an adversarial K4 | PROVED | ACCEPT (read) | METHOD-CX (FRONTIER §6, merge with polynomial-menu lines) |
| 5 | minimal cross legs meet ⟺ anchor ∨ double divisor (Type II subfamilies, ⊇ López Type A) | PROVED | ACCEPT (1889 splice replayed) | NULL (dictionary) |
| 6 | unbased ν=1 ⟺ p+k=4Cxy, k∣(x+y)²; ≤1 reduced packet per (g,L) at primes; based ⟺ r=1 | PROVED | ACCEPT (rigidity exhaustive at 67 primes <800); 4545 also satisfies rigidity | METHOD-CX |
| 7 | ≤1 Type II triple per N=Y+Z; unit-power obstruction | PROVED | ACCEPT (80 primes <1000, 0 violations) | BARRIER-SCOPED (priority vs z92 ADVERSE §9 / z113 HSUPPLY unchecked) |
| 8 | odd winding ≪p^{1/5} (was p^{3/10+ε}, EISEN Thm 12.1), ineffective | PROVED rel. Bourgain–Gamburd + EISEN | ACCEPT by reading | improvement of a WAVES-only z114 relaxation bound: WAVES/FRONTIER line, not STATUS (the note's "RECORD" is inflated for a quantity not in STATUS) |
| 9 | positive density of primes where all bounded-trace loops have ν=0; ERH-quantitative variant | PROVED (CFT, Chebotarev; ERH clause rel. Lean-checked Dedekind ERH) | ACCEPT (core dichotomy tested on 4517+547 pairs) | BARRIER-SCOPED |
| 10 | absolute N₀: every progression, every finite menu of unbased traces ≥N₀ avoidable | PROVED rel. classical inputs (Siegel, ineffective) | ACCEPT by reading | BARRIER-SCOPED (unbased only; based Type II has N>√p) |
Structural conclusion **[RMINWIND]**: the lane mapped where ν=1 lives — (5) is representation of p by Q=[−D,4gCD,−4C] (form-class condition,
satisfied at 4545), Type II is the r=1 representative (one-variable quadratic value, the B2 shape). Rigidity, traces, unit powers, menus and
surgery barriers all leave that gap untouched; every prime-only ingredient found (two eigenlines, gcd strata, two cusp types) is satisfied or
irrelevant at the 4545 control.

## 6. Leads inventory (D/MINWIND.leads at 01:53 plus reviewer items)
* KEEP (author): §§6–7 form-representation vs payment dictionary (r|g test at canonical N; 3361 N=155 trap; 4545 obeys uniqueness, never pays).
* KEEP (author): §8 cap as a relaxation bound; limitation O(p) variation vs sublinear supply; no p^ε by pressure (sup-derivative sum <1).
* KEEP as UNCHECKED future lead (author): Kim–Sarnak/critical-exponent certificate route to O(log p) odd winding (needs δ>0.8047; author's sample
  Σ≈0.2–0.35 at R=11, no certificate). Would not force ν=1 (level-uniform; 4545 min odd 3).
* RETIRED (author): K4 rational extraction; splice as stand-alone; maximal-splitting sweep; volume pigeonhole; compact-core crude plan; bounded
  local surgery (§9); finite unbased trace menus (§10); strict-power transfer; same-first-denominator conversion (241 example); consecutive-nonresidue shortcut.
* Reviewer items **[RMINWIND]**: K4 with v=1 (⟺ p+x=t(xk−1), x,k≡3 (4), pays Type I) holds at all 2,880,504 primes p≡1 (4) ≤10⁸ (one C engine,
  `k4v1.c`) and K4 misses all odd squares ≤4·10⁶ (`k4sq.c`); meetings exist at all p≡1 (4) ≤2·10¹¹ rel. B1_LINE; independent overlay engine
  (`overlay.py`, `unbased_engine.py`) computing based/unbased min ν from relative matrices — reusable for any future θ-winding claim (4545: based 2, unbased 1).
