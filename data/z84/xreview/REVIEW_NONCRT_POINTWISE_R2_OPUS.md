<code-review reviewer="anthropic/claude-opus-5-5" mode="smart" since="main">
A separate reviewer subagent was asked to review the changes in `git log main..`. Its request and review follow.

Request: review changes since main carefully (both form and substance) - analyze, critique, debate and challenge

Additionally (this augments, and must not weaken or replace, the baseline review above): Second independent hostile cross-lab Claude Opus audit of notes/z84/NONCRT_POINTWISE.md (including the R1 record, focus on Round 2 §§6–9, all proof steps) and scripts/z84_noncrt_pointwise_*. Try to break the marked Haar variance, all bad state bounds under (7), squarefree inverse-shift estimate (10), constant and parity, 7/6 recombined scope, exact Pascadi/KSWX ranges, Selberg constant and Fourier errors in U, and tilt tails/GRH scope in T2. Check F1–F4, internal-record/priority scope, and replay key checks (<=15 min total; ulimit -v 6000000; timeout <=840 uv run --offline --no-project python -B). Do not write/commit anything. Provide specific fixes and verdict.

Commit log:
commit 3cac041f4db0237c32fd5ce307be72035dab1393
Author: Petr Baudis <pasky@ucw.cz>
Date:   Sat Dec 5 01:36:11 2026 +0100

    Extend the six-sevenths tile with marked-period differencing and sharpen the prime mean

 data/z84/noncrt_pointwise/r2.txt   |   7 ++
 notes/z84/NONCRT_POINTWISE.md      | 136 ++++++++++++++++++++++++++++++++++---
 scripts/z84_noncrt_pointwise_r2.py | 129 +++++++++++++++++++++++++++++++++++
 3 files changed, 264 insertions(+), 8 deletions(-)

commit 876c8a882c4fe10a4b44c41779a722acdfdbd01f
Author: Petr Baudis <pasky@ucw.cz>
Date:   Sat Dec 5 01:05:35 2026 +0100

    Archive Opus R1 and clarify six-sevenths proof scope and export

 .../z84/xreview/REVIEW_NONCRT_POINTWISE_R1_OPUS.md | 80 ++++++++++++++++++++++
 notes/z84/NONCRT_POINTWISE.md                      | 25 ++++---
 2 files changed, 96 insertions(+), 9 deletions(-)

commit 05f96079330062a3d0c319597eaeb35661ed3e2d
Author: Petr Baudis <pasky@ucw.cz>
Date:   Sat Dec 5 00:54:19 2026 +0100

    Cap three word fibres and raise the almost-all R coefficient to six sevenths

 data/z84/noncrt_pointwise/cells.txt    |     7 +
 data/z84/noncrt_pointwise/checks.txt   |     6 +
 data/z84/noncrt_pointwise/high.txt     |     9 +
 data/z84/noncrt_pointwise/panel.txt    |    55 +
 data/z84/noncrt_pointwise/spike.txt    | 13557 +++++++++++++++++++++++++++++++
 notes/z84/NONCRT_POINTWISE.md          |   228 +
 scripts/z84_noncrt_pointwise_cells.py  |    48 +
 scripts/z84_noncrt_pointwise_checks.py |   147 +
 scripts/z84_noncrt_pointwise_high.py   |    80 +
 scripts/z84_noncrt_pointwise_panel.py  |   156 +
 scripts/z84_noncrt_pointwise_spike.py  |   109 +
 11 files changed, 14402 insertions(+)

Review:
**Verdict: approve R2 with minor fixes.** I attacked every step you listed and found no fatal gap in Theorems F, U, Q or T₂. The results hold relative to z80 and the named classical inputs. The changes needed are one label fix, one false sentence, and some scope and archiving work. I wrote and committed nothing.

**Branch scope.** The `lit_scout` deletions in `git diff main..` are not real: main gained those files after this branch split off. The branch only adds files under `notes/`, `scripts/`, `data/`, `data/z84/xreview`, and touches no master file, which is correct for a lane.

## Replay
All runs used `ulimit -v 6000000`, `timeout 840`, `uv run --offline --no-project python -B`; about 70 s in total.
- `r2` (0.6 s), `checks`, `cells`, `panel` and `high` (50 s) are byte-identical to the stored data.
- `spike` verifies all 13,555 witnesses in 13 s and reaches `18433/128` against `Mw < 72`.

## Substance: what I re-derived and found correct
**Theorem F geometry and constant.**
- The strip (9) sits just above W's boundary `u=(1+2x)/3`, in the residual region, and is disjoint from W and the corners.
- Planar area is `.01·(2/3)ξ`. Two orientations × twice planar area × `log(15/14)` gives the stated constant, and `1/937500` is exact.
- Each parity gets `C₂/2`: P's target `R=−a−b+4iab` is a unit mod `8ab`, and the Haar mass splits evenly.
- Chebyshev with variance O(L²) against a tiny but fixed mean coefficient still gives the `O_ε(L⁻²)` exception.

**Marked Haar variance.**
- The pair weight `φ(g)1[R≡R₁]` expands exactly into primitive characters.
- The dilation step holds: `R(za,zb)−zR(a,b)=4iab·z(z−1)≡0 mod d` for `d|8ab` and odd z. Every other test (`e|8ab`, the Möbius coprimality, `a+b` odd) is invariant under unit dilation, so nonprincipal χ have complete mean zero.
- Completion costs `T^{14}·P/(A/r)` against a saving of `X^{.069}`; this is fine for η<.001.
- The large-conductor part reduces exactly to z80 §4.1 Step 1's `B(j,k)` with partial pin h. z80 §5.3 already uses that step in central-triangle rectangles.
- Same-a pairs are power-small (`b≡b₁ mod a` gives mass about 1/A). Same-b pairs are impossible, since `a≡a₁ mod b` with `a<b` forces `a=a₁`.

**Bad states under (7).** All three cases hold.
- I re-checked the inclusions `(kK,j_g)|(kΔ/g,j_g)`, `(e,v)=1` and `P₂(n)≤16P₂(a′)P₂(j)`, including the 2-adic case `v₂(a′)=1` and the case j even.
- The savings κ/2, κ/6 and λ/4−κ/2 all exceed ξ, as does κ/6=6.7·10⁻⁵ against ξ=4·10⁻⁵. The script checks these at all vertices, which suffices because the constraints are linear.

**Inverse-shift estimate (10).**
- The mark r survives exactly once in the modulus. If `r|g`, then `g>X^κ`. If `r|a`, then `r|g`. If `r` lands in `(kK,n₀)` or in `P₂(n)`, the respective cutoff is exceeded.
- Pairs where both copies carry the same mark fall into the bad set `g>X^κ`.
- The q-van der Corput bookkeeping (diagonal `U²/J`, off-diagonal `U√v₀`) gives `√(Ur)+√U v₀^{1/4}`.
- The phase has two distinct simple poles (`s∤j`), so it is not an Artin–Schreier difference.
- `U/v₀ ≤ X^{.15+.0088−.22} < 1`.
- Splitting costs `√w ≤ X^{(κ+λ)/2}`, so the stated `X^{κ+λ}` is conservative.
- The margins .035 and .01475 both exceed κ+λ+ξ.

**Theorem U.**
- Local densities: `(r−1)/r²` on the hyperbola, `1/r` on the line.
- Complete sums: Kloosterman when both frequencies are nonzero, Ramanujan or a line sum otherwise. This gives (13).
- The level bound `D^{3/2}<X^{1−x}` gives θ<(2/3)(1−x).
- `G_H` is uniform in H: its Euler coefficient `g/(1−g)−1/r=O(r⁻²)` at both good and bad primes.
- **Stronger than stated:** the Haar density for fixed H is exactly `𝔖(H)/(4H)·∫db/b`, because `q/φ(q)` averaged over `q≡−1 (4H)` equals `𝔖(H)`. So the factor 2/θ holds pointwise in H, not only on average.
- The residual widths `(7x−1)/6` and `(1−3x)/2` integrate to area 1/7. I checked analytically that the charge is `log(8/7)−log(9/8)=log(64/63)`, and that `3/(1−x)≤2/u` throughout the residual.

**Proposition Q (`X^{7/6}`).**
- The Dirichlet lift, the treatment of the degenerate cases v=0 and vC=u, the `U^{1/2}` count of j values, and the exceptional-row cost `U^{3/2}` per (a,a′) all hold.
- Equal-a pairs cost `X^{2y−x}=X`.

**Theorem T₂.**
- Two-colour tilt: `P_Z=L^{−2(1−z)}`; removing the weight gives `L^{−2I(z)}` per sample.
- The Bonferroni moduli are at most `Z^{Kl+3}=p^{o(1)}`.
- Burgess applies on progression lengths `p^{.27−o(1)}`.
- The tails for `Z<r≤p^{.005}`, higher prime powers, and the deterministic part above `p^{.005}` are all handled.
- The exponent `2−4I(z)−2z log 2` is maximised at z=1/√2, giving `2√2−2`. GRH is not used.

**Pascadi and KSWX ranges.**
- KSWX Thm 2.4 (2.2a) with r=q gives `MK(M^{-1/4}+M^{-1/2}+K^{-1/2})`. This matches the in-tree excerpt and the note's mapping (M=M_k, K=U_b).
- The Pascadi arithmetic is consistent with the abstract (trivial bound / `N^{1/12}A^{1/3}` gives `N^{11/12}A^{1/6}`):
  - `A F^{23/12}H^{-1/3}`, with ratio `F^{1/4}` at equilateral;
  - `29/18` for Thm 1.1;
  - `H=F^{1/2}`, far outside `A≪N^{1/14}`.

**Screens and priority.** F1–F4 and the scoping are unchanged and correct, and no external priority is claimed.

## Required fixes
1. **§2.2 label upgrade (§0 label line, §2.2 header, §9 "Label audit").** The note moves CONDITIONAL on Dirichlet GRH to "PROVED rel. Lean-checked GRH".
   - Main's STATUS, FRONTIER and WAVES have not adopted LIT_SCOUT's relabel proposal.
   - AGENTS' label grammar allows "PROVED rel. *published* theorems"; Alpöge's result is unrefereed.
   - Under AGENTS §5, upgrades go through the export.
   - Revert to "CONDITIONAL on Dirichlet GRH (Lean-checked per LIT_SCOUT §2; relabel pending orchestrator adoption)".
2. **§7, false sentence.** "Even the old pointwise word bound times the integer first moment can beat 4/3" is wrong: `X^{1/3+o(1)}` words per N in the box times a first moment of X gives exactly `X^{4/3+o(1)}`. Replace "beat" with "already matches".
3. **Scope of Q.** It is proved for chart O only. Say "chart-O equilateral recombined budget" in the Scope line, the STATUS delta and the Export paragraph.
4. **Pascadi source.** The note says the v1 PDF was opened, but only the abstract is in-tree (`listing.tsv`). Archive an excerpt with Thm 1.1, Thm 1.2, Cor 4.8, Cor 4.10 and Thm 4.7, like the existing KSWX excerpt, or mark the theorem numbers "author-read, not archived".
5. **STATUS delta for C₂.** Write `C₂=6/7+log(15/14)/937500 (≈6/7+7.4·10⁻⁸)` so readers do not mistake the gain's size. The content worth recording is "6/7 is not the limit of the one-variable Weil method".
6. **T₂ statement.** State the prime class explicitly: large p∈𝔐 with p≡1 (4), as T requires for reciprocity.
7. **Form.**
   - After merge, the `main:` path prefixes in §§7 and 9 should become plain paths.
   - Change the Round-2 guide's "§7 checks the actual spectral theorems" to "audits the attempted substitutions".
   - Theorem F's label should name the rational-function Weil (Bombieri) bound and z80 §4.1 Step 1 explicitly, since the marked variance depends on them.

## Challenges (not blocking)
- **F is far from optimised.** Spreading the mark range to roughly `(y−2x, x)`, using the largest marked prime, and rebalancing κ, λ, ξ (e.g. κ≈6ξ, λ≈16ξ, so ξ up to about 6·10⁻⁴) with a wider x-range would plausibly multiply the gain 10–100×. It would still be ≪10⁻³.
- The `r2` script's `marked_haar` check tests the generic pair-moment identity, not the mark density or the dilation argument. The note's wording ("finite algebra only") is honest about this.
- Theorem F, the marked Haar variance and U are proved here and depend on z80's internal, unrefereed §4.1 Step 1 and the §3/§5.3 transfer. That should stay visible in any STATUS row.
</code-review>