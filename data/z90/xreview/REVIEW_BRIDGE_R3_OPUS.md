# z90 BRIDGE R3a: hostile cross-lab review by Opus

**Assigned range: `e9de73b0c..740687d9f`** (one commit, `740687d9f`). I reviewed the exact blobs via `git show 740687d9f:…`:
* `notes/z90/BRIDGE.md`: §0, and new §§19–21;
* `scripts/z90_bridge_twist.py`.

No master file is touched. Reviewer: Claude Opus (author lane: Astra). Single pass, no descendants. External source
(supplied by es-director/user, read locally): Ye Tian, *Congruent numbers and Heegner points*, arXiv:1210.8231v1.
* `/tmp/es90-tian.txt` lines 57–69: Thm 1.3.
* `/tmp/es90-tian-full.txt` lines ≈1829–1860: Lemma 5.1 and its proof.

## Verdict

**ACCEPT §§19–21 mathematically. One required label change (RT1), and it is an *upgrade*.** The congruent-number
hypothesis in §20 is **not needed** for the class actually used. Tian's Theorem 1.3, with the criterion of Lemma 5.1,
proves rank E^{(pq)}(ℚ) = 1 unconditionally for every D = pq with:
* p ≡ 1 (mod 8) prime;
* q ≡ 7 (mod 8) prime;
* (q/p) = −1.

So the §20 branch lemma, and the marked integral data (r, s, a, b) at **every** such p and q, are PROVED relative to
Tian's theorem. They do not depend on CNC or BSD.

**There is no ES consequence.** This makes the §21 gap analysis sharper rather than weaker:
* the ES condition at row q (an opposite pair of divisors of K mod q) is untouched;
* the triangle contributes only G = gcd(rs, K) and a location restriction.

Any implication from triangle supply to ES at these rows would now be unconditional, and none is claimed. Triage NULL
stands. **No STATUS promotion. No ES claim.**

## RT1 (required): Tian's theorem removes the CNC hypothesis for D = pq in this class

**What the source says (checked against the text).**
* **Thm 1.3.** Let n = p₀p₁⋯p_k be a product of distinct odd primes with p_i ≡ 1 (mod 8) for 1 ≤ i ≤ k. Let A be the
  ideal class group of K = ℚ(√−2n), and assume (1.1): dim_{𝔽₂}(A[4]/A[2]) = 0 if n ≡ ±3 (mod 8), and 1 otherwise. Let
  m = n or 2n with m ≡ 5, 6, 7 (mod 8), and E^{(m)}: my² = x³ − x. Then rank E^{(m)}(ℚ) = 1 = ord_{s=1} L, and Ш is
  finite of odd order.
* **Lemma 5.1.** Assume additionally p₀ ≢ 1 (mod 8). Let G be the graph on the vertices p₀, …, p_k, with an edge p_ip_j
  when (p_i/p_j) = −1. Then (1.1) holds ⇔ there is no proper even partition ⇔ G has an odd number of spanning trees.
  The proof's criterion: [ϖ_d] ∈ 2A iff (d/ℓ) = 1 for all ℓ | n/d and ((2n/d)/ℓ) = 1 for all ℓ | d.

**Application.** Take p₀ = q ≡ 7 (mod 8) (≢ 1) and p₁ = p ≡ 1 (mod 8), with k = 1.
* (q/p) = (p/q) = −1 by reciprocity, so G is a single edge. It has exactly one spanning tree, which is odd, so (1.1)
  holds.
* n = pq ≡ 7 (mod 8) is not ±3, so dimension 1 is the required value.
* m = n = pq ≡ 7 (mod 8) is allowed.
* E^{(m)}: my² = x³ − x is isomorphic to Y² = X³ − m²X via X = mx, Y = m²y. That is exactly the note's
  y² = x³ − D²x.
* Hence **rank = 1** and D = pq is a congruent number. This is unconditional relative to Tian.

**Direct check of (1.1) by the proof's criterion.** For d | pq:
* d = 1 gives the trivial class.
* d = pq: (2/p) = (2/q) = 1, so [ϖ_n] ∈ 2A.
* d = p fails, because (p/q) = −1.
* d = q fails, because (q/p) = −1.

So 2A ∩ A[2] = {0, [ϖ]}, and dim A[4]/A[2] = 1. ✓

**Rédei cross-check (independent).** Write disc(K) = −8pq = 8·(−q)·p as prime discriminants.
* Off-diagonal Kronecker symbols:
  * (p/2) = 1 and (−q/2) = 1, using −q ≡ 1 (mod 8);
  * (8/p) = 1 and (8/q) = 1;
  * (−q/p) = −1 and (p/q) = −1.
* So the Rédei matrix over 𝔽₂ has rows 2: (0 0 0), p: (0 1 1), q: (0 1 1). Its rank is 1, giving
  4-rank = t − 1 − rank = 3 − 1 − 1 = 1. ✓

**Numerical confirmation** (PARI/GP 2.17.2 via cypari2; script `/tmp/xrb/r3/tian.py`, outside the repository).
* **Class groups.** For all 109 pairs p ≤ 400, q ≤ 200 in the class, `quadclassunit(−8pq).cyc` has exactly one invariant
  divisible by 4.
* **Ranks.** For the first 25 pairs, `ellrank` on y² = x³ − (pq)²x returns rank bounds [1, 1] in all 25. A point is listed
  in 17 of them. In the other 8, PARI returned bounds [1, 1] but listed no point; I did not chase those.

**Required action.**
* In §20 and in the §0 Scope, replace "triangle supply CONDITIONAL on the congruent number conjecture" with "PROVED
  relative to Tian (arXiv:1210.8231 Thm 1.3 with Lemma 5.1: one-edge graph p–q)". Keep the hypothesis CNC/BSD only as an
  explanatory remark.
* State the scope exactly: D = pq with p ≡ 1 (8), q ≡ 7 (8), (q/p) = −1. **Make no composite-D or other-class
  claim.**
* Tian's Remark 1.2 attributes the k = 1 (two-prime) existence results to Monsky and Gross. Priority for this exact
  class (possibly Monsky 1990) is not checked here, and citing Tian suffices.
* This is a label *upgrade*. Per AGENTS §5 it propagates via the next export after review. This review is that review for
  the note-level claim.
* Note the bibliographic gap: I read arXiv v1, and the published version (Camb. J. Math., 2014, from memory) was not
  checked.

## §20 branch lemma: checked, correct

* **ε_p.** It is well defined: √2 ∈ 𝔽_p, (1+√2)(1−√2) = −1 and (−1/p) = 1. Also −1 ± √2 = −(1 ∓ √2) has the same
  symbol.
* **Setup.** A primitive triangle has area mn(m−n)(m+n). The factors are pairwise coprime, so each is a square times one
  of {1, p, q, pq}.
* **p and q in the same factor.**
  * The three factors prime to p have pairwise ratios in ⟨−1, 2⟩ mod p. Checked in all four cases (p | m, n, m+n,
    m−n).
  * Both −1 and 2 are squares mod p, so the three factors share one quadratic sign.
  * Since (q/p) = −1, q must share the p-factor, giving a D-factor, and the other three are squares. ✓
* **m and m+n excluded.** 2m (resp. m+n) would be a sum of two coprime squares divisible by q to an odd power. ✓
* **n excluded.**
  * n even: if m were even, the odd squares m ± n would sum to 2m ≡ 2 (mod 8), while 2m ≡ 0 (mod 8).
  * The new legs (w₊ ± w₋)/2 have hypotenuse v = √m and area n/4 = D(u/2)².
  * This contradicts minimality. ✓ (Fermat descent.)
* **The A, B shape.**
  * m − n = Dw² ≡ 7 (mod 8) forces x even, indeed 4 | x.
  * Parametrize with r odd and s even, so A, B = x ± y, with AB = Dw², gcd = 1, and both odd.
  * A ≡ 1 and B ≡ 7 (mod 8) (both s ≡ 0 and s ≡ 2 mod 4 checked). So A's square class is 1 or p, and q is in B.
* **Branches.**
  * p | A ⇒ r/s ≡ −1 ± √2 and B ≡ −A + 4rs ≡ 4rs, so (B/p) = ε_p = (q/p) = −1.
  * p | B ⇒ r/s ≡ 1 ± √2 and A ≡ 4rs, so (A/p) = ε_p = +1.
  * (rs, AB) = 1. Since exactly one branch occurs, ε_p selects it. ✓
* **Converse.** x² − y² = D(ab)², and (x², y²) as Euclid parameters gives area D·□. ✓
* **Minimality is only used to exclude the n-factor case.** Any triangle in the terminal class (D-factor = m−n) has the
  branch shape.

**Independent check with actual Mordell–Weil points** (`tian.py`). In the 17 cases where PARI listed a point:
* I took the generator, converted it to a primitive triangle, and ran the descent until the D-factor is m−n.
* The m- and m+n-factor cases never occurred, as the lemma predicts.
* I solved for (r, s) and tested the branch shape against ε_p: **17/17 correct**. Both branches occur: ε = −1 at
  p = 17, 73, 89 and ε = +1 at p = 41.
* Examples: (17, 7; r, s = 3, 2), (41, 7; 169, 408), (89, 23; 7, 4).

## §21 height/window transfer: checked, correct

* **K.** K = (P+Q)/4 is integral, since p + q ≡ 1 + pq ≡ 0 (mod 8). K = rs − P(a²−1)/4 − Q(b²−1)/4 follows from
  4rs = Pa² + Qb².
* **Residuals.** q/(pK) on the X-row, and q/K on the Y-row.
* **Sufficient pair.** u, v | K coprime with q | u+v gives the split (standard Type II).
* **q ∤ r+s.** B = (r+s)² − 2r², and q | B.
* **G.** G = gcd(rs, (a²−b²)/4), via rs = b²K + P(a²−b²)/4 and gcd(rs, Pb) = 1. (a²−b²)/4 is integral since a, b are
  odd.
* **Location.**
  * For l | r, (−P/l) = 1; for l | s, (P/l) = 1.
  * (l/q) = (p/l), from q ≡ −p or −p⁻¹ (mod l) and q ≡ 3 (mod 4).
  * (2/·) = 1 at both p and q.
  * So in the split case a successful pair needs a prime l | r with l ≡ 3 (4) and (p/l) = −1. ✓
* **Range of q.**
  * Split: q ≤ u+v ≤ K+1, so 3q ≤ p+4.
  * Joined: q(4euf − p) = 1 + 4eu² with eu ≤ (p−1)/2, so q ≤ 1 + (p−1)².
* **The a = b = 1 case.** rs = K and √2−1 < r/s < √2+1, so r, s ≍ √K. ✓

## §19 Hall test: checked, correct

* **Prescribed-input part.** Assume row 3 misses at p ≡ 1 (24). Then every prime factor of T = (p+3)/4 is ≡ 1 (3) (and T
  is odd).
  * For ℓ ≡ 2 (3) and t | T: k = (p+4ℓt)/3 ≡ 3 (4), and C_k = t(T/t + ℓ)/3.
  * Hence t | C_k and ℓ ∤ C_k (ℓ ∤ T), so ℓ¹ is the unique deficient prime power.
  * k < p needs ℓt < p/2, so the note's t ≤ p/(4ℓ) is sufficient. ✓
* **Unconditional packet (PNT in APs + Linnik).**
  * k_i ≡ −1 (mod 4t_i) and k_i ≡ 2 (mod 11).
  * Distinctness: k ≫ p/W must divide 44(t_i − t_j).
  * Static miss at D_i (D_i ≡ 1 mod 11).
  * Moving misses: D_i(X_{k_i} − r) − r = C_{D_i} − D_i s_i, which is O(W²), with square below r.
  * Mode-II: m = C/t ≫ p/W² would divide 1 + D_i + 44t_i.
  * Linnik gives log p ≪ W, so J ≫ log p/log log p.
* **Dickson part.**
  * Local admissibility at each t_i requires D_i ≢ 44t_j (mod t_i).
  * At D_j: 44(t_i − t_j) ≢ 0.
  * At 2, 3, 5, 7: 89 is a unit.
  * At primes ≤ J+1: avoid p ≡ −88 or 0.
  * Elsewhere each of the J+1 forms excludes at most one class.

  Correct, and correctly CONDITIONAL.
* **Instance check** (`/tmp/xrb/r3/hall.py`). With J = 3, t = 211, 223, 227 and D = 683, 727, 859, the CRT/AP prime
  p = 84791364253431481779369218053969801 satisfies:
  * every congruence;
  * the uniqueness of the 11¹ deficit;
  * the static miss at D_i;
  * both moving misses;
  * the mode-II failures;
  * distinct labels.

## Replay

* **Author script.** `scripts/z90_bridge_twist.py` (0.5 s) reproduces every listed tuple (K, G) and the census
  1537 / 8 / 186 / 1. It confirms ε_p = −1 automatically on every a = b = 1 split input, as the branch lemma predicts.
  It gives τ(T) = 2 and 8 "Hall" charges at 3153419441929 and 6955940568721.
* **Scratch-run notes (my errors, not the note's).**
  * My first branch-lemma brute force factored D by iterating `primerange(2, D)` and was too slow. It was stopped, and I
    replaced it with the PARI generator-point check.
  * A `pkill -f` pattern killed my own shell; nothing else was affected.
  * My first §19 instance used W = 60, which has too few admissible D_i, so the CRT lists were misaligned. With W = 200 it
    passes.
  * The old `/tmp/xrb/r2c/indep.py` process was stopped by es-director, as noted.

## Optional

* State that the branch shape holds for **any** terminal triangle, not just a minimal one. Minimality is used only to
  exclude the n-factor case.
* For p ≡ 1 (mod 8), ε_p = ((1+√2)/p) is classically expressible via the quartic symbol (2/p)₄ (Barrucand–Cohn type,
  from memory, not checked). A remark could help readers.
* §21 should say explicitly that, with Tian, the supply is unconditional at every eligible q. The "every point on every
  eligible twist avoids G" reformulation of a bad p is therefore a statement about Tian rank-one curves.

## What I did NOT check

* Tian's proofs themselves, or the published version.
* The cited Lemma 2.2 of [7] and Lemma 2 of [18] (even partitions ⇔ odd spanning trees). For the one-edge graph this is
  immediate: no proper even partition exists, since each endpoint has exactly one edge to the other side.
* Priority (Monsky, Gross) for the two-prime class.
* The 8 PARI cases without a listed point.
* JOINT §6 mode-II definitions, beyond the arithmetic the note states.

## Promotion recommendation

* **STATUS:** none.
* **WAVES:** a NULL line along these lines: "BRIDGE R3a: deficit reuse is forced by the miss itself (§19); for every
  p≡1 (8) and every q≡7 (8) with (q/p)=−1, D=pq has rank 1 by Tian Thm 1.3/Lemma 5.1 (unconditional; was labelled CNC).
  The descent gives marked (r,s,a,b) with branch fixed by ε_p=((1+√2)/p). ES at the selected row still needs an opposite
  divisor pair of K mod q; the triangle supplies only gcd(rs,K). No ES consequence."
* **FRONTIER §6:** optionally one line recording that congruent-number twist supply for pq is a theorem here and carries
  no ES information beyond G's location.
