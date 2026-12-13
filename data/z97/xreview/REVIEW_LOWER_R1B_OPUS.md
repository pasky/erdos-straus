# REVIEW_LOWER_R1B_OPUS — supplementary cross-lab hostile review of z97 LOWER R1a/R1b (c6105601a..b0074bf06)

Reviewer: Claude Opus (cross-lab for Astra). **Assigned range: c6105601a..b0074bf06**, one commit:
`b0074bf06`, "z97 LOWER: isolate the central Type II atom and shorten its signed Fourier test". It changes
`notes/z97/LOWER.md` (the R1a edits to §§0–5 and the new §§7–10), `scripts/z97_lower_filter.py` and
`data/z97/lower/filter.txt`.

**Scope of this review.** I re-checked nothing of §§1–6 beyond the R1a edits. That part rests on my earlier review,
`data/z97/xreview/REVIEW_LOWER_OPUS.md`.

**Dependencies.** The new sections rely on:
* §4.1 of the note: class-pair completion and its margins (reviewed earlier);
* (5) of the note (reviewed earlier);
* Mertens;
* the Weil bound for quadratic-character sums of squarefree quartics;
* Fejér-kernel elementary facts.

The "bounded-list principle" of `notes/z84/NONCRT_POINTWISE.md` §9 is only cited. I did not re-read it; I re-derived
the version used here myself (§2 below).

## Verdict (summary)

* **R1a edits: CORRECT.** They implement the optional fixes O1–O5 of my earlier review faithfully. The new §0 Review
  line describes that review accurately.
* **Proposition P (§7): CORRECT** as an asymptotic statement, PROVED relative to §4.1, Mertens and a standard Brun
  fundamental-lemma truncation. The sketch is adequate for internal use. There is one harmless misstatement at q = 2
  (O1). The effective threshold is astronomically large (O2).
* **Sharp transition (§7, κ > c log 2): CORRECT**, including the second-moment and Weil steps.
* **Proposition K (§8): CORRECT.** I checked it pointwise, through its Fourier coefficients and through (9), both by
  re-derivation and by numerical stress tests.
* **The "exact remaining inequality" and the equivalence at m = ⌈log p⌉, κ > 1/2: CORRECT.**
* **Proposition E (§10): CORRECT.** This covers the harmonic budget, the exact 0/1 test and the constant-term bound.
* **§9 stress data: all 63 rows of `filter.txt` reproduced by independent code.** Every quoted statement in §9 matches
  the data.
* **No required fixes.** Optional fixes are O1–O6 below.
* **Label, scope and triage are appropriate:**
  * Label: "PROVED rel. Weil, Salié, Beurling–Selberg, Kusmin–Landau, Mertens, divisor bounds", plus an explicit
    "positivity remains open".
  * Scope: "Pointwise auxiliary count, not a lower bound for ES or (★)".
  * Triage NULL, STATUS delta none.
* **What the note actually establishes.** §§7–10 give a sufficient, one-sided reformulation: Y_m > −Z_m on an isolated
  panel. Every signed sum in it is left unproved. **No ES claim is made, and none is warranted.** Nothing here is at
  CLAIMED level. I do not recommend STATUS promotion. A WAVES line is enough. A FRONTIER §6 one-liner is optional:
  "isolation by marked h-primes + positive kernels shortens the test by a polylog, but leaves the signed sum".

## 1. R1a edits (vs my O1–O5)

* **O1.** §2 now reads "contains every (★) solution with both endpoints ≥ 2 … `(382,1,3)` at 4201". The divisibility
  sentence was reworded. ✓
* **O2.** The §0 label and the §3 header now name Kusmin–Landau and Beurling–Selberg. ✓
* **O3.** F4 marks 17401609 = 47·370247 as a composite Jacobi row. ✓
* **O4.** The proof now states kpA/D² ≪ p^{β+η+α+2δ−1} = o(1). I re-derived the exponent. ✓
* **O5.** The replay paragraph is now labelled CERTIFIED, with the 33-row independent replay and the m = 4 central ES
  check. This is an accurate description of what I did: I compared the count columns, not the sample column. ✓

## 2. §7 isolation and Proposition P

* **(6) ⇒ exclusion.** Recall that r_j ≡ ab and a+b ≡ 4Ar_j (mod h) hold for every j. Hence
  (a−b)² ≡ 4r(4A²r−1) (mod h) holds for the actual nearest r. If an odd q | h has (r(4A²r−1)/q) = −1, then r ≢ ± the
  trial values (mod h). Because h ≥ 4B, the nearest representative satisfies |r| > B or r = 0. ✓
* **Local digits.** At fixed A, the condition m | h with A | a+b is equivalent to (4Aa−1)b ≡ a (mod Am). There is at
  most one b-class for each a. No b exists when gcd(4Aa−1, m) > 1, because gcd(4Aa−1, a) = 1. This gives the factor
  ∏_{q|m, q∤A}(1−1/q) **for odd q**. For q = 2 ∤ A, the number 4Aa−1 is always odd, so the proportion for 2 | h is 1/2,
  not λ₂ = 1/4 (see O1). This does not matter: 𝒬 consists of huge primes, and the squarefree cut only uses the upper
  bound 1/q², which still holds (P(4 | h) = 1/4).
* **Exact-k mass.**
  * Σ_{𝒬}1/q = log(L/l²) − log((10+κ)l) + o(1) = l − 3 log l + O(1), and Σλ² ≤ L^{−10−κ}. ✓
  * exp(−λ)λ^k/k! with k = ⌈cl⌉ gives L^{−(1−c+c log c)+o(1)}. The l^{−3c} factor is L^{o(1)}. ✓
  * The no-repeat correction is relatively k²Σλ²/(Σλ)² = o(1). ✓
* **Obstruction probability.**
  * For q ∤ r, the polynomial 4r²A²−r has discriminant 16r³ ≢ 0 (mod q), so Σ_A χ = −1. The number of A that do not
    obstruct is (q+z−1)/2 with z ≤ 2, giving ≤ 1/2 + O(1/q). ✓ q ∤ r holds because q > L^{10+κ} > B.
  * Conditioning on a mark reweights A ≡ 0 by O(1/q). ✓
  * The union bound over 2B trials leaves a saving of L^{κ−c log 2}. ✓
* **Transfer.**
  * Each term of the expansion has modulus A·∏q ≤ p^{α}·exp((k+J+1)L/l²) = p^{α+O(1/l)}.
  * The number of terms is ≤ |𝒬|^{(C+c)l} ≤ exp((C+c)L/l) = p^{o(1)}.
  * The completion error per class pair is the §4.1 error times Am. In total that is
    p^{o(1)}·A·E_old ≪ main·p^{−(γ−α−ε)}. Power saving ✓.
  * The Bonferroni width is (Σ1/q)^{k+J+1}/(k!(J+1)!). Relative to the exact-k mass this is
    L^{1+C−C log C+o(1)}, which beats any fixed log power for C large. ✓
  * Summing over the 2B (resp. O(B²)) trial values costs only a log power, which is absorbed. ✓
* **Squarefree cut.**
  * Unmarked q ∈ 𝒬 cannot have q² | h, since q | h would make q a mark.
  * Marked q: the cost is k/L^{10+κ}.
  * q ≤ L^{10+κ}: the cost is Σ1/q² ≤ .645.
  * q ∈ (exp(L/l²), p^ρ]: the cost is L^{I}·exp(−L/l²) plus a power-saving error.
  * q > p^ρ: the divisor bound gives a power saving.
  * Total ≤ .65 + o(1). ✓ Since h is squarefree, A is canonical and records are distinct pairs. ✓
* **Mass statements.**
  * Σ1/h = L^{3−I(c)+o(1)} over the L³ dyad triples. ✓
  * The outer-shell remark ≫ p^b L^{3−I+o(1)} follows in the same way. Its "B = p^b" clashes with "B = L^κ" (O3).
* **Sharp transition.** For r ≠ s with |r−s| ≤ 2B < q, the quadratics 4r²A²−r and 4s²A²−s have the distinct root sets
  A² ≡ 1/(4r) and A² ≡ 1/(4s), so their product is a squarefree quartic. Weil gives |Σχ| ≤ 3√q, so the joint survival
  is 1/4 + O(q^{−1/2}). ✓ Then E V² / (E V)² = 1 + O(2^k/B + k/√Q₀). Chebyshev gives P(V = 0) = o(1) when
  B/2^k → ∞, i.e. κ > c log 2. ✓ The scope sentence ("designated marks only") is correct.
* **Scope numbers.** I(1) = 0. I(4) = 4 log 4 − 3 ≈ 2.545 < 3, and 4 log 2 ≈ 2.773 > 2.7. ✓

## 3. §8 Proposition K and the remaining inequality

* **(8).** T − p/d − p/g = p(2dg+d+g)/(dg(dg−1)) and h = (dg−1)/(4pA²). Together these give
  h((p+T)/4 − θ) = (2+1/d+1/g)/(16A²) ≤ 1/(6A²). ✓
* **Off-centre records.** ‖(p+T)/4‖ = |r|/h ≥ (B+1)/h, so ‖θ‖ ≥ (B+5/6)/h > B/(2H) = ρ (h < 2H). This includes the wrap
  at r = h/2. ✓
* **Off-centre bound.** F ≤ (K sin πθ)^{−2} and K sin πρ ≥ 4 (from K ≥ 2/ρ and sin πρ ≥ 2ρ). Together they give
  −16^{−m} ≤ W_m ≤ 0. ✓
* **Central records.** K‖θ‖ ≤ (4+B/H)/(6B) ≤ .75/B. Hence W_m > 0 and W_m = 1 − O(m/B²). ✓
* **Fourier coefficients.**
  * The coefficients of W₂ are f + Δ²f/(4 sin²πρ), and K⁴Δ²f(n) = u(n+K)+u(n−K)−2u(n) (Δ²u = δ_K + δ_{−K} − 2δ₀). ✓
  * The bracket is negative exactly when |n| < 2K/3, where it equals 3|n|−2K. ✓
  * f ≥ 1/(24K) on that range: there are ≥ K/6 indices with both u ≥ K/2. ✓
  * The correction is ≤ 1/(8K³ρ²) ≤ 1/(32K), so the coefficients there are ≥ 1/(96K). ✓
* **Equivalence at m = ⌈log p⌉, κ > 1/2.**
  * The leakage is ≤ p·16^{−m} = p^{1−log 16} = o(1).
  * A central record contributes 1 − O(L^{1−2κ}).
  * Off-centre records cannot repeat, since h is squarefree and A is canonical. ✓
  * The cutoff is m(K−1)+1 = O(HL^{1−κ}) = O(H/L^{1.7}) at κ = 2.7. ✓
* **Optimum.** c₀ = 4.3191 solves I(c₀) = 3, so the limiting saving is c₀ log 2 − 1 = 1.9938. ✓
* **The scope caveats are honest.** Y still carries the d,g-dependent panel indicators (squarefree, exact-k,
  isolation). There is no lower bound for Y, and there is no claim of a fixed relative margin.

## 4. §10 Proposition E

* **Harmonic budget.**
  * Primes q | r (|r| ≤ p) number at most L/(10l). Their total odds are ≤ L^{1−10−κ}, which is negligible.
  * The pass odds are ≤ (1/2 + o(1/l))Σw. Since k·o(1/l) = o(1), the conditional survival is (1+o(1))2^{−k}. ✓
  * Weighting by 1/|r| over |r| ≤ p costs O(L). The squarefree conditioning loses a constant. Markov at L·l·2^{−k}
    discards an O(1/l) fraction. ✓
* **Exact test.**
  * With n = round(h/(2s)): |ns/h − 1/2| ≤ s/(2h) ≤ 1/4, so z ≤ 0, and n ≤ h/s. ✓
  * Each factor has nonnegative coefficients summing to 1. It equals 1 at integers and vanishes at ±s/h. ✓
  * The actual displacement is |r| ∈ S whenever r ≠ 0, by (5), including the tie s = h/2. ✓
  * The product has ≤ 2hJ+1 frequencies, so Cauchy gives a constant term ≥ 1/(1+2hJ) for the square. ✓
* **Coefficient dependence.** The note correctly says that the coefficients depend on (A,h), with no common
  coefficients per dyad. This is the price of E compared with K. The typical degree is 2hL^{1−c log 2+o(1)}, matching
  K's saving without the κ restriction. ✓

## 5. §9 stress data and finite statements

* **All 63 rows reproduced.** An independent implementation (`/tmp/z97x_opus/filt.py`, not committed) has its own
  smallest-prime-factor table, factorisation into canonical A and squarefree h, and nearest-j computation via exact
  integer rounding of (d+1)(g+1)/(16C). It uses its own Legendre/Jacobi tests for (6) and both (5) symbols, and the
  closed-form W₂ at the separated phase. It enumerates all ordered d rather than using g ≥ d weights.
  * The integer columns (raw/disc/both/isolated) are **identical**. kernel_sum and sum_inv_h agree to ≤ 1e−5 relative.
  * On every isolated record the replay also asserted that the actual |r| > B or r = 0, and that W₂ ≤ 0 off-centre
    and 0 < W₂ ≤ 1 at the centre.
* **Every quoted §9 sentence matches the data:**
  * 3361 B=1: 2 raw, 0 isolated central, 54 isolated.
  * 8813281 B=3: 88138 isolated, 6 raw, 0 isolated central.
  * 5212561 B=3: 16 → 0 by (6), 6 with (5), kernel ≈ 5.997.
  * 9601 B=1: 0 → 2.
  * B=8: no isolated central anywhere.
  * 121 is empty.
  * 4545 B=1: 34 isolated, 0 central.
* **Label upgrade possible.** The integer counts could be upgraded from "EVIDENCE (exact, one engine)" to CERTIFIED,
  with this replay as the independent check. The floats remain diagnostics.

## 6. Stress replays of K and E (all `ulimit -v 6000000`, `timeout 90`, one process, each ≤ 10 s)

* **W₂ coefficients.** I took K = 9…399, 512, 1000, 1023, 2048 and 4097, each at the worst ρ = 2/K and at an
  intermediate ρ.
  * All coefficients are ≥ 0, with min K·coef = 1.5e−6 > 0 in the far tail.
  * The 1/(96K) floor on |n| < 2K/3 holds.
  * The coefficients sum to 1.
* **(9).** I measured K√m·w_m(0) for m = 2…100 across six (B,H) pairs from (1,4) to (30,4096). All values lie in
  **[0.925, 0.980]**, consistent with ≍ 1/(K√m).
* **Pointwise sign test.** The range was H = 4…128, all admissible B and h ∈ [max(H,4B), 2H), shifts
  δ ∈ {0⁺, 1/(8h), 1/(6h)}, m ∈ {2,3,7}, and every off-centre r with B < |r| ≤ h/2.
  * There were **0 violations**.
  * The minimum of 16^m·W is −0.057, well inside the −1 bound.
* **E factor arithmetic.** For all 2 ≤ h ≤ 3000 and 1 ≤ s ≤ h/2, n = round(h/2s) gives |4ns−2h| ≤ h and ns ≤ h:
  0 violations.
* **E on actual rows.** I used 2521, 3361, 5569, 9601 and 23929, taking all odd primes of squarefree h as marks. This
  covered 1102 rows, 18 of them central. Evaluated at the exact (p+T)/4, the squared product equals the central
  indicator to within 7e−31.

## 7. Optional fixes (none required)

* **O1 (§7 local digits).** The count "A m ∏_{q|m,q∤A}(1−1/q)", and hence λ_q(A), holds for odd q only. For q = 2 ∤ A
  the factor is 1, so P(2|h) = 1/2. State it for odd m, or for q ∤ 2A. There is no downstream effect.
* **O2 (scope of "large").**
  * 𝒬 = (L^{10+κ}, exp(L/l²)] is **empty unless log p ≳ 7.5·10³** (κ = 1/2), or ≳ 10⁴ (κ = 2.7).
  * Even at log p = 10¹⁰, Σ_{𝒬}1/q ≈ 11 while l ≈ 23. The O(log l) and o(1) terms are therefore large at any
    conceivable size.
  * P, the transition, K-on-P and E are purely asymptotic. §9 tests only a finite analogue: all odd primes of h, no
    exact-k condition, no 𝒬.
  * Suggest one sentence in §7 or §9, and "astronomically large" in §0.
* **O3 (notation).**
  * In §8, k is both the mark count ⌈cl⌉ and the Fourier index in Y_m.
  * B is L^κ in §§7–10 and p^b in §§4–5. The outer-shell remark in P uses both.
  * K is the Selberg degree in §3 and the Fejér length in §8.
  * Rename locally.
* **O4 (P proof).** For any external use, the bounded-list/Bonferroni transfer should be written out: explicit J,
  explicit list count, and the error budget Am·E_old against α+3ρ < γ. For internal purposes the sketch is
  sufficient. I re-derived it above.
* **O5 ((9), bounded m).** The lower-bound argument for small m is terse. The numerics above confirm a constant
  ≈ 0.93–0.98.
* **O6 (§9 label).** "EVIDENCE (exact, one engine)" can become CERTIFIED for the integer columns, citing §5 of this
  review.

## 8. Not checked

* `NONCRT_POINTWISE.md` §9 itself (only its principle, re-derived here).
* The F2 sentence about the m = 8 discriminant beyond the algebra. I did verify 4r(16A²r−1) by hand.
* Explicit constants in the Brun/Bonferroni truncation and in (9) beyond the numerics.
* Any finite instance of the actual §7 panel: none exists at computable p (O2).
* The original `z97_lower_filter.py` was not rerun: its declared timeout is 180 s, over budget. All of its outputs
  were reproduced independently instead.
* No literature priority search.
* Lean: none.

**Recommendation:** accept §§7–10 with their current labels (PROVED relative to the stated classical inputs;
§9 EVIDENCE, or CERTIFIED per O6). Record them at export as WAVES-only (NULL/auxiliary). Apply O1–O3 at export if
convenient.
