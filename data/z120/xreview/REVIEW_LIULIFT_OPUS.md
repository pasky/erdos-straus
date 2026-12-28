> Independent Opus 5.5 review of the z120 pin `4e3cc6b04` (2026-12-28 UTC). Line numbers and verdicts refer to that pin.

# Cross-lab review: z120 `LIULIFT.md` §§0–4, 6–7 (Theorems A, B, D; §1 algebra; §7 controls)

**Pin:** `4e3cc6b047020fe0d9c099e9e07c006f458b6d96`, worktree checked at that commit.
**Scope:** `notes/z120/LIULIFT.md` §0 (first block only), §1, §2 (Theorem A and the return/lift), §3 (proof of A), §4 (Theorem B), §6 (Theorem D and the least-gcd corollary), §7 (finite controls), plus `scripts/z120_liulift.py` as far as it serves §7. I read Liu II (`25677214.md` §§6.1–6.3) as an interface and for priority.
**Reviewer:** Opus (Claude), cross-lab reviewer of Astra-authored work. I only read and inspected; I made no edits to the repository. Scratch files are in `/tmp/rv120/`.

## Verdicts

| Item | Verdict | Severity of issues found |
|---|---|---|
| §1 Type I parametrization (1), necessity of eligibility, rederivation of Liu II Thm 6.1, the 17/13 example | **ACCEPT** | cosmetic |
| Theorem A (§§2–3): two-sign launch supply at every p | **ACCEPT** | none of substance |
| Lift lemma, return identity (3) (§2) | **ACCEPT** | cosmetic |
| Theorem B (§4): one prime-square twist for the whole small spectrum | **ACCEPT** | none of substance |
| Theorem D (§6): uniform-H, exact gcd, twisted and fixed-g branches | **ACCEPT** (mathematics) | — |
| D corollary (least Type I gcd = q(p)) and the §0 STATUS delta | **ACCEPT-WITH-FIXES** | local (form/priority), not mathematical |
| §7 table and numerator-8 nulls | **ACCEPT**; now replayed by an independent second engine | — |

I found no fatal problems and no averaging leak. The pointwise statements (A at every p; B and D at every fixed p in the twisted branch) depend only on deterministic lower bounds at the actual input. Averaging is used only for the input that is explicitly sampled.

## Derivations rechecked from scratch

### §1
- **Equation (1) and its converse.** I re-derived 4gABC = n(A+B)+C, fB = nA+C, hC = A+B and fh = 4gA²+1 (via fhC = A(f+n)+C). For the converse, B is integral because f is coprime to 4gA, which follows from f | 4gA²+1. Pairwise coprimality, (gABC, n) = 1 and full gcd g all follow.
- **Smallest denominator.** If f < n then gAC is strictly the smallest denominator.
- **Type I at a prime is clean.** If p ∤ x, y and p^k ∥ z, comparing p-adic valuations in 4xyz = p(x+y)z + pxy forces k = 1. So "least Type I gcd" in §6 ranges over all Type I solutions, and the §1 necessity argument covers them all.
- **Necessity of eligibility.** χ(f) = 1 because every prime of f divides 4gA²+1. Since f ≡ −n (mod 4g), χ(n) = −χ(1)·… = −1, which gives (−g/p) = −1 for n = p or ps².
- **Rederivation of Liu II Thm 6.1.** Checked the reciprocity step (f₁f₂/A) = (r₁/f₁)(r₂/f₂) = −1 (using A ≡ 1 mod 4), the choice of s, and (4gAf, n) = 1.
- **Quaternion check.** I only spot-checked it (it is not a dependency). With i² = −nB/C and j² = −nA/C, the element i/B + j/A + Cij/(nAB) squares to −(nA+nB+C)/(ABC) = −4g. Correct.

### §2 Theorem A statement, the return and the lift
- **Identity (3)** holds as a rational identity, given x = gac, 4x = p+t and t | 4ga²ℓ²+1. The third denominator times ℓ² is integral: pxℓ² + gc² ≡ gc²(4ga²ℓ²+1) ≡ 0 (mod t). If ℓ ∤ c, the reduced denominator is exactly ℓ². I checked (3) exactly on all 8 table rows.
- **Sign lemma.** For t ≡ 3 (mod 4), (−pt/ℓ) = 1 ⇔ (ℓ/t) = (p/ℓ), by Jacobi reciprocity. I also brute-forced 3000 random cases with no failure.
- **s ≠ p.** This holds because s ≡ 1 (mod 4g) gives χ_g(s) = 1 = −χ_g(p). Correct.
- **Exact gcd.** ℓ ∥ p+t gives (A, C) = 1, and ℓ ∤ g because g ≤ L² < ℓ.

### §3 (proof of A)
- **Index structure.** Every prime of t splits and exceeds W > g, so (t, 2gp) = 1. p ∤ a, since otherwise p | t, impossible for an inert p. r ≠ p by χ_g.
- **At most one event per r** (in both the prime and the unit model). From ℓ mod r we get a ≡ ±a₀ (mod r), and a² < r makes a unique. (4) then fixes d mod a, and d < a. The note's own sentence (§3, "a² < r gives a uniquely") is right.
- **Mean (6).**
  - Inclusion–exclusion gives the moduli 4gac′; they are distinct for fixed d because a is squarefree.
  - Σ_{c′|a} μ(c′)/φ(4gac′) = 1/(aφ(4g)) ✓.
  - The class −n₀/d forces r ≡ 3 (mod 4) and χ_g(r) = 1, using χ_g(−1) = −1 and χ_g(n₀) = −1 ✓.
  - BV with partial summation for Σ 1/(r−1) over (Z^u, Z^{2u}] gives O(L^{1−B}). BV is needed at every y ≥ Z^u, and the moduli are ≤ Z^{3b} ≪ Z^{u/2} ✓.
  - Siegel–Walfisz applies because the conductor is ≤ 4g ≤ 4(log W)^{2/ν} ✓.
  - Parity: the product twisted by (−1/w) has positive factors for w > 3. Mertens truncation: the weighted mean of log d is ≤ 2 log U, so d > Z^{b/4} = U^{25} carries at most ≈ 8% of the weight ✓.
  - The a-sum is ≫ L·φ(N)/N ≫ L/log L ✓.
- **Factorial moments, prime → unit model.**
  - Q ≤ Z^{3uK} = Z^{0.03} lies within the BV range for ℓ ~ Y ≥ √Z.
  - B_Q ≤ τ(Q)^{O(1)} Σ V_t^K, with at most 2^{ω(Q)} joint classes.
  - Moment bound: Σ_{T<t≤2T} V_t^{4K} ≤ T ∏(1+Σ(e+1)^{4K}w^{−e}) + Z^{4Kb}, uniform in n₀. It needs Z^{4Kb} = Z^{0.04u} ≤ T ✓.
  - Two Cauchy–Schwarz steps, with BT's E(Q) ≪ 1/φ(Q), give O(L^{−B/2+O_K(1)}) ✓.
- **Unit model → independent model.**
  - A shared prime w | d_i, d_j forces a_i ≡ ±a_j (mod w). Since a > Z^{b/2} > w², the constrained a-sum saves 1/w. The diagonal a_i = a_j is a single term of size ≤ Z^{−b/2}, so it is harmless. In the independent model the saving comes from ∏φ(d_i) ≥ φ(D_*)φ(w) ✓.
  - Total overlap error L^{O(1)}/W ✓.
- **Markov step.** Rosenthal gives centered K-th moment ≪ (1+M)^{K/2}. The factorial-moment comparison transfers it with error M^K·L^{−B}. Markov at M/2 then gives fraction ≪ (L^{0.9ε}/log L)^{−K/2}, enough for the union over at most 2L² pairs (σ, g) ✓. Count: M/2 ≫ L^{2−ε/10}/(g log L) ≥ L^{2−ε/3}/g ✓.
- **Uniformity.** I traced each input (BT, BV max over classes, the V_t moment, φ(N)/N with p dropped when p > Z^b). None depends on p ✓.

### §4 (Theorem B)
- **One success per ℓ.** t ≡ −ps² (mod ℓ) with t < ℓ fixes t, and then a is fixed. So N is a sum, over ℓ, of Bernoulli variables that are independent conditionally on the small residues; ℓ > 4gZ^{2b} does not divide any small modulus.
- **Weights.** The weight (1+(−pt/ℓ))(1/ℓ−1/ℓ²) is correct.
- **Upper bound on Λ.** It uses only BT and the upper bound in (5), which holds for arbitrary n₀ (needed because CRT residues need not come from primes) ✓.
- **Lower bound on Λ.** It is deterministic at each prime s: A at n₀ = ps² with sign σ(ℓ) = (p/ℓ), restricted to good ℓ. This needs A's pointwise two-sign bound, not a first moment ✓. The good ℓ have reciprocal mass ≥ log 2 − O(L^{1−D′}) ✓.
- **Transfer to integers.** Expanding with individual periods ≤ Z^{O(k)} gives error Z^{O(k)}/S. The order of choices (ε′, K, then k, then δ) is consistent, because A's constants do not depend on δ ✓.
- **Exceptional fraction.** (g L^{−2+3ν}(log L)²)^k with ν = ε′/10 gives the power saving L^{−0.7ε′k}. Summing over g is fine ✓.
- **Collision bound.** Intensity at a fixed t is ≪ Z^b τ(t)/φ(t) ≤ Z^{b−u+o(1)}. Pair sum ≤ max_t I_t · Σ_t I_t ✓.

### §6 (Theorem D)
- **Linear branch.** At every prime p in the interval, Λ(p) is bounded below using only (5)–(6) and the j = 1 BV comparison, with partial summation of 1/ℓ − 1/ℓ² over the dyads. This needs no shared-d saving, as claimed ✓.
- **Growth checks**, with L = U^{(1+α)/3} and k = U^{(2−α)/3−η}:
  - kL = U^{1−η} = o(U), so the transfer error is Z^{O(k)} = H^{o(1)} ✓.
  - kM_*/m² ≪ U^{−η}·L^{3ν}(log L)² ≤ U^{−η/2+o(1)} ✓.
  - k/m ≪ U^{−η+ν(1+α)/3}·log L → 0 ✓.
  - The centered moment [C(kM_*+k²)]^k is standard (Bernstein). Markov gives (U^{−c})^k ≤ e^{−2k}, and the union over g ≤ U^α is absorbed ✓.
- **Markov is applied at the actual mean.** Every prime zero of N has |N − Λ(n)| ≥ m with Λ(n) ≥ m, and the count runs over all integers n of the interval. So there is no leak ✓.
- **Interval location.** Nothing depends on where the interval sits (only CRT on p, and BV in ℓ). The "any H consecutive integers" claim is therefore genuine ✓.
- **Fixed-g branch.**
  - With a constant W, the a-sum is ≫_g L·φ(d)/d, which turns the d-weight into Σ 2^{ω(d)}/d ≫_g L. This gives m ≫_g L² and M_* ≪_g L².
  - With k = cL² and c small, the transfer exp(O(cU)) ≤ H^{1/2} works and the Markov base is < e^{−1}, giving exp(−c_g U^{2/3}) ✓.
- **Twisted branch.** It correctly requires A's two-sign pointwise bound (as in B) ✓.
- **Corollary.**
  - For p ≡ 1 (4), eligibility is (g/p) = −1, so the least eligible g is q(p). Smaller gcds are excluded by §1.
  - The case q(p) > √U is confined to unit-square classes modulo ∏_{2<w≤√U} w = e^{O(√U)}, a fraction ≤ 2^{1−π(√U)} = exp(−c√U/log U).
  - Taking α = 1/2 balances the two exponents (min of (2−α)/3 and α) ✓.

## Replays (independent engine, written by me)
I wrote my own enumerator (in `/tmp/rv120/ind*.py`, not the author's). It reduces 4/n − 1/x to M/N and runs over all divisors of N², a different route from the script's `square_divisors(x)`·{1,p,p²} trick. One process, `ulimit -v 1800000`.
- **§7 table, all 8 rows:** my counts match exactly — #solutions 4/8/15/9/23/15/44/42; exact-g in I: no/no/yes/yes/no/no/yes/no; common levels {103}, ∅, {11}, ∅, ∅, ∅, ∅, {167}. Also confirmed for each row: (3), the twisted Type I triple at ps² with full gcd g, the Type II companion when ps² ≡ 1 (mod t), the soluble sign, and ℓ ∥ ps²+t.
- **19441 return:** (4902, 738758, 2507889) solves 4/19441 and is Type II ✓.
- **Numerator 8:** no solutions at 131 or 241 ✓. The gcds at 241 are {1, 3, 11, 31, 33, 63}, all odd, matching the F2 screen ✓.
- **17/13 example:** (A,f,C,B) = (3,7,40,1237) gives a clean Type I at 2873 with gcd 6; the Type I gcds at 17 are only {3, 5} ✓.
- **§1 necessity and parametrization, brute force:** 1837 Type I solutions at all primes p ≡ 1 (4) below 1200 and at n = 17·3², 13·5², 29·7², 5·11². Every gcd is eligible, and every solution is recovered by (1) with f = 4gAC − n > 0 ✓.
- **Control for D's corollary:** for primes p ≡ 1 (4) below 4000, least Type I gcd = q(p) at 258/269. All 11 failures have q(p) ∈ {3, 7, 11, 13}. This is consistent with an almost-all statement but says nothing about the asymptotic ranges.
- **Author's script:** I also ran it (well under a second at `ulimit -v 1800000`) and it reproduces its printed table. So §7 can now be recorded as CERTIFIED with two engines (author's script plus this reviewer's enumerator), for the table and the numerator-8 nulls only.

## Required fixes

1. **Priority, local but required before any STATUS promotion** (§0 lines 8–9; §6 "Comparison", line 304). Liu II Theorem 6.2 (`25677214.md` l.897, proof l.1089) already states, unrefereed, that "for almost every prime p≡1 (mod 8) the least Type I gcd equals the least quadratic nonresidue", with log-power exceptions on progressions in dyadic ranges. The note says "No external priority claim" and its §6 Comparison mentions only Liu's "log savings". It never says that the qualitative equality itself is Liu's. A STATUS reader would take the equality as new. The new content is:
   - (i) the stretched-exponential exception count exp(−(log H)^{1/2−η}), and exp(−c_g(log H)^{2/3}) for fixed g;
   - (ii) intervals of length H at any location, independent of the size of p;
   - (iii) the sample p ≡ 1 (4) rather than 1 (8) (correct, since (−1/p) = 1).

   **Fix:** add "quantitative strengthening of Liu II Thm 6.2 (log-power, p≡1 (8))" to the §0 STATUS delta and to §6.
2. **Triage class** (§0 line 8). Under AGENTS.md §3 this is a RECORD-type improvement of an existing (preprint) bound rather than a HEADLINE. If Liu II counts as a published record, the gate needs two cross-lab reviews. The orchestrator should decide. Whether it clears the STATUS test at all ("would a number theorist reading only STATUS miss it?") is a judgement call. I lean toward a §1 entry of at most two lines.
3. **§1 line 36, cosmetic.** "so A is larger and not p" gives the wrong reason: being larger than max(M, f₁, f₂) does not rule out A = p. The right reason is A ≡ 1 (mod 4g), so χ_g(A) = 1 ≠ χ_g(p), as in Liu. Also, "use 1 mod f₁ too for the second" is unexplained. In Liu it only serves Linnik's bound on the second prime; say so or drop it.
4. **§0 Result sentence, cosmetic scope.** Add "for eligible g ≤ (log Z)^{2−ε}, a set that may be empty". §7 already notes that for Z = p^δ, A's spectrum can be vacuous when q(p) is large. Even under GRH (q ≤ 2 log² p), nonvacuity is not guaranteed at the cutoff (δ log p)^{2−ε}.
5. **§6, cosmetic.** In the linear branch, state explicitly that the lower bound on Λ uses BV with the maximum over y ≤ 2Y in each dyad (partial summation of 1/ℓ − 1/ℓ²). It is implicit now. Optionally, record the α-optimization min((2−α)/3, α) → α = 1/2 that gives the exponent.
6. **§0 label line.** After this review, change "§7 CERTIFIED (one engine)" to "two engines: author script plus independent reviewer enumeration (table, numerator-8 nulls)". §11's large-p certificates remain one engine.

## Residual uncertainty and what I skipped
- **Inherited inputs, used as interfaces and not re-proved:** Bombieri–Vinogradov, Brun–Titchmarsh, Siegel–Walfisz (ineffective), Linnik, Rosenthal/Bernstein moment inequalities, Mertens and PNT. I checked that each is used within its range (moduli versus level, conductor versus log W). Liu II was used only for the statement of Thm 6.1 and Thm 6.2 and for priority. I did not verify Liu's proofs.
- **Constants:** I tracked dependencies (K from (D, ε); k before δ in B; c small in fixed-g D), not explicit numerical values. The asymptotic ranges cannot be tested numerically at these exponents (u = 1/(100K)).
- **Skipped as assigned:** §5 (C and the §5.2 corollary), §§8–13 (E–I, second and third passes, the §11 certificates). In §0 I reviewed only the first Result block and the screens, not the second- and third-pass paragraphs. I did not review the §2 remark on z82 CAP_TO_ES pivots, or the §7 references to REMDESC trap provenance.

**Bottom line:** I found no mathematical gap in A, B or D as stated. The proposed STATUS item needs the Liu II priority correction (fix 1) and a triage/gate decision (fix 2) before promotion. It is an almost-all / short-interval result at sampled primes, not a statement at every p and not ES.
