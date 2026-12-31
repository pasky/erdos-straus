# Hostile cross-lab review: z135 DEVIATE (Opus, of Astra work)

Target: `notes/z135/DEVIATE.md` at **5a89ae4bf** (full 148-line pinned text; `git diff f5a0ead89..5a89ae4bf` adds only
this note and `notes/z135/OFFSET.md`. There are **no** DEVIATE scripts or data, and OFFSET is out of scope). The note makes no
master-file edits.

**Verdict: ACCEPT-WITH-FIXES** (minor fixes to form and exposition; no mathematical error found). **Triage NULL agreed**
(optionally one FRONTIER §6 METHOD-CX line, see below). Label "PROVED elementary" is justified for §§1–5. Nothing here is a
claimed proof of ES, and the scope statement is honest: §0 "Scope", and §5 "Remaining gap" says the actual row supply is
not secured at any given p.

## 1. Line-by-line check of the main deductions (by hand)

* **§0 payment.** X: `4/p−4/(p+R)=R/Z`. Y: `(4Z−1)/(pZ)=R/Z`. S: `4/p−4/(p(R+1))=R/Z`. With `w=u/v` in lowest terms, `uv|Z`
  and `u≡−v (R)`, the slots `(Z/v)((u+v)/R)` and `(Z/u)((u+v)/R)` are integers. ✓ All cards are units mod R: on X and S,
  `gcd(p+R,R)=gcd(p,R)=1` (this is what `R<p` buys; the note does not say so, see Fix 2), and on Y, `gcd(Z,R)=1`.
* **§1 blocker rule.** If `P≡−1` it is funded directly. Otherwise, multiplying by `(M/r_i²)^{d_i}` flips the sign. The
  exponent at i becomes `−d_i`, and at j it becomes `d_j+d_i s_j∈[−1,1]` exactly when `s_j d_i d_j≤0`. `B(a)|E`. ✓
* **§1 admissible union (2).** Take `D=A∖A′` (swapped if needed). The row at a peelable `i∈D` has all `s_j≥0` and avoids D,
  so any blocker would need `d_j=+1`, i.e. `j∈D`. Contradiction. ✓ "Admissible = acyclic induced" for one row per head ✓.
  The cycle count `2^n−1` ✓.
* **§1 signed patterns.** Every trapped collision difference dominates a minimal trap T, and x and y realise the opposite
  patterns of ±T. The bound with independent orientations, and the Jensen bound `n−Σ2^{1−|supp T|}`, are correct. ✓
* **§2 ternary bound (3).** An odd digit can be implemented with either sign, so a collision with any odd digit pays. The
  halved differences are distinct in `H[2]`. The Jacobi character splits off `⟨−1⟩` (`R≡3 mod 4`), so
  `|Q[2]|=2^{ω(R)−1}`. ✓
* **§3 theorem.** Adding a dummy sink turns L into a reduced out-Laplacian. Then `det L` = number of acyclic one-arrow
  choices (matrix-tree), and `|H|≤det L` because the rows of L die in Q.
  * The one-arrow → both-or-neither interpolation is monotone: cases 0/1/2 returning arrows give a cycle with probability
    0/½/1 → 0/½/½. ✓
  * Strictness: v's two arrows lie in its SCC, so both can return to v. Shortest-path routing to v, or else to the sink,
    makes no other cycle, because a vertex that cannot reach v only has successors that cannot reach v. ✓ So
    `det L<#acyclic≤|H|≤det L` on a branching miss.
  * Formula (4) in the non-branching case ✓.
  * Prime power: `|Q|` is odd, so `b=0`. The sink-flip gives both lifts. Each cycle's product lies in the downstream
    subgroup, so it is either paid or `+1`. ✓
* **§3 full budgets.** Y: `Z≡1≡1/4` forces `R=3`, where every reserve is ≡−1. X: `p²≡4` gives `p≡±2`. The case `p≡−2` pays
  via `p/2` (since `2p|Z`). The case `p≡2` pays via `p·2/M_p`. ✓
* **§4 closed component.** I re-derived each step:
  * T is bipartite by Jacobi (`(−1/R)=−1`).
  * The even cycle gives `P²≡1`, hence `P≡1` at a prime power.
  * Each vertex blocks at most one edge, so the labels equal the vertices, which are forward-closed and so give all n.
  * T is one n-cycle; the digit classes are the Jacobi classes.
  * The alternating perfect matching gives `P≡(−1)^{n/2}`, hence `4|n`. ✓
  * Full X: `D²≡Z≡p²/4`. Even X ⇔ `R≡7 (8)` ⇔ the 2-card is Jacobi-positive (correct, since `p≡1 (8)`). If `p∈D`, U is
    Jacobi-negative and so ≡−1. Otherwise `Up²/M_p` pays, and the exponents stay in {−1,0,1}. ✓
  * The disconnected extension ✓ (each closed component contributes `(−1)^{n_c/2}=+1` to `(D/R)`).
* **§4 partial matching.**
  * `A²≡(−1)^{|I|}Z` and `(Z/R)=1` give `|I|` even.
  * The blocker rule on `A²/Z` and the partition give exactly one selected card per reserve.
  * `2A/p≡±1` and is funded, so it is `+1` on a miss. The reserve containing p has no blocker, so `2A M_i/(p r_i²)` pays.
    ✓ The `D²` variant ✓.
* **§5.** The rows sum to zero (indegree 2), and the kernel of L is the constants (maximum principle plus strong
  connectivity), so the index is a principal cofactor. ✓
  * `e=Lᵀx+(k/n)1` has digits in (−2,2). The positive support is nonempty, and x strictly increases along arrows into it,
    so it is acyclic. ✓
  * The equality case `k=1, x_j=1−1/n` forces equally spaced, hence **distinct**, fractional parts. So a predecessor
    `a≠j` cannot have `x_a=x_j`. The note leaves this last clause implicit (Fix 1).
  * Extra-head corollaries: odd `|Q|` makes square roots of a coset unique. ✓

## 2. Independent replays

These were run with `uv`, `ulimit -v 2000000`, under 45 s each, in one process, from the scratch directory
`/tmp/tmp.mrseGJ8a6z`.

* **§1 example.**
  * `p=986643529`: prime; `≡529 (840)`; `≡1 (8)`.
  * `(p+19)/4=11·53·59·71·101`.
  * Residues mod 19 are `(2,15,11,6)`. All four rows `0→1, 1→0,2, 2→0,3, 3→0` satisfy `≡−r_i²`.
  * The 16 subset products cover all 9 classes mod sign.
  * `59·11·101≡18≡−1`, so this is a genuine hit at this p. The 12 acyclic subsets exceed 9 (hand count). `isqrt(p)=31410`.
* **§4 X check.**
  * `p=12283441`: prime; `≡121 (840)`.
  * `(p+71)/4=2·3·67·7639`.
  * Residues are `(15,67,3,42,2)` with Jacobi signs `(+,−,+,−,+)`. All four cyclic two-target rows and the row 2→67 are
    verified.
  * The divisor-residue set equals the listed 28 values exactly and is disjoint from its negatives, so the **whole X face
    at R=71 has no hit** (Z is squarefree).
* **§4 Y check.**
  * `p=2915534161`: prime; `≡1 (840)`.
  * `(151p+1)/4=2·739·5021·14831`, all prime.
  * Residues are `(2,135,38,33)` and the cyclic rows are verified.
  * The divisor residues equal the listed 13 values exactly and are disjoint from their negatives. `isqrt(p)=53995`.
* **Combinatorics, random stress.** No counterexample was found:
  * §3: 2602 random digraphs (n≤8, out-degree 1–2, reachability holds). `det L≤#acyclic` always, strict ⇔ a branching
    SCC, and formula (4) holds in the non-branching case.
  * §5: 12000 random `(graph,d)` pairs on 2-in-2-out strongly connected graphs (n≤9), with exact rationals. The cut gives
    `max x≤1−1/n`, e has digits in {−1,0,1}, and the positive support is nonempty and acyclic whenever `d∉Λ`.
* **Arithmetic, random stress.** These are synthetic residues at primes `R≡7 (8)` up to 199, with n≤7 and brute force over
  all `3^n` signed products. Each instance satisfying the hypotheses had a hit:
  * §3 branching: 183 instances;
  * the §0/§4 strongly connected even-X exit (cards include p and 2, product `≡p²/4`): 179;
  * §4 partial matching: 43.

## 3. Critique, failure points, falsifiers

* **Substance.** The weakest-looking steps are the §3 strictness routing, the §4 "each vertex blocks ≤1" count, and the §5
  equality case. I checked all three by hand and by stress test, and they hold.
* **The sufficient conditions are vacuous for supply.** This is the real limitation, and the note states it. Every exit
  presupposes that each card (or each selected head) has a reserve with `M_i≡−r_i²` made of actual cards of Z. Nothing
  here produces such reserves at a prescribed p. The R=71 and Y examples show that the near-misses are real.
* **The F1 screen holds.** For an odd square `n=m²` on X, every prime `q|(n+R)` has `(q/R)=(−R/q)=+1` by reciprocity, and
  `(2/R)=+1`. So no negative-square reserve exists and the method cannot falsely pay. ✓
* **F2–F4** were not re-derived. They refer to campaign falsifier lists (131, 241, 4545, 409, 2521, 3361), and the note
  asserts only that nothing is presumed there.
* **No priority issue.** The §3 det/acyclic identity is matrix-tree plus a standard inclusion–exclusion. The note claims no
  priority.

## 4. Required fixes, by location (all minor)

1. **§5 proof**, sentence "possible after this cut only for equally spaced points". Add: "…which are then pairwise distinct,
   so a predecessor `a≠j` cannot have `x_a=x_j`." Without it the strictness step is incomplete as written.
2. **§0 table "range R<p".** State why: it makes the p-card a unit mod R, since `gcd(p+R,R)=gcd(p,R)=1`. Say that this is
   the only use.
3. **§1**, sentence "The support rule below also works for a positive row using just parts of the indicated blocks…". This
   is unproved and vague. Either give the one-line divisibility check or delete it.
4. **§3.**
   * Restate the standing hypotheses inside the Theorem: one row per head, exactly one or two **distinct other** blocks,
     `a=1`, every vertex reaching a deficient row.
   * "ordinary prime occurrence" is undefined. Say "each prime occurrence of Z, with multiplicity".
5. **§0 Label "finite examples by trial division".** No script is committed. Either add a small replay script under
   `scripts/`, or cite this review's replay (§2 above).
6. **(Non-blocking)** In §1, "the best one-order test on these four rows gets three indices" depends on the COSTS §2
   definition. It is consistent with the maximum acyclic induced subset (size 3), but I did not check it against COSTS.

## 5. Coverage pins

* **Checked:** all of §§0–5 by hand; the three numeric examples exactly; randomized stress of §3, §5 and the §0/§4/partial
  matching exits.
* **Not checked:**
  * the cited `z134/VEER.md` §§4,6 and `COSTS.md` §2 beyond what the note restates;
  * the F2–F4 screen content;
  * §2 beyond the hand proof;
  * whether full-face hits exist at the §1 example's other R values (irrelevant to the claims).

**STATUS delta:** none. **Optional:** a FRONTIER §6 METHOD-CX line, merged with existing VEER lines: "strongly connected
two-target saturation pays on even X at prime-power R but not on Y (R=151 cert.), nor on X with one arrow into a closed
component (R=71 cert.)".
