# Hostile review (Opus C) of z133 MOMENT at `b5074d9cb`

Reviewer: Claude Opus (cross-lab, hostile), side agent `z133-rmomentc`. Object: `notes/z133/MOMENT.md` at `b5074d9cb`. The
delta against `c35893769` is the new §6, the widened sparse cut in §2 and the §0 sentences. I read it against CROWD
`c4ee8cc52` §§1–4, REFRESH `d1473cfc5` §§1–4 and QUADRATIC `64dabdfcc` §3. I also read SMOOTH `64dabdfcc` §2 (the medium set)
and the two earlier MOMENT reviews (`REVIEW_MOMENT_OPUS.md`, `REVIEW_MOMENT_OPUSB.md`, both of `c35893769`).

**Verdict: ACCEPT-WITH-FIXES. Triage NULL** (a conditional analytic reduction; it might deserve a FRONTIER §7 pointer,
see §5). **STATUS delta: none.** There is no CLAIMED proof of ES and no major flaw. In the parts I checked I found no
mathematical error in §6 or in the widened-cut bookkeeping. The fixes concern scope, labels, a quantifier, notation, and
earlier review fixes that were never applied.

## 1. What the commit claims, in my words

* **§2 widened cut.** The sparse/crowded threshold `R_*` now needs only `exp(w^.97) ≤ R_*` and `log R_* = o(wδ)`. Before, it
  needed `log R_* = O(T_*)`.
* **§6.1.** CROWD's (RL₀) implies the sparse tilt (S), and indeed (S) over **all** records. The steps are:
  * drop the high incoming marks, paying `wI_high(t)=O(T_{i−1})` from a new carried invariant;
  * drop the high extra hits from `e^{−λN}`, which only increases the weight;
  * expand `e^{−λN_low}` by an even-order upper Bonferroni sum;
  * evaluate each term exactly, up to an absolute error, by (5). (5) comes from CROWD (7) together with (RL₀), applied to
    the canonical split `m₀ = d·l` with l the largest prime of H.
* **§6.2.** (RL₀) ⇒ (B₀) gives the crowded reset with no a-priori bound on the output's high occupancy. It uses a crude
  `exp(O(w^.98 log w))` count of H-cells for the large-cell argument and the binomial count `exp(wH_*(u))` for the return
  to c. The high-block bound `wI_high(u) ≪ T_*` is recovered **a posteriori** from the CRT comparison.
* **Net claim.** On both schedules, (RL₀) replaces **both** inverse inputs, REFRESH (A′) and (B) (resp. MOMENT (S),(C)).
  The forward inputs are unchanged.

## 2. Line-by-line checks of the main deductions

**§2 and §5: the widened cut.** The sparse tail needs
`R_*·(X/E)e^{−wI₀−.30wδ+O(w^.6)} = o(M)` with `M = X/(DE)e^{−wI−B−O(σ)}`. That is,
`log R_* + log D + B + C₀wδ_{i−1} + O(σ) = o(wδ)`. Each term is `o(wδ)` on both schedules. In REFRESH,
`δ_{i−1} = δ_i/τ`, `log D ≪ w^.9898 log w` and `B ≤ T_*`. Correct. I found no other use of an upper bound on `R_*`: the
Hölder steps need only `K ≥ 2n`. The §6 choice `R_* = exp(w^.98(log w)²)` satisfies the new condition uniformly, since
`wδ_i ≥ w^.99 τ`. The ratio is `w^{−.01}(log w)²/τ → 0`. It fails the old `O(T_*)` condition at early growing steps
(`T_2 = w^.98τ²`), as the note says. Replayed numerically: `w^.01 > (log w)²` only once `log w ≳ 1457`. This is consistent
with "no effective onset".

**(S) ⇒ (S−).** On `N < m − wδ/2` the net exponent is `m(e^{−λ}−1+λ) − λwδ/2 ≤ wδ²(1/32 − 1/8) = −(3/32)T_*`. Replayed
over δ∈[10⁻³,1]: the exponent is −0.0938 to −0.0962 per `wδ²`. So `κ = 1/16` is valid, as noted earlier.

**§5 tail and tangent.** The normalized total is at least `(1−η)(2+δ) − δ/2 − O(n/w)`. The tangent to 𝒟 at 2 gives
`I(u) ≥ I₀ + (log 2/2)δ − o(δ)`, with `log 2/2 = .3466 > .30`. Correct.

**§6.1, (5) from (RL₀).** Checked against CROWD (7) clause by clause:
* `A = E B₀ U ≤ Z₀^{o(1)}`. Low logs are `≤ L e^{−10w^.98}` and there are `O(w)` factors.
* `K₀ ≤ Z₀^{o(1)}`.
* `(d, A K₀) = 1`. d = q·(high primes). Medium primes are `≥ L^{10⁹}` (SMOOTH §2) and bank primes are `≤ 2w²`, so they
  are disjoint. `s ≤ S = L^{O(1)}` lies below all high primes.
* `2X ≤ d A U₀` on every box meeting the m₀-range. `d U₀ > M/4` and `A ≥ E B₀`, so `d A U₀ ≫ X_{i−1} S E`, with
  `X_{i−1}S/X = L^{log 2+o(1)}`.
* The canonical l (largest prime of H) lies in the last block, because the quota j ≥ 1 there. The decomposition is unique.
  d determines q and `max{r | H/l}`.
* The l-cuts (the m₀-dyad, `l > max r`, the last-block range) are differences of initial segments. CROWD's binary-prefix
  argument covers arbitrary prefixes, so the cut point depending on d is harmless.
* The main term factorizes: `ρ(d)·ρ(B₀U)·ρ(l)/(d E B₀U l)` summed over roots, classes and l gives exactly
  `(2X/E)Λ(B₀)Λ(U)ρ(m₀)/m₀`.
* U may share primes with K₀ because the K₀ conditions act on m₀ and the U conditions on c, which are independent CRT
  coordinates. CROWD (7) does not need `(A,K)=1`. Correct.
* Error bookkeeping: `D₀U₀·Z₀^{−110}·2^{O(w)}·A`, then `D₀U₀ ≪ XL` and `O(L²)` boxes, giving `X Z₀^{−100}`. Correct. The
  displayed factor "·A" is a crude stand-in for the `ρ(B₀U)` classes, which is harmless.
* d belongs to CROWD's family: CROWD overcounts all last-block l, so the canonical-l family is a subset. Same Z, same
  quotas, same m-dyads `M ≍ X_{i−1}S/B₀`.

**§6.1, Bonferroni.**
* Even-order truncation majorizes `∏(1−θx_l)` for 0/1 x and θ∈[0,1], by Taylor's remainder for `(1−θ)^N`. I replayed this
  in exact rationals, 4000 random cases, 0 violations. A float run showed spurious "violations", which were cancellation
  artefacts.
* Truncation of the model: `E[T_r(ξ)] = T_r(x)` by multilinearity, so the gap is `≤ θ^{r+1}e_{r+1}(x) ≤ (2w)^{r+1}/(r+1)!`.
  At `r = 100w` the log is `−291w`, i.e. `L^{−291}`. That is `≤ L^{−100}`, and relative to the multiplier `≥ e^{−θm} ≥ L^{−1/4}`
  it is negligible.
* N_low does not depend on the label, since `N_low = ω_low(F_g(c)) − J_low`.
* The weight stays nonnegative after truncation, so the enlargement "before any signed expansion" is legitimate either way.

**§6.1, scale.** The main term reaches the (S) right-hand side:
* `exp(−wI + O(T_{i−1}+w^.6))/φ(4Ds)` from QUADRATIC §3, a pointwise majorant (checked) restricted to the low blocks;
* `(Lφ(K₀))^{−1}ΣΛ(H)` by BT, with `q = p^{.05+o(1)} ≫ K₀`;
* `Σ_{B₀,H}Λ = L e^{−B+O(w^.98)}`;
* `Σ_s 1/φ(4Ds) ≪ 1/D`;
* the multiplier `exp(m(e^{−λ}−1) + O(λw^.98))`, using the low root mass `≥ m − O(w^.98)`.

All the losses are `o(T_*)` uniformly:
* `T_{i−1}/T_* ≤ 1/τ²`;
* `w^.98/T_* ≤ τ^{−2}`;
* `λw^.98/T_* ≍ w^{−.02}/δ ≤ w^{−.01}/τ`.

Correct on REFRESH's schedule. On SMOOTH's fixed schedule it needs `α_i > .98` strictly at every step, including `T_1`
for the launch invariant. The note asserts this in §1 but does not re-derive it, and I did not re-check SMOOTH's α's.

**§6.2.**
* Cell counts: `exp(w^.97 + O(w^.98 log w)) = o(R_*)`. Correct.
* The full-count Hölder convention is sound:
  * the upper bound sums `(C)_n` over all cells of profile u, which is a superset;
  * the lower mass is `≥ ½·Σ_selected K ≥ ½·(selected survivors)`;
  * every large cell sits at a reached c.
* Low-prefix inverse step: when `wΔ_low < log D`, a whole pair has `≤ exp(O(w^.98 log w))·exp(O(w^.9))·(D/φ(D))` labels,
  and `D/φ(D) = 1+o(1)`. This is below `R_*`, so `Z_low = Δ_low` on surviving pairs. Correct.
* The identity `𝒟(z) − H_a(z) = 𝒟(a) + 𝒟(z−a) − 1` holds (replayed; max error 1.4e−14).
* The a-posteriori bounds `wI_high(u) ≪ T_* + w^.98` and `wH_* ≪ T_*` use `𝒟(a+y) ≤ C(1+𝒟(y))` on `a∈[½,2]`. Replayed:
  `C ≈ 1.84`.
* For the low reset, `𝒟(a+y) − I₀ ≤ C(δ + √𝒟(y) + 𝒟(y))` with `a = 1+δ`. Replayed: `C ≈ 0.98` on `δ ≤ .3`.
* Constant uniformity: the new high-bound constant is `C_abs + o(1)·C_prev`, since the old one enters only via
  `T_{i−1}/T_i → 0` uniformly. So it stays bounded over growing r, as claimed. The population deficit resets as in REFRESH §4.
* Replacing the weight in CROWD (5) by `exp(−nw max(Δ_low(u), log D/w))` works exactly as §4 does for (B).

**"No separate one-tag hypothesis."** REFRESH uses (A′) only in §3 and its §4 inverse step, and (B) only in (13). The
forward step (9)–(10) uses SMOOTH §4, INTERSECT (9) and SIDESTEP (4), and the single-tag `H(P) ≪ M(P)` that REFRESH proves
by the grid lemma. CROWD needed REFRESH §3, and hence the one-tag input, only for the output half of its (1), and §6.2
re-derives that half a posteriori. So the claim is correct **for the inverse side**.

## 3. Challenges and plausible failure points

1. **The last block is not an interval of primes.** SMOOTH §2 omits all factors of `1+64pfs²` (`f,s ≤ L`) from 𝓜. So
   "the extra cuts on l are an interval" really means an interval minus at most `O(L³)` omitted primes. Bound those
   trivially: there are at most 2 c per l, root and class, so the total is `≪ D₀·2^{O(w)}·L³`, which is far below
   `X Z₀^{−100}` since `D₀ ≍ M/U₀`. This is harmless but unstated, and CROWD (7) is phrased the same way.
2. **Absolute versus relative loss.**
   * Every absolute error in §6 is compared against the right scale. The terms `X Z₀^{−100+o(1)}` (summed over `Z₀^{o(1)}`
     Bonferroni terms, B₀, s and classes) and the `O(XL^{−20})`/`O(XL^{−46})` deletions compare against `M ≥ X L^{−.39−o(1)}`.
     The additive `L^{−100}` is compared against the tilt multiplier `≥ L^{−1/4}`.
   * The relative losses (BT constant, `λw^.98`, `T_{i−1}`, `w^.98`) are all `o(T_*)`.
   * Point for the reader: (RL₀)'s `Z₀^{−120}` is **much** stronger than §6.1 needs. The signed expansion turns
     the requirement into an absolute one, but only over `Z₀^{o(1)}` terms, so `#exc ≤ D₀ Z₀^{−ε}` would do for §6.1. CROWD's
     (B₀) derivation needs roughly `Z^{−3}`. The ceiling is set by the Bonferroni structure, not by (S)'s precision. (The
     later `1caa8dd6e` §7 exploits this. That commit is outside this review.)
3. **What (S) ⇐ (RL₀) does to the earlier assessment.** Both c35893769 reviews said that (S) sits at the SMOOTH §8 scale
   barrier, i.e. extra-prime tests at actual giant-prime roots. §6.1 does not get around that barrier; it moves it into
   (RL₀), whose list-sum bound (6) can exceed the number of roots (CROWD §4, MOMENT "Limit"). Both inverse jobs now rest on
   one open translating-root statement. That is a genuine simplification of the hypothesis set, not progress on the barrier.
   A heuristic check (expected bad d `≈ Σ_d ρ(d)|𝔈_d|/d = p^{o(1)}`, against an allowance `p^{.05}Z₀^{−120}`) suggests that
   (RL₀) is not obviously false. That is EVIDENCE at most.
4. **Quantifier on R_*.** This is carried over from OPUSB F5, and the widening makes it matter. (S) and (S−) get **stronger**
   as `R_*` grows and (C) gets weaker. §2 says "let `R_* ≥ …`" without saying "for some". §6 picks a value outside the old
   range. Fix the quantifier.
5. **Uniformity over keys and steps.** (RL₀) must hold for every `g | D_{i−1}` (`2^{d_{i−1}}` keys) and every step's dyads at
   the one p. CROWD's lists are per (dyad, g, p), and the union over steps is finite. This is consistent, but it should be
   said in §6's statement of the hypothesis.
6. **Not a flaw.** The large-cell threshold `exp(w^.97)` is more than Hölder needs (`≥ 2n` suffices). It is harmless.

## 4. Required fixes (by location)

* **R1 — §0 Result/Label.** Say exactly what §6 replaces: REFRESH (A′) and (B), or MOMENT (S),(C), i.e. the two
  **inverse** inputs. The forward inputs (GRH, Hughes internals, INTERSECT (9), SIDESTEP (4), MESH launch) are unchanged.
  Say that §6 covers both schedules: it replaces CROWD §2's use of REFRESH §3 at fixed length too. Give a separate label
  line for §6: "CONDITIONAL on (RL₀) at every step and key, plus the forward inputs".
* **R2 — §2.** Write "for **some** `R_*` with …" and note the monotonicity in R_* of (S)/(S−) and of (C) (OPUSB F5, still
  unapplied).
* **R3 — §6.1, "the extra cuts on l are an interval".** Add "minus the SMOOTH §2 omissions (`O(L³)` primes), bounded
  trivially".
* **R4 — §6.1 wording.** "the multiplier of the main term at `U=1`" should read "the U-summed multiplier of the common main
  term".
* **R5 — notation.** M is both the record count (4) and the m₀-dyad in §6.1. D₀ clashes with REFRESH's gcd `D₀`. U is
  both the Bonferroni product and CROWD's l-dyad. B, B₀ and (B₀) are only partly disambiguated. Rename the §6.1 dyad M,
  and preferably D₀.
* **R6 — "Limit" paragraph.** "Not a way to send the number of arrows to infinity at one p" reads as contradicting
  REFRESH's growing r. Say instead: "the length remains REFRESH's `O(log w/τ)`, far from payment length".
* **R7 — carry-over (still owed from the c35893769 reviews).**
  * The Label should state the hypothesis actually used: (S−), indeed any saving `exp(−Ω(A_*))`, rather than (S).
  * Give the implication map: (B)⇒(C); (A)/(A′)⇒(S−); (Q)⇒(S); and now (RL₀)⇒(S) and (C) analogues via §6.
  * Add an Assessment sentence. §6.1 should now say that the scale barrier is relocated into (RL₀), not removed.
* **R8 — optional.** One sentence saying that §6.1 needs only `Z₀^{−ε}` savings in (RL₀) (point 3.2).

## 5. Labels, scope, falsifiers, triage

* **Labels.** §3 PROVED relative to the stated inputs is fine. §6's elementary parts (list transfer, Bonferroni,
  a-posteriori high bound) are PROVED relative to CROWD §§2–4 at `c4ee8cc52` and its inputs. The join is CONDITIONAL on
  open (RL₀). "Review: none" was correct at the commit.
* **Scope.** The note correctly claims no ES, no payment, no level minimum, no onset and no priority. The asymptotic regime
  is extreme (`log w ≳ 1.5·10³` just for the R_* comparison).
* **F1–F4 screens.** These are appropriate. Nothing is predicted at the control primes.
* **Falsifier worth naming for (RL₀).** A positive proportion `≫ Z₀^{−120}` of the d = qH/l has an actual root of
  `c²+4pg` on its exponential-sum exception list. That is, root structure aligns with the reciprocal-sum lists.
* **Triage.** NULL is right. Optionally add a FRONTIER §7 line: "inverse side of the fixed-p iteration ⇐ the single
  translating-root list test (RL₀) (MOMENT §6, CROWD §4); forward side unchanged." No STATUS change.

## 6. Coverage

* **Checked line by line:** §0, §2 (the widened cut), §5 (sparse tail, (S)⇒(S−), Hölder exponent arithmetic, reset), and
  all of §6 against CROWD `c4ee8cc52` §§1–4, REFRESH `d1473cfc5` §§2–4, QUADRATIC §3 (pointwise majorant) and SMOOTH §2
  (medium range, omissions).
* **Numerical replays** (uv, `ulimit -v 2 GB`, one process, under 40 s, mktemp scratch):
  * the `H_a`/𝒟 identity;
  * the κ constant;
  * the tangent constant;
  * the even-Bonferroni majorant (exact rationals);
  * the constants in `𝒟(a+y) ≤ C(1+𝒟(y))` and in the reset inequality;
  * the Bonferroni tail at `r=100w`;
  * the `R_*` onset.
* **Not checked:**
  * the internals of the SMOOTH §3 / MESH §§3–4 matrix argument and its low-prefix truncation (taken from the CROWD review
    `a4bc8b252`);
  * the proof of CROWD's list lemma (6)–(7) and RECIP §2;
  * SMOOTH (17) and the block-mass errors;
  * the SMOOTH fixed-schedule α's;
  * all forward inputs (GRH, Hughes, INTERSECT, SIDESTEP);
  * §3's proof beyond the skim the earlier reviews already covered;
  * later commits (`1caa8dd6e` §7 and CROWD `36c72072c` §5), read only for context.
