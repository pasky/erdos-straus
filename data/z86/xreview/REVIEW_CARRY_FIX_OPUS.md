# Follow-up hostile review (Opus) — z86 CARRY §3 repair and §0

* **Assigned commit:** `8b7ded4db` (read via `git show 8b7ded4db:notes/z86/CARRY.md`; diff against `a1c2bd49c`).
  Only `notes/z86/CARRY.md` changed for CARRY (12+/6−); `scripts/z86_carry*.py` unchanged. Prior review:
  `data/z86/xreview/REVIEW_CARRY_OPUS.md`.
* **Scope of this audit:** the changed parts only: §0 Result/Review, the §3 statement, Dickson clause and Correction
  block, the proofs *B≤3, I*, *B≤3, II*, the *A≤3, I* constant, and the §5 citation.
* **Verdict:** **repair is correct.** Every constant and divisibility was re-derived by hand and stress-tested. The
  six-form Dickson system and its mod-16/mod-47 refinement are admissible. No required fixes, only optional wording
  below. Scoped promotion of §3 (I unconditionally per input; II with the extra prime or outside (B,w,m)=(3,2,1)) is
  warranted as BARRIER-SCOPED.

## 1. Line-by-line checks

**B≤3, I.** 0 < 2j−(B+1) < 2j holds (j ≥ 3, B+1 ∈ {2,4}). So |jL+s| < 2jv, giving |L| < 2v + s/j ≤ 7H/3 (v | r, so
v ≤ H). From (2), d ≤ |R| ≤ 4|L|+2s < 34H/3, and since |L| ≥ 1, |g| ≤ |d−2v| ≤ max(d,2v) ≤ 34H/3.
sk = rB−L gives k ≤ 3H+|L|; A = k−gr/v gives A ≤ k+|g|H. Hence p < 3A ≤ 16H+34H² ≤ 50H² ≤ 1000H². ✓

**A≤3, I.** B−b ≥ (p+2)/3 − (p+1)/6 > (p−1)/6, so |g| ≥ v(p−1)/(6H). ✓ The rest is unchanged and was checked
before.

**B≤3, II** (v = 1, W = 4w, b = Wum−1, d = Wu²).
* G | d−2 (gL = d−2) and G | b−B (B−b = gs). ✓
* u(b−B) − m(d−2) = 2m − u(B+1). ✓
* (B+1)(b−B) − Wm(u(B+1)−2m) = 2Wm² − (B+1)² = Φ (= 8wm² − (B+1)²). ✓
* Δ = u(B+1)−2m = 0 gives u | 2m, hence u | 2. Then u = 2 would force m = B+1 even, contradicting (m,u) = 1, so
  u = 1. The note's "since (m,u)=1, vanishing would give u=1" compresses this; it is correct.
* The B = 1 and B = 3 eliminations (p+1 = (4w−1)c and 2p+1 = (8w−1)c) are verified as before. G ≤ |Δ| ≤ 6max(u,m). ✓
* Φ = 0 ⇔ 8wm² = (B+1)² ⇔ (B,w,m) = (3,2,1). Then k = u+c and x = 2uc, so 8p+1 = (8u−1)(8c−1), both factors ≥ 7 and
  ≡ 7 (mod 8). If P = (8p+1)/9 is prime, then 9P ≡ 9 (mod 64) gives P ≡ 1 (mod 64). The divisors 1, 3, 9, P, 3P, 9P are
  1 or 3 mod 8, which rules out the case. ✓
* Wum = Gs + B + 1 ≤ GH + 4. ✓
* **u ≤ m:** G ≤ 6m gives Wu ≤ 6H + 4/m ≤ 10H. Then G ≤ Wu²−2 < Wu² and |L| = (Wu²−2)/G ≤ Wu² ≤ (10H)²/4 = 25H². ✓
  (Φ is not used here, so the stated exclusion of (3,2,1) is only needed when u > m; harmless over-exclusion.)
* **u > m:** u ≥ 2 and G ≤ 6u give Wm ≤ 6H + 4/u ≤ 8H.
  * |Φ| ≤ max(2Wm², 16) ≤ max(2(8H)²/4, 16) = 32H². ✓
  * u/m ≤ (|Φ|H+4)/(Wm²). If Wm² ≥ 8, this is ≤ 2H+1. If Wm² = 4, then |Φ| ∈ {4,8} and the bound is ≤ 2H+1. So
    the bound is ≤ 5H. ✓
  * |L| ≤ Wu²/G = (u/m)(Wum/G) ≤ (u/m)(H+4/G) ≤ 5H(H+4) ≤ 25H². ✓
* **Conclusion:** k ≤ 3H + 25H² and A ≤ k + 32H³, so p < 3A ≤ 9H + 75H² + 96H³ ≤ 180H³ ≤ 1000H³. ✓

**Stress test** (own script, no primality used). It covers II with w ≤ 12, u < 200, m < 50, k < 500, anchors B ∈ {1,3},
and excludes Δ = 0, k = A and b = B. It asserts every divisibility above plus G ≤ 6max(u,m), Wum ≤ GH+4, k ≤ 3H+|L| and
A ≤ k+GH: no failure. The worst ratios against the claimed constants were:

| quantity | worst observed | claimed bound |
|---|---|---|
| Wu/H | 1.92 | 10 |
| Wm/H | 3.93 | 8 |
| G/H², u ≤ m | 0.77 | 25 |
| G/H², u > m | 1.80 | 32 |
| u/(mH) | 0.99 | 5 |
| \|L\|/H² | 0.04 (u ≤ m), 1.00 (u > m) | 25 |
| p/H³ with Φ ≠ 0 | 3.6 | 1000 |
| p/H³ with Φ = 0 | 373 within this range, unbounded | excluded case |

**Dickson clause.**
* At p = 2520t+1 the six forms are 2520t+1, 840t+1, 1260t+1, 1680t+1, 630t+1 and 2240t+1. They are distinct, equal 1
  at t = 0, and I checked that they equal p, (p+2)/3, (p+1)/2, (2p+1)/3, (p+3)/4 and (8p+1)/9.
* p ≡ 1 (mod 2520) loses nothing: with p = 840t+1, the forms 280t+1 and 560t+1 already force t ≡ 0 (mod 3), so 9 | 8p+1.
* Under the refinement t is even, and all six coefficients are even, so all six forms are odd.
* Mod 47 with p ≡ −4, the forms are −4, −2/3, −3/2, −7/3, −1/4, −31/9, all units. Each prime ℓ ∉ {2,47} is
  unconstrained. Computationally the refined system is admissible at every prime below 200.
* The k = 47 hit is unchanged: p+47 ≡ 0 (mod 16) gives 4 | x, and 47 | p+4.
* Explicit refined example: p = 3805905601, with all six forms prime, p ≡ 1 (mod 16) and p ≡ −4 (mod 47) (sympy
  `isprime`).

**Correction block and §0.** The Correction block cites the right certificate. "(B,w,m)=(3,2,1)" correctly identifies
the excluded case, and the §0 wording "extra prime condition for all anchors" is accurate. The §5 citation of
GEOM_LATTICE Thm 1 (I.b) has been added.

## 2. Optional remarks
1. None of the §4 adversaries (266401, 471241, 2031121, 322030801) has (8p+1)/9 prime, and neither does the
   counterexample 24685201. However, none of the four adversaries has any factorization 8p+1 = (8u−1)(8c−1) with
   both factors 7 mod 8 (checked over all divisors). So the bound still applies to them through the proof's actual
   condition, Φ = 0 being impossible.
   * Suggestion: state the exception as "8p+1 has no factorization into two factors ≡ 7 (mod 8)", which is exactly
     what the proof uses.
   * Keep "(8p+1)/9 prime" as the Dickson-friendly sufficient condition.
   * Alternatively, add 3805905601 (or another six-prime example) as a certified instance.
2. The note could spell out the u = 2 sub-case of Δ = 0 in one clause.
3. The Review field should also cite this follow-up.

## 3. Not checked
I did not re-audit unchanged sections; the first review covers them. There is no second engine for the stress test
beyond my own script, and the A≤3 II proof (unchanged) was not re-run.
