> Independent Opus 5.5 review of the z120 pin `4e3cc6b04` (2026-12-28 UTC). Line numbers and verdicts refer to that pin.

# Supplement: proof audit of MULTIPLIER §6.3 and §4, and the λ endpoints (pin `4e3cc6b04`)

**Summary:** §6.3's transfer step, the only part of §6.3 that E and F inherit, is ACCEPT (relative to an inherited zero-density input I did not re-audit). The §4 splice is ACCEPT, with one precision note on its progression claim. The endpoints λ=0,1 are excluded automatically, so I withdraw fix 1 of my main verdict.

## A. Endpoints λ=0,1 in Theorem A: confirmed excluded

Your point is right. A donor row (1) is (s²/X, s²/Y, 1/(pZ)), since 4/(p+F) = 4s²/(ps²+f) = s²/X, and the same holds for Y. The row is clean, so gcd(X,s) = gcd(Y,s) = 1, and s > 1. So s²/X and s²/Y are not unit fractions, and no donor row is itself an admissible target.

A weight λ(p) ∈ {0,1} would make the target equal to a donor row, so these endpoints never arise. The note already says this at line 49 ("neither endpoint alone is integral"). The exclusion survives the §2.3 addendum's "same row twice with permutations", because each row on its own is still non-unit.

It covers the three places I flagged:
- **Aligned case:** C = 0 means G_* = G₂, so λ ≡ 0 and T(p) = R₂(p), which is excluded.
- **§2.3, Type I pole case:** the argument forces λ ≡ 1, so T(p) = R₁(p), which is excluded.
- **II_a with common lead:** C ∈ {0,1} would need t = F₂ or t = F₁, which is impossible because the F's are nonintegral.

**Correction to the main verdict:** I withdraw fix 1 ("strict convexity is missing"). At most it is cosmetic: the line-49 remark could be cited at those three uses. Fix 2 (the lemma that no ES denominator at a prime p is divisible by p², with my short proof and the brute-force check) still stands as a local fix. My statement that the proof of Theorem B′ "implicitly" uses strictness is also withdrawn.

## B. §6.3 audit

**What F and E actually inherit.** They use only the clean-scale transfer, in the form used by §§9.1 and 10.1:

> On clean scales, P = U^A, the sum over all primitive χ of conductor ≤ U of |Σ_p g(p/P) χ(p) log p − δ_χ IP| is < IP/5.

They combine this with the coefficient-supremum lower bound. They do not use the tail sieve or the last-factor exclusion in §6.3; those serve Theorem C only.

**Transfer step: ACCEPT, relative to that input.**
- **Coefficient bound.** f = λ⁻·1_W is periodic mod dW for each d of the sieve support. So every character in its expansion has conductor dividing dW ≤ WU^{1/2} ≤ U.
- Each coefficient satisfies |ĉ(χ)| ≤ E|f|, taken over Haar units of the full modulus.
- Distinct characters in the expansion come from distinct primitive characters, so the error sum is bounded by the inherited sum.
- **No imprimitive correction is needed.** Every prime of the modulus is below z = P^δ (in E and F: below T, or a marker ≤ Q^{O(1)}), hence below P. The smoothed sum only sees primes in (P,2P).
- **Prime powers** contribute O(U²√P log P) = o(P) for A > 4.
- **Lower bound.** Σ f(p) g log p ≥ μIP − 3μ·IP/5 > 0, and f ≤ 1_surv pointwise.

The inherited input is a Gallagher-type statement (x ≥ Q^C, no exceptional zero on clean scales). It is plausible and standard in shape. I did not re-audit z79 §8, STEER (7), or CAT4 §9.

**Uniformity.** The error bound does not depend on the minorant. So any minorant built after choosing (path, s, tags) is covered, provided its level is ≤ U. E and F respect this, since log(D_*W′) is o(log P) in E and ≤ (2ξ+o(1)) log P < (1/A) log P in F.

**Lower sieve: ACCEPT.**
- **Roots.** Slopes are 1 or l ≤ Q, and constants are l or 1. All primes ≤ Q and all pairwise determinants lie in W. So outside W the d roots are distinct and nonzero, and the local mass on prime inputs is d/(r−1).
- **Sieve product.** V ≍ ((W/φ(W))/log P)^d holds because all primes of W are below z.
- **Fundamental lemma.** The sieve parameter is s = 1/(2Aδ), which is large, so μ ≥ V/(2φ(W)).
- **First moment.** E|λ⁻| = 2E[λ⁻₊] − μ ≤ 2V/φ(W) − μ ≤ 3μ, because E[1_surv] = V/φ(W) exactly in the product model.
- **Level budget.** log W ≍ ℓS² + (K+L) log Q ≪ ℓ, so ℓ ≍ c log P gives W ≤ P^{δ/4} ≤ U^{1/2}.

**Squares and largest factor: ACCEPT.**
- **Squares.** Removing r² for r ≥ z costs ≤ Σ(P/r² + 1) = O(P/z + √(PQ)) = o(M).
- **Tails.** They are > 1 and z-rough, so each has ≤ 1/δ prime factors and is squarefree.
- **Progression for L_*.** It is one class mod aW/B, since u's primes are ≥ z and so prime to aW. Conversely, every member of that class gives p ≡ c (mod W) with p integral. The length is ≫ z/(3QW), which exceeds the error term P^{δ/3+o(1)}.
- **Upper sieve.** The forms are L_*, p, and the other d−1 tails: d+1 forms with distinct roots outside W, matching M's exponent d+1. The bound is O_{δ,η,d}(M/u).

**Nonconstant digits: ACCEPT.**
- **Digit range.** Tails are squarefree, so digits lie in {0,1,2} or {−1,0,1}.
- **Marking.** Eliminating L_* mod ℓ via the fixed tail residue leaves a nonzero exponent, of size ≤ 2, on a marked preceding prime. So that prime lies in ≤ 2 classes mod ℓ.
- **Harmonic cost.** By Brun–Titchmarsh over [z, 3PQ] (valid since z ≫ ℓ), a restricted prime costs O_δ(1/ℓ). An unrestricted one costs O_δ(1), and there are O(1/δ) of them.
- **Planted residues at H₀.** g_ν ≡ −1/(4R²) and A_i ≡ R (mod ℓ), because the tags are 1 at ℓ. So the planted part takes O_K(L+1) values.
- **Total loss.** ≪ M(ℓ^{o(1)} + L + 1)/ℓ = o(M), because L ≤ ℓ/log ℓ. This is exactly why that cap appears in C.

The implied constants depend on δ and η, but the loss factor tends to 0 as ℓ → ∞, so this is harmless.

**§6.3 cosmetic issues:**
- The phrase "smoothed prime-log sums from their principal term" should state the inherited statement as an explicit displayed hypothesis.
- It should note that the excluded tests are taken modulo ℓ as necessary conditions for tests modulo l (or Q).

I did not re-audit the §6.2 derivation of the face equations (p^i b₀ = −1 with |i| ≤ 2); that is C-specific.

## C. §4 splice audit: ACCEPT

- **(3).** The remainder is 4/(ps²) − 1/(ps²Z) = k/Z, with k = Q/s². Then (kX−Z)(kY−Z) = Z², and 4Z ≡ 1 (mod k) gives D ≡ −Z ⇔ 4D ≡ −1 (mod k).
- **Integrality.** From D/Z = A/B in lowest terms, AB ∣ Z, Z = gAB and D = gA². C = (A+B)/k is integral because gA is a unit mod k and D+Z = gA(A+B) ≡ 0.
- **Row parameter.** F = (4D+1)/Q, re-derived from f = 4X − ps² = (4D+1)/k.
- **Cleanliness and gcd.** Cleanliness is equivalent to (C,ps) = 1. The coprimality (C,AB) = 1 follows from A+B = kC with (A,B) = 1. So **g is the exact gcd of the triple** (X, Y, ps²Z), while gcd(X,Y) = gC. Wording precision only.
- **(4).** gAA′ ∣ Z when A′ ∣ B. Modulo Q/s², 4gAA′ ≡ −A′/A; modulo s², where s² ∣ Q/t², 4gAA′ ≡ −gA/(hA′). CRT applies because (s, Q/s²) = 1. Correct. The labels of the new triple are (1, B/A′) with gcd gAA′.
- **Cleanliness at p.** If p ∣ C_*, all three denominators would be multiples of p, which is impossible.
- **(g−h, st) = 1.** At q ∣ s, g ≡ h forces A′ ≡ A, so q ∣ 4gA²+1 = kf. Since k is a unit at q, q ∣ f and hence q ∣ X, which makes donor 1 unclean. The argument at q ∣ t is symmetric. Correct.
- **Strict interpolation.** All three rows share G = 1/Q and the same row form (1). The first coordinate is monotone in F, and F₁ < F_* < F₂ is equivalent to A < A′ together with gA < hA′. Correct.
- **Progression claim (precision note).** Z ≡ 1/4 (mod Q) holds for every p. So p mod 4·lcm fixes Z mod ghAA′ and Z mod Q together. That fixes the divisibilities, both donor congruences, and C mod s and mod t. So the splice pays at every large p in the class.

  However, the class mod 840·4ghAA′ does not fix v_{A′}(Z) (or v_g, v_h). So at some p in the class, donor 2's labels (h, A′, B′) may not be in lowest terms, and the stated gcds can change. The splice itself is unaffected, because (4) uses only the two congruences and divisibility. Fix: say "the splice pays" without asserting the exact labels, or add the classes mod A′², g², h² as well.

**Independent control.** I checked the first 30 primes p ≡ 384874729 (mod 840·4·257·29·883) directly by exact rational arithmetic, without factoring. In all 30, both donors are clean, the target D_* = 257·883 is a clean completion at pZ, and there is an exact convex interpolation with 0 < w < 1. g − h = 228 is coprime to 35, consistent with the (g−h, st) claim.

## D. Residuals

- Not re-audited: the clean-scale and zero-density input behind the transfer, the fundamental lemma constants, and the §6.2 face-equation derivations.
- Scratch scripts for this supplement: `/tmp/rev_mult/splice.py`. No repository writes.
