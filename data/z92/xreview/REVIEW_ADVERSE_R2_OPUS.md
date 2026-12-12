# Cross-lab hostile review (Claude Opus) of z92 ADVERSE R2a

**Assigned.** The range `bab7d9f76..d88bfba81` is one commit, `d88bfba81`. It edits `notes/z92/ADVERSE.md` (§0, the §9
relabel, new §§11–12) and adds `scripts/z92_adverse_multigrade.py`. I read both via `git diff`/`git show`; I did not
review any uncommitted changes.

**Dependencies.**
* The §10 identity `(4X−p)(4Y−p)(4W−p) = p²S`, which was checked in R1c.
* The signed valuation lemma.
* Dirichlet's theorem, for the sharpness of §11.

**Replay coverage.**
* I replayed the author's script as committed. It took 0.16 s and reproduced its output.
* I also wrote independent scratch code (`/tmp/rev92d`). Each run took under 90 s, with `ulimit -v ≤ 2 GB`. It covers
  four things:
  * explicit §11 sharpness instances at two values of t;
  * an independent Type II census over 13 primes, using the R1c signed enumerator;
  * an exhaustive search for twisted triples that does **not** impose the ES equation;
  * the §12 Pell continuation carried out explicitly at 3361.

**Verdict.**
* §11 (row identities, the threshold `√(8c+1)−1` and its simultaneous sharpness): **ACCEPT**, PROVED (rel. Dirichlet
  for sharpness).
* §12 (three pair products square implies Δ=0 or |Δ|>3p²/2; abc≤p² suffices; the Pell continuation): **ACCEPT**, PROVED
  and elementary.
* The volume screen: ACCEPT (EVIDENCE). Its minima are reproduced independently.
* The R1c fixes have all been applied.
* I found no mathematical errors. The required changes are a label line and one scope sentence (§E).
* **On strength: at fixed p, the §12 criterion is *equivalent to*, not stronger than, testing directly for small
  Type II solutions** (§D).
* There is no CLAIMED item, nothing contradicts earlier results, and nothing should be promoted to the master files.

## A. §11: rows, threshold, sharpness

**Setup.**
* The gaps `g = 4X−p` are ≡ 3 (4).
* Positive gaps correspond to positive X, since every denominator exceeds p/4.
* Sum and product equal to those of (−p,−p,S) is equivalent to ES, by the §10 identity.
* p² | UVW gives the two cases:
  * one gap contains p², which covers Type I, where `4Z−1 = pH`, so c = H;
  * two gaps contain p, which is Type II.

**Identities, expanded by hand.**
* (I) `(ca−1)(cb−1) − (pc+1)² = c(cab − p²c − a − b − 2p) = cΔ`.
* (II) `(ca−1)(cb−p)/p − (c+1)² = c(cab − pc − pa − b − 2p)/p = cΔ/p`.
* At Δ=0 in case II, p | ca−1 because `b(ca−1) = p(a+c+2)` and p∤b.
* The congruences ca ≡ cb ≡ 1 (4) give 16 | M², so 4 | M.
* M₀ ≡ 0 (4) in both cases.

**Threshold.**
* M₀ ≡ 1 (mod c) gives c | δ(δ+2). In II this uses p∤c, which is forced by p | ca−1.
* δ ≡ 0 (4) gives 8 | δ(δ+2), and that product is positive for every nonzero multiple of 4.
* So `(δ+1)² ≥ 8c+1` unless δ = 0.
* The signed window `−1−√(8c+1) < δ < −1+√(8c+1)` is correct. The symmetric version stated is a valid weakening. The
  lower endpoint can never be attained, since −4t−2 is not ≡ 0 (4).

**Sharpness construction (arithmetic checked by hand, then replayed).**
* For t ≡ 5 (8), 2 (3), 1 (5, 7), 0 (11):
  * ρ² = 8c+1, c ≡ 7 (8), E ≡ 4 (8);
  * gcd(c, 840) = 1, gcd(E, 840) = 4, gcd(E, c) = 1;
  * `8E = 3ρ² − 11` with 11 ∤ ρ gives gcd(ρ, E) = 1;
  * the three congruences on p agree mod 4.
* Case I: v ≡ −ρ (mod c) gives c | 1+Ev²; then v is odd, so b ≡ 3 (8).
* Case II: a ≡ b ≡ c⁻¹ ≡ 3 (4).
* **Replay.** The CRT gives t = 8261 and 17501, with c = 136496503 and 612587503. The first primes found were
  p = 227152725060460606681 and 2211051982008567542041, both ≡ 1 (840). In both rows at both primes, M² is an exact
  square, δ = 4t = √(8c+1)−1 and Δ ≠ 0, and the c·Δ identities hold exactly. So the window cannot be relaxed, as the
  note claims.

## B. §12: the three-square gap theorem

**Proof checked step by step.**
* Δ = 2p(h−1), using cab = pDb + b.
* 4 | D, so h is odd.
* The three completed-square identities. I re-derived EF using cab² = pDb² + b².
* h = −1 is excluded, because 16 | DE forces 4 | √DE while c−1 ≡ 2 (4).
* c+h > 0: otherwise (c+h)² = (|h|−c)² < h²−1, because 2c|h| ≥ 2c² > c²+1, and then DE < 0.
* Both factors are positive and even, each at least 2, so their sum is at most 2+K/2. This gives b ≤ (h²+3)/8.
* The EF factors have the same sign, at most one is divisible by p, and the other is even and divisible by p². So
  `2|b+ph| > 2p²`.
* If |h| ≤ 4p/5, the right-hand side is at most 1.76p²+0.75 < 2p², a contradiction.
* So |Δ| ≥ 2p(|h|−1) > 8p²/5 − 2p ≥ 3p²/2 for p ≥ 20.

**Small-volume corollary.** Recall Δ = abc − (pa + pc + 2p + b).
* E, F > 0 give pa, pc < abc. D ≥ 4 gives b < abc/(4p).
* For Δ < 0: |Δ| < 2abc + 2p + abc/(4p) − abc.
* For Δ ≥ 0: Δ ≤ abc.
* Either way |Δ| < abc + abc/(4p) + 2p ≤ p² + 2.25p < 3p²/2.

The terse sentence in the note is correct once the sign split is made explicit. I recommend writing it out.

**Height constant (optional).** Solving `(h²+3)/4 + 2p|h| > 2p²` exactly gives `|h| > √(24p²−3) − 4p ≈ 0.899p`, hence
|Δ| ≳ 1.80p². The note's 4p/5 and 3p²/2 are safe roundings.

**Exhaustive search for twisted triples (no ES equation imposed).** The search runs over all c, a, b ≡ 3 (4) with
p | ca−1, p∤b, D, E, F > 0, DE and DF square, and abc ≤ X·p²:

| p | X | triples found | actual solutions | non-solutions | min \|Δ\|/p² among non-solutions |
|---|---|---|---|---|---|
| 73 | 3000 | 30 | 6 | 24 | 7.23 |
| 97 | 1500 | 27 | 6 | 21 | 37.1 |
| 193 | 300 | 16 | 4 | 12 | 86.6 |
| 241 | 200 | 15 | 8 | 7 | 56.1 |
| 577 | 30 | 15 | 14 | 1 | 8.01 |

Solutions are counted with a↔c ordered. **No non-solution has abc ≤ p²**, and every non-solution satisfies |Δ| > 1.5p².
The first non-solution is (3, 195, 91) at 73. It has D = 8, DE = 40², DF = 376² and Δ = 38544. The constant 3/2 is not
shown to be sharp, and the note does not claim that it is.

**Pell continuation at 3361.**
* The start (c,a,b) = (99, 679, 39) is the actual solution (850, 3361·25, 3361·170).
* D, E, F = 20, 500, 23120 share the squarefree part e = 5 (f = 1, d = 5, g = 34).
* The norm identity holds, and ac = 67221 is not a square.
* The fundamental unit has 27 digits, and its order modulo ac is 194.
* Its 194th power produces b′ of 34976 bits, with b′ ≡ 3 (4), d′ ≡ d (c), E′ = 4ed′², F′ = 4eg′² and Δ′ ≠ 0.

So supply without volume control really is automatic and useless, as the note says.

## C. The script and the census
* `z92_adverse_multigrade.py` enumerates Type II solutions with p-free x through `(by−x)(bz−x) = x²`, using b = 4x−p.
  This is complete, since the valuation lemma makes Y and Z p-free.
* It asserts all three completed squares at actual solutions.
* My independent census uses the R1c divisor enumerator, filtered to positive Type II. It reproduces the minima:
  * 577: 7 solutions, min abc 710875 > p²;
  * 1009: 8 solutions, min abc 250263;
  * 3361: 2 solutions, min abc 2621619.
* I also verified **abc = S = 4R − p at every solution**.
* Optional: 577 is not the smallest prime ≡ 1 (24) with no small-volume Type II solution. Among the 13 primes I
  checked, 97, 241 and 601 also have none.

## D. Is this stronger than testing directly for small solutions?

**No, not at a fixed p. It is an equivalent reformulation with a rigidity gap.**
* By §12 plus its converse, the set of twisted triples with abc ≤ p² (and p∤b) is *exactly* the set of Type II solutions
  with abc ≤ p².
* At a solution, abc = S = 4(x + pY + pZ) − p. So abc ≤ p² is the same as `Y+Z ≤ (p²+p−4x)/(4p) < p/4`. In other words,
  this is a test for Type II solutions whose p-divisible denominators sum to less than about p²/4.
* That is a direct small-solution test, and the divisor enumeration settles it in p^{1+o(1)} operations.
* The theorem's added content is that three square conditions *without* the sum equation already force the equation
  below volume ≈ (3/2)p².
* This would help only alongside an independent supply theorem for twisted Diophantine triples of small volume. Any such
  theorem would have to produce exactly the small Type II solutions, so it would be no easier than ES restricted to
  that box.
* That box already fails at 97, 241, 577 and 601.

The note's "pointwise threshold theorem, not a standard-conjecture bridge" and "without a supply theorem" are therefore
accurate. The note should state the equivalence explicitly (§E).

## E. Prior R1c fixes; required and optional changes

**R1c fixes.** All have been applied:
* §9 is relabelled CERTIFIED with the engines named;
* the T1 pointer cites R1c §B;
* the §0 Review line cites R1c and says that §§11ff are unreviewed.

The optional sharp-domain remark was not added, which is fine.

**Required.**
1. Add §§11–12 to the §0 label line: PROVED (elementary; §11 sharpness rel. Dirichlet).
2. In §12 or the volume screen, add one sentence: *at a solution abc = S, so abc ≤ p² means Y+Z < p/4. The small-volume
   criterion is therefore equivalent to the existence of a small Type II solution, and is not a stronger test.*
3. Add this R2a review to the §0 Review line.

**Optional.**
* Write out the sign split in the small-volume bound (§B).
* Mention the better constant |h| ≳ 0.899p and |Δ| ≳ 1.80p².
* Mention that 97, 241 and 601 already lack small-volume supply.

## F. Not checked
* Whether 3/2 (or 1.80) is asymptotically sharp for non-solution twisted triples. My minima only show a large empirical
  margin.
* External priority. Twisted Diophantine triples and the D(n)-triple literature were not searched, and the note makes no
  novelty claim.
* Analogues at numerator 8 or on (★). The note explicitly makes no claim there.
