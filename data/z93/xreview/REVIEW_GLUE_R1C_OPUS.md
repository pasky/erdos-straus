# Hostile cross-lab review of `notes/z93/GLUE.md` R1c (G1 repair, §§6–8)

**Reviewer:** Claude Opus. **Date:** 2026-12-12 UTC.

**Assigned range:** exactly `02c51d638..5f3d76c3c`. It has three commits:

| commit | content |
|---|---|
| `5b5c2d43b` | G1 repair; R1b optional items O1–O3 |
| `f6ba5b67a` | §6, §6.1, §6.2 |
| `5f3d76c3c` | §7, §8; revised §0 |

I read the note with `git show 5f3d76c3c:notes/z93/GLUE.md` and reviewed no uncommitted state.

**Also read:**
* `notes/z86/WILD.md` §4, for the prior "1 off q" profinite family. It is relevant to §6.2's priority.
* The R1a and R1b reviews.

## Verdict

**ACCEPT.**
* G1 is correctly repaired.
* I found no mathematical gap in §6, §6.1, §6.2, §7 or §8.
* The new BARRIER-SCOPED triage (§6.2) is justified and correctly scoped.
* There are three optional wording items (W4–W6), plus one recommended attribution, R1 in §5 below: credit the p-family
  to WILD §4.
* No ES claim, no CLAIMED event, no ALERT.

## 1. G1 repair and the R1b optional items: VERIFIED

**The q | l part of S± (§4.3).** The repair argues as follows; each step holds.
* The q | l part is (1/q)Σ_s S±(y + s/q), with l = 0 included.
* The translates of I = (0, 1/q] partition the circle, so this part equals 1/q ± G±.
* G± ≥ 0 is the periodisation of ±(S± − 1_I). It is a trigonometric polynomial of degree ≤ K with ∫G± = 1/(K+1).
* The sum of G± over j with j/L ∈ E is at most the sum over all j mod L.
* That complete sum is exactly L∫G±. This uses that p is a unit mod L, so {−pj/L} runs over the whole grid (1/L)ℤ/ℤ,
  and that the degree satisfies K < L.

This is exactly the fix proposed in R1b, applied to both the majorant and the minorant. ✓

**O1, B ≥ 10⁴.** This is now stated in the §4 theorem. ✓

**O2, the §5.3 parenthetical.** Replaced by "use the following positive-weight comparison". ✓

**O3, the §3 forward pointer.** It now says that 4 | u excludes the case −p ≡ 1 (mod qu) when p ≡ 1 (4). ✓

## 2. §6 and §6.1: the adversarial multiplier and the large paid digit — VERIFIED

**Constructing t and p.**
* t ≡ 1 (4), t is a nonresidue mod q, and t has no prime factor ≤ 2N. Its existence is fine: the linear sieve has
  s = log N^2.5 / log 2N → 2.5 > 2. A prime t in the class would also do.
* The p are primes ≡ t modulo every m ≤ 3N⁹ whose prime factors are all ≤ 2N. This is one coprime class (t has no
  small primes), and it is compatible mod 4q. By Dirichlet there are infinitely many such p.
* χ(q) = (p/q) = (t/q) = −1, using p ≡ 1 (4). ✓

**(7) holds for the 100-prime family.**
* The family has N^(8−o(1)) members.
* A failure of (7) forces qY | tc + l. Here tc + l ≠ 0 because |tc| ≥ N^3.2 > l. Each such integer has N^(o(1))
  divisors.
* So at most N^(7.6+o(1)) values of Y fail (7). ✓

**(8).**
* XY ≤ 3N⁹ is smooth, so p ≡ t (mod XY).
* Reciprocity gives X⁻¹/Y + Y⁻¹/X ≡ 1/(XY) (mod 1).
* Replay: 0 failures in 2000 random cases. ✓

**The weighted inverse-sum resonance.**
* The Ramanujan sum c_X(t) = −1 gives m_X = 1/2 − 1/X. The mean of Re[(f_X − m_X)e(−tY⁻¹/X)] is 1/4 + O(1/X). ✓
* CRT makes the variance O(N), and Chebyshev then gives the exceptional count O(N⁷ log²N). That is below the family
  size, so the "almost all of the family" claim is correct. ✓
* The weight depends on p. (6) allows arbitrary f_X, and the note correctly labels this a method remark, not a
  statement about the bounded-digit weights.

**(9), b/D = (X−s)/X − t/(XD).**
* Xb + Ds + t ≡ 0 (mod X) and (mod D), and 0 < Xb + Ds + t < 2XD. So the sum equals XD. ✓
* p ≡ t (mod XD) follows from CRT on the separate congruences mod X and mod D. Both moduli are ≤ 3N⁹ and smooth,
  although XD itself may exceed 3N⁹.
* The fraction (X−s)/X is reduced, and t/(XD) < 1/(2X²) because 2tX < D. So it is a convergent lying above b/D.
* The next digit is ≥ D/(tX) − 2 ≫ N^3.8. It has even index in b/D, hence is an odd HJ index of D/b, so it is paid in
  r(D/b). ✓
* Replay: 0 failures in 2000 random cases.

**The bounded near end.**
* k‖kb/D‖ ≥ k‖ks/X‖ − k²t/(XD) ≥ 1/(M+2) − o(1) for k < X, by best approximation for s/X.
* So the digits through preceding denominator X−1 are O_M(1). ✓

**Compatibility with the §5.4 selection.**
* §5.4 needs only Y satisfying (7), plus (6) at every dY (d ≤ N^.06, both guesses, nonexceptional restriction). It
  does not need the §5.2 chain.
* The (6) exceptional count is N^.06 · O(N^(8.06−.7)) = O(N^7.42). This is far below N^(8−o(1)). ✓
* So for these p the §5.4 pairs have all four ends controlled:
  * the whole X wing;
  * the D-wing digits through X−1;
  * the inverse D prefix through N^.001.

  Yet they pay ≫ N^3.8.
* Scope: the note says "Other scales, nonsmooth moduli and λ(p) itself are not addressed". That is accurate.

## 3. §6.2: the least-q fixed-box obstruction — VERIFIED

**The p-family.**
* p ≡ 1 modulo every m ≤ 3N¹⁰ coprime to q, and p is in a nonsquare class mod q.
* Then p ≡ 1 (8) and (ℓ/p) = (p/ℓ) = 1 for every odd ℓ < q, while (q/p) = −1. So the least nonresidue is exactly q. ✓
* Replay (scaled, q = 7, all m ≤ 400 coprime to 7): a 173-digit prime p was found, with least nonresidue 7. ✓

**The obstruction.**
* Put D₁ = D/Q_D. It is ≤ N⁹ and coprime to q, so p ≡ 1 (mod D₁) and D₁ | Xb + 1.
* So b/D + 1/(XD) has denominator ≤ XQ_D and lies in (0,1).
* It is a convergent because 2XQ_D² < D (4N⁷ < N⁸).
* Its next digit is ≥ D/(XQ_D²) − 1 > N/2 − 2 and has even index, so it is paid regardless of sign.
* X may be composite, and may be divisible by q (then Q_D = 1). ✓
* Replay (scaled, random X ≤ 6, D ∈ [150, 400] with 2XQ_D² < D): 1530 cases. In every case the predicted approximant
  is a convergent with an even-index next digit ≥ the bound; the minimum ratio to the bound was 1.008. 0 violations.

**Compatibility with the selection hypotheses.**
* Put Q ≈ N^.2 (a power of q) and qY = QV with V coprime to q.
* Then α_Y = j/Q − 1/(QV) with q ∤ j. The point is that j ≡ (1 − p⁻¹)V⁻¹ (mod q), which is ≢ 0 because p ≢ 1 (mod q).
* So ‖lα_Y‖ ≥ 1/Q − l/(QV) ≫ N^(−.201) for l ≤ N^.1 < Q, which gives (7). ✓
* The family has ≫ N^7.8 members, against the N^7.42 exceptions from (6). §5.4 applies.
* Then Q_D ≤ qQN^.06 ≤ N^.261, and every selected pair pays ≥ D/(XQ_D²) ≈ N^6.47. ✓

**Interpretation.** Since p is chosen after (q, N), this rules out any argument that is uniform in p and uses a fixed
asymmetric box: short X ≤ 2N, long D ∈ [N⁸, N⁹], and q-part ≤ N³ (or ≪ √(D/(X log q)) for O(log q) cost).

It does **not** conflict with WILD's λ ≪ log q·log₂ q. That theorem uses X = qu > Y (comparable scales), where the
analogous approximant fails the convergent condition 2X·Q² < Y. I checked this. Nor does it conflict with §4, which
controls digits only outside the window [T, D/T]. BARRIER-SCOPED is the right class.

## 4. §7: factorized inverse-phase cancellation, with all uniformities — VERIFIED (sketch level, standard)

**The integer bound.**
* CRT factorisation gives local numerators a·(Y/w)⁻¹ mod w. Setting nonunits to 1 costs 100(L·N^(−.08) + 1).
* van der Corput differencing with shifts w·j (1 ≤ j ≤ H = N^.01) cancels the w-factor exactly. The shift is
  invisible mod w, including the nonunit convention, and this holds even for factors that are already products of
  translates.
* The additive phase becomes constant at step one. The support stays ≤ 2L, since the total shift ≤ 99·2N^.09 ≪ N^.49.

**Pole collisions.**
* A collision forces Σ(ε_i − ε′_i)w_i j_i ≡ 0 (mod s), which fixes one j_i mod s, and H < s. So collisions occur for a
  fraction O_{4^99}(1/H) of the shift tuples.
* Distinct simple poles give a nondegenerate rational phase, so the Weil bound is O(2^99√s) per period.
* There are ≥ L/s periods (L ≥ N^.49 > s). The leftover is ≤ s, and the pole modifications cost O(L/s + 1).
* After 99 Cauchy–Schwarz steps the saving is (1/H + s^(−1/2) + s/L)^(2^(−99)) = N^(−κ₀), with κ₀ absolute (but
  astronomically small). ✓

**Vaughan's identity at U = V = N^.2.**
* Type I: m ≤ N^.4 and inner length ≥ N^.6. Only units matter, since X is prime ≥ N > every p | Y, so the inner
  coefficient a·m⁻¹ is coprime to Y.
* Type II, after Cauchy over the longer variable M ≍ √N ≥ N^.49:
  * The off-diagonal coefficient a(n⁻¹ − n′⁻¹) is nonzero at some s | Y, because |n − n′| < 2C√N < Y.
  * Endpoints are intervals.
  * The bound is N^(o(1))(M√V + MV·N^(−κ₀/2)) with V ≥ N^.2, which gives N^.9 + N^(1−κ₀/2). ✓
* The bound is independent of the height of a. ✓
* The application a = hp, |h| < N^.08, keeps a coprime to Y (p > Y is prime, and h is below every prime of Y). ✓

**Uniformity.** κ is absolute, and the bound is uniform in α, in a, and in p > Y. I agree with the stated contrast: §7
cancels unweighted and additively twisted sums, while §6 shows that the correlated weight f_X(Y) − m_X can resonate.
§6.1 lives on the same moduli, so §7 cannot supply total cost.

## 5. §8: the p-scale proposition and the near-full interpretation — VERIFIED

**The phase formulas.**
* For Y ≡ −p/s (mod X), b/Y ≡ −s/X − p/(XY) and a/Y ≡ XY⁻¹_p/p − X/(pY). Both follow from the reciprocity above
  (pY⁻¹_X ≡ −s). Replay: reciprocity identity, 0 failures. ✓
* With X ≍ p^.05 and Y ≍ p^.8, the first phase sweeps ≍ p^.15 periods at derivative ≍ p^(−.65).
* A middle-half preimage has length ≍ p^.63, which gives ≍ p^.58 points of the progression.
* The second condition is tested in F_p, with χ(Y) prescribed.

**The count.**
* Complete over the running index (n ↦ Y₀ + Xn is a bijection mod p) and over the target interval, with ℓ¹ norms
  O(log p) each.
* The nonconstant frequencies give Kloosterman and Salié sums (≤ 2√p). The degenerate cases are Gauss sums or vanish.
* So the error is O(√p log²p) against a main term ≍ p^.56. ✓
* The correction X/(pY) is negligible.
* Consecutive Fibonacci numbers (X, s) make the short wing all ones.
* The central letter is ≥ p/(XY) ≥ 2, and is HJ-paid only once.

**Near-full interpretation.** The note correctly states the following:
* (1) does not exploit per-digit caps.
* The crude cap from the two-end tests is p^η.
* What is actually needed is one χ-negative point with Σ_{even, T ≤ x ≤ p/T} c_i ≤ C log p. An approximant above
  consumes this budget, as in (9); one below does not.

This is consistent with §§6.1–6.2. No λ improvement is claimed.

## 6. Recommended and optional changes

* **R1 (recommended, attribution).** The §6.2 family (p ≡ 1 off q, nonsquare at q, least nonresidue exactly q) is the
  "π equal to 1 off q" profinite point of `notes/z86/WILD.md` §4 (Theorem, parts A–B). Cite it, and state the
  increment. WILD §4A excludes bounded-in-q windows. §6.2 adds an explicit paid digit ≥ D/(XQ_D²) on growing
  asymmetric boxes at scale q^A, compatible with the full §5.4 selection.
* **W4 (optional).** In §6.2, state the payment size N^6.47 for the selected pairs.
* **W5 (optional).** In §7, note that κ is absolute but of size about 2^(−99)·10⁻².
* **W6 (optional).** For the proposed FRONTIER §6 line, suggested wording: "Same-pair forcing on a fixed asymmetric box
  (X≤2N, D∈[N⁸,N⁹], q-part ≤N³) cannot give logarithmic total cost uniformly in p: at p≡1 off q (least nonresidue q)
  every such glue's long wing pays ≥D/(XQ_D²)−2≫N, even for the §5.4 pairs with all four ends bounded (GLUE §6.2;
  family as WILD §4)."

## 7. Replays (bounded, about 5 s, scratch under /tmp, not committed)

* **(9) identity.** 2000 random (X, D, t, p ≡ t mod XD) cases: 0 failures.
* **Reciprocity (8)/§8.** 2000 cases: 0 failures.
* **§6.2 scaled.** q = 7; p ≡ 1 modulo all m ≤ 400 coprime to 7, and p ≡ 3 (mod 7) (a 173-digit prime).
  * The least nonresidue is 7.
  * Over 1530 pairs with 2XQ_D² < D, (Xb+1)/(XD) is a convergent of b/D, the next digit has even index, and that digit
    is ≥ D/(XQ_D²) − 2 (minimum ratio 1.008). 0 violations.
* **Not replayed.** §7's saving and §8's count are asymptotic.

## 8. Not checked

* Exact constants in Weil (rational phases with 2^99 poles), Vaughan's identity, the linear sieve and Dirichlet.
* The novelty of (10), which the note does not claim.
* BK beyond the R1b check.
* Lean.

## 9. Per-result verdict

| item | verdict | promotion |
|---|---|---|
| G1 repair (§4.3) | correct | §4 theorem now accepted without reservation |
| §6 weighted inverse resonance | correct (method remark) | NULL |
| §6.1 four ends plus compulsory paid digit | correct, relative to §5.4 inputs | merge into the §6.2 FRONTIER line |
| §6.2 least-q fixed-box obstruction | correct | BARRIER-SCOPED: one FRONTIER §6 line (W6), with WILD §4 attribution (R1) |
| §7 factorized inverse cancellation | correct (standard technique, no novelty claim) | NULL |
| §8 p-scale proposition | correct, relative to Weil | NULL; no λ bound |
