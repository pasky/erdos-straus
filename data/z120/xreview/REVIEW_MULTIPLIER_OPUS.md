> Independent Opus 5.5 review of the z120 pin `4e3cc6b04` (2026-12-28 UTC). Line numbers and verdicts refer to that pin.

# Review: z120 `MULTIPLIER.md` (cross-lab Opus review of Astra work)

**Pin:** `4e3cc6b047020fe0d9c099e9e07c006f458b6d96`, file `notes/z120/MULTIPLIER.md` (542 lines) and `scripts/z120_multiplier.py`.

**Scope I covered in full:** §1 (common-prime valuations and the two-occupied midpoint), Theorem A and the §2.3 addendum (rigidity and common-slot separation), Theorem D (§8), the §8.1 examples, Theorem E (§§9.1–9.3), Corollary 9.4, Theorem F (§§10.1–10.2) and Corollary 10.3.

**Scope I covered partly:** §5 consequence 3.

**Not checked:** Theorems B and B′, §3.2, the §4 splice criterion (4) beyond replaying its example, and Theorem C and §6.

**Inherited interfaces I did not re-audit:** the seven-chart atoms and counts (2) from z78/z79 WILD_ES; BLIND §§1–3; the STEER §§2–4 statements; the clean-scale transfer (z79 §8, log-free density (7)) as used in §6.3 and z117 CAT4 §9; Linnik, Siegel–Walfisz, Brun–Titchmarsh and Pólya–Vinogradov. I treated these as black boxes and checked only that they were used consistently.

## Verdicts

| item | verdict | severity of issues |
|---|---|---|
| §1 valuation identity and two-occupied midpoint | **ACCEPT** | none |
| Theorem A (§§2.1–2.2) | **ACCEPT-WITH-FIXES** | local: a missing strictness hypothesis and an unproved lemma |
| §2.3 addendum (shared level Q₁=Q₂) | **ACCEPT-WITH-FIXES** | the same strictness hypothesis |
| §5 consequence 3 | **ACCEPT** (arithmetic checked) | none |
| Theorem D (§8) | **ACCEPT** | none |
| §8.1 examples | **EVIDENCE, replayed** | none |
| Theorem E, including the §9.3 rival exclusion | **ACCEPT** relative to the listed interfaces | cosmetic |
| Corollary 9.4 | **ACCEPT** | none |
| Theorem F | **ACCEPT-WITH-FIXES** | local: it re-derives STEER internals and silently changes E's parameters |
| §10.3 (least nonresidue) | **ACCEPT-WITH-FIXES** | local: it extends STEER beyond its stated range |
| §0, triage and STATUS delta | **fixes required** | form: overclaim wording and an undefined term |
| B, B′, §3.2, §4 criterion, C/§6 | **UNCHECKED** | — |

I found **no fatal issue**. I found no averaging leak: every random choice (the path, s, the tags) is used only to *select* parameters, and every final statement is a deterministic statement about the actual primes that the transfer produces.

---

## 1. §1 and Theorem A

**§1 valuations (lines ~25–31).** I re-derived Np/T_j ≡ 4a_j (mod p) using 4Z_i ≡ 1 (mod p) and p-integrality of p·r_ij. I also re-derived the midpoint bound: 1/v+1/w ≤ 4/(p+1) against 1/v+1/w ≥ 12/(p+3), using u ≥ (p+3)/4 for p ≡ 1 (mod 8). Both are correct, and no size bound is used, as stated.

**Theorem A.** I re-derived every step of the following:
- the chart reductions I_a, I_b, II_a and II_b, including h = (4ga²+1)/q_*, (4v−1)b = cp+a, and the II_b share formulas;
- the J-parity separation: 1/F has odd numerator, Q−1/F has even numerator because fk ≡ 1 (mod 4);
- the pole rules at −F_i and −G_i, derived from T − R₁ = (1−λ)(R₂−R₁);
- every case in §2.2.

I checked the following identities symbolically with sympy:
- the II_a mixed-lead formula t = F₁+G₁−F₁G₁/F₂;
- the common-lead formula (2) for II_a;
- consequence 3's reduction, t·Q = 8D₁D₂/(D₁+D₂)+1, which gives D₁+D₂ ∣ 8D₁D₂.

The remaining case contradictions also hold:
- the valuation argument at primes of s₁ for (2);
- the 2-adic argument for II_b, where (4v−2)/(4v−1) has valuation 1 and the right side has valuation ≥ 2;
- the I_b inequality (1−ρ)F₁+ρF₂ > (1−ρ)G₁+ρ(F₂−G₂).

**Required fixes (local):**

1. **Strict convexity is missing from the statement.** Line 37 says "any convex combination". With λ = 0 or 1 the "combination" is just one donor row, so the conclusion Q₁=Q₂ fails trivially when Q₁≠Q₂. The proof uses strictness in three places:
   - the "nonzero constants" in the aligned case (C = 0 ⇔ λ ≡ 0);
   - the §2.3 sentence "the paid entry at y unchanged from row 1, impossible…" (line ~111), which actually forces λ ≡ 1;
   - B′ implicitly.

   Fix: state 0 < λ < 1 (a nontrivial combination) in A and in the addendum, and replace the §2.3 justification with "forces λ ≡ 1, a trivial combination".

2. **Unproved lemma: "the output shares are p-integral"** (line 55). This is needed because λ may be p-adically non-integral, so §1's argument does not apply. The claim is true: for prime p, no denominator of a solution of 4/p = 1/x+1/y+1/z is divisible by p². Here is a short proof to insert:
   - Type I with p² ∣ z, or exactly one p-multiple: the p-valuations do not match.
   - Type II, (my−N)(mz−N) = N² with N = px and m = 4x−p: p² ∣ y forces d = pd₁ with d₁ ≡ −x (mod p). Then x+d₁ = kp, so y = kp²/m with p ∤ m, hence m ∣ k. But m ≥ (2k−1)p > k, a contradiction.

   I also brute-forced all 4720 solutions for primes p < 700 and found none divisible by p².

## 2. Theorem D (§8)

The proof holds. Here are the key points I checked:
- **The step-1 gcd.** On each odd prime-power block of Q, δ ≡ ±1. So gcd(Q, r+M) is exactly the product of the full blocks where δ ≡ −1, and requiring (t,s) = 1 forces δ = +1 on s². L > 1 is automatic because Q ≡ 3 and s²t² ≡ 1 (mod 4).
- **The signs.** 4γa² = 4Yα/r ≡ Mα/r = αδ = (−,+,+) = η, and η = −αβ follows from β = −δ. The ratios j/i run through ρH and the products 4γij run through ηρH, with H the even-minus subgroup. Since η ∉ H, the two cosets partition all eight sign vectors, so exactly one of the eight tests equals all-minus.
- **Divisibility.** γi = Y/(rī) divides Y and j divides Y, so the product γij divides Y² even when labels overlap.
- **The "one fewer label" variant.** The tests become ρ·{1, α, η, ηα}, which is exactly the face with fixed s-sign. Correct.

**Control.** I scanned 400 primes p ≡ 1 (mod 840) above 840 001 at Q = 3675 (both sides, all divisor configurations) and found **zero** configurations satisfying D's hypotheses. That is expected, since the hypotheses are non-generic, so D's verification here rests on the hand proof plus the curated examples.

**Replay.** `scripts/z120_multiplier.py` ran in 31 s (ulimit −v 1.8 GB). All assertions passed, and the output matches §§4, 7 and 8.1 exactly:
- unique completions at the four §8.1 rows, each with t = 7;
- the weight 790902593/798912248 for §4's positive example;
- the panel, where only 8813281 has square-pair levels, with clean counts (0,6), (0,0), (0,0).

I independently confirmed the §8.1 table's sign claims: c/a = (+,+,+) for the product row (569, 7919) and (+,+,−) for the ratio row (173, 23). This is single-engine EVIDENCE plus my replay of the same engine; it is not an independent implementation.

## 3. Theorem E (§§9.1–9.3)

**§9.1 arithmetic (all checked):**
- Splitting for −g₀ at ℓ, t_i, f and f′. At f this needs (f/g₀) = (−v/g₀) = −1, which follows from p being a nonsquare at g₀ with g₀ ≡ 1 (mod 4).
- k ≡ Q ≡ 3 (mod 8).
- g₀ ∥ Z, from pQ+1 ≡ 4g₀a²p/f (mod g₀²); a₀ ∥ Z similarly.
- w ∣ ps²+f, w ∤ p+f_i, and (w/f) = (p/w) = −(w/f′) by reciprocity, since f ≡ 3 (mod 4).
- a/b₀ ≡ 4g₀a² (mod Q), which is neither +1 nor −1 at s. So the original defect is not an involution.
- Q²−1 is prime to g₀, a₀ and w, using v nonsquare, f ≡ 2 (mod a₀²) and 4f′ < w.
- Cleanliness: C = (ps²+f)/(4g₀a) ≡ f/(4g₀a) is a unit mod p. Coprimality to a, i.e. w ∥ ps²+f, is equivalent to w ∥ Z because k(ps²+f) = 4Z+4g₀a², and that is secured in §9.3. Good.

**§9.2.** With δ_t = αη_t, the readback r/M ≡ 1/(4abγ) = αη = δ is correct, and both pairs are clean, because a+b ≡ 2a (mod s) and c+d ≡ 2c (mod t).

**§9.3 rival exclusion (the most delicate step). I re-derived it and it holds:**
- **The completion list is exhaustive.** D = p^eF with e ∈ {0,1,2}, and e = 0 is the complement of e = 2.
- **Tail factorization.** The adjacent-digit allocation gives (N₀, N₂) = 1. Eliminating the largest N_j modulo ℓ leaves the exponent i−j ∈ {±1, ±2} on the marked factor, so at most 2 classes.
- **Exception count.** It is (P/W′)·log P·(ℓ^{−1/10} + log P/ℓ), against a main term P/(W′ℓ^{o(1)}). That needs log(1/μ) + log D_* = o(log ℓ), which holds because (4+ε)ν < λ. The progression count is valid because N_j ≥ Y₀^{1/3} ≫ m = P^{o(1)}.
- **Direct side.** I re-derived N ≡ −y/z² (mod ℓ), the equation 4^{1−e_γ} y^{j−ε} z^{E−2j−2e_γ} U = ±1, and the choice of (y,z) killing O(ℓ^{6/5}) bad pairs out of ℓ²/2.
- **Inverse side.** I re-derived γ ≡ g₀ and N ≡ 1/(4g₀²z′⁴) (mod ℓ), and the squared equation has height O(ℓ^{0.64}). The valuations at g₀, a₀ and 2 then force E = 2e_{g₀}+2e_γ, e_{a₀} = e_w, e_{g₀}+e_γ = 1+j and U = 1. Reducing at s, where N ≡ −1/(g₀a²), gives 4F ≡ ±(4g₀a²)^{e_{g₀}−j}, so e_{g₀} = j.
- **Final list.** Same-pair products have signs η, ηα, ηβ, never ηαβ = (−,−,−). Ratios using all four labels have sign αβ. So only (9) survives.

**Cosmetic:** "Q²−1 is prime to every marker on the other side" holds because markers exceed 2Q², with w handled separately. Saying this explicitly would help.

**Corollary 9.4.** Correct:
- the cost is log W′ ≪ m log ℓ ≍ log P/log log P;
- the J ≥ m condition for distinct prime t's is equivalent to λ ≥ 1/2;
- distinctness holds because Zj/i and Zi/j carry the unnamed tail R′, and products carry their γ.

## 4. Theorem F and §10.3 (transfer uniformity and the STEER modification)

**Transfer uniformity.** The §6.3/STEER §4 transfer bounds the *sum over all* primitive characters of conductor ≤ U of the absolute errors, independently of the minorant, and is applied against a coefficient sup of ≤ 1.03μ (or 3μ). It is therefore **uniform in any minorant chosen after (path, s)**. F needs only D_*W′ ≤ U = P^{1/A}, which holds because log D_* ≤ (2ξ+o(1)) log P and 2ξ < 1/A.

**§10.1 envelope.** I checked every step:
- **Per-coordinate union.** At each prime the either-choice indicator is bounded by original + extra.
- **Joint bound.** Conditioning on the path and applying Brun–Titchmarsh to s (at most 2 roots of s² per prime power; D ≤ T² ≪ H^{o(1)}; coprime to the base modulus) gives C·2^{ω}/φ(D_S). Integrating STEER (3) over the complement and summing gives O(10^{ω}/φ(d)).
- **Second moment.** "Drop the shorter requirement" leaves R·q^{min(i,j)}, exactly STEER (5)'s gcd loss. The q > Y_* estimate is untouched, since interval primes are below Y_*.
- **The ban.** It is logically sound: a surviving mixed path meeting an atom E′ would make E′ "possible", so all its interval primes would be banned, so the original path would meet E′, which is impossible. The banned count is ≪ L_*^{3+ε/4} = o(log P/log log P) because ν(3+ε/4) < 1.
- **Costs.** The preload is 2n·log(3 log P) = (2ξ+o(1)) log P, and the charging is ≪ η^{−1}L^{3+ρ} = o(log P).
- **The w exclusions** (s² ≡ 1, f/f′, ±f) are exactly what is needed once s ≢ 2 (mod w). The w ∣ ps²+f relation becomes automatic because k ≡ 1/f (mod w).

**§10.2.** Correct:
- The ratio c/b ≡ ρα = −1 when ρ = −α, and the product satisfies 4γbd ≡ ηαβ = (−,−,−) when ρ = 1.
- Pigeonholing over φ(Q)² residue pairs gives 3^n/Q² assignments, and log Q = o(n).
- Valuation readback and the size separation (P^{2ξ} vs P^{1−ξ} vs P^{2−2ξ}) give distinctness modulo exchange. The overlap of d and γ is harmless because D uses only c, d ∣ Y.

The upper-bound remark (coefficient log 3, from ≤ 3τ(Y²)) is also correct.

**§10.3.** The Pólya–Vinogradov second moment Σ_b|Σ_t(b/t)|² ≪ GN + N²y log y gives at most O(G/N + y log y) = o(G/log G) bad b. Siegel–Walfisz for ℓ (mod 4g₀) and for the s base modulus is appropriate, and the ζ log P cost of fixing first digits through g₀ is correct.

**Required fixes (local):**

3. **F, line 471: "Keep the parameters of E" is inaccurate.** §10.1 changes a₀ from size ≍ ℓ^{1/100} to a fixed prime with a prescribed nonsquare, replaces f ≡ 2 (mod a₀²) with f ≡ −v_a + a₀, drops s ≡ 2 (mod w) and s ≡ 1 (mod ff′), and makes s random in [H, 2H]. E's uniqueness machinery (§9.3 used a₀ ≈ ℓ^{1/100}) therefore does not transfer; F correctly claims no uniqueness. Restate F's parameter list explicitly.

4. **Label the STEER modification as a re-derivation.** §10.1 is not a use of the STEER interface: it modifies STEER's internal envelope Z_E, its estimates (3)–(5), and the path ban. I checked it at the level written, but it should be labeled as a new derivation that needs its own cross-review (or a STEER erratum-style addendum), rather than being covered by STEER's existing review.

5. **§10.3, line 533: STEER prescriptions are extended beyond B.** STEER §1 allows prescribed sets only on b < q ≤ B, with all units after B. §10.3 prescribes squares up to g₀ ≍ ζ log P ≫ B. It is valid by STEER §2's per-prime sampling (half density minus a BLIND discard of at most 2/(log 3q)^{1/2} leaves at least 1/4, so R_q = 8) and §3's "any a_q ≥ 0 digits". Say this explicitly as an extension, not as "allowed directly". Related: STATUS l.128 already gives arbitrary signs through c log p with large H_ES, so the novelty in §10.3 is only the *combination* with F.

## 5. Form, §0 and the STATUS delta

6. **"Exponentially many" (line 5) is misleading.** The count is exp(c log p/log log p) = p^{c/log log p}, which is subpolynomial. Write the count explicitly.

7. **The STATUS delta says "hard primes", which is undefined.** Replace it with "primes p ≡ 1 (mod 840)", plus the least-nonresidue clause, and add "selected primes, not every p".

8. **Triage "HEADLINE candidate" is an overreach.** F/10.3 is a selected-prime construction: these primes are ES-soluble by construction, and the result is a joint multiplicity-plus-search-height statement. It is neither a theorem about ES nor an improvement of a listed relaxation's bound. A FRONTIER §3/§6 entry (BARRIER-SCOPED or "selected-prime structure"), with at most one compressed STATUS clause next to the STEER row, fits the gate better. Priority is unchecked; the same applies to the classical n_p ≫ log p infinitely often.

9. **Cosmetic:**
   - Symbols are heavily overloaded (L, ℓ, B, Q, H, D, M, and "B" for both the prime product and STEER's B); a notation table would help.
   - The §9.1 interface paragraph should name exactly which STEER bullets are used.
   - Theorem B's label should note the strictness assumption once item 1 is fixed.

## 6. Residual uncertainty and skipped parts

- **Inherited inputs.** All PROVED labels for C, E and F remain relative to the black-box interfaces listed at the top. In particular I relied without re-checking on: STEER (3)–(6) and its §4 bullets, the existence of clean scales, the minorant's ≤ 1.03μ coefficient bound, and the z78 atom counts (2).
- **The §9.3 exclusion** is the part most worth a second reviewer. I re-derived it line by line, but nothing computational controls it, since the parameters are astronomically large.
- **Not reviewed:** B and B′ (the moment matching of §3.1), §3.2, the §4 criterion (4) and its "(g−h, st) = 1" claim, and Theorem C/§6 (planted code, forced-level shutdown, sieve). Their PROVED labels carry no review from me.
- **Scratch scripts** (in `/tmp/rev_mult/`): `vp.py` (the p² brute force), `sym.py` (the symbolic identities) and `dctl.py` (the random-prime control for D). I made no repository writes.
