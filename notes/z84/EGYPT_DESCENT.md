Result: The Zagier-type higher-dimensional involution programme and the 4-term → 3-term merge descent for ES(p) were built and screened: the natural 4-term relaxation has odd cardinality for **every** n (proved, "dyadic tower"), so its parity is square-blind and is carried by non-ES fixed points; no decorated odd-count law exists in 15 residue menus on exhaustive Type I + II solution lists — the only parity laws found are fixed-slice divisor identities (all proved, Prop. 6), none odd on 𝔐; every merge step is a moving-modulus divisor-class query. **No proof or disproof of ES is claimed.**            Label: Assessment (containing PROVED lemmas §2 and CERTIFIED finite censuses §3)
Scope: PROVED: Lemmas 1, 2, 5, Theorem 3, Corollary 4, Proposition 6 (elementary, self-contained). CERTIFIED (one C enumerator with exact per-line verification, cross-checked against an independent sympy enumerator for p ≤ 997): all Type I and Type II solutions of 4/p for the 3018 primes p ≡ 1 (4), p ≤ 59 981, and for the 2822 primes p ≤ 1 199 689 in 𝔐 = {1, 121, 169, 289, 361, 529} mod 840; flip graphs for the 14 primes p ≡ 1 (4), p ≤ 113. NOT claimed: that parity / involution or descent proofs of ES are impossible; anything about decorations outside the 15 listed menus, about primes outside the two samples, or about the large hard primes of F4 (not enumerated). The parity bookkeeping of §2.1 overlaps the prior campaign item quoted in FRONTIER §6 (`Z62_PARITY.md` Lemma P0, `Z52D_PARITY.md`), which per the lane rule was not re-read; no novelty is claimed for it.
Review: cross-model (data/z84/xreview/REVIEW_EGYPT_DESCENT_R1_ASTRA.md)
Triage: NULL
STATUS delta: none

# EGYPT_DESCENT — Zagier-style relaxation and Egyptian-fraction descent (z84, lane 8)

Throughout p is a prime, p ≡ 1 (mod 4), and (·/·) is the Legendre/Jacobi symbol.

## 1. Coordinates and the exhaustive enumerator

In a solution 4/p = 1/X + 1/Y + 1/Z the smallest denominator x lies in (p/4, 3p/4] and is prime to p. Put m = 4x − p
(so m ≡ 3 mod 4, 0 < m ≤ 2p, gcd(m, px) = 1). Exactly one or two denominators are divisible by p:

* **Type II** (p divides two): quadruples (a, b, c, d), gcd(a, b) = 1, with **c(4abd − p) = a + b**;
  (X, Y, Z) = (abd, p·acd, p·bcd), x = abd, m = 4abd − p = (a + b)/c. The (★) line is c = 1.
* **Type I** (p divides one): quadruples (a, b, d, e), gcd(a, b) = 1, p ∤ e, with **e(4abd − 1) = p(a + b)**;
  (X, Y, Z) = (ade, bde, p·abd); put k = (4abd − 1)/p, so k ≡ 3 (4) and ke = a + b.

Equivalently: Type II ⟺ ∃ a, b, d with (4abd − p) | (a + b); Type I ⟺ ∃ a, b, d, k with pk + 1 = 4abd and k | (a + b).
In divisor form, with x and m as above: Type II ⟺ ∃ d′ | x², d′ ≡ −x (mod m); Type I ⟺ ∃ d′ | x², 4d′ ≡ −1 (mod m).
(These are the standard Elsholtz–Tao coordinates; nothing here is new.)

`scripts/z84_egypt_descent_enum.c` enumerates all solutions through the divisor form and re-verifies each emitted line
by exact integer arithmetic. It reproduces the fourteen-item (★)-zero list on its ranges (c = 1 count is 0 exactly at
409, 577, 5569, 9601, 23929 among p ≤ 59 981, and at 5569, 9601, 83449, 102001, 712321 among 𝔐-primes ≤ 1 199 689) and
the FRONTIER §4 item 14 datum that 3361 has exactly two Type II solutions.

## 2. Proved statements

### 2.1 Bookkeeping (not new)

If σ₁, σ₂ are involutions of a finite set S then |Fix σ₁| ≡ |S| ≡ |Fix σ₂| (mod 2). So a Zagier-type certificate for
ES(p) — a set S(p), an involution σ₁ whose fixed points map to ES solutions, and a second involution σ₂ with an odd
number of fixed points — is the same thing as a set F(p) = Fix σ₁ of **odd** cardinality mapping to ES solutions. The
whole question is which decorated sets of solutions have odd cardinality at every prime.

### 2.2 Lemma 1 (free symmetries)

For a prime p ≡ 1 (4): S₃ acts freely on the ordered solutions of 4/p = 1/X + 1/Y + 1/Z, and the swap a ↔ b acts freely
on the Type II quadruples and on the Type I quadruples. Hence every S₃-stable set of ordered solutions has cardinality
≡ 0 (mod 6), and every swap-stable set of quadruples is even.

*Proof.* A solution with two equal denominators is 2/u + 1/v = 4/p. If u is odd then v = pu/(2(2u − p)) has odd
numerator and even denominator. If u = 2u′ then 1/u′ + 1/v = 4/p, i.e. (4u′ − p)(4v − p) = p² with both factors positive and ≡ 3 (4),
but every divisor of p² is ≡ 1 (4). Three equal denominators would need 4 | 3p. In the coordinates of §1, a = b forces
a = b = 1 (gcd). Type II: c(4d − p) = 2 with 4d − p odd forces 4d − p = 1, p ≡ 3 (4). Type I: e(4d − 1) = 2p with
p | 4d − 1 odd forces 4d − 1 = p, p ≡ 3 (4). ∎

### 2.3 Lemma 2 (quadratic-residue orientation; a repackaging of T1)

Let p ≡ 1 (4) be prime.
* Type II (a, b, c, d): **(a/p)(b/p) = −1**, (d/p) = −(m/p) and (x/p) = (m/p), where m = 4abd − p, x = abd.
* Type I (a, b, d, e): **(a/p)(b/p) = −1** and (d/p) = −1.

So in every solution exactly one of a, b is a quadratic residue mod p: the free swap of Lemma 1 is broken canonically
by the quadratic character of p.

*Proof.* Type II. One has a, b, d < p (d ≤ x < p; and cm = a + b ≥ m = 4abd − p gives a(4bd − 1) ≤ p + b) and
gcd(abd, m) = 1 (a common prime would divide p). Let t ∈ {a, b, d}. Since
p ≡ −m (mod 4abd): if t is odd, (t/p) = (p/t) = (−m/t) = (−1/t)(m/t) = (−1/t)(t/m)(−1)^{(t−1)/2·(m−1)/2} = (t/m), because
m ≡ 3 (4); if t is even then 8 | 4abd, so p ≡ −m (mod 8) and (2/p) = (2/m), and the odd part is treated as before. Hence
(t/p) = (t/m) (Jacobi symbol). As b ≡ −a (mod m), (ab/m) = (−a²/m) = (−1/m) = −1. As 4abd ≡ p (mod m),
(abd/m) = (p/m) = (m/p), so (d/m) = −(m/p). Type I: the same argument with k in place of m (pk ≡ −1 mod 4abd, k ≡ 3 (4),
gcd(k, abd) = 1) gives (t/p) = (t/k) for t ∈ {a, b, d}; b ≡ −a (mod k) gives (ab/k) = −1, and 4abd ≡ 1 (mod k) gives
(abd/k) = 1, so (d/k) = −1. ∎

*Remark (F1).* The same computation with an odd n ≡ 1 (4) in place of p and Jacobi symbols mod n (under the coprimality
gcd(abd, n) = 1) gives (ab/n) = −1, impossible when n is a square: this is the known T1 (FRONTIER §4 item 1), and it is
the **only** place in this note where non-squareness enters. Verified on all 672 602 solution lines of the two samples
(`check.py legendre`: 0 violations).

### 2.4 Theorem 3 (coordinate-merge parity calculus, "dyadic tower")

For c = (c₁, …, c_k) ∈ ℕ^k and a rational r > 0 let E(c; r) = {x ∈ ℕ^k : Σ c_i/x_i = r} (a finite set). If c_i = c_j,
the transposition (i j) acts on E(c; r) with fixed set ≅ E(c′; r), where c′ replaces the entries i, j by the single entry
2c_i. Consequently |E(c; r)| ≡ |E(c′; r)| (mod 2), and:

1. for every n ≥ 1 and j ≥ 0, the number of ordered representations of 2^j/n as a sum of 2^j unit fractions is **odd**;
   in particular N₄(n) := |E(1,1,1,1; 4/n)| is odd for every n — prime, square or composite;
2. W(n) := E(2,1,1; 4/n) = {(z, x, y) : 1/x + 1/y + 2/z = 4/n} has odd cardinality for every n;
3. for odd n, |E(1,1,1,1; 8/n)| is **even**;
4. for odd n, the ordered ES count |E(1,1,1; 4/n)| is even (≡ 0 mod 6 at primes p ≡ 1 (4), Lemma 1);
5. for primes p ≡ 1 (4), N₄(p) ≡ 0 (mod 3).

*Proof.* The fixed-set statement is the substitution x_i = x_j. (1): pair the coordinates; the fixed set of the product of
the 2^{j−1} transpositions is E(2, …, 2; 2^j/n) = E(1, …, 1; 2^{j−1}/n) with 2^{j−1} coordinates; induct down to
E(1; 1/n) = {n}. (2): merge the two 1's: E(2,2; 4/n) = E(1,1; 2/n), odd by (1). (3): E(1⁴; 8/n) → E(2,2; 8/n) = E(1,1; 4/n)
→ E(2; 4/n) = {x : 2x = n} = ∅. (4): E(1,1,1; 4/n) → E(2,1; 4/n); for odd u, v = nu/(2(2u − n)) is not an integer;
for u = 2u′ one gets E(1,1; 4/n) ↔ {δ | n² : δ ≡ −n (mod 4)}, on which δ ↦ n²/δ is a free involution (δ = n would need
2n ≡ 0 mod 4). (5): the 3-cycle on the first three coordinates has fixed set E(3,1; 4/p) = {(y, w) : 3/y + 1/w = 4/p};
y = 3pw/(4w − p). If p ∤ w then gcd(4w − p, pw) = 1, so 4w − p | 3, w = (p + 3)/4. If w = pw″ then 4w″ − 1 | 3p, so
4w″ − 1 ∈ {3, 3p} (p and 1 are ≢ 3 mod 4), giving (y, w) = (p, p) and ((3p+1)/4, p(3p+1)/4). Three fixed points. ∎

Checked by exhaustive enumeration for all odd n ≤ 45 (`data/z84/egypt_descent/tower_check_45.txt`, "ALL OK").

### 2.5 Corollary 4 (what the Zagier scheme on the 4-term relaxation proves)

Take S = E(1,1,1,1; 4/n) and σ₁ = swap of the last two coordinates. Then Fix σ₁ = W(n) = W_ev ⊔ W_odd (by the parity of
the doubled denominator z), W_ev ≅ ordered ES solutions of 4/n via z = 2z′, and

  |S| ≡ |W(n)| ≡ 1,  |W_ev(n)| ≡ 0,  |W_odd(n)| ≡ 1 (mod 2)  for **every odd n**.

So the relaxation "one equality recovers ES" exists and *does* have odd cardinality, with no σ₂ needed — but
* the oddness holds at odd squares as well (F1 fails: no step is false at n = m²), and it is carried entirely by W_odd,
  ultimately by the trivial point (n, n, n, n); at a prime p ≡ 1 (4) the swap x ↔ y on W_odd(p) has exactly the three
  fixed points (z, x, x) with (x, z) ∈ E(1,1; 2/p) = {(p, p), ((p+1)/2, p(p+1)/2), (p(p+1)/2, (p+1)/2)};
* it is 4-specific only in the sense "number of terms = numerator" (item 3: the 4-term count for 8/n is even), which is
  not the ES situation (3 terms, numerator 4);
* it proves W_odd(p) ≠ ∅, which (p, p, p) witnesses.

Within the family E(c; r) every coordinate involution is of this kind, and the parities it computes are: tower sets odd,
ES sets even. A Zagier proof of ES must therefore use an involution that is **not** a coordinate symmetry and whose fixed
set is an oriented/decorated subset of solutions (Lemma 1); the canonical T1-bearing orientation is Lemma 2. §3.2 tests
which decorated subsets have odd size.

### 2.6 Lemma 5 (flip lemma)

For a reduced fraction α/β, the ordered pairs (u, v) with 1/u + 1/v = α/β correspond bijectively to the divisors δ | β²
with δ ≡ −β (mod α), by δ = αu − β. Their number is odd iff α ∈ {1, 2}.

*Proof.* (αu − β)(αv − β) = β² and αu > β; conversely β²/δ ≡ −β (mod α) because gcd(α, β) = 1. The swap u ↔ v is
δ ↦ β²/δ, fixed iff δ = β iff α | 2β iff α | 2. ∎

So in the 2-flip graph G₄(p) of §3.3 a node is mergeable iff some pair of its terms has a sum with reduced numerator 1,
and **every flip is a query "does β² have a divisor in the class −β mod α", where α is the numerator of the current
pair sum** — a modulus tied to the node. This is the tied-modulus problem B2 (FRONTIER §4 item 4) verbatim; a descent
rule that "must" find a flip needs a divisor-in-class theorem for a modulus that moves with the walk.

### 2.7 Proposition 6 (fixed-slice identities: the only parity laws found)

Let p ≡ 1 (4) be prime and i, j, D ≥ 1 with max(i, j) < p. Counts are of quadruples as in §1 (a < b, gcd(a, b) = 1).

(a) Type II{a = j, c = i} ↔ {δ | pi + j : δ ≡ −1 (mod 4ij), b := (pi + j)/δ > j, gcd(b, j) = 1}, via δ = 4ijd − 1.
(b) Type I{a = i, e = j} ↔ {δ | pi + j : δ ≡ −p (mod 4ij), b := (pi + j)/δ > i, gcd(b, i) = 1}, via δ = 4ijd − p.
(c) **Slice duality.** If gcd(i, j) = 1 and p ≡ 1 (mod 4ij), then
    #Type II{a = j, c = i} = #Type I{a = i, e = j} = #{δ | pi + j : δ ≡ −1 (mod 4ij)}.
(d) If p > 4D: Type II{a = 1, d = D} ↔ {δ | p + 4D : δ ≡ −1 (mod 4D)}, via δ = 4Dc − 1. If moreover p ≡ 1 (mod 4D)
    and p + 4D is not a square, this number is **even**.
(e) Pinned cells: #Type II{a = c = d = 1} = [p ≡ 2 (3)]; #Type I{a = 1, d = 2} = [p ≡ 5 (8)];
    #Type II{(a,c,d) = (1,1,2)} + #Type II{(1,2,1)} + #Type II{(2,1,1)} = [(p/7) = −1] for p > 5.

*Proof.* (a) c(4abd − p) = a + b with (a, c) = (j, i) reads b(4ijd − 1) = pi + j; conversely such δ, b give d and
m = 4jbd − p = (j + b)/i > 0. (b) e(4abd − 1) = p(a + b) with (a, e) = (i, j) reads b(4ijd − p) = pi + j; conversely
j(4ibd − 1) = p(i + b), and p ∤ j. (c) The classes −1 and −p coincide. For δ ≡ −1, b ≡ −(pi + j) ≡ −(i + j) (mod 4ij), so
b ≥ 4ij − i − j > max(i, j); and gcd(b, j) | gcd(pi, j) = 1, gcd(b, i) | gcd(j, i) = 1. So all side conditions hold.
(d) c(4Db − p) = 1 + b reads b(4Dc − 1) = pc + 1; since 4D(pc + 1) = p(4Dc − 1) + (p + 4D) and gcd(4Dc − 1, 4D) = 1,
this is 4Dc − 1 | p + 4D, and b > 1 because p > 4D. If p + 4D ≡ 1 (mod 4D), δ ↦ (p + 4D)/δ preserves the class −1 and is
free unless δ² = p + 4D. (e) 3b = p + 1; k(8e − p) = 9 with k ≡ 3 (4) forces k = 3, e = (p + 3)/8; 7b = p + 1, 2p + 1,
p + 2 (the last needs b > 2, true for p > 5), i.e. p ≡ 6, 3, 5 (mod 7). ∎

Each of these counts is a divisor-class count of a **fixed linear polynomial in p with a fixed modulus** — the
Mordell-identity class (B1). (d) with D = 1 is a miniature Zagier moment: p + 4 is a square only for p = 5. On 𝔐 one
has p ≡ 1 (mod 24), so (c) applies to every coprime pair with ij | 6, and p + 12 ≡ 5 (mod 8) is never a square.
Verified on both samples for all i, j, D ≤ 6 (`lemma_checks.txt`: 0 violations in 210 220 + 61 616 + 35 030 instances of (a,b), (c), (d)).
Proposition 6 accounts for **every** dependency printed by the rank test of §3.2: six on the sample p ≤ 59 981 ((e)
three times; (c) with i = j = 1; (d) with D = 1; and two cells that are both [p = 13], namely Type I{(a,d,e) = (1,2,2)}
by (e) and Type I{(2,2,1)} by (b) — where the exceptions at p = 5 of (d) and of the mod-7 item of (e) are absorbed by the
cell Type I{(1,2,1)} = [p = 5]); nine on 𝔐 ((c) for (i, j) ∈ {(1,1), (2,1), (3,1), (1,2), (3,2), (1,3), (2,3)}, and (d)
for D = 1, 3). None of them makes a decorated count odd on 𝔐.

## 3. Certified censuses

Replay commands are in §6. Solution files: `/tmp/z84_sols_60000.txt` (314 637 lines, sha256 44f77b82…557cc7) and
`/tmp/z84_sols_M.txt` (357 965 lines, sha256 eb23b625…dfa801); regenerated in 13 s and ≈ 5 min.

### 3.1 Raw parities (the mandatory first check)

| count (unordered) | primes p ≡ 1 (4), p ≤ 59 981: even / odd | 𝔐-primes ≤ 1 199 689: even / odd |
|---|---|---|
| g = all solutions | 1503 / 1515 | 1397 / 1425 |
| Type I | 1487 / 1531 | 1433 / 1389 |
| Type II | 1482 / 1536 | 1384 / 1438 |
| (★) (c = 1), unordered | 1519 / 1499 | 1379 / 1443 |

Small table with squares and numerator 8: `data/z84/egypt_descent/parity_M{4,8}_1000.txt` (independent sympy
enumerator; all primes and odd squares ≤ 1000). At the odd squares 9, …, 961 there is no solution of primitive Type I/II
shape (n divides exactly one or two denominators, the others prime to n; T1), while g(m²) > 0; 8/11, 8/17, 8/131, 8/241
have g = 0. The ordered counts are always even (Theorem 3, item 4) and the unordered ones take both parities about
equally often, so no undecorated count can be the odd set of a Zagier certificate.

### 3.2 Decorated odd-count laws: F₂ / F₃ / ℚ rank test

A *menu* is a map from solutions to a finite set of cells; N[p][cell] is the number of solutions of 4/p in the cell. A
decoration measurable for the menu is a union of cells, and it has odd size at every prime of the sample iff the
all-ones vector lies in the F₂-column span of N. The script also tests the F₃ and ℚ spans (signed / weighted counts
identically 1; ℚ via ranks modulo 2⁶¹ − 1 and 2⁸⁹ − 1), the intersection of the F₂-span with eleven classical bits
(p mod 8, 16, 3; (p/5), (p/7), (p/11), (p/13); quartic characters of 2, 3, 5), and a planted-law control.

Menus (t = type; (C, D) = (c, d) for Type II and (d, e) for Type I; a < b): residues mod 4 of (a, b, C, D); Legendre
symbols of (a, b, C, D); parities × Legendre symbols of (ab, C, D); small values min(·, 4) of (a, C, D); (a, b) mod 8;
(C, D) mod 8; (a + b, ab) mod 8; (a, b, C, D) mod 3; (C, D) mod 5; (C, D) mod 7; (m mod 16, x mod 4, (x/p));
m mod (3, 5, 7, 8); and three menus refined by the orientation (a/p) of Lemma 2.

| sample | menus | cells (pooled) | F₂ rank (pooled) | all-ones in span (any menu, pooled; F₂, F₃, ℚ) | F₂ ∩ classical |
|---|---|---|---|---|---|
| p ≡ 1 (4), p ≤ 59 981 (3018 primes) | 15 | 1674 | 1255 | **no** | dimension 3, only in the small-value menu: Proposition 6(e) |
| 𝔐, p ≤ 1 199 689 (2822 primes) | 15 | 1582 | 1149 | **no** | 0 (the classical bits mod 3, 5, 7, 8 are constant on 𝔐) |

(Files `declaw_all_60000.txt`, `declaw_M_1200000.txt`; F₃ and ℚ are run per menu, K ≤ 700, not on the pooled matrix.)
In 14 of the 15 menus the cell columns are F₂-independent (full column rank) on both samples. Only the small-value menu
min(·, 4) of (a, C, D) has dependencies: 6 on the first sample (86 cells, rank 83, plus 3 with classical bits) and 9 on
𝔐 (62 cells, rank 53); the script prints them (`# DEP` lines) and **all fifteen are instances of Proposition 6**.
(The pooled matrix has further dependencies only because menus refine one another.) A chance dependency among ≤ 97
columns over ≥ 2822 primes has probability < 2^{−2700}, so the printed ones are exact on the sample, and they are
theorems by Proposition 6. **Result: in these menus the only parity laws are fixed-slice (Mordell-type) identities, and
none of them gives an odd count on 𝔐.** This is a finite census of 15 menus; it does not exclude decorations depending
on other data (e.g. on the factorisation of x, or non-residue-class data).

### 3.3 The 2-flip graph G₄(p) on 4-term representations (Attack 2)

Nodes: multisets x₁ ≤ … ≤ x₄ with Σ 1/x_i = 4/p; edges: re-split one pair keeping its sum; mergeable: some pair sums to
a unit fraction. ES(p) ⟺ a mergeable node exists. Exhaustive for the 14 primes p ≡ 1 (4), p ≤ 113
(`flipgraph_113.txt`):

* 33 to 3808 nodes; G₄(p) is **disconnected** for p ≥ 17 (up to 96 components at p = 113).
* In all 14 cases exactly one component contains mergeable nodes, it contains **all** of them and the canonical node
  (p, p, p, p); every other component is barren (EVIDENCE, 14 primes; not proved).
* Flip distance from (p, p, p, p) to the mergeable set: 2 for p ∈ {5, 17, 29, 41, 53, 89, 101, 113}, 4 for
  p ∈ {13, 37, 61, 97, 109}, 6 for p = 73.
* Potentials. (p, p, p, p) is the unique global minimiser of the sum, the maximum, the product and the lcm of the
  denominators (AM–HM: Σx_i ≥ 4p), so descent in any of them cannot start there; started from the greedy 4-term node
  (which exists for p ≡ 1 (8)) each of them traps after one move at a non-mergeable local minimum (p = 17, 41, 73, 89,
  97, 113). Lexicographic descent ("lower the smallest denominator") from the canonical node reaches a mergeable node
  exactly for the eight primes p ≡ 2 (3) of the range and traps for the six p ≡ 1 (3) (consistent with the classical
  x = (p + 3)/4, m = 3 identity; the paths were not analysed). "Minimise the smallest pair numerator" is trapped at
  the start. Up to 386 non-mergeable local minima per potential and prime.

So none of the six tested potentials is a descent function (METHOD-CX, exact counterexamples p = 13, 17), and by Lemma 5
any potential whose decrease is to be *guaranteed* needs the B2 input at every step.

### 3.4 Pigeonhole / polynomial forcing: capacity is not the obstruction

For a solution with smallest denominator x and m = 4x − p, the admissible ratios form the box
DivBox(px) = {p^{j₀} Π q^{j_q} : |j₀| ≤ 1, |j_q| ≤ v_q(x)} of size 3τ(x²), and the solution is a point of the box in the
class −1 of (ℤ/m)^×. Census (`satur_*.txt`): **every** prime of both samples has a solution with
3τ(x²) ≥ 4.5·φ(m) (worst cases p = 5 and p = 18 481, ratio φ(m)/(2·box) = 0.111), always at a small modulus (m ≤ 107,
resp. m ≤ 359, for the best-ratio solution). So at every tested prime some box is several times larger than its group
— counting arguments (pigeonhole on subset products, Davenport-constant or Cauchy–Davenport bounds) do apply there, but
what they deliver is a non-trivial box point ≡ ±1; the sign is the Jacobi symbol of the point, i.e. the parity of the
number of non-residue primes used, which no counting controls (FRONTIER §4 items 9 and 17). Chevalley–Warning /
Nullstellensatz statements live over a fixed field F_ℓ and give points mod ℓ, where there is no obstruction anyway
(item 13); the lift into the box is the same class problem. (Assessment.)

## 4. Falsifier table

| mechanism | F1 odd squares | F2 numerator 8 | F3 / F4 | verdict |
|---|---|---|---|---|
| 4-term relaxation + σ₁ (Cor. 4) | **fails F1**: |W(n)| odd at every n, squares included | passes formally (4-term count of 8/n even, Thm 3.3) — for the wrong reason (terms = numerator) | n/a | proves only W_odd ≠ ∅ |
| undecorated counts (g, Type I, Type II, (★)) | — | — | both parities at 𝔐-primes; (★) = 0 at the listed zeros | cannot be the odd set |
| decorated counts, 15 menus (§3.2) | only T1-bearing decoration: orientation of Lemma 2 | — | no law on 3018 + 2822 primes (409, 577, 2521, 3361, 5569, 9601, 21841, 23929, 76441, 83449, 102001, 712321 are in the samples) | NULL |
| fixed-slice laws (Prop. 6) | square-blind divisor identities at fixed modulus | — | even or zero on 𝔐 | Mordell-type identities, B1 |
| merge walk / potentials (§3.3) | — | — | traps at p = 13, 17, …; each flip is B2 (Lemma 5) | METHOD-CX |
| counting / polynomial forcing (§3.4) | sign = Jacobi symbol (Lemma 2) is exactly what counting does not control | — | capacity present at every tested prime | no forcing |

The large F4 primes (113 035 442 521, …, 3 189 177 846 574 333 650 961), 4545, Z₇ and 17 401 609 were not used: no
mechanism survived to the point where they could test anything.

Also killed in the five-minute screen (derivations only, no claims): Vieta jumping (the ES and Elsholtz–Tao equations
have degree 1 in each variable; cf. FRONTIER §6); Zagier's own set x² + 4yz = p read as p + m = 4yz with m = −x² < 0
(signed solutions only, item 11); the Gaussian identity 4/p = 1/(a′π) + 1/(a′π̄) for p = (2a′)² + b², π = 2a′ + bi
(a two-term representation over ℤ[i], not positive rational).

## 5. Assessment

* The lead's distinction is correct as far as it goes: a higher-dimensional relaxed set with an odd count **does**
  exist (Theorem 3), which the earlier "solution sets carry free involutions" remark (as quoted in FRONTIER §6) does not
  cover. But its oddness is
  forced for every n by coordinate symmetries alone and lives on the non-ES stratum W_odd; the ES stratum is even for
  every odd n. Relaxing further within Egyptian-fraction sets E(c; r) cannot change this: coordinate involutions only
  move along the merge tower.
* A Zagier certificate therefore needs (i) a symmetry-breaking decoration — the canonical one is the quadratic-residue
  orientation of Lemma 2, which is where F1 would enter — and (ii) an odd count for it. On the full Type I + II sets no
  residue-class decoration in 15 menus has one; the only parity laws that exist are fixed-slice divisor identities,
  which vanish on 𝔐.
* The merge descent is a search: Lemma 5 identifies each step with a divisor-in-class query whose modulus is tied to the
  current node.
* Not excluded: an involution on a set that is not of the form E(c; r) or a residue-cell union (e.g. built from the
  factorisation of x, or from forms of discriminant −4kp); a decoration outside the menus; a descent with a potential
  outside the six tested. No candidate with a non-zero prior was found in this lane.

## 6. Replay (all ≤ 6 min, ≤ 1 GB)

```
cc -O3 -std=c11 -Wall -Wextra -Werror -o /tmp/z84_enum scripts/z84_egypt_descent_enum.c
/tmp/z84_enum 5 60000 > /tmp/z84_sols_60000.txt                                   # 13 s
P="uv run --offline --no-project python -B scripts"
$P/z84_egypt_descent_check.py mlist 1200000 > /tmp/z84_Mprimes.txt
/tmp/z84_enum 0 0 /tmp/z84_Mprimes.txt > /tmp/z84_sols_M.txt                      # ~5 min
$P/z84_egypt_descent_parity.py 1000 4 ; $P/z84_egypt_descent_parity.py 1000 8     # §3.1 small table (sympy engine)
$P/z84_egypt_descent_declaw.py /tmp/z84_sols_60000.txt                            # §3.2, ~4 min
$P/z84_egypt_descent_declaw.py /tmp/z84_sols_M.txt 1                              # §3.2, ~5 min
$P/z84_egypt_descent_check.py tower 45                                            # Theorem 3, ~2 min
$P/z84_egypt_descent_check.py legendre /tmp/z84_sols_M.txt                        # Lemma 2
$P/z84_egypt_descent_check.py satur /tmp/z84_sols_M.txt                           # §3.4
$P/z84_egypt_descent_flipgraph.py 113                                             # §3.3, 4 s
```
Outputs of these runs are in `data/z84/egypt_descent/`.
