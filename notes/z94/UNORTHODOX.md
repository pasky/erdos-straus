# z94 UNORTHODOX — independent direct attack on ES at a prescribed prime (Opus lane)

## §0
Result: NULL. No positive forcing lemma for ordinary ES at a fixed prime was found.
Label: Assessment
Scope: ordinary ES at a fixed prime p ≡ 1 (4). Nothing is claimed for any infinite family, for all large p,
       or conditionally.
Review: cross-model (`data/z94/xreview/REVIEW_UNORTHODOX_ASTRA.md` at f49b60060, citation and scope corrections applied)
Triage: NULL
STATUS delta: none

## 1. Reformulation used (known; `Z62_INVERSEF.md` Thms 3.1–3.2, Elsholtz–Tao §2)
Fix a prime p ≡ 1 (4).
* **Type II** (p ∤ x, p | y, p | z). Put k = 4x−p > 0, so gcd(k,x) = gcd(p,x) = 1. A solution with this x exists iff
  there are coprime a,b ≥ 1 with ab | x and k | a+b.
* **Type I** (p | x = p·x₁, p ∤ yz). This forces p | 4x₁−1. Put k = (4x₁−1)/p; then the same criterion applies to k/x₁.

The coprimality hypotheses are used in both directions; no converse is claimed without them.

**Script.** `scripts/z94_unorthodox_kform.py N` takes the primes p ≡ 1 (4) up to N and compares two things:
* Brute force covering all sorted triples x ≤ y ≤ z with p/4 < x ≤ 3p/4+1 (the y loop allows one extra endpoint). Each solution is typed
  by how many denominators p divides: one for Type I, two for Type II.
* The criterion of §1 for k ≡ 3 (4): N = (p+k)/4 with 3 ≤ k ≤ p for Type II, and N = (kp+1)/4 with 3 ≤ k < 4p
  for Type I. Both N are coprime to p in these ranges.

At input 600 the existence flags (Type I present, Type II present) agree for all 51 primes tested (CERTIFIED, Python with independent divisor replay in the review). The Type I cutoff misses individual solutions, e.g. at p=101 and k=451. It is a consistency check of the known reformulation in a truncated k-range, not a proof.

## 2. Why the attempts stalled (Assessment)
* The round-1 mechanisms (Pell/unit orbits, Thue lattices, signed all-level identities, permutation signs,
  standard-conjecture inputs) gave me no way past the single-integer divisor event B2. I found no forcing
  step distinguishing odd squares or the numerator-eight controls at 131 and 241. No claim is made for composites or restricted families.
* The finite-field line (R1b) used least positive representatives α, ᾱ of inverse units mod p and the level
  r(α) = (αᾱ−1)/p. In the two-factors-<p (★) test one needs r>0, 4|r and r|α+1.
  I did not control this integer carry by a polynomial argument.
* The round-1 lemmas, the geometric paragraph and the FF estimates were withdrawn as unproved, over-general or
  incorrect (see git history `c23cee9b3` → `f49b60060` and counterexamples in the review).
