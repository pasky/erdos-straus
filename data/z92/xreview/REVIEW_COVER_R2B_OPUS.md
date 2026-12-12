# REVIEW_COVER_R2B_OPUS — cross-lab hostile review of z92 COVER R2b (Astra)

Reviewer: Claude Opus (cross-lab).

**Assigned diff:** exactly `6a11691a4..fd0b43b7c`, a single commit `fd0b43b7c`.
- `notes/z92/COVER.md`: §0, label and wording fixes in §§6–8, and a new §9.
- `scripts/z92_cover_halves.py`: new.

I did not review uncommitted changes. I made no merges and spawned no descendants. I edited nothing except this report. Earlier reports: `REVIEW_COVER_OPUS.md`, `_R1B_`, `_R1C_` and `_R2_OPUS.md`.

**Overall verdict: ACCEPT** (no required fixes).
- Every §9 statement is correct as scoped: the setup, the converse, the exact sufficiency identity, the product-growth and consecutive-pair criteria, and the shifted-midpoint relation.
- The script's source enumeration is complete. An independent second engine reproduces every pressure-test number, including the 2521 negative.
- All of my R2 fixes (one required, one optional wording) and the earlier optional label upgrades are applied correctly.
- Nothing here is CLAIMED.

## 1. Setup and exact sufficiency (PROVED; re-derived)

**Setup.** Take a 2/p decomposition with u odd and v, w even. Put 2/p − 1/v = (2v−p)/(pv) = k/N in lowest terms.
- k is odd, because 2v − p is odd.
- N is even, because the reducing gcd is odd and v is even.

**Derived quantities.**
- 1/u + 1/w = k/N gives (ku−N)(kw−N) = N².
- d = ku − N is odd, positive (since 1/u < k/N), and ≡ −N (mod k).

**Converse.** Take an odd d | N² with d ≡ −N (mod k). Since (N,k) = 1, also N²/d ≡ −N.
- u = (N+d)/k is an odd integer.
- w = (N+N²/d)/k is even, because N²/d is even.

So the odd outputs at v correspond bijectively to the one-odd triples that contain v as an even coordinate.

**Equal square class.** Let d₁, d₂ be in the same square class and G = gcd(d₁, d₂). Then d₁ = GA² and d₂ = GB² with (A,B) = 1.
- GA²B² = lcm(d₁, d₂) divides N², so AB | N. Since AB is odd and N even, AB | N/2.
- G is a unit mod k, so A² ≡ B² (mod k).

**Exact sufficiency.** For *any* positive A, B with 2AB | N and k | A+B, put T = (N/(2AB))·((A+B)/k). Then

    1/(TA) + 1/(TB) = (A+B)/(TAB) = 2k/N = 4/p − 2/v,

so 4/p = 1/(v/2) + 1/(TA) + 1/(TB). Here v/2 is an integer because v is even. ✓

The identity does not need A, B to come from d's or W; those only *produce* candidate pairs. This is worth stating, because it makes the failure condition below transparent.

**Prime k ≡ 3 (mod 4).** Here A ≡ −B is equivalent to opposite Legendre signs of A and B, because (−1/k) = −1. ✓

## 2. Product-growth, consecutive-pair and failure conditions (PROVED)

**Prime power k.**
- √(d₁d₂) = GAB is an odd divisor of N².
- Its square is ≡ N² (mod k). The only square roots of N² modulo an odd prime power are ±N, since the unit group is cyclic.

**Case GAB ≡ −N.** Then GAB ∈ S_v. The map d₁d₂ ↦ √(d₁d₂) is injective, so if every product in C·C had its root in S_v, then |C·C| ≤ |S_v|.
- Hence m(v) > |S_v| forces some GAB ≡ +N.
- Then B/A ≡ GAB/(GA²) ≡ N/(−N) = −1, which gives the lift.
- Diagonal products d·d have root d ≡ −N and are harmless.

**Supporting bounds.**
- |C·C| ≥ 2|C| − 1 by ordering.
- For consecutive equal-class elements of S_v, the strict geometric mean lies strictly between them, so it is not in S_v. Its root is therefore ≡ +N.
- The prime-power guard is necessary: for composite k the square roots can differ in sign componentwise.

**Failure condition.** "At a hypothetical failure every prime-power fibre is closed under integral geometric midpoints of same-class pairs" is correct by the same argument. My engine found **zero** violations at every tested prime: at prime-power k, every non-lifting pair has its root in S_v.

**Shifted midpoints.** ρ = 2v/p in lowest terms is ≡ 1 (mod k).
- If p | v, the reducing gcd contains p, so ρ − 1 = k·(g/p).
- Otherwise p is a unit mod k, because p | k would force p | v. And 2v ≡ p (mod k).

With a ≡ b ≡ −N, W = (a/N)(b/N)^ε ρ^t ≡ 1.

**The 2521 example**, checked by hand:
- 2v − p = 219327 = 87·2521, so k = 87 and N = v = 110924.
- d = 1 gives u = 1275.
- W = ρ²/N² = (2/2521)².
- A + B = 2523 = 87·29 and 2AB = 10084 = 110924/11, so T = 319.
- This gives 4/2521 = 1/55462 + 1/638 + 1/804199, consistent with the note's "elementary shift" description.

## 3. Script `z92_cover_halves.py` (completeness and controls)

**Enumeration.**
- The smallest denominator ranges over x ∈ (p/2, 3p/2].
- Then (ky−n)(kz−n) = n² with k = 2x − p, n = px, and the smaller factor ≤ n.
- Every divisor of p²x² is D·m with D | x² and m | p². At x = p the duplicates are absorbed by sets.
- Sorting is enforced by y ≥ x.

**Parity.**
- An odd coordinate sum is equivalent to exactly one odd coordinate.
- Two or three odd coordinates are impossible, since then 2xyz is even while p(xy+yz+zx) is odd.

**Recording S_v.** Each even coordinate is recorded as v with d = K·u − N. So S_v aggregates every triple through v.

**Built-in checks.**
- Prime k is tested by trial division. k = 1 would pass vacuously, but it cannot occur for even v and p ≡ 1 (mod 4): 2v − p | pv forces v ∈ {(p+1)/2, p}, both odd. In any case `assert k>=3` guards the adjacency branch.
- In the adjacency branch the script asserts that consecutive same-class pairs at prime k have root ≡ +N.
- Each hit is asserted exactly in Fractions.

**Same-engine replay** (0.77 s): every row matches the note.
- The product-growth test (prime k) fires everywhere except 241, 409, 2521, 5569 and 9601.
- At 21841: v = 10926, k = 11, m = 6, |S_v| = 5.
- Prime-adjacent pairs are 0 only at 241 and 2521.
- At 2521: 141 values of v and 22 equal-class pairs, with no plain hit; only the shift exit.
- At 409 the plain hit lies at v = 210, k = 11.

**Independent engine** (`/tmp/r2b_ind.py`, SymPy; all 15 primes in < 6 s total). This engine computes every 2/p triple by a different route: it loops over the smallest denominator r and the divisors of (pr)². It then:
- builds S_v **from the definition**: all odd d | N² with d ≡ −N (mod k), for every even v occurring in a one-odd triple;
- asserts the parity facts;
- classifies square classes by factorization.

Results:
- **S_v matches the script exactly** (same v-set, same k, N and d-lists) at all 15 primes. The script's enumeration is therefore complete. Values of v with empty S_v cannot occur, by the converse.
- These match the script at every prime:
  - equal-class pair counts (13, 18, 22, 74, 108, 56 at 241, 409, 2521, 5569, 9601, 21841; likewise at the other nine);
  - adjacent and prime-adjacent counts;
  - prime-k expansion counts.
- The 409 adjacent pair is (8196769, 37638225) at v = 210, k = 11, as the note states.
- 2521: **0** equal-class pairs with k | A+B at *any* k, prime or composite, confirming the "still leaves 2521" statement. Extending the expansion test from prime to all prime-power k adds nothing at any tested prime.
- Every equal-class pair satisfies 2AB | N, and every pair with k | A+B satisfies the exact identity.

**Not replayed independently:** the shifted-relation search over −2 ≤ t ≤ 2. I covered it only by the same engine and by the hand check of the 2521 example.

## 4. Labels, scope, priority

**Labels.**
- PROVED (§9 algebra and criteria): correct.
- EVIDENCE (§9 pressure test): conservative. The pair, adjacency and expansion columns now have an independent second engine and may be marked CERTIFIED, citing this review. The shifted search stays single-engine.

**Scope.**
- The note explicitly gives no global lower bound on product growth.
- The 409/577/5569/9601 (★)-zero controls are actual inputs, and ES holds there (they are primes).
- The 8-versus-4 remark (AB | N/4 and v/4 would be needed) is Assessment and correct as an observation.

**Priority.**
- The pointers `notes/z91/AMPLIFY.md` §9, `notes/z84/EGYPT_DESCENT.md` and `notes/z86/ESCAPE.md` exist.
- I found no earlier repository use of the one-odd 2/p fibre or of the midpoint criterion (FRONTIER grep).
- I did not check external literature on doubling 2/p decompositions. This needs checking before any promotion beyond METHOD-CX.

## 5. Earlier fixes

- **R2 required fix:** the §0 Review field now cites R1c (ACCEPT) and R2 (ACCEPT), with "§9 none". ✓
- **R2 optional fix:** the shear wording for U is applied. ✓
- **CERTIFIED labels:** the §§6–7 tables and the §8 inverse are relabelled with correct citations. The 14-zero control and the modular sieve are kept as EVIDENCE. ✓
- **R1c optional fixes:** "Pin a prime p≡1 (4)" and the 409 non-hard control note are applied. ✓
- **Not applied (optional, harmless):** a positive control inside `z92_cover_inverse.py`, the all-negative-F remark, and the oddness remark.

## 6. Optional

- State in §9 that the T identity holds for any positive A, B with 2AB | N and k | A+B. The square-class and W mechanisms only generate candidates.
- Note that k = 1 cannot occur for even v.
- Upgrade the §9 pair, adjacency and expansion columns to CERTIFIED.

**Promotion.** Unchanged: one FRONTIER §6 METHOD-CX line. §9 may add this half-clause:

> one-odd 2/p fibres lift to ES via an opposite-root square-class collision (exact; product-growth and consecutive-pair criteria at prime-power k); 2521 has no such collision at any k, only an elementary shift exit.

No STATUS change.

**Not checked:**
- the shifted-relation search, by a second engine;
- primes outside the 15 listed;
- external priority.
