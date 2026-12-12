# Hostile cross-lab review: z91 HEIGHT R1c supplement (Opus)

**Assigned:** `388b1f3ac..ad822b6f2`, one commit `ad822b6f2`. It touches `notes/z91/HEIGHT.md` (§0 line and new §§8–9),
`scripts/z91_height_axes.py` and `data/z91/height/axes.txt`. Reviewed via `git show`/`git diff` of that exact range.
**Earlier reviews:** `REVIEW_HEIGHT_OPUS.md` (R1a, `d158137a8`) and `REVIEW_HEIGHT_R1B_OPUS.md` (R1b, `b76b41171`), both on the
director branch.

**Overall verdict.** Every mathematical claim in R1c is **correct as scoped**:
* the global minimum U=2 and the forced cross;
* the general s=1 row restriction and the impossibility of a four-minimum rectangle in the bulk;
* the full-minimum rectangle spread in the cross, and the 17901241 example;
* the three norm representations (9);
* the common-axis exclusion (rel. Fermat) and the other-axis bound (10) (rel. Schmidt).

The finite claims replay exactly, and independent checks found no counterexample. There is no ES claim and none implied.
Triage NULL / STATUS delta none remains right. There are no required mathematical fixes, one bookkeeping item for export,
and some optional items.

## 1. §8 global minimum and forced cross (elementary): correct
* **Global minimum.** h=1, X=(p+2)/3 has s=1, A=3X−p=2 and U=2. Since U≥2 in every cell at a hard p, the minimum is exactly 2.
* **K and B.** K=(p+3)/4 and B=(3p+1)/4=3K−2 are the t=3 values of §1. For p≡1 (24) both are odd and ≡1 mod 3. If a divisor
  d≡2 mod 3 existed, (1,d) would pay at t=3. So every divisor is ≡1 mod 3. Correct.
* **Vertical arm.** D(K,h)=3h−K, so h_d=(K+2d)/3 gives D=2d. Then 3pKh_d≡pK² mod 2d with (3,2d)=1, so U=2d/gcd(2d,pK²)=2.
* **Horizontal arm.** At h=B, 4B−1=3p, so s=p, m=3, A=3X−B=2e and U=2. The converse (A=2e with e|B², e<B from the column
  bound) is the complete list of minima.
* **Center.** d=p, e=1. Correct.
* **Corner identity.** D(X_e,h_d)=2((8e+1)d+p(e−1))/9. I re-derived it with 4X_e−p=(8e+1)/3 and 3B−K=2p.
* **409 and Dickson.** For 409, K=103 and B=307 are both prime and ≡1 mod 3, so there is no second column. The Dickson
  triple 840n+1, 210n+1, 630n+1 is admissible (the product is 1 at n=0). Both are correctly labelled as not evidence of
  failure.
* **Replays.**
  * Exact replay: the script is byte-identical to `axes.txt`.
  * Independent check: all 627 primes p≡1 (24) below 3·10⁵ where K and B have only 1-mod-3 prime factors.
    * The h=1 minimum and every arm entry have U=2.
    * At h=B, brute force over *all* columns matches the e-list exactly.

## 2. General row restriction (PROVED, elementary): correct
* **The argument.**
  * When s=1 we have A=D. Then U=2 implies D/2 | h². This is a necessary condition only, and only that is used.
  * gcd(D_i,D_j) divides (4h−1)(j−i), and (D,4h−1)=1, so the gcd divides j−i.
  * lcm ≤ h² gives u(u+a(j−i)) ≤ 4(j−i), hence u<4/a≤4/3<a.
  * Then a(i−1)−p<0, so i is the first positive column.
  * At most two entries: three entries would force two different first columns.
* **Bulk rectangle exclusion.** For X∈[p/3,p/2] and h≥p, u≈p/3. So two minima in one row force s=p, and two such rows
  differ by a multiple of p. This contradicts gaps ≤p^.1. Correct, and it needs no abc.
* **Replay.** I brute-forced every prime p≡1 (4) below 700, every h<2p and all columns. There were 27 rows with two or more
  U=2, all with s=p, and **no s=1 row with two minima at all**. So no violation, though the s=1 case is empirically
  vacuous in this range (that is consistent with the lemma, not a problem).
* **Optional (O8).** "h<i/(4i−p−4/3)" holds only when 4i−p>4/3. Add that qualifier.

## 3. Full minimum rectangle in the cross (PROVED, elementary): correct
* **Case p∤d.** 4h_d−1=(p+8d)/3, so s=1 exactly when p∤d.
* **The inequality.**
  * d | K² | 9h_d² with (d,9)=1, and N | h_d².
  * gcd(d,N) divides e−1, because 9N≡p(e−1) mod d.
  * Hence (K+2d)² ≥ 9dN/(e−1) > d(8d+p). With 4K−p=3 this gives 4d²<K²+3d.
* **Spread.** |h_d−B|=2|d−p|/3, which is ≫d+p in both branches. |X_e−K|=2(e−1)/3 ≍ e.
* **Scale in (7).** L=max(2p·2N, 2d·2pe)=4p·max(N,de) ≪ pe(d+p), the same scale as the gap factor. So (7) is vacuous there,
  as stated.
* **17901241 example.** I verified all of it independently:
  * p is prime and the factorizations of K and B are as stated, with every factor ≡1 mod 3.
  * X_e=4475335 and h_d=514660679 (s=p).
  * All four U=2.
* **Replay.** Exhaustive search over the 627 primes above found 3 full rectangles: 59809 (d=19p, e=31), 229849 (d=7p, e=19)
  and 264961 (d=7p, e=19). All are in the p|d branch. None violates the lemma. The d<p/2 branch was not exercised by the
  data.

## 4. §9 representations and axis exclusions: correct
* **The three representations (9).**
  * d=1, d=2: these use the Z68 Lemma 2 / ES_JUGULAR §11 forced factorizations of (p+1)/2 (only 1 mod 4 primes) and
    2p+1 (only 1, 3 mod 8 primes), with multiplicativity of norms in ℤ[i] and ℤ[√−2].
  * d=3: B has only 1 mod 3 prime factors (§8, t=3 failure). The form x²+3y² is multiplicative, and 4B=3p+1 gives
    (2x)²+3(2y)². Correct.
* **Common axis (rel. Fermat).** If every x_d<p^{1/4}, then the y_d² lie in (p−√p, p+1], an interval shorter than the gap
  between adjacent squares, so there is a common y. Then 1, x₁², x₂², x₃² is an arithmetic progression with difference
  p−y²>0 (y²=p is impossible), which Fermat excludes.
  * Stronger, as the note says: no common y exists at any non-square p.
  * Replay: no prime p<2·10⁵ has a common y.
* **Other axis, (10) (rel. Schmidt), fixed vs moving inputs.**
  * x_d²−d x₁²=1−d+d(y₁²−y_d²) gives |x_d−√d x₁| ≪ (1+y₁²+y_d²)/√p.
  * The forms X₁, X₂−√2X₁, X₃−√3X₁ are **fixed** (independent of p), algebraic and linearly independent, at the
    archimedean place only. The integer vectors have height ≍√p, and the product is ≪H^{−2ε}.
  * Subspace then places infinitely many of them in one proper rational subspace. The limit direction (1,√2,√3) admits no
    rational relation, which is a contradiction.
  * This is equivalent to Schmidt's simultaneous approximation of (√2,√3). No p-dependent input enters. The note's warning
    that p-dependent rotations would break the argument is correct.
* **Required clarity, optional wording (O9).** Schmidt is **ineffective**: "sufficiently large p" in (10) cannot be made
  explicit, so (10) says nothing at any given p. Add "(ineffective)" to the label, as in the R1a law.
* **Pressure and gap paragraph.** It is an accurate Assessment. A common y is what Fermat needs, and independent norm
  representations do not supply it.

## 5. Finite scopes and replay
* **Script replay.** `z91_height_axes.py` run from a scratch copy (with the unchanged `scripts/z68_u7f_relsearch.py`, which
  is identical at HEAD): 0.5 s, output **byte-identical** to `axes.txt`.
* **Counts.** Every count in the note reproduces:
  * 43 primes with all eight families failing, of which 28 keep t=3 failure;
  * 5 with B prime and no second column;
  * 1,842 off-center pairings, with 0 having U≤2;
  * the aligned-axis and product tests False at all 28 primes;
  * at 83449, minimal y = 67, 25, 38.
* **Independent recomputation.** I recomputed min x and min y with a separate x-loop enumeration. All 28 agree, and both
  tests confirm. Since the product is monotone in each y, minimizing the y's independently does give the global minimum.
* **Scope.** These primes fail the old families and both t=3 prices, not ES. The note says so. The F1–F4 remarks are
  accurate.

## 6. Earlier fixes and bookkeeping
* **R1 (R1a)** remains resolved.
* **R1b optional items O5–O7** were not taken up (fine).
* **Bookkeeping, required at export.** The §0 Review line says "none for §§5–9", but §§5–7 were reviewed in
  `REVIEW_HEIGHT_R1B_OPUS.md` and §§8–9 here. Those files live on the director branch, not the author branch. The
  orchestrator should cite all three reviews at export.
* **§0 R1c line.** "PROVED (elementary spacing; projections rel. Fermat and Schmidt)" is correct. Add "ineffective" for (10)
  (O9). "Widely separated rows" should carry the scope "e>1, d≠p".

## 7. Fixes
* **Required (mathematics):** none.
* **Required (bookkeeping, at export):** update the Review line as in §6.
* **Optional:**
  * O8: add the 4i−p>4/3 qualifier to the h bound.
  * O9: label (10) as ineffective.
  * Carry "e>1, d≠p" into the §0 R1c result sentence.
  * Note that the s=1 two-minimum case was never observed in p<700.

## 8. Not checked
* Z68 Lemma 2 was not re-proved; I relied on it as cited, and ES_JUGULAR §11 quotes it consistently.
* `CAP_TO_ES.md` §6 and `notes.md` §9.4 were not compared.
* The d<p/2 branch of §3 has no numerical instance.
* (10) and the Fermat bound are asymptotic or theorem-based and were sanity-checked only on finite data.
* No literature or Lean work.
