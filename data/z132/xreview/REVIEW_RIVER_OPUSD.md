# Hostile cross-lab review of z132 RIVER at `c895ce792` (Opus, review D)

Object: `git show c895ce792:notes/z132/RIVER.md`, `scripts/z132_river.py`, diff `bdde0f460..c895ce792` (§0 Extension
line, H range, `a=.58` in §3, new §§5–6, six new checker lines). HUB dependency: `git show bdb26ccb5:notes/z132/HUB.md`.
Reviewer: Claude Opus (other lab than the Astra author). No changes to the note, script or masters.

**Verdict: ACCEPT-WITH-FIXES (minor; form, label and scope of the §6 ledger). I found no mathematical error in §§4–6 or
in the §2 bookkeeping, *relative to the cited inputs*.**
**No CLAIMED proof of ES**, and none is implied. **Triage:** NULL for STATUS (agree). Add a WAVES line. §6 is a
BARRIER-SCOPED / METHOD-CX item and deserves one FRONTIER §6 line (merge it with any existing fixed-profile ledger line
that has the same root cause). STATUS delta: none.

## 1. Coverage, exact

| item | how | result |
|---|---|---|
| `scripts/z132_river.py` at `c895ce792` | replayed in a fresh `mktemp -d`, `ulimit -v 2000000`, `timeout 90`, `uv run --offline --no-project python -B` | PASS, 0.67 s, exit 0 |
| checker soundness | read: 32-term `atanh` series, floor rounding, `+32/SCALE` and tail `≤2(1/3)^65/(65·8/9)` on `[1,2]`; `D(x,1)` is an upper bound and `D(x,0)` a lower bound; `c_lower` gives a bisection bracket plus a tangent lower bound | sound |
| §2 (4) margins, `E`, `Cℓ` | independent float recomputation | `E=.138272`, `Cℓ=.384456`, min gap `1.12e−7` (at j=20) > `1e−7`. Tight but certified rationally |
| §2 derivation of (4) | by hand, including blocks clipped at `t<a`: need `c_q(a)≤1+(1−q)D(t)`; true since `c_q(a)≤1+(1−q)D(a)≤1+(1−q)D(t)` for `t<a<1` | OK |
| §4 exponents | all checked by hand (§3 below) | OK |
| §5 exponents and HUB interface | all checked by hand (§4 below) | OK |
| §6 recurrences and numerics | by hand; float grid of `3f(u)−ℓu`, `D+f`, `D+2f` on `(0,1]` | OK, with margins larger than stated |
| HUB at `bdb26ccb5` §§1–4 | `git diff 907df058f bdb26ccb5` adds only the §0 "Separate result" line and §6. So §§1–4 are exactly what Opus reviews `9522ec61b` and `135921fe8` accepted (ACCEPT-WITH-FIXES, form only) | OK |

**Not checked:** the proofs of the §3 Forward and Inverse lemmas as adaptations of SIDESTEP §§1–3,7, INTERSECT (9),
REACH §2 (5), COVER §§1–2, MESH §§3–4 and CHARGE §3. I took them as stated inputs and checked only that each use matches
the stated hypotheses (σ range, `I≤3`, `≤100w` hits, `γ<aℓ`, scales in `[X,XL]`). Also not checked: the §2 adaptation
"MESH (7) with `max h`" for nonuniform fixed widths, which is plausible by summation by parts; the WIDE §10.1 extension
to `a_i` as low as `.15175`, which is generic as WIDE states it; GRH, Hughes, priority and any effective onset.

## 2. §1 statement and the H range fix

The bdde→c895 change `H≤16X L^.38` → `H<17X L^.38` is correct. DENSE's `m=4H−1∈(32ZX,64ZX]` gives `H≤16ZX+1/4`, so the
old bound was off by `1/4`. The order `b<z<c<d`, `H/c>4L^.13` and `c/z>L^.0003/2` all follow from the displayed ranges.
`d` can exceed H in §4 (`d<2X L^.49968`), and the note says so.

## 3. §4, line by line

* First Fixed transfer, `a=.56754`, I=0: `σ−R=.24996−D(a)>.138979>.13850`. Pairs ≥ `X L^{.000479}=Y L^{−.249521}`, so
  the stated `Y L^−.24954` holds. Spacing: `Y/(nL^{−γ})=L^{.00003}/4`.
* Inversion: some profile has `|E_t|≥Y L^{−.24956−Δ}`. Together with `|E_t|≤Y L^{−I+o(1)}` this gives `μ≥.00002−o(1)`.
  `2Δ≤I+o(1)` follows from `c_{1/2}(a)=7.6·10^−6>0` (float check), since `H_a(t)−1=D(t)−D(a)−D(t−a)≤D(t)/2−c` per block.
  `I≤.49912+o(1)`, consistent with `.49913`.
* Second Fixed transfer, `a=1`: exception exponent `I+μ+.00005=.24963+Δ>.24956+Δ`. Pairs/B′ is
  `L^{−.24961−Δ}≥L^{−.24962−Δ}`. `σ≤.943`. Spacing `L^{.00004}/4`.
* Inversion at d: `Δ_1=Σ(D(t)−D(t−1))≤I′`. `2Δ_1≤I′+1` holds because `1+2D(y)−D(1+y)>0` (minimum ≈ .42 at y=1.618).
  The Free exception, charged over all profiles, is `B′L^{μ−.49942}`. Margin `.00022+I−2Δ≥.00022−o(1)`: correct.
  `Δ_1≤2` is used for the COVER spacing charge. That is the only place it appears, so say so.
* Free spacing: `nL^{−γ}=4YL^{−.00047}`, ratio `L^{.00017}/4`, and `L^{.00007}` after `M≤L^{.0001}`. `σ_F≥.443`.

## 4. §5 (new), line by line, and the HUB interface

* HUB §1 at `B=B₀≤L^.0001`, `Z=L^.47`: `BZ≤L^.4701≤L^.472`. Count `X/(B₀L^.13)≥XL^{−.1301}`. `8XL^.47<H<17XL^.47` (as in
  §2 above). The second lift has `G=g`, `u=(H/g)b`, credit H and debt b, as HUB §2 proves. Correct.
* `a=.58`: `D(.58)=.104058<.10406` (tight but certified). `c_{1/2}(.58)=−.0111745>−.01118` (the minimiser is
  `y=(1+√(1+4a))/2≈1.4110`). Hence `Δ≤I/2+.01118` and `2Δ−I≤.02236`. Correct.
* First transfer: `σ=.636975`, saving `>.13089>.1301`, pairs/Y′ `≥L^{−.23421}`, spacing `L^{.00004}/4`. Then
  `μ=.2345+Δ−I≥.0002−o(1)`, `I≤.49096+o(1)`, `Δ≤.256665`. All stated bounds hold.
* Second transfer at `a=1`: saving `.2346+Δ>.2343+Δ`. Pairs/B′ is `L^{−.2344−Δ}`. B′ is at most `XL^{.4697}`, so
  `d<2XL^{.4697}<8XL^{.47}<H`. Correct.
* Free at `σ=ℓ−μ−.0076≥.451`: `.4924−μ−(.2344+Δ)=.0235−(2Δ−I)≥.00114`. Positive, but this is the thinnest margin in the
  note. It relies on the certified `c_{1/2}(.58)>−.01118`, which has only about 6·10^−6 to spare.
* Final spacing: `nL^{−γ}=4Y′L^{−.00739}`, ratio `L^{.00039}/4`, and `L^{.00009}` after `M≤L^.0003`. `z>Y′L^{−.007}=XL^{.228}>b`.
* Order `H>d>c>z>b`, `H/c>4L^.235`, `c/z>L^.007/2`: verified.
* HUB's label (PROVED rel. GRH, CHARGE and the DENSE/MESH/COUNT methods, no Hughes) is weaker than RIVER's own
  conditional stack, so §5's label "CONDITIONAL also on HUB §1" is correct and not overstated. The two HUB reviews'
  form fixes are still unapplied at `bdb26ccb5`. One of them asks HUB to state uniformity in `(B,Z,v)`, which §5's "any
  input class" uses. HUB §1 already says "uniformly", so this does not block.

## 5. §6 (new): the ledger bound

The recurrences check, given the rules as written:
* With reply `t=1+a`, the full prefix gives `Δ≥I−A` (since `D(1)=0`) and the empty prefix gives `Δ≥0`. Hence
  `β_i≥β_{i−1}+max(A_i,I_i)≥β_{i−1}+f(u_i)` by Jensen, and `μ_i≥β_{i−1}`. All rules are monotone in β and μ, so lower
  bounds suffice.
* For `m=2`, case `A₀>.09` (launch reply `t=1`, so `I₀=Δ₀=0` and `μ₀=β₀=A₀`): `3A₀>.27`. Case `A₀≤.09`: `D(u₀)≤A₀`
  gives `u₀>.60`, so `2β₀≥2D(1.6)=.304`. With `D+f≥D(u)+D(1+u)≥.24514` the total is `>.01`. The sum
  `μ₀+2β₀+D(u₁)+f(u₁)−.5` is correctly assembled from `δ₁≥μ₀+D(u₁)`, `δ₂≥β₀`, `δ_F≥β₁−.5`.
* For `m≥3`: the true minima on `(0,1]` are `3f−ℓu≥+.0019` (stated `>−.05`), `D+2f≥.3777` (stated `.36`) and
  `D+f≥.2451`. So the bound is `>.12`, not just `>.05`. The script's certificate `D(.619)+D(1.618)>.24` is a valid bound
  on the minimum, because the convex minimiser `(√5−1)/2` lies in `[.618,.619]` and D is monotone on each side of 1.
* Consistency with §2: for §2's own launch the reply `t=1+a` gives `I₀=.138261<.1385`, `Δ₀=0` and `μ₀=1.1·10^−5`. So the
  reply does not contradict §2's certified unweighted count, as it must not.

**Challenged and resolved:** do the rules omit options the prover actually uses? §4's first transfer uses *no input
profile* (an unweighted cost), and §4's Free step charges *all* profiles. Neither appears in §6's rules. I checked:
* Under the concentrated replies, the guaranteed unweighted cost is `≥β` (`=A₀` under `t=1`).
* All-profile charging needs `σ−R≥W≥μ`, and it does not propagate multiplicity, because outputs are counted per distinct
  input.

So both options are dominated, and the m=2 and m≥3 conclusions survive (the m=2 total becomes
`3β^{unw}+D(u₁)+f(u₁)−.5`). The note should say this (fix R3). Otherwise a reader cannot see that §6 covers the §4 route.

## 6. Required fixes (by location)

* **R1 (§0 Label, first-arrow clause).** "PROVED relative to DENSE, MESH …" should also cite WIDE §10.1 (the extension
  below `a=.5`, here down to `.15175`) and FLIP §3.1 as used in §2. Also flag the new nonuniform-width `max h`
  adaptation of MESH (7) as new and unreviewed.
* **R2 (§0 Extension and §5 opening).** §5 takes "any input class modulo `B₀≤L^.0001`", but the conclusion never says
  that b lies in it, or why. Either add "with `b≡v mod B₀`" to the Extension and to §5's display, or drop the class.
  Also note that HUB §§1–4 at `bdb26ccb5` are unchanged since `907df058f` (two Opus reviews, form fixes pending).
* **R3 (§6, after the rule list).** Add one sentence: unprofiled inputs and all-profile charging are dominated under the
  replies used (unweighted cost `≥β`, with no multiplicity carried), so the §4 route is covered.
* **R4 (§6 scope).** Say explicitly that `m≤1` is **not** obstructed by this ledger: `m=0` is the known Free second drop,
  and `m=1` gives a negative lower bound. Also state that the rules exclude intermediate Free or pooled-coefficient
  transfers, and Free with `a<1`. This stops "cannot iterate" being read as broader than it is.
* **R5 (§6 numerics, optional).** The stated slacks `−.05`, `.36` and `.05` are loose (true values `+.0019`, `.3777` and
  `>.12`). Harmless, but the tightness can be quoted.
* **R6 (§4).** Say where `Δ_1≤2` is used (the COVER spacing charge at d).
* **R7 (§0 Result).** Mention §6's scoped ledger bound in one clause. Update `Review:` after the reviews.

No master-file correction is needed: nothing in the masters quotes RIVER yet.
