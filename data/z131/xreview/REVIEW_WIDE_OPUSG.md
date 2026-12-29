# Hostile cross-lab review: z131 WIDE §§7–9 at `643c46606` (Opus, review G)

Object: `git show 643c46606:notes/z131/WIDE.md`. The diff `0c563b8d6..643c46606` touches only that note: it adds the §0
Result/Label pair for §§7–9, plus §7 (determinant variant), §8 (all-split theorem) and §9 (paying into a further lift).
There are no new scripts or data. Author: Astra. Reviewer: Opus (other lab).

**Verdict: ACCEPT-WITH-FIXES** (form and exposition). I found no mathematical error in §§7–9 at the level of detail
given. No CLAIMED proof of ES; §9 is explicitly not a decrease. **Triage: NULL** (partial sign input), as proposed.
STATUS delta: none (agree).

## 1. Coverage

**Checked line by line (hand):**
* §8.1 weights.
* §8.2: the divisor moments, the R₀ expansion, the squares, the truncation, the bilinear substitution and the coefficient
  grouping (α, β, ξ, γ), the Q-marking and the lengths.
* §8.3: the m₀ evaluation, the transfer behind (9) (subset inversion with shared classes, the joint-model ratios,
  exceptional primes) and the lower bound for ∑I_s in both ranges.
* §8.4: the diagonal, Chebyshev and the distinct-count conversion.
* §9: the lift algebra and the exception count.
* §7: the structure of the proof, the moment bound (7), the large-prime saving and the exponent bookkeeping for the
  weakened lengths.

**Checked against the local Hughes text** (`h.txt`; PDF SHA-256 matches the note):
* Thm 28 statement (p. 28–29, where ξ is already arbitrary multiplicative on bands and the major-arc cancellation comes
  from admissible α);
* the randomisation of ξ (p. 31, "E σ_p = ξ(p)");
* the Lemma 35 application and the cube count (p. 33);
* (8.13)–(8.15) and Lemma 34 (pp. 36–37);
* the Lemma 35 statement (p. 39).

A grep of `x1/6` in `h.txt` shows that Hughes §8 uses the length hypothesis only in the Thm 28 hypothesis, in the
Lemma 35 application (l. 2156) and in Lemma 34 (ll. 2410–2442). §7 replaces Lemma 34 by the moment device, so the only
length-sensitive step left is Lemma 35. That is the one §7 re-derives.

**Replayed** (scratch `mktemp -d`, uv, `ulimit -v`, each under 90 s, one process):
1. The bilinear identity `u n_s + (u−s) = s n_u` on 2000 random triples.
2. The §9 lift algebra at about 14,300 (p, c, j, root) cases with p ≈ 10⁹ and p ≡ 1 (4):
   * N | p + 4u², with k ≡ 3 (4) and 4 | p + k;
   * x = cj·V with N V = p + cj d²;
   * gcd(d, V) = 1 and gcd(u, x) = cj, so the credit is exactly cj and the debt d.
3. The CHARGE §3 lock at the §9 level, with g = 1, R = u², D = cj, W = d. In 60 toy cases at p ≈ 10⁹ where (2) holds,
   brute force over all G | x, d′ | x/G, h < W and both types found no debt < d. The minimum is exactly d.
4. `R₀(n) − 1 = ∑_k λ(k) C(n/k)` on 3000 random squarefree sign patterns with λ ∈ {−1, 0, 1} and up to 7 primes.
5. `binom(H,r) ≤ ∑_{j=⌈r/2⌉}^{r} 3^j binom(T,j)` for all T ≤ 24, T ≤ H ≤ 2T and r ≤ H + 1.
6. `(e+1)^j ≤ binom(e+2^j−1, 2^j−1)` for j ≤ 6 and e < 60.
7. f(ρ) = 1 − ρ + ρ log ρ + ρ log 2 is increasing on [.5, 1], with f(.5) = .5. Hence a ≥ η + (1−η)/2.
8. The §7 cube and Lemma 35 exponents, in units 1/w². The Lemma 35 total is 3/2000 − 1/200 = −7/2000 and the boundary
   term is −1/2000, both ≤ −1/3000.

**Not checked:**
* The §2 uniformity of Hughes §§4–9 for growing K, which is pre-existing (CORREL §2 and earlier WIDE commits). §7
  inherits it wholesale.
* The full Hughes minor-arc proof beyond the pages listed above.
* CORREL §4's inversion bound `(1+3^r) binom(H,r)` for general Boolean F, and CORREL §5/§6, which are used as black boxes.
* §§4–6 and the result (4), which §9 consumes.
* Effective onset.

## 2. Substance, by location

**§8.1.**
* W₁ > 0 forces every prime of n_s to split:
  * there are none ≤ z;
  * on (z, Z₀] only band and block primes are allowed, and both are split;
  * above Z₀, R₀ vanishes unless λ = 1;
  * p ∤ n since n < p.
* Then (−p/n) = 1 with n ≡ 3 (4) and p ≡ 1 (4), so χ(n) = −1. ✓
* The bands lie in 𝓜 and below Z₀. Their log-log positions are about .05w + O(√w), against blocks of width h_i w, so no
  band crosses two boundaries. ✓
* The Q-pair count is ≤ 10. ✓

**§8.2.**
* Divisor moments: the τ^j ≤ τ_{2^j} injection is correct (replay 6). Dropping a largest factor gives d < X once
  J′ = X^{o(1)}. The "+1" rounding terms add at most X·L^{O(1)}. ✓
* R₀ expansion: the identity holds exactly on n with no k² | n for k > Z₀ (replay 4). The squares cost
  ≪ X (J′/Z₀)^{1/2} L^{C} by Cauchy. ✓
* Truncation at U⁵: |C(t)| ≤ 2^{ω(t)} ≤ τ(n_s) and |R₀ − 1| ≤ τ(n_u). The error is ≪ X U^{−100} L^{C}. ✓
* Substitution: with m = u n_s/k we get mk + (u − s) = s n_u (replay 1). Fixing k mod 4su fixes m mod 4su and gives
  u | m. b is recovered, and the interval is handled by Perron. ✓
* The band factorisation a of n_u is unique, because γ requires no band prime in h/s. s | h is automatic since
  (a, s) = 1. ✓
* Coefficient grouping: every test on n_s is a function of m once the Q-status of k is fixed. This holds because:
  * k > Z₀ lies above the I, band and block tests;
  * the Q-pair count is pairs(m/u) + 1_{k∈Q}·#Q(m/u).

  Every test on n_u is ξ(a)·γ(h), with ξ multiplicative and |ξ| ≤ 1. ✓
* Q-marking: a nonzero α forces a Q-prime in m/u, so M ≥ uX^{.18} and N′ ≥ Z₀/2. Both are ≥ x^{1/(2w²)}. ✓ This is
  the right reason for the marking: without it, k could be the top prime and m = u.
* Losses: U^{10} from the coefficients, 4U² from the classes, O(L) dyads and O(l) for Perron, against xU^{−100} with
  x ≍ Xsu. The total is ≪ XU^{−86}. ✓
* Every term of E(n_s) = W₀(R₀ − 1) carries λ(k) at a prime above Z₀. That is why no mixed W₀·E moment is ever needed:
  ∑W₁ = ∑W₀ + ∑E is controlled by (9) and (8) separately. ✓ The design is correct.

**§7.**
* Hughes Thm 28 already has arbitrary ξ on the bands, with the p. 31 randomisation. Only the source of major-arc
  cancellation changes: the admissible μ in α is replaced by λ(k) on primes.
* (7) uses the mean value theorem on B_λ^j. B_λ is a genuine Dirichlet polynomial: its coefficients include
  ψ₀ e(νλb/Y) χ_b. The representation count (j!)^K is correct.
* The exponents: K j log j = O(l^{.95} w^{3/2}) and H j w^{5/4} are both o(l/w²). So is log 4Y + j log 4.
  * A small gap: if the support of b reaches 16Y, then (16Y)^j can exceed x². The mean value term T + n then costs an
    extra e^{O(j)}, which is also o(l/w²). The note does not say this (fix F5).
* GRH bound for N_β:
  * the twist λ·ψ_d·χ_q is nonprincipal because p ∤ 4dq;
  * the saving (N′)^{−1/4} ≤ exp(−l/(8w²)) beats exp(o(l/w²)) and every U-power, since l/w² ≫ w^{5/4}.
* Lemma 35 with min(A, B) ≥ x^{1/(2w²)} gives x^{−1/(200w²)}. Against it:
  * S⁴ is exp(o(l/w²)), from log S ≤ K(J+1+2R) l^{.07};
  * the path mass is O(l^{.42}√w);
  * R log U = o(l/w²).

  The cube bookkeeping is in replay 8. ✓

**§8.3.**
* m₀ in (i): the no-hit product over (z, Z₀] is L^{−1+o(1)}. The split block mass is h_i w/2, which needs GRH above
  L²⁰. Then (μ^k/k!)·e^{−h w} gives exactly the exponent a, with the log 2 charged. ✓
* Transfer: the H ≤ 2T majorant is correct (replay 5). The saving (18e/√w)^{r/2} = exp(−Ω(w^{3/2} log w)) beats 3^r and
  U^{20}. ✓
* The moduli are ≤ X^{.76+o(1)}. ✓
* The joint-vs-independent ratios are right:
  * no-hit (1−2/r)/(1−1/r)² = 1 − O(1/r²);
  * single hit 1 + O(1/r);
  * double hits are deleted, at O(1/r²) relative, using conditional selection probability O(1/r). That bound needs
    k/μ = 2ρ ≤ 2, which holds.
* Exceptional primes: in (i) there are none above z = J′, since every prime factor of su(s−u) is ≤ J′. The note's
  sentence about them is vacuous there (fix F4). In (ii) there are ≤ 3/δ of them above z, all at forbidden locations. The
  stated O((1+log J′)/z) is conservative. ✓
* ∑I_s in (ii) is a dimension-one sifting of one class per odd r ≤ z with r ∤ b, with s = 1/(2δ) large. ✓
* ∑I_s in (i) uses McDiarmid with ∑c_r² ≍ J′^{2−δ} and the full period e^{O(J′)} = X^{o(1)}. ✓

**§8.4.**
* The exceptional set: k = ⌊w/√log w⌋ of the smallest large factors have product ≤ n^{1/4} < X^{.3}. The union bound
  saves L^{−(1−o(1))√log w}, so R₀ ≤ L^{o(1)} off it. ✓
* Chebyshev in (i) gives L^{−σ+a+o(1)}, and in (ii) (log J′)³ J′^{−δ} ≤ J′^{−δ/2}. ✓
* The τ > J′^{1/4} discard costs L^{C₁₆} J′^{−3}. ✓

**§9.**
* The algebra is exact (replay 2). The CHARGE §3 (2) left sides are ≤ p^{.2+o(1)} and ≤ p^{.7+o(1)}, against
  k ≥ p^{.95−o(1)}. W = d > 1 (replay 3).
* The exceptions are ≤ 2Y J′^{−δ/2}, against |(4)| ≥ X e^{−10⁶ w(log w)²}. These are o(1) when A > 2·10⁶/δ; the note
  takes 4·10⁶/δ. ✓
* §9 is honestly scoped: d < 2cj is not a decrease, and any of the 2^{ω(N)−1} roots gives its own level.

**Falsifier stress, F1 (odd square p).** If p were a square, then λ = (−1/·). λ(k) would be constant on each class
mod 4su, so the §7 large-prime saving dies. Also no n ≡ 3 (4) is all-split. The proof uses primality exactly at
"nonprincipal since 4dq < p". This is consistent, and the table should say so (fix F3).

## 3. Required fixes

* **F1 (§0, Label for §§7–9).** §9 also depends on the §§4–6 label (through (4)) and on [CHARGE](../z129/CHARGE.md) §3
  (the lock). Add both. Add "cross-review owed", or point to this file.
* **F2 (§8, statement (i)).** Say that (i) is nontrivial only for σ > a, and that a ≥ η + (1−η)/2 > 1/2, so
  σ ∈ (a, 1).
* **F3 (§0, falsifier table).** Add a line for §§7–9. Under F1, λ(k) is constant on the class mod 4 at a square, and an
  n ≡ 3 (4) cannot be all-split there. The proof uses that λ twisted by the class and arc characters is nonprincipal at p.
* **F4 (§8.3, exceptional primes).** In (i) there are none above z = J′. In (ii) there are at most 3/δ. The text's
  "O(log J′) locations … for (i) below 𝓜" is harmless but misleading.
* **F5 (§7, proof of (7)).** State the mean value form ∑(T+n)|c_n|². Note that the extra e^{O(j)} from n ≤ (16Y)^j is
  o(l/w²).
* **F6 (§7, "all other minor-arc estimates persist").** Pin it. In Hughes §8 the length hypothesis enters only through
  Lemma 35 at p. 33 and through Lemma 34, which §7 does not use.
* **F7 (§9, the lock).** Spell out D = (u, x) = cj, W = d, R = u² and g = 1, and that W > 1 is the case d > 1.
* **F8 (optional, §0 Scope).** Onset: J′ ≤ U needs w^{1/4} ≫ A(log w)² with A > 4·10⁶/δ, which makes p astronomically
  large. The C_j = 2^j − 1 moment exponents in §8.4 need it too. "No effective onset" already covers this, but a word on
  scale helps readers.

None of these changes a result. Label PROVED (rel. the stated inputs, at sketch level), Triage NULL, STATUS delta none.
After F1–F7 I would accept.
