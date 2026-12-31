# Hostile cross-lab review of z135 CIRCULATE (Opus, Claude lab; author Astra)

Pinned text: `git show 0e70aeb61:notes/z135/CIRCULATE.md` (114 lines, §0–§6, no supplements). The diff
`f5a0ead89..0e70aeb61` touches only `notes/z135/CIRCULATE.md` and `notes/z135/OFFSET.md`. It contains no scripts or data.
OFFSET is outside this review's scope and was not reviewed.

**Verdict: ACCEPT-WITH-FIXES.** The fixes are minor scope and form fixes. I found no mathematical error. Triage NULL is
right and STATUS delta none is right. Nothing here is a CLAIMED proof of ES; the note does not claim one.

## 1. What I checked line by line (by hand)

* **Budgets and output rule (§1).** X: `4/p−4/(p+R)=R/Z`. Y: `4/p−1/(pZ)=R/Z`. S: `4/p−1/Z=R/Z`. All three
  integralities follow from `p≡1 (8)`, `R≡3 (4)`. `R/Z=1/x+1/y` holds with `x=(u+v)Z/(uR)` and `y=(u+v)Z/(vR)`. Z is
  coprime to R on all faces (`R<p` on X,S). ✓
* **Dictionary and collision rule (§1).** Take `s∉P` with s in H. Then `−1/s∈H∖(−P)`, so the dictionary pays. Ratios of
  subset products are signed products of the unused slots. ✓
* **Change of basis (§1).** P′/P is the stabiliser of the graph of σ, so it is a subgroup. It lies above L and meets H/P
  only in 1, so `−1∉P′`. A signed product of the blocks is A/B, and A, B can be made disjoint. So the fibre lifts are
  exactly `σ(zg)/σ(z)`. The coverage argument is right in both cases: (a) with two distinct lifts at most one correction
  can fall in −P; (b) with a unique lift `σ(g)∈P′/P`, the missing coset `−σ(g)P` lies inside −P′. ✓
* **Theorem (1) (§2).** `d | 2^k−1`. `∏a_i∈H` gives `∏a_i∈P`, hence `∏e_i∈P`.
  * The digit move (−2 at i, −1 on the interior, +1 at j) preserves the exponent, also across the seam. It changes the
    G-value by exactly `e_i⋯e_{j−1}`.
  * Ones and zeros form a complete bipartite graph, so if no move is active then all prefixes agree mod P, hence every
    `e_i∈P`.
  * Important point: the ratio of the two lifts has a −2 digit, so it is **not** itself a signed product. The note
    correctly does not apply the collision rule to the ratio. It applies the rule to each lift of 1 separately (each lies
    in H, hence in P). ✓
  * For k=1 an active edge contradicts `a₀∈P`, so the "k≥2" claim is right. `P′=P` follows because every nonidentity
    class has two lifts that differ mod P. ✓
* **Open chain.** If d is odd, bit 0 is 1. If `d<2^{k−1}`, bit k−1 is 0. Position 0 then reaches every zero, and k−1
  reaches every one, so forward pairs connect all positions. ✓
* **Relation to COSTS §3.** The note's claim matches the main-branch `notes/z135/COSTS.md` §3: even n, `ord(−a)=2^n−1`. ✓
* **(2) and the orbit bullets (§3).**
  * (2) needs ordinary blocks, so that the cycle product equals the product of its slots. The note requires this.
  * Bullet 1: a duplicate block lies in `H′∖P′`. ✓
  * Bullet 2: the edge into a negative block has Jacobi −1, so it lies outside a positive P. A negative block inside H
    pays at once. ✓
  * Bullet 3: a set closed under squaring is a union of orbits under a permutation. Each class occurs once, and every
    orbit product and every identity-class block lies in P. Hence `Z/F∈P`. ✓
* **Cubic seed (§4).**
  * With `u=1`, `B=2l`, `4uBC−u−B=p`, the identity `4/p=1/(BC)+1/(pBC)+1/(pC)` holds, and `8l | p+1+2l` because
    `2l≡6 (8)`. ✓
  * `q≡1 (4)` or `q≡2 (8)`. `R≡3 (4)` (and `≡7 (8)` for even q). `q|Z` on Y, and on X when `R<p`. `ord_R q=3`, and P is
    positive. ✓
  * If R is prime then `v₂(R−1)=1`, so `|G/H|=(R−1)/6` is odd. ✓
  * On Y, `Z/F≡1/(4q)`, and `4∉{1,q,q²}` once `q≥5`. ✓
* **Dyadic seed (§4).** `v₂(pR+1)=v₂(p−1+2^j)≥min(j,v)`. `a+2≤min(j,v)` holds for `3≤j≤2v−3`. The `2a+1≥j` signed powers
  cover ⟨2⟩. S has `Z=p·2^{j−2}`. At j=3, `H=G`. ✓
* **§5 split lemma.**
  * The exponents `2m` with `|m|≤2^{k−1}−1` hit each class mod d once.
  * A "01" pattern gives a lift ratio equal to an internal edge defect.
  * The exceptional set is `{0, ±(2^i−1)}`. Two odd values of absolute value at most (d−1)/2 that sum to 1 mod d must both
    equal `−(d−1)/2≡2^{k−1}`. Then `e_{k−1}∈P`, a contradiction. ✓
  * Positive-slot corollary: with `H=±P`, all edges active forces all blocks negative. ✓
  * Cubic `q≡5 (8)` example: `R≡7 (8)`, Z is even, 2 is positive, and `2∈H′` by odd index. ✓
* **Ordinary cycles (§5).**
  * Both signs of each nonidentity element of `K_i` are realised. So a kernel tuple pays, and outside products in `±K`
    must be 1.
  * The dictionary `(±∏_{j≠i}K_j,{1})` is valid. A positive slot in `K∖{1}` pays.
  * All budgets are even at `R≡7 (8)`.
  * Mersenne-type R: `r^{e−1}≡1 (8)` gives `r≡7 (8)`, so 2 lies in the square subgroup, which is K. ✓

## 2. Independent replays

These ran in one Python process, `ulimit -v 1e6`, under 45 s, in a `mktemp -d` scratch directory.

* **p=865201.** It is prime, `≡1 (840)`, and `p−1=2⁴·3·5²·7·103`. `(p+31)/4=4·17·3181`. The residues mod 31 are
  `22,17,19`, with Jacobi signs `2:+, 22:−, 17:−, 19:+`. Both edge defects are `27≡−4`. The cycle product is 2, and
  `Z/F≡7`. The payment `2p·3181≡−1` holds. An **exhaustive** search over all signed disjoint block assignments of the slots
  `{2,2,22,17,19}`, with lengths 2–5, found **0** ordinary cycles. This confirms the note's hand argument, whose residue
  lists I also rechecked by hand.
* **p=12601.** p and m=6301 are prime, `p−1=2³·3²·5²·7`, `(p+7)/4=2⁴·197`, `(7p+1)/4=2²·37·149` and `p≡1 (7)`. An
  **exhaustive** divisor-pair search over the whole ratio box `UV|Z`, `R|U+V` found no payment on: X at R=7; Y at R=7;
  Y at `q=m` (`Z=2²·151·6301·32869`); Y at `q=2m` (`Z=2·m³`). The two large R exceed p, so X is out of range there. This
  matches the note's hand proofs, which I also checked line by line.
* **Abstract randomized check of (1) and §5.** I used random R≡3 (4) primes ≤211, a random odd-order P, a random
  `H∋−1, H⊇P`, and random projected cycles with k≤5. "Miss" meant that no signed block product lies in H∖P. Results:
  * (1): 3839 active instances, 35 misses, **0** cases with `d≠2^k−1` or `∏a∉P`.
  * §5: 138054 splits `b∈H′`, 618 misses, **0** cases with both `b,c∉P`.

## 3. Findings and required fixes

1. **Scope overstatement (Exit-first ¶ and §4 "Failure…" ¶).** Exit-first says §4 "shows why the shifts themselves cannot
   be the whole proof". But the p=12601 example kills only the **X,Y** supplies. §4 itself lists the S dyadic seed
   ("works in S at every j≥3 in range"), and at p=12601 S pays at j=5: `p≡15 (31)`, so `2p≡−1` with `B=2p | 8p`
   (replayed). *Fix:* say "X,Y shifts" in Exit-first, and add one clause to §4 noting that S at R=31 pays at this p. The
   example therefore shows only that the X,Y menu is not universal. If the author wants the S menu covered too, they need
   a different p; I did not search for one.
2. **Undefined notation (§4 Cubic).** "(★)" is not defined in the note. *Fix:* point to FRONTIER §2.1
   (`4uBC−u−B=p`) and give the triple, e.g. "solution `1/(BC)+1/(pBC)+1/(pC)`".
3. **Implicit hypothesis (§5 "Ordinary cycles").** "Each order 2^k−1 is divisible by 3" requires k even. That is true on
   a miss by COSTS §3 / §2's relation. *Fix:* add "(k even on a miss)".
4. **Clarity (§4 Cubic).** Given `q≡1 (4)` or `2 (8)`, "q>4" just means q≠2. Say so. (At q=2, `4=q²∈P`.)
5. **Wording (§2, first ¶).** "This gives an actual reserve for a_i from the target…" and "Even the inactive edges
   matter" are opaque. *Fix:* replace with "an active edge is a reserve: `a_{i+1}·(−1/e_i)≡−a_i²`; every edge, active or
   not, must satisfy `e_i∈H`".
6. **Pointers.** The links to `COSTS.md` and `DEVIATE.md` do not resolve in the pinned tree 0e70aeb61. They do exist on
   main (sibling lanes), so check that they resolve at integration. Update `Review:` to cite this file.

## 4. Assessment of substance

The results are correct but weak in the way the note itself says. Every payment needs an *unforced* cycle, successor
demand, or `4∈H′` condition at the remaining slots. §6 states honestly that orbits may fail to start. The only forced
ingredients are the §4 seeds, and the 12601 example shows the X,Y versions can fail outright. NULL, with STATUS delta
none, is the right triage. The §5 ordinary-cycle corollaries (a positive slot in K pays; Mersenne-type R pays for any
k-cycle) are small scoped sharpenings of COSTS §3. At most they merit a merged FRONTIER §6 line, and not a STATUS row.
The F1–F4 screens are consistent: all seeds have positive P, so nothing fires at odd squares.

## 5. Coverage and what was not checked

* **Checked:** all of §§0–6 by hand; the two numeric examples exhaustively; theorem (1) and the §5 split lemma by a
  randomized test at residue level.
* **Not checked:**
  * the §1 base-change P′ formula by computer (hand-proved only);
  * the open-chain variant by computer;
  * the F2–F4 screen semantics beyond their consistency with the project conventions;
  * OFFSET.md;
  * whether any p fails all of the X, Y and S §4 seeds;
  * the priority of the elementary lemmas (no claim is made).
