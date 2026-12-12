# z90 BRIDGE R3b: hostile cross-lab review by Opus

**Assigned range: `740687d9f..c3657df31`** (commits `8de3ab481`, `c3657df31`). I reviewed the exact blobs via
`git show c3657df31:…`:
* `notes/z90/BRIDGE.md`: §0, the §§17.1/18 wording edits, the revised §20, the §21 sentence, and new §§22–25;
* `scripts/z90_bridge_reductions.py`.

No master file is touched. Reviewer: Claude Opus (author lane: Astra). Single pass, no descendants. Every replay was
capped at ≤120 s, with bounded loops and no process management.

Dependencies as labelled:
* Tian, arXiv:1210.8231v1, Thm 1.3 and Lemma 5.1;
* standard elliptic-curve theory (good reduction, the formal group, the group law, rational 2-descent with full
  2-torsion, Mordell–Weil);
* ℤ[√2] arithmetic;
* the prime ideal theorem in narrow ray classes of ℚ(√2);
* Dirichlet (for the torsion argument).

## Verdict

**ACCEPT §§20–25 as labelled. There is no required fix. All statements are correct and correctly scoped.** I checked
proofs line by line and replayed the author script. Independent PARI checks with actual Mordell–Weil generators confirm
(22.1), (22.2) and the §23 orientation rules.

Triage NULL is right. **There is no ES advance and no STATUS promotion.** §25's own quantifier check gives the exact
payoff, and I confirm it: given the Tian input, success along this route is equivalent to an ordinary Type II pair (u,v)
at some row m. Here uv is supported on primes l ≡ 3 (8) or l ≡ 7 (16), with one optional factor 2. So the elliptic
apparatus makes the *availability* of such factors unconditional, but contributes no pair.

**R3a RT1 is incorporated.** §20 now cites Tian Thm 1.3 and Lemma 5.1 with the exact instantiation: k=1, p₀=q, p₁=p,
n=m=pq ≡ 7 (8), and a single-edge graph. The isomorphism (X,Y) = (mx, m²y) and the triangle formulas are correct:
ab/2 = D, and the Pythagorean identity holds. The note says the statements and hypotheses were checked, not Tian's
proof. The GRH clause is now only for the optional small q.

Minor: the Review line still reads "R3 unreviewed". Add `REVIEW_BRIDGE_R3_OPUS.md` (R3a, at `740687d9f`) and this file.

## §22: simultaneous inheritance along one point — correct

* **R lies on E.** X(R) = D x²/y². Then X−D = D²w²/y² and X+D = D z²/y², so Y = D² x z w/y³. The Kummer image is
  (D, 1, D).
* **W.** X(R+T₀) = −D²/X(R) = −D y²/x², and the same formula holds for jW = jR + T₀ when j is odd.
* **Odd multiples keep the Kummer class.** So X(jR) = D x_j²/y_j² with X − D a positive square, which gives
  x_j² − y_j² = D w_j² > 0 and x_j² + y_j² = □. The §20 terminal shape, and hence the same ε_p-branch, follows.
* **Torsion.** At good l ≡ 3 (4), #E(𝔽_l) = l+1. Choosing l ≡ 1 (mod an odd prime) rules out odd torsion, and
  l ≡ 3 (8) caps the 2-part at 4 = #E[2]. ✓
* **(22.1).**
  * l | x_j ⇔ jW reduces to O, because gcd(x_j, y_j) = 1 and l ∤ D (K is coprime to D on both branches).
  * If o_l is even this is impossible for odd j.
  * If o_l is odd: E₁/E₂ ≅ 𝔽_l and [l]E_n ⊆ E_{n+1}, so j ≡ 0 (mod o_l·l^{e−1}) gives v_l(x_j) ≥ e.
  * At 2: the integral model gives formal parameter valuation v₂(x) = 1 + v₂(s), and [j]t = jt + O(t²) preserves it for
    odd j.
  * Everything is simultaneous on one odd progression. ✓
* **(22.2).**
  * D ≡ −P² (mod l), so −D = i².
  * The three differences have square roots u = iy/x, v = iz/x, w₀ = Dw/x. ✓
  * For l ≡ 3 (8), 2E = the odd part. ✓
  * For l ≡ 7 (8): E(𝔽_l) ≅ ℤ/2 × ℤ/((l+1)/2). Every 2-torsion point has a square e=D-coordinate (−D, 2, −2D). The
    Kummer map is bijective onto pairs of square classes, and E[2] has image of order 2 in E/2E. So the e=D sign of a
    half decides W ∈ 4E, which is equivalent to odd order exactly when v₂(l+1) = 3, i.e. l ≡ 7 (16). ✓
  * Half-point identity: X(J) − e_i = (α_i+α_j)(α_i+α_k), so X(J) − D = (u+v)(v+w₀) = −D·2r²(z − iw)/x².
  * The identity 2(z − iw)(z + tx) = (z − iw + tx)² holds: I expanded it, using z² + Dw² = 2x².
  * Independence of t: (z+tx)(z−tx) = −Dw² is a square.
  * The l | x case gives z ≡ r² or s², a square. ✓
* **§22.2 (rank ≤ 1 and independence of the marked point).**
  * Normalise to X > D using T₀. If m, n are both odd, add (D,0) to get (m+n)/(m−n).
  * mn(m+n)(m−n) is D·□. As in §20 without minimality: m and m+n are excluded, and p and q lie in the same factor.
  * So every class lies in {(1,1,1), (D,1,D)} modulo the images of E[2], namely (1,1,1), (−1,−D,D), (D,2,2D) and the
    product (−D,−2D,2). Hence rank ≤ 1. The class (D,1,D) is not torsion.
  * Two marked points are R_i = n_iR_* + T with both n_i odd and the same T (no rational 4-torsion), so
    n₂R₁ = n₁R₂.
  * Odd multiples preserve the parity of o_l and the 2-adic valuation, so H is independent of the marked point. ✓
    Combined with Tian, the rank is exactly 1.

## §23: simultaneous prescription — correct

* **(23.1).** I expanded all five identities: N(U) = A, N(V) = B, UV = η(z + ux), and the two linear relations with
  c = 1 + u/2.
* **Square classes.**
  * U and V are totally positive.
  * U and Ū share no odd prime ideal, because U ± Ū gives 2(r+s) and 2us. So a prime dividing a must split, and
    (U) = π*·𝔞².
  * ℤ[√2] is a PID and its totally positive units are η^{2k}, so U ~ π* (and V ~ ρ*, etc.). ✓
* **Mod-4 orientation.**
  * Squares of odd norm are ≡ 1 or 3+2u (mod 4).
  * Multiplying by these preserves the coefficient difference for odd/even elements and the u-coefficient for odd/odd
    elements (expanded).
  * Split: r ≡ a₀ − b₀ (mod 4), and V's u-coefficient fixes ρ* = ρ.
  * Joined: r ≡ 1. The u-coefficient of πρ* is ±a₀b′ + b₀ ≡ 1, which separates ρ from ρ̄ but not π from π̄. ✓
* **Character orientation.**
  * χ_{π̄}(cπ) = χ_π(c̄π̄), and χ_π(c/c̄) = χ_π(1/2) = (2/p) = 1.
  * Split: reducing V ≡ cŪ (mod π*) forces χ_{π*}(ρ) = σ.
  * Joined: reducing U ≡ cV̄ forces χ_{π*}(ρ̄) = σ.
  * The prescribed pair (σ, −σ) or (−σ, σ) has product (q/p) = −1 and excludes π*.
  * Hence z + ux ~ πρ/η for every marked point. ✓
* **Local choices.**
  * l ≡ 3 (8) is inert, and the norm is surjective on units mod l^e.
  * For l ≡ 7 (16), the two components of πρ/η have product −pq ≡ P² (mod l), so they have the same sign. Since
    gcd(x,z) = 1, the square multiplier vanishes in at most one component. (22.2) then applies, with either root.
* **Narrow ray class.** A prime ideal in the class of ρ₀ modulo 4pM has a totally positive generator ≡ ρ₀. Infinitely
  many such primes have degree one. Then q ≡ 7 (8) and (q/p) = −1 are forced. ✓
* **Quantifiers.** p is fixed; M and S are arbitrary (with the stated prime support); there are infinitely many q; and
  the conclusion holds for every marked point. Existence of points at those q comes from Tian. No bound on q is
  asserted. ✓

## §§24–25 — correct

* **Gain (3697, 79).** K = 944 = 2⁴·59, rs = 1892, G = 4, H = 4·59. 59 ≡ 3 (8), and 1 + 236 = 3·79.
* **Global loss at 7 (3049, 31).** K = 770.
  * The sign at 7 is negative, so 7 never divides the recovered product for any marked point (§22.2).
  * K/7 = 110 has no pair, but 1 + 154 = 5·31 works on K.
  * Locally at 7, P = 3049 ≡ 4 and −Q = −31 ≡ 4 are squares, so local points with 7 | s exist.
  * This is a genuine global obstruction: the image of the rank-one E(ℚ) mod 7 misses it.
  * π = 57 − 10u has norm 3049 and ρ = 7 + 3u has norm 31. ✓
* **Joined analogue (577, 79).** 577 is on `star_prime_zeros.txt` and `gstar_zeros.txt`. K = 11396 = 4·7·11·37. The pair
  2 + 77 works on K, but no pair works on K/7.
* **Local-only losses.** Primes l ≡ 1 (4) with (p/l) = −1 are excluded by §21.
* **§25.**
  * For uv | L(q), the condition uv | L(m) ⇔ m ≡ q (mod 4uv). Together with m ≤ u+v < 4uv this gives at most one m per
    pair.
  * Example: p = 1009, q = 2087, K = 774, m = 23, L = 258, 3 + 43 = 2·23.
  * The quantifier equivalence is correct. Necessity is direct. For the converse, impose M = the odd part of uv with
    S = ∅. §23 gives q with M | H, and the factor 2 is automatic because s and K are even.
  * So the varying-q route has no content beyond Type II at row m with restricted support, exactly as the note
    concludes.

## Replay and independent coverage

**Author script.** `scripts/z90_bridge_reductions.py` at `c3657df31` (0.4 s) reproduces the panel 285/43/10/15/21/161
and every §24 example, orientation and loss.

**Independent PARI 2.17.2 checks** (cypari2; `/tmp/xrb/r3b/`, outside the repository):
* **(22.1).** I used actual `ellrank` generators, moved them into the (D,1,D) class, and computed H from `ellorder` of W
  mod l. This is a different engine from the author's hand-written group law.
  * For 16 pairs (p ∈ {17,41,73,89,97}, q ∈ {7,23,31,47,71,79}), every odd j ≤ 39 (subject to a 400-digit height cap)
    satisfies G_j | H.
  * H is attained in 14 pairs within the cap. For the other two I computed the predicted j*: (41,47) needs j* = 17 and
    gives G = 482 = H; (41,79) needs j* = 27 = 3³ and gives G = 810 = H. ✓
* **§23 orientation and (22.2).** For 32 pairs p, q ≤ 260 with a generator, I fixed the orientation of π and ρ by the
  note's rules (mod-4 coefficient, then χ_π against σ) **without looking at the point**.
  * In 32/32 the actual generator has U ~ π, V ~ ρ (split) or U ~ 1, V ~ πρ (joined), tested as squares in ℤ[√2] up to
    η^{2k}.
  * At every l ≡ 7 (16) dividing K, the sign of πρ/η predicted the parity of o_l correctly in 9/9 cases.
* **Constructive §23 instance (not completed).** At p = 17 with M = 7, I found ρ for S = {7} and S = ∅ by the rules: for
  example q = 991, 1831 (S = {7}) and q = 431, 3847 (S = ∅).
  * Points were available only at q = 431 and 3847. There 7 | x, so o₇ = 1, odd as prescribed, which is a trivial case.
  * For the S = {7} q's, neither `ellrank` (effort up to 4) nor `ellheegner` returned a point within the 120 s cap. That
    prescribed-even branch is **not numerically tested**. The proof covers it, and the 9/9 sign agreements test the same
    mechanism.

## Optional

* **§23 wording.** "since 2 splits as a quadratic residue at p" should read "since p splits in ℚ(√2) ((2/p) = 1)".
* **§22.2.** Note that rank ≤ 1 for this class is classical 2-descent (it also follows from Tian's Selmer computation in
  Lemma 5.1). No novelty is claimed.
* **§25.** Add one sentence saying that the equivalence makes the twist route ES-neutral: any argument closing it must
  produce a Type II pair at some row m directly.

## What I did NOT check

* Tian's proofs.
* Numerical cases of §23 with a prescribed even order (no points found within the cap).
* Constants or effectivity in the narrow-ray-class prime ideal theorem (only existence is used).
* Priority for the ℤ[√2] orientation argument.

## Promotion recommendation

* **STATUS:** none.
* **WAVES:** a NULL line, for example: "BRIDGE R3b: rank-one pq twists (Tian) give, for every marked point, the exact
  inherited divisor H(R,K) via reduction parities (22.1). Divisibility by any M on l≡3 (8)/7 (16), and exclusion of any
  chosen l≡7 (16), can be prescribed through ray classes of ℤ[√2] (§23). Success is equivalent to a restricted-support
  Type II pair at some row m (§25), so there is no ES content. The global-not-local loss at 7 is exhibited."
* **FRONTIER §6:** optionally merge with the R3a line.
