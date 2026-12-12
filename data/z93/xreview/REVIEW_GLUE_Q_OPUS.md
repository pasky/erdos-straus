# Hostile cross-lab review of `notes/z93/GLUE.md` §10 (arbitrary-q theorem (18)) and the P1–P3 follow-up

**Reviewer:** Claude Opus. **Date:** 2026-12-12 UTC.

**Assigned range:** exactly `eaa7f0896..50c1e8a90`. It contains two commits:
* `748cf3e59`: §10, (18)–(20), and the §0 delta;
* `50c1e8a90`: the P1–P3 incorporation in §9.

I read the note with `git show 50c1e8a90:notes/z93/GLUE.md` and reviewed no uncommitted state. I used
`notes/z86/WILD.md` §§2–3 as the comparison baseline.

## Verdict

**ACCEPT (18) as PROVED** relative to:
* §9.1 (Weil–Estermann);
* the WILD §2 mixed-prefix transfer (ABH);
* ABH at p;
* Mertens;
* quadratic reciprocity;
* the lower linear sieve.

The statement: uniformly as odd primes q → ∞ with p ≡ 1 (4) and (q/p) = −1,

    λ(p) ≤ (42/π² + o(1)) log q log₂ q.

I found no gap. There are three optional wording items (Q1–Q3). **P1–P3 are correctly incorporated** in §9. This is an
explicit-constant fallback of the same order as the z86 arbitrary-q bound, not an order improvement, exactly as the note
says. No ES claim, no CLAIMED event, no ALERT.

## 1. P1–P3 in §9: VERIFIED

**P1, line count (§9.1).** The note now triangulates the hull using every lattice point as a vertex, including collinear
boundary points.
* Euler's formula gives #triangles = 2n − h − 2 ≥ n − 2, where h counts all hull-boundary points.
* Each lattice triangle has area ≥ X/2, so n ≤ 2·area/X + 2 = O(U/J² + 1).

The note's insertion argument is informal but reaches the same correct count. ✓

**P2, the lattice-count lemma.** Reducing the second basis vector along the first gives a parallel projection ≤ λ₁/2 and
a length ≥ λ₁. So Δ ≫ λ₁², the spacing Δ/λ₁ ≫ λ₁, and rounding costs O(1 + λ₁/Δ) = O(1 + 1/λ₁). ✓

**P3, prefix uniformity.**
* Uniform o(1) over J ∈ [cN^κ, √N] follows by extracting a subsequence of violators.
* The negative harmonic mass to U is o(log U) by partial summation after discarding J ≤ U^δ, with δ ↓ 0. ✓

## 2. Theorem (18): full audit

### 2.1 Parameters, constants, and the power/height regimes

* **Parameters.** U = ⌊q^(3+δ)⌋, N = q^(4+δ), α = (3+δ)/(4+δ). Then α > 3/4 ⟺ δ > 0, and ξ = α − 3/4 = δ/(4(4+δ)) is
  fixed.
* **Target coefficient.** 6(1+α)/π²·log N log₂ N = 6(4+δ+3+δ)/π²·log q log₂ q = (42+12δ)/π², up to a (1+o(1)) factor. ✓
* **Low regime, p ≤ 2NU ≈ 2q^(7+2δ).** ABH at p gives (6/π²) log p log₂ p + O(log p) ≤ ((42+12δ)/π² + o(1)) log q log₂ q,
  using log₂ p = log₂ q + O(1). The bound is also trivially fine for smaller p, including p < q. ✓
* **High regime, p > 2NU.** Now p is **unbounded** above in terms of q. All of the following are uniform in the height
  of p, because they use only p modulo integers ≤ X:
  * the separation is forced arithmetically by z and D (§2.3), not by divisor counting as in §9.3;
  * §9.1;
  * ABH on the Y wing;
  * the gluing.

  There is no gap between the two regimes. ✓

### 2.2 Prefix assertion and tiny negative mass (19)

**Gluing without p > J³.** The WILD §2 transfer at a mixed prefix J ≤ U needs only p > 2J², which p > 2NU guarantees.
* The middle letter (p + X′Y + XY′)/(XY) is an integer ≥ 2 by CRT and size.
* The continuant and the sign identity XA ≡ Y (mod p) hold for every such glue. My R2 replay checked 1071 glues with
  p ≫ XY, not p > J³.
* Uniqueness of the large digit only served to make the words distinct; the length bound does not need that. ✓

**The prefix assertion.**
* A mixed prefix gives coefficient 12(3+δ)/π² = (36+12δ)/π² < (42+12δ)/π².
* A mostly-negative prefix is ruled out by the 1*χ ≥ 0 interpolation, which holds for any J < p.
* So every prefix J ≤ U, J → ∞, has o(1) negative proportion. ✓

**(19): negative primes ℓ ≤ q^1.3 have reciprocal mass o(1).** This is the same Cauchy–Schwarz argument as in §9.3:
* U/ℓ ≥ q^(1.7+δ) ≥ U^(1/2), so Σ_{neg n≤U} w(n)/n ≫ H·log U;
* Σ_{n≤U} w²/n ≤ (1 + log U)(H + H²);
* the negative harmonic mass is o(log U);
* hence H = o(1). ✓

No Burgess is needed, because the negative X will come from the given q.

### 2.3 Uniform separation at threshold q^1.01

**The weaker threshold suffices for §9.1.** J² ≤ 2UX/(Td²·q^1.01) ≤ U²q^(−.01), so J ≪ Uq^(−.005). The non-axis line
count Σ_{J′}(U/J′ + J′)·q^(o(1)) is then ≪ U(N^(−ξ/3) + q^(−.005+o(1))), still a power saving. No other step of §9.1
uses (13). ✓

**One slope.**
* The prime z lies in [q^1.1, q^1.2].
* For two violations, |cl′ − c′l| ≤ 2q^2.02 < qz ≥ q^2.1. This needs q^.08 > 2, i.e. large q.
* So all violations mod qz share one reduced slope a/b, with |t| = |ab| ≤ |cl| ≤ q^1.01.
* q ∤ l: otherwise q | c too and |cl| ≥ q². So a ≡ pb (mod q), and (t/q) = (p/q) = (q/p) = −1, using p ≡ 1 (4). ✓

**Killing the slope with D.** For ℓ | D with χ(ℓ) = +1 and (t/ℓ) = −1:
* If ℓ | b, then ℓ ∤ a. If ℓ | a, then pb ≢ 0.
* Otherwise pb ≡ a (mod ℓ) would give (p/ℓ) = (ab/ℓ) = (t/ℓ) = −1. But (p/ℓ) = (ℓ/p) = χ(ℓ) = 1.

So ℓ ∤ pb − a. For any violation at a multiple X of qzD, c = ma and l = mb, and valuations give D | m **including
repeated primes**, because X contains the full D. But m² ≤ |cl| ≤ q^1.01 gives |m| ≤ q^.505 < q^.51 < D, a
contradiction. ✓

**Sieve construction of D.**
* (t/n) for odd n is a character mod 4|t|. It is nonprincipal because (t/q) = −1 with (q, 4t) = 1.
* The density is φ(4|t|)/(8|t|d) for squarefree d coprime to 2t, with error O(|t|) from complete periods; other d
  give 0.
* Level q^.08 with sieve limit q^.01 gives s = 8 and remainder O(q^1.09). This is ≪ V/log q for V ≥ q^1.2.
* The main term is ≍ V/log q:
  * prime factors of 2t below q^.01 cancel exactly against the density;
  * there are at most 102 factors above q^.01, each costing (1 − q^(−.01));
  * the dimension-one condition holds by Mertens.
* Summing over ≫ log q dyadic intervals in [q^1.2, q^1.3] gives reciprocal mass ≫ 1 of rough n with (t/n) = −1.
* Each such n has a prime ℓ > q^.01 with (t/ℓ) = −1. The cofactor's reciprocal sum is ≤ the Euler product over
  (q^.01, q^1.3], which is ≈ 130. So these primes have mass ≫ 1.
* Remove χ(ℓ) = −1 (o(1) by (19)) and remove q and z. Good primes keep mass ≫ 1 uniformly in t and z. ✓

**Products when good primes lie below q^.51.**
* Draw with probability proportional to 1/ℓ. Each draw is ≥ q^.01, so the process stops within 52 draws, at a product
  ≤ q^1.02.
* A stopped word w of length k has probability (1/D_w)/M^k. So Σ_w 1/D_w = E[M^k] ≥ min(1, M^52) ≫ 1.
* The number of ordered words per D is ≤ 52!, so distinct D also carry mass ≫ 1. ✓

**Supply of u = zDw ∈ (U/2, U].**
* The count is Σ_{z,D} U/(2zD) + O(#pairs). The z mass is ≈ log(12/11) ≫ 1, each D-family has mass ≫ 1, and
  #pairs ≤ q^2.5 ≪ U.
* A given u has ≤ (3+δ)/.01 prime factors > q^.01, so its multiplicity is bounded.
* So there are ≫ U separated u. ✓

**Signs and ρ.**
* Discard the o(U) negative u (prefix assertion). Then χ(X) = χ(q)χ(u) = −1.
* By Markov on Σ u/φ(u) ≪ U, keep ≫ U values of u with ρ ≫ 1. Here X/φ(X) ≤ 2u/φ(u).
* X = qu ∈ (qU/2, qU] ⊂ [c₀N, N]. ✓

### 2.4 The joint cost on the same pairs

* **X wing.** (14) gives ≫_ε U values of Y per X with r(X/X′) ≤ (6/π² + ε)(4+δ) log q log₂ q. Remove the o(U) negative
  Y and those with Y ≤ c₁U.
* **Y wing.** X′ = −p/X mod Y = −p/(qu) mod Y. Here q ∤ Y because Y is a unit mod X. The map u ↦ that residue has
  multiplicity ≤ U/(2Y) + 1 = O_ε(1). So the ABH exceptions cost O(U²/t) pairs, against ≫ U² pairs.
  r(Y/Y′) ≤ (6/π²)(3+δ) log q log₂ q + O(t log q).
* **Glue.** p > 2NU ≥ 2XY, so the middle letter is ≥ 2. χ(A) = χ(X)χ(Y) = −1, and the total is
  (6(7+2δ)/π² + O(ε)) log q log₂ q + O(log q). This contradicts the hypothesis. Letting δ ↓ 0 gives (18). ✓

### 2.5 Relation to z86

WILD §3 proves λ ≪ log(2q) log₂(3q) with an unspecified constant, for **every** odd prime nonresidue q, bounded q
included. (18) gives the explicit 42/π² only as q → ∞. It does not supersede the bounded-q content. The note's wording
("fallback relative to the unspecified constant … not an order improvement") is accurate.

## 3. Replays (bounded, scratch under /tmp, under 2 min; not committed)

**§10 separation construction.** For q ∈ {10007, 10009, 10037, 10069}:
* I chose a prime z ∈ [q^1.1, q^1.2] and an adversarial prime p ≡ 1 (4) with p ≡ a/b (mod qz) and (ab/q) = −1. The
  slopes a/b were −11/1, 3/1, 2/1, −5/2 and 7/3, so (q/p) = −1.
* Each case had 22–74 violations at threshold q^1.01 mod qz.
* In every case they shared one reduced slope, and t = ab had (t/q) = −1.
* For a prime D > q^.51 with χ(D) = 1 and (t/D) = −1, and X = qzD·w (random w ≤ 50), the number of violations was
  **0**.
* 17 cases in all, 0 failures.

**§9.1 short-list moment.** Covered by the R2 replay (24.3–24.5 short list vs 24.3–24.4 full); not repeated.

## 4. Optional changes

* **Q1.** The §10 Corollary heading lists §9.1, the WILD transfer, Mertens, reciprocity and the sieve. Add ABH (used
  directly for p ≤ 2NU and on the Y wing) and Weil–Estermann (inside §9.1). The §0 STATUS delta already lists both.
* **Q2.** State that the cross-multiplication bound 2q^2.02 < qz needs q^.08 > 2 ("q sufficiently large").
* **Q3.** STATUS delta: keep the z86 `λ ≪ log(2q) log₂(3q)` sentence for all q, and add (18) as its explicit q → ∞
  constant. Do not replace one with the other.

## 5. Not checked

* External literature or priority; the note claims none.
* Exact constants inside ABH and the linear-sieve f(8).
* Effectivity.
* Lean.

## 6. Promotion

* **(18): PROVED.** It is a scoped repository improvement in explicitness only. A STATUS §1B half-line is reasonable
  (see Q3); it is not a new RECORD order.
* **§9 (11)/(12):** with P1–P3 now in, my R2 verdict ACCEPT stands without reservation. Promotion awaits the announced
  second review.
