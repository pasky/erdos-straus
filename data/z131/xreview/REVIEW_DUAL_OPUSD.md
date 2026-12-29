# REVIEW_DUAL_OPUSD — hostile cross-lab review of z131 DUAL §5 at `08b2b42d6`

Reviewer: Claude Opus (side agent z131-rduald). Author: Astra. Object: `git show 08b2b42d6:notes/z131/DUAL.md`.
`git diff 43e4c4382..08b2b42d6` touches only this note (+100/−5 lines). It has no scripts and no data. The new material
is §0 (Extension, Label, Scope, Triage, F1) and §5. §§1–4 were reviewed earlier, in `REVIEW_DUAL_OPUS.md` (`332c183b7`)
and `REVIEW_DUAL_OPUSB.md` (`ec9e87aa6`). I re-read them only where §5 uses them: the §1 "Use", (2) and (3).

I read these dependencies at their pins:
* DENSE §§1, 4 at `c86bc08d7`;
* COUNT §§1–3 at `e3bf33684`;
* FLIP §§2.2, 3.1 at `56f6ae5e3`, including the uniform F-only variant;
* CORREL §§1, 3–5 at `032665d07`, including (4b);
* COVER §§1–3 at `d0f247406`, plus the later diff to `34d59edc1`;
* CHARGE §3 at `a0563abc2` (DENSE's pin);
* TWIST §4 at `08b2b42d6`.

**Verdict: ACCEPT-WITH-FIXES.** All the fixes are about form, labels and pins. I found no mathematical gap in §5.
* Every exponent inequality in §§5.2–5.4 holds, and I replayed them (§3 below).
* The W conversions are consistent with the cited versions (§2.1).
* The class prescriptions follow from COVER §3.
* The third lock follows from CHARGE §3.

The result is a CLAIMED proof of nothing about ES and needs no escalation. It gives two consecutive locked
unrestricted-minimum drops by polylogarithmic factors, relative to GRH and the unrefereed CORREL/Hughes adaptation; the
final debt is still `p^{.05+o(1)}`. **Triage: NULL for STATUS (agree). STATUS delta none (agree).** A FRONTIER §7
sentence is warranted (fix R7).

## 1. What §5 claims, and the logical skeleton

For large hard p there are `≥XL^{−.30}` distinct b with three locked Type II minima `(1,H)→(H,b)→(bs,c)`, where
`H>4bL^{.58}` and `c∈(Y,2Y)` with `Y=XL^{−.35}`. For each `D₀≤L^{.0005}` there are `≥L^{.21}` values `s≤L^{.342}` with
`D₀|s`, and every class mod D₀ contains `≥L^{.0004}` values of c.

The skeleton:
1. **Supply.** DENSE §4 with `a_i≡.85`, `Z=L^{.58}` gives ν(A) ≥ `L^{−η−τD(.85)}`.
2. **Conversion.** A small-μ to small-ν rule, (8), at α=.85.
3. **Per-profile adaptivity.** On a b-profile v, choose the label profile ρ(v) so that two things hold:
   * the CORREL exceptional mass is `≤L^{−δ(v)}`, which by (8) is affordable at ν-cost `L^{−.012+}`;
   * the rank-bad weight from DUAL (2) saves `D(ρ)+.0138`, more than the label density `L^{−D(ρ)}`.
4. **Exit.** COVER gives short roots in prescribed classes, and CHARGE §3 locks the minimum.
5. **Count.** What remains after the deletions has ν above `L^{−.01195}`, so its μ-mass exceeds `L^{−.30}`.

The idea that makes §5 work is that (2) is profile-dependent. At b-profile v the saving `D_τ(v)+D_τ(u)+(v−u)ℓ` beats
the label cost `D(u)` exactly when `D(v)+(v−u)ℓ` is positive. Choosing `u≈v+(D(v)−.015)/ℓ` spends that slack. The
weight α=.85 keeps the surviving v near 1, where ρ can be large enough for COVER (`γ<ρℓ`) to place roots at
`Y=XL^{−.35}`. The design is sound.

## 2. Line-by-line checks

### 2.1 W conversion against the cited versions (the point the director asked about)
* **Same W object.** DENSE §4 uses the counts `⌊a_i h_i w⌋` "both in the definition of arrival and in W", with arbitrary
  fixed widths summing to `1−η`, on the same M and with the same block convention. DUAL §1's W at α=.85 is the same
  object, provided DUAL's partition is DENSE §4's partition. §5.2 uses one fixed partition with `h_i≤.00001`
  throughout. ✔
* **FLIP §3.1 uniform variant** (`56f6ae5e3`). Its hypotheses are α∈[.5,1], widths `≤ε/2`, `η≤.01`, `B≤L`. Its
  conclusion is `W≤L^{Δ_F+ε}` off normalized mass `O(L^{−A₀})` of all b. §5.2 takes ε=.00002, so the widths must be
  `≤.00001`. That is exactly the bound DUAL imposes. ✔
* **The same partition also serves (2).** (2) needs FLIP at ε=.001, i.e. widths `≤.0005`. ✔
* **Prefix maximum.** We need `max_s ∑_{i≤s}h_i[H−1] ≤ .96 I`, which follows from `D≥0`. ✔
* **Arrival lower bound.** DENSE (4) has `E=η+∑h_iD(a_i)=η+τD(.85)=.0118639` (at η=5·10⁻⁶), which is `<.01188`. ✔
* **COUNT §2 (4)** is the unweighted joint (v,t) bound. It does not depend on α, and variable widths change nothing in
  its proof. ✔ Its tails and the second moment `L^{6+o(1)}` (`∏(1+6/r)`) do not depend on α either. ✔
* **Entropy inequality.** `H(t,.85)−1≤.96D(t)`. By the §2 identity, the left side minus `.96D(t)` equals
  `.04[D(t)−25(D(t−.85)+D(.85))]`. That function is strictly concave, since `1/t<25/(t−.85)`. Checks:
  * f′(1.875)=.011293 and f′(1.876)=−.012552;
  * f(1.875)=−.000580;
  * so the maximum is `≤−.00057+.012·.001<0`.
  * A grid on [a,100] at a=.85, .8499 and .849 gives max(H−1−.96D) = −2.31e−5, −4.19e−5 and −2.11e−4. Rounding a down
    only helps. ✔
* **Saving in (8).** `max{β,D_τ+I}−.96I ≥ max{D_τ, .04β+.96D_τ}`, from the second entry and the (.04,.96) convex
  combination. ✔ The constant .00003 covers ε=.00002, η and o(1). ✔

### 2.2 Budget (§5.2)
* **The discard D(v)>.012** costs `O(w)·L^{.00003−.012}=L^{−.01197+o(1)}`. ✔
* **δ(v)=.30−24D(v)** gives `.04δ+.96D=.012` exactly. So a deletion of μ-mass `≤L^{−δ(v)}` on profile v costs
  `≪L^{−.01197}`. ✔
* **Any μ-mass `≤L^{−.30}`** has saving ≥.012 on every profile, so ν `≪L^{−.01195}`. ✔
* **Range of v.** D(.849)=.012022 and D(1.16)=.012167, so `D(v)≤.012` forces `.849<v<1.16`. ✔
* **Slack for Z.** `.85τℓ=.589172>.589`, so Z=L^{.58} has fixed slack ε≈.009 in DENSE's `BZ≤L^{C log2−ε}`. ✔

### 2.3 Exponents (§5.3)
| claim | check |
|---|---|
| `.849ℓ+D(.849)>.845ℓ+.014` | .600504 > .599709 ✔. Monotonicity: the derivative `ℓ+log v` is positive for v>1/2 ✔ |
| `.84≤ρ≤1` | the minimum on the grid is ρ=.844 ✔ |
| `0<σ<.342` | σ ranges over [.2330, .3411] ✔ |
| (9a) `D(v)+(v−ρ)ℓ≥.015` | holds by the round-down and the min. Equality is possible (grid margin 0), and ≥ is all that is needed ✔ |
| (9b) `σ−D(ρ)>δ+.0015` | D(.84)=.013543<.014. `25(1−e^{−ℓ/25})=.683626` and `ℓ−ℓ²/50=.683538>.68336` ✔. Grid margin .0131 ✔ |

### 2.4 Labels, rank and roots (§5.4)
* **CORREL profile theorem with A=B=1.**
  * S₀ ⊂ [1,L] ✔.
  * M ⊂ P₀=(L^{19},X^{1/w²}] ✔, and the bands lie inside M eventually ✔.
  * The F that asks for "⌊ρw⌋−K primes in P₀∩M, nothing outside M" depends only on p ✔.
  * μ=L^{−D_τ(ρ)+o(1)} ≥ L^{−1} ✔.
  * `D_τ(ρ)=D(ρ)−η−ρlog(1−η)≤D(ρ)+.00001` ✔.
  * The exceptional fraction is `1/(Mμ)`. With `M₀≍L^σ/D₀`, summing over D₀ gives `L^{−σ+D(ρ)+.00105}≤L^{−δ(v)}`,
    with a .00045 margin from (9b) ✔.
  * Applying CORREL once per ρ on all b and then restricting to the profiles v with ρ(v)=ρ is legitimate, because there
    are finitely many ρ ✔.
* **Exponent one.** The deletion of `r²|n` (r∈M, s≤L) has μ `O(L^{−19})` and ν `O(L^{−6})` by Cauchy–Schwarz ✔. Hence
  ω_M(n)=⌊ρw⌋, all with exponent one, as COVER §2 requires ✔.
* **Rank.** I re-derived (2) by hand: the b-list `(τw/2)^k/k!`, then `(2τw)^m/m!` after convolving over f, then the F
  blocks, and the no-hit factor L^{−3τ}. This gives `−D_τ(v)−vℓ`, `−D_τ(u)+uℓ`, `−I` ✔. (2) is valid at α=.85 because
  (3) only uses `H(t,a)−1≤D(t)`, which holds for every a ✔.
  * At `u=⌊ρw⌋/w≤ρ≤1`, `D(u)≥D(ρ)` and `(v−u)ℓ≥(v−ρ)ℓ`. So the saving is `≥D(ρ)+.015−.0011−3η=D(ρ)+.013885` ✔.
  * Weighted Markov over s∈S₀ gives L^{−.0137}. The union over D₀ gives L^{−.0132}, and over the O(w) values of v it
    gives L^{−.0132+o(1)} ✔.
  * Survivors keep `≥M₀L^{−D(ρ)−.0001}≥L^{.21}` labels. The minimum margin is .0096, at v≈.849 ✔.
* **Sign algebra.** §1 Use gives a squarefree g supported on the M-primes of b with −4pg a unit square mod n, using
  p≡1 mod 4 and Hensel ✔.
* **COVER.**
  * Conditions: γ=ρℓ−.001<ρℓ, ρ≤2, C=19, K=2≥1+σ, s≤L^σ with σ<γ ✔.
  * (D₀,n)=1 because D₀|s ✔.
  * Interval length: `D₀nL^{−γ}<8XL^{.0005+σ−γ}=8YL^{−.0005}`, which is below the length Y of (Y,2Y) ⊂ (1,b) ✔.
  * There are ⌊L^{.0005}/8⌋ ≥ L^{.0004} disjoint subintervals, each holding a c, so the c are distinct ✔.
  * The class argument: write c=v+Dz and use the affine map with unit D⁻¹. This needs the inverse multipliers. At
    `d0f247406` they are asserted in one sentence of §3 ("include the inverses … identical proof"). The later COVER
    `34d59edc1` states them in §2 (fix R3).
* **Third lift.** `x n=bs(p+dc²)`, so x=bsV, `(u,x/g)=d(c,V)=d`, and (c,V)=1 since c<p ✔. k≡3 mod 4 and 0<k<p ✔.
  * CHARGE §3 at `a0563abc2`: R=gu², U=dc, D=d, W=c>1 ✔. The two left sides of (2) are `≤p^{.2}` and `≤p^{.7+o(1)}`
    against k≥p^{.95−o(1)} ✔.
  * Credit bs, minimum debt c, drop factor b/c>L^{.35}/2 ✔. H/b>4Z ✔.
* **Totals.** The deletions are about 3·L^{−.01197+o(1)} + L^{−.0132+o(1)}, which is `≤L^{−.01194}`. This is below
  ν(A) ≥ L^{−.01188}. If the remaining set had μ-mass `≤L^{−.30}` its ν would be ≪L^{−.01195}, a contradiction. So more
  than XL^{−.30} distinct b remain ✔.
  * The exponent margin is ≈1·10⁻⁴ (.011864 against .01194/.01195). It is valid asymptotically, but the onset is
    astronomically large (fix R5).
* **Limit / TWIST.** TWIST §4 has log M′₁=O(w^{.8}(log w)⁴)=o(w). So M′₁ ≤ L^{.0005} as a D₀, and c∈(Y,2Y)=(X′₁,2X′₁)
  in a stage class is supplied ✔. The later HEIR tests are correctly not claimed.

### 2.5 Stress points I tried, and why each one fails
* **Profile dependence of ρ makes CORREL's F depend on b.** No: there are finitely many ρ, each applied to all b first.
* **(2) used at α≠.60.** Valid, as shown in §2.1.
* **The rounding of a_i breaks the .96 inequality.** No. Rounding down decreases H for t<2a and increases it by o(1)
  otherwise. Uniform continuity on t ≤ 100 holds, and FLIP allows the unrounded entropy at max(t_i,α).
* **D₀ classes not coprime to D₀.** These are allowed, and nothing requires (c,D₀)=1.
* **Columns versus g-support.** COVER needs g supported on the M-primes of b, and the §1 columns are exactly those ✔.
* **The selection bias of the arrivals.** It is handled pessimistically: everything is deletion from A, measured in ν
  or μ over all b.

## 3. Replays (scratch `mktemp -d`, uv, `ulimit -v 2000000`, `timeout 90`, one process, each run under 10 s)
* **num.py** (double precision): every decimal in §§5.2–5.4, as quoted above.
  * A sweep of 200001 points over v∈[.8,1.3] restricted to D(v)≤.012, checking the round-down ρ, σ, γ, (9a), (9b),
    L^{.21} and δ≥.012.
  * Minimum margins: ρ−.84 = .004; .342−σ = .00085; (9a) 0; (9b) .0131; L^{.21} .0096; δ−.012 = 2·10⁻⁶ (at
    v=.84914).
* **toy.py**: the third-lift algebra on 40 Mordell-class primes in [10⁶, 2·10⁶] with random b<400 and s<8.
  * In 1016 cases some squarefree g|b had −4pg square at every prime of n. In all of them (n/p)=−1 (0 sign failures).
  * In every case, with the least root c: n | p+4gu², x=bsV, n | p+dc², g | x, (u,x/g)=d, (c,V)=1 and k≡3 mod 4.
  * The only failure was 0<k<p (787 cases), which is a size condition that the asymptotic `gu²≤p^{.2}` supplies.
  * The lock itself was not toy-tested, since CHARGE (2) needs p large.

## 4. Required fixes, by location
* **R1 (§0 Extension sentence).** It states an unconditional-sounding "at every sufficiently large hard prime". In the same
  sentence add "relative to GRH and CORREL's unrefereed adaptation of Hughes (Label)". Also add the count `XL^{−.30}`
  distinct b, so that the line cannot be quoted without its conditions.
* **R2 (Label).**
  * Pin CHARGE §3 (`a0563abc2`, DENSE's pin) and TWIST (Limit paragraph).
  * Say that §5 also uses DUAL (2) and (3) at α=.85 with the §5.2 partition. That is the α-uniformity asserted in §1.
  * List the internal reviews of the inputs at their pins:
    * DENSE §4 (`REVIEW_DENSE_OPUSC`);
    * COUNT (two reviews at `e3bf33684`);
    * CORREL (at `7cd06b59e`, plus OPUSF for (4b));
    * COVER (two reviews at `d0f247406`);
    * FLIP.
* **R3 (§5.4, COVER).** Cite the inverse-multiplier sentence of COVER §3 explicitly, or re-pin to `34d59edc1`, where
  §2 states `j=±D^{±1}`. Add the one line `c=v+D₀z` for the class reduction.
* **R4 (§5.2, tangent).** Write the identity `H−1−.96D=.04[D(t)−25(D(t−.85)+D(.85))]`. Say that the maximum of this
  concave function lies in (1.875, 1.876), bounded by `−.00057+.012·.001<0`. "Apply the tangent at 1.875" alone reads
  wrongly because the slope there is positive.
* **R5 (Scope).** State that the budget margin is about 10⁻⁴ of a power of L (ν(A) ≥ L^{−.011864} against deletions
  L^{−.01194}), so the onset is far beyond any computation. Also state that the combined gain of the two drops is only
  about `.93 log L` against a debt of `p^{.05}`.
* **R6 (§5.1 wording).** "(third levels may vary)" should read "the third level depends on (s,c)". Note that the s-set
  depends on b and D₀.
* **R7 (Triage).** Keep NULL for STATUS. Propose a FRONTIER §7 sentence: two consecutive locked unrestricted-minimum
  drops (polylog factors, prescribed exit classes mod `L^{.0005}`) now hold at every large hard prime, relative to GRH
  and the Hughes adaptation. Iterating this needs a weighted supply at c, which is not available.

## 5. Coverage, and what was not checked
**Checked:**
* all of §5 and the §0 changes, line by line;
* the §1 Use, and (2) and (3) as used;
* the interfaces of DENSE §4, COUNT §§2–3, FLIP §3.1, CORREL §1/§5 (4b), COVER §§1–3 and CHARGE §3;
* every decimal, numerically;
* the toy algebra.

**Not checked:**
* CORREL §2 (the Hughes determinant adaptation) and §§3–4 beyond their statements;
* the internals of DENSE §4's random-translation proof;
* the proof of COVER §1;
* the internals of FLIP §3.1's moment;
* the GRH estimates;
* priority.

No asymptotic replay is possible (w=log log p).
