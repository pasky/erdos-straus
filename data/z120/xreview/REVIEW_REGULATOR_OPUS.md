> Independent Opus 5.5 review of the z120 pin `4e3cc6b04` (2026-12-28 UTC). Line numbers and verdicts refer to that pin.

# Review of z120 `notes/z120/REGULATOR.md` §§1–9: pointwise regulator window, sign gap, local costs, rounding, saturation, Hermite, BSD normalisation, examples and density

**Pin:** `4e3cc6b047020fe0d9c099e9e07c006f458b6d96`, clean worktree. I made no edits and no commits; my scratch files are in `/tmp/regrev/` only.

**Scope:** `notes/z120/REGULATOR.md` §0 and §§1–9 (lines 1–~430), plus `scripts/z120_regulator.py`. I read §§10–14 only far enough to confirm that §§1–9 do not depend on them.

**Inherited inputs, used as interfaces and not re-proved:**
- standard Néron local heights;
- Silverman's E₀ formula on integral non-minimal models;
- Shioda's height, rank and discriminant formulas;
- PNT in fixed progressions, Brun–Titchmarsh, and Jarník's bound for lattice points on a convex arc;
- the 387 BSD theorem (`paper5.tex:178–205`). I spot-read this one for its normalisation only.

## Verdict by result

| Item | Verdict | Severity of findings |
|---|---|---|
| Theorem A (§§2–5: local table, (7)–(10), sign gap, rounding) | **ACCEPT-WITH-FIXES** | local and cosmetic only; nothing fatal |
| §6 (11): rank-two BSD form | **ACCEPT** as CONDITIONAL | normalisation checked against 387 |
| §6 (12) and the Hermite obstruction | **ACCEPT** | — |
| Theorem B (§7, odd squares) | **ACCEPT** | cosmetic |
| Theorem C (§8, density one) | **ACCEPT** with expository fixes | terse but I found no gap; residual risk moderate |
| §8.1 saturation and the Shioda comparison (17) | **ACCEPT** rel. Shioda | — |
| §9 replay and table | **ACCEPT** | I replayed it, with an independent cross-check |
| §1 reading of the 387 source | **UNCHECKED** (Assessment) | only the cited line ranges spot-checked |

I found no averaging leak in Theorems A or B. Theorem C is openly a density statement and the note says it does not supply the second direction at a prescribed prime. The note's scope claims (no ES, "pointwise selector, not supply") are accurate.

## Replays and independent checks

**1. Script.** I ran `scripts/z120_regulator.py` under `ulimit -v 1800000` with a 300 s timeout. It exits 0 in 0.8 s and prints the three expected lines. I read the code first:
- The `enclose` comparisons correctly absorb the 16² tail factor.
- The exponents (6h, 6h, 12h) match the identities 6h·f, 6h(H(P)−A/2) and 12h·B.
- The norm bound in [1/2, 16] for e, τ ≤ .01 is correctly asserted.

**2. Symbolic identities (sympy, `/tmp/regrev/chk1.py`, `chk5.py`).** All of the following check out:
- the discriminant formula of §2;
- (6) equals the standard duplication numerator and denominator;
- D(x,1) = F_y² mod F;
- T − F_x² = (c₁/2)F_y + γD + qF, with c₁/2 = −k⁴mt²/2 + … and γ = −k²t²/2 − 2k − 2x. These coefficients are **integral because 2 | t**, so the §3 claim "T is the square of the x-partial" holds over ℤ, including at l = 2.
- 2P = (0, k²m), and the chord formulas (4) for R±P;
- x(R−2P) = k²(x+my)/x², which equals (−a+m(kab−1))/(a²b);
- the chord formula x(2P+S) of §3;
- the doubling identity D_{R+P}D_{R−P}(x(R)−x(P))⁸ = D_R²D_P²(x(2R)−x(2P))² that underlies (5).

**3. The local table and (8)–(9) against naive canonical heights.** Script `chk3.py` computes 4⁻⁷h(x(2⁷Q)) with exact rationals. It compares this with λ∞ − ½log|x+k| − ½log k + W, where W is computed from the b's and from component classes found by direct nonsingularity tests.
- The test curves were (k,u,v,w) = (3,1,2,1) and (1,3,2,1).
- The test points were P, R, R+2P, 2R+P and 3R−P. Several of these have W up to about 15, so the surcharges and every class 0–3 are exercised.
- Agreement is to 10⁻⁴–10⁻⁶, which is the naive-limit error.
- Control (5,1,2,3), with t = 0: there R ∉ Γ at l = 3, and the formula misses H(R) by exactly (log 3)/4. 2R+P, which does lie in Γ there, matches. So the Γ restriction is genuinely necessary and is correctly implemented.

**4. Constants in §4 (`chk2.py`, `chk6.py`).**
- Minimum of max(|T₀|,|D₀|) on the max-norm unit sphere: about 0.7807, attained near (−0.38, 1). I also checked the note's analytic case split, and it is valid, so the bound .7 holds.
- The 4-step integer at [1:1] is exactly 1227588382309992082193117593325144025925623251.
- β ≈ **0.3995570**, attained at z ≈ 0.85206. This sits inside (0.360, 0.410).
- The positive-side lower bound is 0.360455, which is tight but correct.
- L₀(1) ≈ 0.40559, below the stated bound 0.40765.
- The negative-side minimum equals α = f₀(−r) = 0.3182571, and is reached only at v = r.

**5. The §9 table, recomputed independently** (mpmath at 150 digits, 70 escape iterations; I confirmed the result is stable under these settings).

| | prime row | odd-square row |
|---|---|---|
| exp(f) | 1.37473 | 1.49260 |
| exp(H(P)−A/2) | 1.0000 | 1.0000 |
| exp(B) | 1.00040 | 1.20095 |

Every value falls inside the stated intervals. I also confirmed with sympy:
- n = 7659352681 is prime and ≡ 1 (mod 840);
- the second n is an odd square;
- each k is squarefree (13 and 727·2309·474307);
- the three gcds in (13) are all 1, and t = 4 in both rows.

**6. Word controls, by a different algorithm** (enumerate D | n+u with D ≡ −1 mod hu):
- no words for 9, 25, 1969, 4545 or the 14 primes in `data/z58/screens/star_prime_zeros.txt`;
- 131 and 241 have odd-C words and no even-C words;
- 3361 has only (5,34,5).

## Findings

### Local (fix in the note; no change to any conclusion)

**L1. Wrong formula for x(4P)** (§3, the table paragraph; the same formula is repeated in §10).
- The correct value is **x(4P) = 1/m² − 2k − kt/m**, not −k²t/m: the stated formula is off by kt(k−1)/m (sympy).
- The use made of it still holds. At l | k it is a unit when l ∤ m. When l | m it has a pole of exact order 2·ord_l m, because ord(kt/m) ≥ 1 − ord m > −2 ord m. So j_l(2P) = 1 and the table stand.

**L2. Nonsingularity of 2P at l | N** (§3).
- The note says "the x-partial is a unit". This holds at l = 2 and at odd l | m. At odd l | N with l ∤ m, F_x(2P) = k²(ktm−1) ≡ −k²(km²+1) can vanish.
- Use F_y(2P) = k²m instead, which is a unit there. Fix the wording to "one partial is a unit".

**L3. The §3 justification that T and D cannot both vanish at E₀ points.**
- As written it is a one-liner. It is correct, but over ℤ (in particular at 2) it needs either the explicit identity in replay 2, which relies on 4 | t, or a citation of Silverman, AEC II Thm VI.4.1, which allows integral non-minimal models.
- Add one sentence.

**L4. No effective onset; the o(1) term is numerically material.** This is not an error, but it needs a caution next to Theorem A.
- For the §9 odd-square row, the projected squared length works out to H(R) − B²/H(P) = **A + 0.39767**.
- That is *below* A + β (β ≈ 0.39956), because B²/H(P) ≈ 0.0029 comes in at order 1/log m.
- So at this n (m ≈ 5·10²⁴) the test "μ ≤ A + c" would fire for every c ∈ [0.3977, 0.3996), and there is no word: n is an odd square.
- This is consistent with "for each c < β there is m₀", but it shows that m₀(c) blows up as c → β, already at astronomically large m.
- Recommended text: state β ≈ 0.39956 (numerical); note that the rounding term B²/H(P) ≍ 1/log m enters every effective version; and cite this row as a concrete warning against using c near β.

### Cosmetic

**C1. Overloaded symbols.**
- x is used both as an x-coordinate and as a squared length (§5).
- h is used for H(P) (§6), for the odd prime in §7, and for 4⁵ in §9.
- B is the pairing and also the cutoff in §8. This one is acknowledged in the note.
- M is 4uvw in §7, a sum of means in §8, and abd (= 8uvw) in §8.1.
- T is the duplication polynomial and also the torsion order (§6).

**C2. §7 end.** "D ≡ 7 (8) here since C is odd and u is even": oddness of C is not needed. 8 | 4uC already follows from u even.

**C3. §2 parity.** "(kab−1)(a+b)−kabt ≡ 0 (4), impossible" should say: the expression equals m and is ≡ 0 (mod 4), which is impossible because m ≡ 2 (mod 4).

**C4. §8 conditioning.** It is phrased as "unit classes modulo all odd primes l ≤ B". For the claim about every subprogression, say "modulo q with all prime factors ≤ B (any prime powers)". The atoms are coprime to such q, so the argument is unchanged.

**C5. Citations.** The O(Y^{2/3}) count of lattice points on the conic in §8 is Jarník's bound; cite it. The §8.1 statement that the hypothesis a ≠ b is needed appears to be superfluous: the remaining fibres are irreducible anyway. Harmless, but either explain it or drop it.

## Derivations checked by hand

**§2.**
- P, 2P and the tangent at P.
- Inverting (4), and m = kabd − a − b, N = d(kab−1).
- The parity decoding: u+v odd forces w odd and C = kw odd.
- The identity 4/n = 1/(uvC) + 1/(nvC) + 1/(nuC).
- Γ has finite index.

**§3.**
- The table from 4λ(Q) = λ(2Q) + log|D_Q|, using D_P = k⁴N², D_{2P} = k⁴m² and the pole order of x(4P). This gives j = ord N/2 at l | N, and j = 5/4, 1, 5/4 at l | k.
- The class-by-class surcharge: correction −½ + (½, ¼, 0, ¼); at l | N the correction is 0.
- The pairing bound in (7). It is tight in classes 1 and 3, where |j₊ − j₋|/4 = ¼.
- The minimum positive cost is (log 3)/4.
- Constancy of j on non-identity cosets. λ is affine along a singular coset, b = 0 there, and boundedness then forces j constant.
- W = 0 ⇒ integrality. The class-2 chord gives ord_l x ≥ 2.

**§4.**
- The scaling: τ = kt/K, e = k/K², and the cubic term is 1.
- (8) and (9), including the −½log(N/m) term.
- The limiting duplication: b₂ = b₄ = b₈ = 0, b₆ = 1.
- The bound f₀ > 0.36045 on z > 0.
- The negative-side recursion, including (9·0.15)/Z² for Z′ < 1 with Z > 3, the bound log(1−x) ≥ −1.08x, and termination.
- −r is 2-torsion, so f₀(−r) = α exactly.
- The compactness argument. z_i stays away from −e_i, so limits avoid z = 0; real points tend to z ≥ −r; and points in (−e, 0) have f → ∞.

**§5.**
- |B| ≤ f + W + O(1) with uniform constants (L bounded below, L(P) = o(1)).
- The bound b ≤ 2(x−A) + O(1), the lower bound for μ, and the step W = 0 because α + (log 3)/4 ≈ 0.593 > β.
- From z < 0: ab > 0, then kab − 1 > 0 (k = ab = 1 would force N = 0), then d > 0 and a, b > 0.
- Torsion-freeness and primitivity of P.

**§6.**
- With Silverman's or Gross–Zagier's pairing, ⟨P,P⟩ = H(P) = B(P,P), which matches `paper5.tex:178–205` (divisor 2[O], B(P,P) = H(P)). So hμ = D_Γ = I²Reg, and (11) is exactly L''/2 = ΩReg·Sha·∏c/T².
- The point-free relaxation is valid: E(ℚ)/Γ injects into the product of local quotients, so I·T ≤ ∏ indices. T² could even be absorbed.
- (12): s₁ ≠ s₂ (equal s gives ±R); |s| ≪ Y e^{2f} using t = o(Y); den(s) ≤ e^{4W}, from max(b₊,b₋) + 1_{class≠2} ≤ 4w_l; at class-2 primes s ≡ −m; and the bound (1/3)log(k⁴/m) ≤ 16(μ₁+μ₂−2A) + O(1) via H − A ≤ 2(μ − A) + O(1) and f ≥ 0.
- The compression preserves the minimum: |w′|² ≥ (μ₁/μ₂)|w|² ≥ μ₁. Hermite then gives γ_j D^{1/j} ≥ μ₁^{1/j}μ₂^{(j−1)/j} ≥ (1+c_ε)A.
- The "Scale" paragraph is an Assessment. Its direction (Ω_min = uΩ₍₁₎) is consistent with restricting to the minimal subfamily.

**§7.**
- (13) ⇒ R ∈ Γ and W = 0, by the class-2 unit x(R−2P) ≡ 1/a², the uniqueness of the singular point at l | N, and the partial-derivative test via the smooth (a,b)-chart with d a unit.
- Theorem B's construction: n = Mk + h², t = 4, M/4 even, (h,M) = 1, (u,v) = 1, and l | u−v, l | M ⇒ l | w.
- The CRT and squarefree density, with the tail bounded by O(X/Y) + O_{M,h}(√X).
- z → (ρ(1+ρ))^{1/3} = z₀ and τ → 0.
- The odd-square obstruction: for odd u′ | D+1, (u′/D) = 1; (2/D) = 1 when ord₂u is odd; and gcd(h₀, D) = 1, which contradicts (−1/D) = −1.

**§8.**
- Opposite parity and the 2-part of p+s exactly 8 make k odd.
- Choosing u ≡ 1, v ≡ −1 at small odd primes gives s ≡ 0, hence p+s ≡ p, a unit.
- (s, L) = 1; the conditional atom probability is φ(g)/φ(L′); and the covariance vanishes when g = 1.
- Case g ≤ √X: g | u′V′, there are 2^ω splits, and the product ∏(1 + 2/(l−1)) − 1 ≪ B^{−1/2} follows from (14).
- Case g > √X: the count is O(X³/g²) per split, and the divisor bound applies.
- Case s = s′: the h-split at Y^{2−1/20}, the identical-pair O(1), and d ≠ e on the conic, with power saving from Jarník and the exceptional set.
- Chebyshev, Markov, the transfer to primes (finite modulus plus a Brun–Titchmarsh tail for squarefreeness), distinctness of the k's, z → −r, and the order of limits.
- I found no gap, but the proof is compressed: about one dense page for a second-moment argument.

**§8.1.**
- Saturation: [Λ : ⟨P,R⟩] = [π(Λ) : ℤπ(R)], and Theorem A gives the contradiction with A/4.
- Degrees of the coefficients a_i; deg Δ = 12, with leading term −M³(27M+t³) ≠ 0.
- At U = 0: ord Δ = 7 and c₄ = 16U², so the fibre is I₁*.
- At U = 1/(ab): the last factor is −(4−Ut²)², and the completed square (x+U)²(4x+U²t²) gives a node, so the fibre is I₂.
- The contributions 5/4, 1 and ½ give heights ¼, ½, ¾, ¾ and determinant 1/8, which equals |tors|²/8. Hence torsion and index are both 1.

## Required fixes (precise)

1. In §3 (and in §10), replace x(4P) by 1/m² − 2k − kt/m. The conclusion is unchanged (L1).
2. In §3, at l | N, write: "2P is nonsingular: F_y(2P) = k²m is a unit if l ∤ m; otherwise F_x(2P) = k²(ktm−1) is a unit" (L2).
3. In §3, add either the integral identity T − F_x² ∈ (F, F_y, D)·ℤ[k,m,t] (valid because 2 | t) or a citation of Silverman AEC II VI.4.1 (L3).
4. After Theorem A, add a caution with β ≈ 0.39956, and note that at the §9 odd square the projected length is A + 0.3977 < A + β. No effective m₀(c) is given, and it necessarily blows up as c → β (L4).
5. Cosmetic: C1–C5.

## Residual uncertainty and skipped parts

- **Theorem C.** I traced every case of (16) and found no error. It remains the most compressed proof in the note, and it would benefit from a written-out display of the case split, especially the bookkeeping for same-scale pairs with s ≠ s′ and w = w′. My confidence is moderate-high, not complete.
- **Inherited theorems (not re-proved):** Néron, Silverman's E₀ formula, Kodaira/Tate, Shioda, PNT, Brun–Titchmarsh, Jarník, and the 387 BSD (CONDITIONAL in the note).
- **The §1 source reading of `paper4`/`paper5`** is an Assessment and is UNCHECKED. I only confirmed that `paper5.tex:178–205` is the BSD theorem with the stated normalisation, and that 14128ff is the conductor-389 section.
- **Not done:** no rank or regulator computation for any actual curve (no elliptic software, by instruction). The §9 rows therefore remain two-point lower-dimensional data, as the note itself says.
- **Skipped entirely:** §§10–14, which were outside this assignment. Lean was not used.
