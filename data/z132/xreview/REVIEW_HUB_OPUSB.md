# REVIEW_HUB_OPUSB — independent hostile cross-lab review of z132 HUB

Reviewer: Claude Opus (side agent z132-rhubb), reviewing Astra work. Target: `notes/z132/HUB.md` at `907df058f`
(read via `git show`; the diff `471e59584..907df058f` contains only this note, no scripts or data). Inputs were read at
`471e59584`: MESH §§1–5, DENSE §§1–4, COUNT §§1–4, CHARGE §§1,3 (statement and the proof's start), COVER §§1–3,
CORREL §§0,1,4,5, COSINE §§2–5, HARMONIC §§1–4.

**Verdict: ACCEPT-WITH-FIXES.** I found no mathematical error in §§1–5 *relative to the cited inputs*. All fixes below
concern clarity, scope and bookkeeping. No CLAIMED proof of ES, and no claim of one. **Triage:** NULL for STATUS, as
the note proposes, but see T1: §5 row 1 dominates the "two strict moves" point that FRONTIER currently quotes from TWO.

## 1. What the note claims (restated)

* **§1 (main).** Pool the first drop over the coefficients `g∈Γ` (the primes in `(L^.0679,2L^.0679]`), with
  `F_g(b)=b²+4pg`, and use a two-band profile `(d,a)` with block count `⌈w^.1⌉`. Then for `BZ≤L^.472`, in any class
  mod B, there are `≥X/(B L^.13)` distinct arrivals `(1,H)→(H,b)`, `H>4Zb`, even after an arbitrary deletion of
  μ-mass `O(L^−.13)`. COUNT §4 had `.16` and `L^.414`.
* **§5.** At `B=1, Z=L^.47`, a second Type II minimizing lift `(H,b)→(bs,c)` exists:
  * row 1: `XL^−.13` distinct b, `c∈(XL^−.09,2XL^−.09)`;
  * row 2: `≥XL^.09` distinct pairs `(c,e)`, `c∈(XL^−.0002,2XL^−.0002)`.

## 2. Main deductions: line-by-line check

### 2.1 Lift identities and minimality (§2, last paragraph) — correct

The identities in this paragraph are correct:
* `t x₀=p(t+1)/4+H²` gives `(H,x₀)=1` under `(H,(t+1)/4)=1`.
* `4H≡1 mod m` and `(4g,m)=1` (from `m≡−1 mod 4g`) give `m | p+(H/g)b²`.
* `x₁=HV`, and `(V,b)=1` because `b<p`. Then `gcd((H/g)b,(H/g)V)=H/g`, so the credit is H and the debt is b.
* Both levels are 3 mod 4 and lie in `(0,p)`.

I checked the CHARGE §3 (2) sizes by hand:
* at `k₁`: `R=H²b²/g≤p^{.2+o(1)}`, `x/k≍ZX`, `W=b`. The first inequality's left side is `p^{.2+o(1)}` and the second's
  is `(ZX)²R²b⁴≤p^{.7+o(1)}`, both `<k≥p^{.95−o(1)}`;
* at `k₀`: `x/k≤L^{16}`, and the second left side is `≍H⁸≤p^{.4+o(1)}`.

Toy replay: 7,226 instances (400 primes `p≡1 mod 4` in `(10⁵,3·10⁵)`, `g∈{3,5,7,11,13}`, all divisors `m≡−1 mod 4g` of
`b²+4pg`) had integral `k₁≡3 mod 4`, `G|x₁`, a valid lift, credit exactly H and debt exactly b. There were 0 failures.
The lock inequalities cannot hold at toy sizes and were not replayed; MESH/DENSE/CHARGE reviews did that.

### 2.2 Lower bound (1) — correct relative to MESH §2 and DENSE §4

* **Per-g supply.** `∑_{P}2^J/P/(gLw⁴)` gives `g⁻¹L^{−δ+o(1)}` with `δ=η+S∑d_jD(a_j)`, by the usual block sum. The
  first block's `O(log w)` loss at `L²⁰` costs `L^{o(1)}`; Stirling over `⌈w^.1⌉` blocks costs `O(w^.1 log w)`.
* **Growing block count in DENSE §4.** I re-read DENSE §4. Its proof uses only J, the grid denominators `≥L²⁰`, K
  reserved switches and unit equidistribution. Block count enters only through `J=Cw+O(N)`, here `Cw−O(w^.1)`, so
  `2^J≥L^{.47295−o(1)}`. With `ε=.0005` and `λ=L^{−.47225}`:
  * `2^Jλ≥L^{.0007}≫L^{ε/2}`;
  * `T/λ≥L^{.00025}/64→∞`;
  * Markov at `L^{−ε/4}` is `o(w^−4)`;
  * the grid union is `L^{.4723}·(L^{−.000125})^{20000}=L^{−2.03}`.

  The claim "not fixed block count" holds.
* **Joint conditions.** The t-condition (MESH §2, with `t≢−1 mod g` so that `g|H` is compatible) and the root-arc event
  live on coprime moduli. So `P(t-good∧arc-good)≥w^−4−o(w^−4)`.
* **Summing over Γ.** `∑_{g∈Γ}1/g≍1/w=L^{o(1)}`. So the pooled lower bound is the **same** `L^{−δ+o(1)}` as for a
  single g. The gain is entirely on the upper side. The note says this ("∑1/g, not #Γ"), and it is right.

### 2.3 Reduction (2) — correct

* For fixed `(g,b)` there are `O(1)` primes q dividing `F_g(b)≪pL`, since `q≥p^{.05−o(1)}`.
* For fixed q, the P lie in one dyad **and** in the unit class `−q⁻¹ mod g`, from `Pq≡−1 mod 4g`. So the tuples for
  `(g,b)` number `≪W_g(b)`, where `W_g` is the class-and-dyad maximum.
* The upper bound is over **all** b in V, so it applies to arbitrary E. The contradiction argument in the last lines of
  §4 then gives the distinct count after any deletion of μ-mass `O(L^−κ)`, for any fixed implied constant.

### 2.4 Congruence pivot, (3) — correct

I compared it line by line with MESH §4. The new ingredients are three.

1. **No factor g for the class.** `W_g^n` is at most the number of ordered n-tuples congruent to the **first** one and
   within log 2 of it. So no class is chosen.
2. **Class bound per pivot.**
   * For the projected rows of a nonsingular `r*`-minor M (entries in `{−1,0,1}`), fixing the nonpivots gives
     `M·e≡c` in the discrete logs mod `g−1`.
   * Then `adj(M)M=dI` gives `d·e_j≡(adj c)_j` **separately for each pivot**, with right side depending only on the
     nonpivots. So each pivot has `≤gcd(d,g−1)≤|d|≤n!` classes.
   * The constraints decouple across pivots, so the product relaxation is a valid upper bound.
   * Toy replay: 300 random systems (`r≤3`, `g≤23`), brute force over `(ℤ/g)^*`. Every pivot coordinate took at most
     `|det|` values, with 0 violations.
3. **Cost of the class restriction.**
   * Brun–Titchmarsh applies: unit log intervals start at `e^y`, `y≥20w`, while `log g≈.07w`. This gives harmonic cost
     `≪1/(gL^{u_i})` per interval.
   * Losses `(n!)^{2n}=exp(O(w^.2 log w))=o(w)`.
   * Summation by parts: `∑r_i′(e_i−h_i)≤r*Δ` (Δ includes the empty prefix, so `Δ≥0`), plus `∑h_i(r_i′−r_{i+1}′)≤n max h_i`.
   * The total `r*(Δ−α)+…` is maximized over `0≤r*≤n−1` as `n·max(0,Δ−α)`.
   * Markov at `+300/n` leaves `exp(−200w)` per (g, profile).

   The positive part is needed, as the note says.

### 2.5 Simultaneous profiles and the N_t argument (§§3–4): the "high-profile exceptional mass" item — correct

* **Disjointness.** At an M-prime r, `F_g(b)≡F_{g′}(b)≡0` forces `r|4p(g−g′)`, which is impossible since `r>L²⁰>|g−g′|`
  and `r≠p`. So the j hit lists are disjoint and the union no-hit mass is `jSw+O(j log w)`. Stirling's
  `λ^m/m!·e^{−λ}≤e^{−λD(m/λ)}` is an exact upper bound, so the bound `L^{−jI+o(1)}` is uniform over retained profiles
  at fixed j.
* **Factorial moment.** `E N_t^{(j)}≤(#Γ)^jL^{−jI}≤L^{j(α−I)+o(1)}≤L^{o(1)}`, since `I≥Δ>α` (from
  `H_a(y)−1=D(y)−D(a)−D(y−a)`).
* **Tail.** Markov at `j=2·10⁹` gives `μ(N_t>L^{10⁻⁷})≤L^{−200+o(1)}`. There are `L^{o(1)}` profiles, since the block
  count is `2⌈w^.1⌉` and counts are `≤100w`.
* **Decomposition (implicit in the note).**
  * `∑_gW_g(b)=∑_t∑_{g:t_g(b)=t}W_g(b)≤∑_tN_t(b)L^{max(0,Δ(t)−α)+o(1)}`.
  * Then use `∫_EN_t≤min(∫_VN_t, L^{10⁻⁷}μ(E))`, which is (4).
  * The `Δ≤α` part is `≤#Γ·L^{o(1)}μ(E)=L^{α−κ+o(1)}=L^{−.0621}`.
  * Exceptional sets are charged by Cauchy with `∫W_g²≤L^{6+o(1)}`, costing at most `L^{α+3+(α−100)/2}`.

  This handles bad sets spread over many g with *different* atypical profiles: each profile has `N_t≤L^{10⁻⁷}`, and
  there are `L^{o(1)}` profiles.
* **Case split at I\*.** Use `Δ≤(1−q_j)I−S∑_{i<j}d_ic_{ji}`:
  * for `I≥I*`: `Δ−I≤−(q_jI*+S∑d_ic_{ji})`;
  * for `I≤I*`: the second term is `≤−(q_jI*+S∑…)+(I*+10⁻⁷−.1979)`, and the last bracket is `<0`.

  Both are correct.

### 2.6 Numerics (mpmath, 50 digits; not interval-certified)

| quantity | claimed | replayed |
|---|---|---|
| δ | `<.061733` | `.06173214` |
| `Sℓ∑d_ja_j` | `>.4729` | `.47294861` |
| c₁₁ | 0 | argmax `1.862385634`, max `−1.155·10⁻⁷` (`<−8·10⁻⁸` ✓) |
| c₂₁ | `.0674426` | argmax `1.657786953`, max `−.0674426961` (gap `9.6·10⁻⁸` ✓) |
| c₂₂ | 0 | argmax `1.903395779`, max `−2.74·10⁻⁷` ✓ |
| derivatives at the listed points | `<10⁻⁸` | `2.5·10⁻⁹, 2.7·10⁻⁹, 7.3·10⁻¹⁰`; sign change at ±.001 ✓ |
| `q₁I*` | `>.061736` | `.06179964` |
| `q₂I*+Sd₁c₂₁` | `>.061736` | `.06173623` (**margin 2.3·10⁻⁷**) |
| `α+κ` vs `I*+10⁻⁷` | | `.1979>.1977501` |
| `α−κ` | `<−.061734` | `−.0621` |
| `D(.525)` | `<.136713` | `.13671257` |
| `D_τ(.525)` | `>.136712` | `.13671252` |
| `.525ℓ` | `>.363` | `.36390227` |
| `.5−ρℓ` | `>.13609` | `.13609773` |
| `D_τ(.53)` | `≫` `.133` needed | `.13351447` |
| CORREL exceptions | `≪L^−.133` | `L^−.13329` (σ=.27), `L^−.22529` (σ=.362) |
| rank deletion | `O(L^−.135)` | `L^−.13581` |

All the claimed inequalities hold. The binding margins are row 2 (`2.3·10⁻⁷`) and `δ` vs `.061733` (`8.6·10⁻⁷`).

### 2.7 §5 under its inputs' own hypotheses — correct

* **CORREL §1 (A=B=1).**
  * Hypotheses hold: `S⊂[1,L]`, `P₀=(L¹⁹,X^{1/w²}]`, profile probability `L^{−D_τ(ρ)−(1−τ)}≥L^{−1}`.
  * I re-derived the profile probability from the reciprocal masses: `P₀` has `w−3log w`; `P₀∩M′` has `τw−log w`.
  * The K bands lie in M′ eventually, so `ω_{M′}(n_s)=⌊ρw⌋`.
  * The tail `ω(n_s)≤.5259w` uses `.0003w` small and `.0006w` large primes (the Q-prime included), with products
    `≤X^.51`. Correct.
* **Rank deletion.** I re-derived the bound
  `−D_τ(z)−zℓ−D_τ(ρ)+ρℓ+(1−τ)` from the f-test:
  * the b-list over the half-mass set `{(r/f)=1}`;
  * the n-list `L^{−D_τ(ρ)}` times `2^{ρw}` choices for f's M′ part;
  * non-M′ primes of f at harmonic cost `L^{1−τ+o(1)}`.

  It is minimized at `z=τ/2`.
* **Counting e.**
  * With the negative bit and full rank, the number of e is `2^{ω_{M′}(b)−ω(n_s)+1}≥2^{.004w}`. The parity hyperplane
    stays a hyperplane even if n has prime squares outside M′, because n is not a square (`n≡3 mod 4`).
  * Toy replay: 2,551 cases (b<3000, s<20, n squarefree) matched `2^{ω(b_odd)−rank}` under full rank and negative bit,
    with 0 mismatches. All 1,224 positive-bit cases had no e, as reciprocity predicts.
* **COVER §§2–3.**
  * Hypotheses hold: `M=[L²⁰,exp(L^{1−10⁻⁷})]`, `ρ≤2`, `γ=.363<ρℓ`, `s≤L²`, `α=σ<γ`, `p≡1 mod 4`.
  * The intervals fit: `8XL^{σ−γ}<XL^{−θ}` for both rows.
* **HARMONIC §§2–3 (row 2).**
  * The prerequisites hold: `ω(A_i)≤ω(n)≤.526w≤2w`, `n≤8XL`, `V=(XL^−.0002,2XL^−.0002)` matches θ, and `e≥H₀`.
  * The pair count is `XL^{−.13+.362−.137}=XL^{.095}`, and each `(c,e)` gets `L^{o(1)}` pairs. Correct.
* **Deletion interface.** Every §5 deletion is a set of b defined on all of V, not on arrivals, of μ-mass
  `≤O(L^{−.133})`. That is exactly what §1's deletion clause accepts.

## 3. Required fixes (all minor; none affects the conclusions)

1. **§1, statement.** Say explicitly that the result is uniform in `(B,Z,v)`, and that the deleted set is arbitrary (it
   may depend on p, B, Z, v) with any fixed implied constant. §5 uses both.
2. **§4, decomposition.** Write the one-line decomposition `∑_gW_g≤∑_tN_tL^{max(0,Δ(t)−α)+o(1)}` and define
   `N_t(b)=#{g∈Γ: F_g-profile at b is t, all quotas met}`. Note that the (3) and N_t exceptional sets are unions over
   `L^{α+o(1)}` pairs (g, profile). This is currently only implicit in "Let N_t count the g giving profile t".
3. **§4, margins.** State the thin margins, as HARMONIC §6 does:
   * row j=2 gives `.06173623` against `.061736` (`2.3·10⁻⁷`);
   * `δ=.0617321`, so the operative gap to the integral bound `.061734` is `≈1.9·10⁻⁶`;
   * tangent slacks are `≈10⁻⁷`.

   Any change to `q_j`, `a_j`, `d_j`, `I*` or κ requires rechecking.
4. **§5, notation.** HUB's `M′=[L²⁰,exp(L^τ)]` is COSINE's **M**, not COSINE's shortened `M′=[L²⁰,exp(L^.599)]`. Replace
   "As in COSINE §§3,5" by "as in COSINE §5's third step (t replaced by τ, `M′=M`), not §3's shortened columns".
5. **§5, the `G_*` replacement.** It is superfluous. `e|b<2X` already gives `F_e(c)≤X²²`, and HARMONIC §§2–3 use no
   other upper bound on the coefficient; `Z>G_*` appears only in HARMONIC §4, which is not used. Either drop it or say
   why it is needed.
6. **§5, the ω(n_s) tail.** Say explicitly that CORREL's K band primes are in M′ and that its Q-prime lies above
   `X^{1/w²}`, so it falls in the `.0006w` upper-range allowance.
7. **Notation.** Several symbols are overloaded:
   * t: profile versus launch prime;
   * m: block hits versus `4H−1`;
   * H: debt versus `H_a`;
   * q: prime versus `q_j`;
   * S, M, I, W, D.

   A three-line notation key would help reviewers and downstream users.
8. **Review line.** Record this review (and its sibling), and note that the inputs' own post-review edits were not
   re-audited.

## 4. Triage and scope remarks

* **T1 (for the orchestrator).** §5 row 1 gives `≥XL^−.13` distinct b with `H>4L^.47b` and second drop `>L^.09/2`.
  FRONTIER's "Sustain whole-debt decreases" line quotes TWO §§1–3 at `≥XL^−.2222` b with `H>4b` and
  `c∈(XL^−.01,2XL^−.01)`. HUB is at least as good on all three parameters, so after cross-review that FRONTIER quote
  could be replaced (or HUB added) at wave export. It is still NULL for STATUS: a partial descent, no ES content.
* **Labels.** "PROVED relative to …" is appropriate. §§1–4 are conditional on Dirichlet GRH and the inputs; §5 is
  additionally conditional on Hughes v1 internals as adapted in CORREL (unrefereed). Both are stated.
* **Falsifier screens.** F1–F4 are adequate. At an odd square p, every `t≡3 mod 4` has `(−p/t)=−1`, so there is no
  launch prime. All sampling is at fixed p.
* **Scope.** The note correctly states:
  * minima are per selected level;
  * pooling does not raise the weighted supply (the gain is on the deletion side only);
  * no distinct-c count beyond pairs;
  * HARMONIC §4's different-e collisions are not controlled.

  I agree with all of these. No overclaim found.

## 5. Coverage

**Checked:**
* §§0–5 line by line against MESH §§2–4, DENSE §4, COUNT §4 and CHARGE §3 (statement and conditions);
* the statements and hypotheses of COVER §§2–3, CORREL §§1,4,5 and HARMONIC §§2–3, and COSINE §§3,5 (6);
* all numerical constants, at 50 digits;
* toy replays: 7,226 lift identities, 300 pivot-class systems, 2,551 rank-nullity/reciprocity cases.

The scripts ran in an `mktemp -d` scratch (`/tmp/tmp.ZjunwhOOe4`) under `ulimit -v 4000000` and timeouts, with
runtime under 90 s each. They are not committed, per instructions.

**Not checked:**
* independent proofs of the inputs (GRH, Hughes, MESH's moment proof beyond the class modification, DENSE §4's
  translation argument beyond its hypotheses, CORREL/COVER proofs);
* the lock inequalities at toy sizes (they cannot hold there);
* interval-certified numerics;
* any asymptotic-scale simulation;
* priority, including the SMOOTH-lane overlap;
* MANY;
* downstream uses.
