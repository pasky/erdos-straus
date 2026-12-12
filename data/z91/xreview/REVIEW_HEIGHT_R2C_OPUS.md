# Hostile cross-lab review: z91 HEIGHT R2c (§§14–16) (Opus)

**Assigned:** `e93e830f0..206aa7bde`, reviewed via `git diff`/`git show` of that exact range. It contains two commits:
* `fb933736c`: R2b fixes;
* `206aa7bde`: new §§14–16, `scripts/z91_height_lock.py` and `data/z91/height/lock.txt`.

**Overall verdict.** Every claim in §§14–16 is **correct as scoped**:
* the positive-carry exclusion, both pivots, and the cumulative bound;
* the inverse-level test;
* the Schinzel-H construction, with its admissibility and exact scopes;
* the finite control.

There is one **required (typo)** fix. The displayed carry identity in §15 omits a factor a. The bounds stated after it are
already those of the correct identity, so no conclusion changes.

No ES claim is made, and none is implied. Triage NULL / STATUS delta none is appropriate.

## 1. Previous fixes (`fb933736c`)
* The ℓ-regime caveat is now in §0 R2b ("neither known for a hypothetical failure"). Mertens and Bertrand are added to
  the label.
* "unreviewed" was dropped from §13. The Review line cites the R2b review.
* All R2b recommendations are applied. The optional remark on the astronomical constants is not applied, which is fine.

## 2. §14 positive carry exclusion (PROVED, elementary): correct
The setup is A p = aZ+N with t=bZ≡3 (4), (p,t)=1, S=a+bA, and 4AX = SZ+N. I re-derived both pivots.

### 2.1 X pivot (completion after 1/X)
* **Opposite divisors of X only.** Write X=huv with u+v=ct. Then hu ≤ 2X/t ≤ S/(Ab) for Z>N.
  * From 4hu(ct−u)=p+t: p=(4huc−1)t−4hu².
  * Substituting into Ap=aZ+N gives N+4Ahu² = Z(A(4huc−1)b−a). Since the left side is positive, Z ≤ N+4S²/(Ab²).
* **A p-ratio.** Orient p·u/v≡−1, D=Xu/v, D′=Xv/u.
  * 4X≡p (t) gives 4D≡−1. Reducing (4D)(4A²D′)=(SZ+N)² mod Z gives 4A²D′=kZ−N².
  * Expanding: (jbk−S²)Z = jbN²+k+2SN, with a positive right side.
  * For Z>2N² we get jbk/4 ≤ (S+½)² ≤ 2.25S², so jbk ≤ 9S² and Z ≤ 20S²N².

### 2.2 Static pivot (completion after 1/(pC))
* **Setup.** 4/p−1/(pC)=t/(pC). Divisors of C alone cannot pay, since C+1<t.
* **The congruences.** 4D≡−p (t) gives 4AD≡−Ap≡−N (mod Z).
  * The note does not derive 4ND′=kZ−A. It holds without inverting N: 16DD′≡1 gives 4pD′≡−1, and N≡Ap (Z) then gives
    4ND′≡−A.
  * So gcd(N,Z)>1 causes no gap. Optional: add this line.
* **Bound.** The expansion (jk−ANb²)Z = jA+kN+2ANb is correct. For Z>2(A+N), jk ≤ 8ANb², and the bound follows.

### 2.3 Forced direction (rel. Burgess)
* **Z.** Z=p−2ℓ≡3 (4) and χ(Z)=χ(−2ℓ)=−1. Y=X_Z=(p−ℓ)/2<Z with χ(Y)=−1.
* **Charge.** a₄≡p/Z≡3 (mod 4), so a₄=3>p/Z.
* **Bounds.** With (A,a,N)=(1,1,2ℓ) the bounds are O(b²ℓ²). They are o(p) for b≤ℓ^B when ℓ^{2B+2}=o(p), which Burgess
  supplies for B=2. Correct.

### 2.4 Cumulative bound
* **Update.** (A,a,N) → (a+b_iA, d_i a, b_iN), with all entries positive. Then max(A,a) and N/(2ℓ) are ≤ H.
* **Size.** aZ = Ap−N ≥ p−2ℓH gives Z ≥ p/(2H).
* **Bounds.** The two bounds are ≤80(1+b)²ℓ²H⁴ and ≤120ℓ²b²H³ respectively, which gives p ≤ 240(1+b)²ℓ²H⁵. Correct.
* **Requirement.** It does require keeping the whole discarded cofactor in d_i, as the note states.

### 2.5 Brute-force replay
* **Sample.** 25 000 random (p,A,a,N,Z,b) with p<6000 prime ≡1 (4), A≤3, a≤5, N<40, b≤11.
* **Method.** Full ratio boxes via GNU `factor`.
* **Result.** 102 X-hits and 83 static hits, **0 violations**. The maximum Z/bound was 0.005 (X) and 0.029 (static).

## 3. §15 inverse test (PROVED, elementary): correct, one typo
* **Identities**, all checked: s≡3 (4), Ns+1=jZ, 1≤j≤4N, B(s)=ZG, 4NG=jp−a, 4G≡j (mod s), s≈jp/(aN), G/s=O_a(1).
* **Type I at s.**
  * After cancelling the gcd, the cases are uvw=G (Z∤uv) or (Zu,v) with uvw=G.
  * The derived divisibilities are s | j+4v²w, s | j(1+4v²w) and s | j²+4u²w. Each quantity is positive and O_a(N²)=o(s).
  * All three were re-derived from 4uvw≡j and jZ≡1 (mod s).
* **Required (typo, R2c-1).** The carry is written "jp=Ns+(a+jN)". Correct is **jp = aN·s + (a+jN)**, from
  jp = jaZ+jN = a(Ns+1)+jN. The displayed form is false whenever a≠1, which includes §16's (a,N)=(6,ℓ).
  * Numeric check: p=99961, Y=16657, s=19287, j=22: 22p = 6·19·s + 6 + 22·19 = 2199142, while Ns+a+jN = 366877.
  * Replay: of 3471 instances, the displayed identity fails in 2222 (exactly the a≠1 cases); the corrected one holds in all.
  * Effect: none. The stated bounds O_a(N²j²N²) (X) and O_a(j³N²) (C) are those of the correct carry,
    (A,a′,Z′,N′)=(j, aN, s, a+jN). They are o(s) under N⁶=o(p), using j≤4N.
* **(s,p)=1.** p | s would force p | a+jN ≤ a+8ℓ², which is impossible.
* **Replay at larger p.** 468 inverse levels, with p≡1 (24) in [10⁶,2·10⁶], a∈{1,6}, N<20 and Z prime. No hit in any of
  the three pivots.

## 4. §16 Schinzel-H construction (CONDITIONAL): correct, admissibility verified

### 4.1 Linear part (Dickson suffices)
* **ℓ.** ℓ≡3 (8) and ℓ≡7 (9) give ℓ≡19 (24), so Y=(p−ℓ)/6 is integral.
* **Residues of Z and Y.**
  * Z≡11 (12), so Z≡3 (4) and a₁₂=11.
  * At 2: Y≡1 (4), computed as ((p−ℓ)/2≡3)·3⁻¹.
  * At 3: Y≡2 and Z≡2 (mod 3), from p≡1 and ℓ≡7 (mod 9). Both are units.
  * At q≥5 dividing M₀: ℓ≡2 makes Z≡−3 and p−ℓ≡−1 units.
  * At the other q<ℓ (all ≥11): a nonzero square avoiding ℓ and 2ℓ exists because (q−1)/2>2.
  * At ℓ: all three forms are ≡p≢0.
* **Least nonresidue is exactly ℓ.** We have (q/p)=(p/q)=1 for every q<ℓ, and (ℓ/p)=−1.
* **Signs.** χ(Z)=χ(−2ℓ)=−1 and χ(Y)=χ(−ℓ)/χ(6)=−1.
* **X and static prices.** They follow from §14 with (a,N)=(1,2ℓ) and (6,ℓ). The bounds O(L²ℓ²)=o(p) hold for fixed
  ℓ and L as p→∞.

### 4.2 B(t) quadratics
* **Formula.** B(t)=(bp²−bNp+a)/(4a) at t=b(p−N)/a.
* **Irreducibility.** The discriminant b²N²−4ab lies strictly between (bN−1)² and (bN)² ⇔ 2bN−1>4ab. This holds for
  N=2ℓ (a=1), and for N=ℓ (a=6) once ℓ>13. So each B(t) is irreducible in p, hence also in the progression parameter.

### 4.3 Admissibility
* **Listed primes.** The listed primes include every prime ≤ℓ, since the progression modulus contains them all. At each
  one, p is chosen in an open q-adic set inside the prescribed class, avoiding the finitely many q-adic roots of the
  quadratics. Their valuations are then frozen, the content D is divided out, and all forms become units.
* **Unlisted primes.** An unlisted q exceeds the total degree and does not divide the leading coefficients, so the
  polynomial product has fewer than q roots mod q. If q | b, the quadratic reduces to the constant a≢0, since q∤6.
* **Count.** The family is a fixed finite set of polynomials (L fixed after ℓ), so this is standard Schinzel H with no
  uniformity.

### 4.4 The miss and the scope
* **Miss.** Write B(t)=DQ with Q prime > D. Coprime opposite divisors either both divide D, so u+v ≤ D+1 < t, or have
  the form (Qu,v) with uv|D. Then 4DQ≡1 gives t | 1+4(D/u)v ≤ 1+4D² < t. Contradiction. Correct.
* **Scope.**
  * The "hard class" here is the Mordell class 1 mod 840, not an ES failure.
  * "Without the B(t) tests one needs only Dickson" is correct.
  * The §13 step d=12, b=1 is legal: 12 | p+Z, the quotient Y is prime and negative, and a₁₂=11>p/Z.

## 5. Finite control
* **Exact replay.** `z91_height_lock.py` reproduces `lock.txt` byte-identically in 0.4 s.
* **Independent replay.**
  * Method: GNU `factor` and my own ratio-box closure mod t for all three pivots (pX, pC, B).
  * Result: no hit at the 181 eligible multiples (91 for Z, 90 for Y, b≤361=ℓ²), and none at the inverse levels
    276103 and 19287.
* **Setup check.** The script verifies least nonresidue 19, primality, and the signs of Z and Y.
* **Scope.** Labelled EVIDENCE, one engine, which is correct. This review adds a second engine.

## 6. Exact scopes and uses of failure
* **No use of ES failure.** §§14–16 are pointwise statements at arbitrary or constructed primes. They show that
  failure to pay these particular charges is compatible with a strict downward prime step, so it cannot by itself enforce
  the §13 lock.
* **§16 Scope paragraph.** It correctly limits the claim: no closure-wide miss, no ES, and other levels would be needed.
* **§0 R2c labels.** "PROVED (carry, inverse, rel. Burgess where used); CONDITIONAL on Schinzel H; EVIDENCE" is correct.
  Dirichlet, used for ℓ, could be added (optional).

## 7. Fixes
* **Required.** R2c-1, typo in §15: replace "jp=Ns+(a+jN)" by "jp=aN·s+(a+jN)".
* **Optional.**
  * Add the one-line derivation of 4ND′≡−A (§2.2 above).
  * Add Dirichlet to the §0 R2c label.

## 8. Coverage and what was not checked
* **Replays.** All runs were under 2 s with `ulimit -v` ≤ 3 GB:
  * the exact script replay;
  * the independent three-pivot replay at 99961;
  * the 25 000-case carry brute force;
  * the 3471-case inverse identities;
  * the 468-case inverse-level misses.
* **Not checked.**
  * Schinzel/Dickson conclusions were checked as admissibility arguments only, not numerically.
  * The relation to z89 OBSTRUCT §6 was checked only to the extent of confirming it concerns linked levels.
  * The z86 WILD §4 comparison was not checked.
  * No literature search and no Lean.
