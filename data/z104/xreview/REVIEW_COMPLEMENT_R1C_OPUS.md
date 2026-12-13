# Opus hostile cross-lab supplement review: z104 COMPLEMENT R1c (f55a99f56..bfd511349)

Reviewer: Claude Opus (author Astra). Scope:
- `git diff f55a99f56 bfd511349`: the §0 relabel, the R1b scope fixes in §§7–8, the new §§9–12, and
  `scripts/z104_complement_prime.py`;
- dependencies `notes/z96/CONV.md` (8.1) and `notes/z84/LIT_SCOUT.md` §2 (status of Dirichlet GRH), and the GRH label
  convention in `STATUS.md`.

Priority was given to the written proofs, as requested.

**Verdict.** No mathematical error found. The §10 theorem (prime displacement, arc, sieve, exact content Q, height (6)),
§11 (elementary prescribed root), §11.1 (restriction lemma) and §12 (one remaining split prime) are correct as stated
and scoped. There are **no required fixes**. There is one typo (§12 congruence) and two optional label/clarity edits.
§9 was replayed exactly. All three R1b scope fixes are correctly applied.

Labels: "PROVED rel. Lean-checked Dirichlet GRH (unrefereed, deduction not formalized)" matches the STATUS convention.
METHOD-CX triage is unchanged. Nothing here enters CLAIMED territory: the exact step Δ=σ (equivalently z ≡ ±b mod P in
§12) is explicitly left open.

## 1. R1b corrections (checked)

* §0: gap 8 is now described as an ordinary Type II (1,2) hit; the §8 O(X^{3/4+o(1)}) scope is stated; §7 counts are
  marked single engine.
* §8: the (8.1) application now reads a=b=1, r=D=R, m=0, T=1, δ=1/4. I checked that the product is ≪ p^{.745} < X^{3/4}
  for p ∈ (X/2, X].
* §8: the L>1 "rational bookkeeping" paragraph is correct (unit fraction iff d | rx, e | sy). The decision paragraph is
  correctly weakened.

## 2. §9 (forced scale, one divisor choice)

* **Charged determinant** with x = r+Lv and y = p−r+L: D(L) = 4vL² + [4r−p+v(3p−4r)]L − (2r−p)² ✓.
* **First rounding.** D(L) − D(L−1) = (4x−p) + v(4y−p−4) ✓. If 4y−p ≥ 4 this exceeds 4x−p > D(L). Otherwise y−1 < p/4,
  so 4x′y′ < px′ and D(L−1) < 0. Hence there is a unique first L above the positive root ✓.
* **Script formula.** `1+(isqrt(Δ)−b)//(8v)` equals ⌊root⌋+1, since floor((⌊y⌋−b)/k) = floor((y−b)/k) ✓.
* **577 examples** re-derived by hand:
  - (505, 202, 582770): u = 125 ∤ r² = 144400;
  - signed L=11, v=8: D = −676, giving −83088 ✓.
* **Replay** (script, under 2 s): reproduces 10/2/6/17/10 positive records and 40/89/525/175/500 signed records. All five
  inputs pay. EVIDENCE, single engine, as labelled.

## 3. §10 audit (the main theorem)

**Setup.**
* v=1, S = p+2L, w = 2r−p, D = 2LS − w² = QΔ ✓.
* L ∈ (p/16, p/10) gives f ∈ (.375p, .49p). Hence 0 < w < p, L < r < p, x < p and y > p/4 ✓.
* D(L) − D(L−1) = 8L − 4 + 2p ≫ p, so the candidate is the first (σ=+) or the preceding (σ=−) rounding ✓.
* "D | xy iff Δ=σ", given exact content Q: x and y are multiples of Q because K and z are odd; D | S iff Δ | K; and
  gcd(Δ,K) = 1 ✓.

**§10.1 local choices.**
* Δ ≡ −pK (mod Q), so K ≡ −σ/p (mod Q), which is one unit class of L mod Q² ✓.
* Mod 4: 2L(p+2L) − Q²z² ≡ 2 − 1 ≡ σQ ✓.
* Lift step: g(L + 2^{j−1}) − g(L) ≡ 2^j·p (mod 2^{j+1}) ✓.
* z ≡ 1 (mod 2^j) gives z² ≡ 1 (mod 2^{j+1}) ✓.
* At W: W | S forces Qz² ≡ −σ, which is satisfied by z₀ ✓.

**Choice of Q and W.**
* Q: least prime nonresidue ≪ log²p (rel. GRH, ALPO §6 argument). If it is ≡ 3 (mod 4), multiply by 3; at hard p,
  (3/p) = 1 and q ≠ 3 ✓.
* W for σ=+: an odd prime ℓ | Q+1 exists because Q+1 ≡ 2 (mod 4); z = 1 is a simple root, so Hensel applies ✓.
* W for σ=−: 3z² ≡ 1 (mod 11) is solved by z = 2 ✓.

**(8), uniform curved prime sum.** Checked every exponent:
* f'' = −X²/f³ ✓.
* Vaughan with U = V = X^{.2}: Type II has m > U and k > V, with coefficients ≤ τ ✓.
* Type I bound X^{.4}√(X|β|) + √(X/|β|) ≤ X^{.9275} + X^{.504} ✓.
* Type II: Cauchy in the larger variable m (M ≥ X^{.5}), then Weyl–van der Corput differencing in n with H = X^{.12}
  (H ≤ N since N ≥ X^{.2}) ✓.
* Log-derivative of n²|f''(mn)|: I re-derived 2 − 3t f′/f = (X−4t)/(2(X+2t)) ∈ (.3, .4) on I ✓. Hence ψ'' ≍ |β|h/M ✓.
* Second-derivative bounds: √(|β|h/M) ≤ X^{−.1625} and 1/√(|β|hM) ≤ X^{−.246} ✓.
* Overall |S| ≪ MN·X^{−.06} = X^{.94} ✓. The bound is uniform in α, I and |β| ∈ [X^{−.008}, X^{.055}].

**(9).** Frequencies h/(QTd) ≥ X^{−.007−o(1)} lie in range ✓.
* Erdős–Turán truncation gives X^{1−.055} ✓.
* GRH π(x;q,a) error √X·log²X, uniform for q ≤ X^{.008} ✓.
* There is at most one z per L because the arc has length δ/(QTd) < 1 ✓.
* Main term li(I)δ/[φ(Q²T)φ(d)QTd] ✓.
* Inclusion-exclusion over h | rad W is applied at the remainder level, not to sifted counts, which is legitimate.
  It multiplies the main term by φ(W)/W and the error by 2^{ω(W)} ✓.

**Sieve.**
* g(ℓ) ≤ 1/(ℓ−1) + 2/ℓ, and g(3) < 1 by the stated argument ✓.
* Dimension 3 suffices; the note's 4 is a valid weaker choice.
* Remainder sum Σ_{d≤X^{.003}} d²·X^{.947} = X^{.956} ✓.
* N ≥ X^{.988−o(1)} and V ≫ log^{−4} X ✓.
* Primes of KΔ at 2, Q and W are excluded by construction ✓.

**§10.4.**
* gcd(4xy, S) = gcd(D + pS, S) ✓.
* A common prime ℓ of Δ and K divides z ✓.
* ℓ ≤ X^{.7}: progression of step Q²Tℓ with phase second derivative ≍ Q/N₀ ✓. Erdős–Turán at N₀^{1/3} gives
  N₀^{2/3}·Q^{1/2} ✓. Summed over ℓ this gives X^{.9} ✓; the main terms save X^c ✓.
* ℓ > X^{.7}: reduced z/K with coordinates ≤ X^{.3}, so the L-interval has length O(δ) ✓, giving O(X^{.6}) ✓.
* Squarefreeness:
  - ℓ > X^{.02}: Σ(X/ℓ² + 1) = O(X^{.98}) < X^{.988−o(1)} ✓. The margin is small but genuine.
  - ℓ ≤ X^{.02}: second derivative ≍ Qℓ²/N₀ and discrepancy ℓN₀^{2/3}, summing to X^{.68} ✓.

**Height bound (6).**
* E ∈ (2.0X, 2.38X), so failure needs b ≍ a ✓.
* For a ≤ X^{.014}: there are O(a) values of b per a (not O(1), but the total length is still
  Σ a·c₁X/(Qa³) = O(c₁X/Q)). That gives O(X^{.028}) intervals, and the upper-sieve error X^{.956+.028} < X^{.988} ✓.
* For a > X^{.014}: O(X/a²) values of h; b is fixed mod a because p is prime; E determines x, which determines O(1)
  values of L. Total X^{.986} ✓.

**§10.5 Jacobi.**
* σ=+: K ≡ 3 (mod 4) and (K/Q) = (−1/Q)(p/Q) = −1, so (−Q/K) = 1. Also (−Q/W) = 1 from (Qz₀)² ≡ −Q ✓.
* σ=−: K ≡ 1 (mod 4) and K ≡ 1 (mod 3), so (3/K) = 1 ✓.
* Δ ≡ −Qz² (mod K) together with 0 < Δ < K gives Δ = 1 ⟺ K | Qz²+1 ✓.

## 4. §11 and §11.1

**Second-derivative count.** The step is Q²Th and the second derivative is ≍ Qh²/N₀ ✓. At H = (N₀/Q)^{1/3} the error is
(N₀²Q)^{1/3} = X^{2/3}/(QT^{2/3}) ✓. The main term is (φ(W)/W)·Xδ/(Q³T²). The cube of the ratio is X^{1−3η}/(Q⁶T⁴),
which is ≥ X^{ε−o(1)} by (10) with T = 8W ✓.

**Non-vacuity.** The multipliers 1, 5, 7, 35 give Q ≡ 5 (mod 12) for each unit class of q ✓. 5 and 7 are residues at
hard p ✓. z₀ = 1 is a root mod 3 ✓.
- The exponent count is Q⁶W⁴X^{3η} ≤ p^{.96+.032+.003+o(1)} ✓.
- The quarter-power statement needs Q = p^{o(1)} *at every p*; unconditionally, Burgess gives only p^{.16}.

**B2 remark.** The bound (Δ−1)/(QW) ≪ p^{1−η}/(Q²W) and the incompatibility with (10) are both correct ✓.

**§11.1 restriction.** Given W and K ≪ X/Q, there are K^{o(1)} roots, |z| < K, and then L and p are determined. So
X^{1−θ+o(1)} inputs per (Q,W) ✓. Two small points about the B/log B count of split primes W:
- it needs only Siegel–Walfisz for modulus 4Q ≤ polylog, so GRH is not required at that step (harmless);
- the "≫B/log B distinct scales" follows from K having O(1/θ) prime factors of size ≍ B ✓.

## 5. §12 (one remaining split prime)

* **Range of L.** With L = (QWP−p)/2 and P ∈ (9Y/8, 6Y/5), L ∈ (p/16, p/10) ✓.
* **Phase.** f/(8QW) = √(P(P−Y))/8, so W cancels ✓. With g = √(t(t−Y)): g'' = −Y²/(4g³), and g ≍ Y on the range ✓.
  The bilinear log-derivative 2 − 3(2t−Y)/(2(t−Y)) lies in (−13, −8.5), bounded away from 0 ✓. These are the only
  inputs (8) uses, so (8) transfers.
* **Count.** Frequencies h/8 ≤ Y^{.055}/8. The modulus 16Q needs GRH for an error ≪ Y^{.947}; Siegel–Walfisz would not
  beat the p^{−.045} density loss, so GRH is genuinely needed here (and for Q ≪ log²p).
  The ratio of main term to error is Y^{.053}·p^{−.025}/W ≥ p^{.0519−.045} → ∞ ✓.
* **Size of Δ.** |Δ|/P ≪ W·p^{−.025} ≤ p^{−.005}, so Δ = o(P) ✓. Δ is a unit at W and |Δ| < P, so gcd(K,Δ) = 1 ✓.
  The §10.5 calculation, applied to K = WP, gives the Legendre symbol (−σQ/P) = 1 ✓.
* **Residual.** Δ ≡ σ (mod 8QW) and |Δ−1| < 8QK, so Δ = 1 ⟺ P | Qz²+1 ⟺ z ≡ ±b (mod P) ✓.
* **Typo (fix).** "WP ≡ p+2L₀ mod 16" should read **QWP ≡ p+2L₀ (mod 16)**, since S = QWP. Q is a unit mod 16, so it is
  still one class of P and nothing else changes.
* **Toy check** (sympy, p = 84010081, a hard prime):
  - σ=+ with Q = 161, W = 27; σ=− with Q = 3, W = 121;
  - the construction asserts Δ ≡ σ (mod 8QW) on all 92 arc points (1 and 91 respectively).
  These are identities only. At this size δ ≈ 1 and |Δ| can exceed P, so the Legendre/gcd assertion was not active
  there.

## 6. Exact price (Assessment, reviewer)

Precision does not buy payment. For a single (W, root) choice in §12, the forced point count scales like δ·Y/(Q²W log Y).
The number of admissible Δ ≡ σ (mod 8QW) values scales like δp/(Q²W). Heuristically, the expected number of exact hits
per (W, root) is therefore ≍ 1/(QW log p) up to φ(Q) factors, *independent of δ*. Summed over W this is the usual
polylog-type yield. So §§10–12 move the problem into an exact fixed-p condition, z ≡ ±b (mod P) on a short curved arc.
They do not reduce the price of the final equality. This agrees with the note's own §10.5 and §12 statements.

## 7. Optional edits

1. §0 label: split the §11 clause. "§11 elementary given Q. Exponent .008 unconditional (Burgess). Quarter exponent at
   every p only rel. GRH (needs Q = p^{o(1)})." The current parenthesis can be read as making the quarter-exponent claim
   unconditional.
2. §10.3: "dimension three" suffices (g(ℓ) ≤ 3/ℓ + O(ℓ^{−2})). Four is fine but looks like a slip.
3. §10.4 / (6): mention that there are O(a) values of b per a (not O(1)) for small a. The total-length bound is
   unaffected.

## 8. Not checked

* No formalization. The classical inputs were taken as standard: Vaughan, the second-derivative test, the van der Corput
  inequality, Erdős–Turán, the fundamental lemma with level D and dimension κ, Burgess, and the GRH prime number theorem
  in progressions and the bound on the least nonresidue.
* No literature/priority search.
* No independent engine for the §9 counts.
* No numerical test of the asymptotic counts in §§10–12. The toy run covers only the identities.
* Total replay time ≈ 5 s.
