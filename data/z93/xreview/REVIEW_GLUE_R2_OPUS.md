# Hostile cross-lab review of `notes/z93/GLUE.md` R2 (§9: a full-length saving by unbalanced gluing)

**Reviewer:** Claude Opus. **Date:** 2026-12-12 UTC.

**Assigned range:** exactly `5f3d76c3c..eaa7f0896`, a single commit, "Save one eighth in both pointwise HJ length
constants via a separated short-list first moment". I read the note with `git show eaa7f0896:notes/z93/GLUE.md` and
reviewed no uncommitted state.

**Re-read for this review:**
* `notes/z86/WILD.md` §§2, 2.1, 2.2 and 3.2: the transfer, the harmonic-mass argument, GRH supply and the lattice method;
* `ZAREMBA_TRANSFER.md` §2: ABH and the HJ formula;
* `STATUS.md` §1B: the z86 constants.

The theorem was re-derived from scratch below.

**This is a potential repository RECORD, not ES.**

## Verdict

**ACCEPT §9 as PROVED** relative to:
* ABH (Thms 1, 6 and Barkan–Hickerson, as already used in z86);
* Weil–Estermann;
* Burgess and Mertens, for (11);
* PNT and Dirichlet GRH in place of Burgess and Mertens, for (12).

I found **no error affecting (11) or (12)**. There are two presentation gaps (P1, P2) with correct conclusions; they are
recommended fixes, not required ones.

The constants check out:
* (21/(8π²√e))/(3/(π²√e)) = 7/8;
* (21/π²)/(24/π²) = 7/8.

The proposed STATUS §1B replacement is accurate as worded, and it keeps the z86 arbitrary-q item.

Per AGENTS §3 this is one cross-lab hostile review; the note says a second independent Opus review will follow.
No ES claim, no CLAIMED event, no ALERT.

**R1 citation (from R1c).** §6.2 now credits "the profinite family '1 off q' of `notes/z86/WILD.md` §4" and states the
increment. ✓

## 1. Architecture and constant bookkeeping

**The glue (WILD §2) on an unbalanced pair.**
* X ∈ [N/2, N] is negative and satisfies the separation (13); Y ≤ U = N^α is positive, with 3/4 < α < 1.
* Total length = r(X/X′) + 1 + r(Y/Y′).
* The X wing costs (6/π² + ε) log N log₂ N by the new sharp first moment (14) on the short list.
* The Y wing costs (6/π²)·α·log N log₂ N + O(t log N) by ABH.
* Sum: 6(1+α)/π² ↓ 42/(4π²) = 21/(2π²) per log N log₂ N.
  * With N = p^θ, θ ↓ 1/(4√e): this gives 21/(8π²√e) ≈ 0.161, against z86's 0.184.
  * With N = (log p)^(2+ν), ν ↓ 0: this gives 21/π².

**Why the saving is genuine.** z86 used ABH on two balanced wings, (12/π²) log N log₂ N. Here one wing lives at the
smaller scale N^α. The hard part is to give the X wing ABH's *sharp* constant on a list of only N^α slopes
a = −Y/p mod X with p pinned. That is §9.1.

## 2. §9.1, the sharp short-list first moment (14): VERIFIED in full

**Injection (15).**
* For an even-index digit c_i of a/X, the preceding convergent p_{i−1}/q_{i−1} has odd index, so it lies above a/X.
* Then l = X·p_{i−1} − a·q_{i−1} = X·q_{i−1}·|a/X − p_{i−1}/q_{i−1}| ∈ [1, X/(Tk)] when c_i ≥ T.
* Since a ≡ −Y/p, we get pl ≡ kY (mod X). Also 1 ≤ k = q_{i−1} < X.
* Odd-index denominators strictly increase, so the map is injective for fixed Y.
* Only l > 0 occurs. ✓

**Coprimality relaxation.** "gcd(k,n) has no prime ≤ B" equals Σ_{d|P} μ(d)·#{d | k, d | n} exactly, and it is a
superset of (k,n) = 1. The bijection {d | k, d | n} ↔ {(k/d, l/d)} holds in both directions *without* dividing the
congruence:
* l/d = X·(n/d) − a·(k/d) gives the divided congruence directly;
* conversely, n = d·(a k′ + l′)/X.

This needs no gcd(d, X) = 1, so there is no hidden gcd constant. ✓

**Small k ≤ N^(3/4).**
* Λ_k = {kY ≡ pl mod X} has index exactly X, because p is a unit, for every k (gcd(k,X) is irrelevant).
* Λ_k projects onto all of ℤ in Y, so the extra condition e | Y has index e. Möbius over e | X gives density ρ/X.
  The error is τ(X)·O(1 + J_k), with sublattices only shortening J.
* The boundary error O(1 + 1/λ₁) after scaling to a square is right. Counting along lines in the λ₁ direction gives
  O(1/λ₁ + λ₁/det + 1), and λ₁² ≪ det.
* Bound on Σ J_k:
  * J ≤ N^(ξ/3) costs N^(3/4+ξ/3).
  * The l-axis contributes 0; the Y-axis contributes Σ_k U·gcd(k,X)/X ≤ U·N^(3/4)·τ(X)/X.
  * For non-axis lines, the image (kY, l) lies in the single lattice c ≡ pl. By (13), J²·N^(1/3) < J²·|c₀l₀| ≤ 2UX/T,
    so J ≪ N^(α/2+1/3), which is < N^α since α > 2/3.
  * Lines with J..2J multiples have primitive vectors in B/J. The area/det of B/J is 8U/(Td²J²), independent of K. So
    there are O(U/J² + 1) such lines and ≪ U/J + J points.
  * The multiplicity in k is ≤ τ(c) = N^(o(1)).
  * The total is N^(o(1))(U·N^(−ξ/3) + N^(α/2+1/3) + N^(3/4+ξ/3)), which is ≪ U·N^(−γ). ✓

**Large k > N^(3/4).**
* Here l ≤ N^(1/4). Complete both the Y interval [1,U] and the k interval, each lying in one period mod X.
* The zero mode is ρU|I|/X.
* The nonzero modes are Kloosterman sums S(j, hpl; X); j = 0 gives Ramanujan sums, which fit the same bound. The
  Weil–Estermann bound is τ(X)X^(1/2)(j, hl, X)^(1/2).
* I verified (j, hl, X) ≤ (j, h, X)(l, X) prime by prime: min(v_j, v_h+v_l, v_X) ≤ min(v_j, v_h, v_X) + min(v_l, v_X).
* Normalised ℓ¹ sums of interval coefficients weighted by (j,h,X)^(1/2), summed over e | X, are X^(o(1)).
* Σ_{l≤L}(l,X)^(1/2) ≤ Σ_{e|X} e^(1/2)·L/e ≤ L·τ(X).
* The total error N^(3/4+o(1)) is ≪ U·N^(−γ) **exactly because α > 3/4**. This is the source of the 7/8.

**Summation.**
* Reordering the zero modes gives Σ_k ⌊X/(Td²k)⌋, with floor loss ρU/(Td²).
* Adding the small-k part gives H_d(T) = ρU/(Td²)(log(X/(Td²)) + O(1)), which is (16).
* Σ_{d|P} μ(d)/d² = Π_{ℓ≤B}(1 − ℓ⁻²) → 6/π² from above. B is fixed, so the 2^π(B) error terms are harmless.

**Truncation and Markov.**
* T₀ = ⌈log N log₂ N⌉ ≤ (log N)², so (16) applies.
* Digits > T₀ occur for O(ρU/log₂N) = o(ρU) values of Y.
* Σ_{T≤T₀} gives Π·ρU·log X·log T₀ + O(ρU log²T₀). This is (Π + o(1))ρU log N log₂ N.
* Markov at (6/π² + ε) leaves a fraction ≥ (2ε/3)/(6/π² + ε) − o(1).
* HJ length is at most 1 + the even-index sum (ZAREMBA_TRANSFER §2), and reversal gives r(X/a) = r(X/a⁻¹). ✓

**The sharp coefficient** is ABH's typical 6/π² (half of 12/π²) on a list of N^α out of φ(X) slopes, uniformly in the
pinned multiplier p, subject only to (13). This is the new technical input.

**P1 (presentation, recommended).** The note's phrase "if these span the plane there are O(U/J²+1) by area and
determinant X (triangulate the convex hull)" is not literally sufficient. By Pick, a lattice polygon can carry many
collinear boundary points, which triangulation area does not bound.

The claim itself is true: for a centrally symmetric convex body whose lattice points span the plane,
#(Λ∩K) ≪ area/det + 1. Either of these proves it:
* Minkowski's second theorem: # ≪ 1 + 1/λ₁ + 1/(λ₁λ₂), and spanning forces λ₂ ≤ 1;
* the hull of ±m·v and ±w has area ≥ 2m·det.

Replace the parenthetical with one of these.

**P2 (presentation, optional).** The lattice-count lemma ("O(1+1/λ₁)", via counting on lines) is correct, but its
λ₁/det term is silently absorbed using λ₁² ≪ det. Say so.

## 3. §9.2, the joint cost on the same pairs: VERIFIED

* **ρ ≫ 1.** Σ_{X≤N} X/φ(X) ≪ N, so by Markov ρ ≫ 1 holds on ≫ N of the supplied X. ✓
* **Pair count.** Each such X has ≫_ε ρU good Y from (14). Remove o(U) negative Y and those with Y ≤ c₁U, taking
  c₁ ≪_ε 1. This leaves ≫_ε NU pairs.
* **ABH on the Y wing, on the same pairs.**
  * Y′ = −p/X mod Y. For Y ≥ c₁U the map X ↦ Y′ has multiplicity ≤ 1 + N/Y.
  * The exceptions total ≪ (1/t)·Σ_Y φ(Y)(1 + N/Y) ≪ NU/t. Choose t ≫_ε 1.
* **The pair is joint.** The surviving pairs have **both** wing bounds simultaneously. The glued word has length
  r(X/X′) + 1 + r(Y/Y′). Its middle letter is (p + X′Y + XY′)/(XY) ≥ p/N² > N. It costs one letter and is not shortened
  or dropped.
* **Sign.** XA ≡ +Y (mod p) (Z68_SIGN Lemma 1), so χ(A) = χ(X)χ(Y) = −1 with no χ(−1) factor. p ≡ 3 (4) is included.
* **Replay (§6):** 1071 glues at 60 primes near 10⁶, both classes mod 4. Continuant = p, XA ≡ Y (mod p),
  χ(A) = χ(XY), additive length, all letters ≥ 2: 0 failures. ✓

## 4. §9.3, signs and separation at pinned p: VERIFIED

**The contradiction scheme.** Assume the coefficient is exceeded by a fixed amount on a sequence of p.

*Mixed prefixes cannot occur.*
* A mixed prefix J ≤ U (J³ < p) gives, by the WILD §2 transfer, (12/π²) log J log₂ J ≤ (12α/π²)(1+o(1)) log N log₂ N.
* This is below 6(1+α)/π² because α < 1, a contradiction.

*Prefixes cannot be mostly negative either.*
* If a prefix were mostly negative, the positive harmonic mass would still be ≥ (log J − 1)/2. This uses
  Σχ(n)/n ≥ −1, from 1*χ ≥ 0.
* So some J′ ∈ [J^(1/4), J] has positive proportion bounded below.
* The proportions move by ≤ 1/J″ per step, so they pass through a mixed value.

*Conclusion.* Every prefix 1 ≤ J ≤ U with J → ∞ has o(J) negatives. A diagonal argument makes this uniform over
J ∈ [J₀(p), U]. This holds at every large p; it uses no p mod 4 and no χ(−1). ✓

**Unconditional supply.**
* *Small negative primes are negligible.* Let H be the reciprocal mass of negative primes ℓ ≤ √N.
  * Σ_{n≤U, neg} w(n)/n ≫ H·(α − 1/2) log N, via n = ℓm with m positive and U/ℓ ≥ N^(α−1/2) → ∞.
  * Σ_{n≤U} w²/n ≤ (1 + log U)(H + H²).
  * The negative harmonic mass is o(log U).
  * Cauchy–Schwarz then gives H = o(1). ✓
* *Larger negative primes carry mass.* Burgess (β > 1/4, prime modulus, any p) and Mertens give mass
  ≥ 1/2 − log(β/((1−κ)θ)) + o(1) > 0 for negative primes ℓ ≤ N^(1−κ), using β/((1−κ)θ) < √e. So the negative primes
  in (√N, N^(1−κ)] have mass ≫ 1. ✓
* *Constructing X.* Take X = mℓ ∈ (N/2, N] with ℓ unique (ℓ > √N) and m ∈ (N/(2ℓ), N/ℓ] positive. Here N/ℓ ≥ N^κ → ∞
  and N/ℓ ≤ √N ≤ U, so the prefix assertion applies. This gives ≫ N negative X.
* *Consistency check.* If 1 − κ ≤ α, these primes would already contradict "o(U) negatives up to U". The contradiction
  is reached either way; there is no logical gap.
* *Separation (13).* There are O(N^(1/3) log N) pairs (c, l). Each pl − c is nonzero and ≤ p·N^(1/3) = N^(1/θ+1/3).
  So τ = N^(o(1)), and ≤ N^(1/3+o(1)) X are discarded. ✓

**GRH supply.**
* Take m ≤ N^b, b < 1/10, (2+ν)(1−b) > 2.
* Primes ℓ ∈ (N/(2m), N/m] with sign −χ(m) number ≫ N/(m log N): the explicit-formula error √z log(pz) is
  o(z/log z) since z ≥ (log p)^(2+δ).
* So there are ≫ bN distinct negative X, with ℓ unique.
* *Separation.* X | pl − c forces ℓ | pl − c, which has O(log p) prime factors. With m ≤ N^.1, the failures number
  N^(1/3+o(1))·log p·N^.1 ≤ N^(.933+o(1)) = o(N), using log p = N^(1/(2+ν)). ✓
* The mixed-prefix step uses the unconditional WILD transfer.

**The limit.** log N log₂ N ~ θ log p log₂ p, or (2+ν) log₂ p log₃ p. Letting α ↓ 3/4 and θ ↓ 1/(4√e) (resp. ν ↓ 0)
gives (11) and (12). ✓

**Scope.** The note correctly disclaims the arbitrary-q endpoint: at N = q, neither the supply nor the
polynomial-height separation count is justified.

## 5. Bounded replays (scratch under /tmp, about 1 min total; not committed)

* **§9.1 short-list vs full mean.** I took a random 60-bit prime p ≡ 3 (4), X = 200000, 199999, 199998 (each passing
  (13) at N^(1/3)), and U = X^.85. The table compares the mean truncated even-digit sum (T₀ = ⌈log N log₂ N⌉) on the
  short list a = −Y/p mod X, Y ≤ U, with that over 20000 random units:

  | X | short list | full |
  |---|---|---|
  | 200000 | 24.52 | 24.31 |
  | 199999 | 24.33 | 24.41 |
  | 199998 | 24.50 | 24.36 |

  * The median HJ lengths are 21–22 against 21.
  * Reversal r(X/a) = r(X/a⁻¹) held on 2000 cases each.
  * The leading term (6/π²) log N log₂ N is 18.6. The gap is the O(log N) secondary term, the same on both lists.
  * The short list is statistically indistinguishable from the full set, as (16) predicts.
* **Glue identity (§3):** 1071 cases, 0 failures.
* **Not replayable:** asymptotic exponents, and the sign supply at θ ≈ 0.152.

## 6. Recommended / optional changes

* **P1 (recommended).** Replace "triangulate the convex hull" with the Minkowski-II or ±mv,±w hull argument (§2).
* **P2 (optional).** Make the λ₁/det absorption explicit in the lattice-count lemma.
* **P3 (optional).** In §9.3, note that the prefix assertion is used uniformly over J ∈ [N^κ, √N] (diagonal argument).
* **P4 (optional).** State in §0/§9 that the result does not use §§1–8 or the Zaremba preprints. The text already says
  so, and it is true: §9 uses only WILD §2, ABH, Weil–Estermann, Burgess, Mertens, PNT and GRH.

## 7. Not checked

* External literature or priority. The note claims repository comparison only.
* Exact numerical constants inside ABH and the GRH explicit formula; these were already audited in the z86 reviews.
* Effectivity.
* Lean (the deduction is not formalized).

## 8. Promotion

**§9: RECORD on the λ(p) relaxation; repository comparison only; not ES.**
* Promotion to STATUS §1B (replacing the z86 p-constants, keeping the arbitrary-q item) is warranted after the second
  independent review that the note announces.
* With P1 fixed, no further requirement from this review.

Dependencies:
* ABH (arXiv:2210.14095, Thms 1 and 6, Barkan–Hickerson);
* Weil–Estermann;
* Burgess and Mertens;
* PNT and Dirichlet GRH (Lean-checked statement, unrefereed), for (12);
* `WILD` §2 transfer and gluing, and `Z68_SIGN` Lemma 1, all previously reviewed.
