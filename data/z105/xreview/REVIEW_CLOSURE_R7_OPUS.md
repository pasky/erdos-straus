# Cross-lab hostile review R7 (Claude Opus): z105 `notes/z105/CLOSURE.md` §§26–28 at 04a7d9f7d

Reviewer: Claude Opus 5.5.
* **Assigned:** `56255d901..04a7d9f7d`. This adds the §0 "Adversary screen" line, the Review line, and §§26–28.
* **Fixes checked:** 56255d901, the R6 fixes (against its parent 18162b87e).
* **Sources:** z83 `U_TRAP` §5, comprising the flat-floor theorem, the host field `K`, and the forced-row escape.
* **Process:** STOP was absent at the start and at the end. I ran one finite sanity check (§5). No origination.

## 0. Verdict

**§§26–28: ACCEPT.** The labels are PROVED rel. z83 `U_TRAP` §5, o-minimal (semialgebraic) cell decomposition, transfer/compactness for the host, and PNT in fixed progressions for the §28 example. I found no mathematical error. The section correctly gives:
1. a **sufficient falsifier** for a single candidate code (§26);
2. a **necessary condition** on successful codes (§27), with a single-host version;
3. a **sharpness example** showing that one flat coordinate is all that an actual successful minimum need have (§28).

It does **not** prove that every code admits a trap. §0 and §28 say so.

**R6 fixes in 56255d901: all applied.**

| R6 item | resolution |
|---|---|
| W1 priority | Jeřábek 2020 Thm 5.10/Cor 5.11 and Buss–Krajíček Thm 5.3 are cited as precedents; potential-game/local-search comparison is pointed to R6 §5; "no priority claim" is stated |
| W2 readings | §25 states `(1−h)ℓ(s)+hℓ(t)` is bilinear in the state |
| W3 constants | a displayed dependency-ordered choice: `w_i=1+Σ_{j>i}w_jμ(L_j)`, `R`, `J=R+1`, `K=1+2(Jμ(D)+R)`, `H=1+2(Kμ(d)+Jμ(D)+R)` |
| W4 guards | `b_i≥0` guard and identical corresponding bounds for `σ` |
| W5 label | §22 completeness, real-closed compactness and §23 are cited |

The displayed constants are adequate:
* `K` exceeds the whole-box range of `J·D+E(t,v)`, including the swapped-sheet mismatch `J·Σ(s−f(v))²≤Jμ(D)`.
* `H` exceeds the range of everything after the first term.

## 1. §26: trapping regions and the narrow-output test

* **Minimum in a trap.**
  * At a standard `n` the integer box is finite, and `R(n)` contains an integer state by condition 1, so a minimum `z*` of the objective over integer states in `R(n)` exists.
  * If `z*` had a strictly improving in-box neighbour, condition 2 would put that neighbour in `R(n)`, contradicting minimality.
  * Hence `z*` is a local minimum in the **full** box.
* **Sufficient tests.**
  * Checking condition 2 by real inclusion of each improving unit translate implies the integer version.
  * Separately convex sublevel components: an improving unit move has `P(z′)<P(z)≤c`, and convexity along the move keeps the segment in `{P≤c}`. So `z′` stays in the same connected component. Using the continuous polynomial including `h∈[0,1]` (affine in `h`) is correct.
  * Choosing components consistently along the ray by semialgebraic triviality is legitimate. Occupancy (condition 1) must still be verified separately, as the note says.
* **The narrow-output test.**
  * The hypothesis is that two readings of every point of `S(n)` lie within `C` of a fixed finite menu `φ_k(n)` of parameter-free ℚ-semialgebraic functions.
  * Then a successful integer minimum has those two readings in `{⌊φ_k(p)⌋+c : |c|≤C+1}`.
  * The third reading is `pXY/(4XY−p(X+Y))`, with positive denominator.
  * So success would be a success of a **fixed finite rational menu in `p` and first-layer floors**, which is exactly the setting of z83 §5's flat-floor theorem. That theorem gives a fixed `D` (840 | D, depending only on the menu, i.e. on the code and region data) on whose progression successes have relative prime density zero.
  * Hence at density-one primes of that progression the trap's local minimum fails, and so does the code (standard success, hence (D)). Correct.
* **Quantifier order.** For each fixed code, region, gap list and partition: if the narrow hypothesis holds on a final ray, then there exists `D` with density-one failure. There is no uniformity over codes, which the note disclaims.
* **Scope.** It restricts only successful terminal projections, not auxiliary coordinates. §28's control shows that this restriction is necessary.

## 2. §27: escape condition and the single-host version

**The escape theorem.**
* *Clearance and `E(n)`.* These are defined chartwise and per reading on the one-dimensional projection of `S(n)`∩chart. `E(n)` is a definable function of `n` over ℚ.
* *Cell decomposition.* On a final ray, each projection is a finite union of intervals and points, with endpoints taken from a finite ℚ-semialgebraic menu.
* *Low clearance means near the menu.* A reading of clearance `≤C` is within `C+1` of an endpoint, or is an isolated value; either way it is near the menu.
* *`E` bounded implies failure.* If `E≤C` on a ray, every point of `S(n)` has at least two such readings, and §26 applies.
* *Otherwise `E` grows.* By o-minimality `E` is either bounded on a final ray or tends to `∞`. In the latter case the Puiseux leading term gives `E≥n^ε`.
* *Status.* The resulting condition is necessary and is decidable in RCF for fixed data. It is correctly **not** claimed sufficient, and not uniform over codes.

**Single host (z83 §5).** The host is fixed in advance and independent of the code: a true-arithmetic `M`, a prime `P`, and the flat field `K∋P`, all first-layer floors, relatively algebraically closed in `Frac M`, with `K∩M` omitting ES at `P`.
* **Existence of a host minimum.** "For every large `n` there is an integer local minimum in `R(n)`" is first-order in true arithmetic, since ℚ-semialgebraic membership of integer tuples is a Boolean combination of polynomial inequalities. It transfers to `M`.
* **Success transfers.** The standard success of the code is a ∀-statement over the bounded box for each `n`, and it transfers too. So the host minimum at `P` is an ES triple.
* **Two readings escape `K`.** Two readings in `K` would put the third in `K`, contradicting the omission.
* **Distance from the endpoints.** An endpoint is `e(P)` with `e` ℚ-semialgebraic. A host integer within an ordinary bound of it equals `⌊e(P)⌋+c∈K`. So the escaped readings are infinitely far from every endpoint and are not isolated.
* **After freezing `K`-valued observables.**
  * Isolation over `K` would make a reading algebraic over `K` and in `Frac M`, hence in `K`, which is impossible.
  * Infinite clearance is correctly **not** claimed: floors of `K`-parametrized algebraic functions need not lie in `K`.
  * The real-closure lifts of translates are not integer points, as stated.

## 3. §28: the gap, the control and the one-flat-coordinate limit

* **Gap.** The needed uniform disjunction is "for each code: a bad minimum, or an occupied trap passing a falsifier". It is unproved, and stated as such.
* **Control.**
  * The `U`-search for `⌊√n⌋,⌊∛n⌋` and their normalized Bézout row compiles via §§19–24. Every local minimum outputs the (unique normalized) forced row.
  * By z83 §5 at least one coordinate escapes `K` in the host, so no rational chart through a host minimum has bounded width in that slot.
  * This correctly shows that demanding narrow outputs in **all** slots would wrongly reject genuine `U`-searches. That is why §26 restricts to successful ES readings.
* **Sharpness, step by step.**
  * *The triple.* Put `X=(p+3)/4` (an integer since `p≡1 (4)`), so `4/p−1/X=3/(pX)`. With `l≡2 (3)` prime, `l | X` and `u=(l+1)/3`, we have `3/l=1/u+1/(lu)`. Hence `4/p=1/X+1/(upX/l)+1/(upX)`, sorted for large `p`.
  * *Density one.* Avoiding `p≡−3 (l)` for finitely many such `l∤D` has relative density `∏(1−1/(l−1))`, which tends to 0 because `Σ1/l` over `l≡2 (3)` diverges. So the condition has density one in every progression `p≡1 (D)`.
  * *Into the host.* Adding it to the z83 §5 type keeps positive density at each finite stage, and compactness gives the host.
  * *Nonstandard divisor.* `l` is nonstandard because `P≡1` at every ordinary modulus forces `X≡1 (l)`.
  * *Flat and nonflat entries.* `X∈K`. The other two entries are not in `K`, since one would determine the other.
  * *The energy.* The symmetric two-block energy `A(z)+A(σz)` is independent of `h`, so it lies in class (5). Its zero sublevel is trivially closed under improving moves because `P≥0`. It is occupied only on the density-one sets, and the note says so.
  * *Conclusion.* "Successful local optimality + equation + one flat denominator + gaps ⇒ two flat predictions" is false. The missing ingredient must use the **global validity** of a code. That is the stated pivot.

## 4. Weaknesses (fixable; none changes a conclusion)

* **W1 (quantifier and domain in §26).** State that the narrow-output hypothesis is required on a final **real** ray (or at least at all sufficiently large integers), and that `S(n)` is a real set, so the hypothesis is stronger than needed for integer minima. At present "for all sufficiently large `n`" is implicit.
* **W2 (definition of `E`).** "Two distinct readings" should read "two different reading **indices**". Note also that `E` uses chartwise projections, so the bound depends on the chosen partition. The theorem quantifies over all partitions, so this is fine, but say so at the definition.
* **W3 (label).** The §0 "Adversary screen" label says "rel. z83 U_TRAP §5 and real semialgebraic facts". It should add:
  * transfer and compactness for the single host;
  * PNT in progressions and CRT for the §28 density-one hit;
  * o-minimal monotonicity and Puiseux for `E`.
* **W4 (convergence remark, optional).** The density-one condition in §28 converges very slowly, like `∏(1−1/(l−1))≍(log y)^{−1/2}`. Among the 1115 primes `p≡1 (840)` below `3·10⁶`, only 475 have such an `l | (p+3)/4` (§5). This is harmless for the host construction, which uses only positivity at finite stages. Remark on it to prevent finite-data misreadings.
* **W5 (terminology).** "Successful" is defined as standard success over ℤ (§26), whereas (D) is over all `DOR`. The text says this, but §27's "successful code" should repeat "standard" for clarity.

## 5. Replay (finite sanity, throwaway)

* For all primes `p≡1 (840)` below `3·10⁶`, I searched for an odd prime `l≡2 (3)` dividing `(p+3)/4`, and verified the triple `(X, upX/l, upX)` exactly: `1/a+1/b+1/c=4/p`, with `a<b<c`.
* Results: 475 verified triples, 0 errors. The 640 primes without such `l` reflect the slow decay of the density (W4), not an error.

## 6. Strict scope

**PROVED:**
* a falsifier test for individual candidate codes;
* a necessary escape condition on standard-successful codes (`E(n)≥n^ε`), with a single-host version (two readings escape `K` and are non-isolated after legitimate freezes);
* an explicit host minimum with exactly one flat ES coordinate.

**NOT shown:**
* that all codes fail;
* any decision of `U⊢ES`;
* any uniformity across codes;
* any pointwise ES failure.

No CLAIMED status arises.

No provider, auth or quota error occurred.
