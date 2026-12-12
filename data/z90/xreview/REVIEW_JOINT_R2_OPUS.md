# z90 JOINT R2a — Opus hostile cross-lab supplement

**Exact range `ad3687dae..e54cc8c83`** (single commit `e54cc8c83`), read via `git diff`/`git show`.
* Files: `notes/z90/JOINT.md` (§0; the C1 edit in §6; new §§8–11), `scripts/z90_joint_frames.py`,
  `scripts/z90_joint_reflect.py`.
* Earlier reviews: `REVIEW_JOINT_OPUS.md` (63ff744c4) and `REVIEW_JOINT_R1C_OPUS.md` (86af5f510).
* External inputs: `notes/z84/GEOM_LATTICE.md` Thms 1 and 3.
* No master file is touched. Reviewer: Claude Opus (author lane: Astra), no descendants.

**Verdict: ACCEPT.** The R2a results are correct as stated:
* (6), the exact I₄ weight;
* the §9 192-normalisation and its parity filter;
* the §10 reflection step and the gluing evaluation (7), including the boundary formula;
* the character-filter remarks;
* every finite figure in §11.

I independently replayed (6), the §9 criterion, the reflection lemma and **(7) by direct I₄ enumeration**. This used my own
code, not the J/cross-product route of the author's script. No mistakes were found. Triage NULL and STATUS delta "none"
are right; nothing here is CLAIMED. **C1 is applied correctly.** The fixes below are clarifications. They are not
corrections of false statements.

## Required (label precision)

* **L1.** The §0 R2a label reads "PROVED (rel. Legendre three squares, elementary binary norm counts, Hermite bound in
  ranks 2,3)". §§8–9 also use the internal `notes/z84/GEOM_LATTICE.md` Thm 1 (Type I/II normal forms, which give
  D = 4e and 4pe) and Thm 3(b) ((e/p) = −1 on Type I). §10 inherits these at n = 0. Add "rel. internal
  GEOM_LATTICE Thms 1, 3", as AGENTS §3 asks for every claimed dependency. The gluing step is elementary Nikulin-type
  discriminant-form bookkeeping, and could be named as such. This is not a correctness issue.

## Optional

* **O1 (pair orbits).** The §11 table column "pair orbits" means **soluble** orbits, i.e. those whose signed residues
  admit an integral W. Insoluble orbits do occur: the saturation of span(u,w) can have index g without containing w/g.
  I found 4 such orbits among my 60 extra periods. The note's text ("either no class or one class") handles this, and
  the author's script counts only soluble pairs. The column header should say so.
* **O2 (sharpness of p ≡ 1 mod 3).** The hypothesis p ≡ 1 (24) is not cosmetic.
  * Counterexample at p = 257 ≡ 17 (24), (x,y) = (72,597), Q = 3, n = 0. This is a Type I triple with e = 3, thrice a
    square, which is allowed since (3/257) = −1.
  * There R₄ = 64, which is not divisible by 192, and R₄ − 12·N_J = −128 ≢ 0 mod 384. Both the 192-normalisation and the
    reflection count fail.
  * At ten other p ≡ 17 (24) cases and all p ≡ 1 (24) cases tested, nothing failed.
  * A one-line control in §11 would document that (2/p) = (3/p) = 1 is used.
* **O3 (odd diagonal in (6)).** The odd-diagonal hypothesis ("some diagonal is odd") is necessary. In a control I ran,
  the formula with odd d fails on 2 274 of 4 228 binary lattices with both diagonals even. At odd n it always holds,
  because Mx − n is odd. A brief "(needed)" would make this explicit.
* **O4 (script scope).** `z90_joint_reflect.py:test()` scans pairs outside the §10 hypotheses: it does not require x+y
  odd. It prints "same pair 193 50 1450 500" with Q = 500 even. The note does not cite this line, but the output mixes
  in-scope and out-of-scope pairs. Restrict the scan to x+y odd, or label that line.
* **O5 (priority).** (6) is a classical type of formula: representations of a binary form by four squares via quaternion
  ideals, as in the Pall-style literature. The note says "no priority claim", which is enough.

## What I verified

**§8, (6).**
* Proof by hand:
  * Kernel saturation means frames are exactly the representations of the quotient binary lattice.
  * D is the gcd of the principal 2-minors, equal to det·κ_i² with κ primitive.
  * The content is g = (n,x,y,z) for odd n.
  * The Hurwitz quotient X̄Y = C + w with |w|² = D. Eight of the 24 associates are integral at odd norm. Y is Lipschitz,
    since a Hurwitz element with odd denominator is Lipschitz.
  * The local ideal count is Σ_{t≤min(a,j,v_ℓ(B))} ℓ^t, the number of subgroups of order ℓ^{v(B)} in
    ℤ/ℓ^j ⊕ ℤ/ℓ^k.
  * Summing over w gives Σ_{d|g} d·r₃(D/d²).
* Legendre's criterion applies because odd d² ≡ 1 (8) preserves the 4^j(8a+7) form.
* g = 1 at p ≡ 1 (4).
* D = 4e (Type I) and 4pe (Type II) follow from GEOM_LATTICE Thm 1; checked by hand. In Type I p ∤ d, and
  gcd(d², p²t², p²b²) = 1.
* Replay (`/tmp/rj/r2/indep_r2.py 6`, my own r₃ and ℤ⁴ enumeration): 36 555 binary lattices [A,C;C,B] with A odd, A,B ≤ 45,
  plus content-g families with g ∈ {3,5,7,9}. Every brute-force count equals (6).

**§9.**
* The orbit sizes 6/12/8 occur exactly for □, 2□ and 3□. The exclusions hold at p ≡ 1 (24): Type I by (e/p) = −1 with
  (2/p) = (3/p) = 1, Type II by v_p = 1.
* A rank-three stabiliser is at most one reflection.
* The parity formula r₃(t)/24 ≡ r_{1,1}/8 + r_{1,2}/4. The divisor-sum analysis gives "odd ⇔ exactly one odd prime
  q with odd exponent, v_q ≡ 1 (4), q ≡ 3,5 (8)", and Type II is excluded.
* Replay (`indep_r2.py 9`): every t < 6000 not of the forms □, 2□, 3□ (5 824 values) agrees with the criterion. The
  author's assertion on p ≡ 1 (24) triples also passes.

**§10, by hand.** Q odd and coprime to pA; h ≡ 7 (8); z even; det G = 32p²n² (via zQ − pxy = 2p²n²); D_g > 1.
* Reflection step: every frame vector has three odd coordinates, and the odd coordinates sit in the same positions in
  all vectors. The even row is nonzero.
  * Stabilisers are trivial or a single reflection r_i = ±r_j. Double, triple or four-cycle repetitions are excluded by
    rank, by parity or by the §9 classes.
  * Every element of a stabiliser-2 orbit lies in exactly one of the 12 planes. This gives R₄ ≡ 12·N_J (mod 384) and
    R(n) ≡ N_J/16.
  * O(J) acts freely, and |O(J)| = 16.
* Normal period:
  * the third vector is ≡ 0 mod p (the line mod p is anisotropic);
  * W = (−yu − xv ± n r)/Q with |r|²_J = 8Q;
  * w = (v−u)/2 is integral, and Gram(u,w) has determinant Q;
  * gcd(Q, r) = g;
  * solutions form 0 or g residues mod Q;
  * solubility ⇔ w/g ∈ J with u primitive against it, giving g | x,y and g² | Q. Local extension of the functional
    works at odd ℓ by unimodularity and at 2 because D_g is odd. CRT then applies. The boundary holds ⇔ Q | xg.
* Gluing: the complement is ⟨2D_g⟩. The discriminant groups are cyclic. Integral glue ⇔ A + 2t² ≡ 0 (D_g), giving
  2^{ω} solutions, or 2^{ω−1} up to ±, by Hensel since (A,D_g) = 1. Hermite gives that every positive ternary integral
  lattice of determinant 2 is J.
* Character filter: per orbit, the folded weights (1_C(n) + 1_C(−n)) vanish in characteristic 2 when C = −C. Coset sums
  vanish for g > 1. "Isolates the boundary iff c₁ = 0" is correct, as is the stated limitation.

**Independent replay of (7) by direct I₄ counts** (`indep_r2.py period|extra`). For each n in the folded period I counted
R₄ in ℤ⁴ directly: u of norm A, v of norm 4y−p with u·v = −p, and third vector pW with W ∈ ℤ⁴ of norm h. Independently of
that, I counted N_J by brute force in J. I asserted at every n:
* 192 | R₄ and R₄ ≡ 12·N_J (mod 384);
* R₄ = 8·r₃(D) at n = 0.

Per period I asserted:
* the soluble J-pair orbits, found by brute-force t over ℤ/Q, number exactly Σc_g;
* Σ_n N_J/16 = Σ g·c_g;
* Σ_n R(n) ≡ Σ c_g and R(0) ≡ Σ_{Q|xg} c_g (mod 2), with c_g computed by brute-force t-count.

Coverage:
* The five §11 table rows reproduce exactly (Q, odd slots, Σc_g, Σgc_g): (5,[2],1,1), (117,[9,30,48],1,3),
  (125,[0,50],2,6), (11,[0],1,1), (45,[0],1,3). The actual integer sums Σ R(n) are 1, 7, 10, 1, 3.
* There are 60 further periods at p ∈ {73, 97, 193, 241, 313, 337, 409, 433, 457, 577} (all ≡ 1 mod 24), each with
  Q ≤ 151 and x+y odd. All pass.

**Reflection lemma in general** (`indep_r2.py refl`). 1 134 random positive definite ternary Grams with diagonals ≡ 3 (4),
one of them ≡ 7 (8), and odd off-diagonals; 129 of them have frames. All satisfy 192 | R₄, 16 | N_J and
R₄ ≡ 12·N_J (mod 384).

**Author scripts.**
* `z90_joint_frames.py` (1.7 s) reproduces every F-screen figure:
  * at 9 and 25: 6/6 and 10/10 lift; at 49: 13/18;
  * at 241: 6/8;
  * at 4545: 1742/2127;
  * at 409 and 577: 14/15 and 15/18, with R₄/192 totals 85 and 172;
  * at 73: (21,140,30660) has D = 28 and weight 0, (20,210,30660) has D = 40 and weight 192;
  * there are no triples for 8/11, 17, 131, 241.
* `z90_joint_reflect.py` (0.8 s) reproduces the period table and the "same pair 97 … n = 50 weight 3" cancellation.
* My own enumeration of the 73 solution list confirms that its three odd boundary weights are Type I with e = 10, 5, 11,
  all with x+y even. The Type I triple with x+y odd, (21,140,30660), has weight 0.

**C1 (from R1c).** It is applied: the dictionary is now stated for actual factorizations only, with `f1b05e8f0` §§7–7.1
(7.1) slots as the partially paid case, and "partnered" is replaced by "In JOINT alone … moving chart". This matches what
R1c asked for.

## Per-item verdicts

| item | verdict |
|---|---|
| §8 (6), lift criterion, D = 4e / 4pe | PROVED (elementary; rel. Legendre and internal GEOM_LATTICE Thm 1); replayed |
| §9 192-divisibility and parity filter | PROVED at p ≡ 1 (24) (rel. GEOM_LATTICE Thm 3); sharp in p mod 3 (O2) |
| §10 reflection step, (7), boundary formula | PROVED (elementary, Hermite); direct-I₄ replay on 65 periods |
| §10 character filter remarks | correct, no overclaim |
| §11 tables and F-screens | EVIDENCE, reproduced exactly |

Triage NULL is confirmed. "The rank-three part can supply or cancel the odd count" is shown by the 73/19/464 and
97/25/850 rows. **No CLAIMED ES statement.** At most a WAVES line is warranted.

## Not checked

* `Z62_PARITYF.md` Lemma 3.1, `TORSION_FIRING.md`, `Z62_PARITY.md` §1, `TWO_FIBRES.md` and `DIFF_DEEP.md` (the
  comparison claims in §§10–11 were not reread).
* (7) for Q > 151, or at large p. The "Next attack" divisor search was not run.
* The §7 proposal beyond the parity facts already checked in R1c.
* Numerator 8 beyond running the author's frames script.
