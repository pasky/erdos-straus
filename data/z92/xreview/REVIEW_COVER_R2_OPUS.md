# REVIEW_COVER_R2_OPUS — cross-lab hostile review of z92 COVER R2a (Astra)

Reviewer: Claude Opus (cross-lab).

**Assigned diff:** exactly `f773be0b7..6a11691a4`, a single commit `6a11691a4`. It changes `notes/z92/COVER.md` (§0 and a new §8) and adds `scripts/z92_cover_lorentz.py` and `scripts/z92_cover_inverse.py`.

**Constraints observed:** I did not review uncommitted changes. I spawned no descendants, made no merges, and made no edits outside this report.

**Earlier reports:** `REVIEW_COVER_OPUS.md`, `REVIEW_COVER_R1B_OPUS.md` and `REVIEW_COVER_R1C_OPUS.md`.

## Overall verdict: ACCEPT WITH ONE MINOR FIX

* Every §8 identity is correct, and I checked each one symbolically for general p. This covers the Lorentz projection, the ellipse, the X_i formula, the diameter exclusions and the U=0 descent.
* The floor-interchange remark is correct.
* Both scripts replay exactly.
* The 2521 inverse test, and the tests at 73, 97 and 409, are exhaustive over rational directions. I confirmed this with an independent second engine that uses a different elimination variable and includes positive controls.
* **The one required fix:** the §0 Review field does not record the R1c review.
* **Optional:** a wording slip about the U variable in the inverse script's description.
* No CLAIMED item. Nothing here bears on ES beyond this single construction.

## 1. Floor interchange (first paragraph of §8)

This is correct.

* **Terms with g > 1.** At the actual assignment, D − C restricted to the g-term counts multiples of g among the endpoints j ∈ {1, p}. An odd g > 1 dividing s cannot divide either endpoint, because g ≤ s ≤ X < p. So the two floor terms are equal.
* **The term g = 1.** Here D − C equals [k | s+b] + [k | s+pb]. This is the floor difference plus the lower-endpoint correction, as in §7.
* **Summing over k.** The sum over levels becomes a sum over divisors k of s+b, or of s+pb, with k ≡ −p (mod 4sb). Here sb | X is equivalent to that congruence, and d = (p+k)/(4sb).
* **Range caveat.** "Subject to the original range" correctly flags that j=p records with k > p exist, since X can reach 2p/3 or beyond. The 3 ≤ k < p sum does not capture them.
* The note's own conclusion stands: this is the old two-chart count, and it contains no estimate.

## 2. Lorentz projection (PROVED identities; verified symbolically in SymPy for general p)

I verified each of the following.

* **Integrality** for p ≡ 1 (mod 24):
  * x ≡ 1 (mod 3), so 3 | px + 2;
  * x and y are odd, so 2 | pxy − 1.
* **The greedy identity** 4xyz − p(xy+yz+zx) = −1.
* **The leading minors** of A = 4·diag(x,y,z) − p·11ᵀ are 3, 8 and −16, so A has signature (2,1).
* **The ellipse.** 3Δ = 6c² − U² − 2V² holds identically. Moreover u₁ = U exactly. Positivity of a and b inside the ellipse is checked in the scripts.
* **B is positive semidefinite of rank 2.** Bh = 0, and B agrees with A on the A-orthogonal complement of h.
* **Off-diagonal entries.** These are −F_k/Δ. Scaling with λ_iλ_j = pΔ/F_k makes all off-diagonal entries equal to −p, which requires every F > 0.
* **The X_i are positive.** This follows from the positive kernel.
* **The principal minors** of B equal 16h_k²/Δ, checked for all three k.
* **The formula X_i = 4pΔh_jh_k/(F_jF_k)**, together with Σ1/X_i = 4/p.
  * Scale invariance holds: X is homogeneous of degree 0 in h.
  * The identity Σ1/X_i = 4/p is a rational-function identity, valid whatever the signs of the F. This is relevant to §5 below.

**Where to search (PROVED).**
* **x, y, z are units mod p:** x < p, y ≡ 2/3 and z ≡ −1/2 (mod p).
* **The case where every h coordinate is a unit mod p:**
  * every F_i is then a unit mod p;
  * so p divides every X_i;
  * then 4 would be a sum of three unit fractions, which is impossible.
* **The case p | c only:**
  * F₁ and F₂ are ≡ 0 (mod p);
  * so integrality of X₃ needs p | Δ, which is U² + 2V² ≡ 0 (mod p).
* **Translating to the ellipse coordinates:** 3a ≡ U, 2b ≡ V and c = C mod p, so p | UVC.
* **Small C:** when C ≤ p/√6 we have |U|, |V| < p, so only the diameters U = 0 and V = 0 remain.

**The V=0 diameter (verified).**
* X₁ = x(1 − w²/6)/(1 + w/p).
* Completing the square, w²/6 + w/p ≥ −3/(2p²). The bound X₁ < x + 1 follows. X₁ > p/4 gives X₁ ≥ x, so w ∈ {0, −6/p}.
* The centre gives (x, y, z+½).
* w = −6/p gives X₂ = y − 4/p².

**The U=0 diameter (verified).**
* L = 2 and R = (M² − 3)/2.
* Q = 4Δ = Rn² − 2Mnr + 2r².
* α = 3nr/(pQ), and the X₂ and X₃ relations hold.
* **Why Q | 3.** X₁ integral makes α an integer. The X₂ and X₃ equations then give Q | 3n² and Q | 3r², so Q | 3 by coprimality of n and r. I re-derived this; the note's "by coprimality" is correct once both equations are used.
* **Excluding Q = 1.** 2Q = (2r − Mn)² − 3n² is verified, and Q = 1 is excluded mod 3.
* **The case Q = 3.**
  * On both branches of Q = 3, D = 4X₁X₂ − p(X₁+X₂) = 2 + n², verified symbolically.
  * Then (4X₁−p)(4X₂−p) = p² + 12v².
  * Every prime factor q of this product is ≡ 1 (mod 3): if q = p, then p ≡ 1 (mod 3); otherwise −3 is a square mod q. This forces X₁ ≡ X₂ ≡ 2 (mod 3).
  * That contradicts DX₃ = pX₁X₂, because the left side is ≡ 0 and the right side ≡ 1 (mod 3). ✓

## 3. Scripts

### `z92_cover_lorentz.py` (1.05 s, 36 MB)

The sieve implements the three branches at C = p:
* p | U, with V a unit mod p for primitivity;
* p | V;
* U ≡ ±√−2·V.

The bounds are strict: U² ≤ 6p² − 1 and 2V² ≤ 6p² − U² − 1. The first V of each residue class is computed correctly. The scaled h equals 6·(a, b, c). The assertion D = 12(6C² − U² − 2V²) is consistent with the ellipse identity.

Replay output: every count matches the note.
* 409: 21764 directions, 1895 with F > 0, 2 with exactly one integral coordinate.
* 3361: 179164, 12534, 2.
* No direction gave more than one integral coordinate, at any of the nine primes.

### `z92_cover_inverse.py` (2.4 s, SymPy 1.14.0)

**Triple enumeration.** It enumerates the sorted ES triples with smallest denominator r in (p/4, 3p/4] and s in (pr/k, 2pr/k], k = 4r − p. Then t is forced, and the script takes all permutations.

**Lift equations.**
* X_i/X₃ = h₃F_i/(h_iF₃) is necessary.
* It is also sufficient for an admissible lift (F > 0). The construction always gives Σ1/X = 4/p, so matching ratios forces matching values.

**Parametrisation.** c = 6, b = 3(V + px) and a = 2U + p(b+6). This is a bijection from ℚ² onto all rational directions with c > 0, so no admissible point is lost.
* **Wording slip (optional fix).** The note says U and V "now denote the ellipse coordinates divided by c". That is true for V. U is sheared: U_script = U_ellipse/c − p(V + px + 2). The engine recovered my control lines with exactly this shift. Exhaustiveness is unaffected.

**Exceptional resultant roots.**
* R ≢ 0 is asserted.
* Every finite common root (w, v) has R(w) = 0.
* Spurious w are harmless: R(w) can vanish because both leading coefficients in V vanish, giving roots at infinity. Such w are filtered by the exact check of both equations.
* If g(w, ·) ≡ 0, the script uses the roots of j(w, ·). It is asserted that both never vanish identically.
* `ground_roots` returns rational roots of non-monic linear factors. I checked: 6x² − 5x + 1 gives {1/2, 1/3}, and x/3 − 2/7 gives {6/7}.

**Positivity.** The script checks a, b, Δ and F₁, F₂, F₃ > 0, with c = 6 > 0. This is the complete admissibility condition.

Replay: 42, 48, 90 and 54 ordered triples at 73, 97, 409 and 2521, and 0 lifts each.

## 4. Independent second engine for the inverse test (`/tmp/r2_inv.py`, each prime < 1.1 s)

**Method.**
* **Triples.** I enumerated them differently, through divisors d of (pr)² with (ks − pr)(kt − pr) = (pr)².
* **Elimination.** I parametrised h = (a, b, 1) directly, with no U/V coordinates. The equations are F₁h₂X₂ = F₂h₁X₁ and F₁h₃X₃ = F₃h₁X₁. I eliminated a rather than V.
* **Rational roots.** I took the rational b from linear factors of the resultant over ℤ. For each b, I took a from linear factors of gcd(E₁(b), E₂(b)).
* **Common factor.** I checked that E₁ and E₂ have no common factor.
* **Positive controls.** For each p I took 3 random rational directions inside the ellipse with F > 0 and computed their rational targets X. The solver had to recover h exactly.

**Results.**

| p | ordered triples | admissible rational preimages | controls recovered |
|---:|---:|---:|---:|
| 73 | 42 | 0 | 3/3 |
| 97 | 48 | 0 | 3/3 |
| 409 | 90 | 0 | 3/3 |
| 2521 | 54 | 0 | 3/3 |

**Note engine on the same controls.** I also ran 3 controls through the note's engine at 2521. It recovered all 3.

**Additional scope check.** Because Σ1/X = 4/p holds for any signs of F, a direction with a, b, Δ > 0 and **all three F negative** would give a formal positive triple outside the geometric construction. My engine searched for these as well and found **none** at any of the four primes.

## 5. Labels, scope and earlier fixes

**Labels.**
* PROVED (§8 identities, the p | UVC criterion and the two diameter exclusions): correct.
* EVIDENCE for the modular sieve and the inverse test: conservative. The inverse test at 73, 97, 409 and 2521 now has an exact second engine with positive controls, and could be labelled CERTIFIED, citing this review. The modular sieve has a single engine plus this replay.

**Scope.**
* The note correctly restricts its claims to:
  * this greedy H = −1 starting frame;
  * rational directions;
  * the tested primes.
* It correctly makes no claim about:
  * irrational directions;
  * other starting lattices.
* "Decisive" refers only to the proposed construction, not to ES. That wording is acceptable.

**Priority.** The Gram matrix 4·diag(x,y,z) − p·11ᵀ and the singular-frame criterion appear in `notes/z90/JOINT.md` §7, which the note cites. `notes/z84/EGYPT_DESCENT.md` exists. The indefinite near-miss with a rank-one projection appears to be new in the repository. I did a grep check only, not a literature check.

**Earlier fixes.**
* All R1a and R1b required fixes remain in place.
* R1c had no required fixes; its optional suggestions are not applied, which is fine.
* **Required fix (minor):** the §0 Review field still reads "§§6–8 none". It should cite `data/z92/xreview/REVIEW_COVER_R1C_OPUS.md` (ACCEPT) for §§6–7 at `f773be0b7`, and this report for §8 at `6a11691a4`.

## 6. Fixes

**Required:**
1. Update the §0 Review field as above.

**Optional:**
* Correct the description of U in the inverse paragraph: it is a sheared ellipse coordinate.
* Note that all-negative-F formal lifts are also absent at the four primes.
* Add a positive control to `z92_cover_inverse.py`.
* Upgrade the inverse-test row to CERTIFIED.

**Promotion.** Unchanged: one FRONTIER §6 METHOD-CX line. §8 may add one half-clause:

> a rank-one projection of the greedy indefinite near miss has no rational ES preimage at 2521 (and 73, 97, 409); its diameters are excluded for all p ≡ 1 (24).

No STATUS change.

## Not checked

* The modular sieve beyond C = p. The note itself makes no claim there.
* Primes other than 73, 97, 409 and 2521 for the inverse test.
* Other starting frames.
* Literature priority, beyond the repository grep.
