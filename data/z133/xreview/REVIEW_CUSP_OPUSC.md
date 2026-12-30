# Hostile cross-lab review of z133 CUSP §§5–7 (Opus, reviewer C) at `656175cea`

Reviewed: `git show 656175cea:notes/z133/CUSP.md`. `git diff 7c57852c3..656175cea` touches only this note: the §0 Result, Label and Scope lines, and the new §§5–7. There are no lane scripts or data.
Inputs read at the same pin, for their interfaces: CHARGE §3 (the lock (2) and its proof), COVER §§0–1 (the grid lemma and its hypothesis on C), DILATE §§0–2, and SEAM §0.
§§1–4 were reviewed at `7c57852c3` in [REVIEW_CUSP_OPUS](REVIEW_CUSP_OPUS.md). Here I re-checked only the parts of §2 that §7 reuses: the proof of (4) and the main-term computation behind (5).
Reviewer: Claude Opus (Anthropic). The author is GPT Astra, so this is a cross-lab review.

**Verdict: ACCEPT-WITH-FIXES.** I found no mathematical error in §§5–7. The lower bound in (8) survives a line-by-line hostile check. All the required fixes concern scope, wording, screens and the label.
**Triage:** I agree with NULL. The note pins a coefficient-restricted minimum at a constructed level. It proves nothing about ES or about the unrestricted minimum there. **STATUS delta:** none. No ES claim is made or implied, so the CLAIMED protocol does not apply.

## 1. What §§5–7 prove (restated)

* **The setting.** Fix A > 0 and 0 < ε < A, and let p be a large hard prime.
* **The level.** There are ≫ X/(BQL²) = X·exp(−O_A(w²)) distinct levels k ∈ (X, 2X] of the form k = 4Bbv − p, with:
  * B = r₀ × (⌈√w⌉ reserve primes) and Q = (m primes q) × q_*, where m = ⌊Aw/log 2⌋;
  * Q dividing k exactly once at each of its primes;
  * b, v and k/Q free of prime factors ≤ p^δ.
* **The launch.** b is the CHARGE-locked unrestricted minimum at k₀ = (p+4b²)/t.
* **The new minimum.** At k, every lift with x/G ≤ p^δ has de = x/G | B. So the minimum h over such lifts is the least positive root among the at most 3^{ω(B)} congruences in (9) with de | B.
  * The theorem gives X L^{−A−ε} < h ≤ X L^{−A+ε}.
  * Only Type II can occur, and every such lift's credit x/e covers b.
* **How it is proved.**
  * Upper endpoint: a COVER grid at the m primes q, for the g given by reserve rank on k/Q.
  * Lower endpoint: rivals are counted by the SL₂ position count (4), adapted to the determinant-de Gram matrix in (14). The count runs over a Bonferroni majorant for the roughness of N = k/Q and U = (p+k)/(4B) through exp(L/w²). This keeps the factor L^{−2}, which beats the family's density X/(BQL²) by L^{−ε+o(1)}.

## 2. Line-by-line checks

### §5, the arithmetic and the sign bank (hand-checked and machine-checked)

* **(9), the normal form.**
  * In II, p + 4Gd²z² ≡ 4x + 4Gd²z² = 4Gd(e + dz²) mod k.
  * In I, multiply 1 + 4Gd²z² by p and use p ≡ 4x mod k.
  * (x, k) = 1 because k < p, and d = (dz, de) = d exactly when (z, e) = 1. ✓
  * Machine check: for 12 hard primes in 10⁵…3·10⁵ and all k ≡ 3 mod 4 below 400 (1,200 (p,k) pairs), brute enumeration of all (type, G, u ≤ 60) agreed exactly with the (d,e,z) normal form, with 0 mismatches.
* **de | B.** Every prime of de = x/G ≤ p^δ is ≤ p^δ, while b and v are rough and B is squarefree with primes in (L^J, 2L^J]. ✓
* **Type I is excluded at q_*.**
  * q_* ≡ 1 mod 4 and (p/q_*) = −1. Since every prime of B is a square at q_*, (−p·de/q_*) = −1, so e + pdz² ≢ 0.
  * Machine check: 52,306 (p, q_*, de, z) cases, 0 violations. ✓
* **The II sign test at q.**
  * At q ≡ 3 mod 4, (−de/q) = −(de/q). This is +1 exactly when de contains r₀.
  * So the candidates g = r₀·(product of reserves) pass at every prime of Q, and so does q_*. ✓
  * Rivals with r₀ ∤ de are impossible, but the count in §7 conservatively includes them anyway.
* **The supply of primes.**
  * The prime counts need GRH for conductor ≍ pQ (the characters (·/p) and the (r/q)). This is correctly listed.
  * After projecting the 2^{m+1} sign conditions, the main term is L^J/2^{m+1}·(1/log) and the averaged error is ≤ L^{J/2+2}.
  * This needs L^{J/2−2} ≫ L^A, i.e. J = 200 + 20A. ✓
  * log Q = O(A²w²) and log B = O(A w^{3/2}), so BQ = p^{o(1)}. ✓

### §6, the supply of the marked level

* **(11), the reciprocal count.**
  * Since 4b > 2X, the interval for v has length < 1, which gives the main term X log 2/(4Baj).
  * The exponent ratio log F / log N lies in [19 − O(10³ρ), 19 + O(5·10³ρ)] ⊂ (18.99, 19.01). I checked this by hand from the ranges of D, a, j and u.
  * The 20th derivative is ≍ F N^{−20} = N^{−1±.01}. After 18 shifts ≤ N^{.01}, the second derivative λ lies in [N^{−1.01}, N^{−.81}].
  * So the second-derivative test gives relative saving ≥ N^{−.4}, and after the 18 Weyl–van der Corput steps the saving is N^{−.01/2^{18}} ≈ p^{−1.9·10^{−9}}. This beats the needed p^{−1000ρ} = p^{−10^{−9}}. ✓
  * Erdős–Turán with H = p^{200ρ} then gives the discrepancy p^{−100ρ}. ✓
* **(12), the sieve.**
  * Local exclusion densities:
    * 3/l − 2/l²: the (l−1)(l−2)/l² surviving pairs, with b, v units and l ∤ 4Bbv − p;
    * 2/l − 1/l² at the primes of 2B, where k is automatically a unit;
    * 1/l at the primes of Q, which forces exact first power through the second digit of v.
  * These densities are < 1 at 2 and 3. ✓
  * The total level is tQ²s ≤ p^{ρ+o(1)}, inside (11)'s range a, j ≤ p^{3ρ}.
  * The total error is p^{3ρ}·D p^{−100ρ} ≤ X p^{−95ρ}, which is negligible. ✓
  * The Cauchy–Schwarz step over t uses ∑ 1/(tt′) ≍ 1 together with the one-t and two-t upper sieve bounds. ✓
* **The CHARGE §3 lock at the launch.**
  * Take R = b², W = b and D = (b, x₀) = 1. Here tx₀ = p(t+1)/4 + b², roughness gives (b, (t+1)/4) = 1, and p ∤ b.
  * Both left sides of CHARGE (2) are ≤ L^{O(1)}·p^{.4+16ρ}, which is < k₀ ≍ p/L^{16}.
  * k₀ ≡ 5·3⁻¹ ≡ 7 mod 8, using p ≡ 1 mod 8 (true in all six Mordell classes) and t ≡ 3 mod 8. ✓
  * "Unique" refers to CHARGE's "for D = 1 it is unique" (uniqueness of the minimizer). This is fine, but see the wording fix W4.
* **Distinct levels.**
  * At a given k, b | bv = x/B, and bv is rough with at most 1/δ prime factors. So each k arises from at most 2^{1/δ} values of b.
  * ≍ ρL/log 2 dyads then give (13). ✓
* **The rank deletion.**
  * By reciprocity, (r/k) = (k/r)(−1/r) = (−p/r)(−1/r) = −1, using k ≡ 3 mod 4 and k ≡ −p mod r.
    * Machine check: 2,118 random (p, r, k) cases, 0 violations.
  * Together with (r/Q) = +1 this gives (r/N) = −1, which excludes H = N.
  * Taking f = min(H, N/H) gives p^δ < f ≤ √(2X/Q), with all reserve signs of f equal: probability 2·2^{−n} on classes mod 4B.
  * The three-form density 3/l − 2/l² for (f, z, (p+Qfz)/4B) and the Bonferroni bound O(w⁶/L³) are correct.
  * So the deleted levels number ≪ X w⁶ 2^{−√w}/(BQL²) = o(X/(BQL²)). ✓
* **The upper endpoint via COVER §1.**
  * The CRT switch at q moves c/k by [−2z_q (k/q)⁻¹]_q/q.
  * k/q mod q = (4Bbv₀ − p)/q + 4Bb·v₁ is affine in the second digit v₁ of v, so it is uniform over the nonzero residues and independent across q. ✓
  * COVER's hypotheses with ρ_COVER = A/log 2 and γ = A − ε/2 hold: γ < ρ_COVER·log 2 = A, and C = 100 + 10A > 2A + γ + 2. The grid primes q > L^C. ✓
  * Translation invariance of "every arc is met" makes the failure event depend only on (b, v) mod Q², so charging it by (11) is legitimate.
  * The union over 2^n choices of g and O(L) dyads leaves X L^{−9+o(1)}/(BQ). ✓
  * The target arc (0, XL^{−A+ε}/k) has length ≥ L^{−A+ε}/2 > L^{−(A−ε/2)}.

### §7, suppressing rivals (the sharpest claim; hand-checked, with toy numerics)

* **The Gram matrix.**
  * [[k, dz], [dz, dH]] has determinant d(kH − dz²) = de.
  * Prescribing B′ ≡ 0 mod d forces d to divide the corner entry, because k is a unit at de.
  * B′ = dz in (0, dZ₀] has normalized length Z₀/k < 1. So the fact that dZ₀ may exceed 2X when d is large does not matter.
  * The root count is #{y : y² ≡ −de mod k} = ρ_{de}(k). ✓
* **Re-checking (4)'s error budget.**
  * B/(Dk) = u/(Dr) + (FW)₂/(Dkr), from v = (1+su)/r. ✓
  * u mod Dr is unique given the Z-class, and u ≡ −s⁻¹ mod r₁.
  * The incomplete Kloosterman sum is ≤ X^{.02}·X^{.25}·X^{.02} = X^{.29+o(1)}.
  * Summing over r, the s-classes mod nr₀, the k-intervals and the forms gives X^{.83+o(1)}.
  * The aggregate length and #s errors are X^{.98}, and dropping r₀ > X^{.02} costs X^{.99}. The bound is uniform in a class modulus K = p^{o(1)}, with ∏_{l|n}(1−l^{−1/2})⁻¹ = n^{o(1)}. ✓
* **The Bonferroni majorant.**
  * The exclusion "r | NU" is 2 unit-or-zero classes of N mod r.
  * The truncation is pointwise nonnegative at even order ≈ 100w.
  * There are π(Z)^{100w} = exp(100L/w) = p^{o(1)} terms, with moduli of the same size. So the transfer error is X^{.995+o(1)}. ✓
* **The weight bound.**
  * Bounding 1/k ≤ 1/X and ρ_{de}(QN) ≤ 2^{m+1}ρ(N) ≤ 2^{m+1}τ_χ(N) is legitimate after recombining, because the majorant is nonnegative.
  * The inequality ρ_{de}(QN) ≤ 2^{m+1}ρ(N) also holds when primes of Q divide N, since Hensel gives ρ(q^{a+1}) = ρ(q^a) ∈ {0, 2}. The note does not say this (see W2).
* **(15).**
  * The inclusion–exclusion over complementary unit classes is correct, as are the hyperbola main term W(1+χ(a))L(1,χ₀χ)/(Tu) per class and the error ≪ Tu·√W.
  * The identity 1 − β(r) = (1−2/r)(1−χ(r)/r) holds.
  * Toy replay (χ = (−12/·), T = 60, Q = 7, W = 4·10⁵, p = 1000037, a = 49):

    | s | actual | (15) main term |
    |---|---|---|
    | 1 | 14,502 | 14,510.4 |
    | 11 | 1,586 | 1,559.0 |
    | 11·13 | 346 | 341.3 |
    | 11·13·17 | 28 | 22.4 |

    The last case has only about 3 integers per class, so it is noisy as expected. With χ(a) = −1 (p = 1000081), the sum is identically 0, as predicted by the factor (1+χ(a)).
* **The final bookkeeping.**
  * ∏_{r≤Z}(1−2/r) ≍ (L/w²)^{−2}, and ∏(1−χ(r)/r) = L^{o(1)} (trivially below L²⁰, by GRH above).
  * 2^m ≤ L^A, 2^{m+1} accounts for q_*, and 3^{ω(B)} = e^{O(√w)} = L^{o(1)}.
  * So the rivals total X L^{−2−ε+o(1)}/(BQ) = o(X/(BQL²)). ✓
  * The ε-slack is exactly what absorbs the w-power losses. The family's L^{−2} density matches the rough-(N, U) density up to constants depending on δ and ρ. This is the crux, and it holds.
* **Toy replay of (14)** (all k in (X, 2X] in one class, unit at de):

  | (d, e) | X | Z₀ | class | actual | main term |
  |---|---|---|---|---|---|
  | (3, 5) | 6000 | 1500 | k ≡ 7 mod 8 | 50 | 51.9 |
  | (1, 7) | 6000 | 900 | k ≡ 11 mod 12 | 30 | 32.0 |
  | (5, 3) | 5000 | 2500 | k ≡ 3 mod 4 | 168 | 178.4 |

  The agreement is consistent with the claimed main term. This is not evidence for the error exponent.
* **Bullet 3 (Type I with small G and (u, x/G) = 1).**
  * k | 1 + 4Gz² is the full-credit II rival with (d, e) = (G, 1) and debt 2z.
  * G | B by roughness, so it is among the §7 rivals, giving z > Z₀/2. ✓
  * The note does not state the G | B step (see W3).

## 3. Stress points tried and how they were resolved

1. **Could the rough family be too sparse relative to the rival count?** No. The family is ≍ X/(BQL²) and the rivals are X L^{−2−ε+o(1)}/(BQ). Keeping both roughnesses (of N and U) in the majorant is essential, and the note does keep them.
2. **Could rivals with x/G ≤ p^δ have de ∤ B?** No, by the roughness of b, v and the squarefreeness of B.
3. **Could the minimizers be in Type I?** No: they are excluded at q_* for every de | B.
4. **Does COVER's failure depend on the base translate, i.e. on all of k?** No. "Every arc met" is translation-invariant, so the event is determined by the shifts, which depend only on (b, v) mod Q² for fixed g.
5. **Are (11)'s exponent windows consistent at ρ = 10⁻¹²?** Yes, with margin, as checked by hand above.
6. **The scale of the result.** A, ε, ρ and δ are fixed before p. The note correctly says that A cannot be chosen to make the right side of (8) bounded.
   * The result is numerically vacuous at any computable p: already p^ρ > 10 needs log p > 2.3·10¹², and δ < ρ.
   * The note says "Scale comparisons are Assessment" but gives no such number for §§5–7 (see W5).

## 4. Coverage and what was not checked

**Checked by hand:** all of §§5–7; §2's proof of (4) at the exponent level, together with its adaptation to determinant de; the hyperbola argument behind (5) and (15); the CHARGE §3 (2) hypotheses at the launch; and COVER §1's hypotheses.

**Machine checks**, run in a fresh `mktemp -d` directory with ulimit −v 2 GB, under 45 s each and one process:
* the (9) normal form: 1,200 (p,k) pairs;
* the reciprocity identity: 2,118 cases;
* the q_* exclusion of Type I: 52,306 cases;
* three toy instances of (14);
* four toy instances of (15).

**Not checked:**
* no reproof of Weil–Estermann, the dimension-three fundamental lemma, COVER §1's probabilistic proof, CHARGE §3's proof (only its interface), or FLIP;
* no asymptotic-scale computation, which is infeasible: the regime needs log p ≳ 10¹²;
* no check of the error exponents of (4) by numerics;
* no priority search;
* no Lean.

The GRH inputs are used as labelled.

## 5. Required fixes, by location

* **W1 (§0 Scope, and the Result sentence).** State explicitly that the theorem is **not a drop between unrestricted minima**. Lifts with x/G > p^δ at the new level are uncontrolled, for example those with credit omitting primes of b or v. Such lifts may have far smaller debt and need not cover b. §5 says this ("No claim for unrestricted debts"), but §0 Result's "whole-debt drop from an unrestricted minimum … minimum over all lifts with x/G ≤ p^δ" invites the misreading. Align the wording with SEAM §0's "neither a whole-debt drop between unrestricted minima …".
* **W2 (§7, the display ρ_{D₀}(QN) ≤ 2^{m+1}ρ_{D₀}(N)).** Add that this holds even when primes of Q divide N, because the sieve skips the primes of 2BQ (by Hensel, ρ(q^{a+1}) = ρ(q^a)). Also say that "L(1,χ)" in (15) means the L-function of χ restricted to the units mod T. As written, both points are left implicit.
* **W3 (§5, theorem bullet 3).** Insert the step that G ≤ p^δ and G | x imply G | B. This is what puts (d, e) = (G, 1) among the §7 rivals.
* **W4 (§5, theorem bullet 1).** Change "b is the unique unrestricted minimum debt" to "b is the unrestricted minimum debt, attained only by G = 1, u = b (credit 1)". That is what CHARGE §3 gives for D = 1.
* **W5 (§0).**
  * Add a screen line for §§5–7 under F1: q_* and the reserve primes need (p/·) = −1, which is unavailable at an odd square, in addition to the launch t.
  * Add the numerical-scale caveat as Assessment: p^ρ > 10 needs log p > 2.3·10¹².
  * State the family size as ≫ X exp(−O_A(w²)) rather than only X^{1−o(1)}.
* **W6 (§0 Label).**
  * Add Bonferroni/Brun truncation, and GRH for L(1,χ) and for prime sums of conductor ≤ 4pQ.
  * Note that §6 (11) is a fresh van der Corput argument (18 differencings, exponent ratio ≈ 19), not a citation of FLIP's.
  * Note that only COVER §1 (the grid lemma) is used in §§5–7.
* **W7 (§0 Review).** Record this review and any parallel ones when they are exported.

None of these fixes changes a claim. After W1–W6 the note is fit for export as NULL with STATUS delta none.
