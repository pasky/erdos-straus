# REVIEW_COVER_R1C_OPUS — cross-lab hostile review of z92 COVER R1c (Astra)

Reviewer: Claude Opus (cross-lab). Assigned diff: **exactly `d3b3ef9d6..f773be0b7`**, the single commit `f773be0b7`.
It changes `notes/z92/COVER.md` (§0, the §3 citation, the §5 Exhaustion paragraph, and new §§6–7) and adds
`scripts/z92_cover_joint.py`.

I did not review uncommitted changes. I spawned no descendants, made no merges, and made no edits outside this report.
The earlier reports are `REVIEW_COVER_OPUS.md` (R1a) and `REVIEW_COVER_R1B_OPUS.md` (R1b).

**Overall verdict: ACCEPT** (no required fixes; optional polish only).

* **Theorems:** the joint-capacity theorem (6.1), the label-rigidity theorem for (6.2), the lower bound (7.1) and the rounding (Archimedean) cancellation are all correct. I re-derived every size and boundary claim.
* **Computations:** every displayed number replays exactly, both in the note's own engine and in an independent second engine.
* **Rigidity check:** an independent linear-algebra test of the (6.2) rigidity at four (p,k) pairs agrees with the theorem.
* **R1b fix:** correctly applied.
* **Scope:** nothing here is CLAIMED. The §6–§7 surpluses certify endpoints only at primes where ES is already known. The note says this itself.

## 1. Theorem (6.1): joint capacity on one level

* **No clip.** With sbd = X = (p+k)/4 we have k = 4sbd − p. Also 2sb ≤ 2X = (p+k)/2 < p, so the §5 K-clip (2sb − p)j < (4d−2)s² holds for every j ≥ 1.
* **What J counts.** With j = (kt − s)/b:
  * 1 ≤ j ≤ p is equivalent to (s+b)/k ≤ t ≤ (s+pb)/k;
  * "b divides kt − s and j ≡ 1 (mod 4)" is equivalent to kt ≡ s + b (mod 4b);
  * primitivity is (t,s) = 1.

  So J counts exactly the records on the line, and needs no phase mod k.
* **Even s.** Even s forces b odd, so s + b is odd. With k odd this makes t odd. So skipping the prime 2 in the inclusion–exclusion is valid, both for J and for j, which is always odd.
* **Interior count.** The interior range is 5 ≤ j ≤ p − 4, which is a = 1..N−1. Every j there in the line's class mod 4k gives an integer t > 0, by §5 genuineness. Primitivity is (j,s) = 1 (R1b §1). So the actual interior records equal C_s at the genuine phase −s/b.
* **Conclusion.** Each record lies on exactly one K-line of level k. Any label family that contains the genuine reduction therefore gives (6.1). ✓

**Reciprocal pair.** Phases −z(s)/z(b) = c and −z(b)/z(s) = c⁻¹. So relaxing to an arbitrary c and c⁻¹ contains the genuine assignment. ✓

## 2. Label rigidity under (6.2), p ≥ 32k³ (PROVED; re-derived step by step)

**(6.2) is the right constraint set.** Windows 4n − p ≡ 0 (mod k) give n ≡ X (mod k), because 4X ≡ p. Also (X,k) = 1, since (p,k) = 1. The genuine reduction satisfies (6.2), so this is a valid family.

**Sufficiency.** Every endomorphism F fixing X extends to all primes by residue, and then satisfies (6.2). ✓

**Necessity**, with T = p/(8k) ≥ 4k²:
* **Interval step.**
  * Take r ≤ v ≤ 2r, both ≤ T, with r ≡ v (mod k). Then the interval (p/(4r), 3p/(4v)] has length ≥ p/(8r) ≥ k, so it contains a unit class.
  * Both rn and vn then lie in (p/4, 3p/4] with residue X, which gives z(r) = z(v).
* **Defining F.** Consecutive representatives r and r + k with r ≥ k satisfy v ≤ 2r and v ≤ T. So z is constant on each unit class within [k, T]; call the constant F.
* **F is multiplicative.** For r₁, r₂ ∈ [k, 2k), the product r₁r₂ lies in [k², 4k²) ⊂ [k, T].
* **Small representatives.** For a < k, a(k+1) lies in [k, k²) and z(k+1) = F(1) = 1.
* **F(X) = X.** Take r ∈ [4k, 5k) in the class of X, and n ≡ 1 in (p/(4r), min(T, 3p/(4r))]. This interval has length ≥ p/(8k) − p/(16k) = p/(16k) ≥ 2k². Since r, n ≤ T, we get F(X) = z(rn) = X.
* **The large prime.** T² > X holds because p² ≥ 32k³p > 16k²(p+k). So at most one prime occurrence in X exceeds T, and its label is fixed by z(X) = X, using X ∈ (p/4, 3p/4]. ✓

**Independent numerical test** (`/tmp/r1c_labels.py`; numpy/sympy discrete logs; Gaussian elimination mod each prime ℓ | k − 1):
* I tested (p,k) = (877,3), (2017,3), (10993,7) and (14009,7). Each uses all primes ≤ 3p/4 coprime to k as unknowns and all (6.2) windows as equations, with up to 1284 unknowns and 1001 equations.
* In every case, the projection of the full affine solution space onto the primes of X equals **exactly** {q ↦ q^i : X^i = X}.

## 3. Section 7

* **(7.1).** D_s at the identity equals ΣJ: it is the same record set, counted in j instead of t. The script asserts this (`total == full[0]`), and my engine confirms it. Any minimizing family that contains the identity gives a valid weaker lower bound. Using different families in the two terms is legitimate.
* **X ≡ 1 remark.**
  * The trivial endomorphism makes every phase −1.
  * The endpoints have phase 1 (j = 1) and p ≡ 4X − k ≡ 4 (j = p).
  * Neither is ≡ −1 for k ≥ 3, k ≠ 5, and k ≡ 3 (mod 4) excludes 5.
  * So ΣD(−1) = ΣC(−1) ≤ max ΣC, and the all-powers minimum cannot win. ✓
* **Forced-window remark.** Suppose (X/k) = −1 with k ≡ 3 (mod 4). Then ord(X) is even, so X^{i−1} = 1 forces i to be odd. A singleton Type II hit has s/b ≡ −1, which keeps phase 1 under every odd power. ✓
* **Rounding (Archimedean) cancellation.**
  * Möbius over odd squarefree g | s.
  * The condition j = gℓ ≡ 1 (mod 4) means ℓ ≡ g (mod 4), and j ≡ c (mod k) means gℓ ≡ c (mod k). Together these give the representative h ∈ [1, 4k].
  * The count of ℓ ≥ 1 with ℓ ≤ (4X − k)/g = 4(kQ + R) − k/g is 1 + Q + ⌊(4R − h − k/g)/(4k)⌋. This is valid always, because the argument is ≥ −1 when h ≤ 4k.
  * For the interior range use (k+4)/g, and subtract 1 for j = 1, i.e. g = h = 1.
  * The term 1 + Q appears identically in both budgets, with the same μ(g), whatever the phases. ✓
  * For g ≥ k + 4 both offsets lie in (0, 1], and ⌊(m − ε)/(4k)⌋ = ⌊(m − 1)/(4k)⌋ for every integer m. Oddness is not even needed.
  * Hence the surplus depends only on the multiplicities, the residues mod 4k, and the exact small g < k + 4, as stated.
  * The script asserts the formula, including the ε → 1 replacement, against progression counts for every split and every unit c. This ran without failure in all replays, the 14-zero control included.

## 4. Replays

**Same engine.** `scripts/z92_cover_joint.py` at `f773be0b7`: 0.65 s, 35 MB. All §6 and §7 table values reproduce:
* pairs: 32283, 14346 and 28;
* bridge rows: splits / powers / ΣJ / loose / cross / surplus = 81/15/577643/577653/577638/5, 243/2/…/5, 81/2/…/7 and 27/10/…/3;
* the minima (all, odd, automorphism) in §7.

The (★)-zero control is positive at exactly 8 of the 14 primes: 23929, 83449, 329617, 712321, 1134241, 1726201, 5212561 and 8813281. At 409 and 577 no k is eligible.

**Independent engine** (`/tmp/r1c_brute.py`; numpy direct scan; each run < 3 s and ≤ 210 MB):
* **Method.**
  * Splits are enumerated from sympy divisors; the count matches ∏(2v+1).
  * For every split, every j ≡ 1 (mod 4) in [1,p] is scanned with k | s + jb. For each, t is computed, then fb = pt + s, f > 2st and t ≥ 1 are checked. J is counted with gcd(t,s) itself.
  * C and D are histograms of all j in range by residue mod k, under gcd(j,s) = 1, with no Möbius step and no formulas.
  * The twists, caps, minima, loose labels and pair maxima are recomputed from these histograms.
* **Results.** For all seven displayed (p,k) cases (409/7, 83449/11, 977209/11, 977209/31, 1083289/31 and 8813281/11), every quantity agrees exactly. These are ΣJ, the cross maxima, the surpluses 5, 5, 7 and 3, the loose capacities, the three minima and the pair entries.
* **Extra check.** Every record at these levels satisfies f > 2st, confirming "no clipping". At 977209 with k = 31, X ≡ −1, so the direct hit noted in the text is genuine.
* **Not replayed independently:** the 14-zero control (same engine only).

## 5. Labels, scope and previous fixes

* **Labels.**
  * "PROVED (§§6–7, elementary)" is correct.
  * The tables are labelled EVIDENCE, which is conservative. The seven displayed rows now have an exact second engine and may be upgraded to CERTIFIED, citing this review. The 14-zero control stays single-engine.
* **Scope.** The note does not claim that some level k always has positive surplus, and it is explicit that the missing step is a lower bound at *some* k without selecting by successes. The §0 Result, "joint capacities force endpoints at the two primes where three independent line capacities fail", is accurate: 977209 and 1083289 via the reciprocal pairs and the cross-level comparison. These certify only endpoints already known to exist.
* **Screens.**
  * F1–F4: since the genuine assignment is on both sides, the method cannot manufacture an endpoint. ✓
  * The B4 "not a transparent certificate" sentence is Assessment and was not audited in depth.
* **R1b required fix applied.** The Exhaustion paragraph now restricts both comparisons to lines through primitive CF records, and states that nonprimitive interior jumps are a comparison on the same lines. This matches my R1b supplement.
* **R1b optional fixes.**
  * `CAP_TO_ZERO` §§4, 8: added.
  * Upgrade of the 2521/3361 rows to CERTIFIED, the redundant (1,2) case and runtime notes: not applied, all optional.

## 6. Optional polish

* §6: "Pin p as above" should say "p prime ≡ 1 (mod 4), (p,k) = 1".
* The 409 row is not a hard-class prime; say that it is a (★) zero used as a small control.
* In the cancellation paragraph, oddness of 4R − h is unnecessary for the ε → 1 replacement.
* Upgrade the seven §6/§7 rows to CERTIFIED, with the second engine cited.

**Promotion.** Unchanged: one FRONTIER §6 METHOD-CX line. §§6–7 may add a half-clause:

> joint level-k capacities with label rigidity under (6.2) reduce the endpoint surplus to rounding terms depending only on residues mod 4k; a positive surplus is not proved at any level k in general.

No STATUS change.

**Not checked:**
* the 14-zero control by a second engine;
* (6.2) rigidity beyond the four tested (p,k), although the proof was checked in full;
* the B4 and §4-screen Assessments beyond reading them.
