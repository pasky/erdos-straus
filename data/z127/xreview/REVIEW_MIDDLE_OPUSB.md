# Hostile cross-lab review — z127 MIDDLE (Opus 5.5, reviewer B)

Target: `notes/z127/MIDDLE.md` at `596b23d00` (diff `446540a69..596b23d00` touches only that note; no scripts or data).
Author: Astra (GPT). Reviewer: Claude Opus 5.5. Scope of this review: the whole note, with §§1–5 audited line by line
by hand and independently replayed with exact integers and rationals.

**Verdict: ACCEPT-WITH-FIXES.** I found no mathematical error. Every main deduction I checked holds: the width lemma (3)
and identity (4), the layer bound (5), the rigidity of the high branch (6), the closed form (8) and its strict order,
the narrow-cut corollary, the corner exclusions of §4 and the §5 construction and table. The fixes below concern
precision, exposition and one over-restrictive hypothesis. No CLAIMED proof, and no claim about ES itself. The triage
**NULL** and **STATUS delta: none** are correct.

## 1. What was checked by hand

**§1, the width lemma.**
* (4): put `z=d−U−V−L`. Then `xy−dz=UV+dL=p`. The second line follows from the first by expansion:
  `(Lξ−V)(Lη−U)=L(Lξη−ξU−ηV)+UV=L(d−ε)+UV`.
* Sign argument. Both factors negative would force `V>Lξ≥0`, `U>Lη≥0`. Then the left side of (4) is
  `d+ξ(U−Lη)+ηV`, which is greater than `ε` (for (1) because `d>1`; for (2) because both lists are nonempty). The product
  `p−Lε` is positive, so the case with exactly one negative factor is excluded too. This is correct even though the
  centered U,V of (1) can be negative. They lie in `(−d,d)`; the text does not say so, and should.
* Effective lengths. Prepending a 2 adds exactly 1. Prepending a digit `c≥4` gives `ξ<1/2`, or `ξ=1/(c−1)≤1/3` for a
  singleton. Together these give `ξ≤t−2k/3`.
* First-digit translation. Right multiplication by `[1,−t;0,1]` commutes with the left g-updates and is absorbed by the
  first f digit, which is CONTROL §6's argument. An unused neighbor changes only the second column, so it never affects a
  label.
* The adjusted cut digit has the two copies `2+2⌊q/2d⌋` and `2+2⌊x/2d⌋`. If both copies are 2 then `q+x<4d`, so a break
  survives in at least one copy.
* Index bookkeeping:
  * For (1), the backward list is `a_{i+1}(adj),a_i,…,a_2`. Every interior digit is counted once, and the cut digit
    twice.
  * For (2), the tails `a_{i+2..n}` and `a_{i+1..2}` partition the interior.
  * The reversed data `Ū=L−U=q′−c` and `V̄=q−c` satisfy `cΛ+ŪV̄=p`.
* Cauchy step: `(A+C)(B+D)≥(√AB+√CD)²≥4(p−L)`.

**§2, the layer bound (5).**
* The root bound `p/L₀=(1+√(1+4pR²))/2≤RT+1` holds, and `R≥2/3` from `b_f≤n−1`.
* The slope case split covers every node:
  * At an interior node, if both slope pairs have opposite signs, then a positive incoming slope and a negative
    outgoing slope lie on different axes.
  * The boundary axes are handled by continuant growth and by reversal.
* In the bad square both diagonal entries satisfy `a,c<d`, so `ac<d²`. This gives `dδ<p` along `[0,δ]`. So
  `2d+δ−2√(d(d+δ)−p)` decreases in δ and is `<2p/d<2T` at `δ=0`.
* The chain `4p≥4dΛ−(Λ−δ)²≥4dΛ−Λ²` holds because `0<Λ−δ≤Λ`. The monotonicity of `p/Λ+Λ/4` below 2T is correct.

**§3, rigidity.**
* AM–GM gives `R≤r−1/6` for a broken word, and `R≤√(r²−1)` for unequal even widths.
* `R+1/(4R)≤r−1/(5r)`: checked numerically for all odd `3≤r≤4999` and asymptotically (`√(r²−1)+1/(4√(r²−1))=r−1/(4r)+O(r⁻³)`).
* (7)–(8):
  * L is even and a is odd, with `a<rL`.
  * The reflected layer entries (`k<0`) exceed their mirrors by `2(2k′+1)a>0`.
  * First differences `2(k+1)L−2a` give the unique minimizer `k=⌊a/L⌋`.
  * The two closed forms agree algebraically.
* Strict order: the derivative bound `k((k+1)−r²/(k+1))≤0` holds for `k≤r−1`, and `a/L` increases in L for `L<2p`, so
  the pieces are ordered.
* Narrow corollary:
  * `L≤T/r` gives `R²≥r²−r/T≥r²−1/100>(r−1/(5r))²`.
  * The adjusted-digit argument covers exterior first digits too, because the per-list bound counts every digit above 2.
  * `0≤rT−r²L≤1/2` follows from `r²L²<p≤r²L²+L` (the text states this without derivation).
  * `T/(5r)−√(T/r)−1/2>0` at `T/r≥100`.
  * `r²(L−2)²+L−2<p` excludes smaller L.

**§4, corner exclusions.**
* `qQ=1+4r²p`.
* τ has order two modulo 4r, and every τ-divisor rebuilds a flat pair (bilinear positivity from the four corners; this is
  the converse in BYPASS §8).
* Under (6) the smaller corner is the least τ-divisor. Then `a²/L²<2/5+1/L`, so `a<rL/2`, `X<3Y` and `Q/q<3`.
* A τ-subdivisor is at most `C/3<q`.
* The prefix-product count `≤φ(r)` holds.
* The −1 route: DIAMOND (3) with `J=r²`, `s=r`, `4J/s=4r`, then concatenation of r one-turn pairs breaks at the merged A
  runs and is beaten by (5).
* The r=3 and r=5 lists of possible corner factorizations follow.
* The charged-arm gcds are both one. The depth `2r−1` prefix has `j=r+k≥3` runs on g, hence two consecutive interior
  unit powers.

**§5, the replacement construction.**
* `k=(1+(D−1)/b)/2` is integral because `D≡1+2r mod 4r`, and `l` is integral by (9).
* `X′=((b−1)D+1)/b` and `Y′=b³`, so `pX′Y′≡pb²≡−1 mod D`.
* Both lengths are `b=2r≡2 mod 4`, so the lift signs agree as in BYPASS §8.
* W contains a power above 1 because `K(1^{b−1})=b≠b³`, and that power is interior.
* The general W `(1^{b−2},1+r(2r+1))` has `K=8r³`.
* BYPASS §11's replacements contain interior powers `2,9c,4,4a`, so they are broken and are excluded under (6), as
  claimed.

## 2. Independent replays

All replays used exact integers and `Fraction`. Settings: one process, `ulimit -v 1000000`, `timeout 90`, scratch in
`mktemp -d`. The engine is a fresh one written for this review: negative continuants, the TILT rectangle from (1) plus
the virtual neighbors, the matrix tape equation `D F=(J G J) D`, and the EISEN §9 append-and-reverse construction.

1. **Generic returns**, used to check (3), (4) and (5).
   * Source: every EISEN §9 completion with `q` below 120 down to 50. The bound depends on p:
     13:120, 37:110, 61:100, 113:90, 181:80, 229:70, 397:60, 1009:60, 3361:50.
   * Population: **345 returns** with windings 1–6 (59/86/122/36/31/11). 316 have breaks and 182 have unequal widths.
     All satisfy the matrix equation and have positive rectangles ending in 1.
   * At all **14,346 centered cuts with d>1**:
     * λ is positive and (3) holds.
     * (4) holds as an exact rational identity, with both forward factors positive.
     * The adjusted digits are even and at least 2.
     * The per-list bound `ξ≤t−2k/3` holds.
     * The reversed-rectangle centered data are exactly `(−U,−V)`.
     * Forward and backward widths sum to at most `n−2b_f/3` and `m−2b_g/3`.
   * At all **10,864 squares**, Λ is positive and (3) holds.
   * At all **3,503 layers**, (5) holds. The largest observed `(h_s−1)/((R+1/(4R))T)` is 0.960, so (5) is fairly tight.
2. **Flat words.**
   * Population: 394 flat words with r=3,5,7, at the first 400 primes `p≡1 mod 4`, built from every τ-divisor of
     `1+4r²p`.
   * Each satisfies the tape equation, (7) entrywise, `h_{2r−1}=h_{2r+1}`, both forms of (8) and the unique layer
     location `i=r−1−⌊a/L⌋`.
   * Across τ-divisors at fixed (p,r), 65 adjacent pairs all show strict order (larger L gives a strictly smaller D).
   * In the 14 cases with `p/L>(r−1/(5r))T`, both `a<rL/2` and `Q/q<3` hold.
3. **Narrow branch.**
   * Population: 5,432 narrow flat words at primes `p=r²L²+L−a²`, with `a²<L`, r=3,5 and L<4000.
   * In every one, **every** centered λ in the rectangle equals L, as the corollary asserts.
   * Where `T≥100r`, both `L≤T/r` and the (6) inequality hold.
4. **§5.**
   * The six W's give `K=216`, and the listed D and opposite classes are exact. The twelve classes are distinct, out of
     the 36 classes `7 mod 12` modulo 432.
   * **These six W's are all length-5 lists with K(W)=216.** This was checked by exhaustive search; the bounds are
     forced by `K≥10u−4` type growth.
   * The general W was checked for r=3,5,7,9.
   * Real-prime constructions: for the first 40 corners D of `36p+1`, at primes `p≡1 mod 12`, that land in a table
     class, the construction yields a genuine winding-three return. Each passes the matrix equation and has a positive
     rectangle. First example: `p=937, D=427`, `F=(1,1,1,1,1,36,237)`, `G=(391,1,1,1,1,22,1)`.
   * These primes are not in the high branch, so the constructed broken word simply has a far smaller middle half-sum
     (e.g. 7 vs the flat 66 at 937). This is as expected and is not a counterexample.

**What was not checked.**
* EISEN §§9–10 realization, MIN §1, TILT (3)/(7) substitution and CONTROL §7 positivity were taken as cited. They were
  only corroborated numerically above.
* The FREEFORM large-prime application.
* Whether (6), or a narrow cut on an optimizer, ever occurs at any prime.
* Primes beyond the sizes listed, and windings above 6 in the generic replay.
* Priority.
* The scripts are scratch files and are not committed. Per the brief, only this file is committed.

## 3. Critique and stress points

* **Is the comparison sound across unrelated words?** Yes. P is a minimum over all exact-r returns. (5) bounds both
  middle layers of **any** broken or unequal-width word, and MIN §1 realizes both layer minima on one shuffle, hence as an
  admissible TILT join. No residue matching between words is needed. This is the genuinely new mechanism, and it is
  correct.
* **Is the high branch vacuous?** Possibly. The note is careful: it does not claim that (6) holds, that a narrow cut can
  be forced, or that a payment exists. At real primes with Type II, concatenation always kills the branch. At a
  hypothetical global three it reduces to the arithmetic of two primes `7 mod 12` and the class exclusions of §5. This is
  a conditional structural statement, which justifies NULL rather than BARRIER or RECORD.
* **"The comparison works even when both shrink contents are one."** This is correct. §4 shows TILT (11) is trivial
  there, and the comparison does not use it.
* **Use of `T≥100r`.** It is needed only for the narrow corollary. §3's rigidity under (6), §4 and §5 do not use it. The
  §0 sentence suggests otherwise.

## 4. Required fixes (by location)

1. **§5 table header**, "when p≡1 mod 24". `N≡37 mod 432` iff `p≡1 mod 12`, since `36p mod 432` depends only on
   `p mod 12`. Replace with `p≡1 mod 12`. The prose sentence "with that prime congruence" should follow.
2. **§0 Result, second sentence.** Make the antecedent of "then" explicit, for example: "Under the high-price condition
   (6), in particular in the narrow branch, at r=3 `36p+1` is a product of two primes 7 mod 12." Also state that
   `√p≥100r` is used only for the narrow corollary.
3. **§3 narrow corollary.** Add the one-line derivation of `0≤rT−r²L≤1/2` from `r²L²<p≤r²L²+L` (that is, `a²<L`).
4. **§5.**
   * Record that the six W's are **all** length-5 power lists with `K(W)=216`, so the twelve classes are exactly the
     classes excluded by (9) at r=3.
   * In the Gap paragraph, replace "other than the two sixes" with "other than `x=y=6` (the flat pair)". Note that for
     `D≡3 mod 4` both lengths are automatically `2 mod 4`.
5. **§1 "Applying (4) twice".** State that the centered U,V of (1) lie in `(−d,d)` and may be negative, and that the
   both-negative case forces `U,V>0`. This makes the sign argument visibly independent of the signs of U and V.
6. **§0 Review line.** Point to this review and to any second review.

None of the fixes changes a theorem. The triage NULL and STATUS delta none stand. No cross-lab disagreement needs
escalation.
