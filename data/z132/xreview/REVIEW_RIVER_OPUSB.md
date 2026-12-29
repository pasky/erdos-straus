# Hostile cross-lab review B of z132 RIVER (Opus, of Astra work)

Target: `notes/z132/RIVER.md` and `scripts/z132_river.py` at `bdde0f460` (diff `471e59584..bdde0f460`, only these two files;
no master-file edits in the diff). z131 sources read at `471e59584`.

**Verdict: ACCEPT-WITH-FIXES (minor; form and uniformity statements).** Label CONDITIONAL is right, and so is triage NULL /
STATUS delta none. I found no error in the arithmetic, the finite certificate or the deductions *relative to* the cited
stack. No CLAIMED proof of ES, no major flaw.

## 1. What I checked, and how

**Finite checker (§2, (4)).** I read `z132_river.py` line by line and replayed it in a scratch `mktemp -d` with
`uv run --offline --no-project python -B` under `ulimit -v 2000000`, 0.7 s. Output: PASS.
* `unit_log`: 32 odd terms of `2∑t^i/i`, each floored, so the partial sum is in `[s, s+32]/10^32`. The tail bound
  `2t^65/(65(1−t²))` with `t≤1/3` is `18/(8·65·3^65)`, which is correct. Reduction by powers of 2 takes min/max over
  `j·[lo2,hi2]`, so the rounding is outward.
* `D(x,upper)` is monotone in the log bound for `x>0`. E uses the upper bound (conservative), C uses the lower `log 2`.
* `c_lower`: `f(y)=D(a)+D(y)−qD(a+y)` is convex with `f′(y)=log y−q log(a+y)`, and `f′(1)<0` for `q>0`. So the global
  minimiser lies in `[1,256]`, and the code `require`s the sign bracket. After bisection, the tangent at the left endpoint
  `f(l)+(h−l)·f′_lower(l)` is a valid lower bound because `f′(l)<0`. `min(0,c[-1])` equals `l_j·min(0,c_{q_j}(a_j))`.
* **Independent replay** in 50-digit `Decimal` (my own code, not the script's routines):
  * `E=.1382720498…` and `Cℓ=.3844555…>.384`;
  * all 20 prefix gaps are positive, the smallest `1.1234·10^−7` at `j=20`, so the `>10^−7` claim holds with little
    room;
  * `D(.56754)=.11098035<.110981` and `c_{1/2}(.56754)=7.6406·10^−6>.000007`.
  * The threshold `a*` where `c_{1/2}(a*)=0` is `.5675484`, which gives the budget `.25−D(a*)=.139024`. This confirms
    "below .13902" and that WIDE's `.144` misses it.
* **Logic test of (4) independent of the q-duality.** I computed `max(β,I)−Δ−E` directly from the definitions `H_a` and
  `D`, with no use of the identity:
  * 200k random fine profiles (8 sub-blocks per band, including clipped `t<a`): minimum `+2.28·10^−4`;
  * the Pareto frontier (q-sweep of the per-band minimisers, all full-band prefixes): minimum `+2.25·10^−7`.

  So the q-relaxation is nearly tight and the design has essentially no slack, but it is correct. (Partial-band prefixes
  are covered by the `min(0,·)` term, which I checked by hand.)

**§2 deductions, by hand.**
* `H_a(t)−1=D(t)−D(a)−D(t−a)` holds.
* Clipped blocks (`t<a`) give `(1−q)D(t)+1 ≥ c_q(a)`, since `c_q(a)≤f(1)≤D(a)≤1` for `a≤.97825`. Non-prefix blocks
  contribute `(1−q)hD(t)≥0`. The empty prefix is covered by row 1.
* **Variable-width pivot claim.** Saving `=∑_k h_k d_{k+1} ≥ ∑h_k d_k − max h·d_1`, then summation by parts against the
  max-prefix Δ. This is correct, so MESH (7) holds with `max h`.
* Markov at `Δ+max h+300/n` gives exceptional mass `exp(−200w)` independent of n. The space count `(1+2^n)^{nN}`, `n!`
  pivots and padding `exp(2w+N)` are constants at fixed `N≈10^12, n=10^14`. The profile count `(101w)^N=L^{o(1)}`.
* DENSE §4 conditions: `BZ=L^.38≤L^{Cℓ−.003}` (`.38<.38146`), and `H∈(8XZ,16XZ]` follows from `m=4H−1∈(32ZX,64ZX]`.
* The contradiction step (mass of arrivals `≤L^−β` would give weight `<XL^{−E}`) is sound. Exceptional and high-hit sets
  cost `≤L^{−97}` via MESH's `L^6` second moment.

**§§3–4 ledger.** Replayed numerically at corner values of `(μ,Δ)` and by hand:
* The first Fixed step:
  * `σ=.643349`;
  * exception exponent `.138980>.13850`;
  * pairs `XL^{.000480}≥YL^{−.24954}` (`.00046`);
  * output fit `L^{.00003}`.
* (6):
  * `μ≥.00002−o(1)` (stated as `≥0`);
  * `I≤.49912`, `Δ≤.249565`;
  * exactness of `Δ≤I/2` via the per-block margin `.000007` against `O(log(hw)/hw)` rounding, with `hw≍w^.9→∞`;
    correct.
* The c-step:
  * `σ∈[.6932,.9428]⊂[.4,.96]`;
  * exception exponent `.24963+Δ` vs `.24956+Δ`;
  * `B′=XL^{.25+μ+.0001}≤XL`;
  * output factor `L^{.00004}`;
  * pairs `B′L^{−.24961−Δ}`.
* The d-step:
  * the `I′>3` discard costs `B′L^{−1}`;
  * Free `σ≥.44299`;
  * the exception margin is `.00022+I−2Δ`;
  * the final output fit is `L^{.00007}/4` at `M=L^{.0001}`, independent of μ.
* Auxiliary facts:
  * `D(v)+min(v,.9)ℓ≥.5`, with minimum exactly `.5` at `v=1/2`;
  * `2Δ_1≤I+1`, since `D(t)−2D(t−1)≤.5805` (maximum at `t=(3+√5)/2`);
  * `Δ_1≤I` holds.
* Further hand checks:
  * The `.07` loss would break both Fixed steps (`.13898−.07<.1385`; `.24963−.07<.24956`), as the note says.
  * The upper-subinterval hit is automatic in the last block (`w^.98+w^.9<2w^.98`).
  * SIDESTEP §5 window: `A≤m≤exp(L/exp(.5w^.98))`.
  * `x≍Bsu≤p^{.05+o(1)}`, `4su≤4L²`.
  * The omitted primes of `1+64ps²` are exactly what keeps the marks `t≡0` (`r≡1/(4s)`) and `t≡−ν` (`r≡1/(4u)`) off
    `F(r)=0`.
  * Integrality: `k=(p+4Gu²)/n` with `4F₀≡1`, `y²≡−4pe`.
  * Reciprocity: `(e/n)=1` for `n≡−1 mod e`, `n≡3 mod 4`.
  * Ordering: `b<z<c<d` and the ratios `H/c>4L^.13`, `c/z>L^.0003/2`.
  * Only b is a record low; this is stated correctly.

**Not checked.**
* No proof audit of:
  * SIDESTEP (4) / §7;
  * INTERSECT (9);
  * Hughes internals or GRH;
  * DENSE §4 beyond its interface;
  * MESH §3 Bonferroni;
  * REACH (5)'s non-medium truncation;
  * the COVER proof;
  * the CHARGE §3 lock (only the `p^{.7+o(1)}` sizes were checked).
* The Forward rule's adaptation of SIDESTEP to per-block exact counts, variable `a∈{.56754,1}`, Free `0≤v<.2` and scale
  `B∈[X,XL]` was checked at ledger and interface level (means `L^{−R(a)}`, `L^{−D(a)−2aℓ}`, diagonal `J²L^{−2ℓ}≤A`,
  separation into `α,ξ,γ`), not re-proved.
* No finite-p toy instances: the claims are asymptotic and numerically vacuous. No priority check.

## 2. Required fixes

1. **§0 Label (§2 PROVED clause).** The extension of DENSE §4 to `a_i<.5` (down to `.15175`, below WIDE's `.36`) is
   "the one in WIDE §10.1". It should therefore be listed with its pin. State as **new here and unreviewed**:
   * MESH §4 with variable widths, fixed `n=10^14` and band-dependent row counts;
   * the `max h` pivot replacement.

   The current "relative to DENSE, MESH and their §0 inputs" understates the dependence.
2. **§§3–4 uniformity.** Several parameters depend on p:
   * μ, Δ and I (the selected profile);
   * σ at the c- and d-steps;
   * the output scale `B′`.

   The Fixed/Free rules are stated "uniform for profiles", but uniformity of the `o(1)` terms in `σ∈[.4,.96]` and
   `B,B′∈[X,XL]` is not asserted. Either assert it explicitly, or round μ **up** to a fixed grid (say `10^−6`) so that
   only finitely many σ occur, as WIDE §12 does for r. I checked that rounding up is harmless:
   * exceptions improve;
   * the pair count `B′L^{−.24961−Δ}` and the final fit do not depend on μ;
   * the margin becomes `.00022−10^−6+I−2Δ`.
3. **(6) wording.** Write `μ≥.00002−o(1)` (which is what gives `I≤.49913`) and `2Δ≤I` (exact, as proved two lines
   below), or say explicitly which bound is used where. As written, `μ≥0` together with `2Δ≤I+o(1)` gives only
   `I≤.49916`.

## 3. Optional (non-blocking)

* **Notation collisions:**
  * H is both the debt and the entropy function `H_a`;
  * E is the entropy constant, the arbitrary set in (5) and `E_s`;
  * D is acknowledged.
* The certified margin `1.12·10^−7` is close to the asserted `10^−7`; state the actual minimum.
* "two-step test … tolerates arbitrary concentration" in the §0 Result: add "within one F-profile cell, at the rate (6)".

## 4. Debate and assessment

The new idea is genuine and correctly executed: carry the profile cost `I` at c into the next transfer's exception
budget, so that heavy multiplicity (`Δ` large) forces rarity (`I` large). This needs `2Δ≤I`, hence `a≥a*≈.5675`, hence
the β budget `.13902`. That budget explains the 20-band launch.

The construction has essentially zero slack (frontier margin `2·10^−7`; the c-step margins are `.00007`). This is
asymptotically fine but leaves no room for any unaccounted fixed-exponent loss in the conditional stack. A hidden fixed
loss as small as `10^−4` anywhere in SIDESTEP/INTERSECT at these parameters would break it, whereas WIDE could absorb
one.

Value for ES: as the note itself says, z is not re-enterable and there is no supply theorem from an arbitrary z.
Pointwise, conditional, numerically vacuous. Triage is **NULL** (WAVES line only), STATUS delta none; I agree. No
FRONTIER barrier change is warranted.
