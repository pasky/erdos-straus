# REVIEW_SHELTER_OPUSO — hostile Opus review of SHELTER §10 (c9cee4655, plus the corollaries at a66874307)

**Verdict: ACCEPT-WITH-FIXES.** The fixes concern wording, labels and §0. I found no mathematical error. **Triage: BARRIER-SCOPED** (agreed). **No CLAIMED proof.** No statement about ES at any prime follows from this work.

## Coverage (exact)
I checked these by hand, line by line:
* §10 at `c9cee4655`: the Theorem, Setup, Size race, Exposing the largest prime, the replacement/Bonferroni transfer, and Ranks.
* The additions at `a66874307` (`git diff c9cee4655 a66874307`, notes only): "A sharp generation statement", the exact 1/8 upper bound, deletion robustness, and "Generation versus payment".
* Both proposed FRONTIER B2 sentences.
* The parent's two corollaries, as they were messaged.

I assumed (4), (S), §3 and BP, as instructed. I did **not** check:
* the constants inside the GRH error terms beyond their orders of magnitude;
* the standard Lindeberg and method-of-moments details;
* anything outside §10 apart from reading the §5 face definitions and K's review;
* any scripts or data (§10 uses none).

One replay, in a fresh mktemp dir, using uv+sympy, under 40 s and 2 GB. For p∈{101,113}, every R≡3 (4) with R<p, and all 3 faces (159 cases), I confirmed:
* the full F₂ span of the Legendre vectors of the primes of Z ⇔ the generated subgroup has odd index in (ℤ/R)^× (that is, it contains the Sylow-2 subgroup);
* span ⇒ −1 lies in the subgroup;
* span on S ⇒ (p/R)=−1.

There were 0 mismatches.

## Line-by-line (§10)
* **Faces and reducedness for composite R.** The budgets are Z = p(p+R)/4 (X), p(R+1)/4 (S) and (pR+1)/4 (Y). All are integers because p≡1 and R≡3 (4). gcd(R,Z)=1 since R≤2T≤p, R≠p and R is odd. ✔
* **Vectors and parity.** Bits are Legendre symbols at the distinct primes of R, and parity = Jacobi (·/R). The face rules check out:
  * X: q|p+R gives (q/R)=(R/q)(−1/q)=(p/q).
  * Y: q|pR+1 gives the same.
  * S: q|R+1 gives +1, and the prime 2 (when R≡7 (8)) also gives +1.

  Matching v(g)=v(−1) on all coordinates makes −g a square at every prime of R, hence modulo M. This is more than (4) needs, which is fine for sufficiency. On S the target is v(−1)+v(p), which lies in the kernel exactly when (p/R)=−1. g=p·(product of counted q) divides Z, because the q are odd, distinct and >W. ✔
* **Eligibility.** For q∤p(p²−1), the four residues 0, −p, −p⁻¹, −1 are distinct (they would coincide only if p≡0, p≡1 or p²≡1). Excluding more q only weakens what is counted, so it is harmless for the lower bound. ✔
* **Size race.** All four model means are the *same* sum ∑1/q over the eligible q, so the symmetry is exact, not merely asymptotic. That sum is L−4log L+O_δ(1).
  * Cross-covariances are −∑1/q², which is bounded.
  * The CRT error is O(1) per class with modulus ≤Q^j=T^{o(1)}.
  * E[ω(R)−r₀] = log log W + 3 log L + O(1) = O(log L). Markov then gives o(√L), and the threshold L^{1/4}=o(√L).
  * The limit is P(N₀ is the minimum of 4 iid normals) = 1/4. ✔
* **Exposing the largest prime.** The D-smooth count ≤ ∑_{q≤D,j} log q·⌊2T/q^j⌋ / log T ≪ T log D/log T = T/L, which is o(T). The b² terms contribute ≪T/D. The decomposition (a, b>max(T/a,D,P⁺(a)), b≡3a (4)) is unique. ✔
  * The marks are reduced residues of b mod q: −pa⁻¹, −(pa)⁻¹ and −a⁻¹, which are distinct.
  * The sign is (p/a)(b/p), using p≡1 (4).
  * b=p is impossible. ✔
* **Replacement.** Under GRH each prescription has error O(√(2T/a) log²(pT)), with modulus ≤4pQ^J≤p³. Summed over a this gives ≪TD^{−1/2}.
  * The count is (1+6Q)^{J+1}=T^{O(1/L²)}. This is beaten by D^{−1/2}=T^{−1/(2L)}, and also beats log² p because T≥p^δ.
  * Bonferroni: the gap between adjacent truncations is the order-J term, and each J-set contains ≤2^J subsets. The model's order-J mass is ≤(6L)^J/J! ≤ (6e/100)^J → 0. ✔
  * The transfer of events that depend on (a, marks, sign) is valid in both directions. P(race ∧ sign=−1) = ½·P_model(race) + o(1) = 1/8 + o(1). ✔
* **Ranks.**
  * Coordinates: the map (bits at primes of a, parity) is invertible because v_b(R)=1. The vector of q does not depend on b. ✔
  * The conditional law of one face's marks given exactly r marks is r iid draws with weight 1/(q−2), conditioned on being distinct. The collision cost is ≤J²/(WL) → 0. ✔
  * Functionals take the form (q/d)(q/p)^e, which is a nonprincipal character of conductor ≤ap≤p², so GRH gives ∑_{W<q≤Q} χ(q)/q ≪ log²p/√W = O((log p)^{−3}). The omitted q and the 1/(q−2) adjustment cost O(log p/W).
  * Mean = o(1)/L, so (½+o(1/L))^r = (1+o(1))2^{−r} for r≤J.
  * Union bound: 2^{ω(R)−r} < 2^{−L^{1/4}}. ✔

  Assertions 1 and 2 together give ≥1/8−o_δ(1). The o(1) is uniform in p^δ≤T≤p/2. ✔

## The corollaries (a66874307)
* **Sylow-2 ⇔ span.** The kernel of the Legendre vector map on G=(ℤ/R)^× is G² (Hensel at odd prime powers, then CRT). Also dim G/G² = ω(R), since each factor is cyclic of even order.
  * H surjects onto G/G² ⇔ G/H has trivial 2-quotient ⇔ |G/H| is odd ⇔ H ⊇ Syl₂(G). ✔ (Replayed.)
  * −1 has order 2, so −1 ∈ H, which gives a positive supported w≡−1 mod R. ✔
* **Exact 1/8.**
  * S needs (p/R)=−1 even with all primes available, because every other prime of Z has parity 0. This holds for composite R too.
  * ω(Z)−r_i ≤ 2 (for p and 2) + O_δ(1) (primes >T≥p^δ, since Z≤p²) + the omitted primes ≤T, which have expected count O(log L): each odd q≤T contributes one residue, so 1/q+O(1/T). The divisors of p²−1 above W are negligible.
  * Markov gives r_i ≥ ω(R)−L^{1/4} ≥ r₀−L^{1/4} w.h.p.
  * The same CLT limit and fair sign give the upper bound 1/8+o_δ(1). ✔ Combined with the lower bound the result is exactly 1/8+o_δ(1). ✔
* **Deletion robustness** (≤L^{1/5} primes per face, not p). The union bound over deletion patterns among r≤J draws is ∑_{k≤L^{1/5}} C(r,k) ≤ (1+J)^{1+L^{1/5}} = 2^{O(L^{1/5} log L)}. Each deletion loses at most a factor 2. The total is 2^{o(L^{1/4})}, which the margin 2^{−L^{1/4}} absorbs. Deleting primes that are not marks is irrelevant. The parent's "J^{O(L^{.2})}=2^{o(L^{.25})}" agrees. ✔
* **Generation versus payment** (under BP via §3).
  * First slots: X=(p+R)/4 with b=p; S: X=p(R+1)/4 with b=1; Y: X=p(pR+1)/4 with b=1. So mX≤4p³ and the root condition holds (p≡1 (4); b=1 is trivial).
  * With H=max(4p³,p^A), the §3 count is O_{A,ε}(p^ε), and distinct labels give distinct first slots. So ≤p^{o(1)} labels have *any* supported word of cost ≤p^A, out of ≍T≥p^δ labels. The 1/8 survives. ✔
  * Quantifier order: A fixed, then p→∞, with an ineffective cutoff from BP. ✔
  * Payment with first slot X is equivalent to w≡−1 (R) with B(w)|Z ≤ p² (standard g·u, g·v parametrisation). So A=2 already shows that none of these faces pays, and the note's A=3 is correct. "Nothing against a rare paying label elsewhere" is right: ES at p needs only one label.

## Required fixes
1. **§0 Supplement §10 (line 19).** Bring it up to date:
   * exact 1/8+o_δ(1) for simultaneous Sylow-2 generation (PROVED rel. Dirichlet GRH), with finiteness ≥1/8−o(1);
   * the window (T^{1−η},T^{1+η}] statement and the "no supported −1 word of cost ≤p^A" statement are **CONDITIONAL on BP** Cor. 1.4 (empty-boundary Vojta) via §§3/5.

   The current line suggests everything is GRH-only.
2. **§10 Theorem.** "In fact one can insist on (p/R)=−1" is misleading: S-finiteness *forces* (p/R)=−1 for every label, including composite ones (see the first bullet under Exact 1/8). Say so. Optionally add that the finiteness fraction lies in [1/8−o(1), 1/2+o(1)].
3. **Proposed FRONTIER sentence.** Replace "generate the entire Sylow-2 subgroup" with "the budget primes generate a subgroup **containing** the Sylow-2 subgroup of (ℤ/R)^×". As written it can be read as "exactly Sylow-2". Also:
   * scope: prescribed large p≡1 (4), p^δ≤T≤p/2, R≡3 (4), δ fixed;
   * "Under BP too" → "additionally CONDITIONAL on BP Cor. 1.4 (ineffective; A fixed before p→∞)";
   * add "these labels do not pay (A=2 suffices); no ES conclusion".

   The older ≥1/8−o(1) finiteness sentence is correct; it is subsumed by the generation statement.
4. **Optional.** In "Size race", note that the four model means are identical, so the symmetry is exact. In "Generation versus payment", note that A=2 already covers every payment (B(w)|Z≤p²).

## Falsifiers tried
* Composite and square-full R: handled by the parity weighting, and M=1 is trivial.
* R≡7 (8) (prime 2 on S): parity 0, handled.
* q dividing a: impossible on the faces.
* b=p: impossible.
* Sign/race dependence: handled by the fair-sign transfer.
* Adversarial deletions: covered by the union bound.
* Small exhaustive replay (159 cases): 0 mismatches.
