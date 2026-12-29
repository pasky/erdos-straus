# Hostile cross-lab review — z131 DUAL §5 (at `08b2b42d6`)

Reviewer: Claude Opus (side agent z131-rdualc). Author: Astra.
Object: `git show 08b2b42d6:notes/z131/DUAL.md`. `git diff 43e4c4382..08b2b42d6` touches only this note: the new §5,
the §0 Extension/Label/Scope/Triage lines, the F1 screen, and one sentence at the end of §4. There are no scripts or data.
Note: the lane tree at `08b2b42d6` contains **only** `notes/z131/DUAL.md`, so the relative links to DENSE, COUNT, CORREL,
COVER and FLIP resolve only after integration. All inputs were read at the pinned commits.

**Verdict: ACCEPT-WITH-FIXES.** Every fix concerns form or precision. I found no mathematical gap in §5, treating the
CORREL determinant estimate as a black box. I also found none in the parts of §§1–4 that §5 uses, namely (2) and the "Use"
paragraph. Every numerical inequality in §5 replays with margin; the tightest is (9a), which is exact by construction.
**Triage: NULL** for STATUS, as the note proposes. It is a FRONTIER §7 quantitative update, superseding TWO's drop
factors 4 and L^.01/2 with 4L^.58 and L^.35/2. STATUS delta none: agreed. **No CLAIMED proof, no major flaw.**

## 1. Coverage

Read in full: DUAL at `08b2b42d6` (§§1–5). Inputs read in full at their pins: DENSE `c86bc08d7` (§4 line by line), COUNT
`e3bf33684`, CORREL `032665d07` (§2 determinant/major arcs as a **black box**, plus the §1 statement, §§3–5 interface and
the §5 tilt), COVER `d0f247406`. Read in part: FLIP `56f6ae5e3` §3.1 (the uniform F-only variant), CHARGE §3 (identical
at `a0563abc2` and `08b2b42d6`), TWIST §4 (for the Limit remark), TWO `1f084f40f` (for comparison and priority). I also
checked the verdict lines of the existing Opus reviews of DENSE §4, COUNT, COVER and CORREL; all are ACCEPT-WITH-FIXES with
form-only fixes.

Not checked: Hughes and CORREL §2; the FLIP §3.1 moment proof itself; BIT §2; the GRH prime-character inputs; HEIR; TWIST's
internal proof; DENSE §§1–3, which were reviewed before; and §§1–4 beyond §3's counting and §4's numerics. Nothing is
effective. The range M requires `L^η>20w²`, so `log p` is astronomically large when η≤5·10⁻⁶, and no numerical test of the
asymptotics is possible.

## 2. Line-by-line check of §5

**5.1 Statement.**
* The drop factors follow. `H=(m+1)/4>8ZX>4bL^.58` because `b<2X`, and `b/c>X/(2Y)=L^.35/2`.
* The quantifier order is consistent with the proof. The deletions are unions over every `D₀≤L^.0005` and over the
  finitely many ρ, so the surviving b serve all D₀ simultaneously.

**5.2 Launch and (8).**
* *DENSE §4 interface.* All `a_i=.85∈[.5,1]` and `C=.85τ`, so `Cℓ=.589172(1−η)>.58`. The slack is `ε≈.009`.
  `E=η+τD(.85)=.011864<.01188` (replayed). W and the arrival notion use the same counts `⌊.85h_iw⌋`, as DENSE §4 requires.
* *FLIP variant.* It needs `h_i≤ε/2`. That holds with `ε=.00002`, `h_i≤.00001`. For (2) inside §5 it holds with
  `ε=.001≤2·.0005`. It also needs `α∈[.5,1]`, `η≤.01` and `B=1≤L`. **All hold.**
* *COUNT (4) is α-independent.* **Correct.** Only b- and F-lists enter, with no-hit factor `L^{−2τ}`. The second moment
  `∏(1+6/r)` is also α-independent.
* *Entropy inequality.* `H(t,a)−1−.96D(t)=.04[D(t)−25(D(t−a)+D(a))]` (identity checked). The bracket is strictly concave
  (`1/t−25/(t−a)<0`). Replayed: `f′(1.875)=.011293`, `f′(1.876)=−.012552`, `f(1.875)=−.000580`. The grid maximum of f on
  `(.85,20.85]` is `−.000577`.
  * The phrase "apply the tangent at 1.875" is compressed. The sound argument is: the maximiser t* lies in
    `(1.875,1.876)`, so `f(t*)≤f(1.875)+.012·.001<0`. See fix F3.
  * The lower endpoint is trivial, since `H(a,a)−1=−1`.
* *Saving.* `max{β,D_τ+I}−.96I ≥ max{D_τ, .04β+.96D_τ}` (first entry alone, or the .04/.96 combination). **Correct.**
* *Choice of δ(v).* `.04δ(v)+.96D(v)=.012` exactly. So any per-profile deletion of μ-mass `≤L^{−δ(v)}` costs
  `L^{.00003−.012}=L^{−.01197}`, and β=.30 gives the same figure. **Correct.** The range of v with `D(v)≤.012` is
  `[.849135,1.158869]` (replayed), inside the stated `(.849,1.16)`.

**5.3 Exponents.**
* Replayed on a 10⁻⁶ grid of v in the retained range, with ρ rounded down to .001:
  * min ρ = .844 (so ρ≥.84 holds);
  * σ∈[.2330,.3411];
  * (9a) slack ≥0, exact by the rounding;
  * (9b) slack ≥.0131 beyond the claimed .0015.
* The hand proof of (9b) is valid:
  * `D(.84)=.013543<.014`;
  * `25(1−e^{−ℓ/25})=.683626≥ℓ−ℓ²/50=.683538>.68336`;
  * `.683538−.329693=.353845>.3535`;
  * `vℓ+D(v)` at .849 is `.600504>.845ℓ+.014=.599709`.

**5.4 Sign supply.**
* *CORREL profile theorem with A=B=1.*
  * `S₀⊂[1,L^σ]⊂[1,L]` and `μ=L^{−D_τ(ρ)+o(1)}≥L^{−1}`.
  * `P₀=(L^{19},X^{1/w²}]⊃M` eventually, and the bands lie inside M.
  * F asks for exactly `⌊ρw⌋−K` primes in `(P₀∩M)∖bands` and nothing on `P₀∖M`. So the independent probability is
    `∏_{M}(1−1/q)·e_j ≈ L^{−τ}·(τw)^j/j! = L^{−D_τ(ρ)+o(1)}`. **Correct.**
  * `D_τ(ρ)=D(ρ)−η−ρlog(1−η)≤D(ρ)+.00001`. **Correct.**
* *ρ depends on b, but F must not.* This is the key point: CORREL's F "may depend on p, not on b", while ρ=ρ(v(b)).
  The note handles it correctly ("on all b before restricting to v"): for each of finitely many ρ, CORREL is applied to
  all b, and the result is then intersected with profile v.
* *Union over D₀.* The cost is `Σ_{D₀}D₀L^{−σ+D(ρ)+.00005}≤L^{−σ+D(ρ)+.00105}<L^{−δ(v)−.00045}` by (9b). **Correct.**
* *Rank.* In (2) at `u=⌊ρw⌋/w`, the inequalities `D_τ(·)≥D(·)−η`, `D(u)≥D(ρ)` and `−(v−u)ℓ≤−(v−ρ)ℓ` give the exponent
  `≤−D(ρ)−.015+3η+.0011=−D(ρ)−.013885`, so `.0138` holds. Markov over S₀ gives `L^{−.0137}`, plus a negligible
  `L^{−2+D(ρ)+.0001}` from (2)'s additive term, which is unstated (fix F4). The union over D₀ gives `L^{−.0132}`.
  **Correct.**
* *Surviving signs.* `2M₀L^{−D(ρ)−.0001}−M₀L^{−D(ρ)−.0001}` remain. The minimum exponent `σ−.0005−D(ρ)−.0001=.2196>.21`
  (replayed). **Correct.**
* *Budget.*
  * The dominant deletions are `L^{−.01197+o(1)}`: the D(v)>.012 profiles, the CORREL exceptions, and the β=.30 rule.
  * Rank costs `L^{−.0132}`. r²|n costs `L^{−6}`. COVER costs `L^{−12}`.
  * The total `O(L^{−.01194})` is below `ν(A)≥L^{−.01188}`. A survivor set of μ≤L^{−.30} would have ν≪L^{−.01195}, so at
    least `XL^{−.30}` b survive. **Correct.** The margin is only `L^{−.00006}`, so the constants are tight but sound.
* *COVER.*
  * Parameters: γ=ρℓ−.001<ρℓ, s≤L^σ≤L², σ<γ, D₀≤L^K, and exponent one on M via the r²|n deletion.
  * `(D₀,n)=1` from D₀|s.
  * Interval: `D₀nL^{−γ}≤8XL^{.0005+σ−γ}=8YL^{−.0005}`, which fits in `(Y,2Y)⊂(1,b)`. Packing gives `L^{.0005}/8≥L^{.0004}`
    intervals.
  * The class prescription: CRT gives `c/(nD₀)≡[D₀⁻¹c₀]_n/n+const`. This is COVER's inverse-multiplier version.
    **Correct.**
* *Third lift and lock.* I re-derived the algebra:
  * `n|p+4gd²c²` because `gd=bs`;
  * `k≡3 mod 4`;
  * `x=gd(p+dc²)/n=bsV`;
  * `(u,x/g)=d(c,V)=d`, since `c,V<p`.
  * Replayed exactly on 241 random toys with `p∼10⁹` in the six classes, with g found by brute force. All identities held,
    including `(r/n)=1` for all `r|bs` and `(−p/n)=−(n/p)`.
  * CHARGE (2): `R=gu²≤p^{.2+o(1)}`, `x/k,W≤p^{.05+o(1)}`, so both left sides are `≤p^{.7+o(1)}<k`. **Correct.**

**(2) as used.**
* I re-derived the Stirling bookkeeping of §3. It gives `−D_τ(v)−D_τ(u)−(v−u)ℓ−Σh_iD(t_i)`.
* The (3) identity `H−1−D(t)=−D(t−a)−D(a)` holds for every a. So (2) is valid at α=.85, as claimed.
* The deletion binomial is in fact `≤L^{2·10⁻⁵+o(1)}`.
* §4 margin: `.5−.551ℓ−.0006−.0025−.0011=.1139>.11` (replayed).

## 3. Challenges and limits (no fix required unless noted)

1. **Weighted-to-unweighted conversion.**
   * The theorem counts distinct b only through the β=.30 rule. This is why the count is `XL^{−.30}` rather than TWO's
     `XL^{−.2222}`.
   * The DENSE §4 review (OPUSC §2) found that the W-mass concentrates on b whose F has about `(1+α)h_iw` primes per
     block. The tangent point 1.875≈1+.85 is exactly that tilt, so the .96 slope is close to optimal for this method.
2. **Where the method ends.**
   * The first-drop exponent is capped by `ατℓ<ℓ`.
   * The second-drop exponent is `γ−σ−.0005`. It is limited because σ must keep `σ−D(ρ)>δ(v)`. This is tightest near
     `v=e^{−ℓ/25}≈.973`, where `vℓ+25D(v)` is minimal.
   * The note gives no such limit statement. A one-line limit statement would help (fix F7).
3. **Significance.** The total log-gain over two steps is `≍log L`, while the debt stays `p^{.05+o(1)}`. §5.1 says this,
   but §0 does not; a §0 reader sees only the drop factors (fix F1).
4. **Limit remark (TWIST entry).** This is plausible but only a remark.
   * TWIST's `M′₁≤L^.0001` depends only on p, so take `D₀=M′₁`.
   * Coprimality then comes from `D₀|s`, not from avoiding the primes of n as in TWO §3.
   * The later HEIR stage conditions are not checked here. It should be labelled as an unproved remark (fix F7).
5. **Falsifiers.** The F1–F4 screens are appropriate. The scope correctly excludes compactness, minima over levels,
   cumulative credit and iteration. Nothing here is testable numerically (§1).

## 4. Required fixes (all form or precision)

* **F1 (§0).**
  * The Extension line should say "for at least `XL^{−.30}` auxiliary b, at jointly selected levels". It should add that
    the last minimum is still `p^{.05+o(1)}`, i.e. a log-gain `O(log log p)`.
  * The Result line describes only §§1–4; say so.
* **F2 (§0 Label).** Note that the pinned inputs carry internal Opus reviews, all ACCEPT-WITH-FIXES and form-only:
  DENSE §4 (`f490f314f`), COUNT (`71c12f81c`), COVER (`2708dcfcf`, `f7b6a218c`) and CORREL (`0d09c415b`). Note also that
  the links resolve only after integration.
* **F3 (§5.2).** Replace "Apply the tangent at 1.875" with the concavity/maximiser argument in §2 above (the same
  compression occurs in COUNT (6)).
* **F4 (§5.4).** In the Markov step, mention (2)'s additive `L^{−2}` term and its cost `L^{−2+D(ρ)+.0001}`.
* **F5 (§5.4, r²|n deletion).** Restrict to `r²≤8XL`. As written, "summing `1/r²+O(1/X)`" over all of M is not small,
  because `π(exp(L^τ))` can exceed X for moderate L; only `r≤√(8XL)` can occur.
* **F6 (§5.2–5.4 bookkeeping).** List every deletion with its ν-exponent:
  * D(v)>.012 at `L^{−.01197+o(1)}`;
  * CORREL at `L^{−.01197+o(1)}`;
  * rank at `L^{−.0132}`;
  * r² at `L^{−6}`;
  * COVER at `L^{−12}`;
  * the β=.30 rule.

  Also state that p is sufficiently large depending on η and the partition `(h_i)`.
* **F7 (Limit).**
  * Label the TWIST entry as a remark, with the quantifier `D₀=M′₁` (depending on p only).
  * Add one sentence on the method's limits (§3.2 above).
* **F8 (notation).** Several symbols are overloaded:
  * K is CORREL's band count and also COVER's K=2;
  * u is a profile in (2) and the lift variable in §5.4;
  * d is the divisor in §3 and the lift gcd;
  * k is the count vw in §3 and the level;
  * D is D(·), D_τ and D₀.

  Rename locally.
* **F9 (Review line).** Record this review.
