# REVIEW_LOWER_R1C_OPUS — cross-lab hostile review of z97 LOWER R1c (b0074bf06..b6b20645d)

Reviewer: Claude Opus (cross-lab for Astra). **Assigned range: b0074bf06..b6b20645d**, one commit, `b6b20645d`
("group all Type II hits into two divisor tests and a separated signed comparison"). It changes:
* `notes/z97/LOWER.md`: §0, edits to §§7–9, and the new §11;
* `scripts/z97_lower_group.py`;
* `data/z97/lower/group.txt`.

Earlier reviews: `REVIEW_LOWER_OPUS.md` (§§1–6, at `bcafbda32`) and `REVIEW_LOWER_R1B_OPUS.md` (§§7–10, at `713d1fff4`).

Dependencies:
* `Z57_BFII.md` (2.15) and Lemma 1.0: Type II ⟺ 4abcd = a+b+pc.
* The classical Salié evaluation at p ≡ 1 (mod 4), with ε_p = 1.
* The Gauss sum.
* `data/z57/bfo/F4zeros.txt`, the list of 38 𝔊* (= F4) zeros.
* `data/z58/screens/star_prime_zeros.txt`.

## Verdict (summary)

* **Prior edits, including the O1 fix at q = 2: CORRECT.** Details in §1.
* **Grouping lemma (10)–(11), its converse and p∤M: CORRECT.** Details in §2.
* **Three-chart coverage of full Type II (§11.1): CORRECT.**
  * One of j, uv, c is ≤ P = ⌊p^{1/3}⌋.
  * The J chart is necessary and sufficient. So is the U chart.
  * G with M ≥ max(√Q, Q/P) contains every hit with c ≤ P.
  * Every central G record yields an ES identity of Type II.
  * Replayed: no Type II solution with c ≤ P is missing, at 15 primes (§6, R3).
* **Spacing and Theorem G (12)–(13): CORRECT.**
  * One H per rectangle works for all M, and t−θ ≤ 11/(64H).
  * Hits have H‖θ‖ ≤ 11/64; non-hits have H‖θ‖ ≥ 53/64.
  * F ≥ 3/5 on hits and F ≤ (16/53)² < 1/10 on non-hits.
  * The leakage bound behind (13) holds for p ≥ 17.
  * All of these were asserted per record in the replay.
* **(14): CORRECT.** Replayed end to end, as the signed sum −Σχ F^R against the dual with A_k, B_k, w(k), L_p (R2).
* **(15): CORRECT**, with one **minor misstatement of the frequency range (fix F1).**
* **(16): CORRECT** as a necessary condition, conditional on J and U both failing.
* **The 23041 counterexample to the unconditional open-panel positivity is reproduced exactly.** 23041 is indeed
  361 mod 840 and in the 𝔊*-zero list.
* **Controls: all 17 rows of `group.txt` are reproduced exactly by independent code.**
* **Required fix: F1 only** (a wording/quantitative slip, no mathematical consequence).
* **Labels and scope: appropriate.**
  * Theorem G: PROVED (elementary). (14): PROVED relative to Salié.
  * `group.txt`: EVIDENCE. It could be CERTIFIED for its integer columns, given this replay.
  * Positivity is explicitly open.
* **No ES claim, and none warranted.** Nothing is at CLAIMED level. Triage NULL and no STATUS delta are appropriate. A
  FRONTIER §6 one-liner is optional (see §5).

## 1. Prior edits

* **O1 (R1b), q = 2.** The count is now A m ∏_{q|m, q∤2A}(1−1/q), and λ_q(A) = (1−1[q∤2A]/q)/q. ✓
  * Hence λ₂ = 1/2, and the q^e rule gives P(2^e | h) = 2^{−e}. ✓
  * Empirical check at p = 1000033 with A = 1, 2, 3: P(2|h) = 0.494 / 0.513 / 0.479 and P(4|h) = 0.247 / 0.252 /
    0.246.
* **R1b O3.** B₀ = ⌊p^b⌋ is separated from the isolation radius B, and ν now indexes the Fourier variable in Y_m. ✓
  The K clash between §3 and §8 remains (harmless).
* **R1b O2.** §0 Scope reads "§7 is purely asymptotic (astronomically large inputs)". §9 now states
  L > (10+κ)l³. ✓
* **R1b O6.** The §9 integer columns are CERTIFIED with my replay cited. ✓
* **§0 Review line.** It accurately reflects both earlier reviews and marks §11 as unreviewed. ✓

## 2. Grouping lemma, (11) dictionary, p∤M

* **(10).** pC = 4xy−x−y = M(4Mab−a−b) with p∤M gives M | C and pn = 4Mab−a−b.
* **nt = Mab.** nT = n(x+y)/C = (x+y)/M = a+b, so 4nt = np+a+b = 4Mab. ✓ Hence t ∈ ℤ or ‖t‖ ≥ 1/n, with no
  squarefreeness needed. ✓
* **Central case with p ∤ M₀.** gcd(a₀,b₀) = 1, and a prime dividing n₀ and a₀ would divide b₀ by (10). So
  (n₀, a₀b₀) = 1. From n₀ | M₀a₀b₀ we get n₀ | M₀, hence M₀ ≥ √C. ✓
* **General central case.** T ∈ ℤ gives C | x+y. 4xy = C(p+T) gives C | xy. The valuation argument gives sv | x,y.
  Then 4vuw = p+j and u+w = cj with j = T > 0. ✓ The sign follows via d | cp+u, as in §2. ✓
* **Converse.** dg−1 = 4cv·cp, C = c²v, a = u, b = w, n = c, t = vuw ∈ ℤ. ✓ This matches `Z57_BFII` (2.15) with
  (a,b,c,d)_ET = (u,w,c,v).
* **p ∤ M.**
  * p | v would put p in all three denominators, so 4 ≤ 3, which is impossible.
  * Suppose p | c. Then u+w ≥ pj ≥ p. But j ≤ u+w ≤ 2uw gives p = 4vuw−j ≥ 2vuw, so u+w ≤ uw+1 ≤ p/2+1 < p,
    a contradiction. ✓
  * The same chain gives c ≤ u+w < p and 2vuw = (p+j)/2 ≤ p.

## 3. Charts and full Type II coverage (§11.1)

* **One small parameter.** With u ≤ w: uv·c·j = uv(u+w) ≤ 2uvw ≤ p. So min(j, uv, c) ≤ p^{1/3}, hence ≤ P. ✓
* **J chart.**
  * Necessity: z = vu² divides X², and vu(u+w) = vucj ≡ 0 (mod j).
  * Sufficiency: write z/X = u/w in lowest terms. Then w | X from z ∈ ℤ and u | X from X²/z ∈ ℤ, so uw | X.
    gcd(X,j) = gcd(p,j) = 1 gives j | u+w. ✓
* **U chart.** 4m(cp+u) ≡ p+4um (mod d = 4mc−1), and gcd(d,4m) = 1. Conversely, w = (cp+u)/d gives
  c(4mw−p) = u+w, i.e. (11) with j = 4uvw − p > 0. ✓ U is symmetric in the roles of u and w, which matters below.
* **G records.**
  * Hits with c ≤ P have d,g < 4pP and M = cv ≤ (u+w)v ≤ 2uvw ≤ p.
  * Q ≤ C ≤ (33/32)Q holds because 1.0201DG₀−1 ≤ (33/32)(DG₀−1) for DG₀ ≥ 2.8. The case Q = 1 forces C = 1.
  * With M ≥ max(√Q, Q/P) this gives n ≤ (33/32)·min(√Q, P), i.e. n ≤ H.
  * True hits satisfy M = cv ≥ √C ≥ √Q and M = C/c ≥ Q/P. ✓
* **Coverage replay (R3).** At 15 primes (17 … 23929), every solution of 4uvwc = u+w+pc with u ≤ w was enumerated.
  For each I asserted min(j,uv,c) ≤ P and uvcj ≤ p. Every solution with c ≤ P appears as a central G record in both
  orientations (**0 missing**). Every central record was turned back into an explicit ES identity (Fractions).

## 4. §11.2–§11.4: spacing, Theorem G, (14)–(16) — exact ranges and quantifiers

* **Spacing.**
  * t−θ = (2+1/d+1/g)/(16C) ≤ 1/(6C) ≤ 1/(6Q) ≤ 11/(64H), since H ≤ (33/32)√Q ≤ (33/32)Q. ✓
  * For any M in the rectangle, the record's n ≤ H, so non-hits have ‖t‖ ≥ 1/H. ✓
  * Hit bound: sin z/z ≥ 1−z²/6 at z = 11π/32 gives 0.8056² = 0.649 ≥ 3/5. ✓
  * Non-hit bound: F ≤ (4H‖θ‖)^{−2} ≤ (16/53)² = 0.091. ✓
  * H = 1 forces n = 1, so every record is a hit. ✓
* **(12)/(13).** Hits have χ = −1, and χ ≠ 0 always.
  * Leakage: N ≤ 2p(4pP)² ≤ 32p^{11/3}, so 32p^{11/3}·5^{−⌈8 log p⌉} < 10^{−10} at p = 17. Each hit contributes
    ≥ (6/5)^{23} ≈ 66.
  * The equivalence "J ∨ U ∨ (13) ⟺ Type II(p)" therefore holds for every prime p ≡ 1 (4) with p ≥ 17. ✓
  * The replay asserted (SR > 1/2) ⟺ hits on all 17 rows.
* **(14).**
  * The coefficients of F are (2H−|k|)₊/(2H)², and the R-fold convolution is supported on |k| ≤ R(2H−1). ✓
  * Fourier inversion on residue classes sums all lifts, so boxes longer than p are fine. ✓
  * The complete sum is the Salié sum S(r,s) = √p·χ(s)Σ_{z²≡4rs}e(z/p) for s ≠ 0 (ε_p = 1).
  * For s = 0 it is χ(r)√p. The case r = 0 ≠ s reduces correctly to χ(s)√p.
  * L_p(0,0) = 0: there is no main term. ✓
  * **R2:** the dual formula equals the direct signed sum to ≤ 2·10⁻¹⁴ for every (rectangle, M) group at
    (p,R) = (29,2), (37,3), (41,2), (53,2). The script's own `dual_check` verifies only the Salié evaluation.
* **(15).** Per record, −χF² − F/10 ≤ 0 off centre (F ≤ 1/10) and ≤ 9/10 at a hit. ✓
  * **F1 (required, minor).** The note says "angular frequencies <4P". F² has degree 4H−2, and H can be
    ⌊33P/32⌋ > P. This happens on the tested panels:

    | p | P | 4P | max H | 4H−2 |
    |---|---|----|-------|------|
    | 83449 | 43 | 172 | 44 | 174 |
    | 102001 | 46 | 184 | 47 | 186 |

    Replace with "≤ 4H−2 < (33/8)P". The same caveat applies to any "≤4P"-type phrasing for G. The "O(p^{1/3} log p)"
    claims are unaffected.
  * "Retaining the sign in (14) on the first term": correct. T₁ is the Kloosterman analogue, with a plus sign.
* **(16).**
  * If J and U both fail, every solution has j ≥ P+1, uv ≥ P+1 **and** wv ≥ P+1. The last uses the u↔w symmetry of
    U. ✓
  * Since min(j,uv,c) ≤ P, the solution has c ≤ P, so it is a G record with M = cv. ✓
  * j = p(d+g+2)/(dg−1), uv = pM(d+1)/(dg−1) and wv = pM(g+1)/(dg−1) are each decreasing in d and in g. (The
    numerators of the derivatives are −(g+1)², −(g+1) and −(d+1).) So the lower corner is the binding one, and (16) is
    necessary for a surviving hit. ✓
  * Quantifier: (16) restores equivalence **only conditional on simultaneous J,U failure**, as the note says. It
    filters (rectangle, M) groups by the corner inequality only; it does not certify individual records.
* **23041 and controls.** All quoted facts were reproduced:
  * 23041 ≡ 361 (mod 840). It is in `F4zeros.txt` (𝔊* = F4).
  * firstJ = 11, firstU = 1, 284 records, 28 central.
  * 4 open records, all with t ≡ ±1/4 and χ = −1: (539,18467,M=27), (1299,1419,M=5) and their swaps. None is central.
    Lopen = −1.516·10⁻⁴.
  * 23929 ≡ 409 (mod 840), outside 𝔐: 4 open records, χ = +1, t ≡ 1/2 or 1/3, Lopen = −2.82·10⁻⁵.
  * 3361: U fails, J succeeds at j = 3, and 2 open records are central, (99,679,M=5) in both orders.
  * 577: 14 central G records, against 0 for the §§1–10 height cut.
  * The 3361 example in §11.3: S₁ − N/10 = 3.99 − 8.5 < 0. ✓
  * The scoping is correct. The counterexample refutes only the **unconditional** "every nonempty open panel has
    S₂ − T₁/10 > 0", and at 23041 J and U succeed.

## 5. Additional observation (EVIDENCE, my scan; not a claim)

The conditional regime of (16) has **no instance** in a long range. With independent fast J/U tests I scanned all
primes p ≡ 1 (mod 4) with 17 ≤ p ≤ 3·10⁷ (928 777 primes). **None has J and U failing simultaneously.** So the
"remaining gap" of §11.4 (a lower bound for (14) given joint J,U failure) is untestable on actual primes up to
3·10⁷. Every tested prime is already covered by the two short divisor charts. This is consistent with ES
verification and says nothing asymptotically. It should not be summarised as "J ∨ U holds": that would be a
Type II ES statement (CONJECTURE at most). Suggestion (optional): add the scan range to §11.4 so that the conditional
statement is not mistaken for something exercised by data.

## 6. Independent replays (all `ulimit -v 6000000`, `timeout 90`, one process; each ≤ 40 s)

Scratch code is in `/tmp/z97x_opus/` (not committed) and was written without `z97_lower_group.py`.
* **R1, `group.txt`.** `grp97.py` enumerates records in two ways, and both agree.
  * Brute force over (M, d), with g found by CRT. The search is pruned only by C ≤ (33/32)PM and C ≤ (33/32)²M², both
    derived from n ≤ H.
  * The (n,a) divisor method.
  * Brute = divisor at all 15 rows with p ≤ 23929. The divisor method alone was used at 83449 and 102001.
  * J and U are re-implemented independently. t is computed exactly with Fractions. Every spacing and F bound is
    asserted per record.
  * **All 17 rows identical** in every column: P, firstJ, firstU, records, central, S₁, S₂, T, S₂−T/10, scaled S_R,
    Nopen, hopen, Lopen.
* **R2, (14) end to end** (above).
* **R3, Type II coverage** (above).
* **R4, the 2-adic λ check** (above).
* **R5, J/U simultaneous-failure scan to 3·10⁷** (above). A third J/U implementation agrees with R1 on the eight
  control primes.

## 7. Required / optional fixes

* **F1 (required, minor).** In §11.3, "(15) … with angular frequencies <4P" should read "≤ 4H−2 ≤ 4⌊33P/32⌋−2". The
  bound 4P fails at 83449 and 102001 on the tested panels.
* **Optional.**
  * Upgrade the `group.txt` integer columns to CERTIFIED, citing §6.
  * State the R5 scan range in §11.4 (no joint J,U failure ≤ 3·10⁷).
  * The script comment "compares all complete signed sums … with (14)" actually checks only the Salié/Gauss
    evaluation. My R2 covers the full identity.
  * Mention in §11.1 that U is symmetric in u↔w; (16) uses this for the wv bound.

## 8. Not checked

* The "exact finite additive Fourier tests of length ≤ 4P" for J and U (asserted, not replayed; they are only
  orthogonality).
* `Z60_DYNAMICS.md` §4, as cited for Salié (I used the classical evaluation and the R2 numerics instead).
* The F2 remark about numerator 8 beyond its algebra.
* Composite inputs.
* No asymptotic statement is made, so none was checked.
* The original script was not rerun as such: all of its outputs were reproduced independently.
* No literature priority search.
* Lean: none.

**Recommendation:** accept §11 with F1 corrected. Keep §11 as NULL/auxiliary: WAVES line only, no STATUS change. An
optional FRONTIER §6 one-liner could record that "common-divisor grouping gives an exact p^{1/3}-cutoff signed Salié
test of Type II, but unconditional positivity on J,U-open panels fails (23041, 23929), and joint J,U failure does not
occur ≤ 3·10⁷".
