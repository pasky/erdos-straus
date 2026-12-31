# Hostile cross-lab review: z135 MESHES §§0–3 (Theorem A)

Reviewer: Claude Opus (Pi side agent z135-rmeshes), independent of the Astra author.
Object: `notes/z135/MESHES.md` at `876518ae2` (diff `f5a0ead89..876518ae2` touches only this note; no scripts or data).
Scope of review: §0 (as it concerns A), §1, §2, §3, the STATUS delta and the label. **Result B / §4+ / "Exit tested" not
reviewed** (in progress by instruction). No external priority search, no census.

**Verdict: ACCEPT-WITH-FIXES** (form and precision fixes only; no substantive gap found at the checked level).
**Triage:** A = RECORD-refinement, to be compressed as a clause into the existing STATUS §1D seven-chart row (as the note
proposes), *not* a new row; it improves no exponent. B = no triage yet (no §4 at this commit).

No CLAIMED proof of ES; nothing here bears on ES itself.

## 1. What I checked, line by line

### 1.1 Endpoint arithmetic (hand + replay)
* f-pin: `a₀=2,c₀=3,d₀=(f+1)/24`, `4a₀c₀d₀−1=f`, `−4a₀²d₀=−16/24=−2/3 mod f` ✓; `B=(3p+2)/f` integral,
  `4a₀Bc₀d₀=pc₀+a₀+B` and `4/p=1/(a₀Bd₀)+1/(pa₀c₀d₀)+1/(pBc₀d₀)` ✓.
* ★ at g: `tuv−u−v=(g+1)(p+2)/g−2−(p+2)/g=p` ✓; `g≡7 (8)⇒8|g+1⇒4|t` ✓; `v−1/(t−1/2)=v−2/g=p/g` ✓; `(g/p)=(p/g)=(−2/g)=−1`
  at `p≡1 (4)`, `g≡7 (8)` ✓. Digits `v,t,2≥2` so length exactly three ⇒ `A_min≤g`, `J≤g`; D,P avoidance gives `J≥g`
  (BYPASS §7 / FREE §1, unchanged) ⇒ `J=A_min=g` ✓.
* Replay (scratch `mktemp -d`, `ulimit -v 2000000`, `timeout 45`, one process, <1 s): for 200 random pairs
  `f∈(100,3000)`, `f≡23 (24)`, `g∈(3000,9000)`, `g≡7 (8)`, the CRT prime `p≡−2/3 (f)`, `≡−2 (g)`, `≡1 (840)`, `p>2g²`:
  all of the above identities and the Euler criterion `(g/p)=−1` hold exactly (Fractions). **200/200 OK.**
* `P_ET=H_ES=f` logic: f succeeds and is prime, so `P_ET≤f`; every `m<f` has `P⁺(m)<f` and `T>f` (since `c>a`), so the
  small list contains all ET periods `<f` ⇒ `H_ES=f`; every successful `m≤p` with `P⁺(m)<f` is excluded by small / probe /
  large ranges ⇒ `P_ET=f` ✓. Pins at f,g divide no forbidden ET period (`P⁺<f<g`) ✓; `g>T` since `d>c` ✓; the only
  f-multiples among small atoms are in D,P ✓.

### 1.2 Non-vacuity of the strengthening (EVIDENCE, finite)
Using BYPASS's own ET enumerator (`scripts/z133_bypass.py`, `et_hits`) on BYPASS's example `p=5806081` (`H_ES=f=23`):
ET periods `≤3000` with `P⁺(m)<23` succeed at `m=39,119,539,780,1292,1560,2156,2856`, so `P_ET(5806081)≤11<23=H_ES`.
This confirms the §1 "Comparison" claim that BYPASS does **not** give `P_ET=f`, i.e. Theorem A is a genuine
strengthening. (Scan only through 3000, not through p.) Suggest adding this as a one-line EVIDENCE illustration.

### 1.3 Exponent bookkeeping (2)
* Existence recipe checked by hand and by sampling 200,000 `(κ,λ)` uniformly in `(0,1/4)×(0,1/3)` with
  `ε` below the margins: always `κ<a<c<1/4`, `max(c,λ)<d<min(1/3,2a)`, `s₁<s+ε`, and with `ρ=(max(4c,3d)+1)/2`:
  `ρ<1`, `ρ−a>s₁`. **0 failures.** By hand: `s₁≈max(3κ,3λ/2,2λ)=s` ✓.
* `ρ−a>s₁`: `ρ>4c⇒ρ−a>3c`; `ρ>3d⇒ρ−a>3d−a>2d` using `d>c>a` ✓.
* `d<2a` is never used in MESHES as far as I can see (in BYPASS it is the `M≤L²` hypothesis, there needed via
  `log M≤2log L` with `β=1+1/log M`; MESHES takes `β=1+1/log L`, `L=log X`). Harmless restriction, but unexplained (F5).

### 1.4 Fibre estimates §2, steps 1–5 (interface level against BYPASS §8)
* Translation of BYPASS (10)–(13) to the new sizes: ET with `t=log T=L^c` ⇒ `L^{3c+o(1)}` (Elsholtz–Tao cubic mean)
  and `W`-part `L^{4c+o(1)}`; D,P with `t=2log g≍L^d` ⇒ `L^{2d+o(1)}`, `W`-part `L^{3d+o(1)}` ✓. Truncating ET to the
  subset `m≤T, P⁺(m)<f` preserves (10) and the no-unit-square property ✓. `Y₀=L^K`: `(log Y₀)^{O(1)}=t^{o(1)}` because
  `log L≍log t` ✓; prime coefficients above `Y₀` are `1+O(1/log L)` and `∑_{Y₀<q≤e^L}1/(q log L)=O(1)` ✓; late loads
  `L^{C₀}/Y₀=o(η²)` with `η≍1/log L` for `K>C₀+10` ✓.
* f-multiples: unpinned harmonic mass `≪(log g)²/f²` (BYPASS §7), pinned `×(f−1)` with Hölder at 1/4 ⇒
  `≪L^{O(1)}/√f=o(η²)` ✓.
* Probes (step 4): probe periods are Y-smooth with `m>T`; Rankin at `σ=1/log Y` gives `exp(−L^{c−a})(log Y)^{O(1)}`;
  first inequality of (4) by `m=rk`, `∑_{k≤X³}1/k≤1+3L` ✓; Hölder (2,4,4) with BYPASS (10) second moment and the
  multiplier's fourth moment `L^{O(1)}` ⇒ total `L^{O(1)}exp(−L^{c−a}/4)=o(1)` ✓. Pins divide no probe ✓. Because `∑Z_C`
  bounds every projection, no probe can become deterministic on the final fibre ✓.
* Cost: preload `O(L^s+log g)`, heavy steps `η^{−1}·L^{s₁+o(1)}` ⇒ `log Q+S≤L^{s₁+o(1)}` ✓; `W≤L^{max(4c,3d)+o(1)}` ✓.

### 1.5 The new rare-period transfer, §3 (fully checked)
* **Deletion bound** `δ_C≤δβ^{j(C)}`: BYPASS §6 states that deleting atoms of total x-weight w raises avoidance by at most
  `exp(4w/3)`; the deleted atoms are small atoms with a free prime of C, and every prime's final small load is `≤η`, so
  `w≤ηj(C)`, `exp(4ηj/3)=β^j` with `η=(3/4)logβ` ✓.
* **Majorant** `V_C=(1−∑I_ju_j)²` (= FALL §4's `A₊`): with `e=∑I_j(G_j−u_j)` one has exactly
  `1−∑I_ju_j=A_C+e`, `A_Ce=0`, so `V_C=A_C+e²≥A_C`, `V_C=1` on `A_C⊇A` ✓; Cauchy gives
  `𝔼e²≤N′∑Pr(I_j)𝔼[(G_j−u_j)²|I_j]≤N′²·.01δ_C/(N′+1)³≤.01δ_C` from BYPASS (7)'s truncation ✓. Level: two atoms + two
  truncation cells, `≤2L_*+2τ`, within the `log D` bound ✓.
* **Pointwise minorization** of (5): off A, `A₋≤0` and `V_C≥0` ⇒ `B₋≤0`; on A with no probe hit `B₋=A₋≤1`; on A with
  k≥1 probe hits `B₋≤1−k≤0` ✓. So `B₋≤1_{avoid small ∧ all probes}`.
* **Independence**: `V_C` uses only digits at primes of the subfamily (BYPASS §6 "cells using only the event primes";
  truncation ignores fixed digits), disjoint from C's free primes ⇒ `𝔼[1_CV_C]=Pr(C)𝔼V_C≤1.01δx_C` ✓. Total
  `≤1.01δ∑x_C=o(δ)` regardless of probe overlaps ✓.
* `𝔼|B₋|≤1.02δ`: holds, but **not** from BYPASS §6's displayed `𝔼|B|≤1.03𝔼B` (that gives only `1.03δ+o(δ)`). Correct
  derivation: `|A₋|≤A+(A−A₋)` ⇒ `𝔼|A₋|≤1.01δ`, then add `o(δ)` (F3). Any constant would do with (4) of z79 since its
  error is `o(x)` relative to the coefficient supremum.
* **Level**: `log Q, log M=L^ρ, log D≪L^{max(4c,3d)+o(1)}+L^{2d}` are all `o(L/log L)=o(log U)` at
  `X=exp(C log U loglog U)` ✓; `L_*log(2N+2)=O(L^{2d})` ✓ (`log N≪L^d` since `N≪T^{1+o(1)}+g³`, `c<d`). The remark that
  `L_*S` would break the budget when `3c+d>1` is correct and is exactly why probes cannot simply be added to the minorant
  (they would give `L_*log N≍L^{2ρ}`, `2ρ>1` possible).
* **Transfer**: checked against z79 §8 clean transfer lemma (4): sum over **primitive** characters of conductor `≤U` of
  absolute errors is `o(x)`; coefficients supported on conductors dividing a single cell modulus `≤QMD≤U`; supremum
  `≤𝔼|B₋|/φ(Q)`; one induced character per primitive; all cell primes `<X` ✓. `B₋≤1` pointwise converts the weighted
  sum into a prime count `≫Xδ/(φ(Q)L)=X exp(−L^{s₁+o(1)})` ✓. Uses no (G), no GRH ✓ (clean scales via Landau–Page).
* **Large periods (6)**: classes mod `m∈(M,C′X]` hold `O_{C′}(X/m)` integers of `(X,2X)` (also for `m>X`);
  Cauchy with `∑_{m≤2X}N_m²/m≪L^{O(1)}` (BYPASS (10)) and Rankin `∑_{m≥M,Y-smooth}1/m≪(log Y)^{O(1)}e^{−L^{ρ−a}}` ⇒ (6) ✓.
  This is an unconditional integer count, so it is robust even if the fibre happened to force such a class (then the
  survivors would all be bad, contradicting `survivors > bad`) ✓. `ρ−a>s₁` makes it negligible ✓. Sign prescriptions:
  count is per fibre, hence per prescription ✓.

### 1.6 Quantifiers
* f, g: chosen after X (clean scale), any primes in the dyads `[e^{L^a},2e^{L^a})`, `[e^{L^d},2e^{L^d})` in their classes;
  not prescribed independently of the scale; "arbitrarily large X" = an unbounded set of clean scales, not all X ✓
  (statement is correct; §0 summary is not precise, F1).
* `f>exp((log p)^κ)`: `log p≤L+1`, `(L+1)^κ<L^a` eventually ✓; same for g.
* Signs: `(q/p)=+1` for `q≤b`, arbitrary for `b<q≤(log 2X)^s`, count per prescription ✓; least nonresidue only
  "sufficiently large" fixed q₀, not FREE's down-to-11 ✓ (correctly not claimed).

## 2. Required fixes (by location)
* **F1 (§0 Result A).** "At the same soluble primes" has no antecedent. Rewrite as: "For an unbounded set of scales X
  and every prime pair f,g in the stated dyads, at least `X exp(−(log X)^{s+ε})` primes `p∈(X,2X)`, `p≡1 (840)`, with ★
  have …". State the count and that (f,g) are scale-dependent, not arbitrary prescribed pairs.
* **F2 (§0 Label).** The proof uses the majorant of [z133 FALL §4] and the deletion device of [z120 SHORTCORE §9.3]; both
  are re-derived in §3, so either list them "for notation only" or add them to the relative-to list. Add Rankin's trick /
  smooth-number bound (elementary) explicitly.
* **F3 (§3, "Hence 𝔼|B₋|≤1.02δ").** Derive from `𝔼(A−A₋)≤.01δ` (⇒ `𝔼|A₋|≤1.01δ`), not from BYPASS's `1.03` statement.
* **F4 (§2 step 4).** "the multiplier of 1/m in (3) is bounded by a fixed divisor power" is false as stated
  (`m/φ(m)` and `C_b`); say "a fixed divisor power times `O(log L)`", which is what the Hölder step needs.
* **F5 (§1 (2)).** Explain or drop `d<2a`; it appears to be a residue of BYPASS's `M≤L²` and is not used here.
* **F6 (notation).** MESHES reuses BYPASS symbols with different meanings (`L=log X` vs `log f`; `M=e^{L^ρ}` vs `log g`;
  `ρ` exponent vs load; `Y=f−1` vs `M^K`; `a,c,d` exponents vs chart letters/mass exponent; "(4)" both z79's and the
  note's own). Add a two-line translation table before §2's fibre estimates; at minimum rename the note's (4).
* **F7 (§0, B).** At this commit there is no §4, yet §0 states Result B and the joint label reads PROVED. Before any
  export, mark B as "in progress, unlabeled" or split the Label so the PROVED clause is A-only. The STATUS delta correctly
  covers A only.
* **F8 (§0 Review / STATUS delta).** Update Review to this file; STATUS clause should read "PROVED rel. … (internal,
  one cross-lab review: `data/z135/xreview/REVIEW_MESHES_OPUS.md`)" and keep the "shorter sign range than BYPASS" caveat.
  Optionally add the §1.2 finite illustration as EVIDENCE.

## 3. STATUS gate
A strengthens BYPASS's `H_ES=f` to `P_ET=f` (least largest prime factor over **all** successful seven-chart periods
`≤p`) at the same exponents, at the price of a shorter sign range `(log p)^s` instead of `c log p`. No exponent is
improved; the 1/4 ceiling remark is an Assessment (correctly labelled as a method ceiling). A strong reader of STATUS
would lose little without it, so it belongs as **one clause in the existing §1D row** (as proposed), not a new row. With
this review the one-cross-lab-review gate for an internal clause is met, once F1–F3, F7 are applied.

## 4. Coverage and what was NOT checked
* Checked: every deduction of §§1–3 at the level above; exponent algebra; minorant/majorant algebra; independence;
  deletion bound; transfer interface against z79 §8 (4) as written; large-period count; endpoint arithmetic (hand +
  200 replays); non-vacuity toy (one p, periods ≤3000).
* Interface only, **not re-derived**: BYPASS §6 lemma proof (energy bound (7), matching argument), BYPASS (10)–(13)
  derivations and their transfer to `t=L^c`, `Y₀=L^K`, `β=1+1/log L` (I checked the scaling, not the full Euler-product
  bookkeeping), BLIND §§2–3 safe law and (11), z78 §6.2 ET mass/moment inputs, the proof of z79 (4) (zero density, clean
  scales), BYPASS §7 D/P completeness (relied on prior reviews B–D).
* Not checked: Result B, §4+, "Exit tested", VEER, F1–F4 screen texts beyond A, external priority, any census.

## Replay snippet (scratch only; uses `scripts/z133_bypass.py` from `876518ae2`)
```sh
S=$(mktemp -d); git show 876518ae2:scripts/z133_bypass.py > $S/bp.py
# chk.py: imports et_hits/prime from bp.py; (i) ET periods ≤3000 at p=5806081 with P⁺<23;
# (ii) 200 random (f,g) CRT pins: II2 identity, unit-fraction identity, ★ identity, 4|t, (g/p)=−1;
# (iii) 2e5-sample feasibility of (2) with ρ=(max(4c,3d)+1)/2.
(cd $S; ulimit -v 2000000; timeout 45 uv run --offline --no-project --with sympy python -B chk.py $S)
```
Output: `with P+<23: [(39,13),(119,17),(539,11),(780,13),(1292,19),(1560,13),(2156,11),(2856,17)]`;
`pin identities ok 200`; exponent sampling failures `0`.
