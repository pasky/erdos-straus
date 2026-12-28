> Independent Opus 5.5 review of the z120 pin `4e3cc6b04` (2026-12-28 UTC). Line numbers and verdicts refer to that pin.

# Supplement: SPLICE §§1–8 first-pass theorem and the use of §10 padding

**Pin:** `4e3cc6b04`. Read-only; scratch files are in `/tmp/rev_splice/`.
**Scope:** the proofs of the §1 theorem (§§3–8) and the §10 padding as used in the §10 corollary. This does not repeat my first review.

**Verdict: ACCEPT-WITH-FIXES.** I re-derived each proof below and found no fatal or substantive gaps. One clause in the §10 corollary is asserted without proof but can be repaired. The other fixes are wording.

## Verdicts by step

| Step | Verdict | What I checked |
|---|---|---|
| §3: (3) and (5) | ACCEPT, relative to `MINWIND` §6 | (r₁,x)=1, since a shared factor squared would divide p. min(Cx, D₁r₁) ≤ √p, the divisor count, and at most two starting rows per word. |
| §4 arms | ACCEPT; the compactness step is taken from upstream (see below) | The bounded shift in `MINWIND` §8.2 uses only A letters ("only f letters F"). So the first tape of an arm is pure A, and every marker in U is a bottom row of some prefix of (6), of height ≤ η√p. |
| §4.1 | ACCEPT | W = AᴶR gives c₀, d₀ affine in J. In condition 1, g,h,v,m ≤ L, and \|l\| ≤ 2hm because gcd(2hx, m r₁) divides 2hm. The unbounded D₁ is never needed: the nonconstant factor divides p+4Cx² whatever D₁ is. Eliminating J gives a nonzero divisor of a²s²p + 4C(av*−ub*)², so p^{ξ+o(1)} bad J ≪ N. Averaging over J only selects auxiliary paths. |
| §4.2 | ACCEPT | A partner neighbourhood (radius O(n⁻²) ≤ p^{−2θ}) lies at distance ≥ 1/(2n) ≥ p^{−3θ/2}/2 from the point. That is larger than the bin length p^{−7θ/4}, so it touches at most two other bins. Each conflict survives with probability O(1/log p), using only first moments. O(1) shells give a polylog retention fraction. A denominator from the fixed unit block has a unique column, so condition 2 covers it. |
| §5 rule S | ACCEPT | Discrepancy ≤ 36η²p < p, so consecutive markers lift to a progression of step 2 inside (−2K+2, 2K). Hence b, b′ ≤ 2K+1 < L. The height of (5) is ≤ 2L√p and 12Lη < 1, giving exact equality. Forward and reversed classes mod 2 are disjoint, and "all reversed" fails because 2−b ≤ 1. So the marker must be the case excluded by §4.1(1). |
| §6.1 compulsory marker | ACCEPT | 2u > √p from (2s−1)² < p. D₀²\|x−n/D₀\| ≤ 2η²; n < D₀ by parity, and \|x−n/D₀\| ≥ 1/D₀ otherwise. (n,D₀)=1, and pnk ≡ ±1 from R₁₂R₂₁ ≡ −1. The bottom row of Z₀ has height ≤ 3D₀, giving 18η² < 1. Equal bottom rows give equal words (the quotient is an upper unipotent B power). WB is an arm prefix in the reversed case. Contradiction with (8), or with condition 2 when k=k′. |
| §6.2 power gap | ACCEPT | Item 1: only s=J survives. Item 2: O(FM) labels of height O(JFM) = p^{1/2−λ+ξ} = o(√p). Item 3: the prefix denominator is j(2J−1)+1, which I recomputed. Item 3 also gives Σⱼ(1 + p/(MJ²j²)) = O(√p). Item 4: O(F) values of x. The case split between same-tape and opposite-tape ends gives 4ν ≥ 2F. All lists are closed under reversal and disjoint from U. |
| §7 masked supply | ACCEPT, relative to `WINDSEMI` §19 | Each forbidden marker determines O(1) whole slits, so it costs O(1) in μ. The level counts O(M/p^σ) and O(p log p/Z) per band sum to O(p^{(1−σ)/2}√log p). Arms cost ≤ F+O(log p) switches. Pigeonhole gives ≫p^{σ−1/11} ≥ p^{8/11}. |
| §1 closure argument | ACCEPT | Every supply marker lies outside the forbidden set. That set is (T∖U) ∪ (the §6.2 list) and is closed under reversal. So any circuit using only the union of supply markers, closed under reversal, satisfies S (by §5) and avoids the §6.2 list (by §6.2). |
| §8 greedy block | ACCEPT | The minimum is nondecreasing and stays ≪p^{1/11}. Each step's compulsory marker lies outside U. A later step with the same u would have to use that marker, so all u in a block are distinct. A block start has forbidden_start ⊆ forbidden_t for every later t, so markers of every block return are allowed at the start. Closure under reversal and tape exchange holds because deletions are symmetrised on both tapes. |
| §8 prefix-freeness | ACCEPT, relative to `EISEN` §6 | Z starts with A because both B slits of the base are common. HZH⁻¹ is integral and nonnegative. The LR factorisation is unique, and the number of B-runs strictly increases. A pure A power gives an upper shear, which again adds R letters. |
| §10 padding (corollary) | ACCEPT-WITH-FIXES | Subset sums give 2^{\|D\|} ≤ 1+H\|D\|. The coefficients 1−ε_d are ≥ 0. The total 3S is odd. The outer exponents are kept, and u (respectively u′) is the larger initial (respectively terminal) exponent. Distinct u stay distinct. Winding 3S ≤ p^{1/11} by the strict margin in σ. |

## Replays

- **Convergent inclusion in §6.1.** On 200,000 random positive words, every regular convergent with even numerator and odd denominator was the fraction of a prefix ending at a complete B-run. That inclusion is all §6.1 uses. The converse is false (4 of the first 29 words fail it); the proof never uses it.
- **Weak control for prefix-freeness.** At p=409, I took all 2,483 paired returns with three-run first tape, grouped by winding. No two in the same class are comparable on either tape.

## Required fixes (local or cosmetic)

- **S1 (local; §10 corollary, ".03 log p").** The proof establishes the version with exclusion ⌊p^{ξ(ε)}⌋/2 and \|I\| ≥ p^{Δ−ε}. It never derives the simultaneous claim "\|I\| = p^{Δ+o(1)} with no based winding ≤ .03 log p". That claim does follow by diagonalising: take ε(p) → 0 slowly enough that p^{ξ(ε(p))} ≥ .06 log p and p ≥ p₀(ε(p)). Add that sentence and note that .03 is arbitrary (any c log p works). Otherwise state only the ε-version.
- **S2 (cosmetic; §10 and §11 padding).** Justify "no new projected markers". Concatenating factors in Θ ⊂ Γ₀(p) leaves bottom rows unchanged mod p projectively. For the second tape the same holds because the lower-left entry of HPH⁻¹ is pb ≡ 0 (mod p). Reversed factors add only reversed markers, which are already in the closure.
- **S3 (cosmetic; §1 first bullet).** "the `WINDSEMI` §19.7 supply itself" should say the J-prefixed, pruned modification of §4 built with the method of §19.7.
- **S4 (cosmetic; §5).** Say that the bound 3η√p holds because each intermediate prefix of (6) has h ≤ η√p. It does not come from t₀−2j, whose numerator could reach (2K+1)η√p.
- **S5 (cosmetic; §4.1(1)).** State that D₁ is unbounded and is not used.

## Reliance (not independently verified)

- `MINWIND` §6: the packet classification and the reduced-packet inequalities behind (3) and (5).
- The compactness and expansion argument of `MINWIND` §8.2 and `WINDSEMI` (32), applied to the new J-prefixed, pruned anchors in §§4 and 7. This mirrors FLOW §10.1 and is the most delicate interface.
- `EISEN` §§6, 8, 10: nonnegative lifts and LR counts, common slits at the base, the geodesic realisation.
