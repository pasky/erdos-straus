# Hostile cross-lab review of `notes/z93/GLUE.md` R2c (§13)

**Reviewer:** Claude Opus. **Date:** 2026-12-12 UTC.

**Assigned range:** exactly `341ff503f..0fc051ad8`. It contains four commits:

| commit | content |
|---|---|
| `e1c407a57` | §0 reviews, inputs and STATUS delta |
| `17158f8fe` | §13 to §13.2 |
| `c034b10d4` | §13.3 statement and implication |
| `0fc051ad8` | §13.3 first reduction |

I read the note with `git show 0fc051ad8:notes/z93/GLUE.md` and reviewed no uncommitted state.

## Verdict

**ACCEPT.**
* **PROVED**, relative to §1's signed boxes (BSG/Helfgott), Burgess, Weil, Katz's Kl₂ monodromy and Deligne:
  * the bilinear lemma (25), with the moment bound (26);
  * the rare two-ended selection (27), with (28);
  * the first reduction in §13.3.
* **Correctly CONDITIONAL:** the implication (29) ⇒ λ(p) = o(log p log₂ p).

There are no required fixes and four optional clarifications (§6). §13 gives no λ improvement, and the note says so.
Triage NULL/method for §13 is appropriate.

No ES claim, no CLAIMED event, no ALERT. Note that (29) is an **open hypothesis**. If someone proves it, the result would
be an order-level λ improvement, which is still not ES.

## 1. Previous fixes (from R2b)

* **O1 (STATUS keeps z86 all-q and adds (21) explicitly):** done. The delta now reads "Retain z86 … for every odd prime
  nonresidue q …; explicitly … 165/(4π²) … as q→∞". ✓
* **O2 (Jordan-block clause):** done. The text says "Inertia alone has a fixed line (one unipotent Jordan block); its
  normal closure …". ✓
* **O3 (operative constraint b > 47/16 + 2τ):** done. ✓
* **O4 (FKM journal reference):** done. ✓
* The §0 Review line now records the second reviews of §§11–12. The Scope line labels §13 correctly.

## 2. The bilinear lemma (25) and the moment bound (26): VERIFIED

**Setup.** I ⊂ [K, 2K] and J ⊂ [L, 2L], with max I · max J < p, K, L ≥ p^.18 and KL ≥ p^.99. Then
k + ab ≤ 3K < p^.82·3 < p, so no poles arise from the shifts.

**The Burgess case (A = B = 0, e = 1).**
* The sum factors as (Σχ(k))(Σχ(l)).
* The ambient length of the longer interval is ≥ √(KL) ≥ p^.495.
* For any subinterval of length λ, the r = 2 Burgess bound gives λ^(1/2)·p^(3/16+o(1)) ≤ K·p^(−.06) relative to the
  full range K.
* So even short subintervals are fine. ✓

**Shift averaging.**
* Shifts k ↦ k + ab with b ≤ V = p^.09 and a ≤ H = K·p^(−.10). The endpoint cost is L·HV = KL·p^(−.01).
* Put x = k/a and y = a/l. Then (k+ab)/l = y(x+b), and χ((k+ab)l) = χ(al)·χ(x+b). So the factor depending on b is
  exactly F(x, y). ✓

**Multiplicity.**
* Σm = |I||J|H.
* For Σm²: xy = k/l, and kl′ ≡ k′l (mod p) with both sides < p forces kl′ = k′l, so k′/l′ = k/l as rationals. This gives
  O(gcd(k,l)) pairs, and a′ = k′a/k is unique.
* Summing gives Σm² ≪ H·Σ gcd(k,l) ≪ KLH log p. ✓

**(26), r = 12.** Expand |F|^(2r) over b, b′ tuples.
* *Matching multisets* give ≤ r!V^r tuples, each costing p².
* *Non-matching multisets:* some value has unequal multiplicities with difference ≤ r < p. So R = Σ±1/(x+b) has a
  simple pole.
  * If Ac = 0, the y-sum is −1 except at O_r(1) zeros of R, so O(p) per tuple.
  * If Ac ≠ 0, the y-sum is S(Ac, BR(x); p) = √p·K(AcB·R(x)).
  * The x-sum Σ_x χ(Q(x))·K(f(x)) with f = AcB·R nonconstant is O_r(√p). The sheaf f*Kl₂ has geometric monodromy
    containing SL₂: the pullback along a finite étale cover has finite-index image in a connected group. Tensoring with
    a rank-one Kummer sheaf keeps it irreducible of rank 2, so there are no invariants. Conductors are O_r(1).
  * So the non-matching tuples cost O_r(p) each, giving pV^(2r).
* p²V^12 ≤ pV^24 because V^12 = p^1.08. ✓

**Hölder.**
* Hölder with exponents (1 − 1/r, 1/2r, 1/2r) and weights m = m^(1−1/r)·m^(1/r) is valid.
* It gives (log p)^(1/2r)·(p/(KLH))^(1/2r).
* KLH ≥ p^(.99+.18−.10) = p^1.07, so the saving is p^(−.07/24) ≈ p^(−.0029). That is ≤ p^(−.002), and dominates the
  shift error p^(−.01). ✓

**Replay (numpy) of the moment ratio.**
* I computed Σ_{x, y≠0}|F|^(2r) / (p²V^r + pV^(2r)) at (p, V, r) = (211, 6, 2), (211, 6, 3) and (307, 5, 3), for both
  e = 0 and e = 1.
* The ratios are 1.48, 2.12 and 3.0–3.1, consistent with bounded O_r constants.

## 3. The selection (27) and the expansion (28): VERIFIED

**Rarity and counts.**
* The full digit-≤M set through T has measure ≤ (1 − 1/(M+2))^(log T/log(M+1)) = p^(−c(M,η)).
* The signed count (1 + o(1))·p|E||G|/2 follows from (1) at s = 1/2, because cylinder lengths are p^(1−2η) ≥ p^(1/2).
  This needs d < c(1/2) as stated.

**The digit dictionary.**
* For an even digit c ≥ H with preceding upper convergent n/k: l = pn − ak, kl ≤ p/H, a ≡ −l/k and a⁻¹ ≡ −k/l.
* (n,k) = 1 ⟺ (l,k) = 1, since p is prime and k < p.
* A digit with k < T is bounded by the E prefix.
* A digit with l < T is bounded by M + 2. This uses the §2 argument: |y| < T and a⁻¹y ≡ ±x.
* Inclusion–exclusion over m | primorial(B₀) reduces to k, l ≥ T/m and kl ≤ P_H = p/(Hm²). The tests are unchanged,
  because −l/k is invariant under division by m.

**Interior (k, l ≥ p^.18).**
* Rectangles of ratio 1 + (log p)^(−2) that meet the region still satisfy max·max ≤ 1.01·p/2 < p.
* Rectangles with lower-corner product below p^.99 cost O(p^.99 log p).
* Fourier inversion: each digit indicator has normalised ℓ¹ norm ≪_M T² log p, and constant term |E| + O(T²/p).
  Each nonconstant (A, B, e) term, and the signed A = B = 0 term (Burgess), falls under (25).
* The total is p^(1 − .002 + 4η + o(1)). This is negligible against |E||G|P_H ≥ p^(1 − η/5 − o(1)) when
  4.2η < .002; η ≤ 10⁻⁴ satisfies this. ✓
* Upper and lower covers differ by a boundary strip of size O(P_H/log p). ✓

**One small coordinate (T/m ≤ k < p^.18).**
* a/p = n/k − l/(pk) exactly, with 0 < l/(pk) ≤ 1/(Hm²k²).
* The segment is much shorter than the minimum cylinder length (≫ T^(−2)), so it meets O(1) cylinders.
* On each, completing the l-progression (l = l₀ + kt) mod p against G evaluated at −k/l, with the χ(l) twist, gives
  Kloosterman and Salié sums O(√p).
* The additive error T²√p log²p, summed over ≤ p^.36 pairs (k, n), is negligible.

**Replacing the E weight by its length.**
* *k > C_M·T.* Every point strictly inside a cylinder has denominator ≥ T, by the Farey-neighbour property. A
  non-endpoint n/k is ≥ 1/(k·C_M·T) away from the endpoints, which exceeds the segment length. So the E test on the
  progression is exactly n/k ∈ E.
  * The unimodular endpoint basis turns the count of (n, k) into a lattice count in a quadrant region of diameter
    O(K/T). It equals area + O(K/T + 1).
  * Partial summation against P_H/k² gives O(P_H/T²) per cylinder. Over O(|E|T²) cylinders that is O(|E||G|P_H) after
    the |G|/2 factor. ✓
* *k ≤ C_M·T.* Candidates have reduced denominator ≫ T, by the interior property or the 1/(k·q₁) endpoint separation.
  Rational spacing gives O(1) per cylinder, each costing P_H/T². ✓
* *Small l.* This follows by symmetry. The doubly-small region costs O(p^.36).
* *Total count.* P_H·((1−2η) log p + O(1 + log H)). ✓

**Summation.**
* The factor Π_{ℓ≤B₀}(1 − ℓ⁻²) → 6/π². Summing H up to log p log₂ p gives leading term (1−2η)(6/π²) log p log₂ p.
* The errors are O((log₂ p)²), from Σ(1 + log H)/H, plus O(log₂ p) from the O_m terms.
* The exceeding fraction at the ceiling is O(1/log₂ p).
* Protected digits and the unit layer cost O_M(log p).
* Markov then gives (27) on a positive fraction of the **signed selected** set. ✓

**Replay (pure Python, about 1.5 s): conditional vs unconditional first moment.**
* Setup: T = 12, M = 3, E = G = the full digit-≤3 set through T. The table gives the mean of Σ min(c, ⌈log p log₂ p⌉)
  over even digits with k, l ≥ T.
* The selection counts match the |E|²p prediction (8420 vs 8726 at p = 300007; 28978 vs 29089 at p = 1000003).

  | p | all a | selected | selected and negative | difference (selected − all) |
  |---|---|---|---|---|
  | 100003 | 8.06 | 10.42 | 10.56 | 2.36 |
  | 300007 | 10.50 | 13.26 | 13.12 | 2.76 |
  | 1000003 | 13.43 | 16.29 | 16.27 | 2.86 |

* The difference is a nearly constant, O((log₂ p)²)-size secondary term. The ratio tends to 1 (1.29 → 1.26 → 1.21).
  This is consistent with (28): its error is inside the O(1 + log H) bracket, which differs between the selected and
  unselected populations. Unselected points spend part of the window on large protected-range digits.
* The leading coefficient is unaffected, but (28) does **not** say the secondary terms agree (optional O1).

## 4. §13.3, the implication from (29), and the reduction to a narrow fixed central gap

**The lattice dictionary.**
* (k, l) = k(1, −a) + n(0, p), so primitivity in Λ_a ⟺ (k, n) = 1.
* g_K·p^(−1/2)·(k, l) = (k/K, lK/p) ∈ [1, 2) × (0, 1/H] when c ≥ H.
* So F_H majorises the digit events. ✓
* The shear actions a ↦ a + j and a⁻¹ ↦ a⁻¹ + j are as stated. They are remarks only.

**The implication (CONDITIONAL, correct).**
* There are ≈ 2δ·log₂ p dyadic K in [T, p/T]. By (29), the number of unprotected digits ≥ H is ≤ 2δ·C·p|E||G|/H up to
  logs.
* Dividing by the signed count p|E||G|/2 from (1), summing H ≤ log p log₂ p, and truncating (removing an o(1)
  fraction) gives O(C(δ)·δ·log p log₂ p) + O_δ(log p).
* Take the limsup for each fixed δ, then let δ → 0 with δC(δ) → 0. This gives λ = o(log p log₂ p). ✓
* The note correctly says this would not give O(log p).

**First reduction (PROVED).** Fix ε < δ/4. Put the smaller coordinate k ∈ [K, 2K) with C_M·T ≤ K ≤ √p·p^(−ε), and
l ≤ p/(KH). (Swap a ↔ a⁻¹ and E ↔ G when k is the larger coordinate. The swapped vector lies in Λ_{a⁻¹}, and only an
upper count is needed.)
* *Distance.* a/p is within 1/(K²H) of n/k. Rounding to cells of length p^ε keeps it within 2/(K²H), because
  K² ≤ p^(1−2ε) and H ≤ (log p)².
* *Eligible pairs (n, k).*
  * Interior: O((K/T)²) per cylinder.
  * Exterior, within 1/K² of an endpoint with denominator ≤ C_M·T: |det| ≤ 2C_M·T/K, i.e. O_M(1) values, with
    O(1 + K/T) solutions each.
  * In total O_M(|E|K²), so |A| ≪ p|E|/H. The cell rounding adds |E|·p^(1−ε).
* *Absolute constant for K ≥ C_M·T.*
  * In endpoint coordinates, both legs are ≥ 1 because q₁, q₂ ≤ C_M·T ≤ K. So the lattice count is ≪ area, absolutely.
  * For exterior points |det| < 1, so they are endpoint multiples, at most K/q₁ ≤ K²/(q₁q₂).
  * The O(1) dyadic K < C_M·T cost O_M(log₂ p) per point, which is negligible.
* *Applying (1).* (1) applies to A (cells of length p^ε) and G (lengths p^(2δ) ≥ p^(ε/2)) at s = ε/2, with d small
  depending on ε. This bounds the number of points by ≪ p|E||G|/H.
* *One vector per point.* For H ≥ 3, two independent vectors would give 0 < |kl′ − k′l| < 2p/H < p, which is
  impossible. So F_H ≤ 1, and the count of points bounds Σ F_H. Small H costs O(log p). ✓

**Consequence.** The off-central ranges contribute O(C_abs·δ·log p log₂ p), which → 0 relative to log p log₂ p as δ → 0.
Hence (29) is **needed only on the fixed central band** |log(K/√p)| ≤ ε log p, with ε < δ/4 fixed. Its contribution is
O(C(δ)·ε) relative to log p log₂ p.

The note is accurate about why ε cannot depend on p: d must be chosen after ε for the comparison with (1).

## 5. Scope

* §13 does not improve λ. (27)'s coefficient, about .608(1−2η), is weaker than (11)'s .161. The note says so.
* The T⁴ Fourier loss and the edge-completion budget correctly limit the method to η ≪ 10⁻³.
* (25) is not claimed to handle the arbitrary row weights of §6. Consistent with R1c.

## 6. Optional clarifications

* **O1.** After (28), say that the O(1 + log H) bracket is *population-dependent*. The selected and unconditional means
  differ in their secondary terms (my replay shows a nearly constant gap of about 2.4–2.9 at p ≤ 10⁶). Only the leading
  coefficient is transferred.
* **O2.** In (26), state explicitly that non-matching tuples with Ac = 0 cost O_r(p) each. This is implicit.
* **O3.** In §13.3, after the first reduction, spell out the resulting sufficient condition in one line: (29) on
  |log(K/√p)| ≤ ε log p for some fixed ε < δ/4, with δC(δ) → 0.
* **O4.** State that E and G in (29) are fixed families: for instance the full digit-≤M sets through T, or any subsets
  with |E|, |G| ≥ p^(−d).

## 7. Not checked

* Effectivity.
* Exact Hölder and sheaf conductor constants.
* Theorem numbering in Katz.
* Literature priority.
* Lean.
* Whether (29) is true. It is an open hypothesis, and I checked only that it suffices.

## 8. Promotion

* **§13:** no STATUS change. A WAVES line is at most appropriate, and a FRONTIER §7 open-problem entry for (29) is
  reasonable: "marked inverse-graph lattice count on a central band; would give λ=o(log p log₂ p)".
* The §§9–11 RECORD items are unaffected.
