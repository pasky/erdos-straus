# z90 JOINT R2b — Opus hostile cross-lab supplement

**Exact range `e54cc8c83..0440f300f`** (single commit `0440f300f`), read via `git diff`/`git show`.
* Files: `notes/z90/JOINT.md` (§0, the prior-fix edits in §§8 and 11, new §§12–14.1), `scripts/z90_joint_even.py`,
  `scripts/z90_joint_marks.py`, `scripts/z90_joint_boundary.c`.
* Earlier reviews: `REVIEW_JOINT_OPUS.md`, `_R1C_OPUS.md`, `_R2_OPUS.md` (7017f16e4).
* No master file is touched. Reviewer: Claude Opus (author lane: Astra), no descendants.

**Verdict: ACCEPT.** The following are all correct:
* the dyadic extension of (7) in §12, including the ε = 1 / X-even rule and the boundary criterion d | X;
* the Type I and Type II marking identities and normalisations in §13;
* the Type II zero-phase triples;
* the cancellation counterexamples and rank claims in §14;
* the Type I enumeration and census figures in §14.1.

Every decisive figure reproduces. I re-derived §§12–13 independently and replayed them with my own code, including
**direct ℤ⁴ frame counts on 433 periods** (141 with x, y both even and 98 with an odd 2-exponent of Q). Triage NULL and
STATUS delta "none" are correct. **Nothing here is CLAIMED.** There are no required fixes; the optional points below
concern scope and wording.

## Prior fixes (from R2a)
* **L1 is applied.** The §0 R2a label now cites GEOM_LATTICE Thms 1 and 3.
* **O1 is applied.** The column now reads "soluble pair orbits".
* **O2 is applied.** The p = 257 counterexample is stated: Q = 3, h = 223, 64 frames, e = 3. I checked all four numbers.
  The note says "both 2 and 3 need to be residues". The example only shows that 3 is needed; (2/p) = 1 is automatic for
  p ≡ 1 (8). This is harmless.
* **O3 is applied.** The note now says "(needed)" for the odd diagonal.
* **O4 is applied.** The out-of-scope `same pair` line is now explained, and that pair is treated in §12.

## Optional
* **P1 (the §14 II family is oriented).** The cut qg < X is justified at phase zero by the involution (g,R) ↔ (R,g) of
  4qRgU = R + g + pU. Away from phase zero, q ∤ X and there is no such involution. So the cut also removes interior II
  marks by fiat.
  * At 73 with q = 5, `second()` has 5 II marks, but only 1 is in the histogram.
  * The §14 histograms and the rank test therefore concern this oriented family.
  * Fix: say so, or test the uncut family as well.
* **P2 (the constant monomial).** The nonlinear test uses the 21 nonconstant monomials. A "cancelling" polynomial with a
  constant term would need the 22-column (affine) rank. I recomputed the six bits from my own independent mark
  enumeration and found affine rank 22 as well, with 26 inputs through 7057 in class 2 and through 5233 in class 3. So
  the conclusion also holds for affine quadratics. State this.
* **P3 (wording).** In §13 the hypothesis (q/p) = −1 is a selection, not an input to any identity. It is needed only for
  zero-phase Type I marks to exist: e = q·□ and Thm 3(b). In §14.1, "the hard ones" should be defined as the Mordell
  classes 𝔐: 2689 and 67369 are ≡ 169, 78241 is ≡ 121 mod 840.

## What I verified

**§12, by hand.**
* Every sorted Type I triple has x, y not both odd (parity of 4xyZ = xy + pZ(x+y)). It has Q | x+y, h = (4Z−1)/p ≡ 3 (4),
  and so appears at n = 0.
* The reflection reduction is unchanged.
* Second chart:
  * W ≡ u mod 2 forces g | x, and then g | y via H.
  * T = [A, −2X; −2X, H] with det T = D.
  * 2-adic structure: u·w₀ even forces β even. If H is even, then γ is even and α is odd (by primitivity), so H ≡ 2 (4)
    and v₂(D) = 1. This gives v₂(g) = v₂(S).
* d > 1: for ε = 0, as in §10; for ε = 1, (2/A) = 1 and (Q/A) = −1 since A ≡ 7 (8).
* For H even:
  * ν = diag(1,2,2)(u×w₀)/2 is integral, has third coordinate odd and norm D/2.
  * The glue generator 2w₀* has norm 2A/d, and the complement generator has norm 1/d. So the glue count up to sign is
    c_g.
  * The residue W₀ ≡ u + Xw₀ mod 2 forces X even; X odd gives no frame.
* For H odd, W₀ ≡ u mod 2.
* Norm formula: |W|²/p² = (H + 8a²)/D, with n = g·a.
* Zero lies in the class iff D | pH and D | 2pX, i.e. iff d | X.
* Each class occurs g/S times in b, an odd number.

**§12, replayed** (`/tmp/rj/r2b/indep_r2b.py 12`, my code). I counted R₄ directly in ℤ⁴: u, v with u·v = −p, and third
vector pW with W ∈ ℤ⁴ of norm h. This was done at **every integer** n ∈ [0, S(R−1)/2], not only multiples of S, with
p ∈ {73, 97, 193, 241, 313, 337, 409}, all x < y < 4p not both odd, p ∤ xy and Q ≤ 130. That gives 433 periods.

Asserted:
* zero frames at n ≢ 0 mod S;
* 192 | R₄;
* R₄ = 8 r₃(D) and the ES identity at n = 0;
* Σ_b R(Sb) ≡ Σ c_g, and R(0) ≡ Σ_{d|X} c_g (mod 2), with v₂(g) = v₂(S) and the X-even rule; c_g comes from a
  brute-force t-count.

All 433 pass. The author's `z90_joint_even.py` reproduces the quoted examples:
* (20,210), (20,220), (22,110) at 73, with g = 1, 4, 2 and D = 10, 5, 11;
* (50,1450) at 193, with odd b = 0, 25 and total parity 0;
* grids 28 + 31 = 59.

**§13, by hand.**
* Type I marks:
  * Q = g²D gives D = 4XY − pH, AH = 4X² + D and A(4gY−p) = p² + 4g²D.
  * The bound g ≤ (p+D+4)/4 is equivalent to p + D ≤ 4XY.
  * H is odd for D = q and H ≡ 2 (4) for D = 2q.
  * (D/A) = −1 gives (q/A) = −1, and then (−2A/q) = −(2/q) = 1 by reciprocity with A ≡ 3 (4).
  * The phase is unique up to sign, and is 0 iff q | X.
* Type II marks:
  * Q = pg²q, AH = 4X² + pq, A(4gV−1) = p + 4g²q, and g ≤ (p+1)(q+1)/4.
  * (q/A) = −1, and −2A is a square mod p and mod q.
  * Two gluing orbits.
  * W₀ = −(Hu + 2Xw₀)/q, |W|² = p(H + 8a²)/q.
  * At zero phase, q | X, V, giving (gqR, pgqU, pqRU) with g(4qRU−1) = R + pU.
  * y < z ⇔ g < R, and x < y always.
  * The p = 97, q = 5 example (25, 970, 4850) is an ES identity, with (3/97) = 1 and (5/97) = −1.

**§13, replayed.**
* **Completeness** (`indep_r2b.py 13`): I enumerated the marks by a different parametrisation, solving
  H = (4X² + D)/A and V = (X + gq)/A over (g, X) instead of using divisors of p² + 4g²D. The sets equal the author's
  `marks()`/`second()` output for D = q and 2q at (p,q) = (73,5), (97,5), (193,5), (241,11), (1249,11), (3361,11),
  (3361,13). Every zero-phase II mark with qg < X is an ES triple.
* **Type II orbit structure** (`indep_r2b.py jII`): for 18 II marks at p = 73, 97, 193 (q = 5) and 241 (q = 11) I
  enumerated J pairs with saturation index g and integral w/g. In each case there are exactly 32 pairs, i.e. 2 orbits.
  Every pair's integral W ≡ u mod 2 occurs exactly at the predicted folded phase (the same for both orbits), with the
  norm p(H+8a²)/q and products −p checked. So "divide by two" is the right normalisation.

**§14** (author's `z90_joint_marks.py`, 8.6 s).
* Histograms: 73 is I (1,0,5), II (0,0,1); 97 is (2,2,2) and (1,0,0); 193 is (1,2,4), (1,0,1), with I′ (1,1,0).
* At 1249 and 3361 with q = 11: same residue 6, I and II totals 17 and 4. The 1249 mark (341,2,242,440) checks:
  4XY = pH + D.
* 3361 ≡ 1 mod 840, with histograms (0,4,5,3,4,1), (0,0,0,0,1,0), (0,0,0,1,2,1). 11 is its least nonresidue, and q = 13
  pays.
* The rank claims hold: 21 at 5113 with 25 rows in class 3, and 21 at 7057 with 26 rows in class 2. Separately confirmed
  with my own bits; see P2 for the affine version.

**§14.1.**
* Proof of the Type I enumeration:
  * Q = xy/Z, so Q | px², hence Q | x².
  * k | Mr+1, since k is coprime to x and Q.
  * Converse: h ≡ −1 (M) from p ≡ 1 (M).
  * Q = ed² and e = gcd(x,y)²/Q.
  * The p-multiple is the largest denominator.
  * Doubling M = 8 gives level 2e with the same odd part.
* `z90_joint_boundary.c` (7 s) reproduces the census:
  * 1181 primes;
  * M = 4 zeros 0 / 8 / 8 by column, the eight being exactly 73, 193, 1489, 2689, 3433, 4801, 67369, 78241;
  * M = 8 zeros 1 / 12 / 80 / 80, with 241 the prime that has no triple.
* Independent check (`/tmp/rj/r2b/bnd.py`): brute-force exact-fraction enumeration of all sorted Type I triples for every
  p ≡ 1 (24) prime below 1000, at M = 4 and 8. Parity was taken **directly from 8·r₃(D)** of the (doubled) Gram, not
  from the e-criterion. Triple counts and odd/odd-with-Q-odd counts equal every C line printed for these p (17 lines).

## Per-item verdicts

| item | verdict |
|---|---|
| §12 dyadic extension, ε = 1 / X-even rule, boundary d \| X | PROVED (elementary + §10 inputs); direct-ℤ⁴ replay on 433 periods |
| §13 Type I/II mark equations, reciprocity, orbit counts, phases, zero-phase triples | PROVED; completeness and J-orbit replays |
| §13 "divide by two" normalisation | correct and necessary (2 orbits with the same phase) |
| §14 cancellation counterexample (193) and the quadratic rank test | EVIDENCE, reproduced; scoped to the oriented II family (P1) |
| §14.1 Type I enumeration and census | PROVED (enumeration) / EVIDENCE (census), reproduced and cross-checked below 1000 |

Triage NULL is confirmed. "Dyadic saturation recovers all Type I boundary parity" is right in the precise sense that
every sorted Type I triple at p ≡ 1 (24) is the n = 0 term of exactly one (x,y) period, with parity Σ_{d|X} c_g. Nothing
forces it to be nonzero. **No CLAIMED ES statement.**

## Not checked

* `GEOM_LATTICE.md` §§7, 12 (the II₁/I₁₁ comparison) and the F-screen remarks beyond what the scripts exercise.
* §12 periods with Q > 130; marks at q > 13; the census beyond 10⁵ (it is single-engine C, cross-checked only below
  1000).
* The "Remaining question" proposal (summing over q before folding).
