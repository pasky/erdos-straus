# REVIEW_HOP_OPUSE — independent hostile review of HOP §7 at `05aa09888`

Reviewer: Claude Opus (cross-lab, for Astra-authored work). Target: `notes/z133/HOP.md` at `05aa09888`, the diff
`aa857fc3d..05aa09888`. That diff touches only this note: the §0 "Separate result (§7)" paragraph and the new §7
(§§7.1–7.2). No scripts or data changed. Sections 1–6 were reviewed earlier (REVIEW_HOP_OPUS, REVIEW_HOP_OPUSB); here
they were re-read only where §7 depends on them (the §4 lock-size template).

**Verdict: ACCEPT-WITH-FIXES** (minor fixes to wording and explicitness; I found no mathematical gap).
**Triage:** I agree with NULL, and with "STATUS delta: none". No ES claim is made, and none is implied.

## 1. What §7 claims (restated)

At every large hard p there is a chain of Type II direct levels K_0,…,K_R, with R ∼ log L/|log .995| ≍ log log p.
* Each level has a label m_i = 4F_i − 1 ∈ (M_i, 4M_i], where M_0 = p^.02 and M_{i+1} = M_i^.995.
* The exhibited lift at K_i is G = 1, u = F_i y_i. Its credit is exactly F_i and its debt y_i ≍ M_i^1.885. By the
  CHARGE §3 lock this debt is the unrestricted minimum at K_i.
* The links are numerical: y_i = F_{i+1} s_i with s_i ∈ (M_i^.89, 2M_i^.89]. Hence F_{i+1} > y_i^.525, and the debts
  fall by M_i^{−.009425}.

## 2. Line-by-line checks of the arithmetic (by hand)

* **The lift at K_i.** Since 4F ≡ 1 (mod m), we have p + 4F²y² ≡ (4p + y²)/4. So the condition m | p + 4u² is exactly
  y ≡ r (mod m) with r² ≡ −4p. ✓
* **The level and its x.** We have K ≡ 3 (mod 4), because p + 4u² ≡ 1 and m ≡ 3 (mod 4). Also 0 < K < p.
  Then 4x = (4Fp + 4F²y²)/m, so x = F V with mV = p + F y². ✓
* **The gcd.** A common prime of y and V divides mV − Fy² = p. Since y < p, (y, V) = 1, so (u, x) = F exactly and the
  debt is y. ✓
* **Lock (2) of CHARGE §3,** with g = 1, t = m, R = u², D = F, W = y > 1. We have x/K ≤ (m+1)/4 ≤ p^.06 and
  u ≤ 2p^{.02·2.885} = 2p^.0577 ≤ p^.08. The larger left side is then ≤ p^.88, against K ≥ p^.98/4. So y_i is the
  unrestricted minimum. ✓ (§4's template is quoted correctly.)
* **The link condition (19).** From (ab+1)s ≡ 4r (mod m) we get F_{i+1}s_i ≡ r, because m is odd. ✓
* **The classes.** a ≡ 1 and b ≡ 4f₀ − 1 (mod 4D) give ab ≡ 3 (mod 4) and F_{i+1} ≡ f₀ (mod D). ✓
* **Sizes.** ab ∈ (UV, 4UV] = (M_{i+1}, 4M_{i+1}]. The prime sizes are M_{i+1}^.25 and M_{i+1}^.75, matching the
  required two-prime shape. ✓
* **Units by size.** a < 2U = 2M^.24875 < M^.25 < l₁, and 2M^.25 < V < b ≤ 2M^.74625 < l₂. So a and b are units mod m,
  and a ≢ a′ modulo either prime of m. ✓
* **Exponents.** I recomputed all of them:
  * .995/1.885 = .52785;
  * 1.885(.995 − 1) = −.009425;
  * U^{−1/2} = M^{−.124375} and M^.25 V^{−1/2} = M^{−.123125};
  * the count exponent is .995 − .004 − .112 = .879 ≥ .87.

  The power inequality M^.995/4 > (2M^1.885)^.525 holds once M^.005375 > 5.8. ✓
* **Margins.** After the D² and log³ losses the relative bound is M^{−.1191}, quoted as M^{−.118}. Erdős–Turán with
  H = M^.116 gives discrepancy O(M^{−.116} log M), quoted as O(M^{−.115}). The arc is ≥ M^{−.112}/4. The margin is about
  M^.003: thin, but strictly positive and uniform in i, because M_i ≥ L^10000 throughout. ✓
* **Terminal step and the last index.** D·m_R ≤ 4M_R^1.8 < M_R^1.885. M_{R+1} < L^10000 gives M_R < L^{10000/η}. ✓
* **Distinct, increasing levels.** m_i/m_{i+1} ≥ M_i^.005/4, and 4u² = O(p^.12). ✓
* **Removed pairs.** The pairs with (ab+1, m) > 1 number O(U(V/M^.25 + 1)), negligible against UV/(D² log² M). ✓
* **Prime supply (GRH).** The twist of the split condition by characters mod 4D is ramified at p, hence nonprincipal.
  The error O(√U L²) is far below U/D, since √U ≥ M^.124 ≫ M^.002 L². ✓
* **The ℓ example.** ℓ ≪ L² ≤ M^.002, and ℓ is odd because p ≡ 1 (mod 8). Setting f₀ ≡ s₀ ≡ 0 (mod ℓ) keeps
  4f₀ − 1 a unit. ✓

## 3. The analytic step (20): Cauchy, completion and Weil

* **Cauchy.** Cauchy over b (outer sum ≤ #B ≤ V), then extending b to all integers of (V, 2V], gives diagonal
  O(V·UV). The off-diagonal is U² pairs of incomplete sums of
  e(e[(ab+1)⁻¹ − (a′b+1)⁻¹] + tb) over m.
* **Completion.** The Fourier coefficients of the interval have absolute sum O(log m). The complete sum factors by CRT
  over the two primes of m, and the unit indicators factor too.
* **Weil.** At each prime l the rational function has two distinct simple finite poles, −ā and −ā′, with nonzero
  residues e·ā and −e·ā′. If t ≠ 0 there is also a simple pole at ∞. A function g^l − g has every pole of order
  divisible by l, so this is not of Artin–Schreier form. The Bombieri–Weil bound therefore gives O(√l), with an absolute
  constant. ✓
* **Arbitrary subsets.** The bound holds for arbitrary subsets of the prime sets: the a-pairs are bounded trivially and
  the b-set is absorbed by Cauchy. ✓
* **Relative bound.** Dividing by N ≫ UV/(D² log² M) gives D² log^{5/2} M (U^{−1/2} + M^.25 V^{−1/2}), as stated (the
  note writes log³). ✓
* **Erdős–Turán.** Every frequency e = 4hr·D⁻¹ is a unit, because h ≤ M^.116 and D ≤ M^.002 are both below the smaller
  prime of m. ✓

## 4. Is the claim substantive? Challenge and debate

* **The challenge.** "Credit > √debt" is weak on its face. The decrease in the y_i comes entirely from shrinking the
  label scale: y_{i+1} ≍ M_{i+1}^1.885 regardless of s_i. Also, CHARGE §3 "Other levels" already gives polylogarithmic
  locked minima directly. The link between consecutive levels is purely numerical (F_{i+1} | y_i). Nothing is carried:
  s_i is lost at every step, which the note states.
* **The defence.** The ".5" threshold is a genuine elementary barrier for *descending* chains, and §7 does beat it.
  Suppose one fixes the label first and solves the CRT class for s_i. Then s_i ≤ m_i, so y_i ≲ F_{i+1} m_i. The credited
  log-fraction is log m_{i+1}/(log m_{i+1} + log m_i). This exceeds 1/2 only if m_{i+1} > m_i, and then
  y_i ≈ m_i m_{i+1} increases. So no elementary chain gets above half-height at every step while the debts fall.
* **What §7 actually buys.** It reaches .528 by averaging the inverse (ab+1)⁻¹ over two-prime labels. That is modest,
  but it is real and correctly proved.
* **Is ".525" sharp?** It is just the choice η = .995, β = .89 (the ratio is about 1/(1+β)). In principle β could go
  down towards .875 with these Weil exponents; no sharper claim is made.
* **Scope and labels.** The note says "jointly chosen", "the complementary part is uncredited" and "no ES conclusion".
  That is accurate.

## 5. Required fixes (minor)

1. **§0 "Separate result (§7)" and §7.1.** Write "the **exhibited** (minimizing) credit F_{i+1}" rather than "the new
   credit". By CHARGE §3's proof, other minimizers can have credit bF_i (G = b², bd = F_i, b² | x_i). Such a credit need
   not divide y_{i−1}. The precise statement is: F_{i+1} divides every minimizer's credit at K_{i+1}, and F_{i+1} | y_i.
2. **§7.2.** State that D is coprime to m (automatic, since m's primes exceed M^.25 > D). This is needed for D⁻¹ in the
   j-congruence; currently it is only implicit in "every frequency here is a unit".
3. **§7 "Why the inverse matters"** (recommended). Add the one-line elementary comparison from §4 above: the fixed-label
   CRT log-fraction is < 1/2 in any descending chain. This makes the half-height claim of the commit message checkable
   from the note itself.
4. **§7 heading.** "A fresh divisor" suggests new primes, which the note denies one paragraph later. Suggest "a fresh
   label" or "a credit above the square root".
5. **§0 Review line.** Still "pending". The orchestrator should update it to cite A, B and this review, with coverage.

## 6. Replays

All replays ran in scratch dir /tmp/tmp.EqdiEcWMzv, with uv and sympy, ulimit -v 2 GB, under 45 s each, as one process.

* **Lock identities and brute force.** p = 100000000000000081 (≡ 1 mod 840, prime), m = 5·31 = 155, F = 39, root
  r = 19, and y ∈ {19, 174, 484}.
  * Every identity of §7.1 held: integrality, K ≡ 3 (mod 4), x = FV, mV = p + Fy², (u, x) = F.
  * I brute-forced all G | x, d | x/G, T ∈ {1, p}, c < y with K | T + 4Gd²c² and (c, x/(Gd)) = 1. No smaller debt was
    found in any of the three cases.
  * Caveat: at this toy size the second lock inequality is false. So this is a sanity check of the minimum, not a check
    of the lock's range.
* **Equidistribution toy (19).** Same p, M = 10⁶, m = 37·31627 = 1,170,199. The a, b primes were split for −p, in the
  §7.2 dyads, ≡ 1 and 3 mod 4, with D = 1; N = 1,381 pairs.
  * The fraction of 4r(ab+1)⁻¹ mod m landing in (M^.89, 2M^.89] was .1948, against the predicted .1870.
  * |T|/N was .009, .017, .028 and .017 at h = 1, 2, 3, 7.
* **Complete Weil sums.** For 6 random (a, a′, e, t) at this m, the maximum of |complete sum|/√m was 1.04, consistent
  with an O(√m) bound with a small constant.

## 7. Coverage and what I did not check

* **Checked:** §0's §7 paragraph and all of §7 line by line. This includes every exponent, the arc and discrepancy
  margins, the lock interface with CHARGE §3 (2), the CRT/Weil/completion structure of (20), the GRH prime supply, the
  terminal step and the ℓ example.
* **Not checked:**
  * the GRH, Weil or Erdős–Turán theorems themselves, or the explicit Weil constants;
  * the CHARGE lock itself (its earlier reviews were relied on, beyond the toy brute force);
  * the asymptotic ranges numerically (toys are far below M ≥ L^10000);
  * §§1–6 beyond the §4 lock template;
  * priority.
