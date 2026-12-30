# Hostile review F (Opus 5.5) of z133 REFRESH, delta `67d0c31a3..8edb5a18b`: log-weight correction

Target: `notes/z133/REFRESH.md` at `8edb5a18b`, one commit, +12/−10 lines, note only (no scripts or data in the delta).
Context read: the full note at `8edb5a18b`, and reviews C (`5574e3c2f`, `REVIEW_REFRESH_OPUSC.md`) and D (`7e05e5aed`,
`REVIEW_REFRESH_OPUSD.md`), which flagged the missing PNT slope. Reviewer: Claude (Opus), cross-lab to the Astra author.

**Verdict: ACCEPT-WITH-FIXES.** The correction is right and sufficient for the defect C and D found. The slope is cancelled
exactly in the continuous model. All affected bounds in §§5–8 survive, with the constant 2 changed to 3. The conditional
deductions are unchanged in logic: they use only `1/w≪a≤3` (resp. `1/W`), never the form of a. Three fixes are required,
all of them form or heuristic bookkeeping (R1–R3). No CLAIMED proof, and no major flaw remains in the delta. ES stays open.
Triage NULL, STATUS delta none, label CONDITIONAL on open (W),(F) / (W′),(F′) / (E),(F′): all confirmed.

## 1. What changed, and heuristic versus conditional

* The weight was `a(b)=(b/Y)∏_{l|b}(l−2)/(l−1)`. It is now the tag weight `a=(b/Y)(log q/log Q)∏…`, with `Q=4Ys/P`. It is
  used in §5, (17), the §7 proof, §8.1, and in (E) and its consequences in §8.5.
* **Conditional status.** The theorems "(W),(F) ⇒ path" and "(W′),(F′) or (E),(F′) ⇒ path" are still proved relative to the
  open hypotheses. Their proofs use the weight only through
  * the bounds `1/w≪a≤3`;
  * one weight per edge, which is the same in `v_i` and `u_{i+1}`;
  * the weight being defined before c is seen (needed for (E));
  * `M_i=∑aR_q`.

  All four hold for the new a. The edge weight now depends on the whole tag rather than on b alone, but b determines q at
  fixed `(s,P)`, and the telescoping argument in §7 never needed a function of b alone.
* **Heuristic status.** What changes is the *content* of (F), (F′) and (E): these are now different hypotheses. The old ones
  failed the random-model screen (C, D). The new ones pass it at first order (§2 below). The note's wording, "calibration,
  **not** a proof of the new tests or their equivalence to the old ones", is accurate.
* No master file (`README`, `STATUS`, `WAVES`, `FRONTIER`, `paper/README`, `OPERATIONS`) at `8edb5a18b` quotes REFRESH, so
  no §5 consistency edits are owed.

## 2. Line-by-line checks (by hand, unless marked replayed)

* `q=(4bs−1)/P=Qx−1/P` with `x=b/Y`. Correct.
* The tag interval is exact: `Q<q≤2Q ⇔ Y+1/(4s)<b≤2Y+1/(4s) ⇔ b∈(Y,2Y]` for integral b. Correct.
* `1≤log q/log Q≤1+log2/log Q`. Correct.
* `a≤2(1+log2/log Q)≤3` eventually; in fact `a≤2+o(1)`. Lower bound: `∏_{3≤l≤L^{10}}(1−1/(l−1))≍1/log L^{10}≍1/w`
  (`1/W` in §8). Correct.
* `b/(4bs−1)=(1/4s)(1+O(1/(bs)))`, so the relative error is `O(1/Y)`. Correct.
* **Outgoing at z.** The probability that q is prime is `≍1/log q`. The c-count is `≍(Y/4)2^{ω(P)}(1+χ(q))/n`. The new a
  turns `(z/Y)(1/n)(1/log q)` into `1/(4Ys log Q)`, which is z-free at fixed tag. The cancellation is exact in the model.
* **Incoming at c.** `∑_q a·[Pq|c²+4pgt²]` has mean `(2^{ω(P)}/(4Ys))∑_q(1+χ(q))(log q/log Q)loc(b(q))`, which is
  independent of c. The added factor is c-independent, so the arrivals stay flat. *The note does not say this explicitly*
  (R2a).
* **Uncorrected bias.** Using `log q=log Q+log x`, the normalised profile is `1−(log x−𝔼log x)/log Q+O(log^{−2}Q)`, so the
  L² distance is `Var(log x)/log²Q`. Replayed: `Var(log x)=1−2(log2)²=0.039094`, `𝔼log x=2log2−1`. The note's display is
  correct.
* **"Would miss the budgets."**
  * §7: the bias sums to `≍(1/ε)/L≫L^{−1.05}`.
  * §8: `∑T^{1.05}·T^{−2}` diverges like `L^{.05}`.

  The note's claim is correct. It understates one point: in §8 the TV losses `≈.085/T` per scale themselves sum to `≍w→∞`
  (D), so the old §8 route could not close at all, not just its stated test. Worth one clause (R3).
* **(17), (18)** and the moment bounds are unchanged, up to `w^{O(1)}`/`W^{O(1)}` factors. Correct.
* **§7 proof.** The omitted pair mass is at most `9·w·M_i L^{.71}` unnormalised, which gives `Y_iL^{.71−3+o(1)}=L^{−2.29+o(1)}`.
  Correct.
* **§8.5 (E).** Rearranged, it gives `M_i−T^{−.6}∑aCR_q≥T^{−.01}M₀′−T^{−.6}∑aCμ_q`, and the subtracted term is at most
  `T^{.8log2−.6+o(1)}M₀′`. Replayed: `.8log2−.6=−.0455`, which is `o(T^{−.01})`. So the result is at least `½T^{−.01}M₀′`.
  Correct. The newly explicit justification (`M_i=∑aR_q` and the exponent comparison) is right.
* **Same-q pairs.** Each companion weight is at most 3, and the companion counts are bounded by the C terms:
  * receiver side: the h′ term, using the §8.3 uniqueness of `g,t,P` at fixed `(c,q)`;
  * sender side: the g′ term, with at most one edge per g′.

  So each side carries at most `3T^{.6}M_i`. Times `Y_i` this is `T^{−D+.61+o(1)}`, and `−D+.61=−2.064≤−2.06` (replayed).
  Summable against `T^{1.05}`. Correct.
* **(W′)⇒(E)** survives. Within one `(g,t,h,P)`, a varies with q by a factor of at most `3W`. So the lower bound
  `∑aR_q≥W^{−O(1)}M₀′=T^{−o(1)}M₀′` holds, as the note says ("using `M_i/M₀′≥T^{−o(1)}`"). Correct.
* **Constants** (replayed): `D=2.67436`, `D−.8log2=2.11984>2.119`.
* **Review C's Fix 3** (enlarge `k₁≤Z³`) is *not* needed. Companions `h′∈𝒥` satisfy `h′≤Z`, so `r_j≤Z` and
  `lcm≤Z³`, as the note says.

## 3. Residual first-order biases: hostile hunt, heuristic only

After the fix I looked for any other deterministic z-dependence at relative `≫L^{−1.03}` (§7) or `≫T^{−1.03}` (§8).

* **Small primes `l≤L^{10}` with `l|z`.** Compensated, provided the multipliers s are equidistributed over units mod l. This
  assumption is new on the list and missing from both C and D. For `l∤z` the outgoing avoidance depends on the class of
  `(4z)^{−1}` among the s.
  * In REFRESH, s is a product of about `3w` primes `>L^{100}` (resp. `T^{100}`). The bias decays like a product of
    per-prime character means, so it is heuristically negligible.
  * In a toy with *prime* s it is visible, at ±4% between z≡1 and z≡2 mod 3.

  To be listed (R2b).
* **Primes `l∈(L^{10},L^{10⁹})` (resp. `(T^{10},T^{100})`) dividing z.** The L² contribution is `≪∑l^{−3}`. Negligible.
* **`(c,t)=1`.** The z-dependence comes from primes `>T^{100}`, at relative `ω(z)T^{−100}`. Negligible.
* **The factor `1+(−pg/q)` and the forced `(n/p)=−1` (§8.6).** At fixed tag, reciprocity reduces this to `ε(P,g)·χ_p(4zs−1)`.
  This is a mean-zero *fluctuation* in z, not a slope. It belongs to the open content of (F)/(F′), and no Burgess-range
  control exists, since `Y≤p^{.05}`. Not a falsifier.
* **Root positions in the short initial segment `c≤n/(8s)`.** Since `c²≪4pgt²`, the values `N_z` all have the same size, so
  there is no size slope. Equidistribution is part of (W)/(F) and is not calibrated.
* **The mixture over tags with different `log Q`.** It gives the same z-free constant per tag. No slope.

Conclusion: no further first-order mismatch found. This is heuristic and does not cover second-order correlations between
u and v at one z. Positive correlation would help (F).

## 4. Replay (as feasible)

The replay ran in scratch `mktemp -d` (`/tmp/tmp.loXPB0gRth`): one `uv` process, `ulimit -v 1e6`, under 45 s, no sweep.
The script `t.py` was not committed.

**Constants.** `Var log x`, D, `D−.8log2`, `−D+.61` and `.8log2−.6` all match the note.

**Independent toy for the outgoing profile.**
* Setup: `Y=2^14`, P=1, s the 59 primes in [101,400], true primality of `4zs−1`, and the expected root count `∝1/n`. The
  small-prime factor runs over `l<50`.
* Octant profile of `v(z)`:

  | weight | octant 1 → octant 8 | binned `Y∑(u−v)²` |
  |---|---|---|
  | old `a(b)` | 1.019 → 0.984 | 1.95e−4 |
  | new a | ±0.007, flat | 2.4e−5 (noise level) |

  The prediction for the old weight is `0.0391/log²(4Y·250)≈1.45e−4`, so the observed value fits within bin noise.
* Residue check at `z≡0 mod l`, `l=3,5,7`:

  | | `z≡0` class, relative |
  |---|---|
  | with the l-product | 1.00 |
  | without it | 1.50, 1.25, 1.17 |

  This is the predicted `(l−1)/(l−2)`. The nonzero classes show the ±4% s-equidistribution artifact of §3.

The toy agrees with D's toy. It is a model check of *expected* counts only. Incoming flatness was not tested empirically:
at feasible Y there are about 50 actual edges, so the result would be noise-dominated.

## 5. Required fixes

* **R1 (§7, sentence "No main term for either marginal is required").** This now contradicts the calibration paragraph.
  Rewrite it as: no main term is *used in the deduction*; (F) and (F′) are plausible only if the model main terms of
  `u_i,v_i` agree to relative L² `o(L^{−1.03})` (resp. `o(T^{−1.03})`), which forced the log factor. This repeats
  D R1.4, still open at `8edb5a18b`.
* **R2 (§5 "Weight correction" paragraph).**
  * (a) State that arrivals stay flat, because the new factor is c-independent.
  * (b) Add the residual-bias list of §3 with its sizes, including the new item: s equidistributed over units mod
    `l≤L^{10}` (resp. `T^{10}`), which the `(l−2)/(l−1)` factor needs at `l∤b`.
  * (c) Credit C (`5574e3c2f`) as well as D.

  (C Fix 1 and D R1.3 asked for this check; only the slope part landed.)
* **R3 (§0 "Separate result" and "Extension").** State that (F), (F′) and (E) are with the log-corrected tag weight, and
  that the versions before `8edb5a18b` with `a(b)` fail the random-model screen. In §8 even the TV sum diverges, `≍w`. This
  prevents citation of the superseded tests.

**Still outstanding from C and D at `8edb5a18b`** (outside this delta, listed so that they are not lost):
* §0 dependencies: (16) uses SMOOTH §2 and MESH §2 (6);
* `Review: none`;
* the Result line covers only §§1–4;
* C Fix 2: `≪_ε` at one prescribed p is vacuous; state the constants `C_W,C_F` and `p₀`. §8.1 still mixes "at this p"
  with "for all sufficiently large such p".

**Minor.**
* The bare symbol `a` now collides with the quota ratio `a=j/(hw)` (§§2–4), the measure `a_i` (§8.1) and the exponent a
  (§6). Rename it, e.g. `ω_e`.
* `a≤3` could read `a≤2+o(1)`.

## 6. Coverage

**Checked:** the full delta; every use of the weight in §§5–8 (§5, (16)–(17), §6 moments, §7 proof, §8.1–8.6), with the
inequalities re-derived by hand; the replays in §4; master-file quotes (none).

**Not checked:**
* §§1–4, which were not touched by the delta;
* SMOOTH, MESH, QUADRATIC, HARMONIC and CHARGE internals;
* the GRH mass arguments, beyond their interface;
* any truth of (W), (W′), (F), (F′) or (E), beyond first-order model main terms;
* second-order u–v correlations;
* actual-root (non-expected) flux at any scale;
* literature and priority.
