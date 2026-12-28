> Independent Opus 5.5 review of the z120 pin `4e3cc6b04` (2026-12-28 UTC). Line numbers and verdicts refer to that pin.

# Review of z120 `notes/z120/SPLICE.md`: simultaneous cuts at one common odd winding

**Pin:** `4e3cc6b04`, read from the fresh worktree. Reviewer: Opus, cross-lab, reviewing Astra's work. I made no edits. Scratch scripts are in `/tmp/rev_splice/`.

**Scope.** I read the whole note. Most of the effort went where you asked:
- §§12–15: interlacing, retiming and Helly; the cusp test and price recursion; arm counts (14) in both directions; exact match and multiplicity (15); the ordered-cut and one-turn-shortcut lemmas.
- How §7.1 and §11 use FLOW at pin `5c803b534`.

I read the first pass (§§2–11) and checked selected steps, not every line. I treated these upstream results as given and did not verify them: `EISEN` §§5,8 (cusp types, common-slit sign), `MINWIND` §5 (reversal), and `WINDSEMI` §19 and `FLOW` §§2–8,13 (supply, cut estimates).

**Overall:** I found no fatal or substantive defects. The second-pass results (§§12–14) hold up. I re-derived the arguments and replayed them independently. The fixes needed are about labels and wording.

---

## 1. Verdicts by result

| Result | Verdict | Severity of issues found |
|---|---|---|
| §12 Interlacing theorem and (12) | **ACCEPT** | label omission (F1) |
| §12 relation to two jumps; partial-hit counterexample at 409 | ACCEPT | none |
| §13 Cusp test and price recursion | **ACCEPT** | none |
| §13.1 (14), both signs; many-v version | **ACCEPT** | none |
| §13.2 exact count C_v, C₁=R, τ(D) multiplicity, mean check | **ACCEPT** (mean check checked by reading) | label (F3) |
| §14 Ordered cut lemma; one-turn shortcut (16) | **ACCEPT-WITH-FIXES** | one terse step (F4, cosmetic) |
| §15 Finite checks | EVIDENCE; I reproduced it independently | none |
| §7.1 and §11, transfer to FLOW's 1/23 bounds | **ACCEPT-WITH-FIXES** as an interface transfer. It is PROVED only relative to FLOW, which has had no review | F5, F6 (local or cosmetic) |
| §§1–8 first-pass theorem (marker exclusion, power gap, greedy blocking) | **UNCHECKED in full.** The steps I sampled are correct (§3 below) | F2 (cosmetic) |
| §10 exponent Δ and common odd cost | ACCEPT for the parts I checked: the bound Δ<1, the subset-sum padding, and the arithmetic | none |

---

## 2. §§12–15 in detail

### 2.1 Interlacing (§12)

I re-derived the proof step by step.

**Chart facts.** In the A^{−u}-translated chart:
- A^{−u}C has 0 as a vertex, and the base cell has the cusp 0 in its closure.
- B^vAC lies in the half-disk over (−2v, −2v+1), and A^{−1}C in the half-disk over (−1,0).
- B^vA^w·O has −2v = A^{−u}·P·0 in its closure.

The B slits are the verticals at −1, −3, …, −(2v−1). The tiles are right: P(AB^vA^w)^{−1} = A^{u−1}, which is A^{−1} after the translation.

**Disjoint g intervals are impossible.** Suppose the two arms' g tree intervals were disjoint. Then a tree edge separates them, so a g slit has each arm on its own closed side.

- **The separator cannot be a common slit.** A common slit separating O from P·O would lie on the reduced f path A^uB^vA^w. Every slit on that path is traversed by one of the two arms (A^uB^vA together with AB^vA^w covers it), so all of them are private.
- **The separator cannot end at 0 or −2v.** Private g slits have G-type ends (`EISEN` §8), while 0 and −2v are Θ-translates of the F-type cusp 0. The pole p | 4uv−1 is excluded automatically, since (11) would then force u ≡ 0.
- **Witness points.** Interior points can be replaced by ideal witnesses on the same open side. If no such witness existed, the whole closed half-disk would lie on the other side.
- **Contradiction.** The order on the circle is −2v (arm 2), x₁ (arm 1), x₂ (arm 2), 0 (arm 1). A single chord cannot separate points that alternate like this.

**Helly step.** For a fixed open slit, the g tiles whose interiors meet it form a path in the tree: crossings are transverse and tile corners are ideal points. Each arm meets this set where it crosses the slit. Three pairwise-intersecting subtrees of a tree share a vertex, so there is a common tile T containing an open sub-segment of the slit.

**Retiming.** Take geodesics from O to a point of the slit inside T, and from there to P·O. Their f and g itineraries are the reduced tree paths, so they are sub-intervals of the arms' itineraries. That makes them positive and directed, and they cross no common slit. The upper bound k ≤ m₁+m₂+1 follows because truncated prefixes have no more switches than the full arm. The lower bound comes from reading the output return directly. k = 4ν−2 by the switch count.

**Parity claim.** "m₁+m₂≤8 suffices when χ=−1" follows from `EISEN` (5), (−1)^ν = (d/p), with d = 1−4uv negative and p ≡ 1 (4). Sound.

### 2.2 Cusp test and recursion (§13)

- **Endpoints of I(u,v).** I recomputed them: A^uB^v(x) = (x−2v)/(2u(x−2v)+1), so 1/(p·(that)) = (2u + 1/(x−2v))/p, which matches (13).
- **The base tile C and BC miss the half-disk over I**, so the first letter must be A.
- **Explicit depth-two vertex forms.** I re-derived them from A^iB^jA^l applied to {−1,0,1,∞}.
- **Converse direction.** The geodesic stops at a prefix Y′ of Y, which gives "cost ≤ h". That is all the test needs.

### 2.3 Arm counts (14)

**Upper bound.** I checked:
- the continuant bracket ∏i ≤ q_l ≤ 2^l∏i;
- that tails stopped at the first prefix with q > √p lie within O(1/(q_l√p)) of the convergent;
- that Σ1/q_l ≤ (1+log p)^l, giving O(√p log^h p);
- that each covering interval meets O(1) intervals I(u,v), whose spacing is 2/p.

**Lower bound.** I checked:
- the consecutive-vertex gap is about 1/(C_v²p), which is less than half the length 1/(2v(2v−1)p) of I;
- each prefix gives a block of ≫√p/(d·C_v) consecutive u, and the blocks are disjoint;
- Σ1/d ≫ (log p)^h.

**Sign split (Burgess).**
- With r=2, blocks of length ≥ p^{7/16} beat N^{1/2}p^{3/16+ε}.
- In the many-v version, 1/2−β−η₀ = 1/4+η₀ = 3/8−β/2 checks out, with 1/(4r) < η₀.

**Both directions.** The incoming price is m(w,v) by the reversal symmetry. Also χ(4wv−1) = χ((4uv−1)^{−1}), so the same signed set serves both ends.

Numerics, using the note's `price` (which I first validated against my own implementation, see 2.6), at v = 1 and v = 3 for p ≈ 10⁴ to 4·10⁶:
- the two signs stay balanced;
- count/(√p·log^h p) is roughly constant for h = 0 and h = 1;
- for h = 2 the ratio drifts from 0.043 to 0.032. That fits lower-order log terms and does not contradict "≍".

### 2.4 Exact count (15) and multiplicity

- **The involution.** ι_v(ι_v(u)) = u, since 4vw−1 = (4uv−1)^{−1}.
- **Exactness.** (12) gives "depth 2 = depth 4 with negative sign = winding one". Combined with uniqueness of the three-run partner and the range 2u, 2w < p, the count is exact.
- **τ(D) multiplicity.** I checked the bijection j = gm ↔ divisors of D with g = gcd(j, D/j), and the chain v ≤ Dc ≤ D(a+b) ≤ 2Dab ≤ p. For the last step: b ≤ (p+a)/3 and a ≤ (p+b)/3 give a+b ≤ p.
- **Mean check, lower family.** With a ≡ 1 and b ≡ 3v−1 (mod 4v), we get e ≡ 3 (4), (e, 4ab) = 1 and p ≡ 1 (4). The map (a,b,k) ↦ (u,w) = (kb, ka) is injective when (a,b) = 1.
- **Mean check, error term.** Bombieri–Vinogradov up to 4X^{1/3} with the Cauchy τ² step is fine. The Brun–Titchmarsh upper bound I checked by reading only.

### 2.5 §14 (ordered cuts, one-turn shortcut)

**Ordered cut lemma.** The alternation 0 (L), M start, L end, M end is correct. The argument excluding a common separator also works: slit j is crossed by both L and M and is disjoint from every other f slit. The monotonicity of min and max index along M is correct.

The step "a tree edge separates L entirely from R" is stated too tersely; F4 below gives the missing argument. Once it is supplied, the six-point alternation finishes the proof.

**Shortcut (16).** I verified:
- y ↦ σ′ = (2uy−1)/(2s−ey), composing τ₀ = A^u(−y), σ = 1/(pτ₀) and A^{−s};
- e = 4us−p = (s+z)/v, using Q = [[1−4uv, c/p], [−2vp, 1−4vw]] = A^sB^tA^z;
- the order 0 < y₀ < y₁ < y∞ < 2v;
- that D(y₀,y₁) can be entered but not left, and D(y₁,y∞) can be left but not entered;
- that both O lifts lie outside both disks (their g tiles A^{−s}C and B^tA^zC have nonpositive vertices);
- the induction along the chain, and the reflection argument for k.

The example at p = 13 also checks out: the prices are 2 and 3, the output has k = 6, so the winding is 2.

### 2.6 Independent replay

My own code (`/tmp/rev_splice/indep.py`) does not reuse the note's logic:
- a decoder that peels letters by locating X(i) among the four regions around C;
- a price m(u,v) found by shortest-path search (Dijkstra on switch count) over positive tiles, pruned by the tiles' boundary intervals, testing directly for vertices strictly inside I.

Results:
1. At p ∈ {13, 17, 29, 37, 41, 53, 61, 73, 97, 101, 193, 241, 409}, over all (u,v) with a partner w in range, all of the following hold:
   - positive partner exists ⇔ both prices finite;
   - k ≡ 2 (mod 4) and max ≤ k ≤ m₁+m₂+1;
   - χ = −1 ⇔ ν odd;
   - ν = 1 ⇔ max ≤ 2 ⇔ sum ≤ 4 ⇔ (χ = −1 and sum ≤ 8).

   At 409 there are 2,483 positive pairs, 20 of them at winding one, matching §15.
2. At p ≤ 29 there are no positive pairs with u, w > (p−1)/2 or v ≥ p (searching up to 2p).
3. My search agrees with the note's `price` on all 13,576 (p,u,v) cases tested.
4. C₁(p) = R(p) at every prime I tested (13 to 409, 10009, 10037, 39821, 100049). At those primes, depth 2, signed depth 4 and R all agree; unsigned depth 4 is strictly larger.
5. Σ_v C_v = Σ over ordered primitive tuples of τ(D), at 13 through 97.
6. All 14 (★) zeros give C₁ = 0 at signed depth 4. At 409 the counts are (97, 48, 25, 32) and at 8,813,281 they are (382,462, 23,845, 11,873, 31,846), both exactly as stated. Other v hit: v = 2 at 409 and v = 14 at 8,813,281.
7. The partial-hit counterexample at 409 is confirmed: (11) holds, (185,52,18) has no partner, and m(185,52) = ∞.
8. All six §9 words at 409 are genuine paired returns, with windings 3, 3, 3, 3, 3 and 1. I did not replay the jump states or the three-source reachability check.

---

## 3. First pass and the FLOW interface (§§1–11)

**Steps I checked:**
- the §2 payment identity;
- the §2 switch count (i+j)/4;
- §6.1's 2u > √p and the bound D₀²|x−n/D₀| < 1/2 in the positive version. 2u > √p is not even needed there, since n > 0 already follows from c < D₀;
- §6.2(1)'s (2s−1)² < p;
- the logic of §8's greedy block: the minimum is nondecreasing, and every marker of a return available at the start of the block was not forbidden at that time;
- §10's sup ψ′_{j,k} = (2j(k−1)+1)^{−2}, Σ < ζ(2)²/4 < 1, and the subset-sum padding (2^{|D|} ≤ 1+H|D|, coefficients 1−ε_d ≥ 0);
- §11's arithmetic: (1−2/209)·19/23 = 9/11 and (1−48/209)·19/23 = 7/11 exactly.

**§7.1 versus FLOW at `5c803b534`.** FLOW §§2–8 have not changed between that pin and HEAD; only additions were made. The re-parametrization holds up:
- With T = p^{(1−σ)/4+ε} and A = cT, FLOW's E′/T = c^{−3}p^{σ−3ε} = o(B) once B ≫ p^σ.
- A < p^{0.2} holds for every σ > 1/5. The lower limit 7/11 in §11 comes from the target exponent, not from FLOW.
- The volume and imbalance bounds (7) and (14) in FLOW are generic in the cut. Only (6), B ≫ (number of anchors), depends on which anchors are used.
- Bounded w mass per whole slit holds: Σ_R R^{−K}·2 log R converges.

The one place that needs care is that FLOW (6) is cited for SPLICE's own J-prefixed and pruned anchor system. This rests on §4's claim that the compactness argument carries over. SPLICE says so, but it is an adaptation of FLOW, not a literal citation; see F6.

**Explicit ξ.** It is valid: 1.0025·10^{−16/20000} ≈ 1.00066 > 1, and λ = 1/80000, ξ = 1/100000 give (1−2λ−2ξ)(s+1/20000) > s. But `WINDSEMI` §19.6 uses an alphabet with j, k ≤ 400 and lower sums 1.0227 and 1.0300, not j, k ≤ 2800. The stated bound is still true; see F5.

---

## 4. Required fixes

None of these is fatal.

- **F1 (local, label).** In §0 Label ("§§12–14 use only EISEN…") and in the §12 header, add the reversal/exchange symmetry (`MINWIND` §5, or a one-line proof by reflection). §12, §13.2 and §14 all use it. §13.2 also uses the §2 decoder (`EISEN` (7)) and §6.1's elementary inequality 2u < p+1; cite them.
- **F2 (cosmetic).** In §0 Result, "closed against all lower odd splices (§§1,12–13)" should cite §§1,8.
- **F3 (local, master file).** The WAVES.md line 18 label "SPLICE §§12–15 (PROVED rel. EISEN and Burgess)" should read: "rel. EISEN §§5–6,8,10 and the MINWIND §5 reversal; Burgess for the sign split; the §13.2 mean rel. Brun–Titchmarsh, Bombieri–Vinogradov and fixed-AP PNT."
- **F4 (cosmetic).** In §14's order proof, add the missing step: since α, β ∈ I_j ∩ I_l, both intervals contain [β, α]. Hence L∩M ⊂ [α, ∞) (any index of L in [β, α) would lie in I, contradicting α = min I), and likewise R∩M ⊂ (−∞, β]. So any edge between β and α separates L from R.
- **F5 (cosmetic).** In §7.1 "Explicit ξ", give the WINDSEMI alphabet (j, k ≤ 400, sums ≥ 1.02) separately from FLOW's (≤ 2800, ≥ 1.0026). Also rename SPLICE's J or FLOW's "fixed J component" to avoid the clash.
- **F6 (local, scope).** In §7.1 and §11, state plainly that:
  - FLOW (6) is re-established for SPLICE's anchors, with B ≫ p^σ via §4;
  - FLOW's T, ε and ledger are re-chosen with σ in place of δ;
  - all improved clauses (18/23, 1/23, p^{1/22} and p^{1/11} in §11) carry FLOW's "no review" status ("cross-review owed").

---

## 5. What I did not check

- `EISEN` §8: the cusp types, and the claim that a common slit would need opposite signs.
- The `MINWIND` §5 reversal.
- The supply theorems in `WINDSEMI` §19 and `FLOW` §§2–8,13.
- The geometry of §§4–6 in full: arm heights, the §4.1 and §4.2 pruning, the even-index convergent argument in §6.1, and the §6.2 lists.
- The prefix-freeness argument in §8.
- §9's three-source "necessity" reachability, and the `challenge()` control counts.
- The Brun–Titchmarsh upper bound in §13.2 (read only).

I did no Lean work and no bulk searches. My conclusions about §§12–14 are independent re-derivations. Those about §§1–11 are reading only, apart from the steps listed in §3.
