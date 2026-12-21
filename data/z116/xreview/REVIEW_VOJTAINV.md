# REVIEW_VOJTAINV — live cross-lab hostile review (Claude Opus) of z116 VOJTAINV (GPT Astra)

Reviewer: RVOJTAINV (Claude Opus). Investigator branch `side-agent/z116-vojtainv` (worktree `-0025`). Base `99d80fbd4`.
Control dir `D=.pi/side-agents/campaign-z116` (main checkout). Scratch replays: `D/RVOJTAINV-scratch/`.
Status: **IN PROGRESS**. Pins reviewed: `ed3cc0312` (ACCEPT-WITH-FIXES).

## 0. Coverage log

| UTC | author artefact | reviewed | verdict |
|---|---|---|---|
| 12:24 | `VOJTAINV.live` (Xu gate, first entry) | read | n/a (no pin) |
| 12:27 | `ed3cc03122af908ddc987c491894fd501c9e60d2` §§0–1 (Xu gate) | full, line by line (§2 below) | **ACCEPT-WITH-FIXES** |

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
