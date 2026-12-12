# z90 BRIDGE R3c: hostile cross-lab review by Opus

**Assigned range: `c3657df31..10b2bca1f`** (one commit, `10b2bca1f`). I reviewed the exact blobs via `git show 10b2bca1f:…`:
* `notes/z90/BRIDGE.md`: §0, the §20 attribution edit, and new §§26–29;
* `scripts/z90_bridge_composite.py`.

No master file is touched. Reviewer: Claude Opus (author lane: Astra). Single pass, no descendants. Every replay was
capped at ≤120 s, with bounded loops and no process management.

Dependencies as labelled:
* Tian arXiv:1210.8231v1, Thm 1.3 + Lemma 5.1, now for composite n;
* the §22 elliptic inputs;
* ℤ[√2] and the narrow ray classes of §23;
* the matrix-tree theorem mod 2;
* Schinzel's Hypothesis H (§28; two quadratics suffice);
* an elementary square sieve;
* `notes/z84/GEOM_LATTICE.md` Thm 1 for the Type I/II cores.

## Verdict

**ACCEPT §§26–29 as labelled. No required fix; one optional wording correction (O1).** Checked and correct:
* the composite branch theorem (26.1);
* the orientation system (26.2);
* the 1297 extra-pair example;
* the two 7-repairs;
* the Schinzel-H carrier theorem, including admissibility, its weakening to two quadratics, and the empty and universal
  extremes;
* the unconditional squarefree remark.

The quantifiers are correct, and so are the stated limits. In particular §28's universal twist is, *relative to H*,
**equivalent** to ES(p) and not a deduction of it; the note says so explicitly. Triage NULL. **There is no ES advance and
no STATUS promotion. Nothing here is a CLAIMED ES proof.**

**Dependency update on my earlier reviews.** My R3a review said "make no composite-D or other-class claim". That scope is
now **legitimately widened**. Tian's Thm 1.3 + Lemma 5.1 apply verbatim to the case §26 states:
* n = D = r₀r₁⋯r_k, distinct primes;
* r₀ ≡ 7 (8), so p₀ ≢ 1 (8);
* r_i ≡ 1 (8) for i ≥ 1;
* n ≡ 7 (8), so m = n;
* the nonresidue graph has an odd number of spanning trees.

So condition (1.1) holds and rank E^{(D)}(ℚ) = 1. No other composite class is claimed. My R3b statements (§22.2 rank ≤ 1
via 2-descent, and independence of H from the point) carry over. §26 correctly replaces the "p and q in one factor" step
with the graph argument, and that argument does not use minimality.

## O1 (optional wording)

§26 says the graph argument "repairs exactly the point in §20 where a single nonresidue q was used". For **prime** q the
§20 argument was already correct. If q is not in the p-factor, the other three factors are □, □, q□ with signs +, +, −,
which contradicts equality of the three signs. I verified this in R3a. "Generalizes" is the accurate word; "repairs"
suggests a past gap that did not exist.

## §26 composite branch and §26.1 orientations: correct

* **Tian applies** with the hypotheses listed above. (q/p) = −1 ⇔ p has odd degree, since
  (q/p) = ∏_{j≠p} (r_j/p).
* **One color class.**
  * Color each vertex by the one of m, n, m+n, m−n that contains it. For i > 0, the three other factors have equal
    Legendre signs mod r_i (ratios in ⟨−1, 2⟩), and the sign of a factor is (−1)^{#edges from i into that class}.
  * So in any 2-vs-2 grouping, every i > 0 has even cross-degree, and vertex 0 does too by the handshake identity.
  * L₀ is invertible because det L₀ ≡ #trees (mod 2), so the grouping is trivial. Any two nonempty colors could be
    separated, so there is exactly one nonempty color.
  * m and m+n are then excluded by r₀ ≡ 3 (4), and n by the smaller triangle. ✓
* **(26.1).**
  * A ≡ 1 (8), so r₀ ∈ Q.
  * r_i | P ⇒ r/s ≡ −1 ± √2 and B ≡ 4rs, so (Q/r_i) = ε_i. r_i | Q ⇒ (P/r_i) = ε_i.
  * The opposite-side product has sign (−1)^{(Lx)_i}, giving (Lx)_i = [ε_i = −1]. The solution is unique by L₀.
  * The descent argument for rank ≤ 1 in §22.2 and the reduction statements (22.1)–(22.2) go through unchanged with
    K = (P+Q)/4, since D ≡ −P² at the odd factors of K. ✓
* **(26.2).**
  * Mod-4 step. For elements with odd/even coefficients, the coefficient difference is multiplicative mod 4 and invariant
    under conjugation. In V₀ the u-coefficient is fixed by the i > 0 choices up to 2b₀(even) ≡ 0, and flips by 2bc ≡ 2
    when π₀ is conjugated. So y₀ is fixed. ✓
  * Character step. From U ≡ 0 or V ≡ 0 at π_i*, using V = (u/2)U + cŪ or U = (u/2)V + cV̄, we get
    χ(F) = χ(c·conj(C)), i.e. (26.2).
  * Flipping y_j (j ≠ i) changes the sign by (r_j/r_i).
  * Flipping y_i conjugates every argument. The j-factors give (r_j/r_i), N(c) = 1/2 is a square, and the self factor
    satisfies χ_{π̄}(π) = χ_π(π̄). This gives the system L₀y = target, which has a unique solution. ✓

**Independent check with actual points** (PARI 2.17.2, `/tmp/xrb/r3c/branch.py`, my own implementation).
* I took all 3-vertex graphs with r₀ ∈ {7, 23, 31, 47} and r_i ≡ 1 (8) from {17, 41, 73, 89, 97, 113, 137}.
* 61 graphs have an odd tree count (via `matdet` of the reduced Laplacian). The Laplacian system has a unique solution
  in **61/61**.
* `ellrank` supplied a generator in 22 of them. In **22/22** the actual partition P | A, Q | B (with A/P and B/Q squares)
  equals the predicted x.
* The orientation bits that make U ~ U₀ and V ~ V₀ (squares in ℤ[√2] up to η^{2k}), read off the point, are unique and
  equal the bits from the mod-4 rule plus (26.2) in **22/22**.

## §27: extra pair at 1297 and the 7-repairs: correct

* **Graph and K at 1297.**
  * The graph on 7, 1297, 17 is the path 7—17—1297: (17/7) = −1, (1297/7) = (2/7) = 1, (1297/17) = (5/17) = −1.
  * x = (0, 1, 0), so P = 1297 and Q = 119. (Lx) at 1297 and at 17 both equal 1, i.e. ε = −1 at both.
  * K = 354 = 2·3·59. 3 and 59 are ≡ 3 (8), so their orders are automatically odd, and v₂(K) = 1 ≤ v₂(s). So H = K,
    and 118 | rs on one odd multiple.
* **The triple.** The pair (1, 118) has sum 119. The triple (354, 1297·354, 1297·3) satisfies the identity (script).
* **Prime rows.** None of the 8 eligible prime q ≤ (p+4)/3 has a pair (script). This is ES at the composite row 119,
  not new coverage. The note says so.
* **Not independently checked here.** `ellrank` found no point for D = 7·17·1297 within the cap. The H = K argument is
  automatic from 3, 59 ≡ 3 (8) and needs no point.
* **The repairs.** Adding w gives a leaf on q₀ with ε_w = +1. Then (Lx)_w = x_w = 0, and the other equations are
  unchanged, so P is unchanged and Q gains w.
  * w ≡ 1 (mod 77) and w ≡ 1 (mod 8) give 154 | new K.
  * **Independent check** with my orientation implementation, validated above against actual points: the sign at 7 is
    −1 at (31, 3049) and (79, 577), and **+1** after appending 29569 and 18481 respectively.
  * With 17 instead of w, the branches are P = 17·3049, Q = 31 and P = 17, Q = 79·577, matching the note's "other
    branch".
  * The postselections 1 + 154 = 5·31 and 2 + 77 = 79 satisfy (27.1) with the old denominators 770 and 11396. These
    are the original rows; the inheritance loss is reversed, but no new pair is created. ✓
* **"Not UV" remark.** 4K − p = p(U−1) + V is correct, and (27.1) is the right unambiguous test.

## §28: Schinzel-H carrier theorem — correct, CONDITIONAL as labelled

* **Identities.** With r = s + δ:
  * A = 2s² + 4δs + 1 = 2r² − 1;
  * B = 2s² − 1;
  * A + B = 4rs.

  All expanded.
* **Pinning.**
  * At l | V: S is a unit, r ≡ ±1, A ≡ 1, B ≡ −1. The same holds at l | U.
  * 4 | V gives A ≡ 1 and B ≡ 7 (mod 8).
  * At p: 2r² ≡ 1 is a simple root, and lifting mod p² sets the digit of t = A/p to any nonzero value, with sign −ε.
    Then B ≡ 2 − 4δr ≢ 0, and s ≢ 0.
  * The four polynomials R, S, t, q₀ are integer-valued: p | step and p | 2r₀² − 1. The quadratics are irreducible (2 is a
    nonsquare) and not associated.
* **No fixed prime divisor.**
  * At 3 and 5 the quadratics have no roots (1/2 is a nonsquare), and R ≡ 0 and S ≡ 0 are different classes, so at most
    2 of 3 classes are excluded.
  * At unpinned l ≥ 7, at most 6 roots.
* **Graph.**
  * (q₀/p) = ε, since B ≡ 4rs at the root.
  * (t/p) = −ε by the prescription.
  * (q₀/A) = (rs/A) = (−1/r) = δ, since A ≡ −1 (mod r), A ≡ 1 (mod s_odd), A ≡ 1 (mod 8), and r ≡ δ (mod 4).
  * Hence (q₀/t) = δε = −1.
  * For ε = −1 the edges are q₀p and q₀t; for ε = +1 they are tp and q₀t. Either way the graph is a path with one tree,
    and (q/p) = −1.
  * The point (a = b = 1) has partition P = pt, which is forced by (26.1).
* **The bound uv ≤ p³.**
  * Mode 1: 3uv ≤ p + 1.
  * Mode 2: the §21 identity m(4euf − p) = 1 + 4eu² does not use primality of m, so m ≤ 1 + (p−1)² and
    uv ≤ (1 + pm)/4 ≤ p³.
  * R, S > p³ (or have no prime factor ≤ p³, in the weakened version), so uv | K = UVRS ⇔ uv | UV.
  * This holds for every marked point, because H ≤ K.
* **Extremes.**
  * U = 1, V = 4: the only candidate is m = 3, price 2, and both (p+3)/4 and (1+3p)/4 are odd. So the space is empty.
  * Universal V (the lcm of the integers ≤ p³ prime to p) admits every candidate: in mode 1, p | uv would force p | m and
    then p | u+v; in mode 2 it is impossible.
  * So postselection on that twist ⇔ existence of a Type I/II core pair (GEOM_LATTICE Thm 1) ⇔ ES(p). This is an
    honest equivalence, exactly as the note states.
* **Weakening.** Pin the remaining primes ≤ p³ to avoid the zeros of R and S. Then two-quadratic Schinzel H suffices.
  ✓
* **Unconditional squarefree remark.** The roots are simple, so each l excludes ≤ 4 classes mod l². The tail is
  O(H₀/Z) + O(π(CH₀)) = o(H₀). This is correct, and its limits are correctly stated: no prime classes, tree, rank or
  branch uniqueness.

**Independent check of the two explicit instances** (`/tmp/xrb/r3c/ex.py`, SymPy + PARI). I re-verified:
* A = r² + 2rs − s² = pt and B = q₀;
* primality of t, q₀, r and s/4;
* s/4 and r both > p³;
* t ≡ 1 and q₀ ≡ 7 (mod 8);
* tree count 1, with forced branch (0, 1, 1) in the order [q₀, p, t];
* **no** (u, v, m) satisfying (27.1) among the divisors uv ≤ p³ of K = rs, for both p = 17 and p = 41.

## §29 replay

`scripts/z90_bridge_composite.py` at `10b2bca1f` (0.5 s) reproduces:
* both repairs (w = 29569 and 18481; K = 229922 and 210604856; pairs (1, 154) and (2, 77));
* the 17-branches;
* the 1297 and 21121 rows (0/8 and 5/115 eligible prime q, namely 23, 79, 223, 359, 919);
* the two empty instances.

The script asserts uniqueness by exhausting all orientation choices (2^n). It does not test against actual points; my
22/22 point check above fills that gap. As a sanity check, for p ∈ {17, 41, 73, 97, 113, 193} a carrier-free (27.1)
postselection exists, consistent with ES at these primes.

## What I did NOT check

* Tian's proofs.
* Points for the large composite repairs (D ≈ 2.8·10⁹ and beyond) or for D = 154343. Those signs are checked only
  through the orientation system, which I validated on 22 point-bearing graphs.
* The cited Type I core in GEOM_LATTICE Thm 1, beyond the reduction stated.
* Priority.
* Any quantitative form of Schinzel H. None is used.

## Promotion recommendation

* **STATUS:** none.
* **WAVES:** a NULL line along these lines: "BRIDGE R3c: on Tian composite twists (r₀≡7, r_i≡1 (8), odd spanning-tree
  count) the branch and orientations are forced by two mod-2 Laplacian systems (proved; point-checked 22/22). Leaves can
  reverse the 7-loss. Rel. Schinzel H, a single Tian path can carry exactly any prescribed price set, from empty to
  universal; the universal case is equivalent to ES(p), not a proof of it. Carrier approach retired."
* **FRONTIER §6:** one merged line for §§20–28: elliptic or twist carriers furnish factors; they never generate the
  matching pair.
