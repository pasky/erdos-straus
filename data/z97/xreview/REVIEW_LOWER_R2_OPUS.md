# REVIEW_LOWER_R2_OPUS — cross-lab hostile review of z97 LOWER R2a (b6b20645d..b4471860f)

Reviewer: Claude Opus (cross-lab for Astra). **Assigned range: b6b20645d..b4471860f**, a single commit:
`b4471860f`, "transfer a defect-four family by a growing winding and correct the frequency bound". It touches only
`notes/z97/LOWER.md`: §0, three edits in §11, and the new §12. No scripts or data changed.

Earlier reviews:
* `REVIEW_LOWER_OPUS.md` (§§1–6),
* `REVIEW_LOWER_R1B_OPUS.md` (§§7–10),
* `REVIEW_LOWER_R1C_OPUS.md` (§11, at `d8d317007`).

Dependencies:
* §11 (10)–(11), reviewed earlier;
* `Z57_BFII.md` Lemma 1.1, used for (18);
* `notes/z91/HEIGHT.md` §8: at a t=3 failure every divisor of K and B=(3p+1)/4 is 1 mod 3 (checked against source);
* `Z59_CONV2.md` §4: equation-scaling transports, cited only for the kp-vs-p caution.

## Verdict (summary)

* **F1 frequency fix and finite labels: CORRECT.** Details in §1.
* **(17) defect form and its sign rule (p/d) = −(k/d): CORRECT.** Replayed on 1007 actual rows.
* **§12.1 (k ∈ {2,4}, a = 1 → (★) witness; k = 3, j′ = 1 → Type I): CORRECT.** Both integral identities replayed.
* **§12.2 (no zero-winding collision; the adjacent-shift "iff"; the C/M₀² = 4 exclusion): CORRECT.** Brute-forced.
* **§12.3 (bound v < t₀(1+1/E); the E = 1, t₀ = v family and its payment): CORRECT.** Brute-forced and replayed.
* **Cuts and interpretation: CORRECT as stated.**
  * The illustration's "eventually" sets in late: all cuts hold from **v = 1025 (a = 4101, p ≈ 1.2·10¹⁸)**. See O2.
  * The note's interpretation is properly hedged. The payments are integral identities on parametric families. They
    are not a positive source at an arbitrary prime, and the family's source rows are not shown to occur under joint
    J,U failure.
* **No required fixes.** O1–O4 are optional precision notes.
* **Labels and scope are appropriate.** The new §12 items are PROVED (elementary), and §0 now says the payment "does
  not force positivity at an arbitrary prime".
* **No ES claim; nothing at CLAIMED level.** NULL/WAVES-only, as before.

## 1. F1 fix, labels, prior-review citations

* **(15) range.** It now reads "≤4H−2≤4⌊33P/32⌋−2". ✓ This matches my R1c table (max degree 174 at 83449, 186 at
  102001).
* **`group.txt`.** "CERTIFIED integer columns by independent Opus replay, R1c §6; kernel values floating
  diagnostics". ✓ Accurate.
* **Script description.** "checks the Salié/Gauss evaluation at p=17,41; Opus R1c R2 covers (14) end to end". ✓
* **Scan citation.** "no joint J,U failure among the 928777 primes p≡1 mod 4 in [17,3·10⁷] (EVIDENCE, reviewer scan
  only)". ✓ The count and range match my scan (8 975 + 48 045 + 871 757).
* **U-symmetry sentence (my optional R1c note).** Added correctly. ✓
* **§0 Review line.** Accurate. It marks §12 onward as unreviewed. ✓
* **§0 Result.** It drops the O(p^{1/3} log p) phrasing in favour of "two short divisor charts" plus the winding
  statement. That is a fair summary.

## 2. (17) and the sign rule

* **(17) itself.** From (10) with (M,n) = (M₀,n₀) = (cv,ck): 4cvab − a − b = pck, so c | a+b. Write a+b = cj′. Then
  4vab = kp + j′. ✓
* **Coprimality.**
  * (a,b) = 1 by maximality of M₀.
  * (n₀,ab) = 1 by (10), so (k,ab) = 1.
  * c = gcd(ck,cv) forces (k,v) = 1.
  * Also (a,c) | b, so (a,ck) = 1. §12.2 uses this.
* **Defect.** t = M₀ab/n₀ = vab/k is reduced, so k is the exact denominator. ✓
* **Sign rule.**
  * db = 4cvab − b = ckp + a, so d | ckp + a. ✓
  * gcd(k,d) = 1, since q | k, d would give q | a.
  * (−ac/d) = −1 because d ≡ −1 mod 4ac.
  * Hence (p/d) = −(k/d). For p ≡ 1 mod 4, (d/p) = (p/d). ✓
* **Replay (A).** On all 1007 distinct pairs from the §11 G panels at 193, 409, 577, 2521, 3361, 4201, 5569, 9601,
  23041 and 23929 (with p∤M₀), I asserted:
  * the shape (17), all four coprimalities, d = 4cva − 1 and t = vab/k;
  * d | ckp+a;
  * the equivalence (p/d) = −1 ⟺ (k/d) = 1. It held on every row (496 of them negative).

## 3. §12.1

* **k ∈ {2,4}: shape.** k | 4vab − kp = j′, so j′ = kz. ✓
* **k = 2: parity.** v is odd, and with a = 1, d = 4cv − 1. So (2/d) = 1 ⟺ d ≡ 7 mod 8 ⟺ 2 | c. ✓
* **The (★) witness.** b = ckz − 1 and p = 4vb/k − z = (4cv−1)z − u, with u = 4v/k, w = z, v₁ = ck/4. Then
  4v₁uw − u − w = p. ✓ This is the c = 1 line with j = u+z, uv₁ = cv and wv₁ = ckz/4. So joint J,U failure forces
  u+z > P and cv > P, as stated. ✓
* **The (★) witness, replay.** Every negative a = 1, k ∈ {2,4} row in the panels gave a valid (★) triple and an ES
  identity (only 1 such row occurs in the panels).
* **Interpretation.** The note correctly says this route is circular as a source: it reads backwards from a witness.
* **k = 3, j′ = 1: the Type I identity.** With X = vab = (3p+1)/4 and s = (a+b)/3,
  1/(av s) + 1/(bv s) = 3/X and 1/(pX) + 3/X = (1+3p)/(pX) = 4/p. ✓
* **k = 3, j′ = 1: negative rows have 3 | c.** (3/d) = 1 with d ≡ 3 mod 4 gives (d/3) = −1, i.e. d ≡ 2 mod 3. Since
  3 ∤ va, 3 | c = a+b. ✓
* **k = 3, j′ = 1: replay.** I enumerated **all** primitive rows at every prime p ≡ 1 mod 4 below 6·10⁴:
  * there are 97 252 rows (j′ = 1, all factorisations X = vab with (a,b) = 1);
  * 42 716 of them are negative;
  * **every negative one has 3 | c**, and the Type I identity holds on all 42 716 exact Fractions. Incidentally,
    3 | c ⟺ negative on this set.
* **The HEIGHT cross-check.** If B = (3p+1)/4 is prime, then B ≡ 1 mod 3 and a+b ∈ {2, B+1}, both ≡ 2 mod 3. That matches
  HEIGHT §8, where all divisors of B are 1 mod 3 at a t=3 failure. ✓
* **Wording (O1).** The sentence "At k=3 every negative d in (17) satisfies this hypothesis" is true for every
  j′ (3 | c always). But the Type I formula itself needs j′ = 1 (more generally j′ | X). Suggest "every negative row
  with j′=1".

## 4. §12.2

* **(18) produces (11).** Take UVC₁ = cva with Uck ≡ aC₁ (mod d). Then d = 4UVC₁ − 1. Since p ≡ −a/(ck) (mod d), we get
  C₁p + U ≡ (Uck − aC₁)/(ck) ≡ 0. So W ∈ ℤ, and U-chart reasoning gives (11). ✓
* **Zero winding is impossible.** Suppose Uck = aC₁. Then (a,ck) = 1 gives U = aU′ and C₁ = ckU′. So kU′²V = v,
  hence k | v, contradicting (k,v) = 1 with k > 1. ✓
* **The adjacent shift (k=4, t₀=1, E=1).**
  * 1/(4c) ≡ va (mod d), so the target is va². ✓
  * U = va(aC₁ − 4c) + 1 = va+1. ✓
  * The "iff" chain: gcd(C₁,c) = 1, so C₁ | va. va+1 | c gives C₁ ≡ −v (mod va+1). The unique candidate in [1,va] is
    va+1−v. It exceeds va/2 for a ≥ 2, so it divides va only if v = 1. That gives c = (a²−1)/4 and
    V = (a−1)/4 ∈ ℤ ⟺ a ≡ 1 mod 4. ✓
  * **Brute force (B):** a < 90, v < 40, c < 4000 gives **0 mismatches** with the predicate (22 integral cases).
* **Family identity.** b = (a²−1)z − a and p = (a³−a−1)z − a². The letters U = a+1, W = az−1, C₁ = a, V = (a−1)/4 with
  j = z+1 satisfy U+W = aj, 4UVW = p+j and 4UVC₁ − 1 = d. ✓ Replayed for a ≡ 1 mod 4, 5 ≤ a < 200, z < 30, with ES
  Fractions.
* **Exclusion.** C = c²kv = 4c² and M₀ = c, so C/M₀² = 4. Every §11 record has C ≤ (33/32)Q ≤ (33/32)M² and M ≤ M₀, so
  C/M₀² ≤ 33/32. The "never" claim is therefore correct. ✓
* **Primitivity (O3).** The family's source row is a primitive (17) row only when gcd(a,z) = 1:
  * gcd(a,b) = gcd(a,z), and b is odd;
  * the ES identity itself needs no primitivity;
  * p is odd iff z is even.

## 5. §12.3

* **Necessary bound.**
  * U = vaE + t₀. ✓
  * C₁ | vaE: from vaE = va²C₁ − 4t₀cva and C₁ | cva (no coprimality with c is needed). ✓
  * va² = D + 4t₀VU and vaB = D + 4t₀²V, with B = a − 4t₀VE > 0. ✓
  * D | vaE gives D | 4t₀²VE. ✓
  * Hence va ≤ 4t₀²V(E+1) < at₀(1+1/E), using 4t₀VE < a. ✓
  * **Brute force (D):** a < 40, v < 25, c < 150, all C₁ | cva, t₀ ≤ 7. All 21 admissible solutions satisfy
    vE < t₀(E+1). **0 violations.**
* **E = 1, t₀ = v family.**
  * a = 4vV+1, and c = (a²−1)/(4v) = 2V(2vV+1) ∈ ℤ. ✓
  * d = 4cva − 1 = a³ − a − 1. ✓
  * 4vab = 4p + 4z, and b, p > 0. ✓
  * The payment C₁ = a, U = v(a+1), W = az − v, V = (a−1)/(4v), j = z+v gives U+W = aj, 4UVW = p+j (both sides equal
    a³z − a²v − az + v) and 4UVC₁ − 1 = d. ✓ Also aC₁ − 4cv = 1 = E. ✓
  * **Replay (E):** 2340 parameter triples (v < 13, V < 6, z < 40): all identities and ES Fractions hold.
* **Signed-source vs composite-family ranges (O3).**
  * The **payment identity** holds for every positive (v,V,z), composite or not.
  * The source sign is always negative in the Jacobi sense: p ≡ −va² (mod d) and (−v/d) = −1. gcd(p,d) = 1 always.
  * The source is a **primitive defect-4 row** (M₀ = cv, k = 4) **iff v is odd and gcd(a,z) = 1**. Brute force:
    0 mismatches over 2340.
  * p ≡ 1 mod 4 is extra. For example, the illustration choice V = 1, v ≡ 1 mod 4, z = a²+1 gives it.
  * The note states the identity "for arbitrary positive v, V, z", which is correct. It should add the primitivity
    condition wherever the family is read as a source row of (17).
* **The illustration.** Replayed exactly for v ≡ 1 mod 4. The asserted structure holds for all v tested:
  * c = a+1, n = 4(a+1), p ≡ 1 mod 4, (a,b) = 1, vab odd, χ = −1, t ≡ 3/4 (the quarter turn);
  * the exact identities of the three (16) ratios with z, va/4 and vb/4.
* **Cut thresholds (O2).** The cuts hold only from fairly large v:

  | cut | holds from |
  |---|---|
  | G-record with n ≤ H ≤ P | v = 5 |
  | paying parameters z+v and UV = (a²−1)/4 above P | v = 17 |
  | the (16) lower-corner test | v ≈ 1001 |
  | all three unrounded ratios > P+1 | v = 1025 (a = 4101, p ≈ 1.16·10¹⁸) |

  The binding one is va/4 ≈ a²/16 > P ≈ a^{5/3}, i.e. a^{1/3} ≳ 16. So "eventually" means p ≳ 10¹⁸. That is within
  the note's hedge, but worth stating.
* **Primes in the sequence.** The illustration sequence does contain primes: 326 of the v < 20000 terms are prime
  (Miller–Rabin), e.g. v = 69 gives p = 1 630 787 653 849. So the hypothetical source does occur at actual primes p ≡ 1
  mod 4. I did not test J/U there (P ≈ 10⁶). As the note says, nothing shows joint J,U failure.
* **Interpretation.** The paying solution has C₁ = a ≤ P, so it is itself an ordinary central G record (c ≤ P). The
  payment is a *different* record from the quarter-turn source, so it does not come from the source's Fejér peak. The
  note states exactly this. ✓ The "transfer" is an algebraic identity linking a negative off-centre row of a parametric
  family to a hit. It is not a mechanism that produces a source at a prescribed prime. The note's closing "no reason
  is known why even one such source must exist" is the correct reading.

## 6. Optional notes

* **O1 (§12.1).** "every negative d in (17)" should be "every negative row with j′=1" (or with j′ | X). This is where
  the Type I formula applies; the 3 | c conclusion itself holds for all j′.
* **O2 (§12.3).** State the onset of the cuts in the illustration: all (16) ratios > P+1 from a ≈ 4100
  (p ≈ 1.2·10¹⁸). The paying parameters exceed P from v = 17.
* **O3 (§§12.2–12.3).** The source row is a primitive (17) row iff gcd(a,z) = 1 (§12.2), and iff v is odd and
  gcd(a,z) = 1 (§12.3). The ES identities need neither condition.
* **O4.** The illustration sequence has prime members (e.g. v = 69). This could be mentioned to avoid the impression
  that it is purely composite. It is still not evidence of any J,U failure.

## 7. Replays (all `ulimit -v 6000000`, `timeout ≤ 90`, one process; scratch in `/tmp/z97x_opus/`, not committed)

* **`s12.py`** (83 s), all exact:
  * (A) 1007 actual G-panel rows;
  * (B) the 12.2 "iff" brute force;
  * (C) 12.2 family identities;
  * (D) the 12.3 bound brute force;
  * (E) 12.3 family identities, sign and primitivity "iff".
* **`k3.py`** (8 s): all k=3, j′=1 rows for primes below 6·10⁴. Sign ⇒ 3 | c, and the Type I identities.
* **`illus.py`** (< 1 s per run): the illustration sequence, its exact (16) ratios and its cut thresholds.
* **Primality scan** of the illustration for v < 20000.

## 8. Not checked

* `Z59_CONV2.md` §4 beyond its statement.
* J/U behaviour at the large prime members of the illustration.
* Whether more general windings (E > 1) admit families. The note poses this as open.
* No literature or priority search for the parametric families. The note makes no priority claim.
* Lean: none.

**Recommendation:** accept §12 as written (PROVED, elementary). The optional O1–O4 can be applied at export. Keep the
LOWER note WAVES-only (NULL), with no STATUS or FRONTIER change required.
