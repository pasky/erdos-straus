> Independent Opus 5.5 review of the z120 pin `4e3cc6b04` (2026-12-28 UTC). Line numbers and verdicts refer to that pin.

# Cross-lab review: z120 `LIULIFT.md` Theorem D (§6), linear, fixed-g and least-nonresidue branches

**Pin:** `4e3cc6b047020fe0d9c099e9e07c006f458b6d96`. Fresh worktree; I read files and ran scratch scripts in `/tmp/rev_liulift/`, nothing else.
**Scope:** `notes/z120/LIULIFT.md`:
- §6, Theorem D (lines 286–304): the untwisted ("linear") branch (8), the fixed-g branch, and the least-nonresidue corollary.
- The dependencies: §1 (parametrization (1) and the eligibility criterion), §3.1 (equations (4)–(6)), the first-moment part of §3.2, and the model/transfer step of §4.
- The comparison with Liu II, Theorem 6.2 and §6.3, plus §§9.1–9.6, in cache `25677214.md`.

**Skipped / UNCHECKED:**
- D's twisted branch (input ps²).
- Theorems A–C and E–I, except where D uses them.
- §7's script `scripts/z120_liulift.py` (not a dependency of D).
- External literature beyond the cache.

## Verdict

| Item | Verdict |
|---|---|
| D, linear branch (8): every eligible g ≤ U^α, exceptions O(H exp(−U^{(2−α)/3−η})) | **ACCEPT-WITH-FIXES**: local or cosmetic fixes only; no gap found |
| D, fixed-g branch: O_g(H exp(−c_g U^{2/3})), t ≤ exp(U^{1/3}) | **ACCEPT-WITH-FIXES**: local fix (an explicit absolute transfer constant) |
| Least-nonresidue corollary: O_η(H exp(−U^{1/2−η})) | **ACCEPT** |
| D, twisted branch | **UNCHECKED** |
| The note's comparison with Liu II, and its HEADLINE triage | **Needs revision**: the prior-art statement is incomplete (Liu §9.5 already has the same mechanism) and the triage is overstated; details in §4 |

I found nothing fatal. The analysis is sound as far as I can follow it, relying on BV, BT, Siegel–Walfisz, PNT and Mertens as standard inputs. The weakness is in how the novelty is presented, not in the mathematics.

## 1. Algebraic interface (§1), with independent controls

**Realization direction.** Take A = aℓ and f = t in (1). The required properties follow from the tests:
- C = (p+t)/(4gaℓ) is an integer, from (4) and ℓ | p+t.
- (a, C) = 1, from the second test in (4).
- (ℓ, C) = 1 holds exactly when ℓ ∥ p+t.
- (4gAt, p) = 1, because p > 2Z exceeds every parameter.
- t | 4gA² + 1 is the root test.

Then B = (pA+C)/t, A, B, C are pairwise coprime, and the triple is (gAC, gBC, pgAB). Its full gcd is g·gcd(AC, BC, pAB) = g. The proof of this is in §1, line ~31. The offset satisfies t < p, so x = (p+t)/4 is the smallest denominator.

**Necessity direction.** Any Type I solution at p with full gcd g has (−g/p) = −1. Every prime of f divides 4gA²+1, so it splits in ℚ(√−g); f ≡ −p (mod 4g); and χ_g(−1) = −1. I checked this derivation.

**Independent controls** (my own scripts, exact arithmetic, single process, ulimit −v 1.8 GB):
- **Exhaustive enumeration.** For all 707 primes p ≡ 1 (mod 4) with 5 ≤ p < 12000, I enumerated every 4/p solution, using x ∈ (p/4, 3p/4] and the divisors of B².
  - The Type I full gcd g was eligible every time: 0 violations of (−g/p) = −1.
  - The least Type I gcd equalled q(p) at 684 primes. At the other 23 (e.g. 41, 89, 241, …, 9049), the least gcd was larger than q(p), never smaller.
  - This is consistent with D, but says nothing about the asymptotics.
- **Realization sample.** I took 181 random instances of (p, g, a, t, ℓ) satisfying (4), the root test and ℓ ∥ p+t, with p near 10⁵ and g < 30. Each one gave a valid triple with gcd exactly g.

## 2. Linear branch: the analytic checks

**Parameter exponents.** I recomputed them (proof at lines 294–300):
- With L = U^{(1+α)/3} and k = ⌊U^{(2−α)/3−η}⌋:
  - kL = U^{1−η} = o(U), so the transfer cost Z^{O(k)}/H is H^{−1+o(1)}. ✓
  - For g ≤ U^α: kM_*/m² ≍ k·g·L^{−2+3ν}(log L)² ≤ U^{−η}·L^{3ν}(log L)². The condition 3ν < η/2 makes this tend to 0. ✓
  - k/m ≪ U^{−η}·L^ν·log L → 0. ✓
- The bound U^α ≤ L^{2−ε} is equivalent to α ≤ 2 − ε(1+α), so it can be met for small ε. ✓
- Siegel–Walfisz uniformity in §3.1: log W = L^ν = U^{(1+α)ν/3}, so the conductor bound 4g ≤ 4U^α is a fixed power of log W. ✓ (This is ineffective; the label says so.)

**The model is legitimate:**
- **Moduli are coprime.** The small moduli 4ga² have all their primes ≤ Z^b < √Z < ℓ, so conditioning on the small residues leaves n mod ℓ² independent and uniform across the ℓ's.
- **At most one index per ℓ.** t ≡ −n (mod ℓ) with t < ℓ fixes t. The factorization t = dr with r > d recovers d and r. Finally a² ≡ a′² (mod t) with a² < Z^{2b} < t forces a = a′.
- **So the count is Bernoulli.** Given the small residues, the count is a sum of independent Bernoulli variables indexed by ℓ, with means s_i(n)(1/ℓ − 1/ℓ²).
- **Moment bound.** [C(kΛ + k²)]^k with C absolute: I re-derived it from E e^{v(B−p)} ≤ exp(pv²) for |v| ≤ 1, then the two-sided tail, then integration. It is the same inequality as Liu II §9.5.
- **Uniform upper bound.** M_* comes from BT in the r-sum (modulo 4ga only) and the ℓ-sum, with Σ 1/φ(a) ≪ L. It is valid for all n, which is what the averaged model moment needs.

**No averaging leak.** The lower bound Λ(p) ≥ m is deterministic at every prime p > 2Z with χ_g(p) = −1:
- The BV errors in (6) and in the ℓ-sums are maxima over residue classes, so they are uniform in p.
- The V_t(p) multiplicity is controlled by the V_t moment bound, uniformly in n.
- So at a prime with no hit, |N − Λ| = Λ(p) ≥ m. Markov is then applied to the integer-averaged 2k-th moment centred at the input-specific Λ(n). That is correct.

**Transfer.** Each 2k-fold product of centred terms s_i(n)(1[ℓ_i ∥ n+t_i] − w_i) has period dividing the lcm of 2k individual periods 4ga²ℓ² ≤ Z³. Counting:
- at most (Z²)^{2k} index tuples;
- each with error at most 2·period/H ≤ 2·Z^{6k}/H.

So the additive error is Z^{≈10k}/H. This is Liu §6.3.3 and §9.5 applied correctly; it does not charge the full lcm.

**Lower mean (5)–(6).** I checked the main identities:
- Inclusion–exclusion: Σ_{c′|a} μ(c′)/φ(4gac′) = 1/(aφ(4g)). ✓
- The class r ≡ −p/d (mod 4ga) automatically gives r ≡ 3 (mod 4) and χ_g(r) = −χ_g(p) = 1. ✓
- The d-weight is ≍ L^{1−ν}:
  - parity: at least half the weight has d ≡ 1 (mod 4), because ∏(1 + 2χ₋₄(w)/(w−1)) > 0;
  - truncation: the weighted mean of log d is at most 2 log Z^{b/100}, so cutting at Z^{b/4} removes at most about 8% of the weight. ✓
- The a-sum is ≫ L/log L, and is in fact ≫ L/log log L, since φ(d)/d → 1 when W = exp(L^ν). ✓
- BV level: the moduli are ≤ Z^{3b} against r > Z^u, and ≤ Z^{2u+b/4} against ℓ > √Z. Both are far below level ½. ✓

**Local fix L1 (presentation, not a gap).** Line 298 says "The same bounds hold by (5) and §3.2". But M in (5) is the mean for one sign and one ℓ-dyad, averaged over ℓ. D's Λ(p) is a 1/ℓ-weighted sum over all of (√Z, Z] with both signs. The correct relation is Λ(p) = (2 log 2 + o(1))·M(p) + O_B(L^{−B}), uniformly over primes p > 2Z. It follows from the j = 1 case of §3.2 with V_t-weighted Cauchy–Schwarz, exactly as in Liu §6.3.2. The note should define Λ(n) explicitly and state this relation. It should also say that at most one index occurs per ℓ in the linear case: §4 proves this only for the square case, though the same argument works.

## 3. Fixed-g branch and least-nonresidue corollary

**Fixed-g branch:**
- **Parameters.** With W constant (depending on g) and L = U^{1/3}:
  - the a-sum is ≫_g L·φ(d)/d;
  - the d-sum Σ 2^{ω(d)}/d over split primes w > W is ≫_g L (by fixed-modulus Mertens, parity and truncation);
  - so m ≫_g L², and BT gives M_* ≪_g L².
- **Moments.** With k = cL², Markov gives at most [C(cC_g + c²)/c_g²]^k ≤ e^{−2k} for small c. The transfer cost is exp(O(c)U)/H = H^{O(c)−1}.
- **Why a constant W is enough.** Only the first moment over ℓ is used. There is no shared-d overlap term, so the W-saving of §3.2 is not needed. ✓

**Local fix L2.** State the absolute constant C in the transfer bound Z^{Ck} (about 10 from the count above) and require c < 1/(2C). The text currently says only "c small enough for both", which is correct but should be explicit, because this constraint is what fixes the exponent 2/3.

**Least-nonresidue corollary:**
- Take α = ½, so g ≤ √U, with exceptions H·exp(−U^{½−η}).
- **Primes with q(p) > √U.** For p ≡ 1 (mod 4), reciprocity means p must be a square modulo every odd prime up to √U. The number of such integers in the interval is at most H·2^{−π(√U)+1} + exp(O(√U)), and H·2^{−π(√U)} = H·exp(−(2 log 2 + o(1))·√U/log U), which is within the stated bound.
- **Lower bound.** Gcds smaller than q(p) are ineligible by §1, which my enumeration confirms.
- **Optimality of α = ½.** It balances (2−α)/3 against α.
- The corollary covers p ≡ 5 (mod 8), where q = 2 and g = 2 is eligible. ✓

## 4. Comparison with Liu II, Theorem 6.2: quantifiers, mismatches and priority

**Liu II Theorem 6.2 and §6.3, as stated** (`25677214.md`, lines 897 and 953):
- The g-range is g ≤ (log p)^{2−ε}, measured at the prime p.
- The setting is X < p ≤ 2X **in any progression with step W ≤ X^{1/2}**, of length H ≍ X/W.
- Exceptions: O(H/L^{A₀}) prime terms, with L = log X and any A₀.
- Multiplicity: at least L^{2−η}/g **distinct smallest denominators**, with a simultaneous (1+o(1))·m_g asymptotic.
- Offsets: up to p^θ.
- Liu also states the ½-fraction for γ < 2, the zero fraction for γ > 2, and a positive fraction at γ = 2.
- The least-nonresidue clause is only "almost every prime p ≡ 1 (mod 8)", with no quantitative rate.

**What D gives and does not give:**
- **D implies** Liu's first sentence for dyadic consecutive intervals. Take H = X and α = 2 − ε/2; this gives a strictly smaller exceptional set, X·exp(−(log X)^{ε/6−η}) instead of a log power. It also gives smaller offsets, H^{o(1)}.
- **D extends** the least-nonresidue clause to p ≡ 1 (mod 4) with an explicit stretched-exponential rate.
- **D does not give:**
  - Liu's sparse progressions (step up to X^{1/2}): D is stated for consecutive integers only;
  - multiplicity, distinct offsets, or the asymptotic;
  - the γ ≥ 2 statements.
- **D's g-range is measured by log H, not log p.** For very short intervals far out (H = p^{o(1)}), D is *weaker* than Liu in g-range, though no rate from Liu applies there.
- The note's phrase "trades that multiplicity" overstates things. Applying Markov at m/2 together with Liu's §9.5 collision argument would keep about m hits at the same exponent.

**Priority limitation (material for triage).** The analytic mechanism of D is already in Liu II §9.5, almost word for word:
- the same Bernoulli moment inequality [C(kλ + k²)]^k;
- the same per-term period transfer O(H^{−1}·Z^{C₂k}) on **any interval of H** consecutive indices;
- the same choice k ≍ L^{k₀} with L ≍ (log H)^{1/(k₀+1)}.

Liu §§9.1–9.2 and §9.6 already state stretched-exponential bounds in any H-interval:
- O(H·exp(−c(log H)^{3/4})) for existence at prime inputs (F(T) = T, §9.6);
- O(H·e^{−c′L²}) with L ≤ c(log H)^{1/3}, i.e. exponent **2/3**, for rows with k₀ = 2.

D's fixed-g exponent 2/3 is exactly this k₀ = 2 instance, applied to Liu §6.3's exact-gcd marks (harmonic weight ≍ L²). Liu §9's row I does *not* control the exact gcd (e = a²gℓ), so D's specific statement is not literally in Liu.

D's genuine increment over Liu is therefore:
- applying the §9.5 template to the §6.3 exact-gcd marks;
- uniformity over g ≤ U^α, with the (2−α)/3 trade-off;
- the α = ½ optimization for the least gcd.

That is a corollary-level refinement of an unrefereed external manuscript. It says nothing about ES (exponent 2/3 < 3/4, and only a subfamily). The note does cite "Liu II §§6.3, 9.5" in its proof (line 294) and makes "No external priority claim" (§0). However, the Comparison paragraph (line 304) contrasts D only with §6.3's log savings, which suggests a methodological novelty that is not there.

**Required fixes:**
1. **(Form, required.)** Rewrite the Comparison paragraph (line 304) to cover:
   - Liu §9.5 gives the identical growing-moment and interval-transfer mechanism, and §9.6 already gets stretched exponentials (3/4 and 2/3) in any H-interval;
   - D = Liu §6.3 marks + Liu §9.5 transfer;
   - what D recovers and fails to recover, from the list above: progressions of step ≤ X^{1/2}, multiplicity and asymptotic, γ ≥ 2, and the log H versus log p g-range.
2. **(Triage, required.)** Downgrade §0's "HEADLINE candidate" to at most RECORD (a quantitative refinement of Liu II Thm 6.2). If D enters STATUS at all, the line should read roughly: "quantitative short-interval form of Liu II Thm 6.2 via Liu §9.5 transfer; PROVED rel. BV, BT, SW (ineffective), Mertens, PNT; cross-review owed (one review)". In my view it fails the "STATUS test" (§3 of `AGENTS.md`) for §1A HEADLINE.
3. **(Local.)** Fix L1: define Λ(n), state Λ(p) = (2 log 2 + o(1))·M(p) + O(L^{−B}), and add the one-index-per-ℓ uniqueness for the linear case.
4. **(Local.)** Fix L2: give the explicit absolute transfer constant and the resulting constraint on c in the fixed-g branch.
5. **(Cosmetic.)** In the corollary, write the count as H·∏_{3≤w≤√U}(w−1)/(2w) + ∏w, to show the period term explicitly.

## 5. Residual uncertainty

- I checked the inherited inputs as interfaces only: BV with class-uniform maxima, BT, Siegel–Walfisz for conductors up to (log W)^{O(1)}, and squarefree counts coprime to N. I did not independently re-verify their uniformity beyond plausibility.
- The V_t moment bound in §3.2 is used only at j = 1; I checked the scaling, not every constant.
- My numerical controls test only the algebra (necessity, and exact gcd under (1)) and give small-range consistency. They are not evidence for the asymptotic rates.
- Priority was assessed only against the cached Liu II (and a glance at the cached Liu I abstract). A later or refereed version of Liu II, or other literature (e.g. Vaughan-type fixed-family bounds), may already contain the exact-gcd stretched-exponential form. I could not check this.
