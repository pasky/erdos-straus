# REVIEW_LOWER_R2B_OPUS — final cross-lab hostile supplement, z97 LOWER R2b (b4471860f..694bdc64d)

Reviewer: Claude Opus (cross-lab for Astra).

**Assigned range: b4471860f..694bdc64d.** This is a single commit, `694bdc64d` ("bound low-defect winding coverage and
test a direct Type I crossing"). It touches only `notes/z97/LOWER.md`:
* §0;
* the O1–O3 edits in §12;
* the O2/O4 text in §12.3;
* the new §13 and §14.

**Earlier reviews:**
* `REVIEW_LOWER_OPUS.md`
* `REVIEW_LOWER_R1B_OPUS.md`
* `REVIEW_LOWER_R1C_OPUS.md`
* `REVIEW_LOWER_R2_OPUS.md` (at `27093e258`)

**Dependencies:**
* §11 (the J/U charts at P = ⌊p^{1/3}⌋, the U-symmetry);
* §12.2 (zero winding is impossible for k > 1);
* (17)/(18) from §12;
* the divisor bound τ(N) = N^{o(1)}.

`WINDMILL_REDUCTION.md` §6 is cited for (4x−p)(4y−p) = p²+4F. I checked that this is the Type I discriminant edge there.

## Verdict (summary)

* **O1–O4 prior edits: CORRECT.** O2's threshold v ≥ 1025 is exact; see §1.
* **§13 (19), every quantifier and estimate: CORRECT** as stated: p ∈ (X,2X], joint J,U failure, primitive (17) with
  a > 1, 2 ≤ k ≤ K ≤ X, any winding. This covers:
  * the size range (20) for m;
  * the 3×3 array;
  * the large-B lemma;
  * the four-product count;
  * the nonzero cleared numerator (21) for every s, with its denominators;
  * the residue count;
  * the dyadic and k sums;
  * uniformity in K.
* **Unit escape: CORRECT.** Every primitive Type II payment with (U,C₁) = 1 is presented as a payment from a primitive
  a = 1 row. Replayed on 116 solutions.
* **§14 Type I pivot: CORRECT.**
  * The identities, the range of F and the exact test (20a) hold.
  * The sign/parity lemma (needs p ≡ 1 mod 8) holds; exhaustive check, 0 violations.
  * Every number in the 3361/2521 trial is reproduced, both by the note's own snippet and by independent code.
  * The 3361 repair at F = 55 gives a valid ES identity.
* **Required fixes: none.** One optional precision note (O-a) and two cosmetic notes.
* **Labels, scope and interpretation: appropriate.**
  * (19) is PROVED (elementary + divisor bound).
  * The note correctly says (19) is a bound on what one *method* can pay. It is not a bound on joint failures unless a
    forcing step is proved, and it does not average its way to a solution at one p.
  * §14 is correctly labelled EVIDENCE (one engine; now independently replayed) and a falsifier, not a refutation
    under joint failure.
* **No ES claim, nothing CLAIMED-level.** NULL/WAVES-only.

## 1. Prior edits (my R2 O1–O4)

* **O1 (§12.1).** It now reads "every negative row of (17) **with j′=1**". ✓
* **O3 (§12.2).** "primitive iff (a,z)=1, since (a,4c)=1 and ab is odd". ✓
  * gcd(a,c) = 1 because c = (a²−1)/4.
  * b = (a²−1)z − a is odd.
  * (a,b) = (a,z).
* **O3 (§12.3).** "primitive iff v odd and (a,z)=1 … neither condition needed for the payment". ✓ This matches my R2
  brute force (0 mismatches).
* **O2 (§12.3).** P ≤ p^{1/3} < a^{5/3}, because p = a⁵ − a² − a − 1 − va² < a⁵. So P+1 < a^{5/3}+2. I checked
  (a(a−1)/16 − 2)³ > a⁵ exactly with Fractions:

  | a | v | holds? |
  |---|---|---|
  | 4085 | 1021 | **false** |
  | 4101 | 1025 | **true** |

  Monotonicity after dividing by a^{5/3} is clear. So "v ≥ 1025" is the exact onset on the progression. ✓
* **O4.** The prime member v = 69 (p = 1 630 787 653 849) is cited as EVIDENCE from my scan, below the threshold. ✓
* **§0.** The Review line is accurate. The Result summarises §§13–14 faithfully.

## 2. §13: (19) step by step

* **(18) ⇒ letters.**
  * W = (C₁p+U)/d and j = (U+W)/C₁ come from the U-chart reasoning (R1c).
  * J failure gives j > P. By the U-symmetry (§11.1), U failure gives both UV > P and WV > P. ✓
* **UVW ≤ p/2.** Use 4UVW = p+j together with j ≤ U+W ≤ 2UW ≤ 2UVW. ✓
* **C₁ ≤ p/(P+1)².** VW ≥ P+1 gives U ≤ p/(2(P+1)). Likewise W ≤ p/(2(P+1)). Then C₁ = (U+W)/j ≤ p/(P+1)². ✓
* **(20), lower end.** m = UC₁V ≥ UV ≥ P+1 > p^{1/3} > X^{1/3}. ✓
* **(20), upper end.**
  * m = UV(U+W)/j.
  * U²V ≤ U·UVW ≤ p²/(4(P+1)).
  * Hence m ≤ p²/(4(P+1)²) + p/(2(P+1)) ≪ X^{4/3}. ✓ (The note gives only the conclusion; this is the derivation I
    checked.)
* **3×3 array.**
  * A contingency table with the given exponent margins exists for each prime. ✓
  * Weight r_i + c_j, with rows (+1,−1,0) for (a,c,v) and columns (−1,+1,0) for (U,C₁,V). Then
    aC₁/(cU) = ∏B_i^i and ∏B_i = m. ✓
  * Every entry divides m, so it is a unit mod d = 4m−1. The congruence Uck ≡ aC₁ is therefore
    B₂²B₁ ≡ kB₋₂²B₋₁ (mod d). ✓
* **Large-B lemma.**
  * The difference is a **nonzero** multiple of d, by §12.2 (k > 1). So it has absolute value ≥ d.
  * Hence k·max_{i∈{±1,±2}}B_i³ ≥ d ≥ 4Y−1. That is, B_s ≫ (Y/k)^{1/3}, with s ≠ 0 automatically.
  * The note's later "s = 0" case is therefore harmless redundancy.
* **Four-product count.** The other four products multiply to m/B_s ≪ Y^{2/3}k^{1/3}. The number of ordered 4-tuples
  with bounded product is ≪ Z^{1+ε}. ✓
* **(21) and its denominators.**
  * ∏B_i = m ≡ 1/4 (mod d), so B_s ≡ (4∏_{i≠s}B_i)^{−1}.
  * Substituting gives 4^{−s}∏_{i≠s}B_i^{i−s} ≡ k (mod d).
  * The denominators (powers of 4 and of B_i | m) are units mod d. So d divides the cleared numerator N.
  * N depends only on s, the four products and k, **not on B_s or d**. This is exactly what makes the divisor bound
    usable. ✓
  * |N| ≤ (4m)^{O(1)}·k = X^{O(1)} uniformly for k ≤ K ≤ X. ✓
* **Nonzero numerator.** N = 0 ⟺ aC₁/(cU) = k(4m)^s over ℚ.
  * **s = 0:** this is the zero-winding equality, impossible.
  * **s ≥ 1:** C₁ = 4kc²vU(4m)^{s−1}, so a = m/(cv) = 4kcU²V(4m)^{s−1}. Then k | a, contradicting (a,k) = 1. ✓
  * **s ≤ −1:** kU = 4va²C₁(4m)^{−s−1}. With (va,k) = 1 this gives va² | U | cva, so a | c, contradicting (a,c) = 1
    when a > 1. ✓ This is the only use of a > 1.
* **Counting.**
  * d | N gives X^{o(1)} choices of d, hence of m and B_s.
  * The labels (a,c,v,U,C₁,V) number ≤ τ₃(m)² = X^{o(1)}.
  * p ≡ −U/C₁ (mod d) with p ∈ (X,2X] gives ≤ 1 + X/d values.
  * Per dyad and k: X^{o(1)}k^{1/3}(Y^{2/3} + XY^{−1/3}).
  * By (20), Y^{2/3} ≤ X^{8/9} and XY^{−1/3} < X^{8/9}.
  * O(log X) dyads, and Σ_{k≤K}k^{1/3} ≪ K^{4/3}, give (19). ✓
* **Uniform K.** The implied constant depends on ε only. K ≤ X is used exactly once, to keep log|N| ≪ log X. ✓
* **Interpretation.** X^{8/9+4η/3} = o(X) iff η < 1/12. ✓ The note states clearly that this is conditional on an
  unproved forcing step and is not a density bound on failures. ✓
* **Replays.**
  * The §11 G-panel rows at 8 primes ≤ 9601 contain **no** collision with a > 1, k ≥ 2.
  * So I generated collisions as follows:
    * all primitive (17) rows with 2 ≤ k ≤ 6, j′ < 60, a ≥ 2, at the primes p ≡ 1 mod 4 below 1500. This gave
      5 257 rows and 11 collisions.
    * 495 collisions from the §12.2/§12.3 families, with v odd and gcd(a,z) = 1.
  * On all 506 collisions I verified the following, all exactly:
    * the array margins;
    * ∏B_i = m;
    * ∏B_i^i = aC₁/(cU);
    * the congruence and its nonequality;
    * k·maxB³ ≥ d;
    * for **every** s ∈ [−2,2], that N ≠ 0 and d | N.

## 3. Unit escape

* **The presentation.** Take a primitive Type II payment with (U,C₁) = 1. Set g = (U,4), a = 1, v′ = U/g,
  k = 4C₁/g, c′ = gC₁V. Then:
  * kU = 4v′C₁ and d = 4c′v′ − 1 = 4UVC₁ − 1;
  * ckU/C₁ = 4c′v′ = d+1, so ckp ≡ −1 (mod d);
  * b = (ckp+1)/d > 0 and 4c′v′b − 1 − b = c′kp.
* **Coprimality.** (k,v′) = gcd(4/g, U/g) = 1 by the choice of g, and (k,b) | 1. ✓ It is a genuine primitive (17)
  row: M₀ = c′v′, gcd(n₀,M₀) = c′, k = n₀/c′.
* **Replay.** On 116 primitive Type II solutions with (U,C₁) = 1, at 9 primes ≤ 23041, I verified integrality, the
  (17) shape and primitivity (M₀ = c′v′, gcd(n₀,M₀) = c′, n₀/c′ = k), and the (18) congruence.
* **Interpretation.** The conclusion is correct: rows with a = 1 already contain every such payment, so excluding them
  is necessary for (19) to say anything.
* **O-a (optional).** With a = 1, s ≤ −2 is not excluded either: kU = 4vC₁(4m)^{t−1} can hold for large k. The
  hypothesis a > 1 of (19) covers this, and the phrase "the one place" refers to the whole s ≤ −1 branch. But the
  "Unit escape" paragraph discusses only s = −1. One clause would make it complete: "(for s ≤ −2 the a = 1 identity is
  also not excluded; a > 1 is assumed throughout)".

## 4. §14 Type I pivot

* **Basic identities.**
  * F = kS − B² = 4xy − p(x+y). ✓
  * B is maximal with the parity of S, so (B+2)² ≥ kS and F ≤ 4B+4. ✓
  * The third denominator is pxy/F. ✓
* **(20a).** F | xy ⟹ F | pS ⟹ F | S (since p ∤ F). With F | S, xy/F = (1+p(S/F))/4, which is integral iff
  S/F ≡ 3 (mod 4). ✓ x and y are prime to p. ✓
* **Sign lemma.**
  * q = p+2k−2B > 0 because 2B < 2√(k(p+k)) ≤ p+2k. Also q ≡ 3 (mod 4).
  * (4x−p)(4y−p) = p²+4F. gcd(q,F) = 1. (−F/q) = 1.
  * If F | S, every prime of D divides B, S and x. So q ≡ −p mod each of them, and (D/q) = (p/D) = (D/p).
  * Hence (F/p) = −(2/q)^e. ✓
  * Odd F: F | S already forces (20a). ✓
  * Even F at a payment: x and y are both even, so q ≡ 7 (mod 8). ✓
  * e = 1 converse: 2xy = D(1+pS/F) gives D | xy, and x,y even gives F | xy. ✓
  * p ≡ 1 mod 8 is used for (2/p) = 1. This is stated as "hard prime".
  * **Exhaustive replay** over all primes p ≡ 1 mod 8 below 700, all k < 2p and **all** B of the right parity with
    F > 0, p ∤ F:
    * payment ⟺ (20a);
    * payment ⟹ (F/p) = −1 (100 payments);
    * 4 ∤ F with F | S and (F/p) = −1 ⟹ payment (63 cases).
    * **0 violations.**
* **The trial at 3361 and 2521.** I ran the note's snippet as given, and also independent code. All of the following
  agree:
  * **3361, the minimum.** The minimal negative first crossing (k < p) is F = 17 at k = 182, B = 803, S = 3543 with
    S ≡ 7 (mod 17). The nonresidues ≤ 17 are {11,13,17}.
  * **3361, the q-lists.** The q ≡ 3 (mod 4) factors of p²+4F are {3,15}, {11} and {3,39,163,2119}. Only q = 2119 gives
    S < 2p.
  * **3361, the repair.** q = 39 gives S = 74103 = 17·4359, with 4359 ≡ 3 (mod 4).
  * **2521.** The minimum is F = 19 at k = 460, B = 1171. q ∈ {7,1099}, and both give S ≡ 17 (mod 19).
  * **2521, smaller nonresidues (my addition).** The nonresidues 11 and 17 below 19 do not pay with any q either. They
    are not k < p crossings, so this is consistent.
  * **3361, the later crossing.** k = 3184, B = 4565, F = 55 gives S = 6545 = 119·55, with 119 ≡ 3 (mod 4) and
    (55/3361) = −1. Then (x,y) = (990,5555), and 4/3361 = 1/990 + 1/5555 + 1/336066390 exactly.
* **Scope.** J succeeds at 3361 and U at 2521, as in `group.txt`. The note's statement that this is not a refutation
  under joint failure is correct. ✓

## 5. Optional / cosmetic

* **O-a** (above): mention s ≤ −2 in the unit-escape paragraph.
* **Equation labels.** (20) in §13 (the range of m) and (20a) in §14 are unrelated. Consider renaming one of them.
* **(20) upper bound.** The note states only m ≪ X^{4/3}. Adding the one-line derivation (U²V ≤ U·UVW ≤ p²/(4(P+1)))
  would make every estimate explicit.

## 6. Replays (all `ulimit -v 6000000`, `timeout ≤ 88 s`, one process; scratch code in `/tmp/z97x_opus/`, not committed)

* **`s13.py` and `s13b.py`** (§13; < 2 s): the 506 collisions and the 116 unit-escape presentations.
* **`s14.py`** (§14; 3 s): the 3361/2521 data, the ES identity, and the exhaustive lemma check.
  * An earlier, unbounded-size attempt (p < 2000, k < 3p) was killed by `timeout` at 88 s with no output. It was
    rerun at the reduced size.
* **The note's own snippet** (< 1 s): output identical to the claims.
* **O2 exact cube test** (< 1 s).

## 7. Not checked

* An asymptotic or analytic check that (19) is sharp. This is not claimed.
* Any J/U-failure instance: none exists ≤ 3·10⁷ (R1c scan), so (20) was checked by derivation only.
* `WINDMILL_REDUCTION.md` §6 beyond its identity.
* No literature search on comparable power-saving exceptional-set bounds.
* Lean: none.

**Recommendation:** accept §§13–14 as written. Optional O-a can be applied at export. The LOWER note stays NULL,
WAVES-only, with no STATUS or FRONTIER change.
