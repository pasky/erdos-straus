# z90 JOINT R3a — Opus hostile cross-lab review of the planting theorem

**Exact range `23b6b687f..27d122964`** (single commit `27d122964`), read via `git diff`/`git show`.
* Files: `notes/z90/JOINT.md` (§0 R3a line and Review line, the P1/O1 edits in §§14/16, new §§18–19) and
  `scripts/z90_joint_plant.py`.
* Antecedents read: `e9de73b0c:notes/z90/BRIDGE.md` §2 (two-sign GRH prime input) and §17 (low-cut saturation and the
  high-cut deletion estimate). BRIDGE §17 itself has an Opus ACCEPT review on another branch (`3f84a96ce`).
* No master file is touched. Reviewer: Claude Opus (author lane: Astra), no descendants.

**Verdict: ACCEPT the §18 Theorem as PROVED relative to Dirichlet GRH** (the unrefereed Lean/LIT_SCOUT input) plus
Erdős–Turán, the linear sieve and Mertens. I checked every step of the proof line by line:
* the prime-input means;
* Fourier inversion for the product digit;
* repeats;
* the sign-cube Fourier coefficient;
* the retained-factor/mixing argument;
* Markov, the union bounds and Erdős–Turán;
* the window-to-t translation;
* the sieve level and its remainder;
* the D/R/Q digit algebra and the correction mask;
* the v/d/k identities;
* the Jacobi sign;
* the size ranges;
* the count;
* the distinct-A ⇒ distinct-k argument.

All of them hold, with the exponents as stated. Every finite figure reproduces, both from the author's script and from
my own brute-force root enumeration. **This is not an ES statement.** The constructed pair pays the full Type II row only
at h = 1, i.e. (★) middle letter 1, which the note itself says is not achieved. Triage NULL and STATUS delta "none" are
correct. **No CLAIMED.**

## Required
* **Q1 (label dependency).** The "Independent core powers" paragraph imports the BRIDGE §17 construction for its
  occupancy conclusion: every unit residue in both tags on every cut b′ ≤ exp(.01n). The R3a label cites only GRH,
  Erdős–Turán, the sieve and Mertens. Add "and internal `e9de73b0c:notes/z90/BRIDGE.md` §§2, 17", which is reviewed in
  `3f84a96ce`, for the prime input and the U-occupancy addendum. This is analogous to L1 of R2a.
* **Q2 (scope of "sufficiently large").** The theorem's range √V ≤ m ≤ .01V is nonempty only when V = L/log L ≥ 10⁴,
  i.e. log p ≳ 1.2·10⁵. The "for instance" prescription with s ≥ 1 prime in each of D and R needs
  m ≥ 10⁸ log L ≤ .01V, i.e. log p ≳ 10¹³. Say in one clause that the onset is astronomical and that the §19 panel is a
  scaled analogue (prime pools below 900 or 2200, m ∈ {1, 3}) with no quantitative bearing on the theorem. As written,
  "EVIDENCE (scaled parameters …)" is honest but does not give the scale.

## Optional
* **Q3.** The §0 R3a Result says "At every sufficiently large hard prime". The theorem holds for every sufficiently large
  p ≡ 1 (8), and the proof uses no 𝔐-class or least-nonresidue hypothesis. Say "p ≡ 1 (8)", hard primes included.
  "Pays a near-full high cut" should keep the qualifier from §19: the whole row is paid only if h = 1.
* **Q4.** State the trivial reduction once: for any root 4u² ≡ −p (mod A), d = (p+4u²)/A, h = 4u−A and v = d−u give
  4uv = p + hd identically. The entire content is that u lies in the window ((1+η)A/4, (1+2η)A/4), together with the
  digit, sieve and distinctness requirements. That makes clear that the novelty is the small relative error from the
  full sign cube.
* **Q5.** The earlier optional P2/P3 (R2b) and O2–O4 (R2c) are still unapplied. H1 (R2c) and P1/O1 are applied.

## Verification detail

**Prime input** (BRIDGE §2/§17 style).
* The sampling weight is Λ·w(r/L²⁰) times the two projectors (1−χ₄)/2 and (1−χ_p)/2, with N's primes excluded.
* For a nonprincipal ψ of modulus M ≤ p² with (M, 4p) = 1, all four twists ψ, ψχ₄, ψχ_p and ψχ₄χ_p are nonprincipal.
  GRH gives O(√(L²⁰)·log(4pM·L)) = O(L¹¹) per twist, and the imprimitive deletions cost O(L). The normaliser is ≍ L²⁰,
  so the mean is O(L⁻⁹).
* Fourier inversion: the digit probability mod DR is (1/φ)(1 + O(φ(DR)·L^{−9m})) = (1+o(1))/φ(DR), since
  φ(DR) ≤ exp(.001m).
* Repeats: conditioning on draw_i = draw_j and applying the (m−2)-draw bound gives a relative loss O(m² log L/L²⁰).
* Point mass: m!·(O(log L/L²⁰))^m = exp(−(19−o(1)) m log L), using m ≤ L, so log m! ≤ m log L.

**Root equidistribution.**
* The 2^m roots are independent sign choices at the primes r | A. By CRT,
  |E e(jt/A)| = ∏_r |cos(2π j z_r (Nl·A/r)⁻¹/r)|, and the shift b drops out of the modulus.
* Retained factors: put a = ⌊m/4⌋, P = their product ≤ p^{.05+o(1)}. Given the first a primes and the DR digit, the
  remaining product B is uniform on units mod PDR up to relative φ(PDR)·L^{−9(m−a)} ≤ exp(−(1.75−o(1)) m log L).
* So the B⁻¹ mod r_i (i ≤ a) are independent uniform units, which makes j·z_r·(stuff)·B⁻¹ uniform on units whenever
  r ∤ j.
* E cos² over units is (1 − 1/(r−1))/2 < 1/2, by the Ramanujan sum. At most log j/(20 log L) = o(m) of the r divide j.
* Hence E ≤ (1+o(1))(1/√2)^{m/4 − o(m)} ≤ exp(−.0866m + o(m)), which is below exp(−.08m).
* Upper-bounding by dropping later distinctness, and zeroing non-coprime B or (l,P) > 1, is legitimate because the
  summand is nonnegative.
* Markov at exp(−.04m), with a union over l ≤ exp(.005m) and j ≤ exp(.015m), fails with probability exp(−.02m).
* Erdős–Turán with J = exp(.015m) then gives discrepancy O(exp(−.015m)).
* The subproduct version is also correct: there are ≤ exp(.00102m) deletion patterns of size ≤ .0001m, against a
  failure rate of exp(−.02m) per pattern.

**Window, digits, sieve.**
* u ∈ (0,A) and u ≡ b mod Nl ⇔ t ∈ [0, (A−b)/(Nl)), with no wrap-around. So the window has relative length η/(4Nl),
  which is ≥ exp(−.008m)/4 and well above exp(−.015m).
* Digits:
  * at D: A ≡ −4z_D gives D | d and h ≡ 8z_D, a unit;
  * at R: 4u ≡ A + R mod R², with A ≡ 4Qz_R, gives u ≡ Qz_R and h = R·h₀ with h₀ ≡ 1 (mod R);
  * Ad ≡ p(1−Q²) mod r_i is nonzero, since Q ≡ Q_i is a primitive root and r_i > 3; hence (d,R) = 1;
  * 4uv ≡ p mod r_i, so u/Q_I + Q_I v ≡ 0 ⇔ (Q/Q_I)² ≡ 1 ⇔ i ∈ I;
  * at D every Q_j ≡ 1, so every pair is opposite mod D;
  * Q | u gives h ≡ −A (mod Q), a unit;
  * primes of A cannot divide h (ℓ | u would give ℓ | p).
* Sieve: lower linear sieve at level y = exp(.005m) with z = Z = exp(.00005m), so s = 100. The density is 1/ℓ from the
  l | h ⇔ u ≡ A/4 (mod l) count. V(Z) ≫ 1/log Z. The remainder ≤ y·exp(−.015m) = exp(−.010m) is smaller than
  η/(4N log Z) ≥ exp(−.003m)/m. Ω(h₀) ≤ log(2ηA)/log Z = O(log L).
* Identities:
  * v = (p+hu)/A = d−u, 4uv = p + hd, k ≡ 3 (4), h ≡ 1 (4), d ≡ 3 (4);
  * (p/d) = (−4u²/d) = −1, with (u,d) = 1;
  * ηp ≤ k ≤ 2η(p + A²) ≤ 3ηp;
  * d ∼ p/A, which is p^{.8+o(1)} at m = .01V, and k^{1−o(1)} at m = √V.
* Core powers: A ≡ (4b²+p)/b (mod W) gives h ≡ −p/b and v ≡ 0 (mod W); 3 ∤ W is needed to choose b. U | u, and
  (U,k) = 1 because (u,d) = (u,h) = 1. BRIDGE §17's union bound O(Z²e^{.2n}·.6^n) → 0 holds for n = .0001m/log L → ∞.
* Distinct k: for a fixed k, h/u = 4k/(p+k+4u²). Two values with u ≤ p^{.2+o(1)} differ by O(p^{−.6}), but distinct
  fractions are ≥ p^{−.4−o(1)} apart. Monotonicity in u then gives the same u, h and A.
* §19 consistency: the count exp(19 m log L) = A^{.95} is below the BRIDGE §17 deletion allowance p/D = A. The relation
  p = 4uv − h(u+v) at h = 1 is (★) with C = 1, and gives 4/p = 1/X + 1/(pu) + 1/(pv).

**Replays.**
* The author's `z90_joint_plant.py` (0.4 s) reproduces:
  * 8813281: 13 labels, best (A,h,u,v) = (659, 9, 167, 13376), d = 13543;
  * 11119687681: 6 labels, all with h > 1;
  * 3153419441929: positive control A = 431, h = 1, u = 108, v = 7316518427;
  * 3189177846574333650961 (prime, ≡ 1 mod 840): 5 labels, and the row A = 191·263·1823 with h = 1167493 = 19·43·1429,
    h ≡ 19 (mod 361), u = 23185563, v = 34825948858280;
  * the order of 3 mod 19 is 18; the 19-correction pair is opposite while the unmodified pair is not (u+v ≡ 7);
  * neither pair pays the full k.
* Independent brute-force replay (`/tmp/rj/r3/indep_plant.py`). I found the roots by scanning u ∈ (A/4, 3A/8), not by
  the CRT pieces. It reproduces the label counts 13/6/10, the same best rows, distinct k, the identities, the Jacobi sign
  (p/d) = −1, and the ES identity at the h = 1 control.
* Scaled sign-cube sanity check (`sim.py`): p ≈ 10⁴⁰, m = 13 primes in [10⁴, 2·10⁴], η = .05, 30 random A. The
  observed/expected window fraction over the 2¹³ roots has mean 1.03 and range 0.88–1.28. This is illustrative only.

## Per-item verdicts

| item | verdict |
|---|---|
| §18 Theorem (sizes, signs, count, distinctness) | PROVED rel. Dirichlet GRH (unrefereed) + Erdős–Turán, linear sieve, Mertens |
| D/R/Q prescriptions, correction mask, h₀ roughness | PROVED, same inputs |
| Simultaneous subproducts (plain version) | PROVED, same inputs |
| Independent core powers / occupancy | PROVED rel. the above + BRIDGE §17 (Q1) |
| §19 analysis (h = 1 ⇔ (★) C = 1; no row payment; consistency checks) | correct |
| §19 panel | EVIDENCE, reproduced and independently replayed; scaled, not representative (Q2) |

**Promotion.** Triage NULL is acceptable. At most, a FRONTIER §6/§7 line could record that "near-full cuts with
exponentially small relative price are constructible at every large p ≡ 1 (8) under GRH; the residual h is the entire
obstruction". This is scoped to cuts, not rows. Nothing for STATUS.

## Not checked
* The GRH constants or effectivity, and the Lean GRH artifact itself.
* The precise fundamental lemma constants for the linear sieve at s = 100. The standard f(s) > 0 at s ≥ 2 suffices.
* `notes/z84/BUDGET_MULTI.md` A,C and `notes/z86/PAYMENT.md` A, beyond the stated consistency.
* The §19 "next attack" (II₁ exit at a proper factor B).
