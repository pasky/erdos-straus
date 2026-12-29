# Review E of z127 BANK §§7–8 and the 2521 window at the end of §6 (`270c969b7`)

Reviewer: Opus 5.5 (cross-lab, hostile), 2026-12-29. Scope: **only** BANK §7, §8 and the last paragraph of §6
(“Even exact full generation can miss…”), read from `git show 270c969b7:notes/z127/BANK.md`. The dependencies were
read at `270c969b7`: LEAST §§1–3 (§2 Lemma, §3 Theorem), z116 REMDESC §1 (state definition) and §19.2 (floor
construction), and z81 CAP_ZERO §3. BANK §§1–6 (the full-generation theorem) are not reviewed here.

**Verdict: ACCEPT-WITH-FIXES.** No claim of ES and no CLAIMED proof. No error in substance was found in §8. The §6 example
is correct but not new: it is the z81 example and needs that citation.

## 1. §8 checked line by line

Setup: p ≡ 1 (8) is a large prime, so ℓ is odd. H ≥ 1 is the Linnik exponent, δ = ε/(10H), and F is the product of the
odd primes ≤ (δ/2)·log p, with ℓ excluded.

* **Size of F and ω(F).** log F = ϑ((δ/2)log p) ≤ (1+o(1))(δ/2)log p, so F ≤ p^δ. Chebyshev's ϑ(z) < z·log 4 already
  suffices, so PNT is not really needed. The count ω(F) ~ (δ/2)log p / log log p holds. ✓.
* **Branch ℓ ≤ p^δ.**
  * Take a prime k ≡ −p mod 4ℓF. The modulus is at most 4p^{2δ}, so k ≪ p^{2Hδ} = p^{ε/5}. ✓.
  * k ≡ 3 (4), and ℓF | x because 4ℓF | p+k with ℓF odd. ✓.
  * (ℓ/k) = (−k/ℓ) = (p/ℓ) = −1, because k ≡ 3 (4). ✓.
  * For each d | F, exactly one of G = d or G = ℓd makes −p/G a square mod the prime k. The map d ↦ G is injective,
    and ℓ ∤ F, so G is squarefree. This gives 2^{ω(F)} distinct G with G ≤ ℓF ≤ p^{2δ}. ✓.
  * Odd index holds because ℓ | x is a nonresidue at the prime k. ✓.
* **Branch ℓ > p^δ.**
  * We need q ≥ ℓ, which holds because (q/p) = −1.
  * b ≤ B(δ,ε) is bounded and b < ℓ, so b | F eventually (ℓ is excluded only above p^δ). ✓.
  * The prime h for modulus 4F is in a reduced class (q is a unit mod every r | F, since q > p^δ > r). With the shrunk
    cutoff (δ/(2H))log p we get F ≤ p^{3δ/(4H)}, hence h ≤ C·4^H·p^{3δ/4} < p^δ < ℓ ≤ q eventually. Also h ≠ q, and h is
    not a prime of F. ✓.
  * k = qh ≡ −q² ≡ 3 (4) and k ≡ −p mod F, so 4F | p+k. ✓.
  * The signs:
    * x is (−,+), from (p/q) = −1 and (p/h) = +1 since h < ℓ.
    * b is (−,−), since (b/k) = (p/b) = 1.
    * Every r | F has (r/k) = (p/r) = 1 (because r < ℓ), so its two signs are equal.
    * −p has equal signs because (−p/k) = −(p/k) = +1. I checked both cases: q ≡ 1 (4) gives (−,−) and q ≡ 3 (4) gives
      (+,+).
  * The condition on G is therefore one sign, and toggling b flips it. That makes exactly 2^{ω(F)−1} admissible G.
    ✓.
  * Odd index holds because x and b span G/G². ✓.
* **Window.** In this branch k ≤ p^{θ+ε/2}·C·p^{3ε/(40H)} ≤ p^{θ+ε}. ✓.
* **State.** I checked this by hand against REMDESC §1 and §19.2.
  * The root u is a unit mod k.
  * k | x/G + u², because 4G(x/G + u²) ≡ p − p mod k and (4G,k) = 1.
  * The floor gives 0 ≤ e < u.
  * j ≥ 1 because 2x/(Gk²) → ∞, using Gk² ≤ p^{2θ+3ε} < p^{0.34}. Hence v > k/2 and u + v = jk.
  * uv + ke = x/G, so 4G(uv+ke) = p+k. ✓.
  * For this lift, e = 0 ⇔ u | x/G, because x/G ≡ ke mod u and (k,u) = 1. ✓.
* **Count.** The count exp(c_ε log p / log log p) is p^{O(1/log log p)}. That is subpolynomial and has the maximal
  order of d(x), which is a ceiling for any such count. The note states this correctly, as exp(c log p / log log p). The
  commit subject's “exponentially many” is loose but appears only in the commit message.
* **F1 hand-check.** Take N = m² odd, a unit window with k ≡ 3 (4), and a prime r | x. Then (r/k) = (N/r) = 1, so
  (G/k) = 1 for every G | x.
  * At a prime k, −N/G is then a nonsquare.
  * At k = qh with q ≡ 3, h ≡ 1 (4), you would need (G/q) = −1 and (G/h) = +1. That gives (G/k) = −1, a contradiction.
  * So no such compact state exists at odd squares, and the LEAST §4 screens do carry over as claimed. ✓.

## 2. Independent replay

I used a toy: `mktemp -d`, uv + sympy, `ulimit -v 1e6`, under 90 s. The script is not committed; its logic is summarised
here.
* **Primes tested.** Primes p ≡ 1 (8) in [10^15, 10^15+3·10^5], with F = ∏ of the odd primes ≤ 11 other than ℓ.
* **Branch 1.** This covered all 2066 primes with ℓ ≤ 11, with k the least prime ≡ −p mod 4ℓF.
* **Branch 2.** This covered the first 33 primes with ℓ > 11. q and h were found by search, under the constraints q
  nonresidue, b | F with (b/q) = −1 and h < ℓ.
* **What the asserts checked.**
  * The admissible-G count is exactly 2^{ω(F)} in branch 1 and 2^{ω(F)−1} in branch 2.
  * The roots in (0,k/2) number 1 and 2 respectively.
  * Each state satisfies all of the §8 equalities and inequalities.
  * The sign table holds.
  * e = 0 ⇔ u | x/G.
* **Result.** Everything passed. Incidentally, 496 G had a mark at the floor lift.
* **Limits.** This tests the algebra only. It does not test Linnik sizes, LEAST §2's choice of q, growth of F, or any
  asymptotics.

**2521 (end of §6).** I replayed it: x = 633 = 3·211, 211 ≡ 2 is a primitive root mod 11 (2^5 ≡ −1), and the residues of
p, 3, 211 are 2, 3, 2. The divisors of px give {1,2,3,4,6}. No divisor of (px)² is ≡ −px mod 11; all 27 exponent vectors
were checked. The reduction is sound: a divisor d of n² is a·b with a, b | n, so d/n = a/(n/b), and both factors of
(ky−px)(kz−px) are positive. ✓.

## 3. Required fixes

1. **§6 tail, attribution (required).** This is exactly [z81 CAP_ZERO](../../../notes/z81/CAP_ZERO.md) §3: the same p,
   the same m = 11, x = 633, residues 2, 3, 2 and no hit. It is already quoted in FRONTIER. Cite it and say that the only
   new point is that 211 is a primitive root, so the subgroup generated is the full group. Triage it as NULL.
2. **§8 last paragraph (required, wording).** Write “for this lift u” rather than “for this root”. A mark at the same
   (k,G) could also come from a larger lift u′ ≡ ±u mod k, that is, a different factorization of x/G. The test u | x/G
   decides e = 0 only for the floor state that was built.
3. **§8 “p-form improvement” sentence (required, scope).** Say that a **single** compact start at k ≤ p^{θ+ε} already
   follows from LEAST §3 plus the REMDESC §19.2 floor, with G ∈ {1,ℓ} or {1,b}. What is new in §8 is the many
   simultaneous G, which do not force a mark, so the launch-cost credit is mostly LEAST's.
4. **Notation (minor).** In LEAST §1, H is the subgroup, but §8 uses H for the Linnik exponent (LEAST §3 calls that L).
   Rename it in §8. Also write “in this branch take the cutoff (δ/(2H))log p” rather than “if necessary shrink”.
5. **Label (optional).** PNT can be replaced by Chebyshev. CRTWIND L4 is not needed, since only large p is claimed.
   Every input is effective, so “effectively” could be added if wanted. The current label is not wrong.

## 4. §7, labels and triage

* **§7** is an Assessment and uses no inputs. I did **not** visit the external links (arXiv:2608.24035, rxiverse,
  Zenodo, GitHub), so no priority determination is made here.
* **§8 label** is PROVED rel. LEAST §§1–3 (effective Burgess, Mertens, BT, Linnik, QR), Linnik and Chebyshev/PNT. It
  makes no use of (G), and I confirmed that it is not used. It is correctly scoped: p ≡ 1 (8) only, sufficiently large p,
  no mark, no g(p), no ℓ-form.
* **Triage.**
  * §8 gets a WAVES line, plus at most one p-form clause, p^{θ+ε}, added where z116 §19's compact-II launch is quoted.
    Credit that clause to LEAST §3 + §8, per fix 3. No new STATUS row: a reader of STATUS alone would not be misled
    without the count.
  * §6 tail is NULL.
  * §7 needs no master edit.

## 5. Not checked

* BANK §§1–6 and the internals of LEAST §2 and §3, beyond the interface used here.
* Effective Linnik constants.
* External priority.
* Asymptotics beyond the hand derivations.
* Any edits after `270c969b7`.
