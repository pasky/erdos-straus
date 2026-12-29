# REVIEW_WILD2_OPUSC — hostile cross-lab review of `notes/z126/WILD2.md` @ 05299fa0e

Reviewer: Claude Opus (side agent z126-rwild2c), reviewing GPT-authored (Astra) work.
Object: `git show 05299fa0e:notes/z126/WILD2.md`, `scripts/z126_wild2.py` (the whole diff c284767f2..05299fa0e; it has no data).
Brief: §§6–9 (the theorem, every analytic estimate, cost, density) plus the interfaces they use. The rest is reviewed separately.

## 0. Verdict

**ACCEPT-WITH-FIXES.** I checked the §6 theorem line by line, together with every interface it uses: §1 (1)–(4) and the
normalisation (3), the forward direction of §2, and the whole of §3 including the count (5). I found **no mathematical gap**.
Every estimate in §§7–9 closes with room to spare. The required fixes concern notation, a few citations, and the
**interpretation** of the exponent 1/4 (§3 below).

* Label: PROVED for §6, relative to Bombieri–Vinogradov, the PNT in progressions mod 36 and the divisor bound. I agree.
  "Review: none" can now cite this file. A second, Astra-side consistency check is not needed, since the work is
  Astra-authored.
* Triage: BARRIER-SCOPED. I agree. STATUS delta: none. I agree. The result belongs as one FRONTIER §6 line, scoped as in
  §3 below.
* This is not a CLAIMED proof of ES and makes no such claim. The note contains no overstatement of that kind.

## 1. What I checked, line by line

**§1 interface.**
* det(1) = 4gabd − k, given kI = 4gb² + a. Also Q(U) = aI, (U,l) = 0, (U,W) = −2b, Q(Z) = 4dt and (W,Z) = 0.
* (4): a ≤ b+t ≤ 2t, hence 2gbt ≤ pI, k ≤ 3p and gabd ≤ p.
* δ = (I,a) divides g because (I,2b) = 1. Under (3), all four equations of (2) are preserved and gabd = G·A·b·D is
  invariant.
* The decoders are correct: J = 1 gives (Gbt, pGbD, pGtD) and A = 1 gives (GbD, GtD, pGbt).
* The four plane determinants are correct: adj entries (1,1) = 4gIbd − 1, (3,3) = ga, (2,2) = 4bdk, and the normal
  (2b,I,0) gives 4bt.
* "Paying" (I|a or a|I) is exactly J = 1 or A = 1.

**§2, forward direction only** (this is what §6 uses).
* For each step, both plane indices divide the step index. Hence det_end = q·w², where w = Πi₁/Πi₂.
* Because q is squarefree and det_end is an integer, w is an integer, and w ≤ Πi₁ ≤ cost.
* Hence cost ≥ min{w : the end lattice has a primitive plane of determinant qw²}. Correct, with or without the truncation <p.

**§3, the short-plane lemma and (5).** Everything checks:
* Cauchy in the form p·n(V)² ≤ N·Q(V), and N·D ≥ p for two distinct planes (adj G has rank ≤ 1 mod p).
* bd ≤ N, then n(W) = 0 for p > 4N², then the reduction to the three degenerate normals.
* z ≤ N/(2p); b/t ≥ (7N−1)/(8N²) ≥ 2/(3N); t ≤ (3/2)Nb; H ≤ 2N², hence p ≤ 2N³.
* (6), both parts, by direct expansion. |r| ≤ √2·N^{3/2}/√P. There is no "+1" term, because the r are nonzero integers;
  when the bound is below 1 the count is 0.
* |xy| ≤ 3N, from 4g²b² + ag ≤ 9p².
* The I|a branch: a₀bd ≤ N, k ≤ 6g₀b², |xy|·a₀ ≤ 3N.
* In both branches (b,d) are fixed by divisors of N + x², then I, then a (a divisor of I, or I·a₀), then g from
  g·r² = mI − ay², then p. The total is ≪ P^{o(1)}·N log²N·N^{3/2}/√P, which is (5).

**§6 construction.**
* q ≡ 11 (36) gives M ≡ 5 (9) and a ≡ 2 (3). Also 4g + a ≡ 0 (3), and 3(4ga − k) = (qM − 1)/3 = 3p.
* The l,W determinant 4gI − 1 equals q.
* (3B, 3pB, 3p) is (★) with (u,B,C) = (1,B,3).
* The price is 3, and this is minimal: I and a are odd and coprime, so neither can be 2.
* N = qw² ≤ P^{1/2−1.5ε}, so p > 4N² holds.

**§7.**
* Tilted planes: the exponent is 2η + (1/4 − ε) + (5/2)(1/2 − 2ε + 2η) − 1/2 = 1 − 6ε + 7η, which is 1 − 4.25ε at η = ε/4.
* Row 1 with A = 1: δ | w; K = k; KJ = 4qA² + 1; K ≡ J ≡ 3 (4); 9K ≡ 1 and J ≡ 9 (q); J ≠ 9, so J > q, and K ≥ (q+1)/9.
  Then f = min(K,J) ≤ 5√q·D, the dyad is nonempty only when D ≫ √q, and qA ≤ qAC ≤ p.
* Total: P^{1+o(1)}·q^{−3/2} per q, which sums to P^{1−η/2+o(1)}.

**§8.**
* 8.1. The claim 9A ≡ 1 (q) with 9A < q is impossible. For q | A: 36Gb² ≡ 1 (q), so b ≥ √(q/36G), and the per-split
  bound is P^{1+o(1)}/q^{3/2}. This is summed over u ≤ W₀ = P^{η/10}.
* 8.2. At Type I (A = 1), N + 1 ≥ p + k. At Type II (J = 1), p = AN − 4Gb². D ≡ 9b (q), which forces D = 9b. Then
  9p + 1 = (9A − 1)N, so w² | M, so w = 1. But then q = 36Gb² − 1 ≡ 35 (36), a contradiction.
* 8.3. The b,t swap is legitimate, because (11) is symmetric in b and t. Both conclusions, 9H₀ − 1 = qs² and
  H₀ − 9 = qs², are ≡ 2 (4), while qs² ≡ 0 or 3 (4).
* 8.4.
  * The Type II sum: Σ_G (G(k − 4b²G))^{−1/2} ≪ 1/b + b/√k ≪ 1. I recomputed this.
  * The Type I identity: pb + D = kt.
  * b = 9D, with D ≤ W₀⁴/4 = o(q).
  * k = qs² with k | 9p + 1, so s² | M and k = q.
  * But p + q ≡ 3 (mod 9).
* W₀⁴ = P^{0.4η} = o(q) is used consistently throughout.

**§9.**
* m = 138600.
* The prime-square exclusions at 2, 3, 5, 7 and 11 hold: 9p + 1 ≡ 2 (8), 1 (9), 10 (25), 3 (7) and 3 (11).
* The moduli mq and mqs² are distinct and ≤ P^{2.2η}·m, well inside the BV range.
* Σ_{q ≡ 11 (36)} 1/q → log 2/12.
* Σ_{s ≥ 13} 1/(s(s−1)) = 1/12 exactly, by telescoping.
* Each p has multiplicity ≤ 1/η + O(1).
* Hence there are ≫ P/log P good primes.

**§10.** The arithmetic is correct: Σ_{N ≤ P^ρ} N^{5/2}/√P = P^{(7ρ−1)/2}, which is below P^{1−} exactly when ρ < 3/7.

## 2. Independent replay

The reviewer's own code, in a fresh `mktemp -d` scratch directory, run with `ulimit -v` ≤ 1 GB; every script took under 20 s.
The core is reproduced in the Appendix.

| test | result |
|---|---|
| Author script `z126_wild2.py` | reproduces 47/26/5/3 and the closure assertions |
| Two independent frame enumerators (a (b,d,g,a) loop, and an X-loop with an spf sieve), p ∈ {1801, 3361, 2521, 4513} | identical sets (47/33/30/90 frames). §5.3 counts 47, 26 and the five price-3 tuples reproduced |
| On all frames there: det = p, the four table determinants, Jacobi sign (ga/p) = −1, (4) | all hold |
| **Short-plane lemma, empirical**: every frame at about 170 primes p ≡ 1 (4) in [1001, 6000); exact LLL plus box enumeration of every primitive normal with adj[n] = N and 4N² < p | 8660 planes; **0 'other'**, 0 tilts. The constructed §5.4 frame at p = 3410689 gives exactly one tilt, N = 379 with normal (1,97,0), and 2N³ ≥ p |
| §8 identities on 556 frames (p = 4513, 10009, 12601, 20029) | normalisation (11); p = AN − 4Gb² (row 2, Type II); pb + D = kt (row 4, Type I); the row-3 congruences: all hold |
| §6 frame at the six smallest pairs satisfying all of (7) (p = 6148801/q = 47, …, 33453001/9227) | Gram det p; plane det q; (★) solution; 2,3,5,7,11 squarefree in 9p+1 |
| Small-p "phenomenon" probe (p ≈ 1–5·10⁴, q ∈ {11, 47} or 50 ≤ q ≤ 400) | w = 1 hits occur, but only outside the theorem's regime. They are row-1 Type I hits at q = 11 (q is not ≥ P^η; e.g. 12601: K = 27, J = 134231, consistent with (10)), a row-1 Type II hit with 36Gb² ≡ 1 (q) (45613, q = 83, b = 14: the rare case §8.1 counts), and tilts/'other' only where 4N² ≥ p. **Nothing contradicts** the asymptotic statement, and **nothing tests** it: the regime q ≥ P^η ≫ W₀⁴ is not reachable numerically |

## 3. Critique and debate

1. **The exponent 1/4 is an artefact of the method, and no sharpness is claimed.** The note should say this.
   * The bound W = p^{1/4−ε} is exactly the limit of §3's second range: N = qw² < √p/2.
   * No upper bound on the minimal cost is given.
   * Heuristically, a generic det-p lattice has its first plane of determinant q·(square) at w ≈ p^{1/2}/q^{1/4}, and
     there are only polylogarithmically many paying lattices. The true cost is plausibly near p^{1/2}.
   * So the theorem is a proven lower bound, not the size of the obstruction.
2. **What "cost" excludes.** The bound is on the *product* of indices. Any chain of steps of index ≤ c therefore needs
   ≥ (1/4 − ε)·log p / log c steps. This rules out bounded-cost or bounded-length descent rules. It does **not** rule out
   walks of logarithmic length, searches, or non-lattice methods. The note concedes the last point; it should state the
   first two equally plainly in §0 and §10, so that "quarter-power transport barrier" is not read as "no walk finds it".
3. **Where the barrier sits.** The proof never uses I = 3 except to make the start nonpaying with minimal price. The
   obstruction is a property of the **q-plane start family**; the index-3 frame only witnesses that the family contains a
   near-paying start. §0's "a frame of index three can require …" is accurate, but the FRONTIER line should name the
   family: "lattices with a primitive plane of a prime determinant q | 9p+1, q ≡ 11 (36), q ≈ P^{O(ε)}".
4. **Specificity of q.** q is chosen adversarially, small and dependent on p. The theorem says nothing about starts with
   larger q, or with q ∤ 9p+1. Scope already says "for specified starts". The FRONTIER line should keep this.
5. **Possible failure points that turned out sound.**
   * The orientation b ≤ t: every table use is either symmetric or uses the chosen orientation consistently.
   * The use of d rather than D in row 4.
   * Paying frames that are only paying after (3): row 1 is handled through δ | w, and row 4 through δ ≤ W₀ versus δ > W₀.
   * Frames that are both Type I and Type II.
   * Several paying frames on one lattice: the counts are over (frame, plane) pairs, so this is harmless.

## 4. Required fixes, by location

* **F1 (§§7–8, notation).** Rename the clashing symbols; some of these clashes make the verification error-prone.
  * W is both the frame vector and the bound (rename the bound W*).
  * D is d₀ in §8, the dyad in §7, and D = 8+11j in §4.
  * A is a₀ in §8 and (w/δ)b in §7.
  * C is used in §7.
  * G is both the Gram matrix in §§1–3 and g₀ in §8.
* **F2 (§0 and §10, interpretation).** Add the two sentences of §3.1–2 above: the exponent 1/4 is the limit of §3's range,
  sharpness is unknown, and the bound forces only a logarithmic number of bounded-index steps.
* **F3 (§8.1).** "b ≤ √(P/G) by (4)" should read "by 4Gb² ≤ 4Gbt = p + A (b ≤ t)".
* **F4 (§9).** Name the inputs precisely.
  * BV is applied to the difference of π(2P;·) and π(P;·), over the distinct moduli mq and mqs² ≤ √P/log^B P.
  * "PNT in the fixed class of q" should read "PNT for the primes q ≡ 11 (mod 36)".
  * Optionally, note that Brun–Titchmarsh would suffice for the (8) union bound, with factor 2·(1/12) < 1.
* **F5 (§3, (5)).** Say explicitly that r ranges over *nonzero* integers with |r| ≤ √2·N^{3/2}/√P, so the count is
  ≤ 2√2·N^{3/2}/√P with no +1. Also say that x ≠ 0 is what lets you solve for I.
* **F6 (§0, Label).** Quadratic reciprocity is used in §1, not only in §5.5; fix the attribution. Update "Review:" to cite
  this file. Note that §5.3's frame counts now have an independent enumerator replay (47/26/5); §5.3's isometry and contact
  claims are still single-engine.

## 5. Coverage

**Checked:**
* §1: identities, (2)–(4), (3), the decoders, the sign.
* §2: the forward direction.
* §3: complete, including (5).
* §6: the construction.
* §7: complete.
* §8: complete.
* §9: complete.
* §10: the ρ arithmetic.
* The replays listed in §2.

**Not checked:**
* §2: the converse construction (L′ = K + ℤu/w) and the comparison with SELLING.
* §4: the same-lattice repair, the price-≤2 exclusion, the pivot-orbit invariant.
* §§5.1–5.2 and 5.5: the proposition and (13)–(14). §5.4 only as far as its tilt replay (N = 379).
* The cross-references to HSUPPLY, SELLING, ORDER and RAW.
* Priority.

The §5.3 isometry signature and the closure claims were replayed only via the author's script.

## Appendix — reviewer replay core (abridged)

* **Frames:** for X in (p/4, p): k = 4X − p. For a | X, b | X/a, g | X/(ab): I = (4gb² + a)/k, which must be an integer
  with gcd(I, 2b) = 1. Then d = X/(abg) and t = daI − b ≥ b. A second, (b,d,g,a)-loop enumerator agreed on four primes.
* **Planes:** adj(G) of (1), then exact LLL (Fractions), then box enumeration with |c_i| ≤ √(X·adj(R)_ii/det R). Each
  primitive normal is classified as vl (0,0,±1), lW (±1,0,0), vW (0,±1,0), UW (z = 0 and Ix = 2by), tilt (z = 0), or
  other.
* Commands: `timeout 90 uv run --offline --no-project python -B t{1..6}.py` under `ulimit -v 1000000`. The scratch
  directory was `/tmp/wild2rev.uIaLJG` and is not committed.
