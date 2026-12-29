# Hostile cross-lab review of z127 CHORD (Opus) — `3123390d1:notes/z127/CHORD.md`

Reviewed: `notes/z127/CHORD.md` and `scripts/z127_chord.py` at `3123390d1` (the diff `446540a69..3123390d1` touches only these two files; there is no data file).
Reviewer: Claude Opus (different lab from the Astra author). Scratch dir: `mktemp -d`. All runs used `ulimit -v` ≤ 2 GB and `timeout`, one process at a time, except one background census. Peak RSS was under 40 MB.

**Verdict: ACCEPT-WITH-FIXES.** I found no mathematical error. The first-negative counterexample at 5829961 replays on an engine I wrote independently, with no reflection shortcut. The §2 height theorem, the §3 least-nonresidue and Weil step, the §4 recursion and the §§5–6 payments all hold by hand and/or on exhaustive numerics. The fixes below concern statement precision, missing provenance and a priority remark. None changes a label.

**Triage:** I agree with the note: METHOD-CX for §1 (the R2 regime "first negative by batch 2" is not universal), plus a PROVED supply/height lemma (§§2–4) and a conditional constructive exit (§§5–6). It goes on the WAVES line, plus one FRONTIER §6 line merged with the SKEW R2 entry. STATUS delta: none. Nothing here is a claimed ES proof, and nothing is CLAIMED.

## 1. Independent replays (exact coverage)

**R1. Batch engine, independent of `z127_chord.py`.** This is a C program with `__int128` residuals. It forms `G_x=[(1−4xb)/p, 2x; −2b, p]` with `b` the centered value of `1/(4x)`, as in SKEW §7. It then factors `G_x` into its reduced A/B word by left-peeling the **full** 2×2 residual: it peels A^e by `e=nearest(r11/(2r01))` and B^e by `e=nearest(−r01/(2r11))`, asserts that every exponent is nonzero, and asserts that the residual ends at exactly I after a final B run. That makes the free-group normal form self-certifying.

The switch index is `c/(2d)` mod p of the bottom row of the run prefix, as in SKEW §1. The engine marks with an empty seed and the one-occurrence rule, using early exit at the second outside occurrence. It scans **all** nonzero centered x, so it does not use the reflection symmetry. It checks pairing consistency in every batch and flags any unmarked list with no outside entry. It does not use the author's row-reduction formulation, SKEW's batch classification or the height theorem.

Per batch it reports `(size, negatives)`:

| p | 0 | 1 | 2 | 3 | 4 |
|--:|--:|--:|--:|--:|--:|
| 2521 | 48,0 | 68,0 | 108,8 | 176,96 | — |
| 20521 | 64,0 | 100,0 | 168,24 | 288,108 | — |
| 5829961 | 64,0 | 232,0 | 368,0 | 788,212 | 944,340 |

This matches the CHORD §1 table exactly, with no PAIRFAIL. **The counterexample is confirmed: at 5829961 the first χ-negatives are born in batch 3** (the run took 4 s). Primality is by trial division. 5829961 ≡ 1 (8) and its least nonresidue is q=13. The full lists `W_950=(1,840,841,−475,−473,−629,−630)` and `W_−475=(−1,504,505,950,945,631,630)` at 2521 match §6. The §6 pivots at 20521 and 5829961 also replay: each has birth 3, length 7 and pivot 4th, on both members.

**R2. Census (new DATA).** I used the R1 engine through batch 2 at **all 6905 primes p≡1 (4), 13≤p<150000**. The first negative is in batch 1 at 6575 primes and in batch 2 at 330. **None is later than batch 2.** So 5829961 is far outside every computed range so far, and the note should say how it was found (F2).

**R3. §2 theorem, exhaustive at all primes p≡1 (4), 13≤p<1300 (all x).** This was done in Python, again independently of the author's script. I computed the charts `o(P)⁻¹ΔA^x` at every switch of the R1-style factorization. The mixed height `m(x)` was **brute-forced** from the lattice `v≡2xu`. Births come from a full unseeded elimination run until every index is marked. The following checks pass with zero failures, for every x:

* exactly one run chart is balanced, and it sits at the pivot position;
* it has the chart form `[a,2b;−2c,d]` with `ad+4bc=p` and `a≡d≡1 (4)`;
* the index is `x=−c/d` and the paired index is `y=−b/d`;
* `H_y=(a,c,b,d)`;
* `m(H)=m(x)=m(y)>T`;
* `m(z)≤T(x)` at every non-pivot occurrence, which is (1);
* `L(x)≤T(x)−1`, which is (2). The bound is attained by hundreds of x per prime.

**R3′. Global uniqueness.** I brute-forced **all** balanced charts with nonzero entries at all p≡1 (4), 13≤p<200. Every index occurs exactly once. So "one balanced chart" holds among all charts, not only among run charts.

**R4. §3 at p≡1 (8), 13≤p<1300.** The minimum of `m` over negative x equals q at every prime. Every positive-k label from (3) gives a negative x with `m(x)=q` and birth ≤ `2max(j,k)−1`. The first negative batch is ≤ q−2 throughout.

**R5. §4 recursion (4).** I tested every primitive mixed pair (m,u), m>u>0, with `2m²<p`, using actual births:

* all p≡1 (4) with 13≤p<1200: 5353 pairs;
* 2521, 3361, 20521 and 104729 with m≤60: 2060 pairs;
* 5829961 with m≤30 (batches to 32): 186 pairs.

There were 0 failures. The v in the rule existed and was unique in every case.

**R5′. Last sentence of §4.** I checked it at all p≡1 (4) with 13≤p<900. For the 20818 pivots with `2T²<p`, the label adjacent to the pivot on each side is strictly the latest-born label on that side, and the birth is 1 + the maximum of the two adjacent births. There were 0 violations. The hypothesis is not vacuous: 5510 of the 9998 pivots with `2T²≥p` violate the conclusion.

**R6. §6 at all primes 128<p<400000 with p≡25 (48) and p≡±1 (5).** This covers 1023 primes and 1363 charts. For **every** chart `(a,2,−4,d)` with a,d>0 and negative x (taken from the divisors of p+32):

* `χ`-negativity ⇔ `d≡5 (8)`;
* both x and y are in batch 3, with lists of length 7 and the partner in position 4. I checked this both ways on the first 496 charts, for p<150000, and on x only beyond that;
* the transfer of 3 gives `R≡15 (16)`, with `R | p+32`, `p∤n`, and the three denominators sum to exactly `4/p` (`Fraction`).

**591 of the 1023 primes have no such chart**, so §6 applies at about 42% of its residue class. This is consistent with the note's own non-covering example 176089, which I re-verified: it is prime, `176121=3³·11·593`, and the residues are 3, 3, 1 (8).

**R7. Extensions in §6.** I checked all primes p≡9 (16) below 60000. There are 900 negative-diagonal `(2,−4)` charts; each has magnitudes {7,15} mod 16 and pays directly. There are 782 negative-diagonal `(4,−4)` charts at p≡1 (5); each is automatically negative, has residues {7,15}, {11,11} or {3,3}, and pays by the transfer of 5. Positive-diagonal `(4,−4)` charts are never negative. The 2521 instance at `j=k=4, q=11` works: `R=47, S=55, n=644`.

**R8. Other spot checks.**
* 3361 (q=11): the positive-k labels are j=1,…,5 with K∈{4,15}. The two levels `3377=11·307` and `3421=11·311` have no divisor ≡ −1 mod 8 and ≡ −1 mod 60 respectively. ✓
* The output chart `(−23,4,−2,−111)` at 2521: x=−159, y=318, both born in **batch 7**. Its forward positions are (2,2), with `W_−159=(−4,318,315)`. The births along `W_318` are `0,7,6,5,4,3,2,1,0`, so (2) is tight. ✓
* The divisors `2,159` of 636 with `2+159=7·23` check out. ✓
* The author's script replays in 17 s with RSS 35 MB.

## 2. Hand checks

* **§2.** I checked these steps line by line:
  * nearest-even Euclid on the first column: no ties because the parities alternate, the first column decreases strictly, and the second column increases strictly because the multiplier is ≥2;
  * the single change of dominance, and that the straddling chart is balanced while no other consecutive pair is;
  * the converse bound `p≥Mm−(m−1)²>M`;
  * the mixed-height formula. Opposite-parity coefficients force `|α|≠|β|`, and the unit gap gives `≥` the dominant entry;
  * (1), with the representatives `(−2b,d)` and `(a,2c)`;
  * the involutive pairing via the exchanged chart;
  * the induction for (2): `L(z)≤m(z)−2≤T(x)−2` for all non-pivot z.

  The appeal to SKEW §9's forced matching and `Ψ²=1` is inherited and was not re-audited. It is covered numerically by R1 and R3.
* **§3.**
  * The lower bound holds because `χ(2)=χ(−1)=1` and every number below q is a residue.
  * The equality case is `(q,2)`.
  * `p>q(q−1)`: the argument via `ceil(p/q)` is correct.
  * (3) has determinant p and `a≡d≡1 (4)`. It is balanced with `m=q`, because `|d|>q−1` forces `|d|≥q` and the off-diagonal entries are ≤q−1. Both indices are negative, via `x=a/(4j)` and `y=−a/(4k)`.
  * **Weil step.** Take `w=(1/J)1_I*1_I` with `I=[1,J]`. It is supported in `[2,2J]` with max 1. Normalize `ŵ(ξ)=q⁻¹Σw(j)e(−jξ/q)`. Then `ŵ=(q/J)·1̂_I²`, so `Σ|ŵ|=(q/J)Σ|1̂_I|²=1` by Parseval, and `ŵ(0)=J/q`. Expanding `Σ_{4jk≡−p}w(j)w(k)` gives Kloosterman sums `K(ξ,−ηp/4)`. The term with both frequencies zero is `(q−1)J²/q²`. Terms with one frequency zero have size 1. Terms with both nonzero are at most `2√q` (Weil, q prime, `p≢0 (q)`). The total error is therefore ≤ `2√q(Σ|ŵ|)²=2√q`, against a main term ≥ `4√q(1−1/q)`. Since w≤1, this gives ≫√q solutions. Both j and k are ≤2J<q/2, so k is the positive centered representative.

  Correct.
* **§4.** I checked the small-determinant parallelism (`|det|≤2m²<p`, both vectors primitive) and the uniqueness of v. I also checked the §6 instance by hand: `C(2,1)=0`, `C(3,2)=C(5,2)=1`, `C(4,3)=C(8,3)=C(8,5)=2` and pivot 3, which uses `3·3≡9`, `5·5≡9 (16)` and `2²≡−1 (5)`. The general side-reading argument was **not** re-derived line by line; it is covered by R5 and R5′.
* **§5.** `ρkS=(R+1)S/4=(N+S)/4=n+K` gives `n=ρ(kS−w)`. Next, `w|ρ ⇔ K|ρ²`, so `w|n`. The reciprocal sum telescopes to `(p+S)/(pn)=4/p`. Finally `p|n ⇒ p|S ⇒ p|N ⇒ p|K`. `H′` has determinant `SR−4ρw=p`, is balanced when `S>2ρ`, and has `T=2ρ`. `ρ≤max(|b|,|c|)` when one of them divides the other.
* **§6.** I checked:
  * `χ(4/d)=(p/d)=(−32/d)=(2/d)`, using `d≡1 (4)`;
  * the residues `{5,5}` and `{13,13}` mod 16 come from `p+32≡9 (16)`;
  * `3·5≡−1` and `13/3≡−1 (16)`;
  * `p≡±1 (5)` excludes the factor 5;
  * the column readings `(4,3),(3,2),(2,1)` and `(8,u),(u,2),(2,1)` with u∈{3,5}.

## 3. Critique and required fixes

**F1 (§0, §3: state the bound explicitly; scope the asymptotic).** The elementary consequence, which R4 confirms, is that the **first negative is in batch ≤ q−2** at every p≡1 (8). It follows from (2) applied to the `(q,2)` representative. Neither §0 nor §3 states it. The `O(q^{3/4})` bound gives `≤4⌈2q^{3/4}⌉−1`, but only once `2J≤(q−1)/2`, i.e. q ≳ 4100. That is a least nonresidue far beyond any reachable p. Fixes:
* state both bounds with their constants;
* state the Fourier normalization;
* display the inequality `(q−1)J²/q²−2√q>0`;
* say that the Weil improvement is purely asymptotic.

Optionally, add that Burgess gives `q≪p^{1/(4√e)+ε}`, so the first negative is in batch `≪p^{0.114}` unconditionally. Label that remark rel. Burgess, not as new.

**F2 (§1: provenance and range).** "All three are hard primes" is undefined. Say what is meant (2521≡1 and 20521≡5829961≡361 mod 840, i.e. Mordell's classes, if that is the intent). Also state how 5829961 was found and which range was searched. Add the R2 census: there is no first negative later than batch 2 at any p≡1 (4) with 13≤p<150000. Otherwise a reader cannot judge whether batch-3 first negatives are rare. "I make no first-example claim" is fine but not enough on its own.

**F3 (§0 Review/Label).** Record this review. The §1 and §6 numerical tables are now CERTIFIED with an independent replay (R1 and R6). Name the coverage: three primes for the §1 table; all chart instances below 4·10⁵ for the §6 position claim.

**F4 (§§5–6: priority remark).** The payment condition (`R|p+4K`, `R≡−1 (4ρ)`, `K|ρ²`) with explicit denominators is a form of the classical Type II divisibility criterion. Here it reduces to "p+32 has a divisor ≡15 (16)". The new content is **where** such inputs sit in the unseeded batch structure (a (4,4) pivot in batch 3), not a new payment class or new ES coverage. Say so in §5, and report the R6 hit rate (432/1023 primes in the class have a chart).

**F5 (§2 wording).** "Every nonzero x has one balanced chart" should read "exactly one balanced chart among all charts with index x" (R3′). §2 does prove this, but the sentence is ambiguous.

**F6 (§6, minor).** "They need not themselves give any length-two cancellation" should say whether they actually do at 2521, or drop the sentence.

**F7 (minor).** The script docstring says "the two replays", but there are three primes. In §0, "it is in batch O(q^{3/4})" should name its subject: "the first χ-negative is in …".

## 4. Not checked

* I did not re-audit the SKEW §§7–9 inputs (substitution involution, forced matching, reflection and reversal symmetries) or the EISEN §6 Type II identification beyond the explicit denominators. They are inherited, and R1/R3 cover them numerically.
* The §4 side-reading/interchange proof was checked numerically only (R5, R5′), not line by line.
* The Weil-range statement (q ≳ 4100) cannot be tested numerically.
* The §6 positions for **y** were checked only for p<150000 (496 charts); beyond that, x only.
* There was no search for the smallest prime with first negative later than batch 2 in `[150000, 5829961)`.
