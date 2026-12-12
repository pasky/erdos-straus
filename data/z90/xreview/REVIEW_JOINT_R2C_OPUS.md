# z90 JOINT R2c — Opus hostile cross-lab supplement

**Exact range `0440f300f..23b6b687f`** (single commit `23b6b687f`), read via `git diff`/`git show`.
* Files: `notes/z90/JOINT.md` (§0 R2c line, new §§15–17) and `scripts/z90_joint_trace.py`.
* External pointers checked to exist: `4b12d84bb:notes/z90/BRIDGE.md` §§14–15, and `notes/z84/LIT_SCOUT.md` for GRH.
* No master file is touched. Reviewer: Claude Opus (author lane: Astra), no descendants.

**Verdict: ACCEPT.** The following are correct as stated:
* the oriented-phase order formula r = d/(d,X);
* the Ramanujan-sum moment identity M_j = Σ c·T(r)^j;
* the two-sided integer bound (8);
* the uniform comparator inequality;
* the unconditional per-order concentration p^{2/3+o(1)} and the tail bounds;
* the resaturation lemma (r² | d ⇒ a zero-phase saturation at g·r), together with its honest identification with
  Q | x²;
* the §17 GRH comparator and deletion argument.

The decisive finite figures reproduce. I also checked the **actual phase orders from explicit J gluings** against the
formula on 1 440 marks: zero mismatches, including composite d and intermediate orders 1 < r < d. Triage NULL and
STATUS delta "none" are right. **Nothing is CLAIMED.** §17's retirement assessment is sound.

## Required (housekeeping)
* **H1.** The §0 Review line is stale. It still says "§§12 onward unreviewed" and does not cite
  `REVIEW_JOINT_R2B_OPUS.md` (reviewed at 0440f300f, file at 1fc81e213). It should cite that review and this file, and
  mark §§12–17 as reviewed.

## Earlier requirements
* R1/R2 (alias), C1 (BRIDGE dictionary) and L1 (GEOM_LATTICE dependency in the R2a label) are still in place.
* R2b had no required fixes. Its optional P1–P3 are **not** applied: the oriented II family in §14, the affine 22-column
  rank, and the wording on (q/p) = −1 and "hard". They remain optional. P1 matters only if §14 is quoted elsewhere.

## Optional
* **O1.** In §16, "As gtu = x ≤ 3p/4, one of tu, gu, gt is at most p^{2/3}" is followed by "Given that pair of
  parameters". Say explicitly that one counts the **ordered pair** (t,u), (g,u) or (g,t) with product ≤ p^{2/3}. That is
  ≪ p^{2/3} log p pairs. The product alone would not determine s in As = 4tu² + r.
* **O2.** In §15, the inequality E T⁵/E T⁴ > 1/2 is more than is needed. (8) only needs a ratio above 1/8. The proof
  gives a ratio ≥ 1 − (ζ(3)−1) − (ζ(4)−1) ≈ 0.716, so per gluing (8 E T⁵ − E T⁴)/7 ≥ 0.67·E T⁴ ≥ 0.67/d. Stating the
  ≫ 1/d constant would make "≫ Σ c/d" immediate.
* **O3.** In §16 the script prints mass (Σ c = 18 668 at 4801), not rows (12 488). The note's "18668 orbits" is correct
  because orbits are weighted by c. A word saying that rows ≠ orbits would avoid confusion.
* **O4.** In §17, the GRH input is used only to bound Σ 1/q over primes in one class mod 8A twisted by (·/p), with
  q ≥ p^{.94}. The modulus 8Ap exceeds q, so Siegel–Walfisz/BV do not apply pointwise. The label is correct; this
  explains why GRH is needed rather than assumed for convenience.

## What I verified

**§15, by hand.**
* (A,D) = 1, because (A,X) | p and p ∤ x.
* (p,D) = 1, by D = 4XY − pH.
* The cuts reproduce exactly the §12 terms with D ≤ p: 4 ∤ D gives v₂(g) = v₂(S), and the parities follow from AH = D + 4X².
* Every zero-phase Type I pair is included, since D | X ≤ 3p/4.
* The order of the oriented residue is the order of W₀'s class, D/(D,H,2X) with odd part d/(d,X) (using (A,d) = 1). The
  gluing preserves order, so r is independent of the gluing and of the sign. For prime powers the congruence 2Aa² ≡ −X²
  alone would **not** fix (d,a), so the discriminant-group argument is genuinely needed, and it is correct.
* The unit average of e(ua/d) is μ(r)/φ(r) (Ramanujan), and independence of u₁,…,u_j gives T^j.
* T ∈ [−1/2, 1/8] for odd r > 1.
* (8): M_{2j} − Z ≥ 0, and 8M_{2j+1} − M_{2j} − 7Z = Σ_{r>1} c T^{2j}(8T−1) ≤ 0. The rounding is valid because Z is an
  integer. Upper exactness holds when 4^j > Σ c.
* Comparator: E T^k = (1/d)Π_{ℓ|d}(1 + (−1)^k/(ℓ−1)^{k−1}), and the ratio bound follows from
  Π(1−a)(1−b) ≥ 1 − Σ(a+b) with ζ(4) − 1 + ζ(3) − 1 ≈ 0.284.

**§16, by hand.**
* t = (D,X) gives D = rt in both the odd and the even case.
* t | H (since (t,A) = 1), hence t | Y.
* The five identities u+v = gs, 4tuv = ps + r, As = 4tu² + r, Av = pu + gr and A(4gtv − p) = p² + 4g²tr, each checked by
  expansion.
* The three-way divisor recovery. The tails Σ_{r>R} ≪ p^{2/3+o(1)}R^{1−j} at R = p^{1/4}, giving p^{−1/12}, and at
  p^{2/9+ε}.
* Resaturation: r² | d ⇔ r | t ⇒ r | s, giving (g′,X′,Y′,H′,D′) = (gr, X/r, Y/r, H/r², t/r) with D′ | X′.
* Moving-table reading: m | x ⇔ r | t, and then B | L.
* Valuation check: r² | d ⇔ v_ℓ(Q) ≤ 2v_ℓ(x) at odd ℓ, i.e. Q | x². So this is the Type I condition again, as the note
  says.

**§17, by hand.**
* Marks: g = 1, X = (p+A)/4, H integral from q ≡ −p²/4 mod A, and Y > X.
* p ∤ Y: otherwise p | q, by pH + q = 4XY.
* (q/A) = −1 and (−2A/q) = 1 for q ≡ 3 (8).
* Local model: −p is allowed since (2p/q) = (2/q)(q/p) = 1, giving the zero-phase chance 2/(q−1).
* GRH: the twisted characters mod 8Ap are nonprincipal; the error is O(√U log² p) after averaging; the main term is
  U/φ(8A) ≫ √U·log² p since φ(A)² ≤ p^{.4} ≪ U. Summing about 0.06 log p dyads gives ≫ 1/φ(A), and then
  Σ_{A∈[p^{.15}, p^{.2}]} 1/φ(A) ≫ log p.
* Deletion: Σ_u τ(pu+1) ≤ p^{.06+o(1)} values of A, each of comparator mass ≤ (1 + p/A)p^{−.94} ≤ p^{−.09}, so o(1) in
  total.
* Empty boundary: q | X forces X = qu with u ≤ p^{.06}, and then pu ≡ −1 (A).
* Nonzero orders all equal q, so M₄ and M₅ equal Z + o(1).

The logic of "a smooth comparator is unstable under negligible-mass deletion" is sound. As the note says, it concerns a
p-dependent subpacket, not the full packet.

**Replays.**
* The author's `z90_joint_trace.py` (0.5 s) reproduces everything quoted:
  * j = 2 rounded lower bounds 3, 3, 4, 1, 5, 8, 4, 6, 6, 4, each equal to Z;
  * at 241 the j = 1 lower expression is −0.075;
  * at 4801, mass 18 668 with 27 of mass at r ≤ ⌊p^{1/4}⌋;
  * the only extra r > 1 mark with r² | d is at 193 (x = 50, g = 2, d = 125, r = 5), and the resaturated triple is
    checked by multiplication.
* The directed-floor rounding is valid for the claim: the printed ceiling equals Z, and V ≤ Z is proved.
* Independent replay (`/tmp/rj/r2c/indep_r2c.py`, my code). I re-enumerated the §15 packet: rows and mass agree, e.g.
  75/86 at 73, 116/138, 296/354, 339/408, 726/963.
* For every mark with second norm ≤ 2.5·10⁵ I then enumerated the J pairs (u,v) with saturation g and integral w/g.
  Asserted:
  * exactly 16c such pairs;
  * for each pair, exactly one a mod d with W/p = [−(Hu+2Xw₀) + 2a(D/d)ν]/D integral, W ≡ u (mod 2), and pairings
    −1 and 0;
  * the order d/(d,a) equals d/(d,X).
* Coverage: 1 440 marks at p ∈ {73, 97, 193, 241, 409}, of which 397 have composite d and 43 have 1 < r < d. There were
  zero mismatches. I skipped 112 marks with huge second norm. Exact rational (8M₅ − M₄)/7 matches the script's values
  (e.g. 2.7225, 2.9022, 3.5310, 0.8026, 4.6164), and its ceiling equals Z.

## Per-item verdicts

| item | verdict |
|---|---|
| §15 order r = d/(d,X), M_j identity, bound (8) | PROVED (elementary, rel. §12); orders replayed from explicit gluings |
| §15 uniform comparator | PROVED (elementary) |
| §16 per-order concentration and tails | PROVED (divisor bound) |
| §16 resaturation (r² \| d) and its Q \| x² identification | PROVED; no new pressure, as stated |
| §17 comparator mass ≫ log p and deletion to an empty-boundary packet | PROVED rel. Dirichlet GRH (unrefereed, as labelled) plus elementary deletion |
| §§15–16 numerics | EVIDENCE, reproduced |

Triage NULL is confirmed; at most a WAVES line is warranted. The checkpoint conclusion ("retire the frame route unless
the sparse carrier set can be controlled") follows from §§16–17. **No CLAIMED ES statement.**

## Not checked
* `4b12d84bb:notes/z90/BRIDGE.md` §§14–15 beyond confirming that they exist.
* The quantitative GRH constants.
* §17 numerically: its exponents are asymptotic, and no finite instance was run.
* Marks with second norm > 2.5·10⁵ in my J replay, and p > 409 in that replay (the script's own panel goes to 4801).
