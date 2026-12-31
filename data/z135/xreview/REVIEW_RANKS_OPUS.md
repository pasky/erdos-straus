# Hostile cross-lab review — `notes/z135/RANKS.md` at `e78068b10` (Opus 5.5 on Astra work)

**Verdict: ACCEPT-WITH-FIXES.** No mathematical error found in §§0–5. All the fixes below are about scope and wording.
Triage BARRIER-SCOPED is right. Label PROVED (elementary) is right for §§1, 3, 4 and 5. Nothing here is a CLAIMED ES proof.

Object: the diff `f5a0ead89..e78068b10`. It touches only `notes/z135/RANKS.md` (137 lines, two commits `810def63b`,
`e78068b10`). There are no lane scripts or data, so the only things to replay were the note's hand example and my own
spot checks.

## 1. Coverage (exact)

Checked by hand, line by line:
* **Exit paragraph.** The even-sublist ±1 construction, including the positive case: one exponent is changed from −1 to
  +1 and the result is divided by M, with cost dividing `B(M)∏B(r_i)`. Also checked that "no paying pair ⇒ a dependence
  needs ≥4 roots", using affine dependence over F₂ in `H/⟨−1⟩`.
* **§1 packing (2).**
  * The pair bound `b_i+b_j+|x_i−x_j| ≥ L`: each term is `≤ exp(…)`, and their difference is a nonzero multiple of R.
  * The 0–i bound through the positive cross-sum. This is the source of `R/2`.
  * `|x_i| ≤ b_i` gives containment in `[−L/2,L/2]`. The interval-length sum gives both inequalities.
  * Corollaries:
    * S is impossible for R≥3, with both placements of the p-letter checked; p∥Z since R+1<p and R+1≠p by parity.
    * X: `R≪p^{2/3}` with the p-letter, `≪√p` without it.
    * Y: `R≤p`.
* **§2.**
  * Spacing count `O(1+UV/R)`.
  * Power-congruence root count at odd R, and the adjugate step for two variables.
  * Divisor-moment lemma:
    * greedy blocks ⇒ τ(n) ≪ Σ_{d|n, d≤Y} τ(d)^K;
    * one active variable gives `C₁^{ω(d)}/d`;
    * Mertens, for any fixed moment.
  * The cleared value has the same eligible divisors as num±den of the reduced fraction, because eligible R are coprime
    to the variables. I checked this for the §5 words, where the layers are not coprime.
* **§3 Theorem X.**
  * 27 layer variables, built from individual divisibility only; p ∤ N.
  * p→4N, with exponents ≤6 and constant ≤4³.
  * Independence of t₁,t₂. The primitive generator argument is sound: `(a−b)/2` is integral because v(w) is primitive,
    and a cyclic group has one involution.
  * `B(t₁) ≥ R−1` with 162/500 < 1.
  * Elimination monomial F ≢1 as a rational. The R-count is log-power on average, with a y-saving `T^{1/500−ε}`.
  * Box product ≪ P, so the data determine p.
  * The tail sum over dyads holds uniformly in T.
* **§4 Theorem Y**, all three cases, with the deltas worked out:
  * case 1: δ=1/8, from (2) with the smallest of four truncated factors omitted, `(3/2)(3/4)=9/8`;
  * case 2: δ≈1/500. Checked: `B(h₂) ≥ R`, 108 < 500, the M-spacing saving T from `B(M) ≥ R/2`, the VEER path inclusion
    `M>r₁², R|M+r₁² ⇒ M>R/2`, and `lcm|D=N/M`;
  * case 3: δ≈1/3000. Checked:
    * the saturation argument (2-generated abelian ⇒ ≤4 involutions, against `⟨−1,σ₂,σ₃⟩` of order 8);
    * the 0000-pattern subcase via `4Z≡1`;
    * the exponent bounds 18 and 1458 < 1500;
    * independence of the y,z columns, from the nonzero z-exponent of `t₁^{a₂}/t₂^{a₁}`;
    * the cross-product monomial;
    * `T ≤ P^{1/81}` ⇒ max variable ≥ T.
* **§5.**
  * Bullet 1, independent case: 25 digit variables plus 2^j. Checked that every `|ν_q(t)|≤2e_q` splits into e_q digits
    in [−2,2].
  * Bullet 1, dependent case: `a,b ≡ h/2 (mod h)` ⇒ max exponent ≥3 ⇒ every odd prime of t lies in S, and 2 has
    valuation ≤4 otherwise. Then `R−1 ≤ 16S²`, squarefull tail `P T^{−1/4}`, and the double Cauchy with `#words ≤ 5τ⁵`,
    `τ(N) ≤ ∏τ(y_i)` and the fourth moment from §2, giving `P T^{−1/8}`.
  * Bullet 2. Checked:
    * t=r²/M has `B(t)|N²`;
    * `r'=M/r` with ratio ≡−1;
    * two integral roots ⇒ r²,r'²|N ⇒ S ≥ R/2;
    * joint cost ⇒ every prime appears twice ⇒ `S ≥ B(r/r') ≥ R−1`;
    * each such p is counted in W(N) of the deleted sparse set.
  * Bullet 3. Checked:
    * the bijection `w=(Ry−pN)/(pN)`, using `(c,R)=1` from `c|pN`;
    * the type identification (p-free w gives II, p-letter gives I);
    * the substitutions `a/b`, `4ca²`;
    * injectivity, since `4ca² ≥ 4 > 1`;
    * both types ⇒ `{a',b'}={4ca²,1}` ⇒ a=1, m=4c;
    * the converse.

Replayed (scratch `mktemp -d`, uv, `ulimit -v 1e6`, one process, under 45 s each):
* **Example p=601, R=55, N=164.**
  * p≡1 (8), R≡3 (4).
  * t-box `2^i41^j, |i|≤6, |j|≤2` has exactly the hits `±(2,1)`, i.e. t=164 up to inversion.
  * The two completions are exact: `4/601 = 1/164+1/1803+1/295692` (Type II, p | both) and
    `1/164+1/1804+1/271051` (Type I).
* **Packing (2).** 240 random instances (R≡3 mod 4 below 400, M=a/b with a,b ≤ 40, roots u/v with u,v<70, subsets of size
  ≤5). Both inequalities hold: 0 violations.
* **Completions at the direct slot.** All 6,302 levels (p≡1 (8) prime < 1200, R≡3 (4) with R<p), by exhaustive y-search:
  * "(3) ⇒ both types" (the unconditional direction) had 0 failures.
  * 140 levels have both types **without** (3) (largest R=103).
  * 89 levels have more than one completion of a type (largest R=63).

  This is allowed, since §5 is asymptotic. But it shows the "iff" and the uniqueness are false pointwise at moderate R
  (see Fix 3).

Not checked:
* Priority or literature (e.g. Elsholtz–Tao-type solution counts; whether §5-type per-level rigidity is known).
* No Lean.
* No numeric test of Theorems X/Y themselves. With δ=1/500 or 1/3000 they have no content at any computable scale.
* The VEER §6 output rule and payment interface are taken as reviewed in `REVIEW_VEER_OPUS.md`, not re-audited.
* The F1–F4 screens were not replayed. They are vacuous here, since all results are upper bounds.
* I did not separately audit the claim that a "fixed Mordell class" is ≫ P/log P, beyond PNT in APs, which is standard.

## 2. Substance: stress points and outcome

1. **Independence in §3 relies on rational multiplicative dependence plus a cyclic image.** The weak spot would have been
   the case `ṙ₁=ṙ₂` or t₁=t₂ as rationals. That case forces ratio ≡1 and so contradicts mixedness. Sound.
2. **p→4N changes reducedness.** It is harmless: only Laurent monomials and upper bounds on B are used, and `B(t₁)≥R−1`
   holds for the reduced form, which is bounded by the monomial height. Sound.
3. **§2 lemma with non-coprime layer variables** (the same prime appears in several y_e). The cleared value can carry the
   common factor g, but g consists of primes of the variables, which are not eligible. Sound. The note says "coprime to
   the variables", which covers this, but deserves a clause (Fix 5).
4. **§5 dependent case at the prime 2.** An odd prime with |ν|≥3 forces e≥2. The prime 2 with the 2^{±2} allowance has
   |ν₂| ≤ 4 when e₂ ≤ 1, so the factor 16. Sound.
5. **§5 bullet-3 "only if"** goes entirely through bullet 1, i.e. it holds off the exceptional set. Sound as stated
   ("except at … primes … hold simultaneously"). The census confirms that it is not pointwise.
6. **Uniformity of tails.** Every dyadic bound has constants independent of T and only polylog box counts (≤81
   variables). Summing over T ≥ (log P)^C works for C ≳ (A+B)/δ. Sound, but ineffective: C is of order 500·(A+B) on X
   and 3000·(A+B) in Y case 3.
7. **Static S.** This is a pointwise, prime-free statement: no four-root list under (1) exists at S for any R≥3. Pairs
   and triples are not excluded there. Correctly stated as a pointwise restriction. The only thing to make explicit is
   that it concerns lists of four or more (Fix 4).
8. **Interpretation.** "Excludes … genuinely mixed VEER dependence … at most primes". Correct for VEER §6 X-lists,
   because any ℛ-list containing a mixed pair supplies two roots each with `B(r)|Z`, and Theorem X needs nothing more.
   It does not touch dependences whose roots are pairwise ±1. The note says so.

## 3. Required fixes (by location)

1. **§0 Result**, first sentence. Make "rare at large R" precise and flag it as ineffective: "for each B there is C with:
   the primes `p∈(P,2P]` admitting such a pair at **some** `R≥(log P)^C` number `≪_B P/(log P)^B`. The saving is
   `T^{1/500−ε}`, so this is ineffective at any computable scale."
2. **§4 Theorem Y**, statement. "The same dyadic and tail bounds" should give the exponents per case
   (δ=1/8−ε, ≈1/500, ≈1/3000) and say that the case-3 tail is only over `(log P)^C ≤ R ≤ P^{1/81}`.
3. **§5 third bullet / (3).** State that "(3) ⇒ both types" is unconditional for every p and R, while "both ⇒ (3)" and
   "at most one per type" hold only off the exceptional set. Add the observation that at p<1200 there are 140 levels with
   both types without (3), up to R=103, and 89 levels with a repeated type, up to R=63. Without that, the iff reads as an
   identity.
4. **§1 S corollary.** Say explicitly: "no list of ≥4 distinct roots under (1) at S, for every prime p and R≥3; pairs and
   triples are not excluded." The §0 wording "applies pointwise, including at the static face S" should point to this.
5. **§2 second bullet.** Add one clause: when the variables share primes (layers of one prime with different digits),
   the cleared value and num±den of the reduced fraction have the same eligible divisors.
6. **§0 Review / Label.** Update Review to this file. Add "no priority check (cf. Elsholtz–Tao solution counts)". Keep
   PROVED, but tag §§3–5 as asymptotic with implicit constants.

Optional: §3 "Some variable y occurring in t₁" could state the constant-factor bound (≤4³) to make the 162/500 step fully
explicit.

## 4. Triage and STATUS

Triage: **BARRIER-SCOPED** agreed. It belongs as one FRONTIER §6 line, merged with the VEER supply line, along these
lines: "large-R VEER inputs: a mixed pair (X; Y lists/paths) and repeated completions at one direct level occur only at
`≪P/(log P)^B` primes; equal or opposite orientations, small R and single-root payment remain open." STATUS delta: none.
The §5 per-level rigidity is a scoped distribution statement, not a STATUS item.
