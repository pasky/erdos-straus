# Cross-lab hostile review (Claude Opus) of z92 ADVERSE R2b

## Assignment, dependencies and replay coverage

**Assigned range.** `d88bfba81..bf8cedb21`, which is one commit, `bf8cedb21`. It touches:
* `notes/z92/ADVERSE.md`: the R2 fixes and the new §§13–14;
* `scripts/z92_adverse_multigrade.py`: exit tests and the 29401 example;
* `scripts/z92_adverse_pressure.cpp`: new.

I read these via `git diff` and `git show`. I did not review uncommitted changes.

**Dependencies.** The proof relies on:
* the R2 identities `EF=(b+ph)²−p²(h²−1)`, `DE=(c+h)²−(h²−1)` and Δ=2p(h−1), all checked in R2;
* the §11 row II;
* quadratic reciprocity;
* GEOM_LATTICE Thm 3, which makes Type II gaps nonresidues;
* Dirichlet, for the §14 progression.

**Replay coverage.**
* *Author scripts, replayed as committed:* `pressure.cpp` prints "No failure located" in 0.15 s; `multigrade.py` reproduces all lines in 0.17 s.
* *Independent scratch* (`/tmp/rev92e`; each run under 90 s with `ulimit -v ≤ 2 GB`):
  * sympy symbolic verification of every algebraic identity;
  * a §13 supply check at 2212 primes;
  * an exhaustive check of the short-height criterion;
  * the §14 example plus 25 family primes;
  * the 3361 obstruction, using the R1c enumerator;
  * an independent 10⁷ pressure engine based on a different parametrisation.

## Verdict

| Item | Verdict | Status |
|---|---|---|
| §13 short-height criterion | ACCEPT | PROVED |
| §13 unconditional unequal supply | ACCEPT | PROVED |
| §14 conversion | ACCEPT | PROVED, elementary plus reciprocity |
| §14 example and progression | ACCEPT | PROVED rel. Dirichlet |
| 3361 obstruction | ACCEPT | now CERTIFIED by two engines |
| 10⁷ pressure | ACCEPT | EVIDENCE, now two engines |
| R2 fixes | ACCEPT | all applied |

* I found no mathematical errors.
* Only small scope and label items are required (§G).
* There is no CLAIMED item, nothing contradicts earlier results, and nothing qualifies for master-file promotion.
* As with §12, neither §13 nor §14 is stronger than a direct small-solution or divisor test (§F).

## A. §13 height threshold for Pell triples

**Derivation.** The hypotheses are b < p, p | ac−1, and E, F > 0.
* EF ≡ cab² ≡ b² (mod p). Since b ≢ −b, exactly one sign n = ±N has n ≡ b (mod p).
* h = (Db−a−c)/2 is an odd integer, because D ≡ 0 (4) without any square-class assumption on D.
* Substituting n = b+pt into n² = b²+2bph+p² gives 2b(h−t) = p(t²−1).
  * If t were even, the left side would be even and the right side odd. So t is odd.
  * b | t²−1 and t is odd, so 8b | t²−1.
  * 16 | EF forces 4 | n, hence t ≡ 1 (4). So t = −1 is excluded.
* Therefore t = 1 or |t| ≥ √(8b+1). Here h−t = 4pj with j = (t²−1)/(8b) ≥ 1.
* At t = 1 we get h = 1, so Δ = 0, which is an actual solution. Conversely, a solution gives N = b+p.

**Prime-power b.**
* t ≡ ±1 (b) and t ≡ 1 (4). This gives the progressions 1 + 4bℤ and (2b−1) + 4bℤ.
* The nearest values to 1 are 2b−1 and −(2b+1).
* So N_min = b + p(2b−1); the competitor −(2b+1) gives N = p(2b+1) − b, which is larger by 2(p−b) > 0.
* For composite b, smaller nontrivial roots really do occur. For example, b = 15 has t = −11 with 121 ≡ 1 (mod 120). So the scope sentence in the note is correct.

**Exhaustive check.** At p = 73, 97 and 193 I enumerated every (a, b, c) ≡ 3 (4) with b < p, p | ac−1, EF square and abc ≤ 30p², imposing no condition on D: 12, 10 and 12 triples respectively.
* The asserts held: t ≡ 1 (4), 8b | t²−1, and "solution ⇔ t = 1".
* No non-solution falls below p√(8b+1) − b.

## B. §13 global unequal supply

**Symbolic checks (sympy).**
* a = 4p−1 + (p−1)²b/2.
* D = (p+3)²/2, E = 8, F = 8u².
* N = 8u = b + p(2b−1), so t = 2b−1.
* The "pinned" Pell identity `c(b+p)² − pb(c+1)² = E(b−pc)` holds for arbitrary b, c, p.

**Numeric checks.** At all 2212 primes p ≡ 1 (24) in [73, 2·10⁵], the following hold:
* integrality, with a ≡ b ≡ 3 (4) and p | 3a−1;
* all three pair products are squares;
* t = 2b−1 ≡ 1 (4), and 2b(h−t) = p(t²−1);
* Δ ≠ 0.

b is a prime power at 386 of these primes.

**Remarks.**
* The regular point forces a = (1+2p)/3 ≡ 1 (16), which has the wrong residue. This is correct.
* (3/p) = +1 contradicts the nonresidue requirement on Type II gaps. This is correct.

So the claim "unconditional twisted triples at every p, on a nonregular branch, never a solution" stands.

## C. §14 conversion argument

**Identity.** `W² = A² − kE(kE + 2(εc−1))` with A = 2kp + kE + εc + 1. sympy checks it symbolically for ε = ±1.

**|A| ≥ |k|p.** This uses c+1 ≤ |k|p and |εc+1| ≤ c+1.

**Price bound.**
* The price bound gives |(rA)² − (rW)²| < |k|(2p−1).
* That is at most 2|rA| − 1. When r = 1, k is an integer and |k| ≥ 1. When r > 1, 2jp−1 > j(2p−1)/r.
* The adjacent-square gap then forces equality, so kE = 2(1−εc).

**Integrality of k.** t odd gives r | b. kE ∈ ℤ gives r | E. Also gcd(b, E) = gcd(b, p) = 1. So k ∈ ℤ.

**Sign of ε.**
* ε = +1 forces k even, hence 8 | 2(1−c), which contradicts c ≡ 3 (4).
* ε = −1 gives k odd and positive.

**Reciprocity.**
* p ≡ −2m (mod c).
* For each odd prime ℓ | m, c ≡ −1 (ℓ) and c ≡ 3 (4) give (ℓ/c) = +1.
* The 2-part of m is exactly 4 when c ≡ 3 (8), and is irrelevant when c ≡ 7 (8).
* So (c/p) = −(2/c). With (c/p) = −1 this forces c ≡ 7 (8) and 8 | m.

**Construction of a₀.** 4 | D₀ = mk²/2. c | 1+pD₀ because pD₀ ≡ −(c+1)² (c). a₀ ≡ 3 (4). Then §11 row II with M = M₀ gives a solution.

**Example (exact Fractions).** p = 29401 with (c, b, k, ε) = (23, 1279, 3, −1).
* t = 7673, N = 225595152, W = 176432, D = 1945515664, a = 2486961132055.
* Price 1536 < 2p−1. The old a is not a solution.
* a₀ = 46019 gives the solution (7670, 176406, 338258505).

**Progression.** I checked 25 primes p ≡ 1 (840), p ≡ 7 (23), from 29401 to 1.61·10⁶, each with b = (p+16)/23. At each prime:
* the branch hypotheses hold: (23/p) = −1, 8 | W, W ≡ −1 (23), price < 2p−1;
* both square products hold exactly;
* the conversion succeeds and the old a fails.

## D. The precise 3361 obstruction

My independent enumerator (from R1c) finds exactly two positive Type II solutions at 3361:
* (841, 974690, 28266010) with b = 3;
* (850, 84025, 571370) with b = 39.

There are four ways to designate c. The values of 2(c+1)/E are 20, 20/29, 2/5 and 1/17. None is an odd integer.

The conclusion is precise. §14 always outputs a Type II solution at the same (b, c) with kE = 2(c+1) and k odd. Therefore **no twisted triple at 3361 can satisfy the §14 hypotheses, for any branch, b or c**. This is a complete finite statement, given that the Type II list is complete; both engines agree on that list. It says nothing about the t = 1 branch, as the note says.

## E. 10⁷ pressure coverage

**Author engine.**
* It runs over primes p ≡ 1 (24) in 𝔐 from 1009 upward. There are no 𝔐 primes below 1009, because 121, 169, 289, 361, 529, 841 and 961 are all squares.
* It enumerates divisors of x² up to x, with correct pruning. The z-integrality assert is automatic, because gcd(h, k) = gcd(x, k) = 1.
* It stops at the first x giving Y+Z ≤ ⌊p/4⌋, which is exactly abc ≤ p² by the corrected §12 equivalence.

**Independent engine (mine).**
* It uses the Elsholtz–Tao parametrisation x = eBd, Y = eBf, Z = edf, with 4eBdf = pf+B+d.
* It scans s = efB upward and verifies each hit exactly.
* Result: **all 20513 𝔐-primes ≤ 10⁷ have a Type II solution with Y+Z < p/4**.
* The largest parameter needed was s ≈ 1404, at p = 2031121.

Coverage is therefore complete on 𝔐 ∩ [1, 10⁷], with two engines, and remains EVIDENCE as labelled. Contrast this with the small-volume failures at the non-𝔐 primes 97, 241, 577 and 601 (R2 §C). The note could record that asymmetry, but it is not required.

## F. Strength

* §13 is a reformulation: EF square with N below the first nonregular height is equivalent to t = 1, which is equivalent to an actual Type II solution.
* §14's output is a direct divisor condition on (b, c): E = cb−p must divide 2(c+1) with odd quotient, with (c/p) = −1. That condition can be searched for directly. The Pell point only certifies that it holds.
* So neither gives coverage beyond direct search. The note says as much ("already forced by the progression, not new ES coverage").
* The genuinely new structural facts are:
  * the unconditional unequal supply on the branch t = 2b−1;
  * the 3361 exclusion of the §14 exit, which shows that the cheap-branch route cannot be universal.

## G. Changes

**R2 fixes.**
* §0 now labels §§11–14 correctly.
* The equivalence sentence has been added, with a correct derivation: 0 < 4x−p < p, and p ≡ 1 (4) makes the integral cut exact.
* The review line cites R2.
* None of the optional items were adopted. That is acceptable.

**Required (scope and labels).**
1. §14 3361 paragraph: upgrade "one engine; EVIDENCE" to **CERTIFIED** (author script plus my independent enumeration, §D). Say explicitly that the statement covers *all* branches and inputs at 3361, because the exit output is forced.
2. §13 pressure: note "two engines (author divisor scan; Opus ET-parametrisation scan), 20513 𝔐-primes".
3. §0 Review line: add this R2b review for §§13–14.

**Optional.**
* State the §F equivalence: §14's conclusion is the direct condition E | 2(c+1) with odd quotient.
* Have `pressure.cpp` print how many primes it tested.

## Not checked
* External priority of the "short-height" or exit lemmas.
* The behaviour of composite-b branches beyond the scope sentence in the note.
* Any 𝔐 pressure beyond 10⁷.
