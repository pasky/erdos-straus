# Hostile cross-lab review of `notes/z93/GLUE.md` R1b (§§4–5 plus the follow-up on R1a fixes)

**Reviewer:** Claude Opus. **Assigned range:** exactly `ea7e1744f..02c51d638`. It contains two commits:
* `230705fd9`: §4, the W1–W3 incorporation and the critical-window qualification;
* `02c51d638`: §5, including §5.4.

I read the note with `git show 02c51d638:notes/z93/GLUE.md` and reviewed no uncommitted state. **Date:** 2026-12-12 UTC.

**Local sources checked:**
* `sources/lit2026g/zaremba_bk.txt`: Bourgain–Kontorovich (BK) Thm 1.8, (1.9) and the multiplicity statement.
* `sources/z53_lit/shkredov-2603.14116.pdf`: pp. 16, 24–25, 29–30, 34–35 and 38, already read in R1a, for the revised
  §2 wording.

The standard analytic inputs were used in their textbook forms; I did not re-derive them:
* Vaughan's estimate (Davenport ch. 25);
* the Selberg/Vaaler extremal polynomials;
* the Erdős–Turán (ET) inequality for finite positive measures;
* the Montgomery–Vaughan additive large sieve;
* Hensley's 1 − δ_M ≍ 1/M.

**Verdict:**
* **§4: ACCEPT WITH ONE REQUIRED PROOF FIX (G1).** One justification step is false as written, but the conclusion
  survives with a short positivity argument (given below).
* **§5 and §5.4: ACCEPT.** I found no gap; §5.4 is relative to BK Thm 1.8 as cited.
* **The R1a fixes W1–W3 are correctly incorporated.**
* The result is a partial-wing statement only, with no λ bound. Triage NULL / STATUS delta none remains appropriate.
* No ES claim, no CLAIMED event, no ALERT.

Note on the brief: §4 uses Selberg/Vaaler, not Vinogradov. The only Vinogradov-type input is Vaughan's prime
exponential-sum bound in §5.3, which §5.4 replaces by the large sieve.

## 1. Follow-up on the R1a fixes (§§0–3)

* **W1 is done.** §0 now states the §3 and §4 results and §5's same-pair conclusion, and the Label lists every input,
  including BK and Hensley for §5.4.
* **W2 is done.** §2 now covers both signs, states the existence threshold M ≥ M₀(ε₀) "not … at the preprints' particular
  choices", cites p. 35 and §5.4, and adds the explicit disclaimer "No claim that either preprint's theorem or proof
  fails; … unaudited". That is accurate and sufficient.
* **W3 is done.** The text now has ≤1/H, "a proportion o(1)" and the digit bound R³+2.

## 2. §4: the tilted short list at a separated modulus

### 4.1 Separation and divisibility exponents: VERIFIED

**One common rational.** Take two solutions of c ≡ pl (mod qw). Their cross term satisfies
|cl′ − c′l| ≤ 2q^804 < qw, since qw ≥ q^851. So all solutions share one rational c/l.

**The ratio is not ±1.**
* c/l = 1 forces q | p−1. Since p ≡ 1 (4), reciprocity gives (p/q) = (q/p) = −1, a contradiction.
* c/l = −1 forces w | l(p+1). Since v₂(p+1) = 1, this needs 2^(v₂(w)−1) | l, but |l| ≤ q⁴ < w/2.

**No resonance survives at the modulus X/d.**
* With c/l = a/b reduced, q ∤ b because q ∤ l. Also q ∤ a, since otherwise q | pl.
* h ≠ p because h ≤ q^800 < p.
* X/d (d squarefree, d | v) retains qw·h^(K−1).
* So m(a − pb) ≡ 0 mod h^(K−1) with h ∤ a − pb, forcing h^(K−1) | m ≤ q⁴ < q^805. This is impossible. ✓

**The bound on v.** h ≤ q^800 and h^(K−2) ≤ q^805 give h^K ≤ q^2405, so v ≤ 4q^(850+2405) < q^3300. ✓
v is prime to q, and prime to r because r ≥ q^B > v.

### 4.2 The Fourier-decaying Cantor set E ("finite state"): VERIFIED

**The two-stage set lies inside the target.** The two-stage restart construction stops at a total denominator in
[T, 2(M+1)²T]. The §3 R-adic set run through 3(M+1)²T with M = 2R³ is contained in E (up to endpoints). Its exponent is
O(1) + log_R(qT²), and qT² ≤ q^(B+3303), so taking R large after B gives |E| ≥ q^(−1/4). ✓
The component count is ≪ qT², by overlaying two families of disjoint intervals. ✓

**State matrix J.**
* Columns of P satisfy |A − zB₁| ≤ 1/V, and columns of W satisfy |f − gy| ≤ 1/V with y = qz − k.
* Expanding J = W⁻¹[[q,−k],[0,1]]P gives entries B₁(g′y − f′) + g′qε and B₁(f − gy) − gqε. Both are O_M(q). ✓
* Uniqueness: (P, J) determines W up to an integer translate, so k is unique. The t-set G_J = {t ∈ E₂ : J(t) ∈ E₂′} does
  not depend on P. Every z ∈ E arises from exactly one triple (P, t, J). ✓
* There are O_M(q⁴) states. **Replay (a)**, below, found max |J entry|/q = 3.8 over 337 random states (q = 5, 11, 101;
  V = 10³, 10⁴).

**The oscillatory integral.**
* By Cauchy over (0,1), the diagonal contributes O(V²·V⁻⁴).
* For same-sign pairs, |(P−P₁)′| ≍ |Δ(t)|/V³, where Δ is a nonzero integer linear polynomial. If Δ ≡ 0, the branches
  are integer translates, which cannot happen inside (0,1). So |Δ| ≥ ρ off a set of length ≤ 2ρ.
* Opposite-sign pairs have derivative ≫ V⁻². φ″ has boundedly many sign changes.
* The first-derivative test with an amplitude of size and total variation O(V⁻⁴) gives V⁻⁴(ρ + V³/(ρ|m|)).
* Choosing ρ = (V³/|m|)^(1/2) < 1, which needs |m| > q^300, and summing gives
  q⁴(V⁻¹ + (V³/|m|)^(1/4)) ≤ q^(4−100) + q^(4−125) ≪ q^(−90) for |m| ≥ q^800. ✓

### 4.3 The tilt count (5): ONE INCORRECT STEP (G1), conclusion repairable

**G1 (required fix).** The note says that the frequencies with q | l ≠ 0 cost "O(q^(−2)L) or smaller even trivially, since
the interval coefficient vanishes". That is **false as a trivial bound**.
* The Selberg/Vaaler coefficients differ from the interval's by up to 1/(K+1) at **every** l, through the endpoint
  (Fejér-type) part.
* There are 2K/q such frequencies (K = ⌊q⁴⌋).
* So the trivial bound is ≍ (K/q)·(1/K)·L = L/q. That is *larger* than the main term |E|L/q ≥ q^(−5/4)L.
* **Replay (b)**, below: Σ_{q|l} of the endpoint-coefficient magnitudes equals 0.0902 at q = 11 and 0.00990 at q = 101.
  These match 1/q, not q^(−2).

These frequencies are not covered by (3) either, which excludes only q ∤ l. A resonance c₀ ≡ pl₀ mod (u/d) is not
excluded; for example, adversarial p ≡ −a₀ mod (u/d) is possible for some r.

**Correct argument.**

*Step 1: the q-periodised identity.* The q|l part of any polynomial S equals (1/q)Σ_s S(y + s/q). Since
Σ_s 1_(0,1/q](y + s/q) ≡ 1, the q|l part of the majorant S⁺ is 1/q + G(y), where
G = (1/q)Σ_s (S⁺ − 1_I)(· + s/q) ≥ 0 and ∫G = 1/(K+1).

*Step 2: positivity and a complete sum.* By positivity,
Σ_{j/L∈E} G(y_j) ≤ Σ_{j mod L} G({−pj/L}) = L·Ĝ(0) = L/(K+1).
This holds exactly, because p is a unit mod L and G has degree K < L. The minorant is handled symmetrically with
G⁻ = (1/q)Σ_s (1_I − S⁻)(· + s/q) ≥ 0.

*Conclusion.* The q|l contribution is O(L q^(−4)). This is better than the claimed q^(−2)L, so (5) and the theorem stand.

**Required action:** replace the sentence in §4.3 with this paragraph. With it, I verified the rest of (5):
* For q ∤ l and |l| ≤ q⁴, (3) gives |pl|_L > q^800.
* The discrete-to-continuous comparison costs qT²/L ≤ q^(806−ηB) ≤ q^(−100) for B ≥ 906/η.
* Since Σ_l |Ŝ(l)| = O(log q), the error is O(L q^(−90) log q).
* The 4-term inclusion–exclusion over d | 2h uses φ(v)/v ≥ 1/3.
* Multiples of q and r are removed via Y ≤ u.

**The slices and shifts.**
* I re-derived the slice map k = −t′/D₀ + D₀^(−2)/(j + t/D₀) over F_r. The tilt is an affine permutation j ↦ e_t − pj
  mod r tested against an interval of length ≈ r/q. ✓
* Fullest-bin pigeonhole gives ≫ H/q^12 shifts with |pn|_r ≤ r/q^12, |n| ≤ H. This count is ≥ r^(η/4) once
  B ≥ 144/η. ✓
* Symmetric differences are O(HqT² + r/q^12 + 1). The ℓ¹ unsmoothing step is valid because the map is injective. ✓
* Coset nonconcentration with an arbitrary distinct input-shift set holds. I re-derived the cancellation through
  U_aSDU_b: the result is a nontrivial lower unipotent conjugated by a diagonal. The mass is ≤ max(1/|𝒩|, 1/H). ✓
* HqT²/r ≪ q^3302·r^(−2η/3) ≤ q^(−10) for B ≳ 4970/η, and r^(−c₁) ≤ q^(−10) for B large in terms of η.
* The total error is X·O(q^(−10)) against a main term ≫ |E|·|A| ≫ |E|²X/q ≥ X q^(−3/2). The count is ≫ u q^(−1/2). ✓

**The two wings.** Y = −pa mod X ∈ [1, u] is injective in a. For D = X, (a, b) = (−Y/p, −p/Y). For D = u, take their
reductions. The prefix property at D = u comes from {qa/X} = (a mod u)/u. The §2 right-end argument works for composite
moduli. ✓

**Gluing sizes.** These need B ≳ 9906, so that (X·u)·X < p for p > q^(4B). That is covered by "B sufficiently large";
the note could state it. The order of constants (B(η) → R → M = 2R³) is consistent with "M chosen last". ✓

## 3. §5: the same-pair theorem by a maximal CRT moment

### 5.1 Inequality (6): VERIFIED

**The fourth moment.**
* Tuples with a singleton prime vanish over a complete CRT period.
* The surviving patterns {a,a,b,b} and {a,a,a,a} number O(N²).
* Incomplete periods cost O(N⁴·N⁴/M).

**Uniformity over α.** The α-derivative is O(N²), so a mesh of N^(−1.06) suffices. Markov plus a union bound gives an
exponent of 1.06 + 2 − 3.8 = −0.74 < −0.7. ✓

**Scope of (6).** It is uniform in p and in the f_X. The row test (z, z⁻¹, qz, (qz)⁻¹ prefixes) is exactly §3's C-pair
condition, so m_X ≥ X^(−2δ) ≥ N^(−.001) for q ≤ N^(η/2). ✓

### 5.2 Chain selection and (7): VERIFIED

**Sizes and point mass.** N_{i+1}⁸ = N_i^8.08 gives N_i⁸ ≤ Y_i ≤ 2^(i+1)N_i⁸. The point mass is
≤ N_i^(−8)·τ_{i+1}(y) = N_i^(−8+o(1)). The exceptional probabilities are N_i^(−.7+o(1)), and N_J^(−.2+o(1)) with the
F-extension. ✓

**Constancy of c_i/l_i.**
* Consecutive cross terms are ≤ qY_i(N_i^(−.399) + 2N_i^(−.325)).
* At the final scale they are ≤ qY_J(1+F)N_J^(−.4) with F ≤ N_J^.25.
* Both are o(qY_i), and p is a unit, so the cross terms vanish. ✓

**Breaking the resonance.**
* The ratio has |a|, b ≤ N₀⁹ ≤ N_J^.045.
* If |ab| > 1, take h | ab. Then h ∤ pa+b (gcd(a,b) = 1 and h < p).
* If a/b = 1, take h = 2. Since v₂(m(p+1)) ≤ v₂(m) + 1, F = 2^k > 2N_J^.1 cannot divide it.
* If a/b = −1, take h = q, using q ∤ p−1 by reciprocity.
* F ≤ h·2N_J^.1 ≤ N_J^.25. ✓

(In the q case, Y becomes divisible by a power of q. Nothing in the theorem forbids this; optional remark.)

### 5.3 Same-pair intersection: VERIFIED

**Prime exponential sums.**
* By (7), every Dirichlet denominator satisfies N^.09 < b ≤ 3N^.5, since h ≤ N^.01 and b ≤ N^.09 would violate (7)
  at l = bh ≤ N^.1.
* Vaughan's terms are N^.955 log⁴, N^.8 and N^.75, so the sum is ≪ N^.96 after removing prime powers and partial
  summation. ✓

**Discrepancy.** ET with H′ = N^.01 gives O(N^.99). Apply it to both measures, w_X = f_X − m_X + 1 ∈ [0, 2] and 1. Their
totals differ by ≤ N^.95, and their exponential sums by ≤ N^.95. Subtracting gives |Σ_{X∈E}(f_X − m_X)| ≪ N^.993 over
≤ N^.003 intervals. ✓

**The count.** The final count is ≫ N^.998/log N ≥ N^.99. The two dilates of {Xα_Y} are (−X/p mod qY)/(qY) and
(−X/p mod Y)/Y. Both are reduced since X ∤ qY. ✓

**Ranges.** q ≤ N^(1/A) with A > max(10⁴, 2/η) makes q ≤ N^min(η/2, .0001) hold. N ≤ q^(202A) ≤ q^(C/40) holds for
C ≥ 8080A. ✓

(Optional: the parenthetical "apply … separately only if each Fourier bound is available; alternatively …" is muddled.
The direct two-measure comparison that follows is what is used and is correct. Delete the parenthetical.)

### 5.4 One entire short wing via BK: VERIFIED relative to BK Thm 1.8 (local excerpt)

**The citation against the local excerpt.**
* (1.9) reads #(D_A ∩ [N/2,N]) / #(𝔄_A ∩ [N/2,N]) = 1 + O(N^(−c/log log N)). The exceptional count is therefore
  N^(1−c/log log N) = o(N/log N). ✓
* The multiplicity is ≫ N^(2δ_A − 1001/1000); the pdftotext flattening reads "1001 / N 2δA − 1000". ✓
* With δ_M > .9998 (Hensley; this also exceeds BK's δ₀ < 1), one gets ≥ N^.9986/2 ≥ X N^(−.002) distinct numerators,
  after halving for the two finite continued-fraction (CF) conventions. ✓

**Admissibility.** I checked it independently:
* [[0,1],[1,1]]⁻¹[[0,1],[1,2]] = [[1,1],[0,1]] and [[0,1],[1,2]][[0,1],[1,1]]⁻¹ = [[1,0],[1,1]].
* The reduction mod any n is a group containing SL₂(ℤ/n), so every residue occurs as a bottom-right entry. Every integer
  is admissible. ✓

**The guessed row test.**
* For fixed σ, the choice of D depends only on χ(X) and σ, so the test is X-periodic.
* Its mean does not depend on σ, because −p/Y and −p/(qY) both run over the units.
* Exceptional X are zeroed inside f_X, and the prime sums are restricted to nonexceptional X.
* (6) is imposed for both guesses. ✓

**The multiplier extension.** Multipliers up to N^.31 (d ≤ N^.06 times F ≤ N^.25) give a failure probability
N^(.31+8.31−.7−8+o(1)) = N^(−.08+o(1)). ✓
For d ∈ [N^.06/2, N^.06]:
* dβ_d ≡ α_Y (mod 1), because (−1/p mod qdY) ≡ −1/p mod qY.
* So dd′(hβ_d − hβ_{d′}) ≡ h(d′−d)α_Y with 1 ≤ |h(d′−d)| ≤ N^.07. By (7), the frequencies are separated by
  ≥ N^(−.5−.12). ✓

**Large sieve and count.**
* The large sieve gives Σ_d |S(hβ_d)|² ≪ (N + N^.62)N.
* Cauchy over ≈ N^.06/2 values of d gives an average of Σ_h |S(hβ_d)|/h ≪ N^.97 log N.
* ET then gives O(N^.99) for both measures at β_d, and (6) at dY with σ = χ(dY) correct.
* The final count is ≫ N^.997/log N. ✓

**Conclusion.**
* The X wing has every digit ≤ M (absolute), so r(X/X′) ≪ log N ≪ log q.
* The D-wing prefix holds for both dilates.
* The sign is negative by the correct guess. ✓
* As the note says, this is not a full-length bound for the long wing. The "Remaining tie" paragraph correctly
  identifies the missing multiplicative frequencies mod the varying qY.

## 4. Required / optional changes

* **G1 (required).** Replace the trivial-bound sentence for q | l in §4.3 with the positivity and complete-sum argument
  above. The stated bound then holds, with O(Lq^(−4)).
* **O1 (optional).** State B ≳ 10⁴ explicitly for the gluing size p > (Xu)·X in §4.
* **O2 (optional).** Remove the muddled parenthetical in §5.3.
* **O3 (optional).** In the §3 "Where the joint step is missing" paragraph, add a forward pointer to §4. Its
  −p ≡ 1 (qu) example is excluded there: 4 | u would force p ≡ 3 (4).

## 5. Replay (bounded scratch under /tmp, about 10 s; not committed per instructions)

* **(a) §4.2 state matrices.** Random bounded-digit z (M = 4); q ∈ {5, 11, 101}; V ∈ {10³, 10⁴}; first-stage cylinders P
  and W computed exactly with Fractions. Over 337 states, max |J entry|/q = 3.8, consistent with O_M(q).
* **(b) §4.3 q|l mass.** Σ_{q|l≤K} 2(1/(K+1))(1 − l/(K+1)) with K = q³ gives 0.0902 (q = 11) and 0.00990 (q = 101),
  against 1/q = 0.0909 and 0.00990. This confirms G1's diagnosis that the trivial bound is ≍ 1/q.
* Not replayed: all asymptotic exponents (they are not observable at feasible sizes).

## 6. Not checked

* Exact theorem numbers and constants in the textbook inputs: Vaughan, Selberg/Vaaler, ET for measures, the large
  sieve, Hensley.
* BK beyond the local excerpt, including the precise definition of their exceptional set and which ensemble produces
  the multiplicity. I relied on the verbatim (1.9) and the multiplicity sentence.
* The effective value of δ₀.
* Novelty and priority.
* §6 screen-table details.
* Lean.

## 7. Per-result verdict and promotion

| item | verdict | promotion |
|---|---|---|
| §4 theorem (tilted short list, both dilates, every r) | correct after G1 | NULL; at most a WAVES mention |
| §5 theorem (same pair: X wing outside window, D-wing prefix, both D) | correct | NULL/DATA; no λ bound |
| §5.4 corollary (entire X wing plus D-wing prefix, same pair, negative sign) | correct, relative to BK Thm 1.8 and Hensley | could be a WAVES line (partial-wing same-pair forcing at arbitrary p); not a STATUS item because it gives no λ bound |
| §2 wording (R1a W2) | fixed and accurate | none |

**Dependencies:**
* R1a inputs: Tao BSG, Helfgott, Frobenius;
* Selberg/Vaaler, Vaughan, PNT, ET, the additive large sieve;
* BK (Ann. Math. 2014) Thm 1.8 and Hensley (1992);
* `WILD.md` §2 gluing.

No preprint inputs.
