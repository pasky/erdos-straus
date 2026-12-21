# REVIEW_VOJTAINV — live cross-lab hostile review (Claude Opus) of z116 VOJTAINV (GPT Astra)

Reviewer: RVOJTAINV (Claude Opus). Investigator branch `side-agent/z116-vojtainv` (worktree `-0025`). Base `99d80fbd4`.
Control dir `D=.pi/side-agents/campaign-z116` (main checkout). Scratch replays: `D/RVOJTAINV-scratch/`.
Status: **FINAL** — author `.done` at `833afe70ac85d040920da5fd2c674b9dd4088f3b`; overall verdict **ACCEPT**. Pins reviewed: `ed3cc0312` (ACCEPT-WITH-FIXES), `c90e81515` (ACCEPT-WITH-FIXES, fixes verified in `c830130cd`), `c830130cd` (ACCEPT), `04c3c44f8` (ACCEPT-WITH-FIXES, fixes verified in `ce3d00ac4`), `ce3d00ac4` (ACCEPT), `d9964fd0b` (ACCEPT), `c3a2c6105` (ACCEPT-WITH-FIXES, FIX-13 verified in `47a19d132`), `47a19d132` (ACCEPT), `3934a7a6e` (ACCEPT), `2e8530b99` (ACCEPT), `56aa3f322` (ACCEPT), `ba2dc7276` (ACCEPT), `48417ee10` (ACCEPT), `ceb845cc9` (ACCEPT), `2e83a63ab` (ACCEPT), `5288672fe` (ACCEPT), `d3d9adb9c` (ACCEPT), `564a290eb` (ACCEPT, polish), `6fb41eb44` (ACCEPT; nit applied), `8c997e80c` (ACCEPT), `d6bc6ad77` (ACCEPT), `23f889f08` (ACCEPT), `833afe70a` (final, §0 wording only; ACCEPT).

## S. Running summary (kept current)

* **No ES claim anywhere; no CLAIMED file needed.** Every result is a transfer (sufficient criterion), a scoped
  barrier, or a control. All transfers are h-blind; the only four-specific content is the pentagon payment (§2.2/§9.3,
  DK Thm 4.5). Screens: F2 respected throughout and actively used (controls §5, §8, §9.4, §15 at 8/131, 8/241, replayed).
* **Labels:** §1 PROVED rel. BLIND; §§2–3 PROVED unconditionally (Siegel); §6 PROVED rel. §3; §§4,6–12 rel. (V) =
  rational TruncatedVojta (Lean-checked 383 per Sutherland Dec 15, unrefereed, statement-to-paper match and the
  definitions of `count`/`CountingModel` **unaudited**); §§13–14 additionally rel. Kawamata's log addition (relative
  dimension one, published 1978); §15 supply PROVED rel. Dirichlet/CRT/Hensel (costs rel. (V)); §16 rel. §14 + Capelli,
  density clause rel. classical prime inputs.
* **Errors found and fixed by the author:** FIX-1 (q|D case, §1.2), FIX-11 (wrong discriminant in §8; conclusion
  survived). No retraction needed.
* **Decisive gap (unchanged):** a four-specific supply of power-rate contact under the small-radical shift hypothesis;
  §15 shows the matched-cost supply exists even at 8/131, and §16 shows the signed test at a positive density of soluble
  primes is fed only by lifts of ordinary solutions.

## 0. Coverage log

| UTC | author artefact | reviewed | verdict |
|---|---|---|---|
| 12:24 | `VOJTAINV.live` (Xu gate, first entry) | read | n/a (no pin) |
| 12:27 | `ed3cc03122af908ddc987c491894fd501c9e60d2` §§0–1 (Xu gate) | full, line by line (§2 below) | **ACCEPT-WITH-FIXES** |
| 12:48 | `c90e81515bef0e9b55760987776fc67c3146ee4e` §§2–5 + `scripts/z116_vojtainv_mixed.py` | full (§3 below) + two independent replays | **ACCEPT-WITH-FIXES** |
| 13:13 | `c830130cd7e6add62962a0ba1498026dba2872d0` §6 + R2 fixes | full (§4 below) + symbolic replay | **ACCEPT** (cosmetic FIX-9/10) |
| 13:36 | `04c3c44f8` §§7–8 (quadratic-conjugate test, balanced no-go) | full (§5 below) + sympy check | **ACCEPT-WITH-FIXES** (FIX-11 discriminant slip) |
| 14:01 | `ce3d00ac408277203cfb9b571d1da4b12185ec43` §§9–10 + R4 fixes | full (§6 below) + two replays | **ACCEPT** |
| 14:30 | `d9964fd0b3e5c202fce3053a0573bcb7e129fae3` §11 | full (§7 below) + F2 probe | **ACCEPT** (clarifications C1, C2) |
| 14:45 | `c3a2c610513ecb0f1daed964928ea6a848006203` §12 | full (§8 below) | **ACCEPT-WITH-FIXES** (FIX-13 expand §12.3 dependence step) |
| 14:58 | `47a19d132851b739ec6b258494fa23a91ee7b074` §13 + FIX-13 | full (§9 below) | **ACCEPT** (citation polish) |
| 15:05 | `3934a7a6ea5af540493df8811f5f664c01552d60` §14 + R8 polish | full (§10 below) | **ACCEPT** |
| 15:14 | `2e8530b99c3bacb019201571caeb286e42d4adb9` §15 + `scripts/z116_vojtainv_near.py` | full (§11 below) + replay + independent construction | **ACCEPT** |
| 15:23 | `56aa3f322c27c4a22046716cd9e6ab45c5776f1d` §16 + `scripts/z116_vojtainv_slots.py` | full (§12 below) + independent pivot enumeration | **ACCEPT** (C3, C4) |
| 15:54 | `ba2dc7276b495fff245da2e3249130f6af2942f3` §17 | full (§13 below) + exact replay of §17.4 | **ACCEPT** |
| 16:12 | `48417ee108db4b484719aa665c740c90c1c0c8d3` §18 | full (§14 below) + replay of §18.4 | **ACCEPT** |
| 16:18 | `ceb845cc98af5a23bb57adc237ff7b3bf0ebf285` §19 | full (§15 below) + screen replay | **ACCEPT** |
| 16:45 | `2e83a63abb3262fb4a1650bedf9bb7d8eec27dbe` §20 | full (§16 below) + control replays | **ACCEPT** |
| 16:52 | `5288672fefb0bd4b8c9d01f267db8d29336056d4` §21 | §21.1/§21.3 full, §21.2 partly structural (§17 below) + small replay | **ACCEPT** (scope note) |
| 17:04 | `d3d9adb9cdaae7ff2a03e04b5ab656b4a3644770` §22 | §22.1, §22.4 full; §22.2–22.3 structural (§18 below) | **ACCEPT** |
| 17:08 | `564a290eb71c6da9dc689b5ddbfa63cc96086224` §0 rewrite, reading guide, §22.3 face details, script comments | diff + script re-runs | **ACCEPT** (optional nit) |
| 17:12 | `6fb41eb44` Result-sentence qualification, Review line | diff | **ACCEPT** (nit applied) |
| 17:34 | `8c997e80c21e8ab586c9f7bb0b4f10e0c8fc90a6` §23 (final push) | full except §23.2 SNC case list (structural) (§20 below) | **ACCEPT** |
| 17:37 | `d6bc6ad77` §23.5 implicit recipes | structural (§20 below) | **ACCEPT** |
| 17:40 | `23f889f08` puncture fix, constant-fibre control | full + replay | **ACCEPT** |
| 17:45 | `833afe70ac85d040920da5fd2c674b9dd4088f3b` (final; §0 Review/reading-guide wording) | diff; `git diff --check 99d80fbd4..` clean; 5 files (note + 4 scripts) | **ACCEPT** |

## 1. Reviewer-originated pre-analysis (Assessment, mine, unverified beyond what is stated)

### 1.1 Xu arXiv:2612.26206 Prop. 4.1 — hostile re-derivation of the proof (reviewer reading)

I re-derived each step of Prop. 4.1 from the cached HTML (`D/sources/xu_2612.26206.html`). No gap found on a first pass:
* Polynomial step: the column operation `X^aY^b → X^aY^{b−jm_q}F_q^j` is unimodular (total degree preserved,
  triangular in Y-degree), each new column is `≡0 mod q^j` because every point satisfies `F_q(f,i)≡0 (q)` (including
  `q|f`, where the hypothesis forces `i+τ_q≡0`). `Σ_{k^{1/200}<q≤k^{1/100}} v_q(Δ)log q ≥ R³ log k/(40000η)` vs
  `log|Δ| ≤ 3R³log k` with `η=10⁻⁸`: contradiction, so P lies on a curve of degree `≤R=k^{1/50}`.
* Nonlinear components: `O(rk/w+r²w²)` per factor via grid squares + Bézout on translates; sum `O(Rk/w+R²w²)=o(k)`
  at `w=k^{1/10}`. Lines with `<k^{4/5}` points cost `≤Rk^{4/5}`.
* Incompatible line ⇒ first coordinates in `≤m_q+1` classes mod q (checked all three cases); Gallagher larger sieve
  derivation `Σ log q(1/r_q−1/n₀)≤log W` checked; common-intercept step: common compatible primes divide
  `ue′−u′e=O(H²k)` but have `Σlog q ≥ H^{1/4}(log H)/8` with `H=k^{1/5}`; slope count `J(H)≤√H` checked.
* Constants: `δ₀` is fixed after `H₀`, `H₀` after `H₁(B)` and κ; no circularity.

**Reading of the hypothesis (critical for any ES transfer).** Prop. 4.1 needs (a) a *planar* set of `≥κk` integer points
in a `k×k` box, `≤B` per column, `k→∞`; (b) at essentially **all** primes `q≤k` (omitted log-weight `Σ log q/q ≤ B`),
every point lies on one of `m_q` lines through a common centre `(0,−τ_q)` mod q, with **`m_q/q ≤ B(δ₀+q^{−1/14})`,
δ₀ a small fixed constant** (in Xu, `δ₀ ≍ 1/p`, p the Fermat exponent, from the Frey-trace residue class). This is a
*density-δ₀* (large-sieve-type) restriction at almost all primes, not exclusion of a few classes.

**Contrast with ¬ES(p) local data.** z111 `BLIND` Thm A: avoidance of all seven ET classes costs measure only `≤2/D_q`,
`D_q=(log 3q)^β`, at each successive prime — i.e. the ¬ES admissible local set has density `→1`, the opposite regime.
Even the QR signs of an actual prime (`(p/q)=(q/p)`) are density ½. So no ¬ES(p)-derived planar set satisfies (b) by
local avoidance alone; one needs an extra source of *small* local density (Xu's is the large exponent p of the Frey
curve). Any transfer must name that source and say where 4 (vs 8) enters.

### 1.2 Sutherland Dec-15 page: what is and is not verified (reviewer reading)

* Statements are OpenAI's challenge-file statements; definitions (`CountingModel`, `count`, `Weil`,
  `normalizedLogDiscriminant`, `Big`, `logCanonicalBundle`, `Problem.Solved`, `E π D`, `slopeThreshold`) are **not** in
  the cached page. The page itself says "whether they say what the papers claim is a separate question". So
  `count M D.support P.desc` being the **truncated** counting function `N^{(1)}` is not verified by the page. Cite as
  "rel. Lean-checked (Sutherland Dec 15), unrefereed; statement-to-paper match unaudited".
* Quantifier order in `truncated_height_inequality`: `∃Z` depends on `(K,X,π,D,A,M,r,ε)`; `∃C` depends additionally
  on the chosen Weil functions. **No uniformity in families**: a p-dependent variety `X_p` gives `Z_p, C_p` with no
  control in p. GEOM's surface `Bl_{V}ℙ²` is p-independent, but the boundary count still charges `log p` (fixed-p
  constant), and the sector/height normalisation is p-dependent.
* `EffectiveVojta` gives a partial recursive `(Z,C)` for encoded problems — effectivity, not uniformity in p. `prescribed_correct`
  (any C, compute Z) only in positive dimension.
* `UnboundedVojta`: relative/varying base with `charge F E + C·cost u F` — check how any use pays `cost`.

### 1.3 F2 replay (CERTIFIED, reviewer replay, exact rational search)

`D/RVOJTAINV-scratch/es3.py` (exhaustive sorted search): `8/n` has **0** solutions at n=131, 241, 11, 17; `4/131` has 32,
`4/241` has 8 sorted triples. Any step claimed to force E(h,p) must fail at (8,131),(8,241).

## 2. Pin `ed3cc0312` — §§0–1 Xu gate

Claims: §1.2 width inequality (1) (PROVED rel. Bézout, adapting Xu's determinant); §1.3 one BLIND-avoiding profile with
(NC) for every fixed nonconstant F∈ℚ(T) (PROVED rel. BLIND Thm A, Mertens); §1.4 height-lock remarks; Triage BARRIER-SCOPED.

Hostile checks (all mine, by hand):
* (1), full-rank case: `|minor| ≤ N!k^{2S}`, `S=Σ_j j(R−j+1)` (since `Σ_{i+j≤R}(i+j)=2S`); `v_q ≥ S/m_q−N`, and
  `N·q/S≍q/R→0` (b<s) gives `(1−o(1))S/max(m_q,ηq)`. ✓.
* curve case: `w=k^{1/4}`, cost `O(Rk/w+R²w²)=O(k^{s+3/4}+k^{2s+1/2})=k^{1−Ω(1)}` for `s<1/4` ✓; rich nonvertical line with
  `≥k^{1−s−o(1)}` points; spacing gives `0<D≤k^t`, `|c|≤k^{1+t}` ✓; larger sieve with subtraction
  `Σ_{q≤k^b}log q/n→0` (b<1−s) ✓. **Gap (minor, FIX-1):** the case `q|D` (possible since `q≥k^a`, `a<t`) is not treated;
  it is harmless (`q∤A` by primitivity, so `c+Af≡0` puts all f in one class).
* §1.3: conditional probability of a root class `≤ deg·(1/(q−1))/(1/4)` on allowed∩sign (BLIND measure `≥1−2/D_q`, sign
  ½); chaining conditional bounds over increasing L-tuples needs no independence ✓; `(C log log k)^L/L! = k^{−ω(1)}` at
  `L=⌈log k⌉` ✓; union over `≤k²` pairs, Borel–Cantelli, countably many F ✓; `<log k` primes in a band `≥k^a` have
  weight `o(1)` ✓; non-primitive pairs ✓.
* §1.4: `c+Dp≠0` because `|c|≤k^{1+t}<p` ✓; all-1 profile: `p≡1 mod lcm(1..k)` gives `i=−p mod f=f−1`, `λ=τ_q=1`, and
  class 1 (a square) meets no ET class ✓. (★) trial graph restatement (`u≡−p mod f`, `u|(f+1)/4` forces `u<f`) ✓.

Assessment of significance: the theorem is correct but its root cause is BLIND's (profiles carry no global information).
The decisive Day-1 point is simpler: Xu's hypothesis is a **density-δ₀** restriction at log-almost-all primes whose source
in Xu is the Frey trace class modulo the large exponent ℓ (`m_q/q≪1/ℓ+q^{−1/14}`); ES/¬ES provides no analogous small-density
input, and in the fixed-p regime any rational centre F(p) has bounded height so Xu's *conclusion* (a line) is not by
itself contradictory — Xu's contradiction is §5 (Darmon–Merel). Fixes requested: FIX-1 (q|D case), FIX-2 (fixed-p
regime and the missing §5 analogue, which must fail at 8/131, 8/241), FIX-3 (lead §0 with the Day-1 verdict; merge with
BLIND root cause; at most a FRONTIER §6 line), FIX-4 (cite the cached source, not the live URL).
F1–F4: no positivity inference, so no screen is triggered.

## 3. Pin `c90e81515` — §§2–5 mixed chart, fixed-curve theorem, repulsion under (V)

Claims and labels as committed: §2.1 completeness (PROVED rel. QR); §2.2 sign criterion (7) for the h=1 pentagon (PROVED
rel. DEDEKIND_ES §4); §3 fixed-curve theorem (PROVED rel. Siegel, §2); §4 (10) and point repulsion (rel. (V) =
rational TruncatedVojta, Lean-checked 383, unrefereed); §5 r=3 control at 8/131, 8/241 (PROVED by substitution).

**Independent replays (CERTIFIED for the stated finite ranges; my own code, not the author's):**
* `D/RVOJTAINV-scratch/decode21.py` — own divisor enumerator of all solutions of `h/p^j` and own decoder: every
  p-primitive solution decodes into (2) with `ord_p Q=r`, h=4,8 at `5³,7³,11³,13³,17³,5⁵` (4/5⁵: 348 solutions, 242
  primitive, matching the author's r-populations 18+32+48+52+56+36 and 106 scaled). 0 failures. §5 control rows
  verified exactly at j=5,7,9,13.
* `D/RVOJTAINV-scratch/pent7.py` — (6) and (7) on 4644 rows (p∈{17,41,73,89,97,113,137}, j∈{1,3,5}, all r, A,B<400,
  boundary letters included): 0 mismatches.

**Hand verification.** §2 identities (3),(4); (5) including the 2-adic supplement and `p∤a+b`; §2.1 decoder including
r=j via (5)'s second alternative with `w=(F+B)/A`. §2.2: at r=0 the pentagon is LENGTH_THREE (P) at N=p with
`(c,m,s,h,h′)=(B,E,A,D,J)`, at r=1 with `(A,D,J,B,E)`; so at P=p, (7) is DK Cor 1.2 and payment is DK Thm 4.5, whose
explicit identities hold for formal words (`tv≥2` automatic). §3.1: the three real cases, the Galois argument for two
rational ends, `T=cp^n` via monic equations at both ends, `j=dn+b`, `b≡1 (d)`, `r=m(j−1)/d+ε`. §3.2: Gauss-norm chain
(`‖E‖=‖F‖=min(‖A‖,‖B‖)=1`, `‖B‖≤‖A‖`, `‖Q‖≥p^{−ε}` in all three (m,ε) cases, `‖AQ‖≤p^{−ε}`), ℓ-adic continuity at
`Y₀→1`, first-zero positivity, D and J at Y₀=1. §4: `K+D=H₁+H₂` on the six-line grid; truncated count inside the primes
of `p(P+k)(A+LB)`; on S `K+Δ∼0` and reductions off p miss Δ (`v_ℓ(x)≤v_ℓ(R+1)`, `v_ℓ(R^{±1})≤v_ℓ(1+x)`); exceptional
divisor over a one-side centre is met only at p. No gap found.

**Fixes requested** (VOJTAINV.review R2): FIX-5 make `Q≥1` part of (2) and spell out the x→∞ contradiction; FIX-6 put the
(V) dependence and its Lean/unrefereed caveat on the §0 sufficiency sentence, and label §3 as unconditional; FIX-7 the
§2.2 "four-specific entry" only re-identifies h=4 rows (no supply); FIX-8 record the abc-type F2 gate below.

**Reviewer-originated screen (mine, Assessment).** Under failure and (V), (10) makes every admissible row radical-full
up to `o(H)`. Hence any construction of rows with j→1, r→0/1 and a square-full part of `(P+k)(A+LB)` at least `P^c` (or
power contact with a non-corner point) that also runs at 8/131 or 8/241 contradicts (V) itself. Every supply attempt must
therefore either be 4-specific at a named step or be wrong.

**Significance (Assessment).** §3 is an unconditional, target-free, ceiling-free extension of GEOM §4's relative-curve
step to all p-primitive rows including intermediate depth; F2 is respected (the r-phase is essential, §5). It is a
sufficient criterion, not a supply. Triage: METHOD/sufficient criterion, at most merged into the FRONTIER GEOM/RETURN
line; no STATUS delta.

## 4. Pin `c830130cd` — §6 pure-sector menu, radical corollary; R2 fixes

R2 fixes FIX-5…FIX-8 verified in the diff (Q≥1 in (2); x→∞ contradiction; (V) caveat on the §0 sufficiency sentence and
§§2–3 labelled unconditional; §2.2 "payment, not supply"; squarefull F2 gate in §5).

§6 claims: in the pure sectors r=0 (Type II) and r=j (Type I), p≡1 (4), h=4,8, j→1 profinitely, every row on any fixed
proper algebraic set is eventually one of exactly `7n_I+5n_II` polynomial deformations of ordinary solutions (PROVED rel.
§3); on these, `G=hEFABk` is squarefree with `G(0)≠0`, hence (10) on all pure-sector rows rel. (V) **without assuming
failure**.

Hand verification: II identities `(MA−1)(MB−1)=1+hEF²P`, `hEFAB=PF+A+B`; constant reductions mod p; degree bookkeeping
`e+a+b=d`, `f≤a`; the valuation-one degree-d coefficient forcing a degree-d factor; Newton-polygon irreducibility of
`P+hEB²` and `A+PF`. I: `W`, `K`, `KB=A+PF`, `e+a+f=d`, case split on b and f, `Kk=P²+hEA²` (checked by expansion) and its
irreducibility via the unramified `ℚ(√−hE)` and ramification `≥d`. §6.3 table rows re-derived, discriminants, the
`A≠FK,4FK` step via `(A,F)=1` and `K≡3 (4)`. (V) on ℙ¹ with `D={0,∞}∪roots(G)`. No gap.

Independent replay (CERTIFIED for the stated range, my sympy code `D/RVOJTAINV-scratch/menu6.py`): h=4,8 at
p∈{5,13,17,29,37,41,53,61,73,89,97,101,109,113}: all deformations satisfy (2) identically, are positive at P=p, have
squarefree G with G(0)≠0, and the number of distinct unordered polynomial triples equals `7n_I+5n_II` at all 28 pairs.

Fixes (cosmetic): FIX-9 state that the two F-row quadratics share no root; FIX-10 phrase Result 2 as "(10) holds on all
pure-sector rows rel. (V)", keeping p≡1 (4) (used via K≡3 (4)).

Assessment: correct and useful as a negative — the squarefull route is closed in pure sectors independently of failure,
so only genuinely mixed sectors `0<r<j` remain for a radical-deficiency supply. Triage BARRIER-SCOPED; no STATUS delta.

## 5. Pin `04c3c44f8` — §7 two-integer test with conjugate denominators, §8 balanced no-go

Claims: §7 (rel. (V) in degree one, §3, §6): for p≡1 (4), h=4,8, arbitrary k,W with `p∤kW`, `h|W`, `h|N`, `Δ>0`, a power
approach `|z−c|≪P^{−δ}` to a fixed split ratio `c>4` (c(c−4) a rational square) together with `log sf(Δ)=o(H)` forces
`z=c`, Δ square, and E(h,p). §8: at `c=4` (12) is impossible (rel. (V)), even at soluble p.

Checked by hand (details in `VOJTAINV.review` R4): reciprocal-sum identities, integrality of `M_i/h`, (13), the boundary
`u=∞,v=∞,v=0,G` with `K+D=(1,1)`, the two resolutions (ordinary triple point at (∞,0); tangency then triple point at
(0,∞)) and their log-discrepancy bookkeeping, exceptional proximities per place, `B₀`, the smooth-point extra blowup on
E1/E3 for c≠4 with power rate, the boundary count `≤log rad(pΔ)` and `rad(n)²≤n·sf(n)`; §7.2 polynomiality, the
squarefree-part lemma via (V) on the T-line, the square-class/leading-coefficient argument, and the compact-ratio case
of the §6 menu. §8 Gauss-norm chains in both charts, the parity argument on W, `V²−Δ=4(P²+W)` (sympy), the modulus and
self-reciprocity argument giving `d|i`, and the `b=0` endgame.

**Error found (FIX-11, computational, conclusion survives):** §8 states the discriminant of
`4pbX²+(8p√W+b²)X+4b√W` as `(b²−8p√W)²`; it is `b⁴−48p√W b²+64p²W` (`D/RVOJTAINV-scratch/chk8.py`). It vanishes only
for `b²=8p√W(3±2√2)`, irrational, so a rational `b≠0` is still impossible. FIX-12: state `h|W` and `h|N` and `Δ>0`
explicitly. No use of degree-two Vojta or of twisted families; R4-pre points (a),(b),(d) are moot by construction.

F2: §7 is h-blind; the author's controls at 8/131, 8/241 (constant `z=8k²` with bounded sf but non-split; split 9/2
without sf bound) verified — each half of (12) is separately available at a failure, so the joint supply is the whole
difficulty. Triage: §7 METHOD (relaxed sufficient criterion, rel. (V)), §8 BARRIER-SCOPED; no STATUS delta.

## 6. Pin `ce3d00ac4` — §9 moving-denominator transfer, §9.3 mixed pentagon, §9.4 control, §10 quadratic test with P=pU

Claims (all rel. (V), degree one, fixed models chosen before the sequence): for positive rational denominators z of h/p
whose common denominator D is *aligned* (least prime →∞, `log rad D=o(log D)`, root condition (15)), infinitely many
rows on a fixed proper algebraic set, or power contact with a fixed non-corner point, give E(h,p); §9.3 the h=1 pentagon
variant pays E(4,p); §9.4 (PROVED, rel. Dirichlet) the aggregate phase without (15) fails at 8/131, 8/241; §10 the §7 test
with `P=pU`, U aligned, no coprimality of k,W.

Hand verification: the boundary count `≤log rad D+O(1)`; the curve step `2g−2+b≤0` by (V) with moving S (Siegel no
longer applies — correctly labelled); exactly two rational punctures via `(cz_i−1)(cz_j−1)=1`; the valuation formula (16);
bounded T-valuations at fixed primes; (15) at both ends gives `T→γ` at every finite place; positivity from `z_i>p/h`.
§10: shared-factor bookkeeping (II exact cancellation; I net loss `≤b_q/2` in all cases, matched by the `½Σb_q log q`
saving from `W|Δ`), two rational ends, `T=γY`, end orders forced by `f≥0` and real positivity (`e=d` in II, `e=2d` in I)
⇒ `a_q=b_q=0` at primes of Y, unitary `Y^d`, J-rescaling invariance. No gap.

Independent replays (CERTIFIED on the stated finite ranges): `D/RVOJTAINV-scratch/pent93.py` — §9.3 identities and
sign⇔slot on 25134 rows (p∈{17,41,73,89,97}, odd squares L₀,C₀≤361, ε=0,1, A,B<300), 0 mismatches;
`D/RVOJTAINV-scratch/c94.py` — §9.4 control families exact at four (p,k,q) and a=1,3,5,7.

Reviewer-originated remark (mine, Assessment): inherited families from polynomial `8/Q` identities cannot be aligned,
because alignment forces `Q→1` profinitely while such identities live in residue classes avoiding 1 (`8/1` has no
representation); §9 is in effect "specialize to the class of 1", consistent with F2.

Verdict ACCEPT; wording: headline §9 as the main transfer in §0. Triage METHOD/sufficient criterion; no STATUS delta.
Still no supply; four-specific content is only the §2.2/§9.3 payment.

## 7. Pin `d9964fd0b` — §11 full moving conductor `D=(a+b)^m`

Claim (rel. (V)): with `Q=a+b`, `log rad(ab)=o(H)`, `log a≫H`, `a→0`, `b→1` profinitely, `D=Q^m` (m fixed) and a
uniform pole-index set at the primes of Q, a fixed curve or noncorner point-ideal height `≥H−o(H)` gives E(h,p).

Hand verification: product log canonical class `pr₁*E`; absorption of the Q-count by blowing up `B_i×{−1}` (each centre
of codimension two on one boundary component, fibre `t=−1` not boundary; at q|Q the lift is `≥log q` from the centre);
count `≤log rad(abQ)`; (18) by log ramification plus the zero-fibre components; `h_F≫H` from `log a` with the
`π⁻¹B` components bounded; image-curve case (uniform pole set ⇒ one end, a prime `q∥Q` ⇒ `d|m`, `T=γQ^{m/d}→γ`);
dimension-one case (poles off `t=−1` never met at moving primes, `t=cS^d`, regularity at `S=0`, positivity). No gap.

Clarifications requested: C1 — the 3-fold step alone already beats (V) for contact `≥cH`, any fixed `c>0`; the `H−o(H)`
threshold enters only in the surface case dominating X. C2 — "D=Q^m exactly" (no fixed prime in any denominator) is
essential and should be explicit in (17).

**Reviewer-originated F2 probe (mine, EVIDENCE; `D/RVOJTAINV-scratch/f2_11.py`).** The family `z₃=(gQ+p)/h`,
`z₁=z₂=2p z₃/(gQ)` satisfies `Σ1/z=h/p` identically and meets test 2's height (real distance `≍Q^{−1}` to the edge
midpoint, uniform pole set). With `Q≡1 (8)` (forced by `Q→1` profinitely), no `g≤39` removes the fixed part of the
denominator at (8,131), (8,241) (e.g. g=5 leaves a fixed 5), whereas at the soluble (4,131), (4,139) g=1 works and
specializes to `4/p=4/(p+1)+4/(p(p+1))`. The theorem survives this direct attack precisely through its hypotheses.

Verdict ACCEPT. Triage METHOD/sufficient criterion; no STATUS delta; no supply.

## 8. Pin `c3a2c6105` — §12 two independent low-radical axes; multiplier size; any power rate

Claims (rel. (V)): §12.1 with `Q=1+t`, t p-heavy (19), `D|Q^m`, a p-unit "second axis" w of height `≍H` and subpower
radical algebraic over (t,z) cannot have infinitely many (t,w,z) on a fixed locus of dimension ≤2; §12.2 in both pure
charts with `P=pQ^m`, `log rad k=o(H)` forces `log k=o(H)` (even at soluble p); §12.3 with an extra phase on `ord_p t`,
low-radical k and **any** fixed power rate `R→ρ` give E(h,p).

Hand verification of §12.1: monomial heights; reduction to a surface dominating the axis plane; Obs. 1 (relative
log-degree argument as GEOM §4); Obs. 2 (`h⁰(n(K+B))=1` from Obs. 1 and (V), stable under base change); vanishing of
regular 1-forms via `h⁰(K+B)=1` and residues; connectedness of B by Hodge index; `H¹(K+B)=0`; (20) via the residue
sequence; horizontal ramification contained in `div Ω`; RH; exclusion of horizontal poles (point-ideal heights at non-
corner points of `t=−1`) and of a pole over `w=0` (proximity `log|num w|` against Q-only pole contacts); positivity of
polynomials ⇒ constancy. §12.2: reciprocal triples, exceptional over `(0,−1)` of height `≥log k`, count bookkeeping,
absorption over `t=−1`. §12.3: Newton-polygon irreducibility of `N(cT^d)` using the phase `d|ord_p c`, `R=γT^bN^e`,
`b=e=0`, Liouville, payment at p. No error found.

FIX-13: the step "R independent of t over the small base ⇒ contradiction" in §12.3 — the crux of the any-power-rate
claim — is a sketch; the log form, the absence of poles over `N=0` (`dN∧dN=0` with `∂N/∂t` a unit), the one-component
centre `{t=∞,R=ρ}` and the vertical o(H) cost should be written out. Also label §12.2 honestly as an abc-type Diophantine
statement rel. (V), independent of ES.

F2: h-blind, no supply claimed; consistent at 8/131. Triage: §12.1–12.2 BARRIER-SCOPED (rules out a large powerful
multiplier route even at soluble primes), §12.3 METHOD. No STATUS delta.

## 9. Pin `47a19d132` — §13 arbitrary-rate pure test without a multiplier bound

Claim (rel. (V) and Kawamata's log addition theorem in relative dimension one): for p≡1 (4), h=4,8, rows (21) with
`P=p(1+t)^m`, m even fixed, t as in (22) (small radical, p-heavy, `ord_p t→0` and `ord₂t→1` profinitely), `gcd(F,Q)=1`
in chart I, any power-rate ratio contact `A/B=ρ+O(Q^{−δ})` gives E(h,p), with no bound on k.

FIX-13 (§12.3) verified: explicit form `ω`, cancellation over `N=0`, one-component centre, vertical o(H).

Hand verification of §13: exact lcm and uniform pole sets; the two contact geometries (open edge in I; vertex then a
non-corner direction point in II); Stein base `t=cT^d` and 2-adic irreducibility of `1+cT^d`; (24) by absorption at
isolated one-component points over `t=−1`; the log-addition dichotomy (used only as "hyperbolic generic fibre ⇒ two
sections of some n(K+B)"); §13.2 `J=π*Ω_X/Ω₀∈ℚ(T)`, `J=T U′/U` from the `y=0` residue, no poles off `t=−1` (fibre
height), `J(0)=0` (zero-fibre component with large proximity and coefficient 0 in J₀), `U=c(1+cT^d)^b` ⇒ J a unit at
∞, contradicting the real contact; §13.3 polynomial passage, (5) for `P=pQ^m` with m even, radius-one and radius-
`p^{1/n}` Gauss norms, and the `b=n` endgame `(hEFA−P)(hEFB−P)=P²+hEF²` irreducible via the unramified quadratic field
`ℚ_p(√−hE)` (`(−hE/p)=−1`) and ramification n. No error found.

Polish requested: full Kawamata citation in §13.1 and in the §0 Label; Result 5 should list all hypotheses (pure charts,
p≡1 (4), m even, both exponent phases).

F2: h-blind; at 8/131 and 8/241 the statement is an absence result, no supply claimed. Triage METHOD/sufficient
criterion; no STATUS delta. The decisive gap remains a four-specific supply of power-rate ratio contact.

## 10. Pin `3934a7a6e` — §14 mixed orientations with both depths growing

Claim (rel. the §13 inputs): with `L=p^εQ^r`, `C=p^{1−ε}Q^s` (r,s>0 fixed), rows (26) with `p∤D` and any power-rate
contact `A/(LB)→ρ` give E(h,p); for the signed h=1 pentagon (p≡1 (8)) a four-slot pays E(4,p).

Hand verification: (27) from (26); pole data and lcm `Q^{r+s}`; vertex-direction contact; leading ratio = ρ; degree
bookkeeping; radius-one norms (constant terms via `P(0)=p`, `D(0)` unit by hypothesis). ε=0: D constant, the root-order
identity (28) bounds D, limit construction `(A₀,E₀,k₀)` satisfies (26) at p (checked). ε=1: F constant; E-constant
branch bounds `U=hEF²` via the roots of `1+U(1+Y^e)^s`; B-constant branch bounds B and F. Pentagon: `p∤D` automatic in
the signed even case; slots converge at all places. No error found. §14 does not need p≡1 (4).

Assessment: §§9–14 are a coherent family of transfer theorems; all are h-blind and the four-specific content is only
the pentagon payment. The decisive missing object — a supply of power-rate contact that must fail at 8/131, 8/241 —
is unchanged. Verdict ACCEPT; triage METHOD; no STATUS delta.

## 11. Pin `2e8530b99` — §15 near-supply: signed mixed contact at any Q-rate below 1, at a radical cost

Claims: (PROVED rel. Dirichlet, CRT, Hensel) for each fixed p≡1 (8) and fixed r (s=2r+1) there are growing h=1 mixed
pentagons with exactly one slot ≡4 (mod 8), negative sign, ratio contact `R−p∼pb/D²=Q^{−η+o(1)}`, η=1−1/(2s), and all
phases of (22) except `log rad t=o(H)`; the same construction gives h=8 rows at 131 and 241. (rel. (V)) `log rad t∼ηH`,
`log rad Q∼H`.

Hand verification: (31)⇒(26); the divisibility `D|pQ^s+B`; (32); sizes and rate; every residue prescription (mod M,
`2^{j+1}`, `E²`, p), Hensel for `G(b)=Eu²t` with `G′≡u²`, Dirichlet for u with `(s,u−1)=1`; coprimalities; the signed
residues `(7,4,3,1,6) mod 8` and `(AB/p)=(D/p)=−1`; (30) via log-degree `4s−1` on the generic b-line.

Replays: the author's `scripts/z116_vojtainv_near.py` runs clean (rates 0.826 and 0.944 against 5/6 and 17/18).
Independent (mine, `D/RVOJTAINV-scratch/supply15.py`): the E=1 specialization of (31) yields valid exact `8/P` rows at
131 (121 rows) and 241 (111 rows) for small parameters.

Logic: the h=8 rows meet every hypothesis of §14 except the small radical of t, while E(8,131) is false. Hence the
§14 transfer **without** the radical hypothesis is refuted unconditionally (rel. Dirichlet/CRT/Hensel); I asked the
author to label it so. (30) is exactly what (V)+§14 predict for these rows.

Reviewer-originated remark (Assessment, unverified): the cost is exactly matched (contact exponent η = radical exponent
of t). Beating it by a fixed margin is not yet a theorem (the Stein/surface steps use `log rad t=o(H)`), and at 8/131 the
matched case is achievable, so any margin-beating supply must be four-specific at a named step.

Verdict ACCEPT. Triage METHOD-CX (sharpness, with F2 rows); FRONTIER §6 candidate; no STATUS delta.

## 12. Pin `56aa3f322` — §16 rigidity of the signed test

Claims: (rel. §14 and Capelli) under all §14 hypotheses with ε=0, D is bounded and `s≤2r`; in the signed h=F=1 case, if p
has no *sparse* negative pivot (33) (M or M+1 a perfect power), every sequence in the test is eventually an elementary
lift (`s=r` or `s=2r`) of an ordinary four-slot pentagon; (rel. QR, PNT/BT etc.) a set of soluble primes `p≡1 (8)` of
positive lower relative density has no sparse negative pivot; at 59929 there are 20 pivots, none sparse.

Hand verification: `s≤2r` from the degree inequality; the norm identity (34) (re-derived: equal moduli of the e
preimages, Galois-invariant total multiplicity `ae/n`); Capelli's criterion (the `−4w⁴` case gives a square, excluded
by the negative character); the three pivot identifications and the resulting divisibilities `r|s−r`, `s|r`, `s|2r`;
the bound `M≤2p+1`; the density argument (QR conditioning, CRT class bound, convergent sparse sum, BT tail, the
`(q,1)` pivots with density `→1−2^{−1/2}`).

Independent replay (CERTIFIED for the stated primes, `D/RVOJTAINV-scratch/pivots16.py`): 59929 — 20 pivots, none sparse,
including (59,15) (A=1016, E=4); 3361 — 8 pivots including the sparse (99,5).

Clarifications: C3 (s≥r is forced by (34) with negative a), C4 (state §16 in §0 as a negative for the flip: at a
positive-density set of soluble primes the signed test is fed only by elementary lifts of ordinary solutions).

Verdict ACCEPT. Triage BARRIER-SCOPED (FRONTIER §6 candidate, merged with §15). No STATUS delta.

## 13. Pin `ba2dc7276` — §17 finite polynomial menu for the full shifted chart (unrestricted F)

Claim (rel. §§13–14, Capelli, Northcott): for p≡1 (24), h=4,8, either orientation, all late rows of the §14 test are
in a finite menu of polynomial tuples in `Z=t^{1/L}` (L bounded) that specialize to ordinary solutions at p; finitely
many possible targets ρ; §17.4 a genuinely varying (non-elementary) family at 59929.

Hand verification: exclusion of a dominant surface (curve reduction), normalization of `t=cS^d`; the Kummer descent over
`K(μ∞)` (choice of σ in the open image, `gcd(a−1,m)|N`, commutation in the abelian group, `β^N` an m-th power in K,
bounded m by a height lower bound); the 2-adic variant; Capelli blocks; the exceptional quadratic (only `√−3`,
`−1/√−3` survive the sine-rule 2-order test) and rational cases, each excluded in all three table entries. No gap.

Independent replay (CERTIFIED for i=3,4; `D/RVOJTAINV-scratch/ex174.py`): exact identities (26), coprimalities, the
exact `4/P` representation, `ord₂t=25, 289`, `ord_p t=144, 2304`, and `|R−7p/167|=Q^{−0.2446}, Q^{−0.2497}` (→ `Q^{−1/4}`).

Assessment: another negative for the flip — at p≡1 (24) the full shifted chart is fed only by (possibly non-elementary)
deformations of ordinary solutions. Verdict ACCEPT. Triage BARRIER-SCOPED (merge with §16). No STATUS delta.

## 14. Pin `48417ee10` — §18 near-integral lag in chart II

Claim (rel. (V)): in chart II at `P=p^j` with split target c>4, nonzero lag `G=k²W−c(P+k)` of size `P^{η+o(1)}`
(η<1/2) forces `limsup log k/H ≤ a*(η)=(η+√(η²+4η))/2` and `liminf log sf(Δ)/H ≥ 2−4a*−2η`; for subpower lag any fixed
power saving in sf(Δ) forces exactness and hence ordinary solubility.

Hand verification: the two successive one-component blowups and `min(2L,M)`; count `≤log Δ=2L`; the Euler-operator
identity `(∂−n)A=c(a−n)k` and the lacunary shape `k=KT^a+l`; both reduction cases and the double-root p-order endgame;
non-vanishing of both errors (the dyadic/split argument `c=(p^i+1)²/p^i` ⇒ k square, contradicting `k≡−p (mod h)`);
abc on the errors, gcd bound, `AB=k²Δ`. No gap.

Replay of §18.4 (mine, `D/RVOJTAINV-scratch/f18.py` and exact rationals): both F2 families satisfy their defining
identities; Δ and G formulas verified symbolically; c split; at the phase-admissible `T=p^m` the k are positive
p-unit integers with `8|N`, and `log|z−c|/log P → −1/2` (−0.4989, −0.4995 at 131; −0.4906, −0.4953, −0.4977 at 241).

Assessment: a further rigidity — rounding to a split target cannot save squarefree cost off exact lifts, and strict
§7.1 excess on a fixed curve occurs at both failures without payment. Verdict ACCEPT. Triage BARRIER-SCOPED. No STATUS
delta.

## 15. Pin `ceb845cc9` — §19 combined inverse-P split test and the exception (38)

Claim (rel. (V)): for p≡1 (4), a split p-unit target c with `gcd(k,den c)=1`, contact `|z−c|≤P^{−1+o(1)}` and any fixed
power saving `log sf(Δ)≤(2−ε)H` force exactness in either chart; without the gcd check, chart I has exactly the
off-exact family (38) `c=(r+s)²/(rs)`, `k=rs`, `W=((r+s)²P+4)/(rs)²`, which separates four from eight at p≡1 (8).

Hand verification: chart II via §18; chart I gain and count; the constant-W and constant-k analyses (discriminant
`16(f²+c(c−4)W)`, the integral-c exclusion, coincident roots ⇔ exactness, `kf=4` ⇒ `den(c)=k`); the identities of (38);
the mod-8 separation. No gap.

Replay (mine, divisor screen using the necessary `s|pr²+4`, `r≤√(p+1)`): (38) has no admissible (r,s) at 241, 131, 17,
41, 73 and exactly (5,19) at 21121 (W=1348, lag `4−c=−196/95`, Δ identity exact).

Assessment: a correct sharp refinement; the exception is four-only but sporadic, not a supply. Verdict ACCEPT. Triage
METHOD/BARRIER-SCOPED. No STATUS delta.

## 16. Pin `2e83a63ab` — §20 radical gap on denominators with a moving simple prime

Claim (rel. (V)): if `log rad P=o(H)` and a prime `q→∞` with `q∥P`, `gcd(kW,P)=1`, then for any fixed algebraic c>0,
`z≠c` implies `log⁺(1/|z−c|) ≤ log rad(kW)+o(H)` in both charts; consequently (P=pU, U→1 profinitely) contact
`|z−c|≤P^{−δ}/rad(kW)` to a split c pays E(h,p).

Hand verification: toric count, corner then two one-component blowups (`min(2L,M)`), the curve step with integers
`U₁,U₂` (`U₁/gcd=P`), forced zero off the poles via the growing q, `P=γT^d` with `d=1`, polynomiality of k,W, `kW=αP+b`,
abc, and `|z−c|≍1/P`. No gap. Remark: the order of choices for `U=q·l^{i!}` (q first, then i) should be explicit.

Control replays (mine): at 131 the lag is exactly −412 (symbolic); the no-simple-prime family `P=2T⁵` has lag
`9(5T−12)/4`, and at `T=98·7^n` (n=80,160) contact/H = 0.797, 0.799 against log(kW)/H = 0.599, 0.600, as stated.

Assessment: correct; the criterion is h-blind and the matched scale is attained at a failure, so a strict margin is the
whole problem. Verdict ACCEPT. Triage METHOD + METHOD-CX. No STATUS delta.

## 17. Pin `5288672fe` — §21 moving split targets from two low-radical axes

Claims: (rel. (V)) with `P=ab`, a≍b coprime, small radical, a growing simple prime in each, and the moving target
`c=(a+b)²/P`, the strict-margin contact (41) forces the co-moving square (42) `k|a+b`, `W=((a+b)/k)²`; (rel. PNT in
progressions) such sequences exist with `P=pU`, `U→1`, for h=4 at every p≡1 (8) and for h=8 at 131, and cannot exist
for h=8 at 241 (parity).

Verification: §21.1 congruences and the parity distinction; the converse estimate; §21.3 (the reduction to `|c−d/k|`
small and the ℙ¹×ℙ¹ argument with `K+D=(2,−1)`); in §21.2 the torus gain giving (43) off a fixed surface was checked in
full, the on-surface rationality and the reduced-conic radical bound only structurally.

Small exact replay (mine, `D/RVOJTAINV-scratch/mv21.py`, i=4): valid rows for h=4 at 17, 41, 241 and h=8 at 131; h=8 at
241 fails exactly by the stated parity.

Scope note: this is the first supply in the lane separating four from eight on p≡1 (8); it is not a payment, because the
excess is exactly the co-moving square and the target moves. Verdict ACCEPT. Triage METHOD-CX. No STATUS delta.

## 18. Pin `d3d9adb9c` — §22 dichotomy for compact low-radical split ratios in chart II

Claim (rel. (V) and §12's surface inputs): for P of small radical, subpower k, `(kW,P)=1`, and any moving target
`C=2+R+1/R` with `R=A/B≍1` of small radical and height O(H), the strict excess `|z−C|≤P^{−δ}/rad(kW)` forces either
`z=C` (with `ht(R)=o(H)`; pays at p under the stated phase) or `P=AB`, `k²W=(A+B)²` (the §21 co-moving square).

Verified in full: §22.1 (exact rows have small R via abc; independence of the large axes; the gain of the ideal
`(x²,v−C(1+kx))`) and the endgame §22.4 (weight derivation Θ, `y/J | y−Θy`, width bound, the three cases).
Checked structurally: the relative torus cover (45) and facts 1–3 (toric subdivision, noncorner point-ideal heights).

Assessment: every strict-excess supply in this regime is exact or a co-moving square; with §§15–21 this completes a
well-mapped negative for the flip. Verdict ACCEPT. Triage BARRIER-SCOPED. No STATUS delta.

## 19. Pin `564a290eb` — wrap-up polish

§0 now has a one-sentence Result, an honest Review line (structural checks of §21.2 and §§22.2–3 recorded), a reading
guide, and expanded toric face arguments in §22.3 (consistent with my checks). Script diff is comments only. All four
author scripts re-run clean (mine, `D/RVOJTAINV-scratch/final/`, `ulimit -v 600000`). Optional nit: put "(§3
unconditional; otherwise rel. (V))" into the Result sentence itself. Verdict ACCEPT.

## 20. Pin `8c997e80c` — §23 twisting the dyadic square (final offensive push)

Claim (rel. (V) and §12 surface inputs): for comparable coprime low-radical a,b and any small-height quadratic twist
`W=uf²+rf+s`, `f=(αa+βb+γ)/k`, `αβu≠0`, k,W positive integers, one has `log sf|Δ|≥H−o(H)`. Verified: §23.1, the
log-canonical bookkeeping of §23.2 (line on one side, G restricts to −4ab, Y planes contribute 2−2E), the Eisenstein
argument (49), and both small ends; the §23.2 SNC case list was checked structurally. Sharp for `W=f²`
(`Δ=f²((a−b)²−4k)`). A clean negative covering the §21 rows at four and at 8/131; no transfer alleged. Verdict ACCEPT.
Triage BARRIER-SCOPED.

`d6bc6ad77` adds §23.5: any bounded-degree small-coefficient implicit relation F(f,W)=0 (nontrivial in f at the actual
W) with `log z=o(H)` reduces to (46). Checked structurally (independent case: strict-transform blowups and the
full-radical argument forcing m=1; dependent case: `N(T)|L` ⇒ linear). Verdict ACCEPT. `23f889f08` closes a small puncture gap (f-zero cannot be a
W-pole, by integrality) and adds the control `a=A⁴, b=B⁴, k=X²+1, W=4` with `Δ=16X²` a square (replayed exactly),
showing the nontriviality of F along the f-line is needed.

## 21. Final verdict

**Overall verdict on `notes/z116/VOJTAINV.md` at final `833afe70ac85d040920da5fd2c674b9dd4088f3b`: ACCEPT.** All 21 review rounds closed (R1, R2, R4, R7
ACCEPT-WITH-FIXES, every fix verified in a later pin; the rest ACCEPT). No ES claim, no CLAIMED file, no master-file
edits, no F1–F4 violation. Two genuine errors were found and fixed (FIX-1 the `q|D` case in §1.2; FIX-11 a wrong
discriminant in §8 whose conclusion survived). Parts checked only structurally (recorded in the author's §0): the
§21.2 on-surface rationality step, §§22.2–22.3 (relative torus cover, toric facts 1–3) the §23.2 SNC case list and §23.5.

**Labels to carry into any export.** (V) = rational truncated Vojta, "rel. Lean-checked 383 (Sutherland Dec 15),
unrefereed; statement-to-paper match and the definitions of `count`/`CountingModel` unaudited". §§13–14 additionally
rel. Kawamata's log addition theorem (published). §3 unconditional (Siegel). §15 supply unconditional (Dirichlet, CRT,
Hensel). §16 density clause rel. classical prime inputs.

**What the lane established (Assessment).** (a) Xu's Prop. 4.1 is a small-density inverse sieve with a Frey-curve
source; ¬ES local data are the opposite regime; inapplicable as is. (b) A coherent family of h-blind *transfer*
theorems: any fixed-curve or power-rate contact sequence of rows (pure or mixed depths, p-power or aligned/full-radical
moving denominators) pays at p, rel. (V). (c) A well-mapped *negative* for the flipped strategy: every supply found is
either a deformation of an ordinary solution (§§6, 16, 17), or misses exactly the radical hypothesis with matched cost
(§15; also at 8/131, 8/241), or is the co-moving square with a moving target (§§21–22; four-only on p≡1 (8), but no
transfer), and it cannot be twisted into split rows (§23). The decisive missing object is unchanged: a four-specific supply of fixed-target contact with a strict
margin under the small-radical hypotheses.

**Recommended triage for the export.** No STATUS delta. FRONTIER §6: one line for the transfer family (§§3, 9, 13–14,
20 — sufficient criteria rel. (V)), one line merging §§15–17, 21–22 as the negative for the flip (with the 8/131,
8/241 controls of §§5, 9.4, 15, 18.4), and one line for the Xu Day-1 verdict merged with the z111 BLIND root cause.

**Leads inventory (from `VOJTAINV.leads`, reviewer view).** KEEP-but-no-supply: §§3/9/13/14/20 transfers; §22
dichotomy; energy gap (43). RETIRED (correctly, with controls): Xu from profinite misses; squarefull route in pure
sectors (§6); aggregate phase without roots (§9.4); dropping the small radical (§15); smoothing §15's depths (§16);
mirrored Pell conic; lucky quadratic rounding (§18); exception (38) as a supply (§19); fixed→moving target (§21).
