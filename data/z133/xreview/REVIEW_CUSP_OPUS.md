# Hostile cross-lab review of z133 CUSP (Opus) at `7c57852c3`

Reviewed: `git show 7c57852c3:notes/z133/CUSP.md`. This is the only file in `git diff 64dabdfcc..7c57852c3`; there are no lane scripts or data.
Inputs read at the same pin, for their interfaces: CHARGE §1 and §3 (lock (2)), DILATE §§0–3, COVER §§0–2, FLIP §§1–4 and §6 (opening), MESH §2, and z84 LIT_SCOUT §2 (the GRH convention).
Reviewer: Claude Opus (Anthropic). The author is GPT Astra, so this is a cross-lab review.

**Verdict: ACCEPT-WITH-FIXES.** I found no mathematical error. All the required fixes concern form, scope and attribution.
**Triage:** I agree with NULL (a position estimate for a partial transfer). **STATUS delta:** none. No ES claim is made, and none is implied.

## 1. What the note actually proves (restated)

* **Ambient family (1).** This is the set of triples (k, g, c) with k ∈ (X, 2X], g ∈ 𝒢, c ∈ (Y, 2Y], k ≡ −p (mod 4g) and k | 1+gc².
  * Each triple is a DILATE §1 full-credit Type II lift (α = 1): G = x/g, u = gc, d = g, credit x, debt c.
* **(4), an SL₂/Gauss-form position count.**
  * The roots c of 1+gc² ≡ 0 (mod k) are counted in short c-intervals, with progressions in c and k of subpower modulus.
  * Averaged over all k in an interval, the count has error O(X^.995). This is unconditional: it uses Gauss reduction, Weil–Estermann and Erdős–Turán.
* **(3), counts on both sides.** #(1) ≤ Y L^{1+o(1)}, and #linked ≥ Y L^{1−o(1)}.
  * Linked means k = 4bV − p, where b is the CHARGE §3-locked unique minimum debt at k₀ = (p+4b²)/t.
* **(7), deletion of local events.** Any c-local event of model probability ≤ L^{−δ}, uniformly in g, is negligible on the linked triples. The reason is only that the linked set and the ambient set have the same mass up to L^{±o(1)}.

## 2. Line-by-line checks

### §1, interface and lock (hand-checked and machine-checked)

* **The congruence.** With G = x/g and u = gc, p + 4Gu² = p + (p+k)gc² ≡ p(1+gc²) (mod k).
  * d = (gc, g) = g, so the debt is exactly c and the credit is Gd = x. ✓
* **The linked lock.**
  * t ≡ 3 (mod 8) and p ≡ 1 (mod 4) give k₀ ≡ 3 (mod 4).
  * t·x₀ = p(t+1)/4 + b². Any prime dividing both b and x₀ would divide p(t+1)/4, which (b, (t+1)/4) = 1 excludes. So D = 1 and W = b.
  * CHARGE §3 (2) applies with R = b² and g = 1. The left sides are L^{O(1)}p^{.1} and L^{O(1)}b^8 ≤ p^{.4+o(1)}, both < k₀ ≍ p/t.
  * So b is the unique minimum at k₀ (CHARGE: "for D = 1 it is unique"). ✓
* **Sizes.** c ≤ 2Y < X < b. ✓
* **Lock scope.** The lock certifies the minimum only at k₀. At k the note claims only an exhibited lift, and §0 Scope says so. ✓

### §2, (4): the full proof structure was rechecked

* **Correspondence.** Matrices [[k, gc], [gc, gh]] of determinant g correspond to (F, W) with Z determined up to Z + jW.
  * g | B fixes j modulo g. So each primitive W, taken modulo Aut⁺(F), gives exactly one root c mod k, and every B with B² ≡ −g (mod k) arises as gc.
  * Prescribing c ≡ a (mod M) gives a unique j mod D when (k, gM) = 1.
  * Under the extension it gives m = (k, M) classes, compatible iff c ≡ a (mod m). ✓
* **Coordinate identity.** B r − k u = (FW)₂, hence B/(Dk) = u/(Dr) + (FW)₂/(Dkr). ✓
* **u modulo D r₀.** This is fixed by the s-class modulo n r₀, because D r₀ | n r₀ and s is a unit at the primes of r₀. Modulo r₁, u ≡ −s̄. ✓
* **Kloosterman step.** Completing the sum over the s-progression gives (1 + X^.5/(n r₀ r₁))·r₁^{1/2}·(j, r₁)^{1/2}·X^{o(1)}.
  * With r₁ ≥ X^.46 and j ≤ X^.04 this is ≤ X^{.27+.02} = X^.29. ✓
  * The primitivity condition (s, r₁) = 1 is absorbed by the Kloosterman sum, which is correct.
* **Erdős–Turán with J = X^.04, and the error budget.** The terms are:
  * X^{.5+.02+.02+.29+o(1)} = X^{.83};
  * the #s/J part, ≤ X^.96;
  * dropping r < X^.48, the r₀ > X^.02 Rankin tail and the k-interval sandwich, each O(X^{.98–.99+o(1)}).

  All of these are below X^.995. ✓
* **Automorphisms.** −I ∈ Aut⁺ justifies "r > 0 and double". Larger automorphism groups occur for g = 1 (order 4) and for g = 3 via [[2,1],[1,2]] (order 6); the weighting handles both.
* **(5).** ρ_g(j) ≤ (1*χ)(j) holds on odd j coprime to g.
  * The hyperbola split uses χ(l) = χ(a)χ(m) on the class, and the overlap is O(Z/g + √Z).
  * Littlewood's bound under GRH, L(1, χ) ≪ log log g, is needed: g ≤ p^{o(1)} but log g = L^{1−o(1)}, so the unconditional log g would be too weak. ✓
* **(6).** Group by m = (k, M) and use (5) with d = m, which is coprime to 4g. ✓
* **Ambient upper bound.** Σ_{g∈𝒢} 1/g ≤ exp(w − w^.98 − log 20w) ≤ L. The X^{.995+o(1)} total error over the p^{o(1)} values of g is negligible. ✓

### §3, the lower bound (accounting hand-checked; FLIP and COVER at interface level)

* **Initial supply.**
  * 1 − {p/4b} ∈ (.25, .27) gives k ∈ (X, 1.62X).
  * The split t ≡ 3 (mod 8) in (L⁸, L¹⁶] have reciprocal mass ≍ 1 under GRH; the error is √T·L² against T ≥ L⁸.
  * Each such t has density ≫ 1/(tw). The bound φ(n)/n ≫ 1/w is lossy (the truth is 1/log w) but valid.
  * The mean is ≫ 1/w and the second moment O(1), so Cauchy–Schwarz gives a proportion ≫ w^{−2}. ✓
  * The modified FLIP §2.1 phase p/(4b) on a progression of modulus ≤ L^32 has the same exponent ratio of about 19. ✓
* **Good b.**
  * *Typical profiles.* There are a_i ≈ 2 and j_i ≈ 1 prime factors per block, so E ≥ S(1−2ε)ℓ.
  * *Rank.* At these profiles Ψ = 0, so the FLIP (9) rank-failure mass is ≤ L^{−.69(1−η)+.004+η}. It is unweighted, as needed. ✓
  * *Divisor bound.* FLIP §3.1 (6) is an unweighted moment. With q > 1000/ε and Markov it gives L^{Δ_x+2ε}, where Δ_x ≈ S(2 log 2 − 1).
  * *Outside part U.* The FLIP §3.2 block moment with B = 1 gives τ(U) ≤ L^ε. Small primes below L²⁰ contribute only w^{O(1)}. ✓
* **Mass at one k.**
  * Full rank of the a × ω(k) sign matrix gives 2^{a−ω(k)} affine solutions g, and each has 2^{ω(k)} roots.
* **COVER §1.** Its hypotheses hold:
  * C = 19 > 2ρ log 2 + γ′ + 2, since ρ < 1;
  * the band primes are ≥ L²⁰;
  * the shifts [2 z_r (k/r)^{−1}]_r / r are independent and uniform on the nonzero residues, given g₁ | b, g₂ | V and J ‖ k. The moduli gJ² are coprime and p^{o(1)}, so the FLIP §2.1 arc law applies.

  The union bound Σ 1/(gJ) ≤ L^{3+o(1)} against L^{−10} is fine. The deterministic choice of J ⊂ primes of k is covered by summing over all J. ✓
* **Exponents.** 2^{a−m} ≥ L^{2 log 2 − γ − O(ε)} triples per k, and there are ≥ X L^{1−2 log 2} distinct k. The product is Y L^{1−O(ε)}. ✓
* **Density sanity (independent check).** The upper bound is tight and is attained by the linked set.
  * Ambient mass is dominated by k whose x has about 2w band primes, about X L^{1−2 log 2} such k, each with about 2^{2w}·L^{−γ} roots.
  * So "linked" is L^{o(1)}-dense in the ambient family, as claimed. Nothing hidden is being lost.

### §4, deletion (hand-checked)

* **Model main term.** The model's main term equals the (4)-extension main term by CRT; I checked m·#{roots ≡ a mod m}/(Mρ).
* **Exceptional primes.** O(L²) of them, each ≥ L²⁰, cost ≪ L^{−18}.
* **Suppression.** It costs ≤ 3Σ_{r|k} 1/r ≪ L^{−19}.
* **Subset inversion.**
  * The coefficients satisfy |f̂(S)| ≤ 2^{|S|}.
  * The truncation error is ≤ (1 + 3^T)·binom(H, T).
  * With T = 1000w the tail is ≲ (12e/1000)^T, which is negligible.
  * The list counts and moduli are p^{1000w/exp(w^.98)} = X^{o(1)}. ✓
* **Example marks.** The exceptional primes for c² ≡ −4pf divide 1 − 4pfg ≠ 0. ✓

## 3. Machine replays

Run in scratch `/tmp/cusp_rev.ZZX9r2` (`mktemp -d`), with `uv`, `ulimit -v 2e6`, a single process, each under 2 min.

| check | what | result |
|---|---|---|
| A | §1 interface (k ∣ p+4Gu², d = g, debt c) at 30 hard primes near 10⁵ | 2,333 instances OK |
| A2 | lock algebra (k₀ ≡ 3 mod 4, t·x₀ identity, gcd(b, x₀) = 1) for p ≡ 1 (840) near 10⁶ | 317 OK |
| F1 | (1) is empty at odd square p (q² for odd q < 400, k < 500) | 0 roots found |
| B | Gauss correspondence Σ_classes #primitive W / \|Aut⁺\| = ρ_g(k), for g ∈ {1,3,5,7,11,13,15,21,35,39}, k < 400, (k,g) = 1 | 3,010 pairs exact (includes the order-6 form at g = 3) |
| B2 | B r − k u = (FW)₂ and u ≡ −s̄ mod r | 1,207 OK |
| F | ρ_g(j) ≤ (1*χ)(j) | 7,329 OK |
| G | subset-inversion truncation bound, H ≤ 8 | max err/bound 0.25 |
| C | (4) sanity at X = 4·10⁴, g ∈ {3,7,15,35,105}, Y ∈ {X/8, X/3}, M ∈ {1,7,11} | \|actual − main\| ≤ 16 against counts of 1–1,270 (X^.75 = 2,828) |

Check C first returned all zeros with a fake p having (p/g) = +1. That is correct behaviour, and it is the reason for fix 3 below. This is numerical sanity only; it is not evidence about asymptotic sizes.

## 4. Stress points and challenges

1. **Exact population versus ambient.** (4) is proved for all k in a progression. Linked k are cut out by b | x with b ≍ X, a congruence of power-size modulus that (4) cannot impose.
   * The note correctly transfers only through the mass comparison (3) and says it gives no asymptotic on linked triples.
   * The consequence is that events of ambient probability L^{−o(1)}, k-dependent events, and arbitrary c-sets cannot be deleted. The text says this in places, but §0 does not say it clearly enough (fix 6).
2. **What is conditional.** (4) is unconditional. Dirichlet GRH, treated by the campaign as Lean-checked and unrefereed, enters at:
   * (5), through Littlewood's L(1, χ) bound;
   * the §3 t-supply;
   * FLIP's profile masses and rank (inherited);
   * the §4 example.

   Without GRH the upper bound (3) loses a factor up to log g per g unless one averages L(1, χ_g) over g. That is plausible, but it is not done here. The label is consistent with repository convention, but it should say where GRH is used (fix 2).
3. **Adapted inputs.** Three inputs are new adaptations rather than citations, and none has been reviewed as adapted:
   * FLIP §2.1 run on p/(4b) at modulus t(t+1)/4;
   * FLIP §3.1 (6) at q > 1000/ε;
   * FLIP §3.2 with B = 1 and C = ⌈100/σ⌉.

   I checked the exponent arithmetic, but I did not re-derive FLIP itself.
4. **Priority.** (4) is Hooley's method: the Gauss correspondence, then incomplete Kloosterman sums with Weil–Estermann, then Erdős–Turán. Compare Hooley 1963/64 on roots of quadratic congruences and Tóth 2000; DFI is the prime-modulus analogue. The note gives no attribution (fix 1).
5. **Hidden structure.** (−g/k) = −(p/g) for every k in (1), so only g with Jacobi (p/g) = −1 ever contribute. This is consistent with everything in the note, but it is not stated.

## 5. Required fixes, by location

1. **§2, before (4): attribution.** Attribute the method to Hooley's equidistribution of quadratic roots. Optionally also cite Bykovskiĭ, Tóth, and DFI for prime moduli. State that no novelty is claimed for (4).
2. **§0 Label: inputs and where GRH is used.**
   * State that (4) is unconditional, and list where GRH is used: (5), the §3 supply, the FLIP inputs and the §4 example.
   * Add DILATE §2 (interface and transfer template) and MESH §2 (template for the GRH estimate) to the inputs.
   * Mark the FLIP §2.1, §3.1 and §3.2 variants as new adaptations that have not been reviewed.
3. **§1 or §2: the Jacobi condition.** State that (1) is empty unless the Jacobi symbol (p/g) = −1. This also turns the F1 cell into a one-line proof.
4. **Notation collisions.** Rename where symbols clash:
   * u is the §1 lift and also the §2 Z-coordinate;
   * m is (k, M) in §2 and ⌊ρw⌋ in §3;
   * a is a class mod M and also ω_{M₀}(x);
   * ρ is the root count and also an exponent ratio;
   * M is a modulus while 𝓜 and M₀ are prime bands;
   * Y is used differently here and in FLIP §2.1.
5. **§4, final sentence.** Define "uniform-in-translate spacing test" and "old label" with pointers, or delete the sentence.
6. **§0 Result and Scope.** Add that deletion applies only to c-local events with probability ≤ L^{−δ} uniformly in g, transferred to linked triples by mass comparison. State that there is no equidistribution on linked triples and no k-dependent events.
7. **§0 Review.** Record this review.

Optional:
* §3: replace "≫ 1/w by Mertens" with the true ≫ 1/log w (harmless as it stands).
* Remark that the GRH in (5) is avoidable by averaging over g.

## 6. Coverage and what was not checked

**Checked by hand:**
* §1;
* the whole §2 proof and its exponents;
* (5) and (6);
* §3's accounting and its interfaces to CHARGE §3, COVER §§1–2 and FLIP §§2–4 (exponents at typical profiles);
* §4's error budget;
* the F-screens.

**Checked by machine:** the rows of the table in §3.

**Not checked:**
* the internals of FLIP, COVER, DENSE and CHARGE beyond the cited statements;
* the van der Corput discrepancy at the new progression;
* GRH-based prime-sum details beyond their size;
* any asymptotic-scale numerics;
* a literature priority search beyond recognising the Hooley method.
