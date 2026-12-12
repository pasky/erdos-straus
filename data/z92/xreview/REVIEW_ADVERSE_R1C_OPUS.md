# Cross-lab hostile review (Claude Opus) of z92 ADVERSE R1c

**Assigned:** `596e4ed3a..bab7d9f76`, a single commit `bab7d9f76`.
* `notes/z92/ADVERSE.md`: the R1b fixes and the new §§9–10.
* New scripts: `z92_adverse_recur.cpp`, `z92_adverse_circle.py`, `z92_adverse_sums.py`.

I read everything via `git diff` and `git show`. Uncommitted changes were not reviewed.

**Dependencies.**
* `SIGNED_REFACTOR.md` §2, the signed valuation lemma.
* The §6 shapes, already checked in R1b.
* The §8 generation theorem, already checked in R1b.
* `notes/z84/GEOM_LATTICE.md` Thm 1 (I/II parametrisation) and Thm 3(c) (odd squares).

**Replay coverage.**
* I replayed all three new author scripts as committed. They reproduce every count in the note:
  * `recur 3361 1`: 0.15 s;
  * `sums.py`: 0.2 s;
  * `circle.py`: 22.6 s.
* I wrote independent scratch code in `/tmp/rev92c`. Each run took under 90 s, with `ulimit -v` ≤ 2 GB.
  * A signed-triple enumerator (sympy divisors). I cross-checked it against a separate `Fraction` brute force over all
    three sign patterns at 73, 97 and 193, and it agrees exactly.
  * My own C++ label closure: worklist generation and synchronous peeling. The author's counter propagation is a
    different implementation.
  * An exact `Fraction` class map, plus a direct sumset check on the C-grid.
  * Two-radix decoders written from the statement, run against literal triples at 6 primes.
  * A T1 grid sweep.

**Verdict.**

| item | verdict |
|---|---|
| §9: at 3361 the largest finite recurrent set is the entire C-grid (208 classes, C=(p²−1)/4) and contains no crossing | **ACCEPT** |
| §10: the two-radix theorem | **ACCEPT** (PROVED rel. the valuation lemma and §6 shapes) |
| The overlap early kill | ACCEPT (EVIDENCE) |
| Earlier R1b fixes | all applied |

* §9 needs two notes.
  * Both algorithms are complete, by my arguments in §A. It can be upgraded from "EVIDENCE pending review" to
    **CERTIFIED** (three engines, completeness argument checked).
  * The one-line appeal to "T1 on the grid" is correct but unproved in the note; I supply the derivation in §B.
* The domain constants in §10 are valid but not sharp (§C).
* I found no mathematical errors. There is no CLAIMED item, nothing contradicts earlier results, and nothing should be
  promoted to the master files. Triage NULL is acceptable.

## A. §9: the largest finite recurrent set at 3361

### Completeness of algorithm 1 (`recur.cpp`: labels, harmonic plus wrap edges, counter peeling)

**Wrap exhaustiveness.** Take any labelled relation p/a + p/b = p/d + 4m.
* If m > 0, then (ma, mb, md) is a one-negative triple with target d.
* If m < 0, then (|m|d, −|m|a, −|m|b) is a two-negative triple with target d.

Both are listed, because every common divisor r of every signed triple is used. If m = 0, the relation is harmonic,
d = ab/(a+b).

**Lab(T) is generated.** For a finite recurrent T, let Lab(T) be the set of all labels d with p/d mod 4 ∈ T. This set is
finite, since p/d ∈ (0, p] and each class has at most one value per wrap. Take the labels in decreasing order. A label
with a zero wrap has both children strictly larger, and they are also in Lab(T). A label with a nonzero wrap is an
initial target. Since harmonic closure pairs every label with every earlier one, Lab(T) is contained in the generated
set. Generation terminates because ab/(a+b) < min(a, b).

**Lab(T) survives peeling.** Every needed edge is present. Harmonic edges are added for all generated pairs, and the wrap
edge with the specific children (a, b) is present.

**Every live label is recurrent.** Every edge is an exact class relation. So the classes of the live labels form the
largest finite recurrent set.

**No crossing.** A crossing among these classes would be a positive triple (ma, mb, mc) with all labels live, and it
would appear in `pos` with r = m. So "0 retained" means no crossing.

**Code checks.**
* The divisors of (px)² are b·j with b | x² and j | p², which is valid because p ∤ x when x ≤ 3p/4.
* The sign and ordering filters match "x is the least positive; the negative goes in the last slot; two negatives are
  ordered by absolute value".
* M² ≤ 4.5·10¹⁷ for p ≤ 30000, and products use `__int128`.
* Counter peeling is correct. An edge is decremented exactly once, when its first child dies, and later decrements of
  dead targets go negative without re-queueing.

### Completeness of algorithm 2 (`circle.py`: classes, all A-valued pair sums from one-negative roots, synchronous peeling)

* **Completeness rests on the §8 generation theorem** (checked in R1b). Order the classes by a fixed lift weight. A split
  with m ≥ 1 puts t in W. A split with m ≤ 0 has both summands strictly lighter.
* **Canonical keys.** Two labels give the same class iff they are equal or form the pair {d, pd} with 4d | p−1. So
  `key()` is a complete canonicalisation.
* **Sum classifier.** I checked each branch.
  * Sums below 4/p that are not harmonic cannot be in A. A non-literal representative p/r would need r ≤ p/4, so its
    value would be ≥ 1/r ≥ 4/p.
  * In (4/p, 4), a non-harmonic 1/r is impossible, because k = 0 would make it harmonic. p/r requires 4r ≤ p and
    4r | p − ph/g.
  * For sums ≥ 4, the residue w/r is classified as 1/r when w ≡ 1, which also covers p | r. It is classified as p/r when
    w ≡ p (mod 4r). This is exhaustive and consistent with `key`.
* **Peeling.** Synchronous peeling is monotone, so the assertion B ⊆ T is valid.

### Independent replay (my code)

**Signed triples at 3361.** There are 15 positive, 488 one-negative and 420 two-negative triples. Expanding by common
divisors gives 4504 wrap presentations and 38 positive presentations.

**Label closure (my C++).** My closure reproduces the note's counts exactly: 1818 initial labels, 10706 generated,
52247 harmonic and 54034 total edges, 38 peel rounds and 240 live labels. Of the 38 positive presentations, 7 are
generated and **0 are live**.

**Class map (exact `Fraction`).** The 240 live labels give 208 classes, with lcm of the denominators
**C = 2824080 = 2⁴·3·5·7·41² = (p²−1)/4**.
* The scaled set **equals** V(C) = {d, pd mod 4C : d | C}.
* τ(C) = 120 and 2·120 − τ(840) = 208. The overlap is exactly at e | 840 (where 4e | p−1), and every such e divides C.
* The set is closed (A ⊆ A+A) and silent ((A+A) ∩ (−A) = ∅).

Python one-negative roots after canonicalisation: 1529, matching. Positive triples passing both sector tests: 3,
matching.

### Square class, including at 2

* 4C = 2⁶·3·5·7·41².
* p mod 64 = 33, which is ≡ 1 (8) and therefore a square mod 64 (checked by brute force).
* p ≡ 1 mod 3, 5 and 7.
* p ≡ −1 mod 41², and −1 is a square mod 41² because 41 ≡ 1 (4) (checked).

So p is a unit square mod 4C. ✓ The note's "at 2 use p≡1 mod 8" is the right condition for modulus 2⁶.

## B. "T1 on the grid": a derivation the note should include

Let a ≡ s² be a unit square mod 4L. By Dirichlet, take a prime P ≡ s mod 4L with P > 4L, and put n = P².

* **One a-type element.** A zero triple a e₁ + e₂ + e₃ ≡ 0 (4L), with e_i | L, lifts to n/d₁ + 1/d₂ + 1/d₃ = 4k with
  d_i = L/e_i. Here P ∤ k, because P ∤ e₂ + e₃. This gives 4/n = 1/(kd₁) + 1/(nkd₂) + 1/(nkd₃) with gcd(kd₁, n) = 1.
  * GEOM_LATTICE Thm 1(II) and II.a⇒II.b need only gcd(x, n) = 1, not primality. The step is e′ | ng with
    gcd(e′, n) = 1.
  * They give a divisor A ≡ −1 (mod 4eb) of n + 4eb². Thm 3(c) excludes this for odd squares.
* **Two a-type elements.** Multiply by a⁻¹, which is also a square. This reduces to the previous case.
* **Three a-type or three plain elements.** These are impossible, because three plain divisors sum to at most 3L < 4L.

Hence a silent grid follows whenever p is a unit square mod 4L.

As a sanity sweep, all 10692 (L, unit-square a) pairs with L ≤ 300 are silent. The 3361 conclusion does not depend on
this argument, since the direct sumset check certifies it. This is the precise sense in which 3361 "acts like a square"
on its entire finite recurrent set.

## C. §10: the two-radix theorem and its domains

**Type II.**
* p/x = 4 − 1/Y − 1/Z ∈ [2, 6]. The interval has length < p, so x ≡ R (mod p) is unique.
* With J = Y+Z and k = 4x − p, we get YZ = Jx/k. Since gcd(x, k) = 1, k | J, and J ≠ 0 because k ≠ 0.
* The triple is positive iff k > 0 and J > 0.

All of this is correct.

**Sharp domain (optional).** For p ≡ 1 (3) prime, the exact range is **(p−1)/5 ≤ x ≤ (p−1)/3**.
* |1/Y + 1/Z| > 1 forces (Y, Z) = (±1, ±Z) with the same sign.
* The plus sign needs 3Z−1 | p, which is impossible.
* The minus sign needs 5|Z|+1 = p, which gives x = (p−1)/5.
* The upper end comes from the always-present signed triple ((p−1)/3, p, −p(p−1)/3).
* The lower end comes from ((p−1)/5, −p, −p(p−1)/5) when p ≡ 1 (5).

Observed at 3361: x/p ∈ [0.19994, 0.33323], which is exactly 672/3361 to 1120/3361. The note's [p/6, p/2] is valid but
loose. Uniqueness needs only length < p, so nothing changes.

**Type I.**
* 4Z − 1 = pH with H ≡ 3 (4).
* S = 4R − p = p²H + 4(X+Y).
* gcd(H, Z) = 1 because 4Z − pH = 1, so H | u.
* The triple is positive iff H > 0 and u > 0. H < 0 forces Z < 0.

All correct.

**The nearest-H bound.**
* Re-derived from §6 shape I: |Y| = edt ≤ (px + ed²)/|k| ≤ x(p+x)/|k|.
* For x < p/4, |k| = p − 4x ≥ 1. The function is increasing in x, so |Y| ≤ (p−1)(5p−1)/16 < 5p²/16.
* For x > p/4, k ≥ 3 and x ≤ 2p/3 give ≤ 10p²/27. That is crude but valid.
* So |X+Y| < p²/2 and there is no tie.
* **Sharpness:** the observed max of |4(X+Y)|/p² is 1.2160, 1.2244, 1.2371, 1.2396, 1.2457 and 1.2493 at p = 73 …
  3361. This tends to 5/4, so the x < p/4 branch constant 5p²/16 is asymptotically attained. The margin to the tie
  threshold 2 is ample.

**Replay (my decoders).** I enumerated all triples (all sign patterns) at p ∈ {73, 97, 193, 241, 577, 3361}: 85, 116,
150, 223, 264 and 923 triples respectively. In every case:
* (R, type) is injective;
* each decoder returns exactly the original unordered triple;
* both "positive iff" criteria hold, as asserted in the author's script, which I also replayed.

The overlap kill reproduces: 0 of 18 at 577 and 3 of 15 at 3361 pass both sector tests.

**Algebra checks.**
* The identity (4X−p)(4Y−p)(4W−p) = 64XYW − 16p·σ₂ + 4p²R − p³ equals p²S iff ES holds, given nonzero denominators.
* The gaps have the same sum and product as (−p, −p, S).

The "proposed arithmetic attack" is correctly labelled as missing its forcing step, and it carries no claim.

## D. Earlier fixes (R1b required items)
1. The stale converse under Test R has been rewritten as refuted. ✓
2. §5 and the §8 dual split are now labelled CERTIFIED with the engines named. ✓
3. The §0 Review line now cites R1b and states that §§9ff are unreviewed. ✓

Optional: "Attack R first" is now marked historical. ✓

## E. Required / optional changes

**Required (labels and text only).**
1. §9: replace "EVIDENCE pending review" with **CERTIFIED**, citing three engines (author C++, author Python, and the
   independent Opus label closure and class map) and the completeness argument (§A). Update the §0 label list to match.
2. §9: add a one-line proof or pointer for "T1 on the grid" (the Dirichlet prime-square lift plus GEOM_LATTICE
   Thm 1(II)/Thm 3(c), §B). Alternatively, say that the conclusion rests on the direct sumset check.
3. §0 Review line: add this R1c review for §§9–10.

**Optional.**
* State the sharp Type II domain [(p−1)/5, (p−1)/3] and the sharp Type I constant 5p²/16 (§C).
* In §9, say explicitly that the 3361 grid is exactly the F1/T1 phenomenon: p ≡ □ mod 4C, and p² ≡ 1 mod 4C, so p is
  its own inverse. This makes the kill of "the largest recurrent set contains a crossing" a T1-screen result rather
  than an accident.

## F. Not checked
* Other primes for the §9 phenomenon. The note does not claim any; `recur` mode 0 was not run.
* External priority of the two-radix decoders. The note makes no novelty claim.
* The "proposed arithmetic attack" beyond its algebra.
* Lean formalisation (none exists).
* GEOM_LATTICE Thm 3(c) beyond re-reading its proof.
