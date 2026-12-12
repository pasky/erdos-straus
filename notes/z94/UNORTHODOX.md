# z94 UNORTHODOX — independent direct attack on ES at a prescribed prime (Opus lane)

```
Result: NULL. No positive forcing lemma for ordinary ES at a fixed prime was found.
Label: Assessment
Scope: ordinary ES at a fixed prime p ≡ 1 (4). Nothing is claimed for any infinite family, for all large p,
       or conditionally.
Review: none (Astra review pending)
Triage: NULL
STATUS delta: none
```

## 1. Reformulation used (known; `Z62_INVERSEF.md`, Elsholtz–Tao Prop 1.6)
Fix a prime p ≡ 1 (4).
* **Type II** (p ∤ x, p | y, p | z). Put k = 4x−p > 0, so gcd(k,x) = gcd(p,x) = 1. A solution with this x exists iff
  there are coprime a,b ≥ 1 with ab | x and k | a+b.
* **Type I** (p | x = p·x₁, p ∤ yz). This forces p | 4x₁−1. Put k = (4x₁−1)/p; then the same criterion applies to k/x₁.

The coprimality hypotheses are used in both directions; no converse is claimed without them.

**Script.** `scripts/z94_unorthodox_kform.py N` takes the primes p ≡ 1 (4) up to N and compares two things:
* Brute force over x ≤ y ≤ z with p/4 < x ≤ 3p/4+1 (all solutions of 4/p = 1/x+1/y+1/z). Each solution is typed
  by how many denominators p divides: one for Type I, two for Type II.
* The criterion of §1 for k ≡ 3 (4): N = (p+k)/4 with 3 ≤ k ≤ p for Type II, and N = (kp+1)/4 with 3 ≤ k < 4p
  for Type I. Both N are coprime to p in these ranges.

At N = 600 the existence flags (Type I present, Type II present) agree for every prime. That is all the script
shows. It is a consistency check of the known reformulation in a truncated k-range, not a proof.

## 2. Why the attempts stalled (Assessment)
* The round-1 mechanisms (Pell/unit orbits, Thue lattices, signed all-level identities, permutation signs,
  standard-conjecture inputs) each reduced to the known single-integer divisor event B2. None of them produced a
  forcing step that is false at odd squares, or false at 8/131 and 8/241.
* The finite-field line (R1b) worked with the modular hyperbola αᾱ ≡ 1 (mod p) and the level
  r(α) = (αᾱ−1)/p. The certificate condition r | α+1 concerns an integer carry, while polynomial methods over ℤ/p
  see only residues. I found no forcing lemma, and the line is dropped.
* The round-1 lemmas, the geometric paragraph and the FF estimates were withdrawn as unproved, over-general or
  incorrect (see git history `c23cee9b3` → `4d4455775`).

## 3. Next
None proposed by this lane.
