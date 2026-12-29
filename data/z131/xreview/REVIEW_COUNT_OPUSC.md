# REVIEW_COUNT_OPUSC — hostile cross-lab review of COUNT §4 at `bf8094408`

Reviewer: Claude Opus (side agent z131-rcountc). Author: Astra. Object: `notes/z131/COUNT.md` at `bf8094408`. The
diff `e3bf33684..bf8094408` touches only that note (+39/−1: the new §4, the second §0 Result clause and the §4 input line
in the Label). There are no scripts or data in the diff. §§1–3 (the baseline) were reviewed separately. Here I checked
them only where §4 reuses them.

**Verdict: ACCEPT-WITH-FIXES.** The fixes concern form and scope. I found no mathematical error in §4. Every numerical
inequality replays with positive margin. The interfaces with DENSE §4 and FLIP §3.1 hold, but two small extensions of
FLIP §3.1's stated variant are argued only inline in COUNT §4 and must be shown in the Label (F1, F2). Triage NULL
(partial descent input) and STATUS delta none are correct. There is no CLAIMED proof of ES or of any ES family.

## 1. What §4 claims

With three bands of relative lengths `d=(.5436,.3574,.099)` and profile parameters `a=(.50,.67,.87)` in both the DENSE §4
arrival notion and its weight W, for any class `b≡c mod B` with `BZ≤L^.414`:

* (8a) `ν(A)≥L^−.10633`.
* (8b) `μ(E)≤L^−.16 ⇒ ν(E)≪L^−.10634`.
* (9) After any deletion of ν-mass `O(L^−.10634)`, some profile `v>.575` keeps unweighted mass `≥L^{−.16+.5D(v)}`.

The key new idea is that the maximum in FLIP's Δ is over **prefixes** from the small-prime end. A prefix ending in band k
therefore contains all earlier bands in full, and their blocks give a fixed negative correction `−S∑_{j<k} d_j c_{kj}`.
This holds because the slope used for a band is smaller than that band's own optimal slope. The weight `q_k` on β in the
convex combination (7) may then depend on k, because k is a function of the F-profile t alone.

## 2. Line-by-line check of the deductions

1. **Identity.** `H_a(t)−1−(1−q)D(t)=qD(t)−D(a)−D(t−a)`. I re-derived it by hand from `t log t=D(t)−1+t` and
   `a log a+(t−a)log(t−a)=D(a)+D(t−a)−2+t`. Correct.
2. **Concavity and tangent.** The second derivative is `q/t−1/(t−a)<0` on `t>a` for `q<1`, so the function is strictly
   concave. "Thus the tangent suffices" needs the two-sided sign information, not just `|f′|<.00003`: concavity plus a sign
   change within ±.0001 bounds the maximum by `f(t₀)+.00003·.0001`. All of this was stated, so the step is OK.
   * At `t→a⁺` the value tends to `qD(a)−D(a)−1<0`.
   * At `t→∞` it tends to −∞.
3. **Prefix bound.** A prefix ending in band k gives
   `Δ≤∑_{i≤s*}h_i[H−1]≤(1−q_k)∑_{i≤s*}h_iD(t_i)−S∑_{j<k}d_jc_{kj}≤(1−q_k)I(t)−S∑_{j<k}d_jc_{kj}`. The last step uses
   `D≥0` on the omitted blocks. The rows `c_{kk}=0` cover the partial last band. The empty prefix (Δ=0) is handled by
   k=1. A prefix ending exactly at a band boundary can be classified either way. Rounding (`z_i=max(a_j,t_i)`,
   `|z_i−t_i|≤1/(h_iw)`) costs o(1). Correct.
4. **Saving.** For `q∈[0,1]`, `max{β,D_S+I}≥qβ+(1−q)(D_S+I)`. With `β=.16−.5D(v)≥.16−.5D_S(v)−.5η` (using
   `D(v)=D_S(v)+η+v log S≤D_S(v)+η`) and `(1−1.5q_k)D_S≥0`, the saving is
   `≥.16q_k−.5q_kη+S∑_{j<k}d_jc_{kj}`. The note's `S(.16q_k+…)−.5q_kη` is weaker by `.16q_kη`, so it is valid. This
   step is also valid for negative β, i.e. huge D(v). The condition `1−1.5q_1=.00277>0` is tight but true.
5. **Low-v cost.** `Δ≤I+o(1)` holds since `H_a−1=D(t)−D(a)−D(t−a)≤D(t)`. Hence the ν-cost of profile v is at most
   `L^{−D_S(v)+ε+o(1)}`, and D is decreasing on [0,1]. Correct.
6. **Contradiction for (9).** The ν-mass is `≥L^{−.106327−o(1)}`. Every slice with `v>.575` costs
   `≪L^{−.106345+o(1)}`, there are `≤100w+1` slices, and the deletions plus the tail and FLIP exceptional sets (W-cost
   `O(L^{−1})` and `L^{−47}` by Cauchy–Schwarz with the `L^6` second moment) are smaller. So the contradiction holds for
   large p.
   * **Asymptotic only:** the margin is `L^{.00001}`.
   * **Implicit:** v is also bounded above (`D(v)≲.10636`, so `v<~1.5`). This is not stated and not needed.
7. **(8b).** Since `β=.16≥.16−.5D(v)`, (8b) follows from the same row bounds.

## 3. Independent numeric replay

I used plain float Python (`uv run --offline --no-project python`, single process, under 1 s, in a `mktemp -d` scratch
directory). Each maximum is a Newton root of f′ started at the listed point.

| check | value | note's claim |
|---|---|---|
| ∑d | 1.0000 | widths sum to S |
| `S∑d_ja_j log2` (η=5e−6) | .4140757 | >.41405; also >.414, so a fixed ε<7.5e−5 exists for DENSE §4 |
| `D(a_j)` | .1534264, .0616800, .0088420 | |
| `η+S∑d_jD(a_j)` | .1063269 | <.106328 ✓ |
| max f, k=1 j=1 (q=.66482, a=.5) | −5.31e−6 at 2.177649 | ≤−3e−7 ✓ |
| k=2 j=1 | −.1170224 at 1.641632 | ≤−.1170223 ✓ (slack 4.0e−7) |
| k=2 j=2 | −1.84e−6 at 1.848402 | ✓ |
| k=3 j=1 | −.1502337 at 1.512003 | ≤−.1502333 ✓ (slack 7.4e−7) |
| k=3 j=2 | −.0561881 at 1.685175 | ≤−.0561873 ✓ |
| k=3 j=3 | −2.68e−6 at 1.888518 | ✓ |
| \|f′\| at the listed points | ≤2.41e−5 | <.00003 ✓; the sign is + at −1e−4 and − at +1e−4 in all six rows ✓ |
| parentheses rows 1, 2, 3 | .1063712, .1063684, .1063655 | >.106365 ✓ (row 3 by 5e−7) |
| `S·paren−.5q_kη`, minimum over rows | .1063649 | >.106362 ✓ |
| after ε=.00002 | .1063449 | >.10634 ✓ (slack 4.9e−6) |
| D(.575) | .1068035 | gives `L^−.1067` after ε+η ✓ |
| §3 (6) at 1.91444 | f=−2.66e−6, f′=−2.7e−6 | <−2e−6, \|·\|<4e−6 ✓; ± signs at 1.91434 and 1.91454 ✓ |

I did not replay the 40-term log-series certification. Float double precision has more than 10⁻¹² accuracy here, and the
smallest margin is 4×10⁻⁷. A strict certificate would want interval arithmetic, but the margin is 5 orders above
round-off.

## 4. Interfaces

* **DENSE §4 at `c86bc08d7`.** The hypotheses are:
  * `a_i∈[.5,1]` ✓
  * positive widths summing to `1−η` ✓
  * `0<η≤.01` ✓
  * `BZ≤L^{C log2−ε}`, which holds for `.414` with C computed including S ✓
  * W and the arrival notion both use the per-block counts ✓
  * `32ZX<m≤64ZX⇒H>4Zb` ✓

  Uniformity in B and Z is only implicit at `c86bc08d7`. It was made explicit later in DENSE `265005188` (on main, after
  the Opus C review `f490f314f`). That commit does not change (4).
* **FLIP §3.1 uniform F-only variant at `56f6ae5e3`.** The variant as stated has two limits:
  * **one fixed α** for all blocks;
  * **B≤L with B|b.**

  COUNT §4 needs per-block `a_j` and `B≤L^.414` in an arbitrary class `c mod B`. I checked both extensions against the
  FLIP proof.
  * **Per-block a_j.** The row-projection count uses `R_i=binom(m_i,⌊a_jh_iw⌋)≤L^{h_iH_{a_j}(t_i)+o(1)}` (entropy
    upper bound). It needs only a common count **within** a block. The summation by parts `∑d_i(e_i−h_i)≤qΔ` is
    insensitive to a_j. `∑e_i≤Cℓ` uses `binom≤2^{m_i}`. Correct.
  * **Class mod B with B≤L^.414.** All M-primes are `≥L²⁰>B`, so `r∤B`. The number of `z mod r` with
    `F(c+Bz)≡0` is `1+(−p/r)≤2` and with `r|c+Bz` it is 1. CRT then gives the same local masses. The errors are
    `O(QB/X)=p^{−.05+o(1)}` per residue for moduli `Q=p^{o(1)}`. The same holds for COUNT §2's profile rule (4), the
    tail deletion and the `L^{6+o(1)}` second moment, which were stated for `B≤L, B|b`. Correct.
  * **Tolerance.** `h_i≤.00001=ε/2` with `ε=.00002`, as FLIP requires ✓.

## 5. Form, scope and labels

* **The comparison with §1 is worst-case only.** The arrival sets are different (three-band weight, not .60 throughout).
  At the lower edge §1 is better: `L^−.101` for `v≤.61` (§1 (3)), against `L^{−.16+.5D(.575)}≈L^−.1066` from (9). The
  §4 title "lighter unweighted loss" is fair for the worst case.
* **Vacuity.** The `L^{.00001}` margins make §4 numerically vacuous at any realistic p, like the asymptotic onsets in
  DENSE and FLIP. It is not wrong.
* **Screens F1–F4.** They are unaffected: no new structure at squares, 131, 241, 4545 or the restricted primes.

## 6. Required fixes

* **F1 (§0 Label).** State that §4 uses FLIP §3.1's F-only variant **extended** to per-block parameters `a_j` and that
  COUNT §2's rules are extended to `BZ≤L^.414` in arbitrary classes mod B, both argued in §4's proof paragraph. At
  present the Label cites the variant as if it were used verbatim.
* **F2 (§4 statement).** Add a sentence noting that §2's counting rule, tail deletion and second moment, and the FLIP
  exceptional set, are used at `B≤L^.414` (not `B≤L`). The reason is that every prime factor of B lies below `L²⁰`.
  The proof paragraph says this tersely ("B is invertible at every M-prime"), but the §1/§2 statements still read
  "1≤B≤L".
* **F3 (§0 Result).** Say that the `X/(B L^.16)` count is for §4's three-band arrival notion, in any class mod B with
  `BZ≤L^.414`. Also say that it improves on §1 only in the worst case; near `v≈.6`, §1's `L^−.101` is stronger.
* **F4 (optional, §0 Label).** Re-pin DENSE §4 to the reviewed and clarified `265005188`, or note that its later edits
  do not affect (4).
* **F5 (optional, §4).** "Thus the tangent suffices" relies on the stated sign change within ±.0001. Spell out the
  bound `f(t₀)+.00003·.0001` once, as is done implicitly in §3.

## 7. Coverage and what was not checked

* **Checked:**
  * every line of §4 and its §0 additions;
  * all §4 numerics, plus §3 (6) and `D(.60)`, `D(.575)`;
  * the identity and concavity by hand;
  * the prefix/convex-combination logic, including the empty prefix, boundary prefixes, rounding and negative β;
  * the deletion bookkeeping for (9);
  * the DENSE §4 hypotheses;
  * the FLIP §3.1 proof steps needed for the per-block and AP-class extensions.
* **Not checked:**
  * the internals of DENSE §4's random-translation root count and its lock interface (reviewed in DENSE OPUSC);
  * the FLIP §3.1 moment proof beyond the steps listed;
  * COUNT §§1–3, except where reused;
  * the GRH inputs and their Lean report;
  * interval-arithmetic certification of the log values;
  * any toy simulation, which is not meaningful at `L^{10⁻⁵}` scales;
  * priority;
  * downstream uses of (9).
